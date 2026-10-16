"""Adversarial progression and resumption on synthetic repositories only."""

import copy
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).parent))
f = __import__("context_fixture")
sys.path.pop(0)
p = f.load("project_progress")
c = p.c


def write(root, name, value):
    c.atomic(root, name, c.encode(value))


def reference(root, name):
    return {"path": name, "sha256": c.digest((root / name).read_bytes())}


def progression_project(tmp_path):
    root = f.project(tmp_path / "project")
    (root / "scripts/project_progress.py").write_bytes(Path(p.__file__).read_bytes())
    (root / "audit.md").write_text("# Synthetic audit\n")
    task = {
        "id": "AG-01",
        "title": "Synthetic task",
        "owner": "Synthetic maintainer",
        "mode": "deterministic",
        "status": "open",
        "depends_on": [],
        "acceptance": ["Pass the declared synthetic check."],
        "resume": "Execute the declared check.",
        "blocker": None,
        "evidence": [],
    }
    tasks = []
    for n in range(1, 11):
        item = copy.deepcopy(task)
        item["id"] = f"AG-{n:02}"
        tasks.append(item)
    write(root, p.STATE, {"schema": "project-progression-v1", "revision": 1, "tasks": tasks})
    write(
        root,
        p.BASELINE,
        {
            "schema": "audit-finding-baseline-v1",
            "finding_ids": [t["id"] for t in tasks],
            "audit": reference(root, "audit.md"),
        },
    )
    write(
        root,
        p.MEMORY,
        {
            "schema": "project-memory-v1",
            "revision": 1,
            "facts": [
                {
                    "id": "agents",
                    "value": 3,
                    "keys": ["max_agents"],
                    "source": reference(root, "source.json"),
                }
            ],
            "decisions": [],
            "last_checkpoint": None,
        },
    )
    items = []
    for index, path in enumerate(sorted(p.current_helpers(root))):
        items.append(
            {
                "id": f"helper-{index}",
                "purpose": "Synthetic control",
                "owner": "Synthetic maintainer",
                "lifecycle": "active",
                "task": "AG-04",
                "reason": "Synthetic regression under test",
                "paths": [path],
            }
        )
    write(root, p.COMPONENTS, {"schema": "project-components-v1", "revision": 1, "items": items})
    cfg = c.parse((root / c.POLICY).read_bytes())
    cfg["progression"] = {"engine": "scripts/project_progress.py"}
    cfg["documents"].append("docs/MEMORIA-PROJETO.md")
    write(root, c.POLICY, cfg)
    p.sync(root)
    c.sync(root)
    f.run(root, "add", ".")
    f.run(root, "commit", "-qm", "Synthetic progression fixture")
    return root


@pytest.fixture
def repo(tmp_path):
    return progression_project(tmp_path)


def mutate(root, name, edit):
    value = c.parse((root / name).read_bytes())
    edit(value)
    write(root, name, value)


def test_blocked_task_skipped_without_erasing_dependency(repo):
    def edit(v):
        v["tasks"][0].update(status="blocked", blocker="Needs external input")
        v["tasks"][1]["depends_on"] = ["AG-01"]

    mutate(repo, p.STATE, edit)
    assert p.sync(repo)["next"]["id"] == "AG-03"
    assert p.check(repo)["blocked"] == ["AG-01"]


@pytest.mark.parametrize(
    "case",
    [
        "cycle",
        "duplicate",
        "missing",
        "two_active",
        "closure_empty",
        "missing_finding",
        "active_blocked_dependency",
    ],
)
def test_invalid_task_graph_refused(repo, case):
    def edit(v):
        tasks = v["tasks"]
        if case == "cycle":
            tasks[0]["depends_on"] = ["AG-02"]
            tasks[1]["depends_on"] = ["AG-01"]
        elif case == "duplicate":
            tasks[1]["id"] = "AG-01"
        elif case == "missing":
            tasks[0]["depends_on"] = ["unknown"]
        elif case == "two_active":
            tasks[0]["status"] = tasks[1]["status"] = "in_progress"
        elif case == "closure_empty":
            tasks[0]["status"] = "closed"
        elif case == "missing_finding":
            tasks.pop()
        else:
            tasks[0].update(status="blocked", blocker="External")
            tasks[1].update(status="in_progress", depends_on=["AG-01"])

    mutate(repo, p.STATE, edit)
    with pytest.raises(ValueError):
        p.sync(repo)


