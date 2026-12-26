"""Exact staged effects and structural document closure, independent of worktree."""

from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).parent))
fixture = __import__("context_fixture")
c, i, project, run, update = fixture.c, fixture.i, fixture.project, fixture.run, fixture.update
sys.path.pop(0)


@pytest.fixture
def repo(tmp_path):
    return project(tmp_path / "repo")


def ready(repo):
    update(repo, "code.py", "\nVALUE = 2\n")
    for name in ["ROADMAP.md", "docs/spec.md", "docs/HANDOFF-ATUAL.md"]:
        update(repo, name)
    return i.seal(repo)


def test_staged_commit_receipt_roundtrip(repo):
    value = ready(repo)
    assert i.verify(repo) == value
    run(repo, "commit", "-qm", "Owned change with documentation")
    assert i.verify(repo, run(repo, "rev-parse", "HEAD").decode().strip()) == value


@pytest.mark.parametrize(
    "kind",
    [
        "worktree-only-doc",
        "blank-doc",
        "managed-only-doc",
        "missing-doc",
        "postseal-content",
        "postseal-mode",
        "postseal-receipt",
        "postseal-rename",
        "postseal-delete",
        "symlink",
        "changed-head",
    ],
)
def test_impact_bypasses_refused(repo, kind):
    if kind.startswith("postseal") or kind == "changed-head":
        ready(repo)
    else:
        update(repo, "code.py")
        update(repo, "ROADMAP.md")
        update(repo, "docs/HANDOFF-ATUAL.md")
        if kind == "worktree-only-doc":
            (repo / "docs/spec.md").write_text(
                (repo / "docs/spec.md").read_text() + "\nUnstaged update\n"
            )
        elif kind == "blank-doc":
            update(repo, "docs/spec.md", "\n \t\n")
        elif kind == "managed-only-doc":
            path = repo / "docs/spec.md"
            path.write_text(path.read_text().replace('"facts"', '"facts" '))
            run(repo, "add", ".")
        elif kind == "symlink":
            path = repo / "docs/spec.md"
            path.unlink()
            path.symlink_to(repo / "ROADMAP.md")
            run(repo, "add", ".")
    if kind == "postseal-content":
        update(repo, "code.py", "\nVALUE = 3\n")
    elif kind == "postseal-mode":
        run(repo, "update-index", "--chmod=+x", "code.py")
    elif kind == "postseal-receipt":
        path = repo / i.RECEIPT
        value = c.parse(path.read_bytes())
        value["required_updates"] = []
        path.write_bytes(c.encode(value))
        run(repo, "add", i.RECEIPT)
    elif kind == "postseal-rename":
        run(repo, "mv", "code.py", "renamed.py")
    elif kind == "postseal-delete":
        (repo / "code.py").unlink()
        run(repo, "add", "--", "code.py")
    elif kind == "changed-head":
        run(repo, "commit", "--allow-empty", "-qm", "Changed base")
    with pytest.raises((ValueError, OSError)):
        i.verify(repo) if kind.startswith("postseal") or kind == "changed-head" else i.seal(repo)


def test_unstaged_mutations_do_not_validate_or_corrupt_staged_snapshot(repo):
    value = ready(repo)
    (repo / c.POLICY).write_text("not JSON in worktree")
    (repo / "code.py").write_text("Different unstaged contents")
    assert i.verify(repo) == value


@pytest.mark.parametrize("kind", ["rules", "relations", "anchor"])
def test_candidate_policy_cannot_erase_its_own_obligations(repo, kind):
    cfg = c.parse((repo / c.POLICY).read_bytes())
    if kind == "rules":
        cfg["impact_rules"] = [{"patterns": ["*"], "documents": []}]
        update(repo, "code.py")
    elif kind == "relations":
        cfg["relations"] = []
        update(repo, "code.py")
        update(repo, "ROADMAP.md")
        update(repo, "docs/HANDOFF-ATUAL.md")
    else:
        cfg["introduced_after"] = run(repo, "rev-parse", "HEAD").decode().strip()
    (repo / c.POLICY).write_bytes(c.encode(cfg))
    c.sync(repo)
    run(repo, "add", ".")
    with pytest.raises(ValueError):
        i.seal(repo)


def test_history_cannot_hide_an_unsealed_predecessor(repo):
    # Recreate an owned pre-feature parent; then a properly sealed introduction.
    run(repo, "rm", "--cached", c.POLICY)
    run(repo, "commit", "-qm", "Owned pre-feature anchor")
    anchor = run(repo, "rev-parse", "HEAD").decode().strip()
    cfg = c.parse((repo / c.POLICY).read_bytes())
    cfg["introduced_after"] = anchor
    (repo / c.POLICY).write_bytes(c.encode(cfg))
    update(repo, "docs/HANDOFF-ATUAL.md")
    update(repo, "ROADMAP.md")
    run(repo, "add", c.POLICY)
    i.seal(repo)
    run(repo, "commit", "-qm", "Sealed introduction")
    assert len(i.verify_history(repo)["commits"]) == 1
    (repo / "ordinary.py").write_text("UNSEALED = True\n")
    run(repo, "add", "ordinary.py")
    run(repo, "commit", "-qm", "Unsealed predecessor")
    update(repo, "ordinary.py", "NEXT = True\n")
    update(repo, "docs/HANDOFF-ATUAL.md")
    update(repo, "ROADMAP.md")
    i.seal(repo)
    run(repo, "commit", "-qm", "Valid final receipt")
    head = run(repo, "rev-parse", "HEAD").decode().strip()
    assert i.verify(repo, head)
    with pytest.raises(ValueError):
        i.verify_history(repo, head)


