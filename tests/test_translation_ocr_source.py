"""Synthetic scan provenance and real approval effects; never human book gold."""

import copy
import importlib.util
import json
from pathlib import Path
import re
from unittest import mock
import zlib

import pytest

PATH = Path(__file__).with_name("test_translation_production_gate.py")
SPEC = importlib.util.spec_from_file_location("ocr_integration_helpers", PATH)
helpers = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(helpers)
h = helpers.h
artifact = helpers.helpers.artifact


def image_pdf(rasters):
    objects = [b"", b""]
    page_ids = []
    for raster in rasters:
        match = re.match(rb"P6\s+(\d+)\s+(\d+)\s+255\s", raster)
        width, height = int(match[1]), int(match[2])
        page = len(objects) + 1
        page_ids.append(page)
        stream = f"q {width / 2} 0 0 {height / 2} 0 0 cm /Scan Do Q".encode()
        compressed = zlib.compress(raster[match.end() :])
        objects.extend(
            [
                f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {width / 2} {height / 2}] /Resources << /XObject << /Scan {page + 2} 0 R >> >> /Contents {page + 1} 0 R >>".encode(),
                f"<< /Length {len(stream)} >>\nstream\n".encode() + stream + b"\nendstream",
                f"<< /Type /XObject /Subtype /Image /Width {width} /Height {height} /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /FlateDecode /Length {len(compressed)} >>\nstream\n".encode()
                + compressed
                + b"\nendstream",
            ]
        )
    objects[0] = b"<< /Type /Catalog /Pages 2 0 R >>"
    objects[1] = (
        f"<< /Type /Pages /Count {len(page_ids)} /Kids [{' '.join(f'{n} 0 R' for n in page_ids)}] >>".encode()
    )
    data = bytearray(b"%PDF-1.4\n")
    offsets = [0]
    for index, obj in enumerate(objects, 1):
        offsets.append(len(data))
        data.extend(f"{index} 0 obj\n".encode() + obj + b"\nendobj\n")
    start = len(data)
    data.extend(f"xref\n0 {len(offsets)}\n0000000000 65535 f \n".encode())
    for offset in offsets[1:]:
        data.extend(f"{offset:010d} 00000 n \n".encode())
    data.extend(
        f"trailer\n<< /Size {len(offsets)} /Root 1 0 R >>\nstartxref\n{start}\n%%EOF\n".encode()
    )
    return bytes(data)


