#!/usr/bin/env python3
"""Offline preflight and risk triage; never issues translation approval."""

from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import types
import json
import os
from pathlib import Path
import re
import subprocess
import time
import tempfile
from typing import Any
import xml.etree.ElementTree as ET

REPO = Path(__file__).resolve().parents[1]
HARNESS_PATH = REPO / "rag/traducao/harness/harness.py"
HARNESS_BYTES = HARNESS_PATH.read_bytes()
HARNESS_HASH = hashlib.sha256(HARNESS_BYTES).hexdigest()
DETECTOR_HASH = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
harness = types.ModuleType("translation_harness")
harness.__file__ = str(HARNESS_PATH)
exec(compile(HARNESS_BYTES, str(HARNESS_PATH), "exec"), harness.__dict__)

# Deliberately conservative lexical probes, not an equivalence model.
PROBES = {
    "negation": (r"\b(?:not|never|cannot|can't|doesn't|don't)\b", r"\b(?:não|nunca|jamais)\b"),
    "above": (r"\babove\b", r"\b(?:acima|superior|maior)\b"),
    "below": (r"\bbelow\b", r"\b(?:abaixo|inferior|menor)\b"),
    "otherwise": (r"\botherwise\b", r"\b(?:caso contrário|senão|do contrário)\b"),
    "iff": (r"\bif and only if\b", r"\bse,? e somente se\b"),
    "buy": (r"\b(?:buy|buying)\b", r"\b(?:comprar|compre|compra|comprando)\b"),
    "sell": (r"\b(?:sell|selling)\b", r"\b(?:vender|venda|vendendo|venderá)\b"),
    "percent": (r"\bpercent\b", r"\b(?:por cento|percentual)\b|%"),
}


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parse(data: bytes) -> Any:
    return json.loads(
        data.decode("utf-8"),
        object_pairs_hook=harness.reject_duplicates,
        parse_constant=lambda value: (_ for _ in ()).throw(ValueError(f"Invalid JSON: {value}")),
    )


def read(path: Path) -> Any:
    return parse(path.read_bytes())


def snapshot(path: Path) -> tuple[Any, str]:
    data = path.read_bytes()
    return parse(data), hashlib.sha256(data).hexdigest()


