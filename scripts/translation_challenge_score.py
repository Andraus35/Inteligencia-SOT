#!/usr/bin/env python3
"""Score a sealed controlled challenge; never change the auditor's first decision."""

import argparse
import hashlib
import math
from pathlib import Path
import re
from typing import Any

import translation_verify as verify

SCORER_HASH = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()


def metrics(rows: list[dict[str, Any]], field: str) -> dict[str, Any]:
    tp = sum(row["expected_error"] and row[field] for row in rows)
    fn = sum(row["expected_error"] and not row[field] for row in rows)
    fp = sum(not row["expected_error"] and row[field] for row in rows)
    tn = sum(not row["expected_error"] and not row[field] for row in rows)
    return {
        "tp": tp,
        "fn": fn,
        "fp": fp,
        "tn": tn,
        "recall": tp / (tp + fn) if tp + fn else None,
        "precision": tp / (tp + fp) if tp + fp else None,
        "false_positive_rate": fp / (fp + tn) if fp + tn else None,
        "criterion_passed": fn == 0 and fp == 0,
    }


def validate_findings(
    case: dict[str, Any], decision: dict[str, Any], page: int | dict[str, int]
) -> None:
    blocks = {side: {b["id"]: b for b in case[side]} for side in ("source", "target")}
    channels = set()
    for finding in decision["findings"]:
        if not isinstance(finding, dict):
            raise ValueError("Invalid finding")
        key = finding.get("block_id")
        if not isinstance(key, str) or key not in blocks["source"] or key not in blocks["target"]:
            raise ValueError("Unlocated finding")
        for side in ("source", "target"):
            quote = finding.get(side)
            if not isinstance(quote, str) or not quote or quote not in blocks[side][key]["text"]:
                raise ValueError("Missing or forged literal evidence")
        expected_page = page.get(key) if isinstance(page, dict) else page
        if finding.get("page") != expected_page or type(finding.get("page")) is not int:
            raise ValueError("Finding page differs from packet layout")
        if finding.get("severity") not in ("critical", "major", "minor"):
            raise ValueError("Invalid severity")
        if not finding.get("category") or not finding.get("reason"):
            raise ValueError("Category/reason required")
        if finding.get("evidence_channel") not in ("text", "visual"):
            raise ValueError("Evidence channel required")
        channels.add(finding["evidence_channel"])
    if decision["text_error"] != ("text" in channels) or decision["visual_error"] != (
        "visual" in channels
    ):
        raise ValueError("Declared channels do not match findings")


def validate_visual_confirmation(finding: dict[str, Any], work: Path) -> None:
    """Check localized reinspection provenance, never infer visual correctness."""
    evidence = finding.get("visual_confirmation")
    if not isinstance(evidence, dict) or evidence.get("confirmed") is not True:
        raise ValueError("Visual finding lacks confirmed reinspection")
    for side in ("source", "target"):
        image_path = work / f"{side}-{finding['page']:02d}.png"
        if verify.sha(image_path) != evidence.get(f"{side}_image_sha256"):
            raise ValueError("Reinspection image changed or missing")
        region = evidence.get(f"{side}_region")
        if (
            not isinstance(region, list)
            or len(region) != 4
            or any(type(v) not in (int, float) or not math.isfinite(v) for v in region)
            or not (0 <= region[0] < region[2] <= 1 and 0 <= region[1] < region[3] <= 1)
        ):
            raise ValueError("Reinspection requires normalized nonempty image region")
        for inspection in ("first", "second"):
            observation = evidence.get(f"{side}_{inspection}_observation")
            if not isinstance(observation, str) or not observation.strip():
                raise ValueError("Both source/target inspections require observations")
    if not isinstance(evidence.get("comparison"), str) or not evidence["comparison"].strip():
        raise ValueError("Explicit comparison required")


def validate_visual_coverage(review: dict[str, Any], work: Path, pages: int) -> None:
    """Require image provenance for all pages, including those without findings."""
    coverage = review.get("visual_coverage")
    if not isinstance(coverage, dict):
        raise ValueError("Complete visual coverage record required")
    for side in ("source", "target"):
        entries = coverage.get(side)
        if not isinstance(entries, list) or len(entries) != pages:
            raise ValueError("Incomplete visual coverage")
        seen = set()
        for entry in entries:
            if not isinstance(entry, dict) or type(entry.get("page")) is not int:
                raise ValueError("Invalid visual coverage page")
            page = entry["page"]
            if page in seen or not 1 <= page <= pages:
                raise ValueError("Duplicate or unexpected visual coverage page")
            seen.add(page)
            if verify.sha(work / f"{side}-{page:02d}.png") != entry.get("image_sha256"):
                raise ValueError("Visual coverage image changed")


