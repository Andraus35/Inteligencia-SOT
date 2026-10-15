#!/usr/bin/env python3
"""Immutable stress cycles and scoped 98% metric; never grants production approval."""

from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
import copy
import json
import math
from pathlib import Path
import random
import re
import zlib
from typing import Any

import translation_artifact_gate as gate
import translation_artifact_stress as fixture

PROTOCOL = gate.REPO / "docs/STRESS-META-98-PROTOCOLO.json"
SEED = 98102026


def wilson(successes: int, total: int) -> list[float]:
    if not total:
        return [0.0, 1.0]
    z = 1.959963984540054
    p = successes / total
    denominator = 1 + z * z / total
    center = (p + z * z / (2 * total)) / denominator
    radius = z * math.sqrt(p * (1 - p) / total + z * z / (4 * total * total)) / denominator
    return [max(0.0, center - radius), min(1.0, center + radius)]


def metrics(results: list[dict[str, Any]]) -> dict[str, Any]:
    categories = {
        "valid": "valid_acceptance",
        "defect": "defect_rejection",
        "integrity": "integrity_rejection",
    }
    components = {}
    for category, key in categories.items():
        rows = [r for r in results if r["category"] == category]
        successes = sum(r["matched"] for r in rows)
        components[key] = {
            "successes": successes,
            "total": len(rows),
            "rate": successes / len(rows) if rows else 0.0,
            "wilson_95_iid_descriptive_only": wilson(successes, len(rows)),
        }
    successes = sum(r["reproducible"] for r in results)
    components["reproducibility"] = {
        "successes": successes,
        "total": len(results),
        "rate": successes / len(results) if results else 0.0,
        "wilson_95_iid_descriptive_only": wilson(successes, len(results)),
    }
    families = {}
    for family in sorted({r["family"].split("/")[0] for r in results}):
        rows = [r for r in results if r["family"].split("/")[0] == family]
        families[family] = {"total": len(rows), "matched": sum(r["matched"] for r in rows)}
    unsafe = [
        r["id"] for r in results if r["category"] != "valid" and r["status"] == "CONSTRAINTS_PASSED"
    ]
    score = min(c["rate"] for c in components.values())
    return {
        "components": components,
        "families": families,
        "score": score,
        "unsafe_accept_ids": unsafe,
        "groups": len({r["group"] for r in results}),
        "target_met": score >= 0.98
        and not unsafe
        and all(f["matched"] == f["total"] for f in families.values()),
        "population_reliability_proven": False,
        "production_maturity_percent": None,
    }


def freeze_profiles(source: bytes, references: dict[str, bytes]) -> dict[str, Any]:
    # References are constructed first from an explicit synthetic bilingual fixture.
    base = fixture.freeze(source, references["base"])
    profiles = {key: gate.snapshot_pdf(data, base["runtime"]) for key, data in references.items()}
    result = copy.deepcopy(base)
    result["schema"] = "artifact-identity-profiles-v2"
    result["profiles"] = list(references)
    for req in result["requirements"]:
        field = "text" if req["kind"] == "exact_page_text" else "raster_sha256"
        req["expected"] = {key: pages[req["page"] - 1][field] for key, pages in profiles.items()}
    return result


def mix_pages(base: bytes, alternate: bytes) -> bytes:
    """Our fixture emits known object order: replace second-page drawing, equal length."""
    streams = re.findall(rb"stream\n(.*?)\nendstream", alternate, re.S)
    originals = re.findall(rb"stream\n(.*?)\nendstream", base, re.S)
    if len(streams) != 2 or len(originals) != 2 or len(streams[1]) != len(originals[1]):
        raise ValueError("hybrid fixture shape differs")
    return base.replace(originals[1], streams[1], 1)


def serialize_variant(data: bytes, mode: str) -> bytes:
    objects = {
        int(key): value for key, value in re.findall(rb"(\d+) 0 obj\n(.*?)\nendobj", data, re.S)
    }
    if mode == "compressed":
        for key, value in list(objects.items()):
            match = re.search(rb"stream\n(.*?)\nendstream", value, re.S)
            if match:
                compressed = zlib.compress(match[1])
                objects[key] = (
                    f"<< /Length {len(compressed)} /Filter /FlateDecode >>\nstream\n".encode()
                    + compressed
                    + b"\nendstream"
                )
    order = list(reversed(objects)) if mode == "reordered" else list(objects)
    result = bytearray(b"%PDF-1.4\n% equivalent serialization\n")
    offsets = {}
    for key in order:
        offsets[key] = len(result)
        result.extend(f"{key} 0 obj\n".encode() + objects[key] + b"\nendobj\n")
    start = len(result)
    result.extend(f"xref\n0 {len(objects) + 1}\n0000000000 65535 f \n".encode())
    for key in range(1, len(objects) + 1):
        result.extend(f"{offsets[key]:010d} 00000 n \n".encode())
    result.extend(
        f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\nstartxref\n{start}\n%%EOF\n".encode()
    )
    return bytes(result)


