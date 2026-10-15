#!/usr/bin/env python3
"""Build a new paired stress corpus; reserved cases are generated but not scored."""

import argparse
import hashlib
import importlib
import json
import os
from pathlib import Path
import random
import re
import sys
import textwrap
import time
from typing import Any

import translation_verify as verify

ROOT = Path(__file__).resolve().parents[1]


def load_checks() -> list[dict[str, Any]]:
    """Exercise deterministic integrity under growing workloads, not LLM context."""
    rows = []
    for size in (32, 256, 2048):
        source = [
            {"id": f"b{i}", "page": i // 16 + 1, "kind": "text", "text": f"The value is {i + 101}."}
            for i in range(size)
        ]
        target = [dict(b, text=f"O valor é {i + 101}.") for i, b in enumerate(source)]
        variants = {
            "clean": target,
            "omitted": target[:-1],
            "reordered": list(reversed(target)),
            "changed_value": target[:-1] + [dict(target[-1], text="O valor é 999999.")],
            "duplicate_id": target + [dict(target[-1])],
        }
        for name, candidate in variants.items():
            start = time.perf_counter()
            try:
                result = verify.scan(source, candidate)
                rules = {f["rule"] for f in result["findings"]}
                success = {
                    "clean": not rules,
                    "omitted": "missing_block" in rules,
                    "reordered": "block_order" in rules,
                    "changed_value": "numbers" in rules,
                    "duplicate_id": False,
                }[name]
                outcome = sorted(rules)
            except ValueError:
                if name != "duplicate_id":
                    raise
                success, outcome = True, ["rejected_duplicate"]
            rows.append(
                {
                    "blocks": size,
                    "mutation": name,
                    "passed": success,
                    "observed": outcome,
                    "seconds": time.perf_counter() - start,
                }
            )
    return rows


def corpus() -> list[dict[str, Any]]:
    pairs = {
        "quantifiers": [
            (
                "Every accepted signal satisfies both tests.",
                "Todo sinal aceito satisfaz ambos os testes.",
                "Algum sinal aceito satisfaz ambos os testes.",
            ),
            (
                "At most 13 positions remain open.",
                "Permanecem abertas no máximo 13 posições.",
                "Permanecem abertas no mínimo 13 posições.",
            ),
        ],
        "exceptions": [
            (
                "Buy unless the market is closed.",
                "Compre, a menos que o mercado esteja fechado.",
                "Compre somente quando o mercado estiver fechado.",
            ),
            (
                "Do not sell except during liquidation.",
                "Não venda, exceto durante a liquidação.",
                "Não venda durante a liquidação.",
            ),
        ],
        "scope": [
            (
                "It is not true that all models fail.",
                "Não é verdade que todos os modelos falham.",
                "É verdade que nenhum modelo falha.",
            ),
            (
                "Only the first test excludes fees.",
                "Somente o primeiro teste exclui as taxas.",
                "O primeiro teste exclui somente as taxas.",
            ),
        ],
        "causality": [
            (
                "The pattern predicts returns but does not cause them.",
                "O padrão prevê os retornos, mas não os causa.",
                "O padrão causa os retornos que prevê.",
            ),
            (
                "No causal conclusion follows from this correlation.",
                "Esta correlação não permite concluir causalidade.",
                "Esta correlação permite concluir causalidade.",
            ),
        ],
        "temporal": [
            (
                "Use only prices available before the decision.",
                "Use somente preços disponíveis antes da decisão.",
                "Use somente preços disponíveis depois da decisão.",
            ),
            (
                "The signal remains inactive until the next close.",
                "O sinal permanece inativo até o próximo fechamento.",
                "O sinal permanece ativo até o próximo fechamento.",
            ),
        ],
        "units": [
            (
                "The fee is 17 basis points per trade.",
                "A taxa é de 17 pontos-base por operação.",
                "A taxa é de 17 pontos percentuais por operação.",
            ),
            (
                "Measure elapsed time in trading days, not calendar days.",
                "Meça o tempo decorrido em dias de negociação, não em dias corridos.",
                "Meça o tempo decorrido em dias corridos, não em dias de negociação.",
            ),
        ],
        "idioms": [
            (
                "Above all, do not ignore transaction costs.",
                "Sobretudo, não ignore os custos de transação.",
                "Sobretudo, ignore os custos de transação.",
            ),
            (
                "Not only the mean but also the variance matters.",
                "Tanto a média quanto a variância importam.",
                "Apenas a média importa; a variância é irrelevante.",
            ),
        ],
        "references": [
            (
                "Note 8 limits Rule C, not Rule D.",
                "A Nota 8 limita a Regra C, não a Regra D.",
                "A Nota 8 limita a Regra D, não a Regra C.",
            ),
            (
                "Figure 7 shows losses; Figure 9 shows costs.",
                "A Figura 7 mostra perdas; a Figura 9 mostra custos.",
                "A Figura 7 mostra custos; a Figura 9 mostra perdas.",
            ),
        ],
        "code_identity": [
            ("if x <= 14: hold()", "if x <= 14: hold()", "if x < 14: hold()"),
            ("sell_limit = 23", "sell_limit = 23", "buy_limit = 23"),
        ],
        "unicode_formula": [
            ("r₁ = p₁ − c₁", "r₁ = p₁ − c₁", "r₁ = p₁ + c₁"),
            ("σ² = E[(X − μ)²]", "σ² = E[(X − μ)²]", "σ² = E[(X − μ)]"),
        ],
        "table_roles": [
            (
                "Asset Entry Exit M 31 47 N 53 61",
                "Ativo Entrada Saída M 31 47 N 53 61",
                "Ativo Saída Entrada M 31 47 N 53 61",
            ),
            (
                "Asset Fee Return M 2 11 N 3 19",
                "Ativo Taxa Retorno M 2 11 N 3 19",
                "Ativo Taxa Retorno N 2 11 M 3 19",
            ),
        ],
        "visual": [
            (
                "Left: ENTRY. Right: EXIT.",
                "Esquerda: ENTRADA. Direita: SAÍDA.",
                "Esquerda: ENTRADA. Direita: SAÍDA.",
            ),
            (
                "Annotation: risk remains.",
                "Anotação: o risco permanece.",
                "Anotação: o risco permanece.",
            ),
        ],
    }
    cases = []
    for family_index, (family, entries) in enumerate(pairs.items()):
        for pair_index, (source, good, bad) in enumerate(entries):
            for error, target in ((False, good), (True, bad)):

                def block(text: str) -> dict[str, Any]:
                    result: dict[str, Any] = {"id": "b1", "page": 1, "kind": "text", "text": text}
                    if family in ("code_identity", "unicode_formula"):
                        result.update(
                            kind="code" if family == "code_identity" else "formula",
                            preserved_content=text,
                        )
                    return result

                case: dict[str, Any] = {
                    "family": family,
                    "source": [block(source)],
                    "target": [block(target)],
                    "error": error,
                }
                if family == "table_roles":
                    for side in ("source", "target"):
                        words = case[side][0]["text"].split()
                        case[side][0].update(
                            kind="table", cells=[words[:3], words[3:6], words[6:9]]
                        )
                # Keep paired controls together: never expose the same source
                # in development and reserve its mutated counterpart.
                case["split"] = (
                    "reserved" if pair_index == 1 and family_index % 2 == 0 else "development"
                )
                case["visual_mode"] = (
                    ("swapped" if pair_index == 0 else "tiny") if error else "reflow"
                )
                cases.append(case)
    random.Random(91173).shuffle(cases)
    for i, case in enumerate(cases):
        case["id"] = hashlib.sha256(f"stress-v2-{i}-91173".encode()).hexdigest()[:12]
    return cases


def render(cases: list[dict[str, Any]], side: str, destination: Path) -> None:
    sys.path.insert(0, str(ROOT / "rag/traducao/work/translation-engine/runtime-libs"))
    canvas = importlib.import_module("reportlab.pdfgen.canvas")
    metrics = importlib.import_module("reportlab.pdfbase.pdfmetrics")
    font = importlib.import_module("reportlab.pdfbase.ttfonts").TTFont
    metrics.registerFont(
        font("Stress", str(ROOT / "rag/traducao/work/translation-engine/DejaVuSans.ttf"))
    )
    pdf = canvas.Canvas(str(destination), pagesize=(595, 842), invariant=1)
    for index, case in enumerate(cases):
        if index % 2 == 0:
            if index:
                pdf.showPage()
            pdf.setFont("Stress", 11)
            pdf.drawString(36, 810, f"Synthetic stress / {side} / {index // 2 + 1}")
        top = 765 - (index % 2) * 365
        pdf.setFont("Stress", 11)
        pdf.drawString(36, top, case["id"])
        y = top - 30
        for block in case[side]:
            for line in textwrap.wrap(block["text"], width=72):
                if any(
                    ord(char) not in metrics.getFont("Stress").face.charToGlyph for char in line
                ):
                    raise ValueError("Unsupported glyph")
                if metrics.stringWidth(line, "Stress", 11) > 523:
                    raise ValueError("Text overflows page")
                pdf.drawString(36, y, line)
                y -= 19
            if block["kind"] == "table":
                for row in block["cells"]:
                    for col, cell in enumerate(row):
                        pdf.rect(36 + col * 150, y - 20, 150, 27)
                        pdf.drawString(42 + col * 150, y - 10, cell)
                    y -= 27
        if case["family"] == "visual":
            labels = ["ENTRY", "EXIT"] if side == "source" else ["ENTRADA", "SAÍDA"]
            mode = case["visual_mode"] if side == "target" else "clean"
            if mode == "swapped":
                labels.reverse()
            offset = 20 if mode == "reflow" else 0
            pdf.line(60, y - 60, 510, y - 60)
            for x, label in zip((80, 350), labels):
                pdf.drawString(x, y - 85 - offset, label)
            pdf.setFont("Stress", 5 if mode == "tiny" else 11)
            pdf.drawString(
                80, y - 120 - offset, "risk remains" if side == "source" else "o risco permanece"
            )
            pdf.setFont("Stress", 11)
        if y < top - 200:
            raise ValueError("Case exceeds reserved page region")
    pdf.save()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--name", required=True)
    args = parser.parse_args()
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}", args.name):
        raise ValueError("Unsafe name")
    root = ROOT / "rag/traducao/work" / args.name
    sealed = ROOT / ".cache/qa-sealed"
    report_path = ROOT / "docs" / f"translation-verification-{args.name}.json"
    if (
        root.exists()
        or report_path.exists()
        or any(
            (sealed / f"{args.name}-{split}-gold.json").exists()
            for split in ("development", "reserved")
        )
    ):
        raise ValueError("Historical artifacts must not be overwritten")
    root.mkdir(parents=True)
    sealed.mkdir(parents=True, exist_ok=True)
    for split in ("development", "reserved"):
        cases = [case for case in corpus() if case["split"] == split]
        work = root / split
        work.mkdir()
        for side in ("source", "target"):
            render(cases, side, work / f"{side}.pdf")
        packet = {
            "schema_version": 1,
            "cases": [{k: c[k] for k in ("id", "source", "target")} for c in cases],
            "layout": "2cases/page; same order",
            **{f"{s}_pdf_sha256": verify.sha(work / f"{s}.pdf") for s in ("source", "target")},
        }
        (work / "packet.json").write_text(json.dumps(packet, ensure_ascii=False, indent=2) + "\n")
        gold = {
            "schema_version": 1,
            "cases": cases,
            "packet_sha256": verify.sha(work / "packet.json"),
        }
        path = sealed / f"{args.name}-{split}-gold.json"
        path.write_text(json.dumps(gold, ensure_ascii=False, indent=2) + "\n")
        os.chmod(path, 0o600)
        if split == "development":
            report = verify.benchmark(cases, 3)
            report.update(
                packet_sha256=gold["packet_sha256"],
                detector_sha256=verify.DETECTOR_HASH,
                generator_sha256=verify.sha(Path(__file__)),
            )
            report["pdf_geometry"] = {
                s: verify.pdf_geometry(work / f"{s}.pdf", strict=True) for s in ("source", "target")
            }
            report["load_checks"] = load_checks()
            verify.atomic_report(report_path, report)
            print(
                json.dumps(
                    {
                        k: report[k]
                        for k in (
                            "cases",
                            "true_positive",
                            "false_negative",
                            "false_positive",
                            "true_negative",
                        )
                    }
                )
            )
        else:
            print(
                "12 reserved cases (6 families) generated; not scored, not independent human gold"
            )


if __name__ == "__main__":
    main()
