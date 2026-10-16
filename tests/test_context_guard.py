"""Hash/cache namespace, delivery, symmetry and mediated effect stress."""

import copy
import json
import os
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).parent))
fixture = __import__("context_fixture")
c, delivered, project = fixture.c, fixture.delivered, fixture.project
sys.path.pop(0)


@pytest.fixture
def repo(tmp_path):
    return project(tmp_path / "repo")


def test_context_delivered_cached_and_resumed(repo):
    receipt, transport = delivered(repo)
    assert len(transport) == 1
    context = c.parse(transport[0])["context"]
    assert context["documents"]["ROADMAP.md"]["text"] == (repo / "ROADMAP.md").read_text()
    assert c.check(repo, "test-session") == receipt
    assert c.cached(repo)[1] == receipt["fingerprint"]
    assert c.check(repo, "test-session")["cognitive_reading_proven"] is False


@pytest.mark.parametrize(
    "name",
    [
        "ROADMAP.md",
        "CATÁLOGO.md",
        "AGENTS.md",
        "atomic-spec.md",
        "docs/HANDOFF-ATUAL.md",
        c.POLICY,
        "scripts/context_guard.py",
    ],
)
def test_all_context_sources_invalidate_even_same_size_and_mtime(repo, name):
    delivered(repo)
    path = repo / name
    old = path.stat()
    raw = path.read_bytes()
    # A same-length valid document mutation (or corrupt JSON) never survives rehash.
    value = (
        raw.replace(b"Synthetic", b"Changed!!", 1)
        if b"Synthetic" in raw
        else raw.replace(b"context", b"CONTEXT", 1)
    )
    assert value != raw and len(value) == len(raw)
    path.write_bytes(value)
    os.utime(path, ns=(old.st_atime_ns, old.st_mtime_ns))
    with pytest.raises((ValueError, KeyError, json.JSONDecodeError)):
        c.check(repo, "test-session")


@pytest.mark.parametrize(
    "kind",
    ["cache", "receipt", "missing", "symlink", "other-repo", "wrong-session", "wrong-role", "head"],
)
def test_corrupt_or_stale_namespace_refused(repo, tmp_path, kind):
    receipt, _ = delivered(repo)
    path = repo / c.session_path("test-session")
    if kind == "cache":
        (repo / c.CACHE / "objects" / f"{receipt['fingerprint']}.json").write_text("{}")
    elif kind == "receipt":
        path.write_text("{}")
    elif kind == "missing":
        path.unlink()
    elif kind == "symlink":
        path.unlink()
        path.symlink_to(repo / "AGENTS.md")
    elif kind == "other-repo":
        other = project(tmp_path / "other")
        target = other / c.session_path("test-session")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(path.read_bytes())
        repo = other
    elif kind == "wrong-session":
        data = c.parse(path.read_bytes())
        data["session"] = "other"
        path.write_bytes(c.encode(data))
    elif kind == "wrong-role":
        data = c.parse(path.read_bytes())
        data["role"] = "tradutor"
        path.write_bytes(c.encode(data))
    elif kind == "head":
        c.git(repo, "commit", "--allow-empty", "-qm", "Next checkout version")
    with pytest.raises((ValueError, OSError)):
        c.check(repo, "test-session")


def test_transport_failure_or_source_mutation_never_issues_receipt(repo):
    def fail(_):
        raise BrokenPipeError("Owned failed transport")

    with pytest.raises(BrokenPipeError):
        delivered(repo, emit=fail)
    assert not (repo / c.session_path("test-session")).exists()

    def mutate(_):
        (repo / "ROADMAP.md").write_text("Changed during transport")

    with pytest.raises(ValueError):
        delivered(repo, emit=mutate)
    assert not (repo / c.session_path("test-session")).exists()


