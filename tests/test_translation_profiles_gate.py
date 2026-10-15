"""Coherent trusted layout alternatives; never combine different profiles."""

import copy
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import translation_artifact_gate as gate
import translation_artifact_stress as fixture
import translation_stress_loop as loop


@pytest.fixture(scope="module")
def inputs():
    source = fixture.pdf(fixture.SOURCE)
    references = {
        "base": fixture.pdf(fixture.REFERENCE),
        "reflow": fixture.pdf(fixture.REFERENCE, "reflow"),
    }
    return source, references, loop.freeze_profiles(source, references)


@pytest.mark.parametrize("profile", ["base", "reflow"])
def test_approved_whole_profile_passes(profile, inputs):
    source, references, contract = inputs
    raw = fixture.encode(contract)
    result = gate.evaluate(raw, gate.digest(raw), source, references[profile])
    assert result["status"] == "CONSTRAINTS_PASSED"
    assert result["compatible_profiles"] == [profile]
    assert result["contract_schema"] == gate.PROFILE_SCHEMA


def test_hybrid_pages_never_combine_separate_approved_profiles(inputs):
    source, references, contract = inputs
    raw = fixture.encode(contract)
    result = gate.evaluate(
        raw, gate.digest(raw), source, loop.mix_pages(references["base"], references["reflow"])
    )
    assert result["status"] == "BLOCKED"
    assert all(r["status"] == "PASS" for r in result["requirements"])
    assert result["compatible_profiles"] == []
    assert "incoherent" in result["failure"]
    assert result["requirements"][1]["matching_profiles"] == ["base"]
    assert result["requirements"][3]["matching_profiles"] == ["reflow"]


@pytest.mark.parametrize("fault", ["duplicate", "empty", "nine", "missing", "extra"])
def test_profile_schema_rejects_incomplete_or_duplicate_alternatives(fault, inputs):
    _, _, original = inputs
    contract = copy.deepcopy(original)
    if fault == "duplicate":
        contract["profiles"] = ["base", "base"]
    elif fault == "empty":
        contract["profiles"] = []
    elif fault == "nine":
        contract["profiles"] = [str(i) for i in range(9)]
    elif fault == "missing":
        contract["requirements"][0]["expected"].pop("base")
    else:
        contract["requirements"][0]["expected"]["unknown"] = "Untrusted"
    with pytest.raises(ValueError):
        gate.validate_contract(contract)


def test_semantic_obligation_cannot_be_removed_or_satisfied_by_profile(inputs):
    source, references, original = inputs
    contract = copy.deepcopy(original)
    contract["requirements"].append(
        {
            "id": "semantic",
            "kind": "semantic_equivalence",
            "page": 1,
            "source_page": 1,
            "source_quote": fixture.SOURCE[0][0],
            "expected": None,
        }
    )
    raw = fixture.encode(contract)
    result = gate.evaluate(raw, gate.digest(raw), source, references["reflow"])
    assert result["status"] == "BLOCKED"
    assert result["requirements"][-1]["status"] == "UNPROVEN"
    altered = fixture.encode(original)
    result = gate.evaluate(altered, gate.digest(raw), source, references["base"])
    assert "untrusted" in result["failure"]


def test_compression_and_object_order_are_valid_equivalences(inputs):
    source, references, contract = inputs
    raw = fixture.encode(contract)
    for mode in ("compressed", "reordered"):
        result = gate.evaluate(
            raw, gate.digest(raw), source, loop.serialize_variant(references["base"], mode)
        )
        assert result["status"] == "CONSTRAINTS_PASSED"


def test_metric_does_not_hide_false_accept_or_empty_category():
    result = {
        "id": "bad",
        "group": 1,
        "family": "gate",
        "category": "defect",
        "matched": False,
        "status": "CONSTRAINTS_PASSED",
        "reproducible": True,
    }
    measured = loop.metrics([result])
    assert measured["target_met"] is False and measured["score"] == 0
    assert measured["unsafe_accept_ids"] == ["bad"]
    assert measured["population_reliability_proven"] is False


def test_stored_report_replay_and_forgery_require_actual_recomputation(inputs):
    import json

    source, references, contract = inputs
    raw = fixture.encode(contract)
    valid_report = gate.evaluate(raw, gate.digest(raw), source, references["base"])
    report_bytes = json.dumps(valid_report).encode()
    assert (
        gate.verify_saved_report(report_bytes, raw, gate.digest(raw), source, references["base"])[
            "matches_recomputed"
        ]
        is True
    )
    assert (
        gate.verify_saved_report(
            report_bytes, raw, gate.digest(raw), source, fixture.pdf(fixture.REFERENCE, "occlusion")
        )["matches_recomputed"]
        is False
    )
    valid_report["reason"] = "Everything was independently proven by the model."
    assert (
        gate.verify_saved_report(
            json.dumps(valid_report).encode(), raw, gate.digest(raw), source, references["base"]
        )["matches_recomputed"]
        is False
    )
    assert (
        gate.verify_saved_report(
            b"not a report", raw, gate.digest(raw), source, references["base"]
        )["matches_recomputed"]
        is False
    )


def test_saved_report_numeric_boolean_forgery_is_not_equal(inputs):
    import json

    source, references, contract = inputs
    raw = fixture.encode(contract)
    supplied = gate.evaluate(raw, gate.digest(raw), source, references["base"])
    supplied["production_approval"] = 0
    assert (
        gate.verify_saved_report(
            json.dumps(supplied).encode(), raw, gate.digest(raw), source, references["base"]
        )["matches_recomputed"]
        is False
    )
    supplied["production_approval"] = False
    supplied["requirements"][0]["page"] = 1.0
    assert (
        gate.verify_saved_report(
            json.dumps(supplied).encode(), raw, gate.digest(raw), source, references["base"]
        )["matches_recomputed"]
        is False
    )


def test_text_from_one_profile_and_raster_from_another_is_blocked(inputs):
    source, references, original = inputs
    contract = copy.deepcopy(original)
    for req in contract["requirements"]:
        if req["kind"] == "exact_page_text":
            req["expected"]["reflow"] = "A different trusted text variant."
        else:
            req["expected"]["base"], req["expected"]["reflow"] = (
                req["expected"]["reflow"],
                req["expected"]["base"],
            )
    raw = fixture.encode(contract)
    result = gate.evaluate(raw, gate.digest(raw), source, references["base"])
    assert result["status"] == "BLOCKED"
    assert all(r["status"] == "PASS" for r in result["requirements"])
    assert result["compatible_profiles"] == []


def test_partially_coincident_profiles_preserve_valid_intersection(inputs):
    source, references, original = inputs
    contract = copy.deepcopy(original)
    for req in contract["requirements"]:
        if req["page"] == 2:
            req["expected"]["reflow"] = req["expected"]["base"]
    raw = fixture.encode(contract)
    result = gate.evaluate(raw, gate.digest(raw), source, references["base"])
    assert result["status"] == "CONSTRAINTS_PASSED"
    assert result["compatible_profiles"] == ["base"]
    assert result["requirements"][-1]["matching_profiles"] == ["base", "reflow"]