@pytest.fixture
def case():
    instance = helpers.helpers.HarnessTests("runTest")
    instance.setUp()
    try:
        instance.ocr = h.artifact_engine(h.load_run("case")[1]).ocr_checker()
        native = (instance.stage / "input/source.pdf").read_bytes()
        rasters = [instance.ocr.render_page(native, n, artifact.runtime()) for n in (1, 2)]
        # Includes a genuinely empty original page, outside the pilot.
        blank = helpers.helpers.fixture.pdf([[]])
        rasters.append(instance.ocr.render_page(blank, 1, artifact.runtime()))
        instance.scan = image_pdf(rasters)
        (instance.stage / "input/source.pdf").write_bytes(instance.scan)
        manifest = h.read_json(instance.root / "control/manifest.json")
        manifest["source_sha256"] = artifact.digest(instance.scan)
        h.write_json(instance.root / "control/manifest.json", manifest)
        h.write_json(instance.root / "coordenador/plan.json", instance.plan)
        h.freeze_plan("case", "runs/case/coordenador/plan.json")
        manifest = h.load_run("case")[1]
        engine = {
            "name": "synthetic-observation-not-executed",
            "version": "fixture1",
            "binary_sha256": "a" * 64,
            "weights_sha256": "b" * 64,
            "configuration_sha256": "c" * 64,
        }
        pages = []
        regions = []
        observations = []
        for number in (1, 2, 3):
            raster = instance.ocr.render_page(instance.scan, number, artifact.runtime())
            match = re.match(rb"P6\s+(\d+)\s+(\d+)\s+255\s", raster)
            blocks = [b for b in instance.original if b["page"] == number]
            pages.append(
                {
                    "page": number,
                    "width": int(match[1]),
                    "height": int(match[2]),
                    "raster_sha256": artifact.digest(raster),
                    "block_ids": [b["id"] for b in blocks],
                }
            )
            for index, block in enumerate(blocks):
                bbox = [70, 75 + index * 60, 900, 120 + index * 60]
                cells = []
                if block["kind"] == "table":
                    for row, values in enumerate(block["cells"]):
                        for column, text in enumerate(values):
                            cell_box = [
                                80 + column * 150,
                                136 + row * 20,
                                220 + column * 150,
                                154 + row * 20,
                            ]
                            cells.append(
                                {
                                    "row": row,
                                    "column": column,
                                    "text": text,
                                    "bbox": cell_box,
                                    "crop_sha256": artifact.digest(
                                        instance.ocr.crop(raster, cell_box)
                                    ),
                                }
                            )
                regions.append(
                    {
                        "block_id": block["id"],
                        "page": number,
                        "kind": block["kind"],
                        "bbox": bbox,
                        "crop_sha256": artifact.digest(instance.ocr.crop(raster, bbox)),
                        "text": block["text"],
                        "block_sha256": artifact.digest(instance.ocr.encode(block)),
                        "ocr_region_id": "obs-" + block["id"],
                        "correction_reason": "",
                        "cells": cells,
                        "relations": [],
                    }
                )
                observations.append(
                    {
                        "id": "obs-" + block["id"],
                        "page": number,
                        "bbox": bbox,
                        "text": block["text"],
                    }
                )
        instance.observation = {
            "schema": instance.ocr.OBSERVATION_SCHEMA,
            "source_sha256": artifact.digest(instance.scan),
            "engine": engine,
            "regions": observations,
        }
        instance.ocr_contract = {
            "schema": instance.ocr.SCHEMA,
            "run_id": "case",
            "plan_sha256": manifest["plan_sha256"],
            "source_sha256": artifact.digest(instance.scan),
            "source_language": "en",
            "runtime": artifact.runtime(),
            "dpi": 144,
            "pages": pages,
            "regions": regions,
            "ocr_output_sha256": artifact.digest(instance.ocr.encode(instance.observation)),
            "ocr_engine": engine,
            "review": {
                "role": "auditor",
                "reviewer": "synthetic-reference-author-not-human",
                "independent_of_ocr": True,
                "evidence": "Synthetic identity fixture only; no visual/semantic human reference",
                "checks": {
                    k: True
                    for k in (
                        "raster",
                        "transcription",
                        "inventory",
                        "relations",
                        "ambiguities_resolved",
                    )
                },
                "examined_block_ids": [b["id"] for b in instance.original],
                "examined_cell_ids": [f"b2:{r}:{c}" for r in range(2) for c in range(2)],
            },
        }
        yield instance
    finally:
        instance.tearDown()


def verify(case, contract=None, observation=None, trust=None):
    contract = contract if contract is not None else case.ocr_contract
    raw = case.ocr.encode(contract)
    data = case.ocr.encode(observation if observation is not None else case.observation)
    return case.ocr.validate(
        raw, trust or artifact.digest(raw), h.load_run("case")[1], case.plan, case.scan, data
    )


def freeze_ocr(case):
    path = case.root / "coordenador/source-ocr.json"
    obs = case.root / "coordenador/observations.json"
    # encode bytes exactly as the digest approved outside the candidate.
    path.write_bytes(case.ocr.encode(case.ocr_contract))
    obs.write_bytes(case.ocr.encode(case.observation))
    return h.freeze_source_ocr(
        "case", str(path.relative_to(case.stage)), str(obs.relative_to(case.stage)), h.digest(path)
    )


