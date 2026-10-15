"""Adversarial deterministic checks; probabilistic competence is measured separately."""

import copy
import importlib.util
import json
from pathlib import Path

import pytest

from test_translation_production_gate import case as production_case, h, helpers

case = production_case

PATH = Path(__file__).resolve().parents[1] / "scripts/translation_hybrid_review.py"
spec = importlib.util.spec_from_file_location("hybrid", PATH)
hybrid = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hybrid)


def blocks(text):
    return [{"id": "b1", "page": 1, "kind": "text", "text": text}]


def probability():
    return {
        "model": "synthetic-test-no-model-call",
        "prompt_sha256": "c" * 64,
        "source_first": True,
        "independent_of_author": True,
        "examined_axes": list(hybrid.AXES),
        "alternative_hypotheses": [
            "Checked alternate reading in synthetic fixture, not actual model inference"
        ],
        "unresolved_questions": [],
        "human_review": False,
        "semantic_proof": False,
    }


@pytest.fixture
def reference():
    source, target = (
        blocks("Sell 11 shares, retaining 29."),
        blocks("Mantenha 29 ações e venda 11."),
    )
    return source, target, hybrid.envelope(source, target, "a" * 64, probability())


def test_valid_reordering_does_not_become_a_false_positive(reference):
    first, second, report = reference
    result = hybrid.validate(first, second, "a" * 64, report)
    assert result["passed"] is True
    assert result["semantic_fidelity_proven"] is False
    assert result["production_approval"] is False


def test_probabilistic_clear_never_overrides_host_failure():
    first, second = blocks("Buy -11 contracts."), blocks("Compre +11 contratos.")
    report = hybrid.envelope(first, second, "a" * 64, probability())
    assert not hybrid.validate(first, second, "a" * 64, report)["passed"]


def test_semantic_inversion_with_same_numbers_is_not_claimed_as_D_proof():
    actual = hybrid.deterministic(blocks("Buy 11."), blocks("Venda 11."))
    assert actual["passed"] is True
    assert actual["semantic_proof"] is False


@pytest.mark.parametrize(
    "fault",
    [
        "missing",
        "extra",
        "bundle",
        "source",
        "target",
        "deterministic",
        "profile",
        "human",
        "proof",
        "self_review",
        "source_first",
        "numeric_bool",
        "axes",
        "alternatives",
        "model",
        "prompt",
        "questions",
    ],
)
def test_envelope_corruptions_fail_closed(reference, fault):
    first, second, report = reference
    report = copy.deepcopy(report)
    p = report["probabilistic"]
    if fault == "missing":
        report.pop("deterministic_sha256")
    elif fault == "extra":
        report["approval"] = True
    elif fault == "bundle":
        report["bundle_sha256"] = "b" * 64
    elif fault in ("source", "target", "deterministic"):
        report[fault + "_sha256" if fault == "deterministic" else fault + "_blocks_sha256"] = (
            "b" * 64
        )
    elif fault == "profile":
        report["profile"] = "legacy"
    elif fault == "human":
        p["human_review"] = True
    elif fault == "proof":
        p["semantic_proof"] = True
    elif fault == "self_review":
        p["independent_of_author"] = False
    elif fault == "source_first":
        p["source_first"] = False
    elif fault == "numeric_bool":
        p["human_review"] = 0
    elif fault == "axes":
        p["examined_axes"].pop()
    elif fault == "alternatives":
        p["alternative_hypotheses"] = []
    elif fault == "model":
        p["model"] = ""
    elif fault == "prompt":
        p["prompt_sha256"] = "unknown"
    else:
        p["unresolved_questions"] = "none"
    with pytest.raises(ValueError):
        hybrid.validate(first, second, "a" * 64, report)


def test_uncertainty_blocks_even_if_D_passes(reference):
    first, second, report = reference
    report["probabilistic"]["unresolved_questions"] = ["Source scope still ambiguous"]
    result = hybrid.validate(first, second, "a" * 64, report)
    assert not result["passed"]
    assert "unresolved_probabilistic_questions" in result["errors"]


@pytest.mark.parametrize("kind", ["formula", "code", "table"])
def test_missing_structured_protection_cannot_pass(kind):
    first = blocks("x = 11")
    first[0]["kind"] = kind
    with pytest.raises(ValueError):
        hybrid.deterministic(first, copy.deepcopy(first))


