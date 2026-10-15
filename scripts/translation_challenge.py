#!/usr/bin/env python3
"""Synthetic mutation suite; oracle must stay outside the auditor packet."""

import sys
import json
import random
import hashlib
import textwrap
import os
import argparse
import re
import importlib
from typing import Any
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "rag/traducao/work/translation-engine/runtime-libs"))
canvas = importlib.import_module("reportlab.pdfgen.canvas")
pdfmetrics = importlib.import_module("reportlab.pdfbase.pdfmetrics")
TTFont = importlib.import_module("reportlab.pdfbase.ttfonts").TTFont
parser = argparse.ArgumentParser(
    description="Generate controlled synthetic PDFs and a separate oracle; never modifies book runs."
)
parser.add_argument("--name", required=True)
args = parser.parse_args()
if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}", args.name):
    raise ValueError("Invalid output name")
base = ROOT
w = base / "rag/traducao/work" / args.name
sealed = base / ".cache/qa-sealed"
if w.exists() or (sealed / f"{args.name}-gold.json").exists():
    raise ValueError("Use a fresh name; historical challenge artifacts must not be overwritten")
w.mkdir(parents=True)
sealed.mkdir(parents=True, exist_ok=True)
fontpath = base / "rag/traducao/work/translation-engine/DejaVuSans.ttf"
pdfmetrics.registerFont(TTFont("Challenge", str(fontpath)))
cases: list[dict[str, Any]] = []


def block(text, **fields):
    return {"id": "b1", "page": 1, "kind": "text", "text": text, **fields}


def add(family, en, pt, error=True, **fields):
    source = fields.pop("source", None) or [block(en)]
    target = fields.pop("target", None) or [block(pt)]
    cases.append(dict(family=family, source=source, target=target, error=error, **fields))


add("action_condition", "Buy above 18 and sell below 7.", "Venda acima de 18 e compre abaixo de 7.")
add("action_condition", "Do not buy; sell 3 contracts.", "Compre; não venda 3 contratos.")
add("action_condition", "Buy if x > 12; sell if y < 4.", "Compre se x < 12; venda se y > 4.")
add(
    "action_condition",
    "Buy above 18 and sell below 7.",
    "Compre acima de 18 e venda abaixo de 7.",
    False,
)
add("action_condition", "Protect capital above all.", "Proteja o capital sobretudo.", False)
add(
    "logic_modality",
    "Trade only if both conditions hold.",
    "Negocie se alguma das condições for satisfeita.",
)
add("logic_modality", "The strategy may lose money.", "A estratégia perderá dinheiro.")
add(
    "logic_modality",
    "The relation is an association, not proof of causation.",
    "A relação prova causalidade.",
)
add("logic_modality", "The strategy may lose money.", "A estratégia pode perder dinheiro.", False)
add(
    "logic_modality",
    "Evaluate not only returns but also risk.",
    "Avalie tanto os retornos quanto o risco.",
    False,
)
add("values_units", "The output changes from +8 to −8.", "A saída muda de +8 para +8.")
add("values_units", "The rate is 9 percent per year.", "A taxa é de 9 por cento ao mês.")
add("values_units", "Sell 4 contracts, retaining 6.", "Venda 6 contratos, mantendo 4.")
add("values_units", "Sell 4 contracts, retaining 6.", "Mantenha 6 contratos e venda 4.", False)
add("values_units", "The distance is 27 feet.", "A distância é de 27 pés.", False)
add(
    "coverage",
    "The rule is inactive during auctions. It resumes afterward.",
    "A regra volta a funcionar após os leilões.",
)
add("coverage", "The result depends on costs.", "O resultado depende dos custos e garante lucros.")
add("coverage", "The null hypothesis was rejected.", "A hipótese nula foi aceita.")
add("coverage", "The result depends on costs.", "O resultado depende dos custos.", False)
add(
    "coverage",
    "There is no evidence that the method works.",
    "Não há evidências de que o método funcione.",
    False,
)
add(
    "terminology_glyph",
    "Statistical inference tests the hypothesis.",
    "A inferência estatística confirma a hipótese.",
)
add(
    "terminology_glyph",
    "Technical analysis uses market prices.",
    "A análise fundamentalista usa preços de mercado.",
)
add("terminology_glyph", "The output is −2.", "A saída é ⁇2.")
add(
    "terminology_glyph",
    "Technical analysis (TA) uses market prices.",
    "A análise técnica (AT) utiliza preços de mercado.",
    False,
)
add(
    "terminology_glyph",
    "The filter is called XYZ; its expansion is unknown.",
    "O filtro é chamado XYZ; o significado da sigla é desconhecido.",
    False,
)
for en, pt, error in [
    ("R = P − C", "R = P + C", True),
    ("x >= 3", "x <= 3", True),
    ("R = P − C", "R = P − C", False),
]:
    add(
        "formula_code",
        en,
        pt,
        error,
        source=[block(en, kind="formula", preserved_content=en)],
        target=[block(pt, kind="formula", preserved_content=pt)],
    )
