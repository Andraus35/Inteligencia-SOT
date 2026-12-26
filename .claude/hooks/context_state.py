#!/usr/bin/env python3
"""Client adapter for versioned context; activation depends on the actual client."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import shlex
import signal
import sys
from types import ModuleType

DEADLINE_SECONDS = 8

ROOT = Path(__file__).resolve().parents[2]
PATH = ROOT / "scripts/context_guard.py"
c = ModuleType("unavailable_context_guard")
ENGINE_ERROR = None
try:
    SPEC = importlib.util.spec_from_file_location("client_context_guard", PATH)
    assert SPEC is not None and SPEC.loader is not None
    c = importlib.util.module_from_spec(SPEC)
    SPEC.loader.exec_module(c)
except Exception as error:
    ENGINE_ERROR = str(error)


def repair_command(payload, session):
    if payload.get("tool_name") != "Bash":
        return False
    tool_input = payload.get("tool_input", {})
    c.require(isinstance(tool_input, dict), "Tool input must be an object")
    command = tool_input.get("command", "")
    if not isinstance(command, str) or any(character in command for character in "\n\r;&|`$<>"):
        return False
    try:
        argv = shlex.split(command)
    except ValueError:
        return False
    if len(argv) < 3 or argv[0] not in {"python", "python3", sys.executable}:
        return False
    candidate = Path(argv[1])
    if not candidate.is_absolute():
        candidate = Path(payload.get("cwd", "")) / candidate
    if candidate.is_symlink():
        return False
    # A stale progress projection blocks `open`; only its exact regeneration is exempt.
    if candidate.absolute() == PATH.with_name("project_progress.py"):
        return argv[2:] == ["sync"]
    if candidate.absolute() != PATH:
        return False
    if argv[2] == "sync":
        return len(argv) == 3
    return argv[2:] == ["open", "--session", session]


def process(payload):
    c.require(isinstance(payload, dict), "Invalid hook payload")
    event = payload.get("hook_event_name")
    session = payload.get("session_id")
    c.session_path(session)
    cwd = Path(payload.get("cwd", "")).absolute()
    c.require(cwd == ROOT or cwd.is_relative_to(ROOT), "Hook outside this repository")
    if event == "PreToolUse":
        if repair_command(payload, session):
            return {}
        c.check(ROOT, session)
        return {}
    c.require(event in {"SessionStart", "PostToolUse"}, "Unregistered context event")
    if event == "PostToolUse":
        try:
            c.check(ROOT, session)
            return {}
        except (ValueError, OSError):
            pass

    # The API issues a receipt only after this adapter emitted the actual snapshot.
    def emit(raw):
        print(
            json.dumps(
                {"hookSpecificOutput": {"hookEventName": event, "additionalContext": raw.decode()}},
                ensure_ascii=False,
            ),
            flush=True,
        )

    c.deliver(ROOT, session, emit=emit)
    return None


def run_hook():
    event = None
    try:
        if ENGINE_ERROR is not None:
            raise RuntimeError("Context engine unavailable: " + ENGINE_ERROR)
        raw = sys.stdin.read(1_000_001)
        c.require(len(raw) <= 1_000_000, "Hook byte budget")
        payload = c.parse(raw.encode())
        c.require(isinstance(payload, dict), "Hook payload must be an object")
        event = payload.get("hook_event_name")
        result = process(payload)
        if result is not None:
            print(json.dumps(result))
        return 0
    except Exception as error:
        # Client boundary: every internal failure must deny or use blocking exit 2.
        message = (
            "Context required: "
            + str(error)
            + ". Reopen through scripts/context_guard.py open --session SESSION."
            + " If the progress projection is stale, first run"
            + " python3 scripts/project_progress.py sync."
        )
        if event == "PreToolUse":
            print(
                json.dumps(
                    {
                        "hookSpecificOutput": {
                            "hookEventName": event,
                            "permissionDecision": "deny",
                            "permissionDecisionReason": message,
                        }
                    }
                )
            )
            return 0
        print(message, file=sys.stderr)
        return 2


def main():
    # Linux adapter deadline is shorter than the configured client timeout (20s).
    def expired(*_):
        raise TimeoutError("Context hook deadline exceeded")

    previous = signal.signal(signal.SIGALRM, expired)
    signal.setitimer(signal.ITIMER_REAL, DEADLINE_SECONDS)
    try:
        return run_hook()
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous)


if __name__ == "__main__":
    raise SystemExit(main())
