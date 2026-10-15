#!/usr/bin/env python3
"""Inject review corruption into copies; verify refusal without changing originals."""

import argparse
import copy
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

import translation_verify as verify


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--name", required=True)
    parser.add_argument("--split", choices=("development", "none"), default="development")
    args = parser.parse_args()
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}", args.name):
        raise ValueError("Unsafe challenge name")
    work = verify.REPO / "rag/traducao/work" / args.name
    if args.split == "development":
        work = work / "development"
    review, review_hash = verify.snapshot(work / "auditor-review.json")
    output = verify.REPO / "docs" / f"translation-verification-{args.name}-refusals.json"
    if output.exists():
        raise ValueError("Historical report must not be overwritten")
    mutations = {
        "stale_packet": "Packet changed or review stale",
        "stale_pdf": "PDF changed or review stale",
        "missing_visual_page": "Incomplete visual coverage",
        "empty_visual_region": "Reinspection requires normalized nonempty image region",
        "forged_quote": "Missing or forged literal evidence",
        "duplicate_case": "Case coverage/duplicates invalid",
        "wrong_block_page": "Finding page differs from packet layout",
        "duplicate_visual_page": "Duplicate or unexpected visual coverage page",
        "missing_repeat_observation": "Both source/target inspections require observations",
    }
    rows = []
    with tempfile.TemporaryDirectory(prefix="review-faults-", dir=work) as directory:
        path = Path(directory) / "mutated-review.json"
        for name, expected in mutations.items():
            bad = copy.deepcopy(review)
            if name == "stale_packet":
                bad["packet_sha256"] = "stale"
            elif name == "stale_pdf":
                bad["target_pdf_sha256"] = "stale"
            elif name == "missing_visual_page":
                bad["visual_coverage"]["target"].pop()
            elif name == "duplicate_case":
                bad["cases"].append(copy.deepcopy(bad["cases"][0]))
            elif name == "duplicate_visual_page":
                bad["visual_coverage"]["target"][1]["page"] = bad["visual_coverage"]["target"][0][
                    "page"
                ]
            elif name == "wrong_block_page":
                finding = next(f for c in bad["cases"] for f in c["findings"])
                finding["page"] += 1
            elif name == "missing_repeat_observation":
                finding = next(
                    f
                    for c in bad["cases"]
                    for f in c["findings"]
                    if f["evidence_channel"] == "visual"
                )
                finding["visual_confirmation"].pop("source_second_observation")
            elif name == "empty_visual_region":
                finding = next(
                    f
                    for c in bad["cases"]
                    for f in c["findings"]
                    if f["evidence_channel"] == "visual"
                )
                finding["visual_confirmation"]["target_region"] = [0, 0, 0, 0]
            else:
                finding = next(f for c in bad["cases"] for f in c["findings"])
                finding["source"] = "fabricated evidence not in packet"
            path.write_text(json.dumps(bad, ensure_ascii=False))
            refused_output = (
                verify.REPO / "docs" / f"translation-verification-{args.name}-fault-{name}.json"
            )
            if refused_output.exists():
                raise ValueError("Fault output already exists; refuse overwrite")
            result = subprocess.run(
                [
                    sys.executable,
                    str(verify.REPO / "scripts/translation_challenge_score.py"),
                    "--name",
                    args.name,
                    *(["--split", "development"] if args.split == "development" else []),
                    "--require-visual-confirmation",
                    "--review",
                    str(path),
                    "--output",
                    str(refused_output),
                ],
                capture_output=True,
                text=True,
                timeout=30,
            )
            passed = (
                result.returncode != 0 and expected in result.stderr and not refused_output.exists()
            )
            rows.append(
                {
                    "mutation": name,
                    "expected_refusal": expected,
                    "returncode": result.returncode,
                    "passed": passed,
                }
            )
    if verify.sha(work / "auditor-review.json") != review_hash:
        raise ValueError("Original review changed during tests")
    verify.atomic_report(
        output,
        {
            "schema_version": 1,
            "review_sha256": review_hash,
            "scorer_sha256": verify.sha(verify.REPO / "scripts/translation_challenge_score.py"),
            "injector_sha256": verify.sha(Path(__file__)),
            "tests": rows,
            "passed": all(row["passed"] for row in rows),
            "limitations": ["Integrity refusal does not prove semantic or visual correctness."],
        },
    )
    print(json.dumps({"tests": len(rows), "passed": sum(row["passed"] for row in rows)}))
    if not all(row["passed"] for row in rows):
        raise SystemExit(2)


if __name__ == "__main__":
    main()
