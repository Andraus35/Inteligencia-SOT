"""Content-bound context delivery and mediated writes, not proof of cognition.

Only cooperating executors are mediated. Rehash source bytes on every check;
mtime/size are never freshness evidence. All state is local to the checkout.
"""

from __future__ import annotations

import argparse
from contextlib import contextmanager
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import tempfile
import types

ROOT = Path(__file__).resolve().parent.parent
POLICY = ".context-policy.json"
CACHE = ".cache/context-guard"
START, END = "<!-- context-facts:start -->", "<!-- context-facts:end -->"
MAX_FILE, MAX_TOTAL = 2_000_000, 8_000_000
ROLES = {"host", "coordenador", "tradutor", "auditor"}


def require(value, message):
    if not value:
        raise ValueError(message)


def encode(value):
    return (
        json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False) + "\n"
    ).encode()


def digest(value):
    return hashlib.sha256(value).hexdigest()


def parse(raw):
    def pairs(items):
        result = {}
        for key, value in items:
            require(key not in result, "Duplicate JSON key")
            result[key] = value
        return result

    return json.loads(
        raw.decode("utf-8"),
        object_pairs_hook=pairs,
        parse_constant=lambda value: (_ for _ in ()).throw(ValueError("Nonfinite JSON")),
    )


def relative(value):
    require(
        isinstance(value, str) and value and not any(c in value for c in "\0\r\n\t\\:"),
        "Invalid relative path",
    )
    path = Path(value)
    require(
        not path.is_absolute()
        and str(path) == value
        and not any(p in {".", ".."} for p in path.parts),
        "Noncanonical path",
    )
    return value


def source_name(value, suffix=None):
    relative(value)
    path = Path(value)
    require(
        not any(
            part in {".git", ".cache", ".codex", ".aws", ".ssh", ".gnupg", "__pycache__"}
            for part in path.parts
        )
        and not path.name.startswith(".env")
        and not any(
            path.is_relative_to(prefix)
            for prefix in (
                "rag/traducao/input",
                "rag/traducao/work",
                "rag/traducao/runs",
                "rag/traducao/harness/vendor",
            )
        )
        and path.suffix.lower() in {".md", ".py", ".json", ".toml", ".yml", ".yaml", ".lock"},
        "Protected/noninstruction context source",
    )
    require(suffix is None or path.suffix == suffix, "Unsupported context source type")
    return value


def safe(root, value):
    relative(value)
    root = Path(root).absolute()
    require(not root.is_symlink() and root.resolve() == root, "Noncanonical repository root")
    path = root
    for part in Path(value).parts:
        path /= part
        require(not path.is_symlink(), "Symlink forbidden: " + value)
    require(path.is_relative_to(root), "Escaping path")
    return path


def read(path, maximum=MAX_FILE):
    flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK
    descriptor = os.open(path, flags)
    try:
        before = os.fstat(descriptor)
        require(stat.S_ISREG(before.st_mode) and before.st_size <= maximum, "File type/byte budget")
        with os.fdopen(descriptor, "rb", closefd=False) as stream:
            raw = stream.read(maximum + 1)
        after = os.fstat(descriptor)
        require(
            len(raw) <= maximum
            and (
                before.st_dev,
                before.st_ino,
                before.st_size,
                before.st_mtime_ns,
                before.st_ctime_ns,
            )
            == (after.st_dev, after.st_ino, after.st_size, after.st_mtime_ns, after.st_ctime_ns),
            "Concurrent source change",
        )
        return raw
    finally:
        os.close(descriptor)


def git(root, *args):
    result = subprocess.run(
        ["git", "-C", str(root), *args],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=30,
    )
    require(len(result.stdout) <= MAX_TOTAL, "Git output budget")
    return result.stdout


def identity(root):
    require(
        git(root, "rev-parse", "--show-toplevel").decode().strip() == str(root),
        "Not repository root",
    )
    return digest(
        encode(
            {
                "root": str(root),
                "common_dir": git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
                .decode()
                .strip(),
            }
        )
    )


def policy(root, reader=None):
    reader = reader or (lambda name: read(safe(root, name)))
    cfg = parse(reader(POLICY))
    require(
        isinstance(cfg, dict) and cfg.get("schema") == "project-context-policy-v1",
        "Invalid context policy",
    )
    for key in (
        "documents",
        "local_documents",
        "fact_sources",
        "consumers",
        "relations",
        "impact_rules",
    ):
        require(key in cfg, "Missing policy field: " + key)
    names = cfg["documents"]
    require(
        isinstance(names, list) and 1 <= len(names) <= 64 and len(set(names)) == len(names),
        "Document list",
    )
    for name in names:
        source_name(name, ".md")
    require(
        all(
            name in names
            for name in [
                "AGENTS.md",
                "ROADMAP.md",
                "CATÁLOGO.md",
                "atomic-spec.md",
                "docs/HANDOFF-ATUAL.md",
            ]
        ),
        "Required continuity document omitted",
    )
    return cfg


