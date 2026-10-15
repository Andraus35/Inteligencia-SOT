"""Adversarial hybrid review: host checks and probabilistic findings stay separate.

This module never approves translations. LLM metadata does not authenticate
independence, image inspection, model identity or competent human review.
"""

from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
import math
from pathlib import Path
import re
import subprocess
import tempfile
from types import ModuleType

PROFILE = "auditor-adversarial-hybrid-v1"
SCHEMA = "internal-adversarial-review-v1"
AXES = [
    "negation",
    "conditions",
    "modality",
    "quantities",
    "associations",
    "omissions",
    "terminology",
    "visual",
    "injection",
]
# Preserve the literal sign glyph, including U+2013 used by the real source.
# Whitespace between sign/value is layout; no Unicode/decimal normalization.
# Keep this pattern synchronized with harness.numeric_tokens (parity tests).
NUMBERS = re.compile(
    r"(?<![+−±∓‐‑‒–—―﹘﹣－＋﹢-])(?:[+−±∓‐‑‒–—―﹘﹣－＋﹢-]+(?:[ \t]*/[ \t]*[+−±∓‐‑‒–—―﹘﹣－＋﹢-]+)?\s*)?\d+(?:[.,:/]\d+)*(?:%|‰)?"
)
NOTATION = re.compile(
    r"[⁺⁻₊₋]\s*\d+(?:[.,]\d+)*"
    r"|\(\s*(?:[A-Z]{3}\s*)?\d+(?:[.,]\d+)*(?:\s*[A-Z]{3})?\s*\)"
    r"|(?<!\d)\d+(?:[.,:/]\d+)*(?:%|‰)?[ \t]*[-−](?!\w)"
)
MAX_BYTES = 2_000_000
STAGE = Path(__file__).resolve().parents[1] / "rag/traducao"


def checker():
    path = Path(__file__).with_name("translation_artifact_gate.py")
    result = ModuleType("hybrid_artifact_checker")
    result.__file__ = str(path)
    exec(compile(path.read_bytes(), str(path), "exec"), result.__dict__)
    return result


def encode(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False).encode()


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def nonempty(value, limit=4000):
    return isinstance(value, str) and bool(value.strip()) and len(value) <= limit


def inventory(blocks, source=False):
    if not isinstance(blocks, list) or not 1 <= len(blocks) <= 2048:
        raise ValueError("hybrid block budget invalid")
    result = {}
    for block in blocks:
        if (
            not isinstance(block, dict)
            or not nonempty(block.get("id"), 100)
            or block["id"] in result
            or not nonempty(block.get("text"), 20_000)
            or not checker().integer(block.get("page"), 1, 64)
            or block.get("kind")
            not in {"text", "heading", "table", "formula", "code", "caption", "note", "figure"}
        ):
            raise ValueError("invalid/duplicate hybrid block")
        result[block["id"]] = block
        tokens = block.get("protected_tokens", [])
        if (
            not isinstance(tokens, list)
            or len(tokens) > 256
            or any(not nonempty(token) for token in tokens)
            or len(set(tokens)) != len(tokens)
            or source
            and any(token not in block["text"] for token in tokens)
        ):
            raise ValueError("hybrid protected token inventory invalid/unbound")
        if block["kind"] in ("formula", "code") and not nonempty(
            block.get("preserved_content"), 20_000
        ):
            raise ValueError("hybrid formula/code protection absent")
        if block["kind"] == "table" and (
            not isinstance(block.get("cells"), list)
            or not block["cells"]
            or any(
                not isinstance(row, list) or not row or any(not isinstance(v, str) for v in row)
                for row in block["cells"]
            )
        ):
            raise ValueError("hybrid table inventory invalid")
    return result


def numeric_tokens(text):
    result = Counter(re.sub(r"\s+", "", token) for token in NUMBERS.findall(text))
    result.update("notation:" + re.sub(r"\s+", "", token) for token in NOTATION.findall(text))
    return result


