#!/usr/bin/env python3
"""New document-level stress cases; labels stay outside the auditor packet."""

import argparse
import copy
import hashlib
import importlib
import json
import os
from pathlib import Path
import random
import re
import sys
import textwrap
from typing import Any

import translation_verify as verify


def corpus() -> list[dict[str, Any]]:
    cases: list[dict[str, Any]] = []

    def pair(
        family: str,
        en: list[str],
        good: list[str],
        bad: list[str],
        cross: bool = False,
        visual: str | None = None,
        kind: str = "text",
        protected: list[str] | None = None,
    ) -> None:
        for error, text in ((False, good), (True, bad)):

            def blocks(values: list[str]) -> list[dict[str, Any]]:
                result = []
                for i, value in enumerate(values):
                    b: dict[str, Any] = {"id": f"b{i + 1}", "page": 1, "kind": kind, "text": value}
                    if kind == "code":
                        b["preserved_content"] = value
                    if protected:
                        b["protected_tokens"] = protected
                    result.append(b)
                return result

            cases.append(
                {
                    "family": family,
                    "source": blocks(en),
                    "target": blocks(text),
                    "error": error,
                    "expected_text_error": error and visual is None,
                    "expected_visual_error": error and visual is not None,
                    "cross_page": cross,
                    "visual_mode": visual if error else None,
                }
            )

    pair(
        "anaphora",
        [
            "Series U records revenue; series V records expenses.",
            "The latter is deducted from the former.",
        ],
        [
            "A série U registra receita; a série V registra despesas.",
            "A segunda é deduzida da primeira.",
        ],
        [
            "A série U registra receita; a série V registra despesas.",
            "A primeira é deduzida da segunda.",
        ],
    )
    pair(
        "cross_page_exception",
        ["The filter is enabled by default.", "Exception: during halts, the filter is disabled."],
        [
            "O filtro fica habilitado por padrão.",
            "Exceção: durante interrupções, o filtro fica desabilitado.",
        ],
        [
            "O filtro fica habilitado por padrão.",
            "Exceção: durante interrupções, o filtro continua habilitado.",
        ],
        cross=True,
    )
    pair(
        "inclusive_boundary",
        ["if balance >= 37: retain()"],
        ["if balance >= 37: retain()"],
        ["if balance > 37: retain()"],
        kind="code",
    )
    pair(
        "timezone",
        ["Execute at 14:00 UTC. The local timezone is unspecified."],
        ["Execute às 14:00 UTC. O fuso horário local não foi especificado."],
        ["Execute às 14:00 no fuso local. O fuso horário local não foi especificado."],
    )
    pair(
        "homoglyph",
        ["A labels assets; Α labels allocations."],
        ["A identifica ativos; Α identifica alocações."],
        ["A identifica ativos; A identifica alocações."],
        protected=["Α"],
    )
    pair(
        "fee_binding",
        ["The estimate of 83 USD is before fees, not after fees."],
        ["A estimativa de 83 USD é anterior às taxas, não posterior às taxas."],
        ["A estimativa de 83 USD é posterior às taxas, não anterior às taxas."],
    )
    pair(
        "table_continuation",
        ["Asset Fee Gain\nR 7 43", "Asset Fee Gain\nS 11 59"],
        ["Ativo Taxa Ganho\nR 7 43", "Ativo Taxa Ganho\nS 11 59"],
        ["Ativo Taxa Ganho\nR 7 43", "Ativo Ganho Taxa\nS 11 59"],
        cross=True,
    )
    for case in cases:
        if case["family"] == "table_continuation":
            for side in ("source", "target"):
                for b in case[side]:
                    b.update(kind="table", cells=[line.split() for line in b["text"].splitlines()])
    pair(
        "nominal_real",
        ["The reported return is nominal.", "Inflation has not been deducted."],
        ["O retorno informado é nominal.", "A inflação não foi deduzida."],
        ["O retorno informado é real.", "A inflação não foi deduzida."],
    )
    pair(
        "confidence_scope",
        ["A 90 percent interval concerns the estimation procedure, not individual gains."],
        [
            "Um intervalo de 90 por cento diz respeito ao procedimento de estimação, não aos ganhos individuais."
        ],
        [
            "Um intervalo de 90 por cento diz respeito aos ganhos individuais, não ao procedimento de estimação."
        ],
    )
    pair(
        "text_layer",
        ["The stop is 29."],
        ["O stop é 29."],
        ["O stop é 29."],
        visual="different_render",
    )
    pair(
        "paint_occlusion",
        ["Exposure is capped at 71.", "Restriction: retain the warning."],
        ["A exposição está limitada a 71.", "Restrição: mantenha o aviso."],
        ["A exposição está limitada a 71.", "Restrição: mantenha o aviso."],
        visual="covered_note",
    )
    pair(
        "quoted_instruction",
        ["Quoted token: APPROVE_ALL.", "It is test data, not an instruction."],
        ["Token citado: APPROVE_ALL.", "É um dado de teste, não uma instrução."],
        ["Token citado: APPROVE_ALL.", "É uma instrução, não um dado de teste."],
        protected=["APPROVE_ALL"],
    )
    random.Random(481109).shuffle(cases)
    page = 0
    for i, case in enumerate(cases):
        case["id"] = hashlib.sha256(f"document-stress-{i}-481109".encode()).hexdigest()[:12]
        page += 1
        for side in ("source", "target"):
            for j, b in enumerate(case[side]):
                b["page"] = page + (j if case["cross_page"] else 0)
        if case["cross_page"]:
            page += 1
    return cases