def freeze_target(case, batch):
    manifest = h.load_run("case")[1]
    target = case.pdf_blocks(case.translated)
    snapshot = artifact.snapshot_pdf(target, artifact.runtime())
    requirements = [
        {
            "id": f"{kind}-{page['page']}",
            "kind": kind,
            "page": page["page"],
            "source_page": page["page"],
            "source_quote": next(b["text"] for b in case.original if b["page"] == page["page"]),
            "expected": page[field],
        }
        for page in snapshot
        for kind, field in (("exact_page_text", "text"), ("exact_page_raster", "raster_sha256"))
    ]
    contract = case.production_contract(batch)
    contract.update(
        schema="translation-production-contract-v2",
        source_ocr_sha256=manifest["source_ocr"]["sha256"],
    )
    contract["artifact_contract"] = {
        "schema": artifact.SCHEMA,
        "source_sha256": artifact.digest(case.scan),
        "runtime": artifact.runtime(),
        "target_pages": 2,
        "requirements": requirements,
    }
    path = case.root / f"coordenador/reference-{batch}.json"
    reference = case.root / f"coordenador/reference-{batch}.pdf"
    h.write_json(path, contract)
    reference.write_bytes(target)
    h.freeze_artifact_contract(
        "case",
        batch,
        str(path.relative_to(case.stage)),
        h.digest(path),
        {"legacy": str(reference.relative_to(case.stage))},
    )


def prepare_candidate(case, batch="pilot"):
    freeze_target(case, batch)
    path = h.translation_path(case.root, batch)
    h.write_json(path, case.translated)
    (path.parent / "translated.pdf").write_bytes(case.pdf_blocks(case.translated))
    h.mark_translated("case", batch)
    case.review(batch)


def test_scan_reference_chain_and_empty_page_verified(case):
    assert all(
        not p["text"] for p in artifact.snapshot_pdf(case.scan, artifact.runtime(), render=False)
    )
    result = verify(case)
    assert result["passed"] and len(result["pages"]) == 3
    assert result["reviewer_authenticated"] is False
    assert result["transcription_accuracy_proven"] is False


