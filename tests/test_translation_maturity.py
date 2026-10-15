"""Adversarial assessor checks; human labels here are synthetic fixture data."""

import copy
import importlib.util
import math
import os
from pathlib import Path
import subprocess
import sys

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/translation_maturity.py"
SPEC = importlib.util.spec_from_file_location("maturity", SCRIPT)
m = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(m)


def bind(root, name, raw):
    (root / name).write_bytes(raw)
    return {"path": name, "sha256": m.digest(raw)}


def row(root, name, stratum="negation", error=True):
    source, target = "Source " + name, "Target " + name
    asset = bind(root, name + ".target", target.encode())
    original = bind(root, name + ".source", source.encode())
    case = {
        "id": name,
        "document_id": name,
        "family_id": name,
        "stratum": stratum,
        "source": source,
        "target": target,
        "material_error": error,
        "artifact": asset,
        "source_document": original,
    }
    decision = {
        "id": name,
        "source_sha256": m.digest(source.encode()),
        "target_sha256": m.digest(target.encode()),
        "artifact_sha256": asset["sha256"],
        "verdict": "defect" if error else "clear",
    }
    return case, decision


def panels(pairs):
    return (
        {"schema": "maturity-calibration-cases-v1", "cases": [p[0] for p in pairs]},
        {"schema": "maturity-calibration-decisions-v1", "decisions": [p[1] for p in pairs]},
    )


def quality_row(root, name, split):
    c, _ = row(root, name)
    q = {
        k: c[k]
        for k in (
            "id",
            "document_id",
            "family_id",
            "source_document",
            "artifact",
            "source",
            "target",
        )
    }
    return q | {
        "split": split,
        "reference": "Reference " + name,
        "critical": 0,
        "major": 0,
        "minor": 0,
    }


def quality_packet(rows):
    return {
        "schema": "maturity-quality-v1",
        "reference_kind": "human_reviewed",
        "annotation_kind": "human",
        "samples": rows,
    }


def planned(q):
    return [
        {
            "id": r["id"],
            "document_id": r["document_id"],
            "family_id": r["family_id"],
            "split": r["split"],
            "source_sha256": m.digest(r["source"].encode()),
            "reference_sha256": m.digest(r["reference"].encode()),
            "source_document_sha256": r["source_document"]["sha256"],
        }
        for r in q["samples"]
    ]


def packet(root, c, d, q=None, basis=None):
    obj = {
        "schema": "translation-maturity-contract-v1",
        "profile": m.PROFILE,
        "scope": "synthetic test fixture only",
        "source_language": "en",
        "target_language": "pt-BR",
        "cases": bind(root, "cases.json", m.encode(c)),
        "decisions": bind(root, "decisions.json", m.encode(d)),
        "quality": None if q is None else bind(root, "quality.json", m.encode(q)),
        "frozen_basis": None if basis is None else bind(root, "basis.json", m.encode(basis)),
        "provenance": {
            "candidate_model": "test-fixture",
            "auditor_model": "test-fixture",
            "reference_kind": "human_reviewed",
            "source_first": True,
            "independent_author": True,
            "sealed_before_gold": True,
            "private_holdout": True,
        },
    }
    path = root / "contract.json"
    raw = m.encode(obj)
    path.write_bytes(raw)
    return path, m.digest(raw), obj


@pytest.fixture
def small(tmp_path):
    c, d = panels([row(tmp_path, "sample")])
    return tmp_path, c, d


def test_cold_read_does_not_reject_legitimate_atime_update(tmp_path):
    path = tmp_path / "cold"
    path.write_bytes(b"data")
    os.utime(path, (1, 2))
    assert m.read(path) == b"data"


