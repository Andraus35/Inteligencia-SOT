"""Both lockout cases are rolled back by the real validators on a copy of the project."""

import importlib.util
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "safe_change_under_test", ROOT / "scripts/safe_change.py"
)
assert SPEC is not None and SPEC.loader is not None
safe = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(safe)

COMPONENTS = "docs/progresso/componentes.json"


@pytest.fixture
def repo(tmp_path):
    root = (tmp_path / "copy").resolve()
    for name in safe.listed(ROOT):
        source = ROOT / name
        if source.is_file():
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, root / name)
    for args in (
        ["init", "-q"],
        ["add", "-A"],
        ["-c", "user.name=Test", "-c", "user.email=t@example.invalid", "commit", "-qm", "base"],
    ):
        subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True)
    return root


def tree(root):
    return {name: safe.state_of(root / name) for name in safe.listed(root)}


def change(code):
    return [sys.executable, "-c", code]


EDIT_PINNED = change(
    "from pathlib import Path\n"
    f"p = Path({COMPONENTS!r})\n"
    "p.write_text(p.read_text().replace('Mediar controles', 'Mediar os controles', 1))\n"
)


def test_unclassified_executable_is_rolled_back(repo, capsys):
    before = tree(repo)
    command = change("open('scripts/new_tool.py', 'w').write('VALUE = 1\\n')")
    assert safe.run(repo, command, []) == 1
    assert "unclassified executable" in capsys.readouterr().err
    assert tree(repo) == before


def test_stale_evidence_is_rolled_back_without_explicit_repin(repo, capsys):
    before = tree(repo)
    assert safe.run(repo, EDIT_PINNED, []) == 1
    assert "stale evidence" in capsys.readouterr().err
    assert tree(repo) == before


def test_explicit_repin_keeps_the_change_and_the_state_valid(repo):
    assert safe.run(repo, EDIT_PINNED, [COMPONENTS]) == 0
    assert "Mediar os controles" in (repo / COMPONENTS).read_text()
    assert safe.digest(repo / COMPONENTS) in (repo / "docs/progresso/estado.json").read_text()


def test_failed_command_restores_edits_deletions_and_new_files(repo):
    before = tree(repo)
    command = change(
        "import os\n"
        "open('AGENTS.md', 'a').write('x')\n"
        "os.remove('ROADMAP.md')\n"
        "open('new.txt', 'w').write('x')\n"
        "raise SystemExit(1)\n"
    )
    assert safe.run(repo, command, []) == 1
    assert tree(repo) == before


def test_unknown_repin_is_refused_before_running(repo):
    before = tree(repo)
    assert safe.run(repo, change("open('AGENTS.md', 'a').write('x')"), ["absent.md"]) == 2
    assert tree(repo) == before
