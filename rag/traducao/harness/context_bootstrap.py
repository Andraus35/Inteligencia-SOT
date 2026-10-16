"""Validate the readonly delivered snapshot before an authorized child command.

A delivery receipt describes wrapper verification, never model comprehension.
"""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


def encode(value):
    return (
        json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False) + "\n"
    ).encode()


def require(value, message):
    if not value:
        raise ValueError(message)


def parse(raw):
    def pairs(items):
        result = {}
        for key, value in items:
            require(key not in result, "Duplicate context key")
            result[key] = value
        return result

    return json.loads(
        raw.decode(),
        object_pairs_hook=pairs,
        parse_constant=lambda _: (_ for _ in ()).throw(ValueError("Nonfinite context")),
    )


def proof(context):
    envelope = context["continuity"]
    snapshot = envelope["snapshot"]
    actual = hashlib.sha256(encode(snapshot)).hexdigest()
    require(
        actual == envelope["fingerprint"] and snapshot["schema"] == "project-context-snapshot-v1",
        "Snapshot identity mismatch",
    )
    require(
        snapshot["role"] == context["role"] and snapshot["scope"] == "rag/traducao",
        "Wrong context role/scope",
    )
    require(
        snapshot.get("cognitive_reading_proven") is False
        and snapshot.get("production_approval") is False,
        "Invalid context assurance",
    )
    require(re.fullmatch(r"[a-f0-9]{64}", envelope["nonce"]), "Invalid delivery challenge")
    documents = snapshot["documents"]
    require(isinstance(documents, dict) and 1 <= len(documents) <= 128, "Context document budget")
    for name, value in documents.items():
        require(
            isinstance(name, str) and isinstance(value, dict) and set(value) == {"text", "sha256"},
            "Document shape",
        )
        require(
            isinstance(value["text"], str)
            and hashlib.sha256(value["text"].encode()).hexdigest() == value["sha256"],
            "Document checksum mismatch",
        )
    local = {
        "AGENTS.md": context["instructions"],
        "README-HARNESS.md": context["manual"],
        **context["masters"],
    }
    for name, text in local.items():
        require(documents["rag/traducao/" + name]["text"] == text, "Local instruction drift")
    for name, text in context["project_governance"]["documents"].items():
        require(documents[name]["text"] == text, "General context drift")
    for name, text in context["agent_contract"]["documents"].items():
        require(documents["rag/traducao/" + name]["text"] == text, "Role contract drift")
    return {
        "schema": "bootstrap-context-delivery-v1",
        "role": context["role"],
        "run_id": context["run_id"],
        "fingerprint": actual,
        "nonce": envelope["nonce"],
        "document_sha256": {name: value["sha256"] for name, value in documents.items()},
        "verified_before_child": True,
        "cognitive_reading_proven": False,
    }


def main():
    try:
        require(len(sys.argv) > 2 and sys.argv[1] == "--", "Child command required")
        path = Path(os.environ["TRANSLATION_CONTEXT"])
        require(
            not path.is_symlink() and path.is_file() and path.stat().st_size <= 8_000_000,
            "Invalid context file",
        )
        context = parse(path.read_bytes())
        receipt = proof(context)
        target = Path("/scratch/context-delivery.json")
        with tempfile.NamedTemporaryFile(
            dir=target.parent, prefix=".delivery-", delete=False
        ) as stream:
            temporary = Path(stream.name)
            try:
                stream.write(encode(receipt))
                stream.flush()
                os.fsync(stream.fileno())
                os.replace(temporary, target)
            finally:
                temporary.unlink(missing_ok=True)
        return subprocess.run(sys.argv[2:], check=False).returncode
    except (ValueError, OSError, KeyError, TypeError, subprocess.SubprocessError) as error:
        print("Context bootstrap refused: " + str(error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