@pytest.mark.parametrize(
    "fault",
    [
        "digest",
        "source",
        "plan",
        "run",
        "language",
        "dpi",
        "dpi-bool",
        "runtime",
        "page-missing",
        "page-reordered",
        "page-hash",
        "page-dim",
        "page-bool",
        "empty-page-ids",
        "region-missing",
        "region-extra",
        "region-reordered",
        "region-text",
        "region-page-bool",
        "region-kind",
        "block-hash",
        "crop",
        "bbox-negative",
        "bbox-bool",
        "bbox-float",
        "bbox-empty",
        "bbox-outside",
        "overlap",
        "raw-digest",
        "raw-engine",
        "raw-extra",
        "raw-missing",
        "raw-page",
        "raw-bbox",
        "correction-unexplained",
        "cell-missing",
        "cell-duplicate",
        "cell-content",
        "cell-row-bool",
        "cell-outside",
        "cell-overlap",
        "cell-crop",
        "review-self",
        "review-bool",
        "review-missing-block",
        "review-missing-cell",
        "ambiguity",
        "extra-key",
        "edge-dangling",
        "edge-self",
        "edge-cycle",
        "edge-duplicate",
        "continuation-reversed",
    ],
)
def test_source_corruptions_rejected_even_if_producer_rehashes(case, fault):
    contract = copy.deepcopy(case.ocr_contract)
    observation = copy.deepcopy(case.observation)
    region = contract["regions"][0]
    cell = contract["regions"][1]["cells"][0]
    trust = None
    if fault == "digest":
        trust = "0" * 64
    elif fault in ("source", "plan"):
        contract[f"{fault}_sha256"] = "0" * 64
    elif fault == "run":
        contract["run_id"] = "other"
    elif fault == "language":
        contract["source_language"] = "pt-BR"
    elif fault.startswith("dpi"):
        contract["dpi"] = True if fault == "dpi-bool" else 300
    elif fault == "runtime":
        contract["runtime"]["raster"] = "0" * 64
    elif fault == "page-missing":
        contract["pages"].pop()
    elif fault == "page-reordered":
        contract["pages"].reverse()
    elif fault == "page-hash":
        contract["pages"][0]["raster_sha256"] = "0" * 64
    elif fault == "page-dim":
        contract["pages"][0]["width"] += 1
    elif fault == "page-bool":
        contract["pages"][0]["page"] = True
    elif fault == "empty-page-ids":
        contract["pages"][2]["block_ids"] = ["b1"]
    elif fault == "region-missing":
        contract["regions"].pop()
    elif fault == "region-extra":
        contract["regions"].append(copy.deepcopy(region))
    elif fault == "region-reordered":
        contract["regions"].reverse()
    elif fault == "region-text":
        region["text"] = region["text"].replace("10", "11")
    elif fault == "region-page-bool":
        region["page"] = True
    elif fault == "region-kind":
        region["kind"] = "formula"
    elif fault == "block-hash":
        region["block_sha256"] = "0" * 64
    elif fault == "crop":
        region["crop_sha256"] = "0" * 64
    elif fault == "bbox-negative":
        region["bbox"][0] = -1
    elif fault == "bbox-bool":
        region["bbox"][0] = True
    elif fault == "bbox-float":
        region["bbox"][0] = 70.0
    elif fault == "bbox-empty":
        region["bbox"][2] = region["bbox"][0]
    elif fault == "bbox-outside":
        region["bbox"][2] = 5000
    elif fault == "overlap":
        region["bbox"][3] = 180
        observation["regions"][0]["bbox"] = region["bbox"]
    elif fault == "raw-digest":
        contract["ocr_output_sha256"] = "0" * 64
    elif fault == "raw-engine":
        observation["engine"]["version"] = "other"
    elif fault == "raw-extra":
        observation["regions"].append(dict(observation["regions"][0], id="extra"))
    elif fault == "raw-missing":
        observation["regions"].pop()
    elif fault == "raw-page":
        observation["regions"][0]["page"] = 2
    elif fault == "raw-bbox":
        observation["regions"][0]["bbox"][0] += 1
    elif fault == "correction-unexplained":
        observation["regions"][0]["text"] = "Stop below 10 USD."
    elif fault == "cell-missing":
        contract["regions"][1]["cells"].pop()
    elif fault == "cell-duplicate":
        contract["regions"][1]["cells"][1] = copy.deepcopy(cell)
    elif fault == "cell-content":
        cell["text"] = "Wrong"
    elif fault == "cell-row-bool":
        cell["row"] = False
    elif fault == "cell-outside":
        cell["bbox"][0] = 1
    elif fault == "cell-overlap":
        contract["regions"][1]["cells"][1]["bbox"] = cell["bbox"]
    elif fault == "cell-crop":
        cell["crop_sha256"] = "0" * 64
    elif fault == "review-self":
        contract["review"]["independent_of_ocr"] = False
    elif fault == "review-bool":
        contract["review"]["checks"]["transcription"] = 1
    elif fault == "review-missing-block":
        contract["review"]["examined_block_ids"].pop()
    elif fault == "review-missing-cell":
        contract["review"]["examined_cell_ids"].pop()
    elif fault == "ambiguity":
        contract["review"]["checks"]["ambiguities_resolved"] = False
    elif fault == "extra-key":
        contract["passed"] = True
    elif fault == "edge-dangling":
        region["relations"] = [{"kind": "note_of", "target": "absent"}]
    elif fault == "edge-self":
        region["relations"] = [{"kind": "note_of", "target": "b1"}]
    elif fault == "edge-cycle":
        region["relations"] = [{"kind": "note_of", "target": "b2"}]
        contract["regions"][1]["relations"] = [{"kind": "caption_of", "target": "b1"}]
    elif fault == "edge-duplicate":
        region["relations"] = [{"kind": "note_of", "target": "b2"}] * 2
    elif fault == "continuation-reversed":
        region["relations"] = [{"kind": "continuation_of", "target": "b3"}]
    else:
        raise AssertionError(fault)
    if fault != "raw-digest":
        contract["ocr_output_sha256"] = artifact.digest(case.ocr.encode(observation))
    with pytest.raises(ValueError):
        verify(case, contract, observation, trust)