def selection(cfg, scope, role):
    require(role in ROLES, "Invalid context role")
    require(scope == "." or relative(scope), "Invalid scope")
    names = list(cfg["documents"])
    for entry in cfg["local_documents"]:
        prefix = relative(entry["prefix"])
        if scope == "." or scope == prefix or scope.startswith(prefix + "/"):
            names += entry["documents"]
    if role != "host":
        require(scope == "rag/traducao", "Production role scope mismatch")
        names += [
            "rag/traducao/specs/COMUM.md",
            f"rag/traducao/specs/{role.upper()}.spec.md",
            "rag/traducao/.agents/skills/translation-quality/SKILL.md",
            "rag/traducao/.agents/skills/translation-"
            + {"coordenador": "coordinator", "tradutor": "translator", "auditor": "auditor"}[role]
            + "/SKILL.md",
        ]
        if role == "auditor":
            names.append("rag/traducao/specs/HYBRID-REVIEW.spec.md")
    require(
        len(names) == len(set(names)) and len(names) <= 128, "Duplicate/oversize context selection"
    )
    for name in names:
        source_name(name, ".md")
    return names


def facts(cfg, reader):
    result = {}
    for name, source in cfg["fact_sources"].items():
        require(re.fullmatch(r"[a-z][a-z0-9_]{0,63}", name), "Invalid fact name")
        value = parse(reader(source_name(source["path"], ".json")))
        for key in source["keys"]:
            require(
                isinstance(key, str) and isinstance(value, dict) and key in value,
                "Unresolved fact selector",
            )
            value = value[key]
        result[name] = value
    return result


def relation_graph(cfg, reader):
    inverse = {"dependsOn": "dependencyOf", "specifiedBy": "specifies", "verifiedBy": "verifies"}
    edges = cfg["relations"]
    require(isinstance(edges, list) and len(edges) <= 512, "Relation budget")
    keys = set()
    result = []
    for edge in edges:
        require(
            set(edge) == {"source", "kind", "target"} and edge["kind"] in inverse,
            "Invalid relation",
        )
        source, target = source_name(edge["source"]), source_name(edge["target"])
        require(source != target, "Self relation")
        for name in (source, target):
            require(bool(reader(name).strip()), "Missing/empty relation endpoint")
            require(
                not name.endswith(".md") or name in {item["path"] for item in cfg["consumers"]},
                "Document endpoint without symmetry consumer",
            )
        key = (source, edge["kind"], target)
        require(key not in keys, "Duplicate relation")
        keys.add(key)
        result += [dict(edge), {"source": target, "kind": inverse[edge["kind"]], "target": source}]
    adjacency: dict[str, set[str]] = {
        name: set() for edge in edges for name in (edge["source"], edge["target"])
    }
    for edge in edges:
        if edge["kind"] == "dependsOn":
            adjacency[edge["source"]].add(edge["target"])
    remaining = set(adjacency)
    while remaining:
        ready = {name for name in remaining if not (adjacency[name] & remaining)}
        require(ready, "Dependency cycle")
        remaining -= ready
    return sorted(result, key=lambda e: (e["source"], e["kind"], e["target"]))


def blocks(cfg, reader):
    values = facts(cfg, reader)
    edges = relation_graph(cfg, reader)
    result = {}
    for consumer in cfg["consumers"]:
        name = source_name(consumer["path"], ".md")
        require(
            name not in result and len(set(consumer["facts"])) == len(consumer["facts"]),
            "Duplicate fact consumer",
        )
        require(all(key in values for key in consumer["facts"]), "Unknown shared fact")
        payload = {
            "facts": {key: values[key] for key in consumer["facts"]},
            "fact_sources": {key: cfg["fact_sources"][key] for key in consumer["facts"]},
            "relations": [edge for edge in edges if edge["source"] == name],
        }
        result[name] = START + "\n```json\n" + encode(payload).decode() + "```\n" + END
    return result


def replace_block(text, expected):
    require(
        text.count(START) == text.count(END) and text.count(START) <= 1, "Malformed managed block"
    )
    if START not in text:
        return text.rstrip() + "\n\n" + expected + "\n"
    start, end = text.index(START), text.index(END) + len(END)
    require(start < end and text.index(START) < text.index(END), "Reversed managed block")
    return text[:start] + expected + text[end:]


