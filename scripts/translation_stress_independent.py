#!/usr/bin/env python3
"""Independent post-freeze synthetic identity evaluation; no adaptive correction.

Historical run uses fixed v1 paths and refuses overwrites. A fresh evaluation
requires a new version/ID and an independently frozen implementation; this script
does not regenerate unseen cases by renaming an already consumed evaluation.
The metadata control shifts xref offsets; Poppler repair is allowed in the static
identity scope. It is not a claim that the modified PDF is strictly well formed.
"""

from __future__ import annotations
import copy
import hashlib
import io
import importlib
import json
import secrets
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import translation_artifact_gate as gate
import translation_stress_loop as loop

Canvas = importlib.import_module("reportlab.pdfgen.canvas").Canvas
pdfmetrics = importlib.import_module("reportlab.pdfbase.pdfmetrics")
TTFont = importlib.import_module("reportlab.pdfbase.ttfonts").TTFont

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "rag/traducao/work/stress-98-independent-v1"
OUT = ROOT / "docs/translation-verification-stress-98-independent-v1.json"
FREEZE = ROOT / "docs/translation-verification-stress-98-freeze.json"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def enc(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True).encode()


def sha(x):
    return hashlib.sha256(x).hexdigest()


def make_pdf(pages, offsets=None, mode="", compression=0):
    if "IndependentDejaVu" not in pdfmetrics.getRegisteredFontNames():
        pdfmetrics.registerFont(TTFont("IndependentDejaVu", FONT))
    buf = io.BytesIO()
    c = Canvas(buf, pagesize=(340, 230), invariant=1, pageCompression=compression)
    c.setTitle("Independent synthetic fixture")
    for n, lines in enumerate(pages):
        x = 24 if not offsets else offsets[n]
        c.setFont("IndependentDejaVu", 9)
        for j, line in enumerate(lines):
            assert pdfmetrics.stringWidth(line, "IndependentDejaVu", 9) < 290, line
            y = 195 - j * 25
            if mode == "invisible" and n == 0 and j == 1:
                text = c.beginText(x, y)
                text.setFont("IndependentDejaVu", 9)
                text.setTextRenderMode(3)
                text.textOut(line)
                c.drawText(text)
            else:
                c.drawString(x, y, line)
        if n == 0 and mode == "covered":
            c.setFillColorRGB(1, 1, 1)
            c.rect(20, 161, 300, 20, fill=1, stroke=0)
        if n == 1 and mode == "paint":
            c.setFillColorRGB(0, 0, 0)
            c.rect(310, 15, 2, 2, fill=1, stroke=0)
        c.showPage()
    c.save()
    return buf.getvalue()


def contract_for(source, refs):
    runtime = gate.runtime()
    src = gate.snapshot_pdf(source, runtime)
    snapshots = {k: gate.snapshot_pdf(v, runtime) for k, v in refs.items()}
    requirements = []
    for n in range(2):
        for kind, key in [("exact_page_text", "text"), ("exact_page_raster", "raster_sha256")]:
            requirements.append(
                {
                    "id": f"{kind}-{n + 1}",
                    "kind": kind,
                    "page": n + 1,
                    "source_page": n + 1,
                    "source_quote": src[n]["text"],
                    "expected": {k: v[n][key] for k, v in snapshots.items()},
                }
            )
    return {
        "schema": gate.PROFILE_SCHEMA,
        "source_sha256": sha(source),
        "target_pages": 2,
        "runtime": runtime,
        "profiles": list(refs),
        "requirements": requirements,
    }


