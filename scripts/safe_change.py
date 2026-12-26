#!/usr/bin/env python3
"""Apply a change as one transaction; restore the tree if the guard state would break.

Usage: python3 -B scripts/safe_change.py [--repin PATH]... -- COMMAND [ARG]...

An invalid state makes the context hook refuse Bash, Edit, Write, Read, Grep and Glob,
so the change and every validation must happen inside a single call. Covers tracked and
non-ignored files. It does not restore the Git index, commits or ignored files, and
cannot run its rollback after SIGKILL.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
# Files that hold sha256 pins of other files.
PINNERS = (
    "docs/progresso/componentes.json",
    "docs/progresso/memoria.json",
    "docs/progresso/estado.json",
    "docs/progresso/achados-base.json",
    "docs/governanca/registro.json",
)
VERSIONED = PINNERS[:3]
TIMEOUT = 300


def git(root: Path, *args: str) -> bytes:
    return subprocess.run(
        ["git", "-C", str(root), *args], check=True, capture_output=True, timeout=TIMEOUT
    ).stdout


def listed(root: Path) -> set[str]:
    raw = git(root, "ls-files", "-z", "--cached", "--others", "--exclude-standard")
    return {name.decode() for name in raw.split(b"\0") if name}


def state_of(path: Path) -> tuple[str, bytes, int] | None:
    if path.is_symlink():
        return ("link", os.readlink(path).encode(), 0)
    if not path.is_file():
        return None
    return ("file", path.read_bytes(), path.stat().st_mode & 0o777)


def restore(root: Path, saved: dict[str, tuple[str, bytes, int] | None]) -> list[str]:
    changed = []
    for name in sorted(listed(root) | set(saved)):
        path = root / name
        before = saved.get(name)
        if state_of(path) == before:
            continue
        changed.append(name)
        if path.is_symlink() or path.is_file():
            path.unlink()
        if before is None:
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        if before[0] == "link":
            path.symlink_to(before[1].decode())
        else:
            path.write_bytes(before[1])
            path.chmod(before[2])
    return changed


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def bump_revisions(root: Path) -> None:
    """The progression history check requires a higher revision than HEAD."""
    for name in VERSIONED:
        path = root / name
        try:
            old = git(root, "show", "HEAD:" + name)
        except subprocess.CalledProcessError:
            continue
        if not path.is_file() or path.read_bytes() == old:
            continue
        floor = json.loads(old)["revision"]
        if json.loads(path.read_bytes())["revision"] <= floor:
            body, count = re.subn(
                r'("revision"\s*:\s*)\d+', rf"\g<1>{floor + 1}", path.read_text(), count=1
            )
            if count == 1:
                path.write_text(body)


def repin(root: Path, pins: dict[str, str]) -> None:
    """Replace only the digests of files the caller named; others stay stale and fail."""
    for _ in range(len(PINNERS)):
        bump_revisions(root)
        moved = False
        for name, old in list(pins.items()):
            new = digest(root / name)
            if new == old:
                continue
            for pinner in PINNERS:
                path = root / pinner
                if path.is_file() and old in path.read_text():
                    path.write_text(path.read_text().replace(old, new))
                    moved = True
            pins[name] = new
        if not moved:
            return


def script(root: Path, *args: str) -> None:
    done = subprocess.run(
        [sys.executable, "-B", *args], cwd=root, capture_output=True, text=True, timeout=TIMEOUT
    )
    if done.returncode:
        detail = (done.stderr or done.stdout).strip()[-1500:]
        raise ValueError(" ".join(args) + " -> " + detail)


def validate(root: Path, pins: dict[str, str]) -> None:
    script(root, "scripts/context_guard.py", "sync")
    repin(root, pins)
    script(root, "scripts/project_progress.py", "sync")
    script(root, "scripts/context_guard.py", "sync")
    repin(root, pins)
    # A hook or settings file that does not load can lock the client just as well.
    for hook in sorted((root / ".claude/hooks").glob("*.py")):
        compile(hook.read_bytes(), str(hook), "exec")
    json.loads((root / ".claude/settings.json").read_bytes())
    script(root, "scripts/project_progress.py", "check", "--base", "HEAD")
    script(root, "scripts/context_guard.py", "symmetry")
    script(root, "rag/traducao/harness/harness.py", "selfcheck")
    # The same snapshot the PreToolUse hook takes; its output is large and not needed.
    script(root, "scripts/context_guard.py", "open", "--session", "safe-change")


def interrupted(number: int, _frame: object) -> None:
    raise KeyboardInterrupt(f"signal {number}")


def run(root: Path, command: list[str], repinned: list[str]) -> int:
    missing = [name for name in repinned if not (root / name).is_file()]
    if missing:
        print("safe_change: --repin needs an existing file: " + ", ".join(missing), file=sys.stderr)
        return 2
    saved = {name: state_of(root / name) for name in listed(root)}
    pins = {name: digest(root / name) for name in repinned}
    previous = {
        number: signal.signal(number, interrupted) for number in (signal.SIGTERM, signal.SIGHUP)
    }
    try:
        subprocess.run(command, cwd=root, check=True, timeout=TIMEOUT)
        validate(root, pins)
    except BaseException as error:
        undone = restore(root, saved)
        print(f"safe_change: ROLLED BACK {len(undone)} file(s): {error}", file=sys.stderr)
        return 1
    finally:
        for number, handler in previous.items():
            signal.signal(number, handler)
    print("safe_change: OK")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repin", action="append", default=[], metavar="PATH")
    parser.add_argument("command", nargs="+")
    args = parser.parse_args()
    return run(ROOT, args.command, args.repin)


if __name__ == "__main__":
    raise SystemExit(main())