def test_valid_cas_write_and_stale_context_write_refused(repo):
    delivered(repo)
    result = c.write(repo, "test-session", "ordinary.py", b"VALUE = 2\n", "ABSENT")
    assert result["sha256"] == c.digest(b"VALUE = 2\n")
    with pytest.raises(ValueError, match="conflict"):
        c.write(repo, "test-session", "ordinary.py", b"bad", "ABSENT")
    before = c.digest((repo / "ROADMAP.md").read_bytes())
    c.write(
        repo,
        "test-session",
        "ROADMAP.md",
        (repo / "ROADMAP.md").read_bytes() + b"New canonical reading.\n",
        before,
    )
    with pytest.raises(ValueError, match="Stale"):
        c.write(repo, "test-session", "new.py", b"bad", "ABSENT")
    assert not (repo / "new.py").exists()


@pytest.mark.parametrize(
    "target",
    [
        "../escape",
        "/tmp/outside",
        ".git/config",
        ".aws/credentials",
        ".codex/config.toml",
        ".ssh/id_ed25519",
        ".gnupg/trustdb.gpg",
        ".cache/private",
        "rag/traducao/input/book.pdf",
        "rag/traducao/runs/example/x",
        ".env",
        "private.key",
    ],
)
def test_write_protected_scope(repo, target):
    delivered(repo)
    with pytest.raises(ValueError):
        c.write(repo, "test-session", target, b"bad", "ABSENT")


@pytest.mark.parametrize(
    "kind",
    [
        "divergent-fact",
        "missing-source",
        "missing-endpoint",
        "duplicate-edge",
        "cycle",
        "unmanaged-endpoint",
        "malformed-block",
    ],
)
def test_symmetry_mutations_fail_closed(repo, kind):
    cfg = c.parse((repo / c.POLICY).read_bytes())
    if kind == "divergent-fact":
        (repo / "source.json").write_text('{"max_agents":4}')
    elif kind == "missing-source":
        (repo / "source.json").unlink()
    elif kind == "missing-endpoint":
        (repo / "docs/spec.md").unlink()
    elif kind == "duplicate-edge":
        cfg["relations"].append(copy.deepcopy(cfg["relations"][0]))
    elif kind == "cycle":
        cfg["relations"].append(
            {"source": "docs/HANDOFF-ATUAL.md", "kind": "dependsOn", "target": "ROADMAP.md"}
        )
    elif kind == "unmanaged-endpoint":
        cfg["consumers"] = [x for x in cfg["consumers"] if x["path"] != "docs/spec.md"]
    elif kind == "malformed-block":
        (repo / "ROADMAP.md").write_text(c.START + "no end")
    (repo / c.POLICY).write_bytes(c.encode(cfg))
    with pytest.raises((ValueError, OSError)):
        c.symmetry(repo)


def test_symmetry_inverse_and_fact_projection(repo):
    result = c.symmetry(repo)
    assert {
        "source": "docs/HANDOFF-ATUAL.md",
        "kind": "dependencyOf",
        "target": "ROADMAP.md",
    } in result["relations"]
    assert result["facts"] == {"max_agents": 3}
    assert result["semantic_coherence_proven"] is False
    assert c.sync(repo) == []


def test_capture_refuses_graph_source_version_mix(repo, monkeypatch):
    original = c.symmetry

    def concurrent_change(root, reader=None):
        result = original(root, reader)
        (repo / "source.json").write_text('{"max_agents":4}')
        with monkeypatch.context() as local:
            local.setattr(c, "symmetry", original)
            c.sync(repo)
        return result

    monkeypatch.setattr(c, "symmetry", concurrent_change)
    with pytest.raises(ValueError, match="changed while capturing"):
        c.snapshot(repo)


def test_overlapping_writer_is_refused(repo):
    with c.locked(repo):
        with pytest.raises(BlockingIOError):
            delivered(repo)


def test_protected_consumer_cannot_turn_sync_into_arbitrary_write(repo):
    cfg = c.parse((repo / c.POLICY).read_bytes())
    cfg["consumers"].append({"path": ".git/config", "facts": ["max_agents"]})
    before = (repo / ".git/config").read_bytes()
    (repo / c.POLICY).write_bytes(c.encode(cfg))
    with pytest.raises(ValueError):
        c.sync(repo)
    assert (repo / ".git/config").read_bytes() == before


def test_context_basic_fixture_does_not_claim_progression(repo):
    assert c.snapshot(repo)["progression"] is None