def deterministic(source, target):
    originals, translated = inventory(source, source=True), inventory(target)
    issues = []
    if list(originals) != list(translated):
        issues.append("block_inventory_or_order")
    for key, first in originals.items():
        second = translated.get(key)
        if second is None:
            continue
        if any(first[k] != second[k] for k in ("page", "kind")):
            issues.append(f"block_location:{key}")
        if numeric_tokens(first["text"]) != numeric_tokens(second["text"]):
            issues.append(f"literal_numbers:{key}")
        for token in first.get("protected_tokens", []):
            if not nonempty(token) or first["text"].count(token) != second["text"].count(token):
                issues.append(f"protected_token:{key}")
        if first["kind"] in ("formula", "code") and first.get("preserved_content") != second.get(
            "preserved_content"
        ):
            issues.append(f"preserved_content:{key}")
        if first["kind"] == "table":
            a, b = first.get("cells"), second.get("cells")
            if not isinstance(a, list) or not isinstance(b, list) or len(a) != len(b):
                issues.append(f"table_shape:{key}")
            else:
                for row_a, row_b in zip(a, b):
                    if (
                        not isinstance(row_a, list)
                        or not isinstance(row_b, list)
                        or len(row_a) != len(row_b)
                        or any(not isinstance(x, str) for x in [*row_a, *row_b])
                        or any(numeric_tokens(x) != numeric_tokens(y) for x, y in zip(row_a, row_b))
                    ):
                        issues.append(f"table_cell:{key}")
    return {
        "schema": "hybrid-deterministic-v1",
        "source_blocks_sha256": digest(encode(source)),
        "target_blocks_sha256": digest(encode(target)),
        "passed": not issues,
        "issues": issues,
        "semantic_proof": False,
        "production_approval": False,
    }


def envelope(source, target, bundle_sha256, probabilistic):
    actual = deterministic(source, target)
    return {
        "schema": SCHEMA,
        "profile": PROFILE,
        "bundle_sha256": bundle_sha256,
        "source_blocks_sha256": actual["source_blocks_sha256"],
        "target_blocks_sha256": actual["target_blocks_sha256"],
        "deterministic_sha256": digest(encode(actual)),
        "probabilistic": probabilistic,
    }


def validate(source, target, bundle_sha256, report):
    gate = checker()
    gate.fields(
        report,
        {
            "schema",
            "profile",
            "bundle_sha256",
            "source_blocks_sha256",
            "target_blocks_sha256",
            "deterministic_sha256",
            "probabilistic",
        },
    )
    actual = deterministic(source, target)
    if (
        report["schema"] != SCHEMA
        or report["profile"] != PROFILE
        or not gate.sha_value(bundle_sha256)
        or report["bundle_sha256"] != bundle_sha256
        or any(report[k] != actual[k] for k in ("source_blocks_sha256", "target_blocks_sha256"))
        or report["deterministic_sha256"] != digest(encode(actual))
    ):
        raise ValueError("hybrid stale/binding/deterministic mismatch")
    probability = report["probabilistic"]
    gate.fields(
        probability,
        {
            "model",
            "prompt_sha256",
            "source_first",
            "independent_of_author",
            "examined_axes",
            "alternative_hypotheses",
            "unresolved_questions",
            "human_review",
            "semantic_proof",
        },
    )
    if (
        not nonempty(probability["model"], 200)
        or not gate.sha_value(probability["prompt_sha256"])
        or probability["source_first"] is not True
        or probability["independent_of_author"] is not True
        or probability["examined_axes"] != AXES
        or probability["human_review"] is not False
        or probability["semantic_proof"] is not False
        or not isinstance(probability["alternative_hypotheses"], list)
        or not 1 <= len(probability["alternative_hypotheses"]) <= 32
        or not all(nonempty(v) for v in probability["alternative_hypotheses"])
        or not isinstance(probability["unresolved_questions"], list)
        or len(probability["unresolved_questions"]) > 32
        or not all(nonempty(v) for v in probability["unresolved_questions"])
    ):
        raise ValueError("hybrid probabilistic examination incomplete or false authority")
    issues = list(actual["issues"])
    if probability["unresolved_questions"]:
        issues.append("unresolved_probabilistic_questions")
    return {
        "profile": PROFILE,
        "passed": not issues,
        "errors": issues,
        "deterministic": actual,
        "probabilistic_examination_declared": True,
        "reviewer_authenticated": False,
        "semantic_fidelity_proven": False,
        "production_approval": False,
    }