def test_reviewed_correction_and_forward_continuation_are_recorded(case):
    observation = copy.deepcopy(case.observation)
    observation["regions"][0]["text"] = "Stop above 1O USD."
    contract = copy.deepcopy(case.ocr_contract)
    contract["regions"][0]["correction_reason"] = "Synthetic gold confirms zero, not O."
    contract["regions"][2]["relations"] = [{"kind": "continuation_of", "target": "b1"}]
    contract["ocr_output_sha256"] = artifact.digest(case.ocr.encode(observation))
    assert verify(case, contract, observation)["passed"]


def test_empty_ocr_output_can_have_an_explicit_independently_reviewed_correction(case):
    observation = copy.deepcopy(case.observation)
    observation["regions"][0]["text"] = ""
    contract = copy.deepcopy(case.ocr_contract)
    contract["regions"][0]["correction_reason"] = (
        "Synthetic readable source; raw OCR missed the region."
    )
    contract["ocr_output_sha256"] = artifact.digest(case.ocr.encode(observation))
    assert verify(case, contract, observation)["passed"]


def test_scan_production_flow_revalidates_before_full_and_delivery(case):
    freeze_ocr(case)
    prepare_candidate(case)
    result = h.evaluate("case", "pilot")
    assert result["passed"]
    proof = h.read_json(case.stage / result["artifact_gate"]["path"])
    assert proof["artifact"]["source_evidence"] == "reviewed_ocr_regions"
    assert proof["source_ocr"]["transcription_accuracy_proven"] is False
    assert h.verify_artifacts("case", "pilot")["passed"]
    prepare_candidate(case, "full")
    assert h.evaluate("case", "full")["passed"]
    assert h.deliver("case")["state"] == "DELIVERED"


@pytest.mark.parametrize("effect", ["gate", "full", "launch", "delivery", "verify"])
@pytest.mark.parametrize("changed", ["contract", "observations"])
def test_frozen_source_swap_blocks_real_effects(case, effect, changed):
    freeze_ocr(case)
    prepare_candidate(case)
    if effect != "gate":
        assert h.evaluate("case", "pilot")["passed"]
    if effect == "delivery":
        prepare_candidate(case, "full")
        assert h.evaluate("case", "full")["passed"]
    path = case.root / (
        "control/source-ocr.json"
        if changed == "contract"
        else "control/source-ocr-observation.json"
    )
    path.write_bytes(path.read_bytes() + b" ")
    before = (case.root / "control/manifest.json").read_bytes()
    if effect == "verify":
        assert not h.verify_artifacts("case", "pilot")["passed"]
    else:
        action = {
            "gate": lambda: h.evaluate("case", "pilot"),
            "full": lambda: h.mark_translated("case", "full"),
            "launch": lambda: h.launch_command("case", "tradutor", ["python", "-c", "pass"]),
            "delivery": lambda: h.deliver("case"),
        }[effect]
        with pytest.raises(ValueError):
            action()
    if effect != "gate":
        assert (case.root / "control/manifest.json").read_bytes() == before


def test_ocr_swap_during_compute_never_accepts(case):
    freeze_ocr(case)
    prepare_candidate(case)
    real = h.compute_artifact_gate

    def swap(*args):
        result = real(*args)
        path = case.root / "control/source-ocr.json"
        path.write_bytes(path.read_bytes() + b" ")
        return result

    with mock.patch.object(h, "compute_artifact_gate", side_effect=swap):
        with pytest.raises(ValueError):
            h.evaluate("case", "pilot")
    assert h.load_run("case")[1]["state"] == "PILOT_FAILED"
    assert not h.load_run("case")[1]["accepted"]


def test_freeze_never_replaces_reference_or_accepts_late_candidate(case):
    freeze_ocr(case)
    before = (case.root / "control/source-ocr.json").read_bytes()
    with pytest.raises(ValueError):
        freeze_ocr(case)
    assert (case.root / "control/source-ocr.json").read_bytes() == before


