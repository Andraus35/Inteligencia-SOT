"""Offline input freeze/check for public translation diagnostics; no model or approval.

Caller supplies trusted tool/plan/freeze hashes. Local hashes and output absence
do not authenticate chronology, model identity, human competence or semantics.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import sys

MAX_BYTES = 32_000_000
MAX_TOTAL = 128_000_000
MAX_ITEMS = 10_000
ROLES = {"tradutor", "auditor"}
DOMAINS = {"news", "social", "speech", "literary"}
PLACEHOLDERS = {
    "unknown",
    "latest",
    "default",
    "unspecified",
    "internal-session-model-identity-not-exposed",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def is_sha(value):
    return isinstance(value, str) and re.fullmatch(r"[a-f0-9]{64}", value) is not None


def text(value, maximum=200_000):
    return isinstance(value, str) and bool(value.strip()) and len(value) <= maximum


def fields(value, keys):
    require(isinstance(value, dict) and set(value) == set(keys), "Closed schema mismatch")


def encode(value):
    return (
        json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False) + "\n"
    ).encode()


def same_json(left, right):
    # Python equality conflates True/1 and 1/1.0 inside nested structures.
    return encode(left) == encode(right)


def parse(raw):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result, "Duplicate JSON key")
            result[key] = value
        return result

    def invalid(value):
        raise ValueError("Non-finite JSON: " + value)

    # Strict UTF-8 also rejects a BOM instead of silently normalizing bytes.
    value = json.loads(raw.decode("utf-8"), object_pairs_hook=unique, parse_constant=invalid)
    encode(value)  # Reject escaped lone surrogates and overflowing finite-number syntax.
    return value


def parts(value):
    require(text(value, 1024) and "\\" not in value, "Invalid relative path")
    result = value.split("/")
    require(
        all(p not in ("", ".", "..") and all(ord(c) >= 32 for c in p) for p in result),
        "Noncanonical or escaping path",
    )
    return result


class Files:
    """Walk directories using no-follow descriptors; reject special/hard-linked inputs."""

    def __init__(self, root):
        absolute = Path(os.path.abspath(root))
        fd = os.open("/", os.O_RDONLY | os.O_DIRECTORY)
        try:
            for part in absolute.parts[1:]:
                nxt = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=fd)
                os.close(fd)
                fd = nxt
        except BaseException:
            os.close(fd)
            raise
        self.fd = fd
        self.cache = {}
        self.total = 0

    def close(self):
        os.close(self.fd)

    def parent(self, value):
        components = parts(value)
        fd = os.dup(self.fd)
        try:
            for part in components[:-1]:
                nxt = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=fd)
                os.close(fd)
                fd = nxt
            return fd, components[-1]
        except BaseException:
            os.close(fd)
            raise

    def raw(self, binding):
        fields(binding, {"path", "sha256"})
        path, expected = binding["path"], binding["sha256"]
        parts(path)
        require(is_sha(expected), "Invalid SHA-256")
        if path in self.cache:
            raw = self.cache[path]
            require(digest(raw) == expected, "Conflicting file binding")
            return raw
        parent, name = self.parent(path)
        try:
            fd = os.open(name, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW, dir_fd=parent)
        finally:
            os.close(parent)
        try:
            before = os.fstat(fd)
            require(
                stat.S_ISREG(before.st_mode)
                and before.st_nlink == 1
                and 0 < before.st_size <= MAX_BYTES,
                "Input type, link count or byte budget",
            )
            with os.fdopen(fd, "rb", closefd=False) as stream:
                raw = stream.read(MAX_BYTES + 1)
            after = os.fstat(fd)

            def identity(s):
                return (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns)

            require(identity(before) == identity(after), "Input changed while reading")
        finally:
            os.close(fd)
        require(len(raw) <= MAX_BYTES and digest(raw) == expected, "Input SHA mismatch")
        self.total += len(raw)
        require(self.total <= MAX_TOTAL, "Total input byte budget")
        self.cache[path] = raw
        return raw

    def absent(self, value):
        # Missing directories are allowed; existing ancestors must remain plain.
        components = parts(value)
        fd = os.dup(self.fd)
        try:
            for index, name in enumerate(components):
                try:
                    metadata = os.stat(name, dir_fd=fd, follow_symlinks=False)
                except FileNotFoundError:
                    return
                require(index < len(components) - 1, "Pending output already exists")
                require(
                    stat.S_ISDIR(metadata.st_mode), "Pending output ancestor is not plain directory"
                )
                nxt = os.open(name, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=fd)
                os.close(fd)
                fd = nxt
        finally:
            os.close(fd)

    def recheck(self):
        prior = {path: digest(raw) for path, raw in self.cache.items()}
        self.cache = {}
        self.total = 0
        for path, expected in prior.items():
            self.raw({"path": path, "sha256": expected})

    def write_new(self, path, value):
        require(path not in self.cache, "Output collides with input")
        parent, name = self.parent(path)
        raw = encode(value)
        try:
            fd = os.open(
                name, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600, dir_fd=parent
            )
        finally:
            os.close(parent)
        with os.fdopen(fd, "wb") as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        return {"path": path, "sha256": digest(raw)}


def blocks(value):
    require(isinstance(value, list) and 0 < len(value) <= MAX_ITEMS, "Block inventory budget")
    seen = set()
    for block in value:
        fields(block, {"id", "page", "kind", "text", "protected_tokens"})
        require(text(block["id"], 128) and block["id"] not in seen, "Duplicate/invalid block ID")
        seen.add(block["id"])
        require(type(block["page"]) is int and block["page"] > 0, "Strict page integer required")
        require(block["kind"] == "text" and text(block["text"]), "Text-only preflight")
        tokens = block["protected_tokens"]
        require(isinstance(tokens, list) and len(tokens) <= 1000, "Protected token budget")
        require(
            all(text(t, 1000) and t in block["text"] for t in tokens), "Invalid protected token"
        )
        require(len(set(tokens)) == len(tokens), "Duplicate protected token")
    return value


def public_basis(files, binding):
    fields(binding, {"sources", "candidate"})
    source = parse(files.raw(binding["sources"]))
    fields(source, {"schema", "lp", "documents"})
    require(
        source["schema"] == "wmt24pp-source-documents-v1" and source["lp"] == "en-pt_BR",
        "Source locale/schema",
    )
    require(
        isinstance(source["documents"], list) and 0 < len(source["documents"]) <= MAX_ITEMS,
        "Document budget",
    )
    documents, eligible = {}, {}
    all_ids: set[int] = set()
    for document in source["documents"]:
        fields(document, {"document_id", "domain", "segments"})
        doc_id = document["document_id"]
        require(text(doc_id, 512) and doc_id not in documents, "Duplicate/invalid document ID")
        require(
            isinstance(document["domain"], str) and document["domain"] in DOMAINS, "Invalid domain"
        )
        segments = document["segments"]
        require(
            isinstance(segments, list) and 0 < len(segments) <= MAX_ITEMS, "Context segment budget"
        )
        documents[doc_id] = document
        for segment in segments:
            fields(segment, {"segment_id", "source", "source_sha256", "evaluate"})
            sid = segment["segment_id"]
            require(
                type(sid) is int and sid >= 0 and sid not in all_ids,
                "Duplicate/invalid source segment ID",
            )
            require(len(all_ids) < MAX_ITEMS, "Global source segment budget")
            all_ids.add(sid)
            require(
                text(segment["source"])
                and digest(segment["source"].encode()) == segment["source_sha256"],
                "Source text binding",
            )
            require(type(segment["evaluate"]) is bool, "Strict evaluate boolean")
            if segment["evaluate"]:
                eligible[sid] = (doc_id, segment)
    candidate = parse(files.raw(binding["candidate"]))
    fields(candidate, {"schema", "model", "segments"})
    require(
        candidate["schema"] == "wmt24pp-candidate-v1" and text(candidate["model"]),
        "Baseline schema",
    )
    require(
        isinstance(candidate["segments"], list) and 0 < len(candidate["segments"]) <= MAX_ITEMS,
        "Baseline budget",
    )
    expected_order = sorted(eligible)
    require(len(candidate["segments"]) == len(expected_order), "Baseline source coverage")
    for target, sid in zip(candidate["segments"], expected_order, strict=True):
        fields(target, {"segment_id", "document_id", "source_sha256", "target"})
        require(
            type(target["segment_id"]) is int and target["segment_id"] == sid, "Baseline ID order"
        )
        doc_id, segment = eligible[sid]
        require(
            target["document_id"] == doc_id and target["source_sha256"] == segment["source_sha256"],
            "Baseline source alignment",
        )
        require(text(target["target"]), "Baseline target required")
    return documents, eligible


def model_metadata(value):
    fields(value, {"identifier", "revision", "parameters"})
    for key in ("identifier", "revision"):
        item = value[key]
        require(
            item is None or (text(item, 512) and item == item.strip()), "Invalid model metadata"
        )
        require(
            item is None or item.casefold() not in PLACEHOLDERS,
            "Use null for unknown model/version",
        )
    require(
        isinstance(value["parameters"], dict) and len(encode(value["parameters"])) <= 20_000,
        "Parameter object budget",
    )
    return value["identifier"] is not None and value["revision"] is not None


def build(files, plan, tool_sha):
    fields(
        plan,
        {
            "schema",
            "run_id",
            "purpose",
            "source",
            "context",
            "inventory",
            "assignments",
            "public_basis",
            "models",
            "prompts",
            "pending_outputs",
        },
    )
    require(plan["schema"] == "translation-run-plan-v1", "Unsupported plan schema")
    require(
        isinstance(plan["run_id"], str)
        and re.fullmatch(r"[a-z0-9][a-z0-9-]{0,79}", plan["run_id"]),
        "Invalid run ID",
    )
    require(
        plan["purpose"] in ("public-regression-preparation", "controlled-stress"),
        "Diagnostic purpose required",
    )
    source = blocks(parse(files.raw(plan["source"])))
    context = parse(files.raw(plan["context"]))
    require(isinstance(context, list) and len(context) == len(source), "Context coverage")
    inventory = plan["inventory"]
    require(isinstance(inventory, list) and len(inventory) == len(source), "Inventory coverage")
    documents, eligible = (
        ({}, {}) if plan["public_basis"] is None else public_basis(files, plan["public_basis"])
    )
    require(
        (plan["purpose"] == "controlled-stress") == (plan["public_basis"] is None),
        "Purpose/basis mismatch",
    )
    public_ids, translate_ids = set(), []
    for block, ctx, item in zip(source, context, inventory, strict=True):
        fields(item, {"id", "scope", "segment_id", "action"})
        require(
            isinstance(ctx, dict) and ctx.get("id") == item["id"] == block["id"],
            "Source/context/inventory order",
        )
        require(item["action"] in ("translate", "carry-forward"), "Unknown action")
        if item["action"] == "translate":
            translate_ids.append(item["id"])
        if item["scope"] == "public":
            sid = item["segment_id"]
            require(
                type(sid) is int and sid in eligible and sid not in public_ids,
                "Invalid/reused public segment",
            )
            public_ids.add(sid)
            fields(ctx, {"id", "document_id", "domain", "source_document"})
            doc_id, segment = eligible[sid]
            require(
                ctx["document_id"] == doc_id
                and same_json(ctx["source_document"], documents[doc_id])
                and ctx["domain"] == documents[doc_id]["domain"],
                "Context differs from complete source document",
            )
            require(block["text"] == segment["source"], "Block differs from bound public source")
            require(item["action"] == "translate", "Selected public source must be translated")
        else:
            require(
                item["scope"] == "external-control" and item["segment_id"] is None,
                "External controls cannot claim public IDs",
            )
            fields(ctx, {"id", "source_document"})
            fields(ctx["source_document"], {"segments", "domain"})
            require(
                ctx["source_document"]
                == {"domain": "synthetic control", "segments": [{"source": block["text"]}]},
                "Control context must be exact and source-only",
            )
    fields(plan["assignments"], ROLES)
    fields(plan["prompts"], ROLES)
    fields(plan["models"], ROLES)
    role_bindings = []
    versions = {}
    for role in sorted(ROLES):
        assignment = plan["assignments"][role]
        fields(assignment, {"source", "context", "ids"})
        ids = assignment["ids"]
        expected = translate_ids if role == "tradutor" else [b["id"] for b in source]
        require(
            isinstance(ids, list) and ids == expected and len(ids) > 0,
            "Role assignment coverage/order",
        )
        selected = set(ids)
        child = blocks(parse(files.raw(assignment["source"])))
        child_context = parse(files.raw(assignment["context"]))
        require(
            same_json(child, [b for b in source if b["id"] in selected]),
            "Assigned source projection mismatch",
        )
        require(
            same_json(child_context, [c for c in context if c["id"] in selected]),
            "Assigned context projection mismatch",
        )
        raw_prompt = files.raw(plan["prompts"][role])
        require(text(raw_prompt.decode("utf-8")), "Nonempty UTF-8 prompt required")
        versions[role] = model_metadata(plan["models"][role])
        role_bindings.append(
            {
                "role": role,
                **assignment,
                "cardinality": len(ids),
                "projection": "ordered parent selection by id",
                "prompt": plan["prompts"][role],
                "model": plan["models"][role],
            }
        )
    outputs = plan["pending_outputs"]
    require(
        isinstance(outputs, list) and 0 < len(outputs) <= 10, "Pending output inventory required"
    )
    for path in outputs:
        parts(path)
        require(
            all(
                path != inp and not inp.startswith(path + "/") and not path.startswith(inp + "/")
                for inp in files.cache
            ),
            "Pending output collides with input",
        )
    require(len(set(outputs)) == len(outputs), "Duplicate pending output")
    require(
        all(a == b or not b.startswith(a + "/") for a in outputs for b in outputs),
        "Overlapping pending outputs",
    )
    public_count = len(public_ids)
    return {
        "schema": "translation-run-input-freeze-v1",
        "run_id": plan["run_id"],
        "purpose": plan["purpose"],
        "tool_sha256": tool_sha,
        "files": [
            {"path": path, "sha256": digest(raw)} for path, raw in sorted(files.cache.items())
        ],
        "source": plan["source"],
        "context": plan["context"],
        "assignments": role_bindings,
        "derived_counts": {
            "review_blocks": len(source),
            "public_selected": public_count,
            "external_controls": len(source) - public_count,
            "to_translate": len(translate_ids),
            "carry_forward": len(source) - len(translate_ids),
            "public_baseline": len(eligible),
            "public_unchanged_expected": len(eligible) - public_count,
        },
        "model_versions_declared": versions,
        "all_model_versions_declared": all(versions.values()),
        "pending_outputs": outputs,
        "chronology_authenticated": False,
        "model_identity_authenticated": False,
        "human_review": False,
        "semantic_fidelity_proven": False,
        "production_approval": False,
        "corpus_approval": False,
    }


def run(root, plan_path, plan_sha, tool_sha, output, freeze_path=None, freeze_sha=None):
    require(
        is_sha(tool_sha) and digest(Path(__file__).read_bytes()) == tool_sha,
        "Trusted tool SHA mismatch",
    )
    files = Files(root)
    try:
        plan_binding = {"path": plan_path, "sha256": plan_sha}
        plan = parse(files.raw(plan_binding))
        current = build(files, plan, tool_sha)
        require(
            output not in current["pending_outputs"], "Receipt cannot be a pending model output"
        )
        if freeze_path is None:
            for path in current["pending_outputs"]:
                files.absent(path)
            current["pending_locations_absent_at_freeze"] = True
            current["plan"] = plan_binding
            files.recheck()
            result = current
        else:
            binding = {"path": freeze_path, "sha256": freeze_sha}
            frozen = parse(files.raw(binding))
            expected = {**current, "pending_locations_absent_at_freeze": True, "plan": plan_binding}
            require(
                same_json(frozen, expected), "Frozen manifest differs from recomputed plan/bindings"
            )
            files.recheck()
            result = {
                "schema": "translation-run-preflight-check-v1",
                "status": "INPUT_BINDINGS_VERIFIED",
                "run_id": current["run_id"],
                "freeze": binding,
                "plan": plan_binding,
                "derived_counts": current["derived_counts"],
                "all_model_versions_declared": current["all_model_versions_declared"],
                "chronology_authenticated": False,
                "model_identity_authenticated": False,
                "semantic_fidelity_proven": False,
                "production_approval": False,
                "corpus_approval": False,
            }
        require(
            all(
                not output.startswith(p + "/") and not p.startswith(output + "/")
                for p in current["pending_outputs"]
            ),
            "Receipt overlaps pending output",
        )
        receipt = files.write_new(output, result)
        return {
            "receipt": receipt,
            "status": "INPUTS_FROZEN" if freeze_path is None else result["status"],
            "derived_counts": current["derived_counts"],
            "all_model_versions_declared": current["all_model_versions_declared"],
        }
    finally:
        files.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("freeze", "verify"))
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--plan", required=True)
    parser.add_argument("--plan-sha256", required=True)
    parser.add_argument("--tool-sha256", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--freeze")
    parser.add_argument("--freeze-sha256")
    args = parser.parse_args()
    try:
        require(
            (args.command == "verify")
            == (args.freeze is not None and args.freeze_sha256 is not None),
            "Verify requires freeze path and trusted SHA; freeze accepts neither",
        )
        require(
            args.command != "freeze" or (args.freeze is None and args.freeze_sha256 is None),
            "Unexpected freeze argument",
        )
        result = run(
            args.root,
            args.plan,
            args.plan_sha256,
            args.tool_sha256,
            args.output,
            args.freeze,
            args.freeze_sha256,
        )
        print(json.dumps(result, ensure_ascii=False, allow_nan=False))
        return 0
    except (ValueError, OSError, TypeError, RecursionError) as exc:
        print(json.dumps({"status": "REJECTED", "error": str(exc)}))
        return 2


if __name__ == "__main__":
    sys.exit(main())
