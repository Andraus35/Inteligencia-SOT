"""Host-only geometry/OCR preparation; never creates an approved source contract.

Canonical IDs survive grouping in explicit lineage. Draft source, geometry and
automatic OCR are distinct evidence; hashes do not authenticate competence.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
from pathlib import Path
import re
import struct
import subprocess
import sys
import tempfile
from types import ModuleType
from typing import Any
import zlib

SCHEMA = "ocr-region-projection-draft-v1"
CONFIG = {"language": "eng", "psm": 6, "dpi": 144, "threads": 2}
MAX_JSON = 5_000_000
MAX_TOTAL = 200_000_000
RELATIONS = {
    "continues_from",
    "continues_to",
    "note_markers",
    "occurrence_in",
    "parent_figure",
    "referenced_marker_id",
    "references",
    "note_body",
    "unresolved_reference",
}
ROOT = Path(__file__).resolve().parent.parent


def module(name):
    path = ROOT / "scripts" / name
    result = ModuleType(name[:-3])
    result.__file__ = str(path)
    exec(compile(path.read_bytes(), str(path), "exec"), result.__dict__)
    return result


def packet_module():
    path = ROOT / "rag/traducao/benchmarks/ocr_review_packet.py"
    result = ModuleType("projection_packet_helpers")
    result.__file__ = str(path)
    exec(compile(path.read_bytes(), str(path), "exec"), result.__dict__)
    return result


def require(condition, message):
    if not condition:
        raise ValueError(message)


def encode(value):
    return (
        json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False) + "\n"
    ).encode()


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def frozen(root, binding, maximum=MAX_JSON, area="rag/traducao/work"):
    md = module("translation_markdown.py")
    require(isinstance(binding, dict) and md.sha(binding.get("sha256")), "Invalid external binding")
    raw = md.read(md.local(root, binding.get("path"), area=area), maximum)
    require(digest(raw) == binding["sha256"], "Frozen input hash mismatch")
    return raw


def decode_png(raw):
    """Lossless inverse of PNG filters for the constrained RGB8 profile."""
    module("translation_markdown.py").png(raw)
    width, height = struct.unpack(">II", raw[16:24])
    offset = 8
    compressed = bytearray()
    while offset < len(raw):
        size = int.from_bytes(raw[offset : offset + 4], "big")
        if raw[offset + 4 : offset + 8] == b"IDAT":
            compressed.extend(raw[offset + 8 : offset + 8 + size])
        offset += size + 12
    filtered = zlib.decompress(compressed)  # md.png already bounded and validated this stream.
    stride = width * 3
    pixels = bytearray(stride * height)
    for y in range(height):
        flag = filtered[y * (stride + 1)]
        row = bytearray(filtered[y * (stride + 1) + 1 : (y + 1) * (stride + 1)])
        above = pixels[(y - 1) * stride : y * stride] if y else bytes(stride)
        if flag:
            for x in range(stride):
                left = row[x - 3] if x >= 3 else 0
                upper = above[x]
                upper_left = above[x - 3] if x >= 3 else 0
                if flag == 1:
                    predictor = left
                elif flag == 2:
                    predictor = upper
                elif flag == 3:
                    predictor = (left + upper) // 2
                else:
                    p = left + upper - upper_left
                    distances = [abs(p - left), abs(p - upper), abs(p - upper_left)]
                    predictor = [left, upper, upper_left][distances.index(min(distances))]
                row[x] = (row[x] + predictor) % 256
        pixels[y * stride : (y + 1) * stride] = row
    return width, height, bytes(pixels)


def records_from_sources(primary, extension, pages):
    require(
        primary.get("schema") == "book-source-visual-inventory-draft-v1"
        and extension.get("schema") == "book-source-extension-draft-v1",
        "Unsupported source inventory schema",
    )
    records: list[dict[str, Any]] = []
    for page in primary["pages"]:
        matches = [
            p
            for p in pages
            if p["source_part"] == 1 and p["source_pdf_local_page"] == page["original_pdf_page"]
        ]
        require(len(matches) == 1, "Source page mapping ambiguous")
        records.extend({**b, "panel": matches[0]["page"]} for b in page["blocks"])
    for block in extension["blocks"]:
        matches = [p for p in pages if p["prior_image_path"] == block["image_path"]]
        require(len(matches) == 1, "Extension page mapping ambiguous")
        records.append({**block, "panel": matches[0]["page"]})
    return records


def group(records, marker_to_endnote):
    require(isinstance(records, list) and 0 < len(records) <= 2048, "Canonical inventory budget")
    by_id = {}
    for block in records:
        require(
            isinstance(block, dict)
            and isinstance(block.get("id"), str)
            and re.fullmatch(r"[a-z][a-z0-9-]{0,79}", block["id"])
            and block["id"] not in by_id,
            "Duplicate/invalid canonical ID",
        )
        require(
            type(block.get("panel")) is int and 1 <= block["panel"] <= 64, "Invalid canonical page"
        )
        require(
            block.get("type") == "figure"
            and block.get("text") is None
            or isinstance(block.get("text"), str)
            and bool(block["text"].strip()),
            "Missing source text",
        )
        by_id[block["id"]] = block
    aliases = {}
    for block in records:
        kind = block["type"]
        target = block["id"]
        if kind == "figure_label":
            target = block.get("parent_figure")
            require(target in by_id and by_id[target]["type"] == "figure", "Orphan figure label")
        elif kind == "caption_number":
            matches = [
                b["id"]
                for b in records
                if b["type"] == "caption" and b.get("parent_figure") == block.get("parent_figure")
            ]
            require(len(matches) == 1, "Caption grouping ambiguous")
            target = matches[0]
            require(
                block.get("parent_figure") in by_id
                and by_id[block["parent_figure"]]["type"] == "figure",
                "Orphan caption number",
            )
        elif kind == "note_marker":
            target = block.get("occurrence_in")
            require(target in by_id and by_id[target]["type"] == "text", "Orphan note marker")
        require(by_id[target]["panel"] == block["panel"], "Cross-page grouping forbidden")
        aliases[block["id"]] = target
    grouped: dict[str, list[dict[str, Any]]] = {}
    for block in records:
        ident = aliases[block["id"]]
        grouped.setdefault(ident, []).append(block)
    require(0 < len(grouped) <= 512, "Primary region budget")
    result = []
    lineage = []
    heading_types = {
        "title",
        "chapter_header",
        "section_title",
        "subsection_title",
        "running_header",
    }
    plain_types = {
        "text",
        "text_continuation",
        "header_page_number",
        "footer_page_number",
        "display_rule",
    }
    superscripts = dict(zip("123456789", "¹²³⁴⁵⁶⁷⁸⁹"))
    for ident, members in grouped.items():
        parent = by_id[ident]
        kind = parent["type"]
        mapped_kind = (
            "heading"
            if kind in heading_types
            else "text"
            if kind in plain_types
            else "note"
            if kind in {"endnote", "endnote_continuation"}
            else kind
        )
        require(
            mapped_kind in {"heading", "text", "note", "figure", "caption"},
            "Unsupported source type; no silent flattening",
        )
        pieces = [b for b in members if b["type"] not in {"figure", "note_marker"}]
        require(pieces, "Figure has no separately transcribed labels")
        assembled = "\n".join(b["text"] for b in pieces)
        require(len(assembled) <= 20_000, "Projected text budget")
        cursor = 0
        for block in pieces:
            value = block["text"]
            lineage.append(
                {
                    "canonical_id": block["id"],
                    "primary_id": ident,
                    "mode": "literal_segment",
                    "start": cursor,
                    "end": cursor + len(value),
                    "canonical_text": value,
                    "retained_relations": {k: v for k, v in block.items() if k in RELATIONS},
                }
            )
            cursor += len(value) + 1
        for block in members:
            if block["type"] == "figure":
                lineage.append(
                    {
                        "canonical_id": block["id"],
                        "primary_id": ident,
                        "mode": "visual_parent_with_label_segments",
                        "canonical_text": None,
                        "retained_relations": {k: v for k, v in block.items() if k in RELATIONS},
                    }
                )
            if block["type"] == "note_marker":
                glyph = superscripts.get(block["text"])
                require(
                    glyph is not None and assembled.count(glyph) == 1,
                    "Note marker occurrence ambiguous or missing",
                )
                assert glyph is not None  # require above rejects the unavailable mapping.
                position = assembled.index(glyph)
                lineage.append(
                    {
                        "canonical_id": block["id"],
                        "primary_id": ident,
                        "mode": "embedded_superscript_occurrence",
                        "start": position,
                        "end": position + 1,
                        "canonical_text": block["text"],
                        "embedded_glyph": glyph,
                        "retained_relations": {k: v for k, v in block.items() if k in RELATIONS},
                    }
                )
        result.append(
            {
                "id": ident,
                "page": parent["panel"],
                "kind": mapped_kind,
                "text": assembled,
                "canonical_ids": [b["id"] for b in members],
            }
        )
    require(
        len(lineage) == len(records)
        and len({item["canonical_id"] for item in lineage}) == len(records),
        "Canonical lineage coverage mismatch",
    )
    lineage_by_id = {item["canonical_id"]: item for item in lineage}
    ordered_lineage = [lineage_by_id[b["id"]] for b in records]
    marker_map = {}
    for mapping in marker_to_endnote:
        marker = mapping["marker_id"]
        require(
            marker in by_id and by_id[marker]["type"] == "note_marker" and marker not in marker_map,
            "Invalid note marker/body mapping",
        )
        marker_map[marker] = mapping["note_body_ids"]
        for note in mapping["note_body_ids"]:
            require(
                note in by_id and by_id[note].get("referenced_marker_id") == marker,
                "Inconsistent note/body reverse relation",
            )
    require(
        set(marker_map) == {b["id"] for b in records if b["type"] == "note_marker"},
        "Note marker/body coverage mismatch",
    )
    for mapping in marker_to_endnote:
        bodies = mapping["note_body_ids"]
        require(
            isinstance(bodies, list) and bodies and len(set(bodies)) == len(bodies),
            "Empty/duplicate note body mapping",
        )
    incoming: dict[str, list[str]] = {ident: [] for ident in by_id}
    for block in records:
        previous = block.get("continues_from")
        if previous:
            require(
                isinstance(previous, str) and previous in by_id, "Unresolved incoming continuation"
            )
            incoming[previous].append(block["id"])
    for block in records:
        following = block.get("continues_to")
        children = incoming[block["id"]]
        require(len(children) <= 1, "Ambiguous continuation successors")
        if following:
            require(
                isinstance(following, str) and len(children) == 1,
                "Unresolved outgoing continuation",
            )
            if following in by_id:
                require(children == [following], "Contradictory reciprocal continuation")
            # An old outside-sample sentinel resolves only through one reciprocal source field.
    edges = set()
    for block in records:
        first = aliases[block["id"]]
        if block["type"] == "caption":
            target = block.get("parent_figure")
            require(target in aliases and by_id[target]["type"] == "figure", "Orphan caption")
            edges.add((first, "caption_of", aliases[target]))
        if block.get("referenced_marker_id"):
            marker = block["referenced_marker_id"]
            require(marker in marker_map and block["id"] in marker_map[marker], "Unmapped endnote")
            edges.add((first, "note_of", aliases[marker]))
        previous = block.get("continues_from")
        if previous:
            require(previous in aliases, "Unresolved incoming continuation")
            edges.add((first, "continuation_of", aliases[previous]))
        following = block.get("continues_to")
        if following in aliases:
            edges.add((aliases[following], "continuation_of", first))
    positions = {b["id"]: n for n, b in enumerate(result)}
    for first, kind, target in edges:
        require(
            first != target and (kind != "continuation_of" or positions[target] < positions[first]),
            "Invalid/cyclic continuation",
        )
    adjacency: dict[str, set[str]] = {ident: set() for ident in positions}
    for first, _, target in edges:
        adjacency[first].add(target)
    finished = set()
    for start in positions:
        pending: list[tuple[str, bool]] = [(start, False)]
        active: set[str] = set()
        while pending:
            node, exiting = pending.pop()
            if exiting:
                active.remove(node)
                finished.add(node)
            elif node not in finished:
                require(node not in active, "Cyclic projected relation")
                active.add(node)
                pending.append((node, True))
                pending.extend((target, False) for target in adjacency[node])
    return result, ordered_lineage, sorted(edges), aliases


def geometry(blocks, measurements, pages):
    require(
        isinstance(measurements, dict)
        and measurements.get("schema") == "ocr-region-measurements-draft-v1",
        "Invalid measurement schema",
    )
    for key in ("human_review", "gold_reference", "production_approval"):
        require(measurements.get(key) is False, "Measurements cannot self-approve")
    require(
        measurements.get("model_version") is None, "Internal model version must remain unavailable"
    )
    require(
        measurements.get("examined_pages") == [p["page"] for p in pages],
        "Measurement page coverage",
    )
    boxes = measurements.get("groups")
    require(
        isinstance(boxes, list) and [b.get("id") for b in boxes] == [b["id"] for b in blocks],
        "Measurement group coverage/order",
    )
    by_page = {p["page"]: p for p in pages}
    ocr = module("translation_ocr_source.py")
    for block, proposed in zip(blocks, boxes):
        require(
            type(proposed.get("page")) is int and proposed["page"] == block["page"],
            "Measurement group page mismatch",
        )
        page = by_page[block["page"]]
        ocr.box(proposed.get("bbox"), page["width"], page["height"])
        require(
            isinstance(proposed.get("measurement_method"), str)
            and bool(proposed["measurement_method"].strip()),
            "Missing measurement method",
        )
    for index, first in enumerate(boxes):
        require(
            not any(
                first["page"] == second["page"] and ocr.overlap(first["bbox"], second["bbox"])
                for second in boxes[index + 1 :]
            ),
            "Overlapping projected regions",
        )
    return boxes


def read_context(root, seed_path, seed_sha256, measurements_path, measurements_sha256):
    md = module("translation_markdown.py")
    seed = md.parse(frozen(root, {"path": seed_path, "sha256": seed_sha256}))
    measurements = md.parse(
        frozen(root, {"path": measurements_path, "sha256": measurements_sha256})
    )
    require(
        seed.get("schema") == "ocr-region-measurement-seeds-v1"
        and measurements.get("seed_sha256") == seed_sha256,
        "Measurement/source binding mismatch",
    )
    pages = seed["pages"]
    require(
        isinstance(pages, list)
        and 0 < len(pages) <= 64
        and [p["page"] for p in pages] == list(range(1, len(pages) + 1)),
        "Page inventory mismatch",
    )
    for page in pages:
        require(
            type(page["page"]) is int
            and type(page.get("source_part")) is int
            and 1 <= page["source_part"] <= 1000,
            "Invalid source part/page metadata",
        )
        require(
            all(
                type(page.get(key)) is int and 0 < page[key] <= 2000 for key in ("width", "height")
            ),
            "Invalid page dimensions",
        )
    primary = md.parse(frozen(root, seed["source_inventory"]))
    extension = md.parse(frozen(root, seed["source_extension"]))
    records = records_from_sources(primary, extension, pages)
    require(encode(records) == encode(seed["canonical_records"]), "Seed canonical source differs")
    blocks, lineage, edges, aliases = group(records, extension["marker_to_endnote"])
    require(aliases == seed["alias_to_primary"], "Seed grouping differs from reconstructed source")
    require(
        [b["id"] for b in blocks] == [b["id"] for b in seed["groups"]],
        "Seed primary coverage differs",
    )
    boxes = geometry(blocks, measurements, pages)
    source = frozen(
        root,
        {"path": seed["source_composite_path"], "sha256": seed["source_composite_sha256"]},
        40_000_000,
    )
    ocr = module("translation_ocr_source.py")
    require(ocr.checker().runtime() == seed["runtime"], "Raster toolchain changed")
    require(
        len(ocr.checker().snapshot_pdf(source, seed["runtime"], render=False)) == len(pages),
        "Composite PDF page count differs",
    )
    return seed, measurements, blocks, lineage, edges, boxes, source


def render_original(root, page, scratch, runtime):
    ocr = module("translation_ocr_source.py")
    gate = ocr.checker()
    source = frozen(
        root,
        {"path": page["source_path"], "sha256": page["source_sha256"]},
        40_000_000,
        area="rag/traducao/input",
    )
    require(
        type(page["source_pdf_local_page"]) is int and 1 <= page["source_pdf_local_page"] <= 2048,
        "Invalid source PDF local page",
    )
    with tempfile.TemporaryDirectory(dir=scratch, prefix="original-page-") as directory:
        work = Path(directory)
        (work / "source.pdf").write_bytes(source)
        gate.run_bounded(
            [
                str(gate.TOOLS["raster"]),
                "-f",
                str(page["source_pdf_local_page"]),
                "-l",
                str(page["source_pdf_local_page"]),
                "-r",
                "144",
                "-singlefile",
                str(work / "source.pdf"),
                str(work / "page"),
            ],
            work,
            1_000_000,
        )
        raw = gate.bounded_read(work / "page.ppm", 12_000_100)
    require(gate.runtime() == runtime, "Original raster runtime changed")
    ocr.crop(raw, [0, 0, 1, 1])
    return raw


def runtime():
    gate = module("translation_ocr_source.py").checker()
    paths = [
        Path("/usr/bin/tesseract"),
        Path("/usr/share/tesseract-ocr/5/tessdata/eng.traineddata"),
    ]
    return {
        "raster": gate.runtime(),
        "tesseract_sha256": digest(gate.bounded_read(paths[0], 50_000_000)),
        "traineddata_sha256": digest(gate.bounded_read(paths[1], 50_000_000)),
        "configuration_sha256": digest(encode(CONFIG)),
        "helper_sha256": digest(Path(__file__).read_bytes()),
        "ocr_helper_sha256": digest((ROOT / "scripts/translation_ocr_source.py").read_bytes()),
        "packet_helper_sha256": digest(
            (ROOT / "rag/traducao/benchmarks/ocr_review_packet.py").read_bytes()
        ),
        "markdown_helper_sha256": digest((ROOT / "scripts/translation_markdown.py").read_bytes()),
    }


def prepared(root, context, scratch):
    seed, measurements, blocks, lineage, edges, boxes, source = context
    ocr, packet = module("translation_ocr_source.py"), packet_module()
    require(ocr.checker().runtime() == seed["runtime"], "Raster runtime mismatch")
    files = {}
    pages = []
    rasters = {}
    for page in seed["pages"]:
        number = page["page"]
        raster = ocr.render_page(source, number, seed["runtime"])
        require(
            raster == render_original(root, page, scratch, seed["runtime"]),
            "Composite/original page pixels differ",
        )
        width, height, pixels = packet.ppm(raster)
        require(
            (width, height) == (page["width"], page["height"])
            and digest(raster) == page["raster_sha256"],
            "Source page raster mismatch",
        )
        png_raw = frozen(
            root, {"path": page["image_path"], "sha256": page["image_sha256"]}, 8_000_000
        )
        require(
            decode_png(png_raw) == (width, height, pixels),
            "Author image differs from original raster",
        )
        files[f"pages/page-{number:03d}.png"] = packet.png(raster)
        rasters[number] = raster
        pages.append(
            {
                "page": number,
                "width": width,
                "height": height,
                "raster_sha256": digest(raster),
                "block_ids": [b["id"] for b in blocks if b["page"] == number],
            }
        )
    regions = []
    for block, measured in zip(blocks, boxes):
        crop = ocr.crop(rasters[block["page"]], measured["bbox"])
        _, _, pixels = packet.ppm(crop)
        require(any(v < 80 for v in pixels), "Proposed source region is blank")
        ident = block["id"]
        files[f"crops/{ident}.ppm"] = crop
        files[f"crops/{ident}.png"] = packet.png(crop)
        regions.append(
            {
                "block_id": ident,
                "page": block["page"],
                "kind": block["kind"],
                "bbox": measured["bbox"],
                "crop_sha256": digest(crop),
                "text": block["text"],
                "block_sha256": digest(ocr.encode(block)),
                "ocr_region_id": "raw-" + ident,
                "correction_reason": "",
                "cells": [],
                "relations": [
                    {"kind": kind, "target": target}
                    for first, kind, target in edges
                    if first == ident
                ],
            }
        )
    require(sum(len(blob) for blob in files.values()) <= MAX_TOTAL, "Prepared byte budget")
    projection = {
        "schema": SCHEMA,
        "status": "DRAFT_AWAITING_COMPETENT_REVIEW",
        "source_language": "en",
        "source_sha256": seed["source_composite_sha256"],
        "canonical_ids": [b["id"] for b in seed["canonical_records"]],
        "source_inventory_records": seed["canonical_records"],
        "source_blocks": blocks,
        "lineage": lineage,
        "supported_ocr_relations": edges,
        "relation_reconciliation": {
            "note_bodies_from_extension": module("translation_markdown.py").parse(
                frozen(root, seed["source_extension"])
            )["marker_to_endnote"],
            "continuations_from_reciprocal_source_fields": [
                {
                    "source_id": b["id"],
                    "historical_continues_to": b["continues_to"],
                    "extension_targets": [
                        c["id"]
                        for c in seed["canonical_records"]
                        if c.get("continues_from") == b["id"]
                    ],
                }
                for b in seed["canonical_records"]
                if b.get("continues_to") and b["continues_to"] not in seed["alias_to_primary"]
            ],
            "historical_fields_unchanged": True,
        },
        "measurements": measurements,
        "production_approval": False,
        "gold_reference": False,
        "human_review": False,
        "not_eligible_for_freeze": True,
        "scope": "New preparation projection before any formal run; no historical inventory edited",
        "visual_coverage_proven": False,
        "limits": [
            "Figures retain source pixels and labels, never redrawn",
            "Other canonical relations remain in lineage, outside OCR v1 edge types",
            "Notes/continuation panels contain out-of-scope source content",
            "Geometry and OCR require competent review; non-overlap is not completeness",
        ],
    }
    files["projection.json"] = encode(projection)
    return files, pages, regions, projection


def presentation(seed, projection):
    blocks = {b["id"]: b for b in projection["source_blocks"]}
    chunks = [
        "<!doctype html><meta charset='utf-8'>",
        "<meta http-equiv='Content-Security-Policy' content=\"default-src 'none'; img-src 'self'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'\">",
        "<style>body{font:16px sans-serif;background:#eee} .page{position:relative;margin:20px;width:768px}img{display:block;width:100%}.box{position:absolute;box-sizing:border-box;border:1px solid red}table{border-collapse:collapse}td{padding:6px;border:1px solid #aaa}</style>",
        "<h1>Rascunho de geometria — sem aprovação OCR ou tradução</h1>",
        "<p>Todos os IDs canônicos persistem no projection.json. Notas/continuação têm conteúdo fora do escopo. Bordas coloridas são instrumento de revisão.</p>",
    ]
    for page in seed["pages"]:
        number = page["page"]
        chunks.append(
            f"<h2>Painel {number}: parte{page['source_part']}, página local{page['source_pdf_local_page']}</h2>"
        )
        chunks.append(f"<div class='page'><img src='pages/page-{number:03d}.png' alt='Original'>")
        for measurement in projection["measurements"]["groups"]:
            if measurement["page"] != number:
                continue
            x0, y0, x1, y1 = measurement["bbox"]
            title = html.escape(
                measurement["id"] + ": " + blocks[measurement["id"]]["kind"], quote=True
            )
            chunks.append(
                f"<div class='box' title='{title}' style='left:{x0 / page['width'] * 100}%;top:{y0 / page['height'] * 100}%;width:{(x1 - x0) / page['width'] * 100}%;height:{(y1 - y0) / page['height'] * 100}%'></div>"
            )
        chunks.append("</div>")
    chunks.append("<h2>Recortes e transcrição candidata, distinta do OCR automático</h2><table>")
    for block in projection["source_blocks"]:
        chunks.append(
            f"<tr><td>{html.escape(block['id'])}</td><td><img src='crops/{block['id']}.png' alt='Recorte fonte'></td><td><pre>{html.escape(block['text'])}</pre></td></tr>"
        )
    chunks.append("</table>")
    return "\n".join(chunks).encode()


def derived_files(seed, files, pages, regions, projection, engine, raw_files):
    """Reconstruct all review-facing JSON from immutable source and raw OCR."""
    packet = packet_module()
    observations = []
    for region in regions:
        ident = region["block_id"]
        raw_text = raw_files[f"raw/{ident}.txt"].decode("utf-8")
        raw_tsv = raw_files[f"raw/{ident}.tsv"]
        page = pages[region["page"] - 1]
        x0, y0, x1, y1 = region["bbox"]
        packet.lines(raw_tsv, x1 - x0, y1 - y0)
        observations.append(
            {
                "id": region["ocr_region_id"],
                "page": page["page"],
                "bbox": region["bbox"],
                "text": raw_text,
            }
        )
        if raw_text != region["text"]:
            region["correction_reason"] = (
                "Source-only draft transcription/aggregation differs from automatic OCR; competent review pending."
            )
    observation = {
        "schema": "translation-ocr-observation-v1",
        "source_sha256": seed["source_composite_sha256"],
        "engine": engine,
        "regions": observations,
    }
    observation_raw = encode(observation)
    contract = {
        "schema": "translation-ocr-source-draft-v1",
        "run_id": "PREPARATION-ONLY",
        "plan_sha256": digest(files["projection.json"]),
        "source_sha256": seed["source_composite_sha256"],
        "source_language": "en",
        "runtime": seed["runtime"],
        "dpi": 144,
        "pages": pages,
        "regions": regions,
        "ocr_output_sha256": digest(observation_raw),
        "ocr_engine": engine,
        "review": {
            "role": "auditor",
            "reviewer": "PENDING_COMPETENT_REVIEW",
            "independent_of_ocr": False,
            "evidence": "Pending; draft geometry review is not source approval",
            "checks": {
                k: False
                for k in [
                    "raster",
                    "transcription",
                    "inventory",
                    "relations",
                    "ambiguities_resolved",
                ]
            },
            "examined_block_ids": [],
            "examined_cell_ids": [],
        },
    }
    return {
        "observations.json": observation_raw,
        "source-contract-draft.json": encode(contract),
        "review.html": presentation(seed, projection),
        "configuration.json": encode(CONFIG),
    }, observations


def build(root, seed_path, seed_sha256, measurements_path, measurements_sha256, output):
    md, packet = module("translation_markdown.py"), packet_module()
    destination = md.local(root, output, missing=True)
    require(not destination.exists(), "Output exists; overwrite forbidden")
    context = read_context(root, seed_path, seed_sha256, measurements_path, measurements_sha256)
    tools = runtime()
    with tempfile.TemporaryDirectory(dir=destination.parent, prefix="projection-") as scratch:
        files, pages, regions, projection = prepared(root, context, Path(scratch))
    destination.mkdir(mode=0o700)
    (destination / "_INCOMPLETE").write_text("Unverified draft\n")
    for directory in ("pages", "crops", "raw"):
        (destination / directory).mkdir()
    for name, blob in files.items():
        with (destination / name).open("xb") as stream:
            stream.write(blob)
    version, _ = packet.run(["/usr/bin/tesseract", "--version"], destination)
    engine = {
        "name": "tesseract_cli",
        "version": version.decode().splitlines()[0],
        "binary_sha256": tools["tesseract_sha256"],
        "weights_sha256": tools["traineddata_sha256"],
        "configuration_sha256": tools["configuration_sha256"],
    }
    for region in regions:
        ident = region["block_id"]
        prefix = destination / "raw" / ident
        packet.run(
            [
                "/usr/bin/tesseract",
                str(destination / "crops" / (ident + ".ppm")),
                str(prefix),
                "--tessdata-dir",
                "/usr/share/tesseract-ocr/5/tessdata",
                "--dpi",
                "144",
                "-l",
                "eng",
                "--psm",
                "6",
                "txt",
                "tsv",
            ],
            destination,
        )
    raw_files = {
        "raw/" + path.name: md.read(path, 2_000_000) for path in (destination / "raw").iterdir()
    }
    extra, observations = derived_files(
        context[0], files, pages, regions, projection, engine, raw_files
    )
    files.update(extra)
    seed = context[0]
    for name in (
        "observations.json",
        "source-contract-draft.json",
        "review.html",
        "configuration.json",
    ):
        (destination / name).write_bytes(files[name])
    for path in (destination / "raw").iterdir():
        require(path.suffix in {".txt", ".tsv"}, "Unexpected OCR output")
        files[path.relative_to(destination).as_posix()] = md.read(path, 2_000_000)
    require(runtime() == tools, "Toolchain changed during preparation")
    require(sum(len(blob) for blob in files.values()) <= MAX_TOTAL, "Output byte budget")
    manifest = {
        "schema": SCHEMA,
        "status": "DRAFT_AWAITING_COMPETENT_REVIEW",
        "seed": {"path": seed_path, "sha256": seed_sha256},
        "measurements": {"path": measurements_path, "sha256": measurements_sha256},
        "tools": tools,
        "source_composite_sha256": seed["source_composite_sha256"],
        "coverage": {
            "pages": len(pages),
            "canonical_ids": len(projection["lineage"]),
            "primary_regions": len(regions),
            "incorporated_ids": len(projection["lineage"]) - len(regions),
        },
        "ocr_texts_differing_from_source_draft": sum(
            o["text"] != r["text"] for o, r in zip(observations, regions)
        ),
        "production_approval": False,
        "human_review": False,
        "gold_reference": False,
        "files": {
            name: {"sha256": digest(blob), "bytes": len(blob)}
            for name, blob in sorted(files.items())
        },
    }
    (destination / "manifest.json").write_bytes(encode(manifest))
    (destination / "_INCOMPLETE").unlink()
    return manifest


def verify(root, output, manifest_sha256):
    md = module("translation_markdown.py")
    manifest_raw = frozen(root, {"path": output + "/manifest.json", "sha256": manifest_sha256})
    manifest = md.parse(manifest_raw)
    require(
        manifest.get("schema") == SCHEMA
        and all(
            manifest.get(k) is False
            for k in ("production_approval", "human_review", "gold_reference")
        ),
        "Invalid draft manifest",
    )
    require(runtime() == manifest["tools"], "Saved toolchain stale")
    context = read_context(
        root,
        manifest["seed"]["path"],
        manifest["seed"]["sha256"],
        manifest["measurements"]["path"],
        manifest["measurements"]["sha256"],
    )
    destination = md.local(root, output)
    actual = set()
    for path in destination.rglob("*"):
        require(not path.is_symlink(), "Output symlink forbidden")
        if path.is_dir():
            require(
                path.relative_to(destination).as_posix() in {"pages", "crops", "raw"},
                "Unexpected directory",
            )
        else:
            actual.add(path.relative_to(destination).as_posix())
    require(
        actual == set(manifest["files"]) | {"manifest.json"}, "Output inventory incomplete/extra"
    )
    require(
        sum(item["bytes"] for item in manifest["files"].values()) <= MAX_TOTAL, "Saved byte budget"
    )
    for name, binding in manifest["files"].items():
        raw = frozen(root, {"path": output + "/" + name, "sha256": binding["sha256"]}, 12_000_100)
        require(len(raw) == binding["bytes"], "Saved size mismatch")
    with tempfile.TemporaryDirectory(
        dir=destination.parent, prefix="verify-projection-"
    ) as scratch:
        expected, pages, regions, projection = prepared(root, context, Path(scratch))
    version, _ = packet_module().run(["/usr/bin/tesseract", "--version"], destination)
    tools = manifest["tools"]
    engine = {
        "name": "tesseract_cli",
        "version": version.decode().splitlines()[0],
        "binary_sha256": tools["tesseract_sha256"],
        "weights_sha256": tools["traineddata_sha256"],
        "configuration_sha256": tools["configuration_sha256"],
    }
    raw_names = {f"raw/{b['id']}.{suffix}" for b in context[2] for suffix in ("txt", "tsv")}
    raw_files = {
        name: md.read(md.local(root, output + "/" + name), 2_000_000) for name in raw_names
    }
    extra, observations = derived_files(
        context[0], expected, pages, regions, projection, engine, raw_files
    )
    expected.update(extra)
    expected.update(raw_files)
    require(set(expected) == set(manifest["files"]), "Reconstructed file inventory differs")
    require(
        manifest["status"] == "DRAFT_AWAITING_COMPETENT_REVIEW"
        and manifest["source_composite_sha256"] == context[0]["source_composite_sha256"]
        and manifest["coverage"]
        == {
            "pages": len(pages),
            "canonical_ids": len(projection["lineage"]),
            "primary_regions": len(regions),
            "incorporated_ids": len(projection["lineage"]) - len(regions),
        }
        and type(manifest["ocr_texts_differing_from_source_draft"]) is int
        and manifest["ocr_texts_differing_from_source_draft"]
        == sum(o["text"] != r["text"] for o, r in zip(observations, regions)),
        "Manifest derivation/coverage differs",
    )
    for name, blob in expected.items():
        require(
            md.read(md.local(root, output + "/" + name), 12_000_100) == blob,
            "Saved derivation mismatch: " + name,
        )
    require(
        md.read(destination / "review.html", 12_000_100) == presentation(context[0], projection),
        "Saved presentation mismatch",
    )
    require(runtime() == manifest["tools"], "Toolchain changed during verification")
    return manifest


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("action", choices=["build", "verify"])
    cli.add_argument("--seed")
    cli.add_argument("--seed-sha256")
    cli.add_argument("--measurements")
    cli.add_argument("--measurements-sha256")
    cli.add_argument("--output", required=True)
    cli.add_argument("--manifest-sha256")
    args = cli.parse_args()
    try:
        if args.action == "build":
            result = build(
                ROOT,
                args.seed,
                args.seed_sha256,
                args.measurements,
                args.measurements_sha256,
                args.output,
            )
        else:
            result = verify(ROOT, args.output, args.manifest_sha256)
        print(
            json.dumps(
                {
                    "status": result["status"],
                    "coverage": result["coverage"],
                    "manifest_sha256": digest(encode(result)),
                }
            )
        )
    except (
        ValueError,
        OSError,
        KeyError,
        TypeError,
        IndexError,
        subprocess.SubprocessError,
    ) as error:
        print("OCR projection refused: " + str(error), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
