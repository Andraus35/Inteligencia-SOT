"""Diagnostic synthetic OCR benchmark. Does not approve documents or alter gates.

Run on the development host with its existing Pillow/Tesseract installation:
  python3 -B rag/traducao/benchmarks/ocr_smoke.py OUTPUT_DIRECTORY
The directory must be new; fixtures and scoring protocol freeze before OCR.
"""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time

from PIL import Image, ImageDraw, ImageFont
import PIL


ENGINE = Path("/usr/bin/tesseract")
FONT = Path("/usr/share/fonts/truetype/open-sans/OpenSans-Regular.ttf")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def distance(left: list[str] | str, right: list[str] | str) -> int:
    previous = list(range(len(right) + 1))
    for index, first in enumerate(left, 1):
        current = [index]
        for column, second in enumerate(right, 1):
            current.append(
                min(current[-1] + 1, previous[column] + 1, previous[column - 1] + (first != second))
            )
        previous = current
    return previous[-1]


def checks(text: str, requirements: list[dict]) -> dict[str, bool]:
    result = {}
    for requirement in requirements:
        if requirement["kind"] == "pattern":
            result[requirement["id"]] = bool(re.search(requirement["pattern"], text))
        else:
            matches = [re.search(pattern, text) for pattern in requirement["patterns"]]
            result[requirement["id"]] = all(matches) and all(
                first.end() <= second.start()
                for first, second in zip(matches, matches[1:])
                if first is not None and second is not None
            )
    return result