def symmetry(root, reader=None):
    reader = reader or (lambda name: read(safe(root, name)))
    cfg = policy(root, reader)
    expected = blocks(cfg, reader)
    for name, block in expected.items():
        text = reader(name).decode("utf-8")
        require(
            text == replace_block(text, block) and text.count(START) == 1,
            "Document symmetry mismatch: " + name,
        )
    return {
        "schema": "document-symmetry-v1",
        "facts": facts(cfg, reader),
        "relations": relation_graph(cfg, reader),
        "consumers": sorted(expected),
        "semantic_coherence_proven": False,
    }


def snapshot(root, scope=".", role="host"):
    root = Path(root).absolute()

    captured = {}

    def reader(name):
        # One immutable byte version per source across facts, graph and instructions.
        if name not in captured:
            captured[name] = read(safe(root, name))
            require(sum(map(len, captured.values())) <= MAX_TOTAL, "Snapshot byte budget")
        return captured[name]

    cfg = policy(root, reader)
    names = selection(cfg, scope, role)
    documents = {}
    total = 0
    # Facts/graph must be checked as a separate gate; missing dependency is never ignored.
    graph = symmetry(root, reader)
    progression = None
    progression_paths = set()
    if "progression" in cfg:
        require(
            cfg["progression"] == {"engine": "scripts/project_progress.py"},
            "Invalid progression engine",
        )
        engine = cfg["progression"]["engine"]
        module = types.ModuleType("captured_project_progress")
        module.__file__ = str(safe(root, engine))
        exec(compile(reader(engine), module.__file__, "exec"), module.__dict__)
        progression = module.check(root, reader=reader)
        progression_paths.update(module.source_paths(root, reader))
        baseline = parse(reader(module.BASELINE))
        progression_paths.add(baseline["audit"]["path"])
    for name in names:
        raw = reader(name)
        total += len(raw)
        require(total <= MAX_TOTAL, "Context byte budget")
        documents[name] = {"sha256": digest(raw), "text": raw.decode("utf-8")}
    # Include all graph/fact-source bytes in the key even if not emitted as instructions.
    dependencies = {relative(s["path"]) for s in cfg["fact_sources"].values()}
    dependencies.update(
        name for edge in cfg["relations"] for name in (edge["source"], edge["target"])
    )
    dependencies.update(cfg["consumers"][i]["path"] for i in range(len(cfg["consumers"])))
    dependencies.update(progression_paths)
    pins = {name: digest(reader(name)) for name in sorted(dependencies)}
    require(
        digest(reader("scripts/context_guard.py")) == digest(read(Path(__file__))),
        "Executing context guard differs from repository source",
    )
    value = {
        "schema": "project-context-snapshot-v1",
        "repository": identity(root),
        "scope": scope,
        "role": role,
        "policy_sha256": digest(reader(POLICY)),
        "engine_sha256": digest(read(Path(__file__))),
        "documents": documents,
        "document_scopes": {
            name: next(
                (
                    entry["prefix"]
                    for entry in cfg["local_documents"]
                    if name.startswith(entry["prefix"] + "/")
                ),
                ".",
            )
            for name in documents
        },
        "dependency_sha256": pins,
        "symmetry": graph,
        "progression": progression,
        "cognitive_reading_proven": False,
        "production_approval": False,
    }
    # Rehash independently of memoization: no graph A / source B hybrid snapshots.
    for name, raw in captured.items():
        require(read(safe(root, name)) == raw, "Context changed while capturing: " + name)
    return value


def atomic(root, name, raw, immutable=False):
    path = safe(root, name)
    path.parent.mkdir(parents=True, exist_ok=True)
    safe(root, name)
    if immutable:
        try:
            fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
        except FileExistsError:
            require(read(path, MAX_TOTAL * 2) == raw, "Content-addressed cache corrupted")
            return
        with os.fdopen(fd, "wb") as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        return
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".context-", delete=False) as stream:
        temporary = Path(stream.name)
        try:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
            safe(root, name)
            os.replace(temporary, path)
        finally:
            temporary.unlink(missing_ok=True)