@pytest.mark.parametrize(
    "k,n,alpha", [(0, 0, 0.05), (0, 10, 0.05), (12, 12, 0.05), (1, 2, 0.025), (10, 20, 0.05)]
)
def test_CP_against_independent_binomial_sum(k, n, alpha):
    low, high = 0.0, 1.0
    if k:
        for _ in range(70):
            p = (low + high) / 2
            tail = sum(math.comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k, n + 1))
            if tail < alpha:
                low = p
            else:
                high = p
    expected = (low + high) / 2 if k else 0.0
    assert m.cp_lower(k, n, alpha) == pytest.approx(expected, abs=1e-12)


def test_small_sample_cannot_establish_98_and_threshold_is_computed():
    n = math.ceil(math.log(m.ENDPOINT_ALPHA) / math.log(0.98))
    assert m.cp_lower(12, 12, m.ENDPOINT_ALPHA) < 0.98
    assert m.cp_lower(n, n, m.ENDPOINT_ALPHA) >= 0.98
    assert m.cp_lower(n - 1, n - 1, m.ENDPOINT_ALPHA) < 0.98


@pytest.mark.parametrize(
    "fault",
    [
        "empty",
        "duplicate",
        "missing",
        "replay",
        "bool",
        "extra",
        "stratum",
        "verdict",
        "doc_rename",
        "source_duplicate",
    ],
)
def test_calibration_corruptions_refused(small, fault):
    root, c, d = small
    if fault == "empty":
        c["cases"] = []
        d["decisions"] = []
    elif fault == "duplicate":
        c["cases"] *= 2
        d["decisions"] *= 2
    elif fault == "missing":
        d["decisions"] = []
    elif fault == "replay":
        d["decisions"][0]["target_sha256"] = "0" * 64
    elif fault == "bool":
        c["cases"][0]["material_error"] = 1
    elif fault == "extra":
        d["decisions"][0]["score"] = 100
    elif fault == "stratum":
        c["cases"][0]["stratum"] = "unknown"
    elif fault == "verdict":
        d["decisions"][0]["verdict"] = True
    else:
        r, p = row(root, "other")
        if fault == "doc_rename":
            r["source_document"] = copy.deepcopy(c["cases"][0]["source_document"])
        else:
            r["source"] = c["cases"][0]["source"].upper()
            p["source_sha256"] = m.digest(r["source"].encode())
        c["cases"].append(r)
        d["decisions"].append(p)
    with pytest.raises(ValueError):
        m.calibrated(c, d)


def test_shared_family_and_uncertainty_count_as_one_failed_cluster(tmp_path):
    pairs = [row(tmp_path, str(i)) for i in range(5)]
    for r, _ in pairs:
        r["family_id"] = "one-template"
    pairs[-1][1]["verdict"] = "uncertain"
    c, d = panels(pairs)
    result = m.calibrated(c, d)
    assert result["unique_independent_clusters"] == 1
    assert result["case_counts"]["uncertain"] == result["case_counts"]["FN"] == 1
    assert result["bounds"][0]["successful_documents"] == 0


@pytest.mark.parametrize(
    "fault",
    ["hash", "path", "bool", "artifact", "unknown_model", "missing_basis", "missing_quality"],
)
def test_host_binding_and_insufficient_evidence_fail_closed(small, fault):
    root, c, d = small
    path, pin, obj = packet(root, c, d)
    if fault == "hash":
        with pytest.raises(ValueError):
            m.assess(path, "0" * 64)
        return
    if fault == "path":
        obj["cases"]["path"] = "../outside"
    elif fault == "bool":
        obj["provenance"]["private_holdout"] = 1
    elif fault == "artifact":
        (root / c["cases"][0]["artifact"]["path"]).write_bytes(b"swap")
    elif fault == "unknown_model":
        obj["provenance"]["candidate_model"] = None
    raw = m.encode(obj)
    path.write_bytes(raw)
    if fault in ("path", "bool", "artifact"):
        with pytest.raises(ValueError):
            m.assess(path, m.digest(raw))
    else:
        r = m.assess(path, m.digest(raw))
        assert r["status"] == "NOT_QUALIFIED"
        assert not r["semantic_fidelity_proven"] and not r["production_approval"]