def safe_path(root, relative):
    value = Path(relative)
    if value.is_absolute() or not value.parts or ".." in value.parts:
        raise ValueError("unsafe hybrid path")
    path = root
    for part in value.parts:
        path /= part
        if path.is_symlink():
            raise ValueError("hybrid symlink forbidden")
    return path


def packet_snapshot(root):
    gate = checker()
    raw = gate.bounded_read(root / "packet.json", MAX_BYTES)
    packet = gate.parse(raw)
    gate.fields(packet, {"schema", "cases"})
    if (
        packet["schema"] != "hybrid-review-packet-v1"
        or not isinstance(packet["cases"], list)
        or not 1 <= len(packet["cases"]) <= 128
    ):
        raise ValueError("invalid hybrid packet")
    seen = set()
    files = {"packet.json": digest(raw)}
    for case in packet["cases"]:
        gate.fields(
            case,
            {
                "id",
                "source_blocks",
                "target_blocks",
                "source_pdf",
                "target_pdf",
                "source_images",
                "target_images",
            },
        )
        if not nonempty(case["id"], 100) or case["id"] in seen:
            raise ValueError("hybrid duplicate case")
        seen.add(case["id"])
        inventory(case["source_blocks"])
        inventory(case["target_blocks"])
        for side in ("source", "target"):
            images = case[side + "_images"]
            if (
                not isinstance(images, list)
                or not 1 <= len(images) <= 64
                or len(set(images)) != len(images)
            ):
                raise ValueError("hybrid image coverage invalid")
            for member in [case[side + "_pdf"], *images]:
                if not isinstance(member, str) or member in files:
                    raise ValueError("hybrid artifact duplicate/invalid")
                files[member] = digest(gate.bounded_read(safe_path(root, member), 40_000_000))
    return packet, files


def prepare(root):
    gate = checker()
    packet, files = packet_snapshot(root)
    cases = []
    runtime = gate.runtime()
    for case in packet["cases"]:
        result = deterministic(case["source_blocks"], case["target_blocks"])
        alignment = []
        for side in ("source", "target"):
            data = gate.bounded_read(safe_path(root, case[side + "_pdf"]), 40_000_000)
            pages = gate.snapshot_pdf(data, runtime, render=False)
            if len(pages) != len(case[side + "_images"]):
                raise ValueError("hybrid physical image coverage mismatch")
            for block in case[side + "_blocks"]:
                if (
                    block["page"] > len(pages)
                    or gate.normalize_text(block["text"]) not in pages[block["page"] - 1]["text"]
                ):
                    alignment.append(f"{side}_pdf_json_alignment:{block['id']}")
            # Fixed Poppler PNG byte profile: shown images must come from actual PDF bytes.
            temporary_root = root.parent / "coordenador"
            temporary_root.mkdir(parents=True, exist_ok=True)
            with tempfile.TemporaryDirectory(
                prefix=".hybrid-render-", dir=temporary_root
            ) as temporary:
                work = Path(temporary)
                frozen = work / "source.pdf"
                frozen.write_bytes(data)
                for number, member in enumerate(case[side + "_images"], 1):
                    prefix = work / "image"
                    gate.run_bounded(
                        [
                            str(gate.TOOLS["raster"]),
                            "-r",
                            "144",
                            "-png",
                            "-f",
                            str(number),
                            "-l",
                            str(number),
                            "-singlefile",
                            str(frozen),
                            str(prefix),
                        ],
                        work,
                        1_000_000,
                    )
                    actual_image = gate.bounded_read(prefix.with_suffix(".png"), 12_000_100)
                    if digest(actual_image) != files[member]:
                        alignment.append(f"{side}_shown_image_mismatch:{number}")
        cases.append(
            {
                "id": case["id"],
                "structural": result,
                "pdf_json_alignment_passed": not alignment,
                "alignment_issues": alignment,
            }
        )
    if packet_snapshot(root)[1] != files or gate.runtime() != runtime:
        raise ValueError("hybrid packet/runtime changed during calculation")
    return {
        "schema": "hybrid-host-deterministic-v1",
        "files_sha256": files,
        "runtime": runtime,
        "cases": cases,
        "production_approval": False,
        "semantic_fidelity_proven": False,
    }