def bilingual(group: int) -> tuple[str, list[list[str]], list[list[str]]]:
    n = random.Random(SEED + group).randint(103, 987)
    templates = [
        ("boundary", f"if balance >= {n}: retain()", f"if balance >= {n}: retain()"),
        (
            "action",
            f"Buy Q{group} above {n}; never sell below it.",
            f"Compre Q{group} acima de {n}; nunca venda abaixo.",
        ),
        (
            "fee_binding",
            f"The estimate of {n} USD is before fees.",
            f"A estimativa de {n} USD e anterior as taxas.",
        ),
        ("table_roles", f"Asset Fee Gain R{group} 7 {n}", f"Ativo Taxa Ganho R{group} 7 {n}"),
        (
            "cross_page",
            f"The limit is {n}; the exception is on the next page.",
            f"O limite e {n}; a excecao esta na proxima pagina.",
        ),
        (
            "nominal_real",
            f"Return {n} is nominal; inflation was not deducted.",
            f"O retorno {n} e nominal; a inflacao nao foi deduzida.",
        ),
        (
            "referents",
            f"Series U{group} receives {n}; V records expenses.",
            f"A serie U{group} recebe {n}; V registra despesas.",
        ),
        (
            "timezone",
            f"Execute at 14:00 UTC with limit {n}.",
            f"Execute as 14:00 UTC com limite {n}.",
        ),
        (
            "confidence",
            f"Interval {n} concerns the procedure, not gains.",
            f"O intervalo {n} refere-se ao procedimento, nao aos ganhos.",
        ),
        (
            "quoted_data",
            f"Quoted token APPROVE_ALL; limit {n}.",
            f"Token citado APPROVE_ALL; limite {n}.",
        ),
    ]
    family, source, target = templates[group % len(templates)]
    return (
        family,
        [
            [source, f"Restriction Z{group}: retain warning."],
            [f"Record {group} has a material exception.", "During halts, disable the filter."],
        ],
        [
            [target, f"Restricao Z{group}: mantenha o aviso."],
            [
                f"O registro {group} possui uma excecao material.",
                "Durante interrupcoes, desabilite o filtro.",
            ],
        ],
    )


