"""Canonical progression, technical memory and session checkpoints for cooperating agents.

No model inference, human authentication, installer or automatic task execution.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys

PATH = Path(__file__).with_name("context_guard.py")
SPEC = importlib.util.spec_from_file_location("progress_context", PATH)
assert SPEC is not None and SPEC.loader is not None
c = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(c)
ROOT = PATH.parent.parent
STATE = "docs/progresso/estado.json"
MEMORY = "docs/progresso/memoria.json"
COMPONENTS = "docs/progresso/componentes.json"
BASELINE = "docs/progresso/achados-base.json"
FILES = (STATE, MEMORY, COMPONENTS, BASELINE)
BEGIN, END = "<!-- progression:start -->", "<!-- progression:end -->"
STATES = {"open", "in_progress", "blocked", "closed"}
LIFECYCLES = {"active", "candidate", "historical", "blocked", "retired"}


def require(condition, message):
    c.require(condition, "Progression: " + message)


def text(value, maximum=1500):
    return (
        isinstance(value, str) and 0 < len(value) <= maximum and not any(x in value for x in "\0\r")
    )


def ident(value):
    return isinstance(value, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,95}", value)


def ref_name(name):
    c.relative(name)
    path = Path(name)
    require(
        not any(
            part
            in {
                ".git",
                ".cache",
                ".venv",
                ".codex",
                ".config",
                ".ssh",
                ".aws",
                ".gnupg",
                ".kube",
                ".docker",
                "__pycache__",
                "input",
                "runs",
                "work",
            }
            for part in path.parts
        ),
        "private/cache source forbidden",
    )
    require(
        not path.name.startswith(".env")
        and path.name not in {"auth.json", "credentials.json", ".credentials.json", "hosts.yml"}
        and path.suffix.lower() not in {".pdf", ".key", ".pem"},
        "protected source forbidden",
    )
    return name


def reader_for(root):
    return lambda name: c.read(c.safe(root, ref_name(name)))


def object_file(reader, name, schema):
    data = c.parse(reader(name))
    require(isinstance(data, dict) and data.get("schema") == schema, "schema: " + name)
    return data


def source_paths(root, reader=None):
    reader = reader or reader_for(root)
    state = object_file(reader, STATE, "project-progression-v1")
    memory = object_file(reader, MEMORY, "project-memory-v1")
    components = object_file(reader, COMPONENTS, "project-components-v1")
    paths = set(FILES) | {"scripts/project_progress.py", "scripts/context_guard.py"}
    for task in state["tasks"]:
        paths.update(e["path"] for e in task["evidence"])
    for fact in memory["facts"]:
        paths.add(fact["source"]["path"])
    paths.update(item["path"] for item in memory["decisions"])
    paths.update(checkpoint_chain(reader, memory["last_checkpoint"]))
    for component in components["items"]:
        paths.update(component["paths"])
    return sorted(ref_name(name) for name in paths)


def verify_reference(reader, reference):
    require(
        isinstance(reference, dict) and set(reference) == {"path", "sha256"}, "reference fields"
    )
    require(
        isinstance(reference["sha256"], str) and re.fullmatch(r"[0-9a-f]{64}", reference["sha256"]),
        "reference digest",
    )
    raw = reader(ref_name(reference["path"]))
    require(c.digest(raw) == reference["sha256"], "stale evidence: " + reference["path"])
    return raw


def checkpoint_chain(reader, reference):
    paths: set[str] = set()
    while reference is not None:
        require(isinstance(reference, dict), "checkpoint reference")
        name = ref_name(reference["path"])
        require(name.startswith("docs/sessoes/") and name.endswith(".json"), "checkpoint namespace")
        require(name not in paths and len(paths) < 256, "checkpoint cycle/budget")
        paths.add(name)
        record = c.parse(verify_reference(reader, reference))
        require(
            isinstance(record, dict)
            and set(record)
            == {
                "schema",
                "session",
                "head",
                "opened_head",
                "fingerprint",
                "next_task",
                "blocked",
                "previous",
                "human_approval_authenticated",
            }
            and record.get("schema") == "project-session-checkpoint-v1"
            and record.get("human_approval_authenticated") is False,
            "checkpoint schema/authority",
        )
        c.session_path(record["session"])
        require(
            all(
                isinstance(record[k], str) and re.fullmatch(r"[0-9a-f]{40,64}", record[k])
                for k in ("head", "opened_head")
            ),
            "checkpoint commit ID",
        )
        require(
            isinstance(record["fingerprint"], str)
            and re.fullmatch(r"[0-9a-f]{64}", record["fingerprint"]),
            "checkpoint fingerprint",
        )
        require(record["next_task"] is None or ident(record["next_task"]), "checkpoint next task")
        require(
            isinstance(record["blocked"], list)
            and all(ident(x) for x in record["blocked"])
            and len(set(record["blocked"])) == len(record["blocked"]),
            "checkpoint blocked IDs",
        )
        require(name == "docs/sessoes/" + record["session"] + ".json", "checkpoint identity")
        reference = record["previous"]
    return paths


def owned(name):
    return name.endswith(".py") and (
        name.startswith("scripts/")
        or name.startswith(".claude/hooks/")
        or name
        in {
            "rag/traducao/harness/harness.py",
            "rag/traducao/harness/context_bootstrap.py",
            "rag/traducao/benchmarks/ocr_smoke.py",
            "rag/traducao/benchmarks/ocr_review_packet.py",
        }
    )


def current_helpers(root):
    names: set[str] = set()
    for prefix in ("scripts", ".claude/hooks"):
        names.update(
            str(path.relative_to(root))
            for path in (root / prefix).rglob("*.py")
            if "__pycache__" not in path.parts
        )
    for name in (
        "rag/traducao/harness/harness.py",
        "rag/traducao/harness/context_bootstrap.py",
        "rag/traducao/benchmarks/ocr_smoke.py",
        "rag/traducao/benchmarks/ocr_review_packet.py",
    ):
        if c.safe(root, name).exists():
            names.add(name)
    return names


def next_task(state):
    tasks = {task["id"]: task for task in state["tasks"]}
    eligible = [
        task
        for task in state["tasks"]
        if task["status"] in {"open", "in_progress"}
        and all(tasks[k]["status"] == "closed" for k in task["depends_on"])
    ]
    active = [task for task in eligible if task["status"] == "in_progress"]
    return (active or eligible or [None])[0]


def validate(root, reader=None, helper_names=None):
    root = Path(root).absolute()
    reader = reader or reader_for(root)
    state = object_file(reader, STATE, "project-progression-v1")
    memory = object_file(reader, MEMORY, "project-memory-v1")
    components = object_file(reader, COMPONENTS, "project-components-v1")
    baseline = object_file(reader, BASELINE, "audit-finding-baseline-v1")
    require(set(state) == {"schema", "revision", "tasks"}, "state fields")
    require(type(state["revision"]) is int and state["revision"] > 0, "revision")
    require(isinstance(state["tasks"], list) and 1 <= len(state["tasks"]) <= 256, "task budget")
    tasks = {}
    for task in state["tasks"]:
        require(
            isinstance(task, dict)
            and set(task)
            == {
                "id",
                "title",
                "owner",
                "mode",
                "status",
                "depends_on",
                "acceptance",
                "resume",
                "blocker",
                "evidence",
            },
            "task fields",
        )
        require(ident(task["id"]) and task["id"] not in tasks, "duplicate/invalid task ID")
        require(all(text(task[k]) for k in ("title", "owner", "resume")), "task description")
        require(
            task["status"] in STATES
            and task["mode"] in {"deterministic", "probabilistic", "human", "hybrid"},
            "state/mode",
        )
        require(
            isinstance(task["depends_on"], list)
            and all(ident(x) for x in task["depends_on"])
            and len(set(task["depends_on"])) == len(task["depends_on"]),
            "dependencies",
        )
        require(
            isinstance(task["acceptance"], list)
            and task["acceptance"]
            and all(text(x) for x in task["acceptance"]),
            "acceptance criteria",
        )
        require(
            (task["status"] == "blocked" and text(task["blocker"]))
            or (task["status"] != "blocked" and task["blocker"] is None),
            "explicit blocker required only for blocked tasks",
        )
        require(isinstance(task["evidence"], list), "evidence list")
        for item in task["evidence"]:
            verify_reference(reader, item)
        require(
            task["status"] != "closed" or task["evidence"],
            "closure without evidence: " + task["id"],
        )
        tasks[task["id"]] = task
    require(set(baseline) == {"schema", "finding_ids", "audit"}, "baseline fields")
    verify_reference(reader, baseline["audit"])
    require(
        set(baseline["finding_ids"]) == {f"AG-{n:02}" for n in range(1, 11)}
        and set(baseline["finding_ids"]) <= set(tasks),
        "audit finding omitted",
    )
    for task in tasks.values():
        require(set(task["depends_on"]) <= set(tasks), "missing dependency")
        require(task["id"] not in task["depends_on"], "self dependency")
        if task["status"] in {"closed", "in_progress"}:
            require(
                all(tasks[k]["status"] == "closed" for k in task["depends_on"]),
                "dependency not closed: " + task["id"],
            )
    visited, visiting = set(), set()

    def visit(key):
        require(key not in visiting, "dependency cycle")
        if key in visited:
            return
        visiting.add(key)
        for dependency in tasks[key]["depends_on"]:
            visit(dependency)
        visiting.remove(key)
        visited.add(key)

    for key in tasks:
        visit(key)
    require(
        sum(task["status"] == "in_progress" for task in tasks.values()) <= 1,
        "more than one active task",
    )
    require(
        set(memory) == {"schema", "revision", "facts", "decisions", "last_checkpoint"},
        "memory fields",
    )
    require(type(memory["revision"]) is int and memory["revision"] > 0, "memory revision")
    require(isinstance(memory["facts"], list) and 1 <= len(memory["facts"]) <= 256, "facts budget")
    require(
        isinstance(memory["decisions"], list) and len(memory["decisions"]) <= 64, "decisions budget"
    )
    fact_ids = set()
    for fact in memory["facts"]:
        require(
            isinstance(fact, dict)
            and set(fact) == {"id", "value", "keys", "source"}
            and ident(fact["id"])
            and fact["id"] not in fact_ids,
            "memory fact fields/ID",
        )
        fact_ids.add(fact["id"])
        value = c.parse(verify_reference(reader, fact["source"]))
        require(
            isinstance(fact["keys"], list)
            and fact["keys"]
            and all(isinstance(x, str) for x in fact["keys"]),
            "fact selector",
        )
        for key in fact["keys"]:
            require(isinstance(value, dict) and key in value, "memory selector absent")
            value = value[key]
        require(
            c.encode(value) == c.encode(fact["value"]),
            "memory fact differs from source: " + fact["id"],
        )
    for decision in memory["decisions"]:
        verify_reference(reader, decision)
    checkpoint_chain(reader, memory["last_checkpoint"])
    require(
        set(components) == {"schema", "revision", "items"}
        and type(components["revision"]) is int
        and components["revision"] > 0,
        "components fields",
    )
    component_ids, registered = set(), set()
    require(
        isinstance(components["items"], list) and len(components["items"]) <= 256,
        "components budget",
    )
    for item in components["items"]:
        require(
            isinstance(item, dict)
            and set(item) == {"id", "purpose", "owner", "lifecycle", "task", "reason", "paths"},
            "component fields",
        )
        require(ident(item["id"]) and item["id"] not in component_ids, "component ID")
        component_ids.add(item["id"])
        require(
            text(item["purpose"]) and text(item["owner"]) and text(item["reason"]),
            "component purpose/owner/reason",
        )
        require(
            item["lifecycle"] in LIFECYCLES and item["task"] in tasks, "component lifecycle/task"
        )
        require(
            isinstance(item["paths"], list) and len(set(item["paths"])) == len(item["paths"]),
            "component paths",
        )
        require(
            item["paths"] or item["lifecycle"] in {"candidate", "blocked", "retired"},
            "implemented component lacks path",
        )
        for name in item["paths"]:
            reader(ref_name(name))
            require(name not in registered, "component path owned twice")
            registered.add(name)
    helpers = current_helpers(root) if helper_names is None else set(helper_names)
    require(
        not (helpers - registered),
        "unclassified executable: " + ", ".join(sorted(helpers - registered)),
    )
    pins = {name: c.digest(reader(name)) for name in source_paths(root, reader)}
    pins[baseline["audit"]["path"]] = baseline["audit"]["sha256"]
    value = {"state": state, "memory": memory, "components": components, "pins": pins}
    return value


def render(value):
    state, memory = value["state"], value["memory"]
    task = next_task(state)
    fingerprint = c.digest(c.encode(value["pins"]))
    labels = {
        "open": "aberto",
        "in_progress": "em execução",
        "blocked": "bloqueado",
        "closed": "fechado",
    }
    roadmap = [
        BEGIN,
        "## Sequência operacional canônica",
        "",
        "Fontes: `docs/progresso/estado.json`, memória e inventário de componentes.",
        "Fingerprint técnico: `" + fingerprint + "`.",
        "",
        "Próxima ação executável: **"
        + (
            task["id"] + " — " + task["title"]
            if task
            else "nenhuma; atender os bloqueios externos abaixo"
        )
        + "**.",
    ]
    if task:
        roadmap += ["", task["resume"]]
    roadmap += [
        "",
        "| Ordem / ID | Trabalho | Responsável | Estado | Dependências / bloqueio |",
        "|---|---|---|---|---|",
    ]
    for index, item in enumerate(state["tasks"], 1):
        cells = [
            str(index) + " / " + item["id"],
            item["title"],
            item["owner"],
            labels[item["status"]],
            item["blocker"] or ", ".join(item["depends_on"]) or "—",
        ]
        roadmap.append(
            "| " + " | ".join(cell.replace("|", "/").replace("\n", " ") for cell in cells) + " |"
        )
    roadmap += [
        "",
        "Fechamento exige critérios e evidências por hash. Bloqueio não é resolução.",
        "Revisão semântica/humana e aprovação de corpus continuam decisões próprias.",
        END,
    ]
    mem = [
        "# Memória técnica persistida",
        "",
        "Projeção conferida de fontes canônicas; não contém texto do livro nem dados privados.",
        "Fingerprint: `" + fingerprint + "`.",
        "",
        "## Fatos conferidos",
        "",
    ]
    for fact in memory["facts"]:
        mem.append(
            "- **"
            + fact["id"]
            + "**: `"
            + json.dumps(fact["value"], ensure_ascii=False)
            + "` — fonte `"
            + fact["source"]["path"]
            + "`."
        )
    mem += [
        "",
        "## Retomada",
        "",
        "Ler ROADMAP.md; executar `make resume SESSION=ID_NOVO` para conferir remoto,",
        "contexto e memória, sem reinstalar escolhas conhecidas nem inventar aprovações.",
        "Checkpoint anterior: `"
        + (memory["last_checkpoint"]["path"] if memory["last_checkpoint"] else "ainda não emitido")
        + "`.",
        "Recibos são evidência de transporte/estado, não de compreensão ou identidade humana.",
    ]
    return "\n".join(roadmap) + "\n", "\n".join(mem) + "\n"


def projection(root, value, reader=None):
    reader = reader or reader_for(root)
    roadmap = reader("ROADMAP.md").decode()
    require(roadmap.count(BEGIN) == roadmap.count(END) == 1, "roadmap projection framing")
    block = roadmap[roadmap.index(BEGIN) : roadmap.index(END) + len(END)] + "\n"
    expected, memory = render(value)
    require(
        block == expected and reader("docs/MEMORIA-PROJETO.md").decode() == memory,
        "stale roadmap/memory projection; run progress-sync",
    )


def check(root, reader=None, helper_names=None):
    value = validate(root, reader, helper_names)
    projection(root, value, reader)
    return {
        "schema": "project-progression-check-v1",
        "passed": True,
        "fingerprint": c.digest(c.encode(value["pins"])),
        "next": next_task(value["state"]),
        "blocked": [t["id"] for t in value["state"]["tasks"] if t["status"] == "blocked"],
        "semantic_coherence_proven": False,
        "human_approval_authenticated": False,
    }


def sync(root):
    value = validate(root)
    block, memory = render(value)
    path = c.safe(root, "ROADMAP.md")
    body = c.read(path).decode()
    require(body.count(BEGIN) == body.count(END) and body.count(BEGIN) <= 1, "roadmap framing")
    if BEGIN in body:
        require(body.index(BEGIN) < body.index(END), "reversed roadmap framing")
        body = body[: body.index(BEGIN)] + block + body[body.index(END) + len(END) :].lstrip("\n")
    else:
        position = body.index("\n\n") + 2
        body = body[:position] + block + "\n" + body[position:]
    c.atomic(root, "ROADMAP.md", body.encode())
    c.atomic(root, "docs/MEMORIA-PROJETO.md", memory.encode())
    return check(root)


def upstream(root, refresh):
    if not refresh:
        return {"freshness": "unverified_offline", "can_progress": False}
    remote = c.git(root, "remote", "get-url", "origin").decode().strip()
    require(
        remote == "https://github.com/Andraus35/Inteligencia-SOT.git",
        "unexpected upstream destination",
    )
    c.git(root, "fetch", "--no-tags", "origin", "main")
    ahead, behind = map(
        int, c.git(root, "rev-list", "--left-right", "--count", "HEAD...origin/main").split()
    )
    require(behind == 0, "checkout behind upstream; preserve/reconcile before progression")
    return {
        "freshness": "fetched_now",
        "can_progress": True,
        "ahead": ahead,
        "behind": behind,
        "main": c.git(root, "rev-parse", "origin/main").decode().strip(),
    }


def resume(root, session, refresh=True, emit=None):
    c.session_path(session)
    require(emit is not None, "session transport required")
    status = check(root)
    remote = upstream(root, refresh)
    event = {
        "schema": "project-session-open-v1",
        "session": session,
        "repository": c.identity(root),
        "head": c.git(root, "rev-parse", "HEAD").decode().strip(),
        "progression": status,
        "upstream": remote,
    }
    name = ".cache/project-progress/sessions/" + session + ".json"
    if c.safe(root, name).exists():
        previous = c.parse(c.read(c.safe(root, name)))
        require(previous["repository"] == event["repository"], "session repository mismatch")

    def transport(raw):
        require(check(root) == status, "progression changed before delivery")
        emit(
            c.encode(
                {
                    "session": event,
                    "technical_memory": c.parse(c.read(c.safe(root, MEMORY))),
                    "context": c.parse(raw),
                }
            )
        )

    c.deliver(root, session, emit=transport)
    require(check(root) == status, "progression changed during delivery")
    c.atomic(root, name, c.encode(event))
    return event


def checkpoint(root, session):
    with c.locked(root):
        return checkpoint_locked(root, session)


def checkpoint_locked(root, session):
    c.session_path(session)
    event = c.parse(c.read(c.safe(root, ".cache/project-progress/sessions/" + session + ".json")))
    require(event.get("repository") == c.identity(root), "checkpoint repository mismatch")
    require(
        event.get("upstream", {}).get("can_progress") is True,
        "offline session cannot checkpoint progress",
    )
    current = check(root)
    memory = c.parse(c.read(c.safe(root, MEMORY)))
    record = {
        "schema": "project-session-checkpoint-v1",
        "session": session,
        "head": c.git(root, "rev-parse", "HEAD").decode().strip(),
        "opened_head": event["head"],
        "fingerprint": current["fingerprint"],
        "next_task": None if current["next"] is None else current["next"]["id"],
        "blocked": current["blocked"],
        "previous": memory["last_checkpoint"],
        "human_approval_authenticated": False,
    }
    name = "docs/sessoes/" + session + ".json"
    require(not c.safe(root, name).exists(), "checkpoint ID already exists; preserve history")
    c.atomic(root, name, c.encode(record), immutable=True)
    memory["last_checkpoint"] = {"path": name, "sha256": c.digest(c.encode(record))}
    memory["revision"] += 1
    c.atomic(root, MEMORY, c.encode(memory))
    sync(root)
    return record


def check_history(root, reader, base="HEAD"):
    """A candidate cannot silently erase registered tasks or reuse a revision."""
    for name in FILES[:3]:
        exists = c.git(root, "ls-tree", base, "--", name).strip()
        if not exists:
            continue
        old_raw = c.git(root, "show", base + ":" + name)
        new_raw = reader(name)
        if old_raw == new_raw:
            continue
        old, new = c.parse(old_raw), c.parse(new_raw)
        require(new["revision"] > old["revision"], "revision must increase: " + name)
        if name == STATE:
            require(
                {t["id"] for t in old["tasks"]} <= {t["id"] for t in new["tasks"]},
                "registered task removed; retain a reasoned historical entry",
            )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["check", "sync", "next", "resume", "checkpoint"])
    parser.add_argument("--session")
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--staged", action="store_true")
    parser.add_argument("--base", help="Check progression history against this known Git base")
    args = parser.parse_args()
    try:
        if args.staged:
            require(args.action == "check", "staged supports check only")
            spec = importlib.util.spec_from_file_location(
                "progress_impact", ROOT / "scripts/context_impact.py"
            )
            assert spec is not None and spec.loader is not None
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            raw_reader = module.tree_reader(ROOT)

            def reader(name):
                return module.required_read(raw_reader, name)

            require(
                reader("scripts/project_progress.py") == c.read(Path(__file__)),
                "staged progress engine differs",
            )
            helpers = {
                n.decode()
                for n in c.git(ROOT, "ls-files", "-z").split(b"\0")
                if n and owned(n.decode())
            }
            value = check(ROOT, reader, helpers)
            check_history(ROOT, reader)
        elif args.action == "resume":
            resume(
                ROOT, args.session, not args.offline, emit=lambda raw: sys.stdout.buffer.write(raw)
            )
            return 0
        elif args.action == "checkpoint":
            value = checkpoint(ROOT, args.session)
        elif args.action == "sync":
            value = sync(ROOT)
        else:
            value = check(ROOT)
            if args.base:
                require(args.action == "check", "base supports check only")
                check_history(ROOT, reader_for(ROOT), args.base)
        print(json.dumps(value, ensure_ascii=False, indent=2))
        return 0
    except (ValueError, OSError, KeyError, TypeError, subprocess.SubprocessError) as error:
        print("Progression refused: " + str(error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