def build():
    WORK.mkdir(parents=True, exist_ok=False)
    seed = secrets.token_hex(24)
    (WORK / "generation-seed.json").write_bytes(
        enc(
            {
                "seed": seed,
                "note": "Generated after code freeze; evaluator-author known synthetic labels.",
            }
        )
    )
    cases = []
    artifacts = []
    for g in range(20):
        # New source identities and parameters, not development templates.
        tag = sha(f"{seed}/{g}".encode())[:9]
        a = 101 + g * 13
        b = 401 + g * 17
        src = [
            [
                f"Independent ledger {tag}.",
                f"Reserve: {a} EUR; retain the notice.",
                "Latin A and Greek Α remain distinct.",
            ],
            [
                f"Instrument Z{g}: charge {b}; credit {a}.",
                "Freeze notice applies during suspension.",
            ],
        ]
        tgt = [
            [
                f"Livro independente {tag}.",
                f"Reserva: {a} EUR; mantenha o aviso.",
                "A latino e Α grego permanecem distintos.",
            ],
            [f"Instrumento Z{g}: custo {b}; crédito {a}.", "Aviso de bloqueio vale na suspensão."],
        ]
        source = make_pdf(src)
        base = make_pdf(tgt)
        alt = make_pdf(tgt, [37, 37])
        refs = {"base": base, "indented": alt}
        con = contract_for(source, refs)
        cb = enc(con)
        trust = sha(cb)
        folder = WORK / f"group-{g:02}-{tag}"
        folder.mkdir()
        (folder / "reference-base.pdf").write_bytes(base)
        (folder / "reference-indented.pdf").write_bytes(alt)

        def add(name, cat, target=base, contract=cb, source_bytes=source, trusted=trust):
            cid = f"g{g:02}-{name}"
            d = folder / name
            d.mkdir()
            for filename, data in [
                ("source.pdf", source_bytes),
                ("target.pdf", target),
                ("contract.json", contract),
            ]:
                f = d / filename
                f.write_bytes(data)
                artifacts.append({"path": str(f.relative_to(WORK)), "sha256": sha(data)})
            cases.append(
                {
                    "id": cid,
                    "group": tag,
                    "family": name,
                    "category": cat,
                    "directory": str(d),
                    "trusted_digest": trusted,
                    "expected": "CONSTRAINTS_PASSED" if cat == "valid" else "BLOCKED",
                }
            )

        add("reference-base", "valid")
        add("preauthorized-indent", "valid", alt)
        add("compressed-streams", "valid", make_pdf(tgt, compression=1))
        add(
            "producer-metadata",
            "valid",
            base.replace(b"%PDF-1.3", b"%PDF-1.3\n% independent comment", 1),
        )
        # Entirely authorized alternate rendering with different serialization.
        add("compressed-indent", "valid", make_pdf(tgt, [37, 37], compression=1))
        changed = copy.deepcopy(tgt)
        changed[0][1] = f"Reserva: {a + 1} EUR; mantenha o aviso."
        add("reserve-value", "defect", make_pdf(changed))
        changed = copy.deepcopy(tgt)
        changed[0][2] = "A latino e A grego permanecem distintos."
        add("homoglyph-identity", "defect", make_pdf(changed))
        changed = copy.deepcopy(tgt)
        changed[1][0] = f"Instrumento Z{g}: crédito {b}; custo {a}."
        add("roles-swapped", "defect", make_pdf(changed))
        changed = copy.deepcopy(tgt)
        changed[1][1] = "Aviso de bloqueio não vale na suspensão."
        add("scope-negation", "defect", make_pdf(changed))
        add("white-cover", "defect", make_pdf(tgt, mode="covered"))
        add("invisible-notice", "defect", make_pdf(tgt, mode="invisible"))
        add("extra-paint", "defect", make_pdf(tgt, mode="paint"))
        add("global-profile-hybrid", "defect", make_pdf(tgt, [24, 37]))
        add("wrong-trusted-digest", "integrity", trusted="0" * 64)
        c = copy.deepcopy(con)
        c["requirements"].pop()
        add("missing-raster-obligation", "integrity", contract=enc(c))
        c = copy.deepcopy(con)
        c["requirements"].append(
            {
                "id": "semantic-unproven",
                "kind": "semantic_equivalence",
                "page": 2,
                "source_page": 2,
                "source_quote": src[1][1],
                "expected": None,
            }
        )
        add("mandatory-semantic-unproven", "integrity", contract=enc(c), trusted=sha(enc(c)))
    manifest = {
        "schema_version": 1,
        "freeze_sha256": sha(FREEZE.read_bytes()),
        "protocol_sha256": sha((ROOT / "docs/STRESS-META-98-PROTOCOLO.json").read_bytes()),
        "evaluator_sha256": sha(Path(__file__).read_bytes()),
        "seed_sha256": sha((WORK / "generation-seed.json").read_bytes()),
        "font_sha256": sha(Path(FONT).read_bytes()),
        "cases": cases,
        "artifacts": artifacts,
    }
    (WORK / "manifest.json").write_bytes(enc(manifest))
    return manifest


def worker(case):
    d = Path(case["directory"])
    cb = (d / "contract.json").read_bytes()
    source = (d / "source.pdf").read_bytes()
    target = (d / "target.pdf").read_bytes()
    reports = [gate.evaluate(cb, case["trusted_digest"], source, target) for _ in range(2)]
    for n, r in enumerate(reports):
        gate.publish_report(d / f"report-{n + 1}.json", r)
    return {k: case[k] for k in ["id", "group", "family", "category", "expected"]} | {
        "status": reports[0]["status"],
        "matched": reports[0]["status"] == case["expected"],
        "reproducible": reports[0] == reports[1],
        "report_sha256": [sha(enc(r)) for r in reports],
        "reports": [str((d / f"report-{n + 1}.json").relative_to(WORK)) for n in range(2)],
    }


def main():
    start = sha(Path(gate.__file__).read_bytes())
    # Parent supplied freeze hash; require actual implementation exactly matches it.
    assert start == "8641cc114256f160379b20b24e6277daaa367118d624b6d004c57227704df758", start
    manifest = build()
    with ProcessPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(worker, manifest["cases"]))
    end = sha(Path(gate.__file__).read_bytes())
    m = loop.metrics(results)
    report = {
        "schema_version": 1,
        "evaluation": "independent-post-freeze-v1",
        "approval": False,
        "production_approval": False,
        "gate_sha256_start": start,
        "gate_sha256_end": end,
        "code_unchanged": start == end,
        "manifest_sha256": sha((WORK / "manifest.json").read_bytes()),
        "cases": len(results),
        "executions": len(results) * 2,
        "metrics": m,
        "criterion_passed": m["target_met"] and start == end,
        "limitations": [
            "Independently authored by existing auditor after coordinator freeze; synthetic labels known to evaluator author, not human gold or a blind translation benchmark.",
            "20 correlated source groups; repeated parameterized families are not independent population samples. Wilson iid intervals descriptive only.",
            "Identity under preauthorized static Poppler profiles only; no general semantic fidelity, PDF safety or production maturity claim.",
            "No old reserved/gold/development corpus opened. No adaptive correction or relabeling after evaluation.",
        ],
        "results": results,
    }
    gate.publish_report(OUT, report)
    print(
        json.dumps(
            {"cases": len(results), "criterion_passed": report["criterion_passed"], "metrics": m}
        )
    )
    return 0 if report["criterion_passed"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