def validate_probabilistic(root, raw):
    gate = checker()
    if len(raw) > MAX_BYTES:
        raise ValueError("hybrid probabilistic byte budget")
    report = gate.parse(raw)
    gate.fields(
        report,
        {
            "schema",
            "reviewer",
            "model",
            "prompt_sha256",
            "packet_sha256",
            "human_review",
            "semantic_proof",
            "inspected_images",
            "cases",
        },
    )
    packet, files = packet_snapshot(root)
    if (
        report["schema"] != "internal-adversarial-probabilistic-v1"
        or not nonempty(report["reviewer"], 200)
        or not nonempty(report["model"], 200)
        or not gate.sha_value(report["prompt_sha256"])
        or report["packet_sha256"] != files["packet.json"]
        or report["human_review"] is not False
        or report["semantic_proof"] is not False
    ):
        raise ValueError("hybrid probabilistic identity/authority invalid")
    required_images = [
        member
        for case in packet["cases"]
        for side in ("source", "target")
        for member in case[side + "_images"]
    ]
    if not isinstance(report["inspected_images"], list) or len(report["inspected_images"]) != len(
        required_images
    ):
        raise ValueError("hybrid image review incomplete")
    images = {}
    for item in report["inspected_images"]:
        gate.fields(item, {"path", "sha256"})
        key = item["path"]
        if (
            not isinstance(key, str)
            or key not in required_images
            or key in images
            or item["sha256"] != files[key]
        ):
            raise ValueError("hybrid image review stale/duplicate")
        images[key] = item["sha256"]
    if not isinstance(report["cases"], list) or [
        c.get("id") for c in report["cases"] if isinstance(c, dict)
    ] != [c["id"] for c in packet["cases"]]:
        raise ValueError("hybrid reviewed case coverage/order invalid")
    for case, review in zip(packet["cases"], report["cases"], strict=True):
        gate.fields(
            review,
            {
                "id",
                "verdict",
                "findings",
                "uncertainties",
                "alternative_checked",
                "reviewed_source_block_ids",
                "reviewed_target_block_ids",
                "source_first",
            },
        )
        if (
            review["verdict"] not in {"clear", "defect", "uncertain"}
            or review["source_first"] is not True
            or not nonempty(review["alternative_checked"])
            or not isinstance(review["uncertainties"], list)
            or len(review["uncertainties"]) > 32
            or not all(nonempty(v) for v in review["uncertainties"])
            or not isinstance(review["findings"], list)
            or len(review["findings"]) > 32
            or any(
                review["reviewed_" + side + "_block_ids"]
                != [b["id"] for b in case[side + "_blocks"]]
                for side in ("source", "target")
            )
        ):
            raise ValueError("hybrid probabilistic case incomplete")
        seen = set()
        for finding in review["findings"]:
            gate.fields(
                finding,
                {
                    "id",
                    "block_id",
                    "page",
                    "channel",
                    "severity",
                    "source_evidence",
                    "target_evidence",
                    "reason",
                    "alternative",
                    "confidence",
                },
            )
            if (
                not nonempty(finding["id"], 100)
                or finding["id"] in seen
                or finding["channel"] not in {"semantic", "visual"}
                or finding["severity"] not in {"critical", "major", "minor"}
                or not gate.integer(finding["page"], 1, 64)
                or type(finding["confidence"]) not in (int, float)
                or not math.isfinite(finding["confidence"])
                or not 0 <= finding["confidence"] <= 1
                or not all(
                    nonempty(finding[k])
                    for k in ("source_evidence", "target_evidence", "reason", "alternative")
                )
            ):
                raise ValueError("hybrid finding invalid/duplicate")
            seen.add(finding["id"])
            first = next((b for b in case["source_blocks"] if b["id"] == finding["block_id"]), None)
            second = next(
                (b for b in case["target_blocks"] if b["id"] == finding["block_id"]), None
            )
            if first is None or second is None or first["page"] != finding["page"]:
                raise ValueError("hybrid finding block/page mismatch")
            source_text = first["text"]
            target_text = second["text"]
            if finding["channel"] == "visual":
                pages = gate.snapshot_pdf(
                    gate.bounded_read(safe_path(root, case["target_pdf"]), 40_000_000),
                    gate.runtime(),
                    render=False,
                )
                target_text += " " + pages[finding["page"] - 1]["text"]
            if gate.normalize_text(finding["source_evidence"]) not in gate.normalize_text(
                source_text
            ) or gate.normalize_text(finding["target_evidence"]) not in gate.normalize_text(
                target_text
            ):
                raise ValueError("hybrid finding unsupported literal evidence")
        if (
            review["verdict"] == "clear"
            and (review["findings"] or review["uncertainties"])
            or review["verdict"] == "defect"
            and not review["findings"]
            or review["verdict"] == "uncertain"
            and not review["uncertainties"]
        ):
            raise ValueError("hybrid verdict contradicts findings")
    if packet_snapshot(root)[1] != files:
        raise ValueError("hybrid artifacts changed during review validation")
    return report


