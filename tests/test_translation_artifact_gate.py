"""Meaningful PDF regressions: identity, trust, fail-closed and unsupported semantics."""

import copy
from pathlib import Path
import subprocess
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import translation_artifact_gate as gate
import translation_artifact_stress as stress


@pytest.fixture(scope="module")
def inputs():
    source = stress.pdf(stress.SOURCE)
    target = stress.pdf(stress.REFERENCE)
    return source, target, stress.freeze(source, target)


@pytest.mark.parametrize("index", range(32))
def test_real_pdf_stress_contract(index, inputs):
    source, target, contract = inputs
    case = stress.scenarios(contract, source, target)[index]
    result = gate.evaluate(case["contract"], case["trusted_digest"], case["source"], case["target"])
    assert result["status"] == (
        "CONSTRAINTS_PASSED" if case["category"] == "valid" else "BLOCKED"
    ), case["id"]
    assert result["production_approval"] is False
    assert result["semantic_fidelity_proven"] is False
    if case["category"] == "unproven":
        assert result["requirements"][-1]["status"] == "UNPROVEN"


def test_visible_occlusion_is_caught_when_extraction_matches(inputs):
    source, target, contract = inputs
    bad = stress.pdf(stress.REFERENCE, "occlusion")
    raw = stress.encode(contract)
    result = gate.evaluate(raw, gate.digest(raw), source, bad)
    assert result["status"] == "BLOCKED"
    assert [r["status"] for r in result["requirements"]] == ["PASS", "FAIL", "PASS", "PASS"]
    assert gate.digest(bad) != gate.digest(target)


def test_timeout_cannot_grant_partial_success(inputs, monkeypatch):
    source, target, contract = inputs
    raw = stress.encode(contract)

    def timeout(*args, **kwargs):
        raise subprocess.TimeoutExpired("pdftotext", 30)

    monkeypatch.setattr(gate.subprocess, "run", timeout)
    result = gate.evaluate(raw, gate.digest(raw), source, target)
    assert result["status"] == "BLOCKED"
    assert result["requirements"] == []
    assert "timed out" in result["failure"]


def test_render_failure_never_uses_stale_image(inputs, monkeypatch):
    source, target, contract = inputs
    original = gate.subprocess.run
    calls = 0

    def fail_second_page(command, **kwargs):
        nonlocal calls
        if command[0] == str(gate.TOOLS["raster"]):
            calls += 1
            if calls == 2:
                return subprocess.CompletedProcess(command, 0, b"", b"")
        return original(command, **kwargs)

    monkeypatch.setattr(gate.subprocess, "run", fail_second_page)
    raw = stress.encode(contract)
    result = gate.evaluate(raw, gate.digest(raw), source, target)
    assert result["status"] == "BLOCKED"
    assert result["requirements"] == []


def test_unicode_not_normalized_and_json_constants_rejected():
    assert gate.normalize_text("A Α") != gate.normalize_text("A A")
    assert gate.normalize_text("≥ 37") != gate.normalize_text("> 37")
    assert gate.normalize_text("café") != gate.normalize_text("cafe\u0301")
    with pytest.raises(ValueError):
        gate.parse(b'{"expected": NaN}')


def test_nonsemantic_profile_pass_is_explicit(inputs):
    source, target, contract = inputs
    raw = stress.encode(contract)
    result = gate.evaluate(raw, gate.digest(raw), source, target)
    assert result["status"] == "CONSTRAINTS_PASSED"
    assert "identity" in result["scope"]
    assert result["semantic_fidelity_proven"] is False


def test_no_optional_requirement_or_empty_manifest(inputs):
    _, _, contract = inputs
    invalid = copy.deepcopy(contract)
    invalid["requirements"] = []
    with pytest.raises(ValueError, match="budget"):
        gate.validate_contract(invalid)
    invalid = copy.deepcopy(contract)
    invalid["requirements"][0]["mandatory"] = False
    with pytest.raises(ValueError, match="schema"):
        gate.validate_contract(invalid)


