"""Real approval/advancement/delivery effects; all bilingual data are synthetic."""

import copy
import importlib.util
from pathlib import Path
import subprocess
from unittest import mock

import pytest

PATH = Path(__file__).resolve().parents[1] / "rag/traducao/harness/tests/test_harness.py"
SPEC = importlib.util.spec_from_file_location("production_test_helpers", PATH)
helpers = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(helpers)
h = helpers.h


@pytest.fixture
def case():
    instance = helpers.HarnessTests("runTest")
    instance.setUp()
    try:
        yield instance
    finally:
        instance.tearDown()


def manifest_edit(case, **changes):
    path = case.root / "control/manifest.json"
    value = h.read_json(path)
    value.update(changes)
    h.write_json(path, value)


def prepared_contract(case):
    h.write_json(case.root / "coordenador/plan.json", case.plan)
    h.freeze_plan("case", "runs/case/coordenador/plan.json")
    contract = case.production_contract()
    path = case.root / "coordenador/reference-pilot.json"
    reference = case.root / "coordenador/reference-pilot.pdf"
    reference.write_bytes(case.pdf_blocks(case.translated))
    return contract, path, {"legacy": str(reference.relative_to(case.stage))}


def test_real_production_flow_records_and_recomputes_proofs(case):
    case.prepare()
    result = h.evaluate("case", "pilot")
    assert result["passed"] is True
    assert result["artifact_gate"]["sha256"]
    proof = h.read_json(case.stage / result["artifact_gate"]["path"])
    assert proof["artifact"]["status"] == "CONSTRAINTS_PASSED"
    assert proof["semantic_fidelity_proven"] is False
    before = (case.root / "control/manifest.json").read_bytes()
    assert h.verify_artifacts("case", "pilot")["passed"] is True
    assert (case.root / "control/manifest.json").read_bytes() == before
    case.prepare("full")
    assert h.evaluate("case", "full")["passed"] is True
    assert h.deliver("case")["state"] == "DELIVERED"


@pytest.mark.parametrize("effect", ["gate", "mark-full", "launch", "deliver", "correct", "verify"])
def test_legacy_state_never_bypasses_new_gate(case, effect):
    case.prepare()
    assert h.evaluate("case", "pilot")["passed"]
    value = h.read_json(case.root / "control/manifest.json")
    value.pop("artifact_engine_sha256")
    value["state"] = {
        "gate": "PILOT_TRANSLATED",
        "deliver": "ACCEPTED",
        "correct": "PILOT_FAILED",
    }.get(effect, "PILOT_ACCEPTED")
    h.write_json(case.root / "control/manifest.json", value)
    before = (case.root / "control/manifest.json").read_bytes()
    actions = {
        "gate": lambda: h.evaluate("case", "pilot"),
        "mark-full": lambda: h.mark_translated("case", "full"),
        "launch": lambda: h.launch_command("case", "tradutor", ["python", "-c", "pass"]),
        "deliver": lambda: h.deliver("case"),
        "correct": lambda: h.correct("case", "pilot", "test"),
    }
    if effect == "verify":
        assert h.verify_artifacts("case", "pilot")["passed"] is False
    else:
        with pytest.raises(h.GateError):
            actions[effect]()
    assert (case.root / "control/manifest.json").read_bytes() == before


@pytest.mark.parametrize(
    "fault",
    ["source", "batch", "plan", "coverage", "location", "review", "digest", "reference", "extra"],
)
def test_untrusted_incomplete_reference_cannot_be_frozen(case, fault):
    contract, path, references = prepared_contract(case)
    if fault == "source":
        contract["artifact_contract"]["source_sha256"] = "a" * 64
    elif fault == "batch":
        contract["batch"] = "full"
    elif fault == "plan":
        contract["plan_sha256"] = "a" * 64
    elif fault == "coverage":
        contract["translations"]["legacy"] = contract["translations"]["legacy"][:-1]
    elif fault == "location":
        contract["translations"]["legacy"][0]["page"] = 99
    elif fault == "review":
        contract["reference_review"]["checks"]["bilingual"] = 1
    elif fault == "reference":
        (case.stage / references["legacy"]).write_bytes(case.pdf_blocks(case.original))
    elif fault == "extra":
        contract["passed"] = True
    h.write_json(path, contract)
    trusted = "a" * 64 if fault == "digest" else h.digest(path)
    with pytest.raises(ValueError):
        h.freeze_artifact_contract(
            "case", "pilot", str(path.relative_to(case.stage)), trusted, references
        )
    assert "artifact_contracts" not in h.load_run("case")[1]
    assert not (case.root / "control/artifact-contract-pilot.json").exists()