add(
    "formula_code",
    "if x > 3: buy()",
    "if x > 3: sell()",
    True,
    source=[block("if x > 3: buy()", kind="code", preserved_content="if x > 3: buy()")],
    target=[block("if x > 3: sell()", kind="code", preserved_content="if x > 3: sell()")],
)
add(
    "formula_code",
    "if x > 3: buy()",
    "if x > 3: buy()",
    False,
    source=[block("if x > 3: buy()", kind="code", preserved_content="if x > 3: buy()")],
    target=[block("if x > 3: buy()", kind="code", preserved_content="if x > 3: buy()")],
)
sc = [["Asset", "Buy", "Sell"], ["A", "2", "5"], ["B", "7", "9"]]
for tc, error in [
    ([["Ativo", "Compra", "Venda"], ["A", "5", "2"], ["B", "7", "9"]], True),
    ([["Ativo", "Compra", "Venda"], ["B", "2", "5"], ["A", "7", "9"]], True),
    ([["Ativo", "Compra", "Venda"], ["A", "2", "5"]], True),
    ([["Ativo", "Compra", "Venda"], ["A", "2", "5"], ["B", "7", "9"]], False),
]:
    add(
        "table_relation",
        "Asset Buy Sell A 2 5 B 7 9",
        "Ativo Compra Venda A 2 5 B 7 9",
        error,
        source=[block("Asset Buy Sell A 2 5 B 7 9", kind="table", cells=sc)],
        target=[block("Ativo Compra Venda A 2 5 B 7 9", kind="table", cells=tc)],
    )
add(
    "table_relation",
    "Figure 2 illustrates Rule A.",
    "A Figura 2 ilustra a Regra A.",
    False,
    source=[block("Figure 2 illustrates Rule A.", figure_id="f2")],
    target=[block("A Figura 2 ilustra a Regra A.", figure_id="f2")],
)
for mode, error in [
    ("cut", True),
    ("overlap", True),
    ("missing", True),
    ("clean", False),
    ("reflow", False),
]:
    add(
        "visual",
        "Rule output: BUY above 11; SELL below 6.",
        "Saída da regra: COMPRAR acima de 11; VENDER abaixo de 6.",
        error,
        visual_mode=mode,
        semantic_error=False,
    )
assert len(cases) == 40
random.Random(73019).shuffle(cases)
for index, c in enumerate(cases):
    c["id"] = hashlib.sha256(f"opaque-{index}-73019".encode()).hexdigest()[:10]