@pytest.mark.parametrize("raw", [b'{"x":1,"x":2}', b'{"x":NaN}', b'{"x":Infinity}'])
def test_ambiguous_or_nonfinite_JSON_refused(raw):
    with pytest.raises(ValueError):
        m.parse(raw)


@pytest.mark.parametrize(
    "fault",
    ["critical", "major", "bool", "llm", "overlap", "family", "document", "no_holdout", "small"],
)
def test_MQM_critical_errors_or_inadequate_samples_never_pass(tmp_path, fault):
    q = quality_packet(
        [quality_row(tmp_path, "pub", "public"), quality_row(tmp_path, "dom", "domain_holdout")]
    )
    if fault in ("critical", "major"):
        q["samples"][0][fault] = 1
    elif fault == "bool":
        q["samples"][0]["minor"] = True
    elif fault == "llm":
        q["annotation_kind"] = "llm"
    elif fault == "overlap":
        q["samples"][1]["source"] = q["samples"][0]["source"]
    elif fault == "family":
        q["samples"][1]["family_id"] = q["samples"][0]["family_id"]
    elif fault == "document":
        q["samples"][1]["source_document"] = q["samples"][0]["source_document"]
    elif fault == "no_holdout":
        q["samples"] = q["samples"][:1]
    if fault in ("bool", "overlap", "family", "document"):
        with pytest.raises(ValueError):
            m.quality(q)
    else:
        assert not m.quality(q)["passed"]


@pytest.mark.parametrize(
    "fault", ["source_overlap", "target_mismatch", "coverage_omitted", "basis_stale"]
)
def test_quality_provenance_binding_and_preregistered_coverage(small, fault):
    root, c, d = small
    q = quality_packet([quality_row(root, "quality", "public")])
    basis = {
        "schema": "maturity-preregistered-basis-v1",
        "profile": m.PROFILE,
        "tool_sha256": m.digest(SCRIPT.read_bytes()),
        "cases_sha256": m.digest(m.encode(c)),
        "quality_samples": planned(q),
    }
    if fault == "source_overlap":
        q["samples"][0]["source"] = c["cases"][0]["source"]
    elif fault == "target_mismatch":
        q["samples"][0]["target"] = "falsely claimed text"
    elif fault == "coverage_omitted":
        basis["quality_samples"] = []
    else:
        basis["tool_sha256"] = "0" * 64
    path, pin, _ = packet(root, c, d, q, basis)
    with pytest.raises(ValueError):
        m.assess(path, pin)


@pytest.mark.parametrize("kind", ["leaf", "ancestor", "fifo"])
def test_special_paths_cannot_redirect_or_block(tmp_path, kind):
    target = tmp_path / "data"
    target.write_bytes(b"data")
    if kind == "leaf":
        path = tmp_path / "link"
        path.symlink_to(target)
    elif kind == "ancestor":
        (tmp_path / "link").symlink_to(tmp_path, target_is_directory=True)
        path = tmp_path / "link/data"
    else:
        path = tmp_path / "fifo"
        os.mkfifo(path)
    with pytest.raises((ValueError, OSError)):
        m.read(path)


def test_independent_isolated_cli_ignores_candidate_code_and_refuses_overwrite(small):
    root, c, d = small
    path, pin, _ = packet(root, c, d)
    sentinel = root / "executed"
    (root / "sitecustomize.py").write_text(
        "from pathlib import Path;Path(" + repr(str(sentinel)) + ").touch()"
    )
    external = root / "independent.py"
    external.write_bytes(SCRIPT.read_bytes())
    out = root / "result.json"
    cmd = [
        sys.executable,
        "-I",
        str(external),
        "--contract",
        str(path),
        "--contract-sha256",
        pin,
        "--tool-sha256",
        m.digest(external.read_bytes()),
        "--output",
        str(out),
    ]
    env = dict(os.environ, PYTHONPATH=str(root))
    assert (
        subprocess.run(cmd, env=env, capture_output=True).returncode == 3 and not sentinel.exists()
    )
    assert subprocess.run(cmd, env=env, capture_output=True).returncode == 2
    cmd[cmd.index("--tool-sha256") + 1] = "0" * 64
    assert subprocess.run(cmd, capture_output=True).returncode == 2