def validate_document_layout(packet: dict[str, Any], gold: dict[str, Any]) -> int:
    pages = packet.get("pages")
    if type(pages) is not int or pages < 1 or pages != gold.get("pages"):
        raise ValueError("Invalid document page count")
    if gold.get("layout") != "block-pages-v1":
        raise ValueError("Oracle layout mismatch")
    seen = set()
    for case in packet["cases"]:
        source = {b["id"]: b for b in case["source"]}
        target = {b["id"]: b for b in case["target"]}
        if (
            len(source) != len(case["source"])
            or len(target) != len(case["target"])
            or source.keys() != target.keys()
        ):
            raise ValueError("Layout block coverage invalid")
        for key, b in source.items():
            page = b.get("page")
            if (
                type(page) is not int
                or not 1 <= page <= pages
                or target[key].get("page") != page
                or type(target[key].get("page")) is not int
            ):
                raise ValueError("Invalid block page")
            seen.add(page)
    if seen != set(range(1, pages + 1)):
        raise ValueError("Document page coverage incomplete")
    return pages


def expected_channels(case: dict[str, Any]) -> tuple[bool, bool]:
    text = case.get("expected_text_error", case["error"] and case["family"] != "visual")
    visual = case.get("expected_visual_error", case["error"] and case["family"] == "visual")
    if (
        type(case["error"]) is not bool
        or type(text) is not bool
        or type(visual) is not bool
        or case["error"] != (text or visual)
    ):
        raise ValueError("Invalid oracle channel labels")
    return text, visual


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--name", required=True)
    parser.add_argument("--review", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--require-visual-confirmation", action="store_true")
    parser.add_argument("--split", choices=("development", "reserved"))
    args = parser.parse_args()
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}", args.name):
        raise ValueError("Invalid challenge name")
    output = args.output.resolve()
    if output.parent != (verify.REPO / "docs").resolve() or not (
        output.name.startswith("translation-verification-") and output.suffix == ".json"
    ):
        raise ValueError("Output must be docs/translation-verification-*.json")
    work = verify.REPO / "rag/traducao/work" / args.name
    gold_name = args.name
    if args.split:
        work = work / args.split
        gold_name += f"-{args.split}"
    gold_path = verify.REPO / ".cache/qa-sealed" / f"{gold_name}-gold.json"
    gold, gold_hash = verify.snapshot(gold_path)
    packet, packet_hash = verify.snapshot(work / "packet.json")
    review_path = args.review or work / "auditor-review.json"
    review, review_hash = verify.snapshot(review_path)
    if output in (gold_path.resolve(), review_path.resolve(), (work / "packet.json").resolve()):
        raise ValueError("Output would overwrite input")
    if review["packet_sha256"] != packet_hash or gold["packet_sha256"] != packet_hash:
        raise ValueError("Packet changed or review stale")
    for side in ("source", "target"):
        actual = hashlib.sha256((work / f"{side}.pdf").read_bytes()).hexdigest()
        if actual != packet[f"{side}_pdf_sha256"] or actual != review[f"{side}_pdf_sha256"]:
            raise ValueError("PDF changed or review stale")
    if (
        type(review.get("schema_version")) is not int
        or review["schema_version"] != 1
        or not review.get("reviewer")
    ):
        raise ValueError("Review schema/reviewer missing")
    expected = {case["id"]: case for case in gold["cases"]}
    received = {case["id"]: case for case in review["cases"]}
    if (
        len(expected) != len(gold["cases"])
        or len(received) != len(review["cases"])
        or expected.keys() != received.keys()
    ):
        raise ValueError("Case coverage/duplicates invalid")
    packet_cases = [
        {"id": c["id"], "source": c["source"], "target": c["target"]} for c in gold["cases"]
    ]
    if packet["cases"] != packet_cases:
        raise ValueError("Oracle does not match packet inputs")
    document_layout = packet.get("layout") == "block-pages-v1"
    if packet.get("layout") not in (
        "block-pages-v1",
        "2cases/page; same order",
        "2cases/page; same order in both PDFs",
    ):
        raise ValueError("Unsupported packet layout")
    pages = (
        validate_document_layout(packet, gold) if document_layout else (len(packet_cases) + 1) // 2
    )
    if args.require_visual_confirmation:
        validate_visual_coverage(review, work, pages)
    rows = []
    for index, case in enumerate(gold["cases"]):
        expected_text, expected_visual = expected_channels(case)
        result = verify.scan(case["source"], case["target"])
        decision = received[case["id"]]
        ids = {b["id"] for b in case["source"]} | {b["id"] for b in case["target"]}
        if set(decision["examined_block_ids"]) != ids:
            raise ValueError("Incomplete examined blocks")
        if any(type(decision[key]) is not bool for key in ("error", "text_error", "visual_error")):
            raise ValueError("Decision must be boolean")
        if (
            decision["error"] != (decision["text_error"] or decision["visual_error"])
            or bool(decision["findings"]) != decision["error"]
        ):
            raise ValueError("Decision and findings inconsistent")
        page_map = {b["id"]: b["page"] for b in case["source"]}
        validate_findings(case, decision, page_map if document_layout else index // 2 + 1)
        if args.require_visual_confirmation:
            for finding in decision["findings"]:
                if finding["evidence_channel"] == "visual":
                    validate_visual_confirmation(finding, work)
        rows.append(
            {
                "id": case["id"],
                "family": case["family"],
                "expected_error": case["error"],
                "expected_text_error": expected_text,
                "expected_visual_error": expected_visual,
                "rules_detected": bool(result["findings"]),
                "auditor_detected": decision["error"],
                "text_error": decision["text_error"],
                "visual_error": decision["visual_error"],
                "rules": [finding["rule"] for finding in result["findings"]],
            }
        )
    report = {
        "schema_version": 1,
        "configuration": "document-stress-v1"
        if document_layout
        else "stress-v2"
        if args.split
        else "controlled-challenge-v1",
        "split": args.split,
        "cases": len(rows),
        "negative_cases": sum(c["error"] for c in gold["cases"]),
        "valid_controls": sum(not c["error"] for c in gold["cases"]),
        "procedural_blind": "reviewer-declared; not independently authenticated",
        "hard_information_barrier": False,
        "visual_confirmation_required": args.require_visual_confirmation,
        "auditor_first_pass": metrics(rows, "auditor_detected"),
        "rules": metrics(rows, "rules_detected"),
        "text_channel": metrics(
            [dict(row, expected_error=row["expected_text_error"]) for row in rows], "text_error"
        ),
        "visual_channel": metrics(
            [dict(row, expected_error=row["expected_visual_error"]) for row in rows], "visual_error"
        ),
        "families": {
            family: {
                "auditor": metrics(
                    [row for row in rows if row["family"] == family], "auditor_detected"
                ),
                "rules": metrics(
                    [row for row in rows if row["family"] == family], "rules_detected"
                ),
            }
            for family in sorted({row["family"] for row in rows})
        },
        "rows": rows,
        "inputs": {
            "packet_sha256": packet_hash,
            "gold_sha256": gold_hash,
            "review_sha256": review_hash,
            "detector_sha256": verify.DETECTOR_HASH,
            "harness_sha256": verify.HARNESS_HASH,
            "scorer_sha256": SCORER_HASH,
        },
        "limitations": [
            f"{len(rows)} synthetic cases do not cover all possible engine errors.",
            "One LLM judgment per case; no human competence/identity authentication.",
            "Oracle authored by coordinator, not independent bilingual human gold.",
            "Targeted recheck is separate and never changes first-pass score.",
        ],
    }
    if (
        verify.sha(Path(__file__)) != SCORER_HASH
        or verify.sha(Path(verify.__file__)) != verify.DETECTOR_HASH
        or verify.sha(verify.HARNESS_PATH) != verify.HARNESS_HASH
    ):
        raise ValueError("Scorer/detector/harness changed while executing")
    verify.atomic_report(output, report)
    print(report["auditor_first_pass"])
    return 0 if report["auditor_first_pass"]["criterion_passed"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