def atomic_report(path: Path, report: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        previous = read(path)
        if (
            not isinstance(previous, dict)
            or previous.get("schema_version") != 1
            or not (
                "configuration" in previous
                or previous.get("approval") is False
                or ("cases_sha256" in previous and "cases" in previous)
            )
        ):
            raise ValueError("Refusing to overwrite a non-report file")
    fd, temporary = tempfile.mkstemp(prefix=".verification-", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            json.dump(report, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
        os.replace(temporary, path)
    finally:
        Path(temporary).unlink(missing_ok=True)


def frames(text: str, portuguese: bool) -> Counter:
    """Narrow action/direction/value pattern; unsupported syntax stays unverified."""
    actions = {
        "comprar": "BUY",
        "compre": "BUY",
        "compra": "BUY",
        "vender": "SELL",
        "venda": "SELL",
        "buy": "BUY",
        "sell": "SELL",
    }
    directions = {"above": "ABOVE", "below": "BELOW", "acima": "ABOVE", "abaixo": "BELOW"}
    pattern = (
        r"\b(comprar|compre|compra|vender|venda)\b\s+(acima|abaixo)(?: de)?\s+([+−-]?\d+(?:[.,]\d+)*)"
        if portuguese
        else r"\b(buy|sell)\b\s+(above|below)\s+([+−-]?\d+(?:[.,]\d+)*)"
    )
    return Counter(
        (actions[a.lower()], directions[d.lower()], n)
        for a, d, n in re.findall(pattern, text, re.I)
    )


def negated_actions(text: str, portuguese: bool) -> Counter:
    pattern = (
        r"\b(?:não|nunca|jamais)\s+(comprar|compre|compra|vender|venda)\b"
        if portuguese
        else r"\b(?:do not|don't|never|cannot|can't)\s+(buy|sell)\b"
    )
    return Counter(
        "BUY" if a.lower() in ("buy", "comprar", "compre", "compra") else "SELL"
        for a in re.findall(pattern, text, re.I)
    )


def scan(
    source: list[dict[str, Any]],
    target: list[dict[str, Any]],
    glossary: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    harness.validate_blocks(source)
    harness.validate_blocks(target)
    findings: list[dict[str, Any]] = []
    expected = {b["id"]: b for b in source}
    actual = {b["id"]: b for b in target}

    def add(rule: str, key: str, level: str, a: str, b: str) -> None:
        findings.append(
            {
                "id": f"V{len(findings) + 1:04d}",
                "rule": rule,
                "block_id": key,
                "page": (expected[key] if key in expected else actual[key])["page"],
                "classification": level,
                "source": a,
                "target": b,
            }
        )

    for key in sorted(expected.keys() - actual.keys()):
        add("missing_block", key, "objective_failure", expected[key]["text"], "")
    for key in sorted(actual.keys() - expected.keys()):
        add("extra_block", key, "objective_failure", "", actual[key]["text"])
    if [b["id"] for b in source] != [b["id"] for b in target]:
        add("block_order", source[0]["id"], "risk", " ".join(expected), " ".join(actual))
    for key in expected:
        if key not in actual:
            continue
        a, b = expected[key], actual[key]
        x, y = a["text"], b["text"]
        if (a["page"], a["kind"]) != (b["page"], b["kind"]):
            add("location_type", key, "objective_failure", x, y)
        if harness.numeric_tokens(x) != harness.numeric_tokens(y):
            add("numbers", key, "objective_failure", x, y)
        for token in a.get("protected_tokens", []):
            if x.count(token) != y.count(token):
                add("protected_token", key, "objective_failure", token, y)
        if a["kind"] in ("formula", "code") and a["preserved_content"] != b["preserved_content"]:
            add(
                "preserved_content",
                key,
                "objective_failure",
                a["preserved_content"],
                b["preserved_content"],
            )
        if a["kind"] == "table":
            ac, bc = a["cells"], b["cells"]
            if [len(r) for r in ac] != [len(r) for r in bc]:
                add("table_shape", key, "objective_failure", str(ac), str(bc))
            elif any(
                harness.numeric_tokens(c) != harness.numeric_tokens(d)
                for ar, br in zip(ac, bc)
                for c, d in zip(ar, br)
            ):
                add("table_numbers", key, "objective_failure", str(ac), str(bc))
        for term in glossary or []:
            if term.get("mandatory"):

                def pattern(s: str) -> str:
                    return r"(?<!\w)" + re.escape(s) + r"(?!\w)"

                if len(re.findall(pattern(term["source"]), x, re.I)) > len(
                    re.findall(pattern(term["target"]), y, re.I)
                ):
                    add("glossary", key, "objective_failure", term["source"], term["target"])
        if re.search("[\ufffd\u2047]", y):
            add("corrupt_glyph", key, "risk", x, y)
        if Counter(re.findall(r"[<>≤≥=]", x)) != Counter(re.findall(r"[<>≤≥=]", y)):
            add("operators", key, "risk", x, y)
        if frames(x, False) and frames(y, True) and frames(x, False) != frames(y, True):
            add("action_condition_binding", key, "risk", x, y)
        if negated_actions(x, False) and negated_actions(x, False) != negated_actions(y, True):
            add("negation_binding", key, "risk", x, y)
        bindings = r"\b([A-Za-z])\s*([<>≤≥=])\s*([+−-]?\d+(?:[.,]\d+)*)"
        if Counter(re.findall(bindings, x)) != Counter(re.findall(bindings, y)):
            add("operator_binding", key, "risk", x, y)
        # Literal code/formulas are intentionally preserved, not translated prose.
        # Require both the declared content and actual text to match: metadata
        # alone must never conceal a changed expression or surrounding prose.
        literal_preserved = (
            a["kind"] in ("formula", "code")
            and b["kind"] == a["kind"]
            and x == y == a["preserved_content"] == b["preserved_content"]
        )
        if not literal_preserved:
            for name, (en, pt) in PROBES.items():
                if re.search(en, x, re.I) and not re.search(pt, y, re.I):
                    add(name, key, "risk", x, y)
        # Only a warning: language expansion, captions and paraphrases vary.
        if len(x.split()) >= 12 and len(y.split()) / len(x.split()) < 0.45:
            add("short_translation", key, "risk", x, y)
        for relation in ("figure_id", "note_id", "parent_id"):
            if relation in a and a[relation] != b.get(relation):
                add("relation", key, "objective_failure", str(a[relation]), str(b.get(relation)))
    return {
        "schema_version": 1,
        "approval": False,
        "source_blocks": len(source),
        "target_blocks": len(target),
        "findings": findings,
        "objective": "failed"
        if any(f["classification"] == "objective_failure" for f in findings)
        else "passed",
        "semantic": "not_executed",
        "visual_content": "not_executed",
        "limitations": [
            "Lexical probes are risk alerts, not semantic certification.",
            "Relations without explicit metadata cannot be checked.",
        ],
    }


def pdf_geometry(path: Path, strict: bool = False) -> dict[str, Any]:
    data = path.read_bytes()
    work = REPO / "rag/traducao/work"
    work.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="pdf-verification-", dir=work) as directory:
        frozen = Path(directory) / "source.pdf"
        frozen.write_bytes(data)
        result = subprocess.run(
            ["pdftotext", "-bbox", str(frozen), "-"],
            capture_output=True,
            timeout=60,
            check=True,
        )
    # Poppler produces a fixed XHTML document; strip doctype before stdlib parsing.
    raw = re.sub(rb"<!DOCTYPE[^>]*>", b"", result.stdout)
    root = ET.fromstring(raw)
    pages = root.findall(".//{*}page")
    if not pages:
        raise ValueError("PDF has no inspectable pages")
    issues = []
    empty = []
    overlaps = []
    small_text = []
    for number, page in enumerate(pages, 1):
        width, height = float(page.attrib["width"]), float(page.attrib["height"])
        words = page.findall(".//{*}word")
        if not words:
            empty.append(number)
        boxes = []
        for word in words:
            x0, y0, x1, y1 = (float(word.attrib[k]) for k in ("xMin", "yMin", "xMax", "yMax"))
            boxes.append((x0, y0, x1, y1, word.text))
            if strict and y1 - y0 < 8:
                small_text.append({"page": number, "text": word.text, "height": y1 - y0})
            if not (0 <= x0 <= x1 <= width and 0 <= y0 <= y1 <= height):
                issues.append({"page": number, "text": word.text, "bbox": [x0, y0, x1, y1]})
        if strict:
            boxes.sort(key=lambda box: box[1])
            for i, a in enumerate(boxes):
                for b in boxes[i + 1 :]:
                    if b[1] >= a[3]:
                        break
                    intersection = max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(
                        0, min(a[3], b[3]) - max(a[1], b[1])
                    )
                    area = min((a[2] - a[0]) * (a[3] - a[1]), (b[2] - b[0]) * (b[3] - b[1]))
                    if area > 0 and intersection / area > 0.15:
                        overlaps.append(
                            {
                                "page": number,
                                "text_a": a[4],
                                "text_b": b[4],
                                "bbox_a": a[:4],
                                "bbox_b": b[:4],
                            }
                        )
    return {
        "strict": strict,
        "overlaps": overlaps,
        "small_text": small_text,
        "status": "failed"
        if issues or overlaps or small_text
        else "incomplete"
        if empty
        else "passed",
        "pages": len(pages),
        "out_of_bounds": issues,
        "pages_without_text": empty,
        "pdf_sha256": hashlib.sha256(data).hexdigest(),
        "scope": "Text bounding boxes only; images, overlaps, "
        "clipping paths and caption associations require visual audit.",
    }


def benchmark(cases: list[dict[str, Any]], repeats: int) -> dict[str, Any]:
    rows = []
    if not isinstance(cases, list) or not cases:
        raise ValueError("Empty/invalid benchmark")
    ids = set()
    for case in cases:
        if (
            not isinstance(case, dict)
            or not isinstance(case.get("id"), str)
            or case["id"] in ids
            or type(case.get("error")) is not bool
            or not isinstance(case.get("family"), str)
        ):
            raise ValueError("Invalid or duplicated benchmark case")
        ids.add(case["id"])
        for repeat in range(repeats):
            started = time.monotonic()
            report = scan(case["source"], case["target"])
            detected = bool(report["findings"])
            rows.append(
                {
                    "id": case["id"],
                    "family": case["family"],
                    "repeat": repeat + 1,
                    "expected_error": case["error"],
                    "detected": detected,
                    "correct": detected == case["error"],
                    "rules": sorted({f["rule"] for f in report["findings"]}),
                    "seconds": time.monotonic() - started,
                }
            )
    tp = sum(r["detected"] and r["expected_error"] for r in rows)
    fn = sum(not r["detected"] and r["expected_error"] for r in rows)
    fp = sum(r["detected"] and not r["expected_error"] for r in rows)
    tn = sum(not r["detected"] and not r["expected_error"] for r in rows)
    families = {}
    unique = [row for row in rows if row["repeat"] == 1]
    for family in sorted({row["family"] for row in unique}):
        group = [row for row in unique if row["family"] == family]
        families[family] = {
            "error_cases": sum(row["expected_error"] for row in group),
            "detected_errors": sum(row["expected_error"] and row["detected"] for row in group),
            "valid_cases": sum(not row["expected_error"] for row in group),
            "false_alarms": sum(not row["expected_error"] and row["detected"] for row in group),
        }
    return {
        "families_unique_cases": families,
        "schema_version": 1,
        "configuration": "offline-rules-v1",
        "cases": len(cases),
        "repeats": repeats,
        "judgments": len(rows),
        "true_positive": tp,
        "false_negative": fn,
        "false_positive": fp,
        "true_negative": tn,
        "recall": tp / (tp + fn) if tp + fn else None,
        "precision": tp / (tp + fp) if tp + fp else None,
        "criterion_passed": fn == 0 and fp == 0,
        "rows": rows,
        "limitations": [
            "Synthetic labels authored locally; no independent bilingual gold.",
            "Deterministic repeats test stability, not LLM variability.",
            "Not a held-out model selection benchmark.",
        ],
    }


def semantic_packet(cases: list[dict[str, Any]], cases_hash: str) -> dict[str, Any]:
    # Validate baseline inputs before removing labels from the auditor packet.
    benchmark(cases, 1)
    return {
        "schema_version": 1,
        "cases_sha256": cases_hash,
        "cases": [{"id": c["id"], "source": c["source"], "target": c["target"]} for c in cases],
    }


def combine_semantic(
    report: dict[str, Any],
    cases: list[dict[str, Any]],
    cases_hash: str,
    packet_path: Path,
    review_path: Path,
) -> None:
    packet, packet_hash = snapshot(packet_path)
    review, review_hash = snapshot(review_path)
    if packet != semantic_packet(cases, cases_hash):
        raise ValueError("Semantic packet differs from benchmark inputs")
    if (
        review.get("schema_version") != 1
        or review.get("packet_sha256") != packet_hash
        or review.get("cases_sha256") != cases_hash
        or not review.get("reviewer")
    ):
        raise ValueError("Semantic review absent/stale or unidentified")
    expected = {c["id"]: c for c in cases}
    decisions = {}
    for item in review["cases"]:
        key = item["id"]
        if key not in expected or key in decisions or type(item.get("error")) is not bool:
            raise ValueError("Invalid/duplicated semantic case")
        source = {b["id"]: b for b in expected[key]["source"]}
        target = {b["id"]: b for b in expected[key]["target"]}
        if set(item["examined_block_ids"]) != source.keys() | target.keys():
            raise ValueError("Incomplete semantic block coverage")
        if not isinstance(item.get("findings"), list) or bool(item["findings"]) != item["error"]:
            raise ValueError("Semantic decision requires consistent findings")
        for finding in item["findings"]:
            block_id = finding["block_id"]
            if block_id not in source and block_id not in target:
                raise ValueError("Unlocated semantic finding")
            for side, blocks in (("source", source), ("target", target)):
                evidence = finding[side]
                text = blocks.get(block_id, {}).get("text", "")
                if not isinstance(evidence, str) or evidence not in text:
                    raise ValueError("Semantic evidence does not match input")
                if text and not evidence:
                    raise ValueError("Semantic finding needs nonempty evidence")
            if (
                finding.get("severity") not in ("critical", "major", "minor")
                or not finding.get("category")
                or not finding.get("reason")
            ):
                raise ValueError("Semantic severity/category/reason missing")
        decisions[key] = item["error"]
    if decisions.keys() != expected.keys():
        raise ValueError("Semantic review does not cover all cases")
    unique = [row for row in report["rows"] if row["repeat"] == 1]
    outcomes = [
        {
            "id": row["id"],
            "expected_error": row["expected_error"],
            "semantic_detected": decisions[row["id"]],
            "combined_detected": row["detected"] or decisions[row["id"]],
        }
        for row in unique
    ]
    tp = sum(r["expected_error"] and r["combined_detected"] for r in outcomes)
    fn = sum(r["expected_error"] and not r["combined_detected"] for r in outcomes)
    fp = sum(not r["expected_error"] and r["combined_detected"] for r in outcomes)
    tn = sum(not r["expected_error"] and not r["combined_detected"] for r in outcomes)
    report["semantic"] = {
        "reviewer": review["reviewer"],
        "packet_sha256": packet_hash,
        "review_sha256": review_hash,
        "judgments": len(decisions),
        "repeats": 1,
        "limitations": review.get("limitations", []),
    }
    report["combined_unique_cases"] = {
        "true_positive": tp,
        "false_negative": fn,
        "false_positive": fp,
        "true_negative": tn,
        "recall": tp / (tp + fn),
        "precision": tp / (tp + fp) if tp + fp else None,
        "criterion_passed": fn == 0 and fp == 0,
        "outcomes": outcomes,
    }
    report["limitations"].append("Review metadata does not authenticate reviewer or competence.")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    audit = commands.add_parser("audit")
    audit.add_argument("--plan", type=Path, required=True)
    audit.add_argument("--translation", type=Path, required=True)
    audit.add_argument("--pdf", type=Path)
    audit.add_argument("--strict-pdf", action="store_true")
    audit.add_argument("--batch", choices=("pilot", "full"), default="pilot")
    audit.add_argument("--output", type=Path, required=True)
    bench = commands.add_parser("benchmark")
    prepare = commands.add_parser("prepare-semantic")
    prepare.add_argument("--cases", type=Path, required=True)
    prepare.add_argument("--output", type=Path, required=True)
    bench.add_argument("--cases", type=Path, required=True)
    bench.add_argument("--semantic-packet", type=Path)
    bench.add_argument("--semantic-review", type=Path)
    bench.add_argument("--repeats", type=int, default=3)
    bench.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        inputs = [args.plan, args.translation] if args.command == "audit" else [args.cases]
        if args.command == "audit" and args.pdf:
            inputs.append(args.pdf)
        output = args.output.resolve()
        if output in [p.resolve() for p in inputs] or output == Path(__file__).resolve():
            raise ValueError("Output would overwrite input or detector")
        if args.command in ("audit", "prepare-semantic"):
            work = (REPO / "rag/traducao/work").resolve()
            if not output.is_relative_to(work):
                raise ValueError("Documentary reports must stay in rag/traducao/work")
        if args.command == "audit":
            plan, plan_hash = snapshot(args.plan)
            target, target_hash = snapshot(args.translation)
            source = plan["source_blocks"]
            if args.batch == "pilot":
                selected = set(plan["pilot_block_ids"])
                source = [b for b in source if b["id"] in selected]
                if {b["id"] for b in source} != selected:
                    raise ValueError("Pilot IDs absent from source")
            report = scan(source, target, plan["glossary"])
            report["inputs"] = {
                "plan_sha256": plan_hash,
                "translation_sha256": target_hash,
                "detector_sha256": DETECTOR_HASH,
                "harness_sha256": HARNESS_HASH,
            }
            if args.pdf:
                report["pdf_geometry"] = pdf_geometry(args.pdf, strict=args.strict_pdf)
            failed = report["objective"] == "failed" or bool(report["findings"])
            failed |= report.get("pdf_geometry", {}).get("status", "passed") != "passed"
        elif args.command == "prepare-semantic":
            cases, cases_hash = snapshot(args.cases)
            report = semantic_packet(cases, cases_hash)
            failed = False
        else:
            if bool(args.semantic_packet) != bool(args.semantic_review):
                raise ValueError("Both semantic packet and review are required")
            if args.semantic_packet:
                if output in (args.semantic_packet.resolve(), args.semantic_review.resolve()):
                    raise ValueError("Output would overwrite semantic input")
            if not 1 <= args.repeats <= 10:
                raise ValueError("repeats must be between 1 and 10")
            if output.parent != (REPO / "docs").resolve() or not (
                output.name.startswith("translation-verification-") and output.suffix == ".json"
            ):
                raise ValueError("Benchmark reports must use docs/translation-verification-*.json")
            cases, cases_hash = snapshot(args.cases)
            report = benchmark(cases, args.repeats)
            report["inputs"] = {
                "cases_sha256": cases_hash,
                "detector_sha256": DETECTOR_HASH,
                "harness_sha256": HARNESS_HASH,
            }
            if args.semantic_packet:
                combine_semantic(
                    report, cases, cases_hash, args.semantic_packet, args.semantic_review
                )
                failed = not report["combined_unique_cases"]["criterion_passed"]
            else:
                failed = not report["criterion_passed"]
        if sha(Path(__file__)) != DETECTOR_HASH or sha(HARNESS_PATH) != HARNESS_HASH:
            raise ValueError("Detector/harness changed while executing")
        atomic_report(output, report)
        print(json.dumps({"output": str(args.output), "alerts": failed, "approval": False}))
        return 2 if failed else 0
    except (
        ValueError,
        KeyError,
        TypeError,
        OSError,
        subprocess.SubprocessError,
        ET.ParseError,
    ) as exc:
        print(json.dumps({"status": "error", "message": str(exc), "approval": False}))
        return 3


if __name__ == "__main__":
    raise SystemExit(main())