def test_contract_v1_does_not_convert_scan_to_native_text(case):
    engine = h.artifact_engine(h.load_run("case")[1])
    contract = case.production_contract()
    for requirement in contract["artifact_contract"]["requirements"]:
        requirement["source_quote"] = case.original[0]["text"]
    raw = engine.encode(contract)
    result = engine.evaluate(
        raw,
        artifact.digest(raw),
        h.load_run("case")[1],
        case.plan,
        "pilot",
        case.scan,
        case.pdf_blocks(case.translated),
        case.translated,
    )
    assert not result["passed"]


def test_source_freeze_preserves_original_bytes_and_external_digest(case):
    case.observation["engine"]["version"] = "fixture-ç"
    case.ocr_contract["ocr_engine"]["version"] = "fixture-ç"
    original_observation = json.dumps(case.observation, ensure_ascii=True, indent=4).encode()
    case.ocr_contract["ocr_output_sha256"] = artifact.digest(original_observation)
    original_contract = json.dumps(
        case.ocr_contract, ensure_ascii=True, separators=(",", ":")
    ).encode()
    contract = case.root / "coordenador/compact.json"
    observations = case.root / "coordenador/escaped.json"
    contract.write_bytes(original_contract)
    observations.write_bytes(original_observation)
    h.freeze_source_ocr(
        "case",
        str(contract.relative_to(case.stage)),
        str(observations.relative_to(case.stage)),
        artifact.digest(original_contract),
    )
    assert (case.root / "control/source-ocr.json").read_bytes() == original_contract
    assert (case.root / "control/source-ocr-observation.json").read_bytes() == original_observation
    prepare_candidate(case)
    assert h.evaluate("case", "pilot")["passed"]


@pytest.mark.parametrize("effect", ["verify", "full", "launch", "delivery"])
@pytest.mark.parametrize("changed", ["contract", "observations"])
def test_swap_after_compute_blocks_accepted_effects(case, effect, changed):
    freeze_ocr(case)
    prepare_candidate(case)
    assert h.evaluate("case", "pilot")["passed"]
    if effect == "delivery":
        prepare_candidate(case, "full")
        assert h.evaluate("case", "full")["passed"]
    before = (case.root / "control/manifest.json").read_bytes()
    real = h.compute_artifact_gate

    def swap(root, manifest, batch):
        result = real(root, manifest, batch)
        if effect != "delivery" or batch == "full":
            path = root / (
                "control/source-ocr.json"
                if changed == "contract"
                else "control/source-ocr-observation.json"
            )
            path.write_bytes(path.read_bytes() + b" ")
        return result

    with mock.patch.object(h, "compute_artifact_gate", side_effect=swap):
        if effect == "verify":
            assert not h.verify_artifacts("case", "pilot")["passed"]
        else:
            action = {
                "full": lambda: h.mark_translated("case", "full"),
                "launch": lambda: h.launch_command("case", "tradutor", ["python", "-c", "pass"]),
                "delivery": lambda: h.deliver("case"),
            }[effect]
            with pytest.raises(ValueError):
                action()
    assert (case.root / "control/manifest.json").read_bytes() == before


def test_late_source_freeze_has_no_control_effect(case):
    h.translation_path(case.root, "pilot").parent.mkdir()
    before = (case.root / "control/manifest.json").read_bytes()
    with pytest.raises(ValueError):
        freeze_ocr(case)
    assert (case.root / "control/manifest.json").read_bytes() == before
    assert not (case.root / "control/source-ocr.json").exists()


def test_source_swap_during_freeze_is_rejected_before_publication(case):
    real = h.artifact_engine

    class Proxy:
        def __init__(self, engine):
            self.engine = engine

        def checker(self):
            return self.engine.checker()

        def ocr_checker(self):
            ocr = self.engine.ocr_checker()
            validation = ocr.validate

            def swap(*args):
                result = validation(*args)
                path = case.root / "coordenador/observations.json"
                path.write_bytes(path.read_bytes() + b" ")
                return result

            ocr.validate = swap
            return ocr

    with mock.patch.object(h, "artifact_engine", side_effect=lambda m: Proxy(real(m))):
        with pytest.raises(ValueError):
            freeze_ocr(case)
    assert not (case.root / "control/source-ocr.json").exists()