PREFIX = "corpus/SYNTHETIC/"


def isolate(repo):
    """Commit a sealed policy declaring an isolated prefix on top of a pre-feature anchor."""
    run(repo, "rm", "-q", "--cached", c.POLICY)
    run(repo, "commit", "-qm", "Owned pre-feature anchor")
    cfg = c.parse((repo / c.POLICY).read_bytes())
    cfg["introduced_after"] = run(repo, "rev-parse", "HEAD").decode().strip()
    cfg["isolated_prefixes"] = [PREFIX]
    (repo / c.POLICY).write_bytes(c.encode(cfg))
    update(repo, "docs/HANDOFF-ATUAL.md")
    update(repo, "ROADMAP.md")
    run(repo, "add", c.POLICY)
    i.seal(repo)
    run(repo, "commit", "-qm", "Sealed isolation policy")


def add(repo, *names):
    for name in names:
        path = repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("Synthetic research note\n")
        run(repo, "add", "--", name)


def committed(repo):
    run(repo, "commit", "-qm", "Candidate")
    return run(repo, "rev-parse", "HEAD").decode().strip()


def test_isolated_corpus_diff_needs_no_receipt(repo):
    isolate(repo)
    add(repo, PREFIX + "nota.md")
    assert i.verify(repo)["isolated"]
    head = committed(repo)
    assert i.verify(repo, head)["required_updates"] == []
    assert i.verify_history(repo)["commits"][-1] == head


@pytest.mark.parametrize("kind", ["mixed", "other-corpus", "lookalike", "rename-from-host"])
def test_isolation_never_covers_outside_paths(repo, kind):
    isolate(repo)
    if kind == "mixed":
        add(repo, PREFIX + "nota.md", "ordinary.py")
    elif kind == "other-corpus":
        add(repo, "corpus/OTHER/nota.md")
    elif kind == "lookalike":
        add(repo, "corpus/SYNTHETIC_COPY/nota.md")
    else:
        (repo / PREFIX).mkdir(parents=True)
        run(repo, "mv", "code.py", PREFIX + "code.py")
    with pytest.raises(ValueError):
        i.verify(repo)
    committed(repo)
    with pytest.raises(ValueError):
        i.verify_history(repo)


@pytest.mark.parametrize(
    "prefixes",
    [
        "corpus/SYNTHETIC/",
        [""],
        ["corpus/"],
        ["scripts/"],
        ["corpus/SYNTHETIC"],
        ["corpus/../scripts/"],
        [1],
        [f"corpus/P{n}/" for n in range(9)],
    ],
)
def test_unsafe_isolated_prefixes_refused(prefixes):
    with pytest.raises(ValueError):
        i.isolated_prefixes({"isolated_prefixes": prefixes})


def drifted(repo, *extra):
    """A sealed mixed commit whose files were edited after sealing, as a squash can do."""
    isolate(repo)
    add(repo, PREFIX + "nota.md")
    update(repo, "code.py")
    for name in ["ROADMAP.md", "docs/spec.md", "docs/HANDOFF-ATUAL.md"]:
        update(repo, name)
    i.seal(repo)
    for name in (PREFIX + "nota.md", *extra):
        update(repo, name)
    return committed(repo)


def allow(repo, *commits):
    cfg = c.parse((repo / c.POLICY).read_bytes())
    cfg["isolated_drift_commits"] = list(commits)
    (repo / c.POLICY).write_bytes(c.encode(cfg))
    run(repo, "add", c.POLICY)
    update(repo, "docs/HANDOFF-ATUAL.md")
    update(repo, "ROADMAP.md")
    i.seal(repo)
    run(repo, "commit", "-qm", "Sealed exception")


def test_listed_commit_tolerates_only_isolated_drift(repo):
    head = drifted(repo)
    with pytest.raises(ValueError):
        i.verify_history(repo)
    allow(repo, head)
    assert head in i.verify_history(repo)["commits"]


def test_listed_commit_still_refuses_drift_outside_the_corpus(repo):
    head = drifted(repo, "code.py")
    allow(repo, head)
    with pytest.raises(ValueError):
        i.verify_history(repo)


def test_exception_does_not_cover_an_unlisted_commit(repo):
    drifted(repo)
    allow(repo, "0" * 40)
    with pytest.raises(ValueError):
        i.verify_history(repo)


@pytest.mark.parametrize("value", ["a" * 40, ["abc"], [1], ["0" * 40] * 5])
def test_unsafe_drift_lists_refused(value):
    with pytest.raises(ValueError):
        i.isolated_drift_commits({"isolated_drift_commits": value})