@contextmanager
def locked(root):
    path = safe(root, CACHE + "/lock")
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor = os.open(path, os.O_CREAT | os.O_RDWR | os.O_NOFOLLOW, 0o600)
    try:
        fcntl.flock(descriptor, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield
    finally:
        os.close(descriptor)


def cached(root, scope=".", role="host"):
    value = snapshot(root, scope, role)
    raw = encode(value)
    fingerprint = digest(raw)
    atomic(root, CACHE + "/objects/" + fingerprint + ".json", raw, immutable=True)
    return value, fingerprint


def session_path(session):
    require(
        isinstance(session, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,127}", session),
        "Invalid session ID",
    )
    return CACHE + "/sessions/" + session + ".json"


def deliver(root, session, scope=".", role="host", emit=None):
    """Only issue receipt after the supplied transport returned successfully."""
    root = Path(root).absolute()
    with locked(root):
        value, fingerprint = cached(root, scope, role)
        receipt = {
            "schema": "context-delivery-receipt-v1",
            "session": session,
            "repository": value["repository"],
            "scope": scope,
            "role": role,
            "fingerprint": fingerprint,
            "head": git(root, "rev-parse", "HEAD").decode().strip(),
            "delivery": "emitted_to_caller",
            "cognitive_reading_proven": False,
        }
        name = session_path(session)
        if safe(root, name).exists():
            previous = parse(read(safe(root, name)))
            require(
                all(
                    previous.get(key) == receipt[key]
                    for key in ("repository", "session", "scope", "role")
                ),
                "Session namespace cannot be reassigned",
            )
        if emit is not None:
            emit(encode({"context": value, "receipt": receipt}))
        else:
            raise ValueError("Context transport required")
        current = snapshot(root, scope, role)
        require(digest(encode(current)) == fingerprint, "Context changed during delivery")
        atomic(root, name, encode(receipt))
        return receipt


def check(root, session):
    root = Path(root).absolute()
    receipt = parse(read(safe(root, session_path(session))))
    require(
        isinstance(receipt, dict)
        and receipt.get("schema") == "context-delivery-receipt-v1"
        and receipt.get("session") == session
        and receipt.get("delivery") == "emitted_to_caller"
        and receipt.get("cognitive_reading_proven") is False,
        "Invalid context receipt",
    )
    value, fingerprint = cached(root, receipt["scope"], receipt["role"])
    require(
        receipt["repository"] == value["repository"]
        and receipt["fingerprint"] == fingerprint
        and receipt["head"] == git(root, "rev-parse", "HEAD").decode().strip(),
        "Stale/cross-repository context; reopen",
    )
    require(
        parse(read(safe(root, CACHE + "/objects/" + fingerprint + ".json"), MAX_TOTAL * 2))
        == value,
        "Cache object mismatch",
    )
    return receipt


def write(root, session, target, raw, before):
    root = Path(root).absolute()
    relative(target)
    require(
        not any(
            part in {".git", ".cache", ".codex", ".aws", ".ssh", ".gnupg"}
            for part in Path(target).parts
        )
        and not Path(target).is_relative_to("rag/traducao/input")
        and not Path(target).is_relative_to("rag/traducao/runs")
        and not Path(target).is_relative_to("rag/traducao/harness/vendor")
        and Path(target).name not in {".env"}
        and not Path(target).name.startswith(".env.")
        and Path(target).suffix not in {".pem", ".key"},
        "Protected write destination",
    )
    require(isinstance(raw, bytes) and len(raw) <= MAX_FILE, "Write byte budget")
    with locked(root):
        receipt = check(root, session)
        require(
            receipt["scope"] == "." or target.startswith(receipt["scope"] + "/"),
            "Write outside receipt scope",
        )
        path = safe(root, target)
        actual = digest(read(path)) if path.exists() else "ABSENT"
        require(actual == before, "Write conflict; expected previous content hash")
        check(root, session)
        atomic(root, target, raw)
        return {"path": target, "sha256": digest(raw), "context_must_be_revalidated": True}


def sync(root):
    def reader(name):
        return read(safe(root, name))

    with locked(root):
        cfg = policy(root)
        expected = blocks(cfg, reader)
        updates = {}
        for name, block in expected.items():
            old = reader(name)
            new = replace_block(old.decode(), block).encode()
            if new != old:
                updates[name] = (old, new)
        for name, (old, new) in updates.items():
            require(reader(name) == old, "Consumer changed during synchronization")
            atomic(root, name, new)
        symmetry(root)
        return list(updates)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("action", choices=["open", "check", "write", "sync", "symmetry"])
    cli.add_argument("--session")
    cli.add_argument("--scope", default=".")
    cli.add_argument("--role", choices=sorted(ROLES), default="host")
    cli.add_argument("--target")
    cli.add_argument("--input")
    cli.add_argument("--before")
    args = cli.parse_args()
    try:
        if args.action == "open":
            deliver(
                ROOT,
                args.session,
                args.scope,
                args.role,
                emit=lambda raw: (sys.stdout.buffer.write(raw), sys.stdout.buffer.flush()),
            )
            return 0
        if args.action == "check":
            result = check(ROOT, args.session)
        elif args.action == "write":
            result = write(ROOT, args.session, args.target, read(Path(args.input)), args.before)
        elif args.action == "sync":
            result = {"updated": sync(ROOT)}
        else:
            result = symmetry(ROOT)
        print(json.dumps(result, ensure_ascii=False))
        return 0
    except (ValueError, OSError, KeyError, TypeError, subprocess.SubprocessError) as error:
        print("Context refused: " + str(error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
