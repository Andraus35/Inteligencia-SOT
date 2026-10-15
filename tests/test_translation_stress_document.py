"""Cross-page provenance and separation of text/visual defects."""

import copy
from collections import Counter
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import translation_stress_document as stress
import translation_challenge_score as score


def test_document_cases_are_new_balanced_and_pages_fully_covered():
    cases = stress.corpus()
    assert cases == stress.corpus()
    assert len(cases) == len({c["id"] for c in cases}) == 24
    assert sum(c["error"] for c in cases) == 12
    assert set(Counter(c["family"] for c in cases).values()) == {2}
    for c in cases:
        assert score.expected_channels(c) == (c["expected_text_error"], c["expected_visual_error"])
    packet = {"cases": cases, "pages": 28}
    assert score.validate_document_layout(packet, {"layout": "block-pages-v1", "pages": 28}) == 28


def test_cross_page_finding_cannot_use_first_page_of_case():
    case = next(c for c in stress.corpus() if c["cross_page"] and c["error"])
    block = case["source"][1]
    finding = {
        "block_id": "b2",
        "source": block["text"],
        "target": case["target"][1]["text"],
        "page": block["page"],
        "category": "accuracy",
        "severity": "major",
        "reason": "changed relation",
        "evidence_channel": "text",
    }
    decision = {"findings": [finding], "text_error": True, "visual_error": False}
    pages = {b["id"]: b["page"] for b in case["source"]}
    score.validate_findings(case, decision, pages)
    decision["findings"][0]["page"] = case["source"][0]["page"]
    with pytest.raises(ValueError, match="page differs"):
        score.validate_findings(case, decision, pages)


def test_layout_rejects_coverage_holes_mismatched_and_boolean_pages():
    packet = {"cases": stress.corpus(), "pages": 28}
    gold = {"layout": "block-pages-v1", "pages": 28}
    for mutation in ("mismatch", "boolean", "gap"):
        bad = copy.deepcopy(packet)
        if mutation == "mismatch":
            bad["cases"][0]["target"][0]["page"] += 1
        elif mutation == "boolean":
            bad["cases"][0]["source"][0]["page"] = True
        else:
            bad["cases"].pop()
        with pytest.raises(ValueError):
            score.validate_document_layout(bad, gold)


def test_false_render_is_not_detected_by_text_rules():
    for c in stress.corpus():
        if c["expected_visual_error"]:
            assert stress.verify.scan(c["source"], c["target"])["findings"] == []
    bad = {"error": True, "family": "visual", "expected_visual_error": "false"}
    with pytest.raises(ValueError, match="channel labels"):
        score.expected_channels(bad)