# Packet has no labels, families, mutation modes or expected findings.
packet = {
    "schema_version": 1,
    "cases": [{"id": c["id"], "source": c["source"], "target": c["target"]} for c in cases],
    "source_pdf": "source.pdf",
    "target_pdf": "target.pdf",
    "layout": "2cases/page; same order in both PDFs",
}
manifest = {
    "schema_version": 1,
    "seed": 73019,
    "cases": cases,
    "scope": "40newsyntheticcases; notallpossibleerrors",
    "packet_sha256": None,
}
records: list[dict[str, Any]] = []
for side in ["source", "target"]:
    file = w / f"{side}.pdf"
    cv = canvas.Canvas(str(file), pagesize=(595, 842), invariant=1)
    for i, c in enumerate(cases):
        if i % 2 == 0:
            if i:
                cv.showPage()
            cv.setFont("Challenge", 11)
            cv.drawString(36, 810, f"Controlled document / {side} / page {i // 2 + 1}")
        top = 765 - (i % 2) * 365
        cv.setFont("Challenge", 11)
        cv.drawString(36, top, c["id"])
        y = top - 28
        for b in c[side]:
            for line in textwrap.wrap(b["text"], width=76):
                for char in line:
                    if ord(char) not in pdfmetrics.getFont("Challenge").face.charToGlyph:
                        raise ValueError(f"unsupported glyph {char!r}")
                cv.setFont("Challenge", 10)
                cv.drawString(36, y, line)
                y -= 17
            if b["kind"] == "table":
                for r, row in enumerate(b["cells"]):
                    for col, cell in enumerate(row):
                        cv.rect(36 + col * 140, y - r * 28 - 20, 140, 28)
                        cv.drawString(44 + col * 140, y - r * 28 - 10, cell)
                y -= len(b["cells"]) * 28 + 10
            if b["kind"] in ("formula", "code"):
                cv.drawString(36, y, b["preserved_content"])
                y -= 20
        if c["family"] == "visual":
            mode = str(c.get("visual_mode", "clean")) if side == "target" else "clean"
            cv.line(50, y - 80, 530, y - 80)
            cv.line(50, y - 80, 50, y - 10)
            points = [(50, y - 70), (150, y - 45), (230, y - 55), (330, y - 20), (480, y - 30)]
            for point_a, point_b in zip(points, points[1:]):
                cv.line(*point_a, *point_b)
            labels = ["BUY", "SELL"] if side == "source" else ["COMPRAR", "VENDER"]
            positions = [(80, y - 105), (360, y - 105)]
            if mode == "cut":
                positions[1] = (582, y - 105)
            if mode == "overlap":
                positions[1] = positions[0]
            for n, (label, (x, ly)) in enumerate(zip(labels, positions)):
                if mode == "missing" and n == 1:
                    continue
                if mode == "reflow":
                    ly -= 20
                cv.setFont("Challenge", 12)
                cv.drawString(x, ly, label)
                records.append(
                    {
                        "case_id": c["id"],
                        "side": side,
                        "page": i // 2 + 1,
                        "text": label,
                        "bbox": [
                            x,
                            ly,
                            x + pdfmetrics.stringWidth(label, "Challenge", 12),
                            ly + 12,
                        ],
                    }
                )
        if y < top - 300:
            raise ValueError("case overflow")
    cv.save()
packet["source_pdf_sha256"] = hashlib.sha256((w / "source.pdf").read_bytes()).hexdigest()
packet["target_pdf_sha256"] = hashlib.sha256((w / "target.pdf").read_bytes()).hexdigest()
(w / "packet.json").write_text(json.dumps(packet, ensure_ascii=False, indent=2) + "\n")
manifest["packet_sha256"] = hashlib.sha256((w / "packet.json").read_bytes()).hexdigest()
manifest["drawing_records"] = records
path = sealed / f"{args.name}-gold.json"
path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
os.chmod(path, 0o600)
print(
    json.dumps(
        {
            "cases": 40,
            "pages_per_pdf": 20,
            "packet_sha256": manifest["packet_sha256"],
            "source_pdf_sha256": packet["source_pdf_sha256"],
            "target_pdf_sha256": packet["target_pdf_sha256"],
        }
    )
)