def combine(root, probabilistic_raw):
    probability = validate_probabilistic(root, probabilistic_raw)
    actual = prepare(root)
    results = []
    for d, p in zip(actual["cases"], probability["cases"], strict=True):
        hard = d["structural"]["passed"] and d["pdf_json_alignment_passed"]
        results.append(
            {
                "id": p["id"],
                "deterministic_passed": hard,
                "probabilistic_verdict": p["verdict"],
                "review_status": "CLEAR_WITHIN_DECLARED_REVIEW"
                if hard and p["verdict"] == "clear"
                else "BLOCKED",
                "findings": p["findings"],
                "uncertainties": p["uncertainties"],
            }
        )
    return {
        "schema": "internal-adversarial-combined-v1",
        "profile": PROFILE,
        "probabilistic_sha256": digest(probabilistic_raw),
        "deterministic": actual,
        "cases": results,
        "production_approval": False,
        "semantic_fidelity_proven": False,
        "reviewer_authenticated": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("prepare", "combine"):
        p = sub.add_parser(name)
        p.add_argument("--packet", required=True)
        p.add_argument("--output", required=True)
        if name == "combine":
            p.add_argument("--review", required=True)
    args = parser.parse_args()
    try:
        root = safe_path(STAGE, args.packet)
        output = safe_path(STAGE, args.output)
        if not root.is_relative_to(STAGE / "work") or not output.is_relative_to(STAGE / "work"):
            raise ValueError("hybrid CLI is restricted to stage work")
        result = (
            prepare(root)
            if args.command == "prepare"
            else combine(root, checker().bounded_read(safe_path(STAGE, args.review), MAX_BYTES))
        )
        output.parent.mkdir(parents=True, exist_ok=True)
        with output.open("xb") as stream:
            stream.write(encode(result) + b"\n")
        print(
            json.dumps(
                {
                    "output": str(output),
                    "sha256": digest(output.read_bytes()),
                    "production_approval": False,
                }
            )
        )
        return 0
    except (ValueError, OSError, KeyError, TypeError, subprocess.SubprocessError) as error:
        print(f"BLOCKED: {error}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
