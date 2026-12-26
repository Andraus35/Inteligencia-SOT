"""Index/commit-bound documentation impact gate; no semantic approval strings."""

from __future__ import annotations

import argparse
import fnmatch
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys

PATH = Path(__file__).with_name("context_guard.py")
SPEC = importlib.util.spec_from_file_location("impact_context_guard", PATH)
assert SPEC is not None and SPEC.loader is not None
c = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(c)
ROOT = PATH.parent.parent
RECEIPT = "docs/context-impact.json"


def commit_id(root, value):
    c.require(
        isinstance(value, str) and re.fullmatch(r"[0-9a-f]{40,64}", value),
        "Full base commit required",
    )
    return c.git(root, "rev-parse", "--verify", value + "^{commit}").decode().strip()


def tree_reader(root, revision=None):
    def reader(name):
        c.relative(name)
        if revision is None:
            entries = c.git(root, "ls-files", "--stage", "-z", "--", ":(literal)" + name)
            if not entries:
                return None
            parts = entries.rstrip(b"\0").split(b"\t", 1)
            c.require(len(parts) == 2 and parts[1].decode() == name, "Ambiguous index entry")
            mode, oid, stage = parts[0].decode().split()
            c.require(
                mode in {"100644", "100755"} and stage == "0", "Nonregular/unmerged index blob"
            )
        else:
            entries = c.git(root, "ls-tree", "-z", revision, "--", name)
            if not entries:
                return None
            parts = entries.rstrip(b"\0").split(b"\t", 1)
            c.require(len(parts) == 2 and parts[1].decode() == name, "Ambiguous tree entry")
            mode, kind, oid = parts[0].decode().split()
            c.require(mode in {"100644", "100755"} and kind == "blob", "Nonregular committed blob")
        raw = c.git(root, "cat-file", "blob", oid)
        c.require(len(raw) <= c.MAX_FILE, "Index file byte budget")
        return raw

    return reader


def required_read(reader, name):
    raw = reader(name)
    c.require(raw is not None, "Missing staged/committed file: " + name)
    return raw


def file_mode(root, name, revision=None):
    raw = (
        c.git(root, "ls-files", "--stage", "-z", "--", ":(literal)" + name)
        if revision is None
        else c.git(root, "ls-tree", "-z", revision, "--", name)
    )
    return raw.split(b" ", 1)[0].decode() if raw else None


def isolated_prefixes(cfg):
    """Corpus subtrees whose exclusive changes carry no host continuity obligation."""
    value = cfg.get("isolated_prefixes", [])
    c.require(isinstance(value, list) and len(value) <= 8, "Invalid isolated prefixes")
    for prefix in value:
        c.require(
            isinstance(prefix, str)
            and prefix.startswith("corpus/")
            and prefix != "corpus/"
            and prefix.endswith("/"),
            "Unsafe isolated prefix",
        )
        c.relative(prefix[:-1])
    return tuple(value)


def isolated_drift_commits(cfg):
    """Exact commits whose receipt may differ only in entries under isolated prefixes."""
    value = cfg.get("isolated_drift_commits", [])
    c.require(isinstance(value, list) and len(value) <= 4, "Invalid drift commit list")
    for item in value:
        c.require(
            isinstance(item, str) and re.fullmatch(r"[0-9a-f]{40}", item),
            "Drift exception requires a full commit",
        )
    return frozenset(value)


def outside(receipt, prefixes):
    """The receipt without the change entries that live under isolated prefixes."""
    changes = [x for x in receipt["changes"] if not x["path"].startswith(prefixes)]
    return {**receipt, "changes": changes}


def changed_names(root, base, revision=None):
    args = ["diff", "--name-only", "-z", "--no-renames"]
    args += ["--cached", base] if revision is None else [base, revision]
    return [n.decode("utf-8") for n in c.git(root, *args, "--").split(b"\0") if n]


def isolated(root, base, revision, prefixes):
    """Only a nonempty diff wholly inside the prefixes is isolated."""
    names = changed_names(root, base, revision)
    return bool(names) and all(name.startswith(prefixes) for name in names)


def subject_changes(root, base, revision=None):
    names = changed_names(root, base, revision)
    before, after = tree_reader(root, base), tree_reader(root, revision)
    result = []
    for name in sorted(names):
        c.relative(name)
        if name == RECEIPT:
            continue
        first, second = before(name), after(name)
        result.append(
            {
                "path": name,
                "before_sha256": None if first is None else c.digest(first),
                "after_sha256": None if second is None else c.digest(second),
                "before_mode": file_mode(root, name, base),
                "after_mode": file_mode(root, name, revision),
            }
        )
    return result


def prose(raw):
    if raw is None:
        return ""
    text = raw.decode("utf-8")
    c.require(
        text.count(c.START) == text.count(c.END) and text.count(c.START) <= 1,
        "Invalid managed prose framing",
    )
    text = re.sub(re.escape(c.START) + ".*?" + re.escape(c.END), "", text, flags=re.S)
    return re.sub(r"\s+", "", text)