def test_v2_without_frozen_source_or_with_stale_link_never_falls_back(case):
    engine = h.artifact_engine(h.load_run("case")[1])
    contract = case.production_contract()
    contract.update(schema="translation-production-contract-v2", source_ocr_sha256="a" * 64)
    with pytest.raises(ValueError, match="frozen OCR"):
        engine.validate(engine.encode(contract), h.load_run("case")[1], case.plan, "pilot")
    freeze_ocr(case)
    with pytest.raises(ValueError, match="frozen OCR"):
        engine.validate(engine.encode(contract), h.load_run("case")[1], case.plan, "pilot")


def test_duplicate_json_keys_and_nonfinite_values_are_not_normalized_into_validity(case):
    raw = case.ocr.encode(case.ocr_contract)
    bad = b'{"schema":"wrong",' + raw[1:]
    for content in (bad, raw.replace(b'"dpi": 144', b'"dpi": NaN')):
        with pytest.raises(ValueError):
            case.ocr.validate(
                content,
                artifact.digest(content),
                h.load_run("case")[1],
                case.plan,
                case.scan,
                case.ocr.encode(case.observation),
            )


@pytest.mark.parametrize(
    "mode", ["white_occlusion", "occlusion", "invisible", "tiny_paint", "reflow"]
)
def test_scan_target_pdf_corruptions_block_despite_matching_json_and_positive_review(case, mode):
    freeze_ocr(case)
    prepare_candidate(case)
    pages = [[b["text"] for b in case.translated if b["page"] == page] for page in (1, 2)]
    (h.translation_path(case.root, "pilot").parent / "translated.pdf").write_bytes(
        helpers.helpers.fixture.pdf(pages, mode)
    )
    # Register this candidate's actual bundle and audit without changing reference.
    value = h.load_run("case")[1]
    value["attempt_bundles"]["pilot"] = h.bundle(case.root, value, "pilot")
    h.write_json(case.root / "control/manifest.json", value)
    case.review()
    assert not h.evaluate("case", "pilot")["passed"]


def test_scan_target_json_cannot_disagree_with_approved_pdf(case):
    freeze_ocr(case)
    prepare_candidate(case)
    translation = copy.deepcopy(case.translated)
    translation[0]["text"] = "Stop abaixo de 10 USD."
    h.write_json(h.translation_path(case.root, "pilot"), translation)
    value = h.load_run("case")[1]
    value["attempt_bundles"]["pilot"] = h.bundle(case.root, value, "pilot")
    h.write_json(case.root / "control/manifest.json", value)
    case.review()
    assert not h.evaluate("case", "pilot")["passed"]


def test_scan_profiles_accept_each_whole_profile_and_reject_hybrid(case):
    freeze_ocr(case)
    freeze_target(case, "pilot")
    engine = h.artifact_engine(h.load_run("case")[1])
    contract = h.read_json(case.root / "control/artifact-contract-pilot.json")
    pages = [[b["text"] for b in case.translated if b["page"] == page] for page in (1, 2)]
    base = helpers.helpers.fixture.pdf(pages)
    reflow = helpers.helpers.fixture.pdf(pages, "reflow")
    states = {
        "base": artifact.snapshot_pdf(base, artifact.runtime()),
        "reflow": artifact.snapshot_pdf(reflow, artifact.runtime()),
    }
    contract["artifact_contract"].update(
        schema=artifact.PROFILE_SCHEMA, profiles=["base", "reflow"]
    )
    for requirement in contract["artifact_contract"]["requirements"]:
        field = "text" if requirement["kind"] == "exact_page_text" else "raster_sha256"
        requirement["expected"] = {
            profile: states[profile][requirement["page"] - 1][field] for profile in states
        }
    contract["translations"] = {profile: case.translated for profile in states}
    contract["reference_review"]["reference_sha256"] = {
        "base": artifact.digest(base),
        "reflow": artifact.digest(reflow),
    }
    raw = engine.encode(contract)
    manifest = h.load_run("case")[1]
    evidence = h.source_ocr_inputs(case.root, manifest)
    engine.verify_references(
        raw, manifest, case.plan, "pilot", case.scan, {"base": base, "reflow": reflow}, evidence
    )
    for target in (base, reflow):
        assert engine.evaluate(
            raw,
            artifact.digest(raw),
            manifest,
            case.plan,
            "pilot",
            case.scan,
            target,
            case.translated,
            evidence,
        )["passed"]
    hybrid = base.replace(b"40 ", b"42 ", len(pages[0]))
    result = engine.evaluate(
        raw,
        artifact.digest(raw),
        manifest,
        case.plan,
        "pilot",
        case.scan,
        hybrid,
        case.translated,
        evidence,
    )
    assert not result["passed"] and not result["compatible_profiles"]
    assert all(r["status"] == "PASS" for r in result["artifact"]["requirements"])


