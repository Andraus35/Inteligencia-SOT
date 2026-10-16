"""Owned miniature Git repositories for context controls; no book data."""

import importlib.util
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def load(name):
    spec = importlib.util.spec_from_file_location("test_" + name, ROOT / "scripts" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


c = load("context_guard")
i = load("context_impact")


def run(root, *args):
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, check=True).stdout


def project(root):
    root.mkdir(parents=True, exist_ok=True)
    run(root, "init", "-q")
    run(root, "config", "user.name", "Synthetic Context Test")
    run(root, "config", "user.email", "synthetic@example.invalid")
    names = [
        "AGENTS.md",
        "ROADMAP.md",
        "CATÁLOGO.md",
        "atomic-spec.md",
        "docs/HANDOFF-ATUAL.md",
        "docs/spec.md",
    ]
    for name in names:
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("# Synthetic " + name + "\n\nInitial useful context.\n")
    for name in ["scripts/context_guard.py", "scripts/context_impact.py"]:
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes((ROOT / name).read_bytes())
    (root / "source.json").write_bytes(
        c.encode({"max_agents": 3, "roles": ["coordenador", "tradutor", "auditor"]})
    )
    (root / "code.py").write_text("VALUE = 1\n")
    cfg = {
        "schema": "project-context-policy-v1",
        "documents": names[:5],
        "local_documents": [],
        "fact_sources": {"max_agents": {"path": "source.json", "keys": ["max_agents"]}},
        "consumers": [{"path": name, "facts": ["max_agents"]} for name in names],
        "relations": [
            {"source": "ROADMAP.md", "kind": "dependsOn", "target": "docs/HANDOFF-ATUAL.md"},
            {"source": "code.py", "kind": "specifiedBy", "target": "docs/spec.md"},
        ],
        "impact_rules": [
            {"patterns": ["*"], "documents": ["docs/HANDOFF-ATUAL.md"]},
            {"patterns": ["code.py"], "documents": ["ROADMAP.md"]},
        ],
    }
    (root / c.POLICY).write_bytes(c.encode(cfg))
    c.sync(root)
    run(root, "add", ".")
    run(root, "commit", "-qm", "Owned synthetic baseline")
    return root


def delivered(root, session="test-session", emit=None):
    output = []
    receipt = c.deliver(root, session, emit=emit or output.append)
    return receipt, output


def update(root, name, body="\nDocumented synthetic behavior change.\n"):
    path = root / name
    path.write_text(path.read_text() + body)
    run(root, "add", "--", name)
