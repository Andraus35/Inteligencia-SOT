"""Inspect actual index/history objects, including content removed before tip."""

from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).parent))
f = __import__("context_fixture")
sys.path.pop(0)
g = f.load("publication_guard")


@pytest.mark.parametrize(
    "name,mode,raw",
    [
        ("rag/traducao/work/secret.json", "100644", b"{}"),
        ("rag/traducao/input/scan.pdf", "100644", b"%" + b"PDF-" + b"1.7"),
        ("docs/scan.md", "100644", b"%" + b"PDF-" + b"1.7"),
        (".env.example", "100644", b"TOKEN=example"),
        ("docs/link.md", "120000", b"/elsewhere"),
        ("docs/key.md", "100644", b"-----BEGIN " + b"RSA PRIVATE KEY-----\nsecret"),
        ("docs/opaque.md", "100644", b"\0binary"),
        ("docs/bundle.zip", "100644", b"zip"),
    ],
)
def test_forbidden_objects_refused(name, mode, raw):
    with pytest.raises(ValueError):
        g.inspect(name, mode, raw)


def test_explicit_technical_text_and_empty_placeholder_allowed():
    g.inspect("docs/result.json", "100644", b'{"passed":true}')
    g.inspect("rag/traducao/input/.gitkeep", "100644", b"")
    with pytest.raises(ValueError):
        g.inspect("rag/traducao/input/.gitkeep", "100644", b"secret")


def publication_project(tmp_path):
    root = f.project(tmp_path / "repo")
    f.run(root, "rm", "-r", "--cached", ".cache")
    (root / ".gitignore").write_text(".cache/\n")
    f.run(root, "add", ".gitignore")
    f.run(root, "commit", "-qm", "Exclude synthetic cache")
    return root


def test_force_tracked_private_path_refused(tmp_path):
    root = publication_project(tmp_path)
    path = root / "rag/traducao/work/private.json"
    path.parent.mkdir(parents=True)
    path.write_text("{}")
    f.run(root, "add", "-f", str(path))
    with pytest.raises(ValueError, match="private path"):
        g.scan(root)


def test_removed_pdf_in_intermediate_commit_still_refused(tmp_path):
    root = publication_project(tmp_path)
    base = f.run(root, "rev-parse", "HEAD").decode().strip()
    path = root / "docs/hidden.md"
    path.write_bytes(b"%" + b"PDF-" + b"1.7")
    f.run(root, "add", ".")
    f.run(root, "commit", "-qm", "Synthetic forbidden intermediate commit")
    path.unlink()
    f.run(root, "add", "-u")
    f.run(root, "commit", "-qm", "Synthetic removal")
    assert g.scan(root, "HEAD") > 0
    with pytest.raises(ValueError, match="PDF signature"):
        g.check_range(root, base)


def test_fetch_url_cannot_hide_different_push_destination(tmp_path):
    root = publication_project(tmp_path)
    f.run(root, "remote", "add", "origin", g.DESTINATION)
    f.run(root, "config", "remote.origin.pushurl", "https://example.invalid/other.git")
    with pytest.raises(ValueError, match="effective push destination"):
        g.destination(root)


def test_publication_inspects_and_pushes_same_immutable_oid(tmp_path, monkeypatch):
    from types import SimpleNamespace

    root = publication_project(tmp_path)
    f.run(root, "branch", "-m", "main")
    f.run(root, "remote", "add", "origin", g.DESTINATION)
    document = root / "rag/traducao/documento-ativo.json"
    document.parent.mkdir(parents=True)
    document.write_text(
        '{"code_repository_visibility_user_choice":"public","document_data_publication_allowed":false}'
    )
    f.run(root, "add", ".")
    f.run(root, "commit", "-qm", "Synthetic technical commit")
    tip = f.run(root, "rev-parse", "HEAD").decode().strip()
    f.run(root, "update-ref", "refs/remotes/origin/main", tip)
    original_git, original_run = g.c.git, g.subprocess.run
    observed, pushed = [], []

    def git(root, *args):
        if args[0] == "fetch":
            return b""
        if args[0] == "push":
            pushed.append(args)
            return b""
        return original_git(root, *args)

    def run(argv, **kwargs):
        if argv[0] == "gh":
            return SimpleNamespace(stdout=b'{"isPrivate":false}')
        if len(argv) > 2 and argv[1] == "-B":
            if not observed:
                return SimpleNamespace(returncode=0)
            if observed[0] == "mutate":
                f.run(
                    root,
                    "-c",
                    "core.hooksPath=/dev/null",
                    "commit",
                    "--allow-empty",
                    "-qm",
                    "Concurrent commit",
                )
                observed[0] = "mutated"
            return SimpleNamespace(returncode=0)
        return original_run(argv, **kwargs)

    monkeypatch.setattr(g.c, "git", git)
    monkeypatch.setattr(g.subprocess, "run", run)
    g.publish(root)
    assert pushed == [("push", g.DESTINATION, tip + ":refs/heads/main")]
    pushed.clear()
    observed.append("mutate")
    with pytest.raises(ValueError, match="checkout changed"):
        g.publish(root)
    assert not pushed


@pytest.mark.parametrize(
    "name",
    [
        ".codex/auth.json",
        ".config/gh/hosts.yml",
        ".kube/config.json",
        ".docker/config.json",
        ".claude/.credentials.json",
    ],
)
def test_credential_namespaces_refused(name):
    with pytest.raises(ValueError):
        g.inspect(name, "100644", b"{}")