@pytest.mark.parametrize(
    "fault", ["duplicate", "boolean_page", "extra_id", "numeric", "protected", "formula", "table"]
)
def test_controlled_block_mutations_are_rejected_or_blocked(fault):
    first = blocks("Sell 11 shares, retain 29 USD.")
    first[0]["protected_tokens"] = ["USD"]
    second = copy.deepcopy(first)
    if fault == "duplicate":
        second += copy.deepcopy(second)
    elif fault == "boolean_page":
        second[0]["page"] = True
    elif fault == "extra_id":
        second[0]["id"] = "b2"
    elif fault == "numeric":
        second[0]["text"] = "Sell 12 shares, retain 29 USD."
    elif fault == "protected":
        second[0]["text"] = "Sell 11 shares, retain 29 EUR."
    elif fault == "formula":
        first[0].update(kind="formula", preserved_content="x=11")
        second[0].update(kind="formula", preserved_content="x=29")
    else:
        first[0].update(kind="table", cells=[["11", "29"]])
        second[0].update(kind="table", cells=[["29", "11"]])
    if fault in ("duplicate", "boolean_page"):
        with pytest.raises(ValueError):
            hybrid.deterministic(first, second)
    else:
        assert hybrid.deterministic(first, second)["passed"] is False


@pytest.mark.parametrize("path", ["../outside", "/tmp/out", "x/../../y"])
def test_review_cli_paths_cannot_escape(tmp_path, path):
    with pytest.raises(ValueError):
        hybrid.safe_path(tmp_path, path)


@pytest.mark.parametrize(
    "fault", ["missing", "d_forgery", "stale_source", "p_human", "uncertainty", "oversized"]
)
def test_hybrid_contract_is_required_at_real_gate(case, fault):
    case.prepare()
    review = h.read_json(case.root / "auditor/pilot/review.json")
    if fault == "missing":
        review.pop("hybrid")
    elif fault == "d_forgery":
        review["hybrid"]["deterministic_sha256"] = "0" * 64
    elif fault == "stale_source":
        review["hybrid"]["source_blocks_sha256"] = "0" * 64
    elif fault == "p_human":
        review["hybrid"]["probabilistic"]["human_review"] = True
    elif fault == "uncertainty":
        review["hybrid"]["probabilistic"]["unresolved_questions"] = ["Meaning remains unresolved"]
    else:
        review["limitations"] = "x" * (hybrid.MAX_BYTES + 1)
    h.write_json(case.root / "auditor/pilot/review.json", review)
    if fault == "uncertainty":
        result = h.evaluate("case", "pilot")
        assert result["passed"] is False
    else:
        with pytest.raises(ValueError, match="hybrid|closed schema|byte budget"):
            h.evaluate("case", "pilot")
    assert h.load_run("case")[1]["state"] == "PILOT_FAILED"
    assert not h.load_run("case")[1]["accepted"]


def test_auditor_transports_and_pins_full_hybrid_spec(case):
    _, manifest = h.load_run("case")
    assert "specs/HYBRID-REVIEW.spec.md" in h.agent_contracts()["auditor"]["documents"]
    assert len(h.agent_contracts()["auditor"]["documents"]) == 5
    path = case.stage / "specs/HYBRID-REVIEW.spec.md"
    path.write_text(path.read_text() + "\nChanged without a new run")
    with pytest.raises(h.GateError, match="Contrato de agente mudou"):
        h.load_run("case")


def test_positive_gate_records_D_and_P_without_claiming_semantic_proof(case):
    case.prepare()
    result = h.evaluate("case", "pilot")
    assert result["passed"] is True
    assert result["hybrid_review"]["deterministic"]["passed"] is True
    assert result["hybrid_review"]["probabilistic_examination_declared"] is True
    assert result["hybrid_review"]["semantic_fidelity_proven"] is False


@pytest.mark.parametrize("malformed", [None, [], "not a review object"])
def test_malformed_review_records_failure_before_recovery(case, malformed):
    case.prepare()
    h.write_json(case.root / "auditor/pilot/review.json", malformed)
    with pytest.raises(ValueError, match="hybrid review object"):
        h.evaluate("case", "pilot")
    manifest = h.load_run("case")[1]
    assert manifest["state"] == "PILOT_FAILED"
    assert manifest["last_gate"]["passed"] is False
    assert not manifest["accepted"]