def calculate(root, base, revision=None):
    base = commit_id(root, base)
    reader = tree_reader(root, revision)

    def read(name):
        return required_read(reader, name)

    cfg = c.policy(root, read)
    symmetry = c.symmetry(root, read)
    changes = subject_changes(root, base, revision)
    c.require(changes, "No subject changes; standalone receipt cannot certify work")
    changed = {item["path"] for item in changes}
    before = tree_reader(root, base)
    previous_raw = before(c.POLICY)
    configs = [cfg]
    if previous_raw is not None:
        previous = c.policy(root, lambda name: required_read(before, name))
        c.require(
            previous.get("introduced_after") == cfg.get("introduced_after"),
            "Continuity introduction anchor cannot be reassigned",
        )
        configs.append(previous)
    # A candidate cannot remove its own obligations in the same diff.
    rules = [rule for config in configs for rule in config["impact_rules"]]
    edges = [edge for config in configs for edge in config["relations"]]
    required = set()
    for item in changes:
        matches = [
            rule
            for rule in rules
            if any(fnmatch.fnmatchcase(item["path"], p) for p in rule["patterns"])
        ]
        c.require(matches, "Unclassified change: " + item["path"])
        for rule in matches:
            required.update(rule["documents"])
    # Relations are canonical; propagate dependency consumers and code→spec/test obligations.
    impacted = set(changed)
    while True:
        expanded = set(impacted)
        for edge in edges:
            if edge["kind"] == "dependsOn" and edge["target"] in impacted:
                expanded.add(edge["source"])
            elif edge["kind"] in {"specifiedBy", "verifiedBy"} and edge["source"] in impacted:
                expanded.add(edge["target"])
        if expanded == impacted:
            break
        impacted = expanded
    required.update(path for path in impacted if path.endswith(".md"))
    # Every directly affected spec/test endpoint must change as well.
    for edge in edges:
        if edge["kind"] in {"specifiedBy", "verifiedBy"} and edge["source"] in changed:
            required.add(edge["target"])
    updates = []
    for name in sorted(required):
        c.relative(name)
        after = reader(name)
        c.require(name in changed and after is not None, "Required impact update missing: " + name)
        if name.endswith(".md"):
            c.require(
                prose(after) and prose(after) != prose(before(name)),
                "Whitespace/generated-only update: " + name,
            )
        updates.append(name)
    return {
        "schema": "context-impact-receipt-v1",
        "base_commit": base,
        "changes": changes,
        "required_updates": updates,
        "policy_sha256": c.digest(read(c.POLICY)),
        "context_engine_sha256": c.digest(read("scripts/context_guard.py")),
        "impact_engine_sha256": c.digest(read("scripts/context_impact.py")),
        "symmetry_sha256": c.digest(c.encode(symmetry)),
        "semantic_coherence_proven": False,
        "human_approval_authenticated": False,
    }


def seal(root):
    base = c.git(root, "rev-parse", "HEAD").decode().strip()
    result = calculate(root, base)
    c.atomic(root, RECEIPT, c.encode(result))
    c.git(root, "add", "--", RECEIPT)
    return result


def verify(root, revision=None, prefixes=None, drift=frozenset()):
    """Require the exact receipt, except for diffs confined to isolated corpus prefixes."""
    if revision is None:
        base = c.git(root, "rev-parse", "HEAD").decode().strip()
    else:
        revision = commit_id(root, revision)
        parents = c.git(root, "rev-list", "--parents", "-n", "1", revision).decode().split()
        c.require(
            len(parents) == 2,
            "Impact validation requires one parent; merge needs explicit integration commit",
        )
        base = parents[1]
    if prefixes is None:
        reader = tree_reader(root, revision)
        prefixes = isolated_prefixes(c.policy(root, lambda name: required_read(reader, name)))
    if prefixes and isolated(root, base, revision, prefixes):
        return {
            "base_commit": base,
            "changes": changed_names(root, base, revision),
            "required_updates": [],
            "isolated": True,
        }
    actual = c.parse(required_read(tree_reader(root, revision), RECEIPT))
    expected = calculate(root, base, revision)
    tolerated = (
        revision in drift
        and bool(prefixes)
        and outside(actual, prefixes) == outside(expected, prefixes)
    )
    c.require(
        actual == expected or tolerated,
        "Impact receipt stale/forged; regenerate from exact staged diff",
    )
    return actual


def verify_history(root, revision=None):
    """Validate each introduced first-parent commit, never just the final receipt."""
    revision = commit_id(root, revision or c.git(root, "rev-parse", "HEAD").decode().strip())
    cfg = c.policy(root, lambda name: required_read(tree_reader(root, revision), name))
    anchor = commit_id(root, cfg["introduced_after"])
    c.require(tree_reader(root, anchor)(c.POLICY) is None, "Anchor already contains context policy")
    ancestry = c.git(root, "rev-list", "--first-parent", revision).decode().splitlines()
    c.require(
        anchor in ancestry and anchor != revision,
        "Anchor must precede revision on first-parent chain",
    )
    commits = list(reversed(ancestry[: ancestry.index(anchor)]))
    # The tip policy decides isolation for the whole chain, including older parents.
    prefixes = isolated_prefixes(cfg)
    drift = isolated_drift_commits(cfg)
    results = [verify(root, commit, prefixes, drift) for commit in commits]
    return {"commits": commits, "results": results}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("action", choices=["seal", "check", "ci"])
    cli.add_argument("--commit")
    args = cli.parse_args()
    try:
        value = (
            seal(ROOT)
            if args.action == "seal"
            else verify_history(ROOT, args.commit)
            if args.action == "ci"
            else verify(ROOT)
        )
        print(
            json.dumps(
                {
                    "status": "STRUCTURAL_CONSTRAINTS_PASSED",
                    "changes": sum(len(item["changes"]) for item in value["results"])
                    if args.action == "ci"
                    else len(value["changes"]),
                    "verified_commits": value.get("commits", []),
                    "required_updates": sorted(
                        {name for item in value["results"] for name in item["required_updates"]}
                    )
                    if args.action == "ci"
                    else value["required_updates"],
                    "semantic_coherence_proven": False,
                },
                ensure_ascii=False,
            )
        )
        return 0
    except (ValueError, OSError, KeyError, TypeError, subprocess.SubprocessError) as error:
        print("Impact refused: " + str(error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
