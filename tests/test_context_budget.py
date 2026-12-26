"""The context budget hook warns once, never loops and always fails open."""

import importlib.util
import io
import json
import os
from pathlib import Path
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "context_budget_under_test", ROOT / ".claude/hooks/context_budget.py"
)
assert SPEC is not None and SPEC.loader is not None
hook = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(hook)


def turn(tokens, **extra):
    usage = {
        "input_tokens": 1,
        "cache_creation_input_tokens": 9,
        "cache_read_input_tokens": tokens - 10,
        "output_tokens": 999_999,
    }
    return {"type": "assistant", "message": {"usage": usage}, **extra}


@pytest.fixture
def session(tmp_path, monkeypatch):
    monkeypatch.setattr(hook, "ROOT", tmp_path)
    monkeypatch.delenv("CONTEXT_WINDOW_TOKENS", raising=False)
    transcript = tmp_path / "transcript.jsonl"

    def payload(*entries, event="PostToolUse", **extra):
        transcript.write_text("".join(json.dumps(e) + "\n" for e in entries) + "{broken\n")
        return {
            "hook_event_name": event,
            "session_id": "budget-session",
            "transcript_path": str(transcript),
            **extra,
        }

    return payload


def test_silent_below_threshold(session):
    assert hook.decide(session(turn(549_999))) is None


def test_post_tool_warns_once(session):
    result = hook.decide(session(turn(550_000)))
    text = result["hookSpecificOutput"]["additionalContext"]
    assert "55%" in text and "create_session" in text
    assert hook.decide(session(turn(600_000))) is None


def test_stop_blocks_once_even_after_the_warning(session):
    assert hook.decide(session(turn(600_000))) is not None
    assert hook.decide(session(turn(600_000), event="Stop"))["decision"] == "block"
    assert hook.decide(session(turn(600_000), event="Stop")) is None


def test_stop_never_blocks_while_already_continuing(session):
    assert hook.decide(session(turn(900_000), event="Stop", stop_hook_active=True)) is None


def test_subagents_and_sidechains_are_ignored(session):
    assert hook.decide(session(turn(900_000), agent_id="child")) is None
    assert hook.decide(session(turn(100), turn(900_000, isSidechain=True))) is None


def test_last_main_turn_wins(session):
    assert hook.decide(session(turn(900_000), turn(100))) is None


@pytest.mark.parametrize("value,warns", [("200000", True), ("0", False), ("junk", False)])
def test_window_override(session, monkeypatch, value, warns):
    monkeypatch.setenv("CONTEXT_WINDOW_TOKENS", value)
    assert (hook.decide(session(turn(120_000))) is not None) is warns


@pytest.mark.parametrize(
    "raw",
    [
        "",
        "not json",
        "[]",
        '{"hook_event_name": "Stop", "session_id": "s", "transcript_path": "/nonexistent"}',
        '{"hook_event_name": "Stop", "session_id": "../escape", "transcript_path": "/x"}',
    ],
)
def test_fails_open(session, monkeypatch, capsys, raw):
    monkeypatch.setattr(sys, "stdin", io.StringIO(raw))
    assert hook.main() == 0
    assert capsys.readouterr().out == ""


def test_registered_for_both_events_and_runs_outside_checkout(tmp_path):
    settings = json.loads((ROOT / ".claude/settings.json").read_text())
    for event in ("PostToolUse", "Stop"):
        commands = [
            item["command"]
            for handler in settings["hooks"][event]
            for item in handler["hooks"]
            if "context_budget.py" in item["command"]
        ]
        assert len(commands) == 1
        result = subprocess.run(
            commands[0],
            shell=True,
            cwd=tmp_path,
            env={**os.environ, "CLAUDE_PROJECT_DIR": str(ROOT)},
            input="{}",
            text=True,
            capture_output=True,
            check=True,
        )
        assert result.stdout == ""
