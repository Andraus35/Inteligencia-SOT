"""Inspect technical Git objects before publication; never authenticates human approval."""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
from pathlib import Path
import subprocess
import sys

SPEC = importlib.util.spec_from_file_location(
    "publication_context", Path(__file__).with_name("context_guard.py")
)
assert SPEC is not None and SPEC.loader is not None
c = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(c)
ROOT = Path(__file__).absolute().parents[1]
DESTINATION = "https://github.com/Andraus35/Inteligencia-SOT.git"
SUFFIXES = {
    ".md",
    ".py",
    ".json",
    ".toml",
    ".yaml",
    ".yml",
    ".lock",
    ".in",
    ".sh",
    ".txt",
    ".csv",
    ".js",
    ".mjs",
    ".cjs",
    ".ts",
    ".sha256",
    ".gitignore",
    ".dockerignore",
    ".gitkeep",
}
NAMES = {
    "AGENTS.md",
    "Makefile",
    "Dockerfile",
    "LICENSE",
    "LICENSE.md",
    "NOTICE",
    "NOTICE.md",
    ".gitignore",
    ".dockerignore",
    ".gitkeep",
    "uv.lock",
}
PRIVATE = {
    "input",
    "runs",
    "work",
    ".cache",
    ".venv",
    ".git",
    ".codex",
    ".config",
    ".kube",
    ".docker",
    ".ssh",
    ".aws",
    ".gnupg",
    "__pycache__",
    ".harness-eval",
}


def inspect(name, mode, raw):
    c.relative(name)
    path = Path(name)
    # Empty placeholders preserve the intended private directory structure only.
    placeholder = name in {"rag/traducao/input/.gitkeep", "rag/traducao/runs/.gitkeep"} and raw in {
        b"",
        b"\n",
    }
    c.require(mode in {"100644", "100755"}, "Publication: symlink/submodule forbidden: " + name)
    c.require(
        not any(p in PRIVATE for p in path.parts) or placeholder,
        "Publication: private path: " + name,
    )
    c.require(
        not path.name.startswith(".env")
        and path.name not in {"auth.json", "credentials.json", ".credentials.json", "hosts.yml"},
        "Publication: credential/environment file forbidden",
    )
    c.require(
        path.suffix.lower() in SUFFIXES or path.name in NAMES or path.name == "UPSTREAM-LICENSE",
        "Publication: unclassified file: " + name,
    )
    c.require(
        len(raw) <= 2_000_000 and b"\0" not in raw, "Publication: binary/oversize file: " + name
    )
    c.require(b"%PDF-" not in raw[:1024], "Publication: PDF signature: " + name)
    c.require(
        not re.search(
            rb"(?m)^-----BEGIN (?:RSA |OPENSSH |EC |ENCRYPTED )?PRIVATE KEY-----\s*$", raw
        ),
        "Publication: private key: " + name,
    )
    raw.decode("utf-8")


def scan(root, revision=None):
    if revision is None:
        rows = c.git(root, "ls-files", "--stage", "-z")
    else:
        rows = c.git(root, "ls-tree", "-rz", revision)
    count = 0
    for row in rows.split(b"\0"):
        if not row:
            continue
        header, name = row.split(b"\t", 1)
        fields = header.decode().split()
        mode, oid = (fields[0], fields[1]) if revision is None else (fields[0], fields[2])
        if revision is None:
            c.require(fields[2] == "0", "Publication: unmerged index")
        # Refuse exotic modes before asking Git to materialize their object.
        c.require(mode in {"100644", "100755"}, "Publication: nonregular object")
        c.require(
            int(c.git(root, "cat-file", "-s", oid)) <= 2_000_000, "Publication: object byte budget"
        )
        inspect(name.decode(), mode, c.git(root, "cat-file", "blob", oid))
        count += 1
    return count


def check_range(root, base, tip="HEAD"):
    c.require(
        c.git(root, "merge-base", base, tip).strip() == c.git(root, "rev-parse", base).strip(),
        "Publication: base must be ancestor",
    )
    commits = c.git(root, "rev-list", "--reverse", base + ".." + tip).decode().splitlines()
    c.require(len(commits) <= 128, "Publication: commit budget")
    for commit in commits:
        c.require(
            len(c.git(root, "rev-list", "--parents", "-n", "1", commit).split()) == 2,
            "Publication: linear history required",
        )
        scan(root, commit)
    return {
        "schema": "technical-publication-check-v1",
        "passed": True,
        "base": base,
        "tip": tip,
        "commits": commits,
        "secret_detection_exhaustive": False,
        "server_protection_enforced": False,
    }


def destination(root):
    c.require(
        c.git(root, "remote", "get-url", "origin").decode().strip() == DESTINATION,
        "Publication: unexpected destination",
    )
    c.require(
        c.git(root, "remote", "get-url", "--push", "--all", "origin").decode().splitlines()
        == [DESTINATION],
        "Publication: unexpected effective push destination",
    )


def publish(root):
    destination(root)
    c.require(
        c.git(root, "branch", "--show-current").strip() in {b"main", b"work"},
        "Publication: unexpected branch",
    )
    c.require(
        not c.git(root, "status", "--porcelain").strip(),
        "Publication: commit reviewed changes first",
    )
    document = c.parse(c.read(c.safe(root, "rag/traducao/documento-ativo.json")))
    c.require(
        document["code_repository_visibility_user_choice"] == "public"
        and document["document_data_publication_allowed"] is False,
        "Publication: scope differs",
    )
    result = subprocess.run(
        ["gh", "repo", "view", "Andraus35/Inteligencia-SOT", "--json", "isPrivate"],
        capture_output=True,
        check=True,
        timeout=30,
    )
    c.require(
        c.parse(result.stdout)["isPrivate"] is False,
        "Publication: visibility differs; no automatic change",
    )
    c.git(root, "fetch", "--no-tags", "origin", "main")
    head = c.git(root, "rev-parse", "HEAD").decode().strip()
    base = c.git(root, "rev-parse", "origin/main").decode().strip()
    receipt = check_range(root, base, head)
    for command in (
        [sys.executable, "-B", "scripts/project_progress.py", "check", "--base", base],
        [sys.executable, "-B", "scripts/context_impact.py", "ci"],
        [sys.executable, "-B", "rag/traducao/harness/harness.py", "selfcheck"],
    ):
        subprocess.run(command, cwd=root, check=True, timeout=120)
    # Exact reviewed object, regular fast-forward push; no shell or force option.
    c.require(
        c.git(root, "rev-parse", "HEAD").decode().strip() == head
        and not c.git(root, "status", "--porcelain").strip(),
        "Publication: checkout changed during verification",
    )
    destination(root)
    c.git(root, "push", DESTINATION, head + ":refs/heads/main")
    return receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["check", "range", "publish"])
    parser.add_argument("--base", default="origin/main")
    args = parser.parse_args()
    try:
        value = (
            {"passed": True, "technical_files": scan(ROOT)}
            if args.action == "check"
            else check_range(ROOT, args.base)
            if args.action == "range"
            else publish(ROOT)
        )
        print(json.dumps(value, ensure_ascii=False, indent=2))
        return 0
    except (ValueError, OSError, subprocess.SubprocessError, KeyError) as error:
        print("Publication refused: " + str(error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