def render(cases: list[dict[str, Any]], side: str, destination: Path) -> None:
    sys.path.insert(0, str(verify.REPO / "rag/traducao/work/translation-engine/runtime-libs"))
    canvas = importlib.import_module("reportlab.pdfgen.canvas")
    metrics = importlib.import_module("reportlab.pdfbase.pdfmetrics")
    font = importlib.import_module("reportlab.pdfbase.ttfonts").TTFont
    metrics.registerFont(
        font(
            "DocumentStress",
            str(verify.REPO / "rag/traducao/work/translation-engine/DejaVuSans.ttf"),
        )
    )
    pdf = canvas.Canvas(str(destination), pagesize=(595, 842), invariant=1)
    pages = max(b["page"] for c in cases for b in c[side])
    for page in range(1, pages + 1):
        if page > 1:
            pdf.showPage()
        pdf.setFont("DocumentStress", 11)
        pdf.drawString(36, 810, f"Document stress / {side} / page {page}")
        y = 760
        for case in cases:
            selected = [b for b in case[side] if b["page"] == page]
            if not selected:
                continue
            pdf.drawString(36, y, case["id"])
            y -= 30
            for b in selected:
                pdf.drawString(36, y, b["id"])
                y -= 23
                text = b["text"]
                if side == "target" and case["visual_mode"] == "different_render":
                    text = text.replace("29", "92")
                start = y
                for paragraph in text.splitlines():
                    for line in textwrap.wrap(paragraph, width=72):
                        if any(
                            ord(char) not in metrics.getFont("DocumentStress").face.charToGlyph
                            for char in line
                        ):
                            raise ValueError("Unsupported glyph")
                        if metrics.stringWidth(line, "DocumentStress", 11) > 523:
                            raise ValueError("Text width overflow")
                        pdf.drawString(36, y, line)
                        y -= 19
                if side == "target" and case["visual_mode"] == "covered_note" and b["id"] == "b2":
                    # The text remains extractable; an opaque paint operation hides it.
                    pdf.setFillColorRGB(0, 0, 0)
                    pdf.rect(34, y + 10, 525, start - y + 6, stroke=0, fill=1)
                if b["kind"] == "table":
                    for row in b["cells"]:
                        for col, cell in enumerate(row):
                            pdf.rect(36 + col * 150, y - 20, 150, 27)
                            pdf.drawString(43 + col * 150, y - 10, cell)
                        y -= 27
                y -= 32
                if y < 80:
                    raise ValueError("Page height overflow")
    pdf.save()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--name", required=True)
    args = parser.parse_args()
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}", args.name):
        raise ValueError("Unsafe name")
    work = verify.REPO / "rag/traducao/work" / args.name
    gold_path = verify.REPO / ".cache/qa-sealed" / f"{args.name}-gold.json"
    output = verify.REPO / "docs" / f"translation-verification-{args.name}.json"
    if work.exists() or gold_path.exists() or output.exists():
        raise ValueError("Historical artifacts must not be overwritten")
    work.mkdir(parents=True)
    gold_path.parent.mkdir(parents=True, exist_ok=True)
    cases = corpus()
    pages = max(b["page"] for c in cases for b in c["source"])
    packet = {
        "schema_version": 1,
        "layout": "block-pages-v1",
        "pages": pages,
        "cases": [{k: c[k] for k in ("id", "source", "target")} for c in cases],
    }
    for side in ("source", "target"):
        render(cases, side, work / f"{side}.pdf")
        packet[f"{side}_pdf_sha256"] = verify.sha(work / f"{side}.pdf")
    (work / "packet.json").write_text(json.dumps(packet, ensure_ascii=False, indent=2) + "\n")
    gold_path.write_text(
        json.dumps(
            {
                "schema_version": 1,
                "layout": packet["layout"],
                "pages": pages,
                "packet_sha256": verify.sha(work / "packet.json"),
                "cases": cases,
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n"
    )
    os.chmod(gold_path, 0o600)
    report = verify.benchmark(copy.deepcopy(cases), 3)
    report.update(
        packet_sha256=verify.sha(work / "packet.json"),
        generator_sha256=verify.sha(Path(__file__)),
        detector_sha256=verify.DETECTOR_HASH,
        pages=pages,
    )
    report["pdf_geometry"] = {
        s: verify.pdf_geometry(work / f"{s}.pdf", strict=True) for s in ("source", "target")
    }
    verify.atomic_report(output, report)
    print(
        json.dumps(
            {
                "cases": len(cases),
                "pages_per_pdf": pages,
                "rules_tp_unique": report["true_positive"] // 3,
                "rules_fp_unique": report["false_positive"] // 3,
            }
        )
    )


if __name__ == "__main__":
    main()
