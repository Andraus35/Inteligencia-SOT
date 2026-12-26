"""Client adapter recovery is narrowly scoped to the actual repository helper."""

import importlib.util
from pathlib import Path
import sys
import subprocess

import pytest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "context_hook_under_test", ROOT / ".claude/hooks/context_state.py"
)
hook = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(hook)
sys.path.insert(0, str(Path(__file__).parent))
fixture = __import__("context_fixture")
sys.path.pop(0)


@pytest.fixture
def repo(tmp_path, monkeypatch):
    root = fixture.project(tmp_path / "repo")
    monkeypatch.setattr(hook, "ROOT", root)
    monkeypatch.setattr(hook, "PATH", root / "scripts/context_guard.py")
    return root


def payload(repo, event="PreToolUse", command="cat ROADMAP.md", cwd=None):
    return {
        "hook_event_name": event,
        "session_id": "test-session",
        "cwd": str(cwd or repo),
        "tool_name": "Bash",
        "tool_input": {"command": command},
    }


def test_pre_read_denied_until_transport_then_denied_after_drift(repo, capsys):
    with pytest.raises(OSError):
        hook.process(payload(repo))
    assert hook.process(payload(repo, "SessionStart")) is None
    emitted = fixture.c.parse(capsys.readouterr().out.encode())
    assert "ROADMAP.md" in emitted["hookSpecificOutput"]["additionalContext"]
    assert hook.process(payload(repo)) == {}
    (repo / "ROADMAP.md").write_text((repo / "ROADMAP.md").read_text() + "\nNew version\n")
    with pytest.raises(ValueError):
        hook.process(payload(repo))
    assert hook.process(payload(repo, "PostToolUse")) is None
    assert hook.process(payload(repo)) == {}


@pytest.mark.parametrize(
    "command,cwd,expected",
    [
        ("python3 scripts/context_guard.py sync", ".", True),
        ("python3 scripts/context_guard.py open --session test-session", ".", True),
        ("python3 scripts/context_guard.py sync", "docs", False),
        ("python3 scripts/context_guard.py open --session another", ".", False),
        ("python3 scripts/context_guard.py sync; echo bypass", ".", False),
        ("python3 scripts/context_guard.py write", ".", False),
        ("python3 scripts/project_progress.py sync", ".", True),
        ("python3 scripts/project_progress.py sync", "docs", False),
        ("python3 scripts/project_progress.py check", ".", False),
        ("python3 scripts/project_progress.py checkpoint --session test-session", ".", False),
        ("python3 scripts/project_progress.py sync --staged", ".", False),
        ("python3 scripts/project_progress.py sync; echo bypass", ".", False),
        ("make progress-sync", ".", False),
    ],
)
def test_only_exact_repair_commands_exempt_stale_context(repo, command, cwd, expected):
    assert (
        hook.repair_command(payload(repo, command=command, cwd=repo / cwd), "test-session")
        is expected
    )


@pytest.mark.parametrize(
    "raw", [b"[]", b"null", b'"text"', b"123", b"{", b'{"session_id":1,"session_id":2}']
)
def test_malformed_hook_transport_fails_with_blocking_exit(raw):
    result = subprocess.run(
        [sys.executable, "-B", str(ROOT / ".claude/hooks/context_state.py")],
        input=raw,
        capture_output=True,
    )
    assert result.returncode == 2
    assert b"Context required" in result.stderr
    assert b"Traceback" not in result.stderr


@pytest.mark.parametrize("value", [[], None, "text", 1])
def test_malformed_pre_tool_input_is_explicitly_denied(value):
    import json

    data = payload(ROOT)
    data["tool_input"] = value
    result = subprocess.run(
        [sys.executable, "-B", str(ROOT / ".claude/hooks/context_state.py")],
        input=json.dumps(data).encode(),
        capture_output=True,
    )
    assert result.returncode == 0
    decision = json.loads(result.stdout)["hookSpecificOutput"]
    assert decision["permissionDecision"] == "deny"
    assert b"Traceback" not in result.stderr


@pytest.mark.parametrize(
    "failure",
    [
        subprocess.CalledProcessError(17, ["git"]),
        subprocess.TimeoutExpired(["git"], 30),
        RecursionError("Nested data"),
        RuntimeError("Unexpected dependency failure"),
    ],
)
def test_internal_hook_errors_cannot_become_nonblocking_exit(repo, monkeypatch, capsys, failure):
    import io
    import json

    def broken_check(*_):
        raise failure

    monkeypatch.setattr(hook.c, "check", broken_check)
    monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps(payload(repo))))
    assert hook.main() == 0
    assert json.loads(capsys.readouterr().out)["hookSpecificOutput"]["permissionDecision"] == "deny"


@pytest.mark.parametrize("kind", ["syntax", "missing"])
def test_hook_engine_load_failure_is_blocking(tmp_path, kind):
    target = tmp_path / ".claude/hooks/context_state.py"
    target.parent.mkdir(parents=True)
    target.write_bytes((ROOT / ".claude/hooks/context_state.py").read_bytes())
    if kind == "syntax":
        engine = tmp_path / "scripts/context_guard.py"
        engine.parent.mkdir()
        engine.write_text("def invalid python syntax\n")
    result = subprocess.run([sys.executable, "-B", str(target)], input=b"{}", capture_output=True)
    assert result.returncode == 2
    assert b"Context engine unavailable" in result.stderr
    assert b"Traceback" not in result.stderr


@pytest.mark.parametrize("event", ["PreToolUse", "SessionStart"])
def test_adapter_deadline_returns_blocking_result(repo, monkeypatch, capsys, event):
    import io
    import json
    import time

    def blocked(*_, **__):
        time.sleep(5)

    monkeypatch.setattr(hook, "DEADLINE_SECONDS", 0.05)
    monkeypatch.setattr(hook.c, "check", blocked)
    monkeypatch.setattr(hook.c, "deliver", blocked)
    monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps(payload(repo, event))))
    started = time.monotonic()
    result = hook.main()
    output = capsys.readouterr()
    assert time.monotonic() - started < 1
    if event == "PreToolUse":
        assert result == 0
        assert json.loads(output.out)["hookSpecificOutput"]["permissionDecision"] == "deny"
    else:
        assert result == 2
        assert "deadline exceeded" in output.err


def test_client_timeout_exceeds_adapter_deadline():
    import json

    settings = json.loads((ROOT / ".claude/settings.json").read_text())
    for handlers in settings["hooks"].values():
        for handler in handlers:
            for item in handler["hooks"]:
                if "context_state.py" in item["command"]:
                    assert item["timeout"] > hook.DEADLINE_SECONDS


def test_symlinked_progress_helper_is_not_exempt(repo, tmp_path):
    other = tmp_path / "other.py"
    other.write_text("")
    link = repo / "scripts/project_progress.py"
    link.symlink_to(other)
    command = "python3 scripts/project_progress.py sync"
    assert hook.repair_command(payload(repo, command=command), "test-session") is False