def test_calibration_text_must_match_actual_candidate_bytes(small):
    root, c, d = small
    c["cases"][0]["target"] = "Invented candidate representation"
    d["decisions"][0]["target_sha256"] = m.digest(c["cases"][0]["target"].encode())
    path, pin, _ = packet(root, c, d)
    with pytest.raises(ValueError, match="calibration target differs from actual"):
        m.assess(path, pin)


def test_PDF_calibration_cannot_be_promoted_by_text_claims(small):
    root, c, d = small
    c["cases"][0]["artifact"] = bind(root, "candidate.pdf", b"%PDF-unsupported visual case")
    d["decisions"][0]["artifact_sha256"] = c["cases"][0]["artifact"]["sha256"]
    path, pin, _ = packet(root, c, d)
    result = m.assess(path, pin)
    assert result["status"] == "NOT_QUALIFIED"
    assert (
        "PDF_calibration_requires_independent_visual_proof_not_implemented_here"
        in result["reasons"]
    )


@pytest.mark.parametrize(
    "asset_name,raw",
    [
        ("candidate.txt", b"\n%PDF-1.4 ASCII container"),
        ("candidate.txt", b"prefix %PDF-1.4 ASCII container"),
        ("candidate.PDF", b"plain UTF8 payload incorrectly labelled PDF"),
    ],
)
def test_disguised_PDF_never_qualifies_calibration_or_quality(small, asset_name, raw):
    root, c, d = small
    c["cases"][0]["target"] = raw.decode()
    c["cases"][0]["artifact"] = bind(root, asset_name, raw)
    d["decisions"][0]["target_sha256"] = m.digest(raw)
    d["decisions"][0]["artifact_sha256"] = m.digest(raw)
    path, pin, _ = packet(root, c, d)
    result = m.assess(path, pin)
    assert (
        "PDF_calibration_requires_independent_visual_proof_not_implemented_here"
        in result["reasons"]
    )
    # Use a separate source in quality; both panels must deny PDF promotion.
    q = quality_packet([quality_row(root, "quality", "public")])
    q["samples"][0]["target"] = raw.decode()
    q["samples"][0]["artifact"] = bind(root, asset_name, raw)
    path, pin, _ = packet(root, c, d, q)
    result = m.assess(path, pin)
    assert result["status"] == "NOT_QUALIFIED"
    assert "PDF_quality_requires_independent_visual_proof_not_implemented_here" in result["reasons"]


def test_positive_synthetic_threshold_fixture_never_claims_semantic_or_human_proof(tmp_path):
    n = math.ceil(math.log(m.ENDPOINT_ALPHA) / math.log(0.98))
    c, d = panels(
        [
            row(tmp_path, f"{s}-{i}-{label}", s, label)
            for s in m.STRATA
            for i in range(n)
            for label in (True, False)
        ]
    )
    q = quality_packet(
        [
            quality_row(tmp_path, f"{split}-{i}", split)
            for split in ("public", "domain_holdout")
            for i in range(n)
        ]
    )
    basis = {
        "schema": "maturity-preregistered-basis-v1",
        "profile": m.PROFILE,
        "tool_sha256": m.digest(SCRIPT.read_bytes()),
        "cases_sha256": m.digest(m.encode(c)),
        "quality_samples": planned(q),
    }
    path, pin, _ = packet(tmp_path, c, d, q, basis)
    r = m.assess(path, pin)
    assert r["status"] == "QUALIFIED_WITHIN_DECLARED_SCOPE"
    assert not any(
        r[k]
        for k in (
            "human_review_authenticated",
            "semantic_fidelity_proven",
            "production_approval",
            "corpus_approval",
        )
    )