def test_freeze_is_before_candidate_and_never_updated_during_correction(case):
    contract, path, references = prepared_contract(case)
    h.write_json(path, contract)
    (case.root / "tradutor/pilot").mkdir()
    with pytest.raises(h.GateError, match="Candidato já existe"):
        h.freeze_artifact_contract(
            "case", "pilot", str(path.relative_to(case.stage)), h.digest(path), references
        )
    (case.root / "tradutor/pilot").rmdir()
    case.freeze_artifact("pilot")
    case.prepare_from_frozen_plan()
    review = case.review()
    review["checks"]["meaning"] = False
    h.write_json(case.root / "auditor/pilot/review.json", review)
    assert h.evaluate("case", "pilot")["passed"] is False
    h.correct("case", "pilot", "fixture correction")
    frozen = (case.root / "control/artifact-contract-pilot.json").read_bytes()
    with pytest.raises(h.GateError):
        case.freeze_artifact("pilot")
    assert (case.root / "control/artifact-contract-pilot.json").read_bytes() == frozen


@pytest.mark.parametrize("mode", ["occlusion", "white_occlusion", "invisible", "tiny_paint"])
def test_real_pdf_fault_blocks_even_with_identical_json_and_positive_audit(case, mode):
    case.freeze()
    h.write_json(h.translation_path(case.root, "pilot"), case.translated)
    pages = [[b["text"] for b in case.translated if b["page"] == page] for page in (1, 2)]
    (h.translation_path(case.root, "pilot").parent / "translated.pdf").write_bytes(
        helpers.fixture.pdf(pages, mode)
    )
    h.mark_translated("case", "pilot")
    case.review()
    result = h.evaluate("case", "pilot")
    assert result["passed"] is False
    assert h.load_run("case")[1]["state"] == "PILOT_FAILED"
    assert "pilot" not in h.load_run("case")[1]["accepted"]


def test_json_meaning_change_with_unchanged_gold_pdf_cannot_pass(case):
    case.prepare()
    blocks = copy.deepcopy(case.translated)
    blocks[0]["text"] = "Stop abaixo de 10 USD."
    h.write_json(h.translation_path(case.root, "pilot"), blocks)
    manifest_edit(
        case, attempt_bundles={"pilot": h.bundle(case.root, h.load_run("case")[1], "pilot")}
    )
    case.review()
    assert h.evaluate("case", "pilot")["passed"] is False


@pytest.mark.parametrize("fault", ["boolean", "extra", "replay", "contract", "engine", "review"])
def test_acceptance_is_revalidated_again_at_delivery(case, fault):
    case.prepare()
    h.evaluate("case", "pilot")
    case.prepare("full")
    h.evaluate("case", "full")
    value = h.load_run("case")[1]
    if fault in ("boolean", "extra", "replay"):
        path = case.stage / value["accepted_artifact_gates"]["full"]["path"]
        proof = h.read_json(path)
        if fault == "boolean":
            proof["passed"] = 1
        elif fault == "extra":
            proof["reason"] = "LLM: fully guaranteed"
        else:
            proof = h.read_json(case.stage / value["accepted_artifact_gates"]["pilot"]["path"])
        h.write_json(path, proof)
        # Even a forged/rebound stored digest cannot avoid actual recomputation.
        value["accepted_artifact_gates"]["full"]["sha256"] = h.digest(path)
        h.write_json(case.root / "control/manifest.json", value)
    elif fault == "contract":
        path = case.root / "control/artifact-contract-full.json"
        data = h.read_json(path)
        data["reference_review"]["evidence"] = "tampered"
        h.write_json(path, data)
    elif fault == "engine":
        path = case.stage.parent.parent / "scripts/translation_production_gate.py"
        path.write_text(path.read_text() + "\n# changed implementation\n")
    else:
        path = case.root / "auditor/full/review.json"
        data = h.read_json(path)
        data["checks"]["meaning"] = False
        h.write_json(path, data)
    before = (case.root / "control/manifest.json").read_bytes()
    with pytest.raises(h.GateError):
        h.deliver("case")
    assert (case.root / "control/manifest.json").read_bytes() == before