def test_changed_evidence_cannot_close_task(repo):
    mutate(
        repo,
        p.STATE,
        lambda v: v["tasks"][0].update(status="closed", evidence=[reference(repo, "audit.md")]),
    )
    p.sync(repo)
    (repo / "audit.md").write_text("Changed evidence\n")
    with pytest.raises(ValueError, match="stale evidence"):
        p.check(repo)


def test_memory_compares_typed_json(repo):
    mutate(repo, p.MEMORY, lambda v: v["facts"][0].update(value=True))
    mutate(repo, "source.json", lambda v: v.update(max_agents=1))
    mutate(repo, p.MEMORY, lambda v: v["facts"][0].update(source=reference(repo, "source.json")))
    with pytest.raises(ValueError, match="differs from source"):
        p.sync(repo)


@pytest.mark.parametrize("name", ["ROADMAP.md", "docs/MEMORIA-PROJETO.md"])
def test_stale_projections_block_context_emission(repo, name):
    path = repo / name
    path.write_text(
        path.read_text()
        .replace("Fingerprint", "Changed fingerprint")
        .replace("Próxima ação", "Ação adulterada")
    )
    with pytest.raises(ValueError, match="stale roadmap"):
        c.snapshot(repo)


def test_unclassified_new_helper_refused(repo):
    (repo / "scripts/orphan.py").write_text("print(1)\n")
    with pytest.raises(ValueError, match="unclassified executable"):
        p.check(repo)


def test_private_evidence_path_refused(repo):
    mutate(
        repo,
        p.STATE,
        lambda v: v["tasks"][0].update(
            evidence=[{"path": "rag/traducao/work/private.json", "sha256": "a" * 64}]
        ),
    )
    with pytest.raises(ValueError, match="private/cache"):
        p.check(repo)


def test_snapshot_binds_progression_and_helper_bytes(repo):
    snapshot = c.snapshot(repo)
    assert snapshot["progression"]["next"]["id"] == "AG-01"
    assert p.STATE in snapshot["dependency_sha256"]
    assert "scripts/project_progress.py" in snapshot["dependency_sha256"]
    before = c.digest(c.encode(snapshot))
    (repo / "scripts/project_progress.py").write_text(
        (repo / "scripts/project_progress.py").read_text() + "\n# Synthetic change\n"
    )
    p.sync(repo)
    assert c.digest(c.encode(c.snapshot(repo))) != before


def test_failed_transport_does_not_issue_session_receipts(repo, monkeypatch):
    monkeypatch.setattr(p, "upstream", lambda *args: {"can_progress": True})

    def fail(raw):
        raise OSError("Transport failed")

    with pytest.raises(OSError, match="Transport failed"):
        p.resume(repo, "failure", emit=fail)
    assert not (repo / c.session_path("failure")).exists()
    assert not (repo / ".cache/project-progress/sessions/failure.json").exists()


def test_offline_cannot_claim_fresh_progress_or_checkpoint(repo):
    output = []
    receipt = p.resume(repo, "offline", refresh=False, emit=output.append)
    assert receipt["upstream"]["can_progress"] is False
    with pytest.raises(ValueError, match="offline session"):
        p.checkpoint(repo, "offline")
    assert c.parse(output[0])["technical_memory"]["facts"]


def test_checkpoint_is_persisted_linked_and_not_overwritten(repo, monkeypatch):
    monkeypatch.setattr(p, "upstream", lambda *args: {"can_progress": True})
    p.resume(repo, "checkpoint", emit=lambda raw: None)
    record = p.checkpoint(repo, "checkpoint")
    assert record["next_task"] == "AG-01"
    assert record["human_approval_authenticated"] is False
    assert p.check(repo)["passed"]
    with pytest.raises(ValueError, match="already exists"):
        p.checkpoint(repo, "checkpoint")
    (repo / "docs/sessoes/checkpoint.json").write_text("{}")
    with pytest.raises(ValueError, match="stale evidence"):
        p.check(repo)


def test_history_refuses_removed_tasks_and_revision_reuse(repo):
    mutate(repo, p.STATE, lambda v: v["tasks"][0].update(title="Changed"))
    with pytest.raises(ValueError, match="revision must increase"):
        p.check_history(repo, p.reader_for(repo))
    mutate(repo, p.STATE, lambda v: v.update(revision=2, tasks=v["tasks"][:-1]))
    with pytest.raises(ValueError, match="task removed"):
        p.check_history(repo, p.reader_for(repo))