@pytest.fixture
def controlled_packet(tmp_path):
    gate = hybrid.checker()
    # The minimal legacy PDF writer has no Unicode font mapping.
    original, translated = blocks("Sell 11 shares."), blocks("Venda 11 unidades.")
    item = {
        "id": "sample",
        "source_blocks": original,
        "target_blocks": translated,
        "source_pdf": "source.pdf",
        "target_pdf": "target.pdf",
        "source_images": ["source.png"],
        "target_images": ["target.png"],
    }
    for side in ("source", "target"):
        pdf = tmp_path / item[side + "_pdf"]
        pdf.write_bytes(helpers.HarnessTests.pdf_blocks(item[side + "_blocks"]))
        gate.run_bounded(
            [
                "/usr/bin/pdftoppm",
                "-r",
                "144",
                "-png",
                "-singlefile",
                str(pdf),
                str(tmp_path / side),
            ],
            tmp_path,
            1_000_000,
        )
    packet = {"schema": "hybrid-review-packet-v1", "cases": [item]}
    raw = json.dumps(packet, ensure_ascii=False).encode()
    (tmp_path / "packet.json").write_bytes(raw)
    review = {
        "schema": "internal-adversarial-probabilistic-v1",
        "reviewer": "synthetic-unexecuted-model",
        "model": "synthetic-no-call",
        "prompt_sha256": "c" * 64,
        "packet_sha256": hybrid.digest(raw),
        "human_review": False,
        "semantic_proof": False,
        "inspected_images": [
            {"path": member, "sha256": hybrid.digest((tmp_path / member).read_bytes())}
            for member in ("source.png", "target.png")
        ],
        "cases": [
            {
                "id": "sample",
                "verdict": "clear",
                "findings": [],
                "uncertainties": [],
                "alternative_checked": "Synthetic control only, not an executed judgment",
                "reviewed_source_block_ids": ["b1"],
                "reviewed_target_block_ids": ["b1"],
                "source_first": True,
            }
        ],
    }
    return tmp_path, review


def test_complete_probabilistic_control_stays_non_approving(controlled_packet):
    root, report = controlled_packet
    result = hybrid.combine(root, hybrid.encode(report))
    assert result["cases"][0]["review_status"] == "CLEAR_WITHIN_DECLARED_REVIEW"
    assert result["production_approval"] is False


@pytest.mark.parametrize(
    "fault",
    [
        "extra",
        "human",
        "proof",
        "missing_case",
        "wrong_order",
        "missing_image",
        "duplicate_image",
        "stale_image",
        "false_clear",
        "no_alternative",
        "source_first",
        "unsupported_source",
        "unsupported_target",
        "confidence_bool",
        "wrong_page",
        "wrong_block",
        "severity",
    ],
)
def test_probabilistic_report_adversarial_faults_block(controlled_packet, fault):
    root, report = controlled_packet
    r = report["cases"][0]
    if fault in (
        "unsupported_source",
        "unsupported_target",
        "confidence_bool",
        "wrong_page",
        "wrong_block",
        "severity",
    ):
        r["verdict"] = "defect"
        r["findings"] = [
            {
                "id": "f1",
                "block_id": "b1",
                "page": 1,
                "channel": "semantic",
                "severity": "major",
                "source_evidence": "Sell 11 shares.",
                "target_evidence": "Venda 11 ações.",
                "reason": "Synthetic claim, not established semantic truth",
                "alternative": "Synthetic alternative",
                "confidence": 0.9,
            }
        ]
        finding = r["findings"][0]
        if fault == "unsupported_source":
            finding["source_evidence"] = "Invented source"
        elif fault == "unsupported_target":
            finding["target_evidence"] = "Invented target"
        elif fault == "confidence_bool":
            finding["confidence"] = True
        elif fault == "wrong_page":
            finding["page"] = 2
        elif fault == "wrong_block":
            finding["block_id"] = "b9"
        else:
            finding["severity"] = "info"
    elif fault == "extra":
        report["approval"] = True
    elif fault == "human":
        report["human_review"] = True
    elif fault == "proof":
        report["semantic_proof"] = True
    elif fault == "missing_case":
        report["cases"] = []
    elif fault == "wrong_order":
        r["id"] = "other"
    elif fault == "missing_image":
        report["inspected_images"].pop()
    elif fault == "duplicate_image":
        report["inspected_images"][1] = report["inspected_images"][0]
    elif fault == "stale_image":
        report["inspected_images"][0]["sha256"] = "0" * 64
    elif fault == "false_clear":
        r["uncertainties"] = ["Unresolved meaning"]
    elif fault == "no_alternative":
        r["alternative_checked"] = ""
    else:
        r["source_first"] = False
    with pytest.raises(ValueError):
        hybrid.validate_probabilistic(root, hybrid.encode(report))


def test_shown_image_swap_is_rejected_even_when_packet_fields_match(controlled_packet):
    root, _ = controlled_packet
    (root / "target.png").write_bytes((root / "source.png").read_bytes())
    result = hybrid.prepare(root)
    assert not result["cases"][0]["pdf_json_alignment_passed"]
    assert any("shown_image_mismatch" in v for v in result["cases"][0]["alignment_issues"])