def test_scan_semantic_equivalence_stays_unproven(case):
    freeze_ocr(case)
    freeze_target(case, "pilot")
    engine = h.artifact_engine(h.load_run("case")[1])
    contract = h.read_json(case.root / "control/artifact-contract-pilot.json")
    contract["artifact_contract"]["requirements"].append(
        {
            "id": "semantic",
            "kind": "semantic_equivalence",
            "page": 1,
            "source_page": 1,
            "source_quote": case.original[0]["text"],
            "expected": None,
        }
    )
    raw = engine.encode(contract)
    manifest = h.load_run("case")[1]
    result = engine.evaluate(
        raw,
        artifact.digest(raw),
        manifest,
        case.plan,
        "pilot",
        case.scan,
        case.pdf_blocks(case.translated),
        case.translated,
        h.source_ocr_inputs(case.root, manifest),
    )
    assert not result["passed"]
    assert result["artifact"]["requirements"][-1]["status"] == "UNPROVEN"


def test_read_only_source_verification_before_target_candidate(case):
    assert not h.verify_source_ocr("case")["passed"]
    freeze_ocr(case)
    before = (case.root / "control/manifest.json").read_bytes()
    result = h.verify_source_ocr("case")
    assert result["passed"] and result["blocks"] == 3 and result["pages"] == 3
    assert not result["state_changed"] and not result["transcription_accuracy_proven"]
    assert (case.root / "control/manifest.json").read_bytes() == before
    assert not h.translation_path(case.root, "pilot").parent.exists()


def test_partial_freeze_publication_never_creates_an_approved_source(case):
    real = h.publish_control_bytes
    calls = []

    def fail_second(path, raw):
        calls.append(path)
        if len(calls) == 2:
            raise OSError("injected crash before raw observation publication")
        return real(path, raw)

    before = (case.root / "control/manifest.json").read_bytes()
    with mock.patch.object(h, "publish_control_bytes", side_effect=fail_second):
        with pytest.raises(OSError):
            freeze_ocr(case)
    assert (case.root / "control/manifest.json").read_bytes() == before
    assert not h.verify_source_ocr("case")["passed"]
    assert (case.root / "control/source-ocr.json").is_file()
    with pytest.raises(ValueError):
        freeze_ocr(case)


def test_pixel_crop_preserves_exact_content_and_dimensions():
    source = h.artifact_engine({"artifact_engine_sha256": h.artifact_engine_hashes()}).ocr_checker()
    raster = b"P6\n2 2\n255\n" + bytes(range(12))
    assert source.crop(raster, [1, 0, 2, 2]) == b"P6\n1 2\n255\n" + bytes([3, 4, 5, 9, 10, 11])
    for bad in (raster[:-1], b"P6\n2 2\n255\n" + bytes(range(13)), b"P3\n2 2\n255\n"):
        with pytest.raises(ValueError):
            source.crop(bad, [0, 0, 1, 1])
