"""Host approval adapter. Identity constraints supplement independent bilingual review."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from types import ModuleType
import xml.etree.ElementTree as ET

SCHEMA = "translation-production-contract-v1"
SCAN_SCHEMA = "translation-production-contract-v2"
MAX_BYTES = 1_000_000


def checker():
    path = Path(__file__).with_name("translation_artifact_gate.py")
    module = ModuleType("production_artifact_checker")
    module.__file__ = str(path)
    # Compile current bytes; do not reuse a stale import or timestamp-based pycache.
    exec(compile(path.read_bytes(), str(path), "exec"), module.__dict__)
    return module


def ocr_checker():
    path = Path(__file__).with_name("translation_ocr_source.py")
    module = ModuleType("production_ocr_source_checker")
    module.__file__ = str(path)
    exec(compile(path.read_bytes(), str(path), "exec"), module.__dict__)
    return module


def encode(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False).encode()


def validate(raw, manifest, plan, batch):
    gate = checker()
    if len(raw) > MAX_BYTES:
        raise ValueError("production contract byte budget exceeded")
    contract = gate.parse(raw)
    keys = {
        "schema",
        "run_id",
        "batch",
        "plan_sha256",
        "source_language",
        "target_language",
        "artifact_contract",
        "translations",
        "reference_review",
    }
    if isinstance(contract, dict) and contract.get("schema") == SCAN_SCHEMA:
        keys.add("source_ocr_sha256")
    gate.fields(contract, keys)
    if (
        contract["schema"] not in (SCHEMA, SCAN_SCHEMA)
        or any(
            contract[key] != manifest[key]
            for key in ("run_id", "plan_sha256", "source_language", "target_language")
        )
        or contract["batch"] != batch
    ):
        raise ValueError("production contract run/plan/language/batch mismatch")
    if contract["schema"] == SCAN_SCHEMA:
        binding = manifest.get("source_ocr")
        if (
            not gate.sha_value(contract["source_ocr_sha256"])
            or not isinstance(binding, dict)
            or binding.get("sha256") != contract["source_ocr_sha256"]
        ):
            raise ValueError("scan contract lacks the independently frozen OCR reference")
    elif "source_ocr" in manifest:
        raise ValueError("frozen OCR reference requires explicit production v2 contract")
    artifact = contract["artifact_contract"]
    gate.validate_contract(artifact)
    if artifact["source_sha256"] != manifest["source_sha256"]:
        raise ValueError("production contract source mismatch")
    profiles = artifact.get("profiles", ["legacy"])
    gate.fields(contract["translations"], set(profiles))
    expected = {
        b["id"]: b
        for b in plan["source_blocks"]
        if batch == "full" or b["id"] in plan["pilot_block_ids"]
    }
    for blocks in contract["translations"].values():
        if not isinstance(blocks, list) or len(blocks) != len(expected):
            raise ValueError("reference block coverage mismatch")
        seen = set()
        for block in blocks:
            if not isinstance(block, dict) or not isinstance(block.get("id"), str):
                raise ValueError("reference block invalid")
            key = block["id"]
            if (
                key not in expected
                or key in seen
                or any(block.get(k) != expected[key][k] for k in ("page", "kind"))
                or type(block.get("page")) is not int
            ):
                raise ValueError("reference block coverage/location mismatch")
            if not isinstance(block.get("text"), str) or not block["text"].strip():
                raise ValueError("reference block text missing")
            seen.add(key)
    review = contract["reference_review"]
    gate.fields(
        review,
        {"role", "reviewer", "independent_of_candidate", "evidence", "checks", "reference_sha256"},
    )
    if (
        review["role"] != "auditor"
        or review["independent_of_candidate"] is not True
        or any(
            not isinstance(review[k], str) or not review[k].strip()
            for k in ("reviewer", "evidence")
        )
    ):
        raise ValueError("independent reference review missing")
    gate.fields(review["checks"], {"bilingual", "source_coverage", "target_coverage", "layout"})
    if any(v is not True for v in review["checks"].values()):
        raise ValueError("reference review incomplete")
    gate.fields(review["reference_sha256"], set(profiles))
    if not all(gate.sha_value(v) for v in review["reference_sha256"].values()):
        raise ValueError("reference PDF hashes missing")
    source_pages = {b["page"] for b in expected.values()}
    if any(r["source_page"] not in source_pages for r in artifact["requirements"]):
        raise ValueError("artifact source anchor outside batch")
    return contract


def scan_artifact(artifact, source, target, evidence):
    """Original PDF + verified reviewed regions; never inject arbitrary source text."""
    gate = checker()
    if gate.digest(source) != artifact["source_sha256"]:
        raise ValueError("scan original hash mismatch")
    pages = gate.snapshot_pdf(target, artifact["runtime"])
    if len(pages) != artifact["target_pages"]:
        raise ValueError("scan target page coverage mismatch")
    profiles = artifact.get("profiles", ["legacy"])
    compatible = set(profiles)
    results = []
    for req in artifact["requirements"]:
        if not any(
            region["page"] == req["source_page"]
            and gate.normalize_text(req["source_quote"]) in gate.normalize_text(region["text"])
            for region in evidence["regions"]
        ):
            raise ValueError("scan source anchor missing from a verified region")
        matching = set()
        if req["kind"] == "semantic_equivalence":
            status, actual = "UNPROVEN", None
        else:
            actual = pages[req["page"] - 1][
                "text" if req["kind"] == "exact_page_text" else "raster_sha256"
            ]
            expected = (
                req["expected"]
                if artifact["schema"] == gate.PROFILE_SCHEMA
                else {"legacy": req["expected"]}
            )
            matching = {p for p, value in expected.items() if value == actual}
            compatible.intersection_update(matching)
            status = "PASS" if matching else "FAIL"
        results.append(
            {
                "id": req["id"],
                "kind": req["kind"],
                "page": req["page"],
                "status": status,
                "expected": req["expected"],
                "observed": actual,
                "matching_profiles": sorted(matching),
            }
        )
    return {
        "schema": artifact["schema"],
        "status": "CONSTRAINTS_PASSED"
        if compatible and all(r["status"] == "PASS" for r in results)
        else "BLOCKED",
        "contract_sha256": gate.digest(encode(artifact)),
        "source_sha256": gate.digest(source),
        "target_sha256": gate.digest(target),
        "requirements": results,
        "compatible_profiles": sorted(compatible),
        "source_evidence": "reviewed_ocr_regions",
        "source_ocr_sha256": evidence["contract_sha256"],
        "production_approval": False,
        "semantic_fidelity_proven": False,
        "pdf_file_safety_verified": False,
        "runtime_pin_scope": "Poppler executable files; libraries/fonts require environment freeze",
    }


def evaluate(
    raw, trusted_sha256, manifest, plan, batch, source, target, translation, source_ocr=None
):
    gate = checker()
    if gate.digest(raw) != trusted_sha256:
        raise ValueError("frozen production contract changed")
    contract = validate(raw, manifest, plan, batch)
    artifact = contract["artifact_contract"]
    artifact_bytes = encode(artifact)
    evidence = None
    if contract["schema"] == SCAN_SCHEMA:
        if source_ocr is None or source_ocr["sha256"] != contract["source_ocr_sha256"]:
            raise ValueError("frozen scan evidence missing or mismatched")
        evidence = ocr_checker().validate(
            source_ocr["contract"],
            source_ocr["sha256"],
            manifest,
            plan,
            source,
            source_ocr["observation"],
        )
        if encode(gate.parse(source_ocr["contract"])["runtime"]) != encode(artifact["runtime"]):
            raise ValueError("scan source and target renderer identity mismatch")
        result = scan_artifact(artifact, source, target, evidence)
    else:
        if source_ocr is not None:
            raise ValueError("OCR evidence requires explicit v2 contract")
        result = gate.evaluate(artifact_bytes, gate.digest(artifact_bytes), source, target)
    errors = []
    # Require every frozen source block in the actual source PDF, not just arbitrary anchors.
    pages = []
    if evidence is None:
        try:
            pages = gate.snapshot_pdf(source, artifact["runtime"], render=False)
        except (ET.ParseError, RecursionError) as error:
            raise ValueError("source PDF parser failed") from error
    expected = [
        b for b in plan["source_blocks"] if batch == "full" or b["id"] in plan["pilot_block_ids"]
    ]
    for block in expected if evidence is None else []:
        if (
            block["page"] > len(pages)
            or gate.normalize_text(block["text"]) not in pages[block["page"] - 1]["text"]
        ):
            errors.append(f"Source block unproven in original PDF: {block['id']}")
    compatible = [
        p
        for p in result.get("compatible_profiles", [])
        if encode(translation) == encode(contract["translations"][p])
    ]
    if not compatible:
        errors.append("Structured translation does not match the same approved PDF profile")
    if result["status"] != "CONSTRAINTS_PASSED":
        errors.append("Actual PDF identity constraints failed or remain unproven")
    return {
        "schema": contract["schema"],
        "run_id": manifest["run_id"],
        "batch": batch,
        "contract_sha256": gate.digest(raw),
        "translation_sha256": hashlib.sha256(encode(translation)).hexdigest(),
        "passed": not errors,
        "errors": errors,
        "compatible_profiles": compatible,
        "artifact": result,
        "source_ocr": evidence,
        "semantic_fidelity_proven": False,
        "limits": "Static PDF identity plus trusted reference/audit records; no authentication of reviewer or general semantic proof.",
    }


def verify_references(raw, manifest, plan, batch, source, references, source_ocr=None):
    contract = validate(raw, manifest, plan, batch)
    hashes = contract["reference_review"]["reference_sha256"]
    if set(references) != set(hashes):
        raise ValueError("reference profile coverage mismatch")
    for profile, data in references.items():
        if hashlib.sha256(data).hexdigest() != hashes[profile]:
            raise ValueError("reviewed reference PDF changed")
        result = evaluate(
            raw,
            hashlib.sha256(raw).hexdigest(),
            manifest,
            plan,
            batch,
            source,
            data,
            contract["translations"][profile],
            source_ocr,
        )
        if not result["passed"] or profile not in result["compatible_profiles"]:
            raise ValueError("reference PDF/source obligations failed or unproven")
