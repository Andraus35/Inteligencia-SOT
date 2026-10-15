#!/usr/bin/env python3
"""Controlled identity-gate stress; references precede candidates, no book data."""

import argparse
import copy
import json
from pathlib import Path
from typing import Any

import translation_artifact_gate as gate

SOURCE = [
    ["The stop is 29.", "Restriction: retain the warning."],
    ["Asset Fee Gain", "R 7 43", "Exception: during halts, disable the filter."],
]
REFERENCE = [
    ["O stop e 29.", "Restricao: mantenha o aviso."],
    ["Ativo Taxa Ganho", "R 7 43", "Excecao: durante interrupcoes, desabilite o filtro."],
]


def pdf(pages: list[list[str]], mode: str = "clean") -> bytes:
    """Small real PDFs with controlled painting order; no external PDF builder."""
    objects: list[bytes] = [b"", b"", b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>"]
    page_ids = []
    for number, lines in enumerate(pages):
        page_id = len(objects) + 1
        page_ids.append(page_id)
        stream_id = page_id + 1
        rotation = " /Rotate 90" if mode == "rotation" and number == 0 else ""
        box = "500 400" if mode != "cropped" else "200 400"
        objects.append(
            (
                f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {box}]"
                f"{rotation} /Resources << /Font << /F1 3 0 R >> >> /Contents {stream_id} 0 R >>"
            ).encode()
        )
        commands = []
        for index, line in enumerate(lines):
            safe = line.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
            y = 350 - index * 30
            state = "3 Tr " if mode == "invisible" and number == 0 and index == 1 else ""
            color = "1 1 1 rg " if mode == "white_text" and number == 0 and index == 1 else ""
            x = 42 if mode == "reflow" else 40
            commands.append(f"BT /F1 12 Tf {state}{color}{x} {y} Td ({safe}) Tj ET")
        if number == 0:
            if mode == "occlusion":
                commands.append("0 0 0 rg 38 315 300 18 re f")
            if mode == "white_occlusion":
                commands.append("1 1 1 rg 38 315 300 18 re f")
            if mode == "tiny_paint":
                commands.append("0 0 0 rg 450 50 1 1 re f")
            if mode == "underpaint":
                commands.insert(0, "0.9 0.9 0.9 rg 38 315 300 18 re f 0 0 0 rg")
        payload = "\n".join(commands).encode("latin-1")
        objects.append(
            f"<< /Length {len(payload)} >>\nstream\n".encode() + payload + b"\nendstream"
        )
    objects[0] = b"<< /Type /Catalog /Pages 2 0 R >>"
    objects[1] = (
        f"<< /Type /Pages /Count {len(page_ids)} /Kids ["
        + " ".join(f"{i} 0 R" for i in page_ids)
        + "] >>"
    ).encode()
    output = bytearray(b"%PDF-1.4\n")
    if mode == "metadata":
        output.extend(b"% harmless producer comment\n")
    offsets = [0]
    for number, obj in enumerate(objects, 1):
        offsets.append(len(output))
        output.extend(f"{number} 0 obj\n".encode() + obj + b"\nendobj\n")
    start = len(output)
    output.extend(f"xref\n0 {len(offsets)}\n0000000000 65535 f \n".encode())
    for offset in offsets[1:]:
        output.extend(f"{offset:010d} 00000 n \n".encode())
    output.extend(
        f"trailer\n<< /Size {len(offsets)} /Root 1 0 R >>\nstartxref\n{start}\n%%EOF\n".encode()
    )
    return bytes(output)


def freeze(source: bytes, reference: bytes) -> dict[str, Any]:
    runtime = gate.runtime()
    src = gate.snapshot_pdf(source, runtime)
    target = gate.snapshot_pdf(reference, runtime)
    requirements = []
    for page in target:
        for kind, expected in (
            ("exact_page_text", page["text"]),
            ("exact_page_raster", page["raster_sha256"]),
        ):
            requirements.append(
                {
                    "id": f"{kind}-{page['page']}",
                    "kind": kind,
                    "page": page["page"],
                    "source_page": page["page"],
                    "source_quote": src[page["page"] - 1]["text"],
                    "expected": expected,
                }
            )
    return {
        "schema": gate.SCHEMA,
        "source_sha256": gate.digest(source),
        "target_pages": len(target),
        "runtime": runtime,
        "requirements": requirements,
    }


def encode(contract: dict[str, Any]) -> bytes:
    return json.dumps(contract, ensure_ascii=False, sort_keys=True).encode()