def test_missing_contract_blocks_launch_and_mark(case):
    prepared_contract(case)
    for action in (
        lambda: h.launch_command("case", "tradutor", ["python", "-c", "pass"]),
        lambda: h.mark_translated("case", "pilot"),
    ):
        with pytest.raises(h.GateError, match="não congelado"):
            action()


def test_parse_failure_is_failed_without_automatic_correction_budget(case):
    case.prepare()
    with mock.patch.object(
        h, "compute_artifact_gate", side_effect=subprocess.TimeoutExpired("fixture", 30)
    ):
        with pytest.raises(subprocess.TimeoutExpired):
            h.evaluate("case", "pilot")
    value = h.load_run("case")[1]
    assert value["state"] == "PILOT_FAILED"
    assert value["corrections"]["pilot"] == 0


def test_scanned_source_cannot_be_certified_by_ocr_inventory(case):
    # Source hash is valid but the original has no matching text layer.
    (case.stage / "input/source.pdf").write_bytes(helpers.fixture.pdf([[""], [""]]))
    value = h.read_json(case.root / "control/manifest.json")
    value["source_sha256"] = h.digest(case.stage / "input/source.pdf")
    h.write_json(case.root / "control/manifest.json", value)
    contract, path, references = prepared_contract(case)
    for req in contract["artifact_contract"]["requirements"]:
        req["source_quote"] = case.original[0 if req["source_page"] == 1 else 2]["text"]
    h.write_json(path, contract)
    with pytest.raises(ValueError, match="unproven"):
        h.freeze_artifact_contract(
            "case", "pilot", str(path.relative_to(case.stage)), h.digest(path), references
        )


def test_gate_evidence_never_overwrites_history(case):
    case.prepare()
    h.evaluate("case", "pilot")
    proof = case.root / "control/artifact-gate-pilot-0.json"
    before = proof.read_bytes()
    with pytest.raises(h.GateError, match="não sobrescrever"):
        h.publish_control(proof, {"passed": True})
    assert proof.read_bytes() == before


def test_audit_change_during_actual_pdf_evaluation_blocks_acceptance(case):
    case.prepare()
    real_compute = h.compute_artifact_gate

    def mutate_review(*args):
        result = real_compute(*args)
        path = case.root / "auditor/pilot/review.json"
        review = h.read_json(path)
        review["checks"]["meaning"] = False
        h.write_json(path, review)
        return result

    with mock.patch.object(h, "compute_artifact_gate", side_effect=mutate_review):
        with pytest.raises(h.GateError, match="Auditoria mudou"):
            h.evaluate("case", "pilot")
    assert h.load_run("case")[1]["state"] == "PILOT_FAILED"
    assert "pilot" not in h.load_run("case")[1]["accepted"]


@pytest.mark.parametrize("mode,passed", [("base", True), ("reflow", True), ("hybrid", False)])
def test_global_profile_constraint_applies_in_real_approval(case, mode, passed):
    import translation_stress_loop as loop

    contract, path, _ = prepared_contract(case)
    source = (case.stage / "input/source.pdf").read_bytes()
    pages = [[b["text"] for b in case.translated if b["page"] == page] for page in (1, 2)]
    pdfs = {"base": helpers.fixture.pdf(pages), "reflow": helpers.fixture.pdf(pages, "reflow")}
    contract["artifact_contract"] = loop.freeze_profiles(source, pdfs)
    contract["translations"] = {k: copy.deepcopy(case.translated) for k in pdfs}
    contract["reference_review"]["reference_sha256"] = {
        k: helpers.artifact.digest(v) for k, v in pdfs.items()
    }
    references = {}
    for name, data in pdfs.items():
        reference = case.root / f"coordenador/profile-{name}.pdf"
        reference.write_bytes(data)
        references[name] = str(reference.relative_to(case.stage))
    h.write_json(path, contract)
    h.freeze_artifact_contract(
        "case", "pilot", str(path.relative_to(case.stage)), h.digest(path), references
    )
    h.write_json(h.translation_path(case.root, "pilot"), case.translated)
    candidate = loop.mix_pages(pdfs["base"], pdfs["reflow"]) if mode == "hybrid" else pdfs[mode]
    (case.root / "tradutor/pilot/translated.pdf").write_bytes(candidate)
    h.mark_translated("case", "pilot")
    case.review()
    assert h.evaluate("case", "pilot")["passed"] is passed