def fixture_specs() -> list[dict]:
    # Original synthetic text, defined before rendering or invoking any OCR.
    return [
        {
            "id": "prose",
            "lines": [
                [90, 120, "Do NOT buy when return is -0.50%."],
                [90, 190, "Buy only if n >= 30 and p < 0.05."],
                [90, 260, "Keep exception: no trade on Friday."],
                [90, 330, "Observed return: 1.25%; sample size: 120."],
            ],
            "requirements": [
                {
                    "id": "negation-value",
                    "kind": "pattern",
                    "pattern": r"Do NOT buy when return is -0\.50%\.",
                },
                {
                    "id": "condition",
                    "kind": "pattern",
                    "pattern": r"Buy only if n >= 30 and p < 0\.05\.",
                },
                {"id": "exception", "kind": "pattern", "pattern": r"no trade on Friday"},
                {"id": "return-sample", "kind": "pattern", "pattern": r"1\.25%; sample size: 120"},
            ],
        },
        {
            "id": "columns",
            "lines": [
                [90, 120, "LEFT A: threshold -2.5."],
                [90, 190, "LEFT B: do NOT enter."],
                [90, 260, "LEFT C: then wait 10 days."],
                [940, 120, "RIGHT A: threshold +3.5."],
                [940, 190, "RIGHT B: exit only if true."],
                [940, 260, "RIGHT C: exception is 0."],
            ],
            "requirements": [
                {
                    "id": "column-order",
                    "kind": "order",
                    "patterns": [
                        r"LEFT A:",
                        r"LEFT B:",
                        r"LEFT C:",
                        r"RIGHT A:",
                        r"RIGHT B:",
                        r"RIGHT C:",
                    ],
                },
                {"id": "left-sign", "kind": "pattern", "pattern": r"LEFT A: threshold -2\.5\."},
                {"id": "right-sign", "kind": "pattern", "pattern": r"RIGHT A: threshold \+3\.5\."},
                {"id": "left-negation", "kind": "pattern", "pattern": r"LEFT B: do NOT enter\."},
            ],
        },
        {
            "id": "table",
            "lines": [
                [90, 120, "Group"],
                [680, 120, "Return"],
                [1190, 120, "Count"],
                [90, 190, "Control"],
                [680, 190, "-1.50%"],
                [1190, 190, "30"],
                [90, 260, "Treatment"],
                [680, 260, "+2.75%"],
                [1190, 260, "120"],
            ],
            "gold": "Group Return Count\nControl -1.50% 30\nTreatment +2.75% 120",
            "requirements": [
                {
                    "id": "control-row",
                    "kind": "pattern",
                    "pattern": r"(?m)^Control[ \t]+-1\.50%[ \t]+30[ \t]*$",
                },
                {
                    "id": "treatment-row",
                    "kind": "pattern",
                    "pattern": r"(?m)^Treatment[ \t]+\+2\.75%[ \t]+120[ \t]*$",
                },
                {
                    "id": "header-order",
                    "kind": "pattern",
                    "pattern": r"Group[ \t]+Return[ \t]+Count",
                },
            ],
        },
        {
            "id": "formula-glyph",
            "lines": [
                [90, 120, "z = (x - mu) / sigma"],
                [90, 190, "H0: beta = 0; H1: beta != 0"],
                [90, 260, "Codes: O0 I1 l1 B8 S5"],
                [90, 330, "Range: -10 <= x < +10"],
            ],
            "requirements": [
                {"id": "formula", "kind": "pattern", "pattern": r"z = \(x - mu\) / sigma"},
                {"id": "hypotheses", "kind": "pattern", "pattern": r"H0: beta = 0; H1: beta != 0"},
                {"id": "glyph-codes", "kind": "pattern", "pattern": r"Codes: O0 I1 l1 B8 S5"},
                {"id": "range", "kind": "pattern", "pattern": r"Range: -10 <= x < \+10"},
            ],
        },
    ]


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("usage: ocr_smoke.py NEW_OUTPUT_DIRECTORY")
    # Validate independent scoring examples, including a critical low-edit failure.
    assert distance("kitten", "sitting") == 3
    assert distance(["a", "b"], ["a", "c"]) == 1
    specs = fixture_specs()
    assert all(
        checks(
            specs[0]["lines"][0][2] + "\n" + "\n".join(line[2] for line in specs[0]["lines"][1:]),
            specs[0]["requirements"],
        ).values()
    )
    assert not checks("Do buy when return is -0.50%.", specs[0]["requirements"])["negation-value"]
    assert not checks("Control 30 -1.50%", specs[2]["requirements"])["control-row"]
    output = Path(sys.argv[1]).resolve()
    output.mkdir(parents=True, exist_ok=False)
    font = ImageFont.truetype(str(FONT), 34)
    cases = []
    for spec in specs:
        image = Image.new("RGB", (1800, 1000), "white")
        draw = ImageDraw.Draw(image)
        for x, y, text in spec["lines"]:
            draw.text((x, y), text, fill="black", font=font)
        if spec["id"] == "table":
            for y in (110, 180, 250, 320):
                draw.line((70, y, 1600, y), fill="black", width=2)
        gold = spec.get("gold", "\n".join(line[2] for line in spec["lines"]))
        for variant in ("clean", "low-resolution", "skew", "occlusion"):
            transformed = image.copy()
            dpi = 200
            if variant == "low-resolution":
                transformed = image.resize((450, 250), Image.Resampling.BILINEAR)
                dpi = 50
            elif variant == "skew":
                transformed = image.rotate(
                    3.0, resample=Image.Resampling.BICUBIC, expand=False, fillcolor="white"
                )
            elif variant == "occlusion":
                # Damaged source: diagnosis against pre-damage intent only.
                ImageDraw.Draw(transformed).rectangle((160, 133, 310, 158), fill="white")
            case_id = f"{spec['id']}-{variant}"
            image_path = output / f"{case_id}.png"
            transformed.save(image_path, dpi=(dpi, dpi))
            cases.append(
                {
                    "id": case_id,
                    "type": spec["id"],
                    "variant": variant,
                    "image": image_path.name,
                    "image_sha256": digest(image_path),
                    "dimensions": list(transformed.size),
                    "dpi": dpi,
                    "gold": gold,
                    "gold_basis": "pre-damage intent"
                    if variant == "occlusion"
                    else "synthetic source",
                    "requirements": spec["requirements"],
                    "rendered_lines": spec["lines"],
                }
            )
    version = subprocess.run(
        [str(ENGINE), "--version"], capture_output=True, text=True, check=True
    ).stdout
    language_output = subprocess.run(
        [str(ENGINE), "--list-langs"], capture_output=True, text=True, check=True
    ).stdout
    language_paths = list(Path("/usr/share").glob("tesseract-ocr/*/tessdata/eng.traineddata"))
    if len(language_paths) != 1:
        raise SystemExit("cannot unambiguously pin English traineddata")
    tessdata = language_paths[0]
    protocol = {
        "schema": "synthetic-ocr-smoke-v1",
        "scope": "host diagnostic, never document approval",
        "created_before_ocr": True,
        "runner_sha256": digest(Path(__file__)),
        "engine": str(ENGINE),
        "engine_sha256": digest(ENGINE),
        "version": version,
        "tessdata": str(tessdata),
        "tessdata_sha256": digest(tessdata),
        "font": str(FONT),
        "font_sha256": digest(FONT),
        "pillow": PIL.__version__,
        "python": sys.version,
        "languages": language_output,
        "cases": cases,
        "psm": [3, 6, 11],
        "repetitions": 2,
        "timeout_seconds": 20,
        "normalization": "remove only trailing LF characters from OCR text; CER otherwise literal; WER whitespace split; critical regex case-sensitive, explicit whitespace only",
        "occlusion_policy": "damaged source, diagnose pre-damage intended text; excluded from quality ranking; would require abstention/review",
        "environment": "inherited host, OMP_THREAD_LIMIT=1; no container resource-conformity claim",
    }
    protocol_path = output / "protocol.json"
    write_json(protocol_path, protocol)
    protocol_hash = digest(protocol_path)
    frozen = {case["image"]: case["image_sha256"] for case in cases}
    frozen.update(
        {
            str(ENGINE): digest(ENGINE),
            str(tessdata): digest(tessdata),
            str(FONT): digest(FONT),
            str(Path(__file__).resolve()): digest(Path(__file__)),
        }
    )
    write_json(output / "freeze.json", {"protocol_sha256": protocol_hash, "files": frozen})
    rows = []
    env = dict(os.environ, OMP_THREAD_LIMIT="1")
    # Round-robin orders reversed in the second repetition, preserving all attempts.
    for repeat in range(2):
        for case in cases:
            for psm in [3, 6, 11] if repeat == 0 else [11, 6, 3]:
                start = time.monotonic()
                row = {
                    "case": case["id"],
                    "variant": case["variant"],
                    "psm": psm,
                    "repetition": repeat + 1,
                }
                prefix = output / f"{case['id']}-psm{psm}-r{repeat + 1}"
                try:
                    completed = subprocess.run(
                        [
                            str(ENGINE),
                            str(output / case["image"]),
                            str(prefix),
                            "--tessdata-dir",
                            str(tessdata.parent),
                            "-l",
                            "eng",
                            "--psm",
                            str(psm),
                            "txt",
                            "tsv",
                        ],
                        env=env,
                        capture_output=True,
                        timeout=20,
                        check=False,
                    )
                    (prefix.with_suffix(".stderr")).write_bytes(completed.stderr)
                    row["returncode"] = completed.returncode
                    if completed.returncode != 0 or not prefix.with_suffix(".txt").is_file():
                        row["status"] = "FAIL_INFRASTRUCTURE"
                    else:
                        raw = prefix.with_suffix(".txt").read_text()
                        text = raw.rstrip("\n")
                        gold = case["gold"]
                        row.update(
                            status="SCORED",
                            text=text,
                            text_sha256=digest(prefix.with_suffix(".txt")),
                            tsv_sha256=digest(prefix.with_suffix(".tsv")),
                            character_edits=distance(gold, text),
                            reference_characters=len(gold),
                            word_edits=distance(gold.split(), text.split()),
                            reference_words=len(gold.split()),
                            critical=checks(text, case["requirements"]),
                        )
                except subprocess.TimeoutExpired:
                    row["status"] = "TIMEOUT"
                row["seconds"] = time.monotonic() - start
                rows.append(row)
    unchanged = digest(protocol_path) == protocol_hash and all(
        digest(Path(name) if Path(name).is_absolute() else output / name) == expected
        for name, expected in frozen.items()
    )
    if not unchanged:
        raise SystemExit("frozen inputs changed; results invalid")
    aggregates = []
    for psm in (3, 6, 11):
        selected = [r for r in rows if r["psm"] == psm]
        observed = [r for r in selected if r["status"] == "SCORED"]
        scored = [r for r in observed if r["variant"] != "occlusion"]
        repeat_equal = sum(
            len(
                pair := [r for r in selected if r["case"] == case["id"] and r["status"] == "SCORED"]
            )
            == 2
            and pair[0]["text_sha256"] == pair[1]["text_sha256"]
            for case in cases
        )
        aggregates.append(
            {
                "psm": psm,
                "attempts": len(selected),
                "scored": len(observed),
                "critical_all_pass": sum(all(r["critical"].values()) for r in observed),
                "quality_attempts_excluding_occlusion": len(scored),
                "micro_cer_excluding_occlusion": sum(r["character_edits"] for r in scored)
                / sum(r["reference_characters"] for r in scored)
                if scored
                else None,
                "micro_wer_excluding_occlusion": sum(r["word_edits"] for r in scored)
                / sum(r["reference_words"] for r in scored)
                if scored
                else None,
                "identical_repeated_case_outputs": repeat_equal,
                "repeated_cases": len(cases),
            }
        )
    write_json(
        output / "results.json",
        {
            "schema": "synthetic-ocr-smoke-results-v1",
            "protocol_sha256": protocol_hash,
            "frozen_inputs_unchanged": unchanged,
            "attempts": rows,
            "summary": aggregates,
            "semantic_fidelity_proven": False,
            "production_approval": False,
            "other_engines": "NOT_RUN",
        },
    )
    print(json.dumps({"output": str(output), "attempts": len(rows), "summary": aggregates}))


if __name__ == "__main__":
    main()