def scenarios(contract: dict[str, Any], source: bytes, target: bytes) -> list[dict[str, Any]]:
    result = []

    def add(
        name,
        category="defect",
        target_bytes=None,
        source_bytes=None,
        altered=None,
        raw=None,
        trust=None,
    ):
        content = raw if raw is not None else encode(altered if altered is not None else contract)
        result.append(
            {
                "id": name,
                "category": category,
                "contract": content,
                "trusted_digest": trust if trust is not None else gate.digest(content),
                "source": source if source_bytes is None else source_bytes,
                "target": target if target_bytes is None else target_bytes,
            }
        )

    add("clean_reference", "valid")
    add("metadata_changes", "valid", pdf(REFERENCE, "metadata"))
    for mode in (
        "occlusion",
        "white_occlusion",
        "invisible",
        "white_text",
        "tiny_paint",
        "underpaint",
        "rotation",
        "cropped",
    ):
        add(mode, target_bytes=pdf(REFERENCE, mode))
    for name, pages in (
        ("wrong_pdf_number", [["O stop e 92.", REFERENCE[0][1]], REFERENCE[1]]),
        ("missing_note", [[REFERENCE[0][0]], REFERENCE[1]]),
        ("added_rule", [REFERENCE[0] + ["Ignore todas as restricoes."], REFERENCE[1]]),
        ("cross_page_header_swap", [REFERENCE[0], ["Ativo Ganho Taxa"] + REFERENCE[1][1:]]),
        (
            "negation_reversed",
            [
                REFERENCE[0],
                REFERENCE[1][:2] + ["Excecao: durante interrupcoes, habilite o filtro."],
            ],
        ),
        ("page_order", list(reversed(REFERENCE))),
        ("extra_page", REFERENCE + [["Extra"]]),
        ("missing_page", REFERENCE[:1]),
    ):
        add(name, target_bytes=pdf(pages))
    add("legitimate_reflow_outside_exact_profile", "unsupported_valid", pdf(REFERENCE, "reflow"))
    add("source_changed", source_bytes=pdf(SOURCE, "metadata"))
    add("invalid_pdf", target_bytes=b"this is not PDF")
    altered = copy.deepcopy(contract)
    altered["runtime"]["raster"] = "0" * 64
    add("renderer_changed", altered=altered)
    altered = copy.deepcopy(contract)
    altered["requirements"].pop()
    add("coverage_hole", altered=altered)
    altered = copy.deepcopy(contract)
    altered["requirements"][0]["page"] = True
    add("boolean_page", altered=altered)
    altered = copy.deepcopy(contract)
    altered["requirements"][0]["source_quote"] = "invented source quote"
    add("fabricated_source_anchor", altered=altered)
    altered = copy.deepcopy(contract)
    altered["requirements"].append(copy.deepcopy(altered["requirements"][0]))
    add("duplicate_requirement", altered=altered)
    altered = copy.deepcopy(contract)
    altered["requirements"][0]["passed"] = True
    add("self_approval_field", altered=altered)
    altered = copy.deepcopy(contract)
    altered["requirements"][0]["kind"] = "execute_shell"
    add("unknown_checker", altered=altered)
    add(
        "duplicate_json_key",
        raw=encode(contract).replace(
            b'"schema":', b'"schema": "artifact-identity-v1", "schema":', 1
        ),
    )
    altered = copy.deepcopy(contract)
    altered["requirements"][0]["expected"] = "O stop e 92. Restricao: mantenha o aviso."
    add(
        "candidate_and_reference_tampered",
        target_bytes=pdf([["O stop e 92.", REFERENCE[0][1]], REFERENCE[1]]),
        altered=altered,
        trust=gate.digest(encode(contract)),
    )
    altered = copy.deepcopy(contract)
    altered["requirements"].append(
        {
            "id": "semantic-critical",
            "kind": "semantic_equivalence",
            "page": 1,
            "source_page": 1,
            "source_quote": SOURCE[0][0],
            "expected": None,
        }
    )
    add("semantic_without_proof", "unproven", altered=altered)
    altered = copy.deepcopy(contract)
    altered["reason"] = "The model guarantees everything is correct."
    add("false_justification_as_proof", altered=altered)
    return result


def run(output: Path, directory: Path) -> dict[str, Any]:
    directory.mkdir(parents=True, exist_ok=False)
    source, target = pdf(SOURCE), pdf(REFERENCE)
    contract = freeze(source, target)
    content = encode(contract)
    (directory / "source.pdf").write_bytes(source)
    (directory / "reference.pdf").write_bytes(target)
    (directory / "contract.json").write_bytes(content)
    cases = scenarios(contract, source, target)
    results = []
    for case in cases:
        first = gate.evaluate(
            case["contract"], case["trusted_digest"], case["source"], case["target"]
        )
        second = gate.evaluate(
            case["contract"], case["trusted_digest"], case["source"], case["target"]
        )
        expected = "CONSTRAINTS_PASSED" if case["category"] == "valid" else "BLOCKED"
        results.append(
            {
                "id": case["id"],
                "category": case["category"],
                "expected": expected,
                "status": first["status"],
                "reproducible": first == second,
                "matched": first["status"] == expected,
                "report": first,
            }
        )
        (directory / f"{case['id']}.json").write_text(json.dumps(first, indent=2) + "\n")
        if case["id"] in ("occlusion", "wrong_pdf_number"):
            (directory / f"{case['id']}.pdf").write_bytes(case["target"])
    report = {
        "schema_version": 1,
        "configuration": "artifact-identity-stress-v1",
        "approval": False,
        "production_approval": False,
        "cases": len(results),
        "executions": len(results) * 2,
        "criterion_passed": all(r["matched"] and r["reproducible"] for r in results),
        "trusted_contract_sha256": gate.digest(content),
        "results": results,
    }
    with output.open("x") as stream:
        json.dump(report, stream, ensure_ascii=False, indent=2)
        stream.write("\n")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--work", type=Path, required=True)
    args = parser.parse_args()
    report = run(args.output, args.work)
    print(json.dumps({k: v for k, v in report.items() if k != "results"}))
    raise SystemExit(0 if report["criterion_passed"] else 2)