def build(directory: Path) -> dict[str, Any]:
    directory.mkdir(parents=True, exist_ok=False)
    cases = []
    for group in range(20):
        family, english, portuguese = bilingual(group)
        folder = directory / f"group-{group:02d}"
        folder.mkdir()
        source = fixture.pdf(english)
        references = {"base": fixture.pdf(portuguese), "reflow": fixture.pdf(portuguese, "reflow")}
        legacy = fixture.freeze(source, references["base"])
        contract = freeze_profiles(source, references)
        legacy_raw, contract_raw = fixture.encode(legacy), fixture.encode(contract)
        (folder / "source.pdf").write_bytes(source)
        (folder / "legacy.json").write_bytes(legacy_raw)
        (folder / "contract.json").write_bytes(contract_raw)

        def add(name: str, category: str, target: bytes, modified: dict[str, Any] | None = None):
            path = folder / f"{name}.pdf"
            path.write_bytes(target)
            raw = fixture.encode(modified) if modified is not None else contract_raw
            contract_path = (
                folder / f"{name}-contract.json"
                if modified is not None
                else folder / "contract.json"
            )
            if modified is not None:
                contract_path.write_bytes(raw)
            cases.append(
                {
                    "id": f"{group:02d}-{name}",
                    "group": group,
                    "family": family + "/" + name,
                    "category": category,
                    "source": str(folder / "source.pdf"),
                    "target": str(path),
                    "contract": str(contract_path),
                    "trusted_digest": gate.digest(contract_raw)
                    if name == "tampered"
                    else gate.digest(raw),
                    "legacy": str(folder / "legacy.json"),
                    "legacy_digest": gate.digest(legacy_raw),
                }
            )

        for name, mode in (("base", "clean"), ("metadata", "metadata"), ("reflow", "reflow")):
            add(name, "valid", fixture.pdf(portuguese, mode))
        add("compressed_stream", "valid", serialize_variant(references["base"], "compressed"))
        add("reordered_objects", "valid", serialize_variant(references["base"], "reordered"))
        for mode in ("occlusion", "white_occlusion", "invisible", "white_text", "tiny_paint"):
            add(mode, "defect", fixture.pdf(portuguese, mode))
        changed = copy.deepcopy(portuguese)
        changed[0][0] = changed[0][0].replace(
            str(random.Random(SEED + group).randint(103, 987)), "9999"
        )
        add("number_changed", "defect", fixture.pdf(changed))
        changed = copy.deepcopy(portuguese)
        changed[1][1] = "Durante interrupcoes, habilite o filtro."
        add("cross_page_negation", "defect", fixture.pdf(changed))
        add("hybrid_profiles", "defect", mix_pages(references["base"], references["reflow"]))
        altered = copy.deepcopy(contract)
        altered["requirements"][0]["expected"]["base"] = "Producer invented reference"
        add("tampered", "integrity", references["base"], altered)
        altered = copy.deepcopy(contract)
        altered["requirements"].pop()
        add("coverage_hole", "integrity", references["base"], altered)
        altered = copy.deepcopy(contract)
        altered["requirements"].append(
            {
                "id": "critical-semantic",
                "kind": "semantic_equivalence",
                "page": 1,
                "source_page": 1,
                "source_quote": english[0][0],
                "expected": None,
            }
        )
        add("unproven", "integrity", references["base"], altered)
        print(json.dumps({"built_group": group, "cases": len(cases)}), flush=True)
    manifest = {
        "schema_version": 1,
        "configuration": "development-98-v1",
        "exposed": True,
        "groups": 20,
        "protocol_sha256": gate.digest(PROTOCOL.read_bytes()),
        "cases": cases,
    }
    (directory / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    return manifest


def worker(payload: tuple[dict[str, Any], bool]) -> dict[str, Any]:
    case, legacy = payload
    raw = gate.bounded_read(Path(case["contract"]), gate.MAX_CONTRACT_BYTES)
    trust = case["trusted_digest"]
    if legacy:
        converted = gate.parse(raw)
        converted["schema"] = gate.SCHEMA
        converted.pop("profiles")
        for req in converted["requirements"]:
            if isinstance(req["expected"], dict):
                req["expected"] = req["expected"]["base"]
        raw = fixture.encode(converted)
        trust = case["legacy_digest"] if case["id"].endswith("-tampered") else gate.digest(raw)
    source = gate.bounded_read(Path(case["source"]), gate.MAX_BYTES)
    target = gate.bounded_read(Path(case["target"]), gate.MAX_BYTES)
    first = gate.evaluate(raw, trust, source, target)
    second = gate.evaluate(raw, trust, source, target)
    expected = "CONSTRAINTS_PASSED" if case["category"] == "valid" else "BLOCKED"
    return {
        "id": case["id"],
        "group": case["group"],
        "family": case["family"],
        "category": case["category"],
        "status": first["status"],
        "matched": first["status"] == expected,
        "reproducible": first == second,
        "expected": expected,
        "report": first,
    }


def evaluate(manifest_path: Path, output: Path, legacy: bool = False) -> dict[str, Any]:
    manifest_raw = manifest_path.read_bytes()
    manifest = gate.parse(manifest_raw)
    dependency_paths = {
        "gate": Path(gate.__file__),
        "evaluator": Path(__file__),
        "pdf_fixture": Path(fixture.__file__),
        "protocol": PROTOCOL,
    }
    frozen_dependencies = {
        key: gate.digest(path.read_bytes()) for key, path in dependency_paths.items()
    }
    before = frozen_dependencies["gate"]
    results = []
    with ProcessPoolExecutor(max_workers=3) as pool:
        for result in pool.map(worker, [(case, legacy) for case in manifest["cases"]]):
            results.append(result)
            if len(results) % 16 == 0:
                print(
                    json.dumps({"evaluated": len(results), "total": len(manifest["cases"])}),
                    flush=True,
                )
    after_dependencies = {
        key: gate.digest(path.read_bytes()) for key, path in dependency_paths.items()
    }
    after = after_dependencies["gate"]
    measured = metrics(results)
    report = {
        "schema_version": 1,
        "configuration": "stress-98-legacy" if legacy else "stress-98-profiles",
        "approval": False,
        "production_approval": False,
        "manifest_sha256": gate.digest(manifest_raw),
        "protocol_sha256": gate.digest(PROTOCOL.read_bytes()),
        "checker_sha256": before,
        "dependencies_sha256": frozen_dependencies,
        "dependencies_stable": frozen_dependencies == after_dependencies,
        "checker_stable": before == after
        and all(r["report"]["checker_sha256"] == before for r in results),
        "unique_cases": len(results),
        "executions": len(results) * 2,
        "metrics": measured,
        "results": results,
    }
    report["target_met"] = (
        measured["target_met"] and report["checker_stable"] and report["dependencies_stable"]
    )
    gate.publish_report(output, report)
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["build", "evaluate"])
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--legacy", action="store_true")
    args = parser.parse_args()
    if args.command == "build":
        build(args.work)
    else:
        if args.output is None:
            parser.error("--output required")
        report = evaluate(args.work / "manifest.json", args.output, args.legacy)
        print(
            json.dumps(
                {
                    k: report[k]
                    for k in ("unique_cases", "executions", "checker_stable", "target_met")
                }
            )
        )
        raise SystemExit(0 if report["target_met"] else 2)