def test_staged_reader_does_not_substitute_worktree(repo):
    mutate(repo, p.STATE, lambda v: v.update(revision=2))
    p.sync(repo)

    def reader(name):
        return f.i.required_read(f.i.tree_reader(repo), name)

    assert p.check(repo, reader)["passed"]
    mutate(repo, p.STATE, lambda v: v["tasks"][0].update(status="closed"))
    assert p.check(repo, reader)["passed"]
    with pytest.raises(ValueError, match="closure without evidence"):
        p.check(repo)


@pytest.mark.parametrize("counts", [b"0\t1\n", b"1\t1\n"])
def test_behind_upstream_refused_before_progress(repo, monkeypatch, counts):
    original = c.git

    def remote_git(root, *args):
        if args == ("remote", "get-url", "origin"):
            return b"https://github.com/Andraus35/Inteligencia-SOT.git\n"
        if args == ("fetch", "--no-tags", "origin", "main"):
            return b""
        if args[:3] == ("rev-list", "--left-right", "--count"):
            return counts
        return original(root, *args)

    monkeypatch.setattr(c, "git", remote_git)
    with pytest.raises(ValueError, match="checkout behind"):
        p.upstream(repo, True)


def test_concurrent_checkpoints_preserve_one_linear_chain(repo, monkeypatch):
    from concurrent.futures import ThreadPoolExecutor

    monkeypatch.setattr(p, "upstream", lambda *args: {"can_progress": True})
    for session in ("first", "second"):
        p.resume(repo, session, emit=lambda raw: None)
    records, retry = [], []
    with ThreadPoolExecutor(max_workers=2) as executor:
        futures = {
            session: executor.submit(p.checkpoint, repo, session) for session in ("first", "second")
        }
        for session, future in futures.items():
            try:
                records.append(future.result())
            except BlockingIOError:
                retry.append(session)
    for session in retry:
        records.append(p.checkpoint(repo, session))
    memory = c.parse((repo / p.MEMORY).read_bytes())
    chain = p.checkpoint_chain(p.reader_for(repo), memory["last_checkpoint"])
    assert chain == {"docs/sessoes/first.json", "docs/sessoes/second.json"}
    assert memory["revision"] == 3
    assert sum(record["previous"] is None for record in records) == 1
    assert p.check(repo)["passed"]


@pytest.mark.parametrize(
    "path",
    [
        ".codex/auth.json",
        ".config/gh/hosts.yml",
        ".kube/config.json",
        ".docker/config.json",
        ".claude/.credentials.json",
    ],
)
def test_private_credentials_cannot_enter_memory_context(repo, path):
    mutate(
        repo, p.STATE, lambda v: v["tasks"][0].update(evidence=[{"path": path, "sha256": "a" * 64}])
    )
    with pytest.raises(ValueError):
        p.check(repo)


@pytest.mark.parametrize(
    "changes",
    [
        {"unexpected": True},
        {"fingerprint": "short"},
        {"head": "invalid"},
        {"human_approval_authenticated": True},
    ],
)
def test_checkpoint_schema_cannot_be_relabeled_even_with_fresh_hash(repo, monkeypatch, changes):
    monkeypatch.setattr(p, "upstream", lambda *args: {"can_progress": True})
    p.resume(repo, "schema", emit=lambda raw: None)
    p.checkpoint(repo, "schema")
    name = "docs/sessoes/schema.json"
    mutate(repo, name, lambda v: v.update(changes))
    mutate(repo, p.MEMORY, lambda v: v.update(last_checkpoint=reference(repo, name)))
    with pytest.raises(ValueError, match="checkpoint"):
        p.check(repo)


@pytest.mark.parametrize("length", [97, 128])
def test_every_accepted_context_session_id_can_checkpoint(repo, monkeypatch, length):
    monkeypatch.setattr(p, "upstream", lambda *args: {"can_progress": True})
    session = "s" * length
    p.resume(repo, session, emit=lambda raw: None)
    p.checkpoint(repo, session)
    assert p.check(repo)["passed"]
    assert (repo / ("docs/sessoes/" + session + ".json")).is_file()