def test_input_and_process_output_budgets(tmp_path):
    path = tmp_path / "large"
    path.write_bytes(b"abcd")
    with pytest.raises(ValueError, match="input byte budget"):
        gate.bounded_read(path, 3)
    assert gate.bounded_read(path, 4) == b"abcd"
    with pytest.raises(ValueError, match="output budget"):
        gate.run_bounded([sys.executable, "-c", "print('abcd')"], tmp_path, 3)


def test_real_subprocess_resources_and_locale(tmp_path):
    result = gate.run_bounded(
        [
            sys.executable,
            "-c",
            "import resource, os; print(resource.getrlimit(resource.RLIMIT_AS)[0]); print(resource.getrlimit(resource.RLIMIT_FSIZE)[0]); print(os.environ['LC_ALL'])",
        ],
        tmp_path,
        1000,
    )
    assert result.decode().splitlines() == [str(768 * 1024 * 1024), "24000000", "C"]


def test_report_paths_cannot_modify_harness_or_history():
    with pytest.raises(ValueError, match="outside"):
        gate.confined_output(gate.REPO / "rag/traducao/harness/policy.json")
    with pytest.raises(ValueError, match="overwrite"):
        gate.confined_output(gate.REPO / "docs/translation-verification-stress-documento.json")
    assert (
        gate.confined_output(gate.REPO / "rag/traducao/work/new-artifact-proof.json").name
        == "new-artifact-proof.json"
    )


def test_snapshot_processing_uses_private_copy(inputs, monkeypatch):
    source, _, contract = inputs
    original = gate.run_bounded
    seen = []

    def inspect(command, directory, output_limit):
        frozen = next(Path(x) for x in command if x.endswith("frozen.pdf"))
        assert frozen.parent == directory
        assert frozen.read_bytes() == source
        assert directory.stat().st_mode & 0o077 == 0
        seen.append(frozen)
        return original(command, directory, output_limit)

    monkeypatch.setattr(gate, "run_bounded", inspect)
    pages = gate.snapshot_pdf(source, contract["runtime"])
    assert len(pages) == 2 and len(seen) == 3
    assert not seen[0].exists()


def test_deep_json_does_not_grant_success(inputs):
    source, target, _ = inputs
    raw = b"[" * 2000 + b"0" + b"]" * 2000
    result = gate.evaluate(raw, gate.digest(raw), source, target)
    assert result["status"] == "BLOCKED"
    assert result["requirements"] == []


def test_nonregular_and_symlink_inputs_refused_without_blocking(tmp_path):
    import os

    fifo = tmp_path / "fifo"
    os.mkfifo(fifo)
    with pytest.raises(ValueError, match="regular"):
        gate.bounded_read(fifo, 100)
    regular = tmp_path / "file"
    regular.write_bytes(b"data")
    link = tmp_path / "link"
    link.symlink_to(regular)
    with pytest.raises(OSError):
        gate.bounded_read(link, 100)


def test_atomic_report_publication_is_exclusive_and_complete(tmp_path):
    path = tmp_path / "report.json"
    gate.publish_report(path, {"status": "BLOCKED", "production_approval": False})
    original = path.read_bytes()
    assert gate.parse(original)["status"] == "BLOCKED"
    with pytest.raises(FileExistsError):
        gate.publish_report(path, {"status": "CONSTRAINTS_PASSED"})
    assert path.read_bytes() == original
    assert list(tmp_path.iterdir()) == [path]


def test_interrupted_publication_has_no_partial_final_report(tmp_path, monkeypatch):
    def interrupt(*args):
        raise OSError("publication interrupted")

    monkeypatch.setattr(gate.os, "link", interrupt)
    with pytest.raises(OSError):
        gate.publish_report(tmp_path / "report.json", {"status": "CONSTRAINTS_PASSED"})
    assert not list(tmp_path.iterdir())


def test_cli_input_failure_has_distinct_safe_exit(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "gate",
            "--contract",
            str(tmp_path / "missing"),
            "--trusted-contract-sha256",
            "0" * 64,
            "--source",
            "missing.pdf",
            "--target",
            "missing.pdf",
            "--output",
            str(gate.REPO / "rag/traducao/work/nonexistent-input-report.json"),
        ],
    )
    assert gate.main() == 3
    assert '"production_approval": false' in capsys.readouterr().err
