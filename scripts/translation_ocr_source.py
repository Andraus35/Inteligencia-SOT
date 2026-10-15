"""Host verification of reviewed OCR references; no OCR or semantic approval.

External trusted digest identifies the independently reviewed reference. It does
not authenticate a human or prove that the declared OCR engine was executed.
"""

from __future__ import annotations

from pathlib import Path
import re
import tempfile
from types import ModuleType

SCHEMA = "translation-ocr-source-v1"
OBSERVATION_SCHEMA = "translation-ocr-observation-v1"
MAX_BYTES = 1_000_000
MAX_OBSERVATION_BYTES = 2_000_000
MAX_REGIONS = 512
MAX_CELLS = 2048
RELATIONS = {"note_of", "caption_of", "continuation_of"}


def checker():
    path = Path(__file__).with_name("translation_artifact_gate.py")
    module = ModuleType("ocr_source_artifact_checker")
    module.__file__ = str(path)
    exec(compile(path.read_bytes(), str(path), "exec"), module.__dict__)
    return module


def encode(value):
    gate = checker()
    return gate.json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False).encode()


def nonempty(value, maximum=20_000):
    return isinstance(value, str) and bool(value.strip()) and len(value) <= maximum


def box(value, width, height):
    if (
        not isinstance(value, list)
        or len(value) != 4
        or any(type(v) is not int for v in value)
        or not (0 <= value[0] < value[2] <= width and 0 <= value[1] < value[3] <= height)
    ):
        raise ValueError("invalid pixel rectangle")
    return value


def overlap(first, second):
    return min(first[2], second[2]) > max(first[0], second[0]) and min(first[3], second[3]) > max(
        first[1], second[1]
    )


def crop(raster, rectangle):
    match = re.match(rb"P6\s+(\d+)\s+(\d+)\s+255\s", raster)
    if not match:
        raise ValueError("unsupported PPM raster")
    width, height = int(match[1]), int(match[2])
    if not 0 < width * height <= 4_000_000 or len(raster) - match.end() != width * height * 3:
        raise ValueError("raster byte/pixel budget mismatch")
    x0, y0, x1, y1 = box(rectangle, width, height)
    pixels = memoryview(raster)[match.end() :]
    raw = b"".join(
        bytes(pixels[(y * width + x0) * 3 : (y * width + x1) * 3]) for y in range(y0, y1)
    )
    return f"P6\n{x1 - x0} {y1 - y0}\n255\n".encode() + raw


def render_page(source, page, expected_runtime):
    """Render immutable original bytes, using the existing bounded subprocess."""
    gate = checker()
    if (
        not source.startswith(b"%PDF-")
        or len(source) > gate.MAX_BYTES
        or not gate.integer(page, 1, gate.MAX_PAGES)
        or gate.runtime() != expected_runtime
    ):
        raise ValueError("source/runtime/page outside OCR render profile")
    with tempfile.TemporaryDirectory(prefix="ocr-source-") as directory:
        work = Path(directory)
        frozen = work / "source.pdf"
        frozen.write_bytes(source)
        prefix = work / "page"
        gate.run_bounded(
            [
                str(gate.TOOLS["raster"]),
                "-f",
                str(page),
                "-l",
                str(page),
                "-r",
                str(gate.DPI),
                "-singlefile",
                str(frozen),
                str(prefix),
            ],
            work,
            1_000_000,
        )
        raster = gate.bounded_read(prefix.with_suffix(".ppm"), 12_000_100)
    if gate.runtime() != expected_runtime:
        raise ValueError("OCR renderer changed during verification")
    # Validate complete pixels independently from any declared dimensions.
    crop(raster, [0, 0, 1, 1])
    return raster


def validate(raw, trusted_sha256, manifest, plan, source, observation_raw):
    gate = checker()
    if (
        len(raw) > MAX_BYTES
        or len(observation_raw) > MAX_OBSERVATION_BYTES
        or not gate.sha_value(trusted_sha256)
        or gate.digest(raw) != trusted_sha256
    ):
        raise ValueError("untrusted OCR contract digest or byte budget")
    contract = gate.parse(raw)
    gate.fields(
        contract,
        {
            "schema",
            "run_id",
            "plan_sha256",
            "source_sha256",
            "source_language",
            "runtime",
            "dpi",
            "pages",
            "regions",
            "ocr_output_sha256",
            "ocr_engine",
            "review",
        },
    )
    if (
        contract["schema"] != SCHEMA
        or any(
            contract[k] != manifest[k]
            for k in ("run_id", "plan_sha256", "source_sha256", "source_language")
        )
        or gate.digest(source) != manifest["source_sha256"]
        or type(contract["dpi"]) is not int
        or contract["dpi"] != gate.DPI
        or not gate.sha_value(contract["ocr_output_sha256"])
        or gate.digest(observation_raw) != contract["ocr_output_sha256"]
    ):
        raise ValueError("OCR source/run/plan/language/DPI/observation mismatch")
    gate.fields(contract["runtime"], set(gate.TOOLS))
    if not all(gate.sha_value(v) for v in contract["runtime"].values()):
        raise ValueError("invalid OCR runtime hashes")
    engine = contract["ocr_engine"]
    gate.fields(
        engine, {"name", "version", "binary_sha256", "weights_sha256", "configuration_sha256"}
    )
    if not all(nonempty(engine[k], 200) for k in ("name", "version")) or not all(
        gate.sha_value(engine[k])
        for k in ("binary_sha256", "weights_sha256", "configuration_sha256")
    ):
        raise ValueError("OCR engine identity incomplete")
    review = contract["review"]
    gate.fields(
        review,
        {
            "role",
            "reviewer",
            "independent_of_ocr",
            "evidence",
            "checks",
            "examined_block_ids",
            "examined_cell_ids",
        },
    )
    gate.fields(
        review["checks"],
        {"raster", "transcription", "inventory", "relations", "ambiguities_resolved"},
    )
    if (
        review["role"] != "auditor"
        or review["independent_of_ocr"] is not True
        or not nonempty(review["reviewer"], 200)
        or not nonempty(review["evidence"])
        or any(v is not True for v in review["checks"].values())
    ):
        raise ValueError("independent OCR review incomplete or ambiguity unresolved")
    observations = gate.parse(observation_raw)
    gate.fields(observations, {"schema", "source_sha256", "engine", "regions"})
    if (
        observations["schema"] != OBSERVATION_SCHEMA
        or observations["source_sha256"] != contract["source_sha256"]
        or encode(observations["engine"]) != encode(engine)
        or not isinstance(observations["regions"], list)
        or not 1 <= len(observations["regions"]) <= MAX_REGIONS
    ):
        raise ValueError("OCR observation identity/budget mismatch")
    observed = {}
    for item in observations["regions"]:
        gate.fields(item, {"id", "page", "bbox", "text"})
        if (
            not nonempty(item["id"], 100)
            or item["id"] in observed
            or not isinstance(item["text"], str)
            or len(item["text"]) > 20_000
        ):
            raise ValueError("invalid/duplicate OCR observation")
        observed[item["id"]] = item
    blocks = {b["id"]: b for b in plan["source_blocks"]}
    if len(blocks) != len(plan["source_blocks"]) or not 1 <= len(blocks) <= MAX_REGIONS:
        raise ValueError("source block inventory invalid/budget exceeded")
    if review["examined_block_ids"] != list(blocks) or review["examined_cell_ids"] != [
        f"{b['id']}:{row}:{column}"
        for b in blocks.values()
        if b["kind"] == "table"
        for row, values in enumerate(b["cells"])
        for column in range(len(values))
    ]:
        raise ValueError("independent OCR review block/cell coverage incomplete")
    pages = contract["pages"]
    regions = contract["regions"]
    if (
        not isinstance(pages, list)
        or not 1 <= len(pages) <= gate.MAX_PAGES
        or not isinstance(regions, list)
        or len(regions) != len(blocks)
    ):
        raise ValueError("OCR page/region coverage mismatch")
    source_pages = gate.snapshot_pdf(source, contract["runtime"], render=False)
    if len(pages) != len(source_pages):
        raise ValueError("original PDF page coverage mismatch")
    page_map = {}
    for number, page in enumerate(pages, 1):
        gate.fields(page, {"page", "width", "height", "raster_sha256", "block_ids"})
        if (
            type(page["page"]) is not int
            or page["page"] != number
            or not gate.integer(page["width"], 1, 2000)
            or not gate.integer(page["height"], 1, 2000)
            or page["width"] * page["height"] > 4_000_000
            or not gate.sha_value(page["raster_sha256"])
            or page["block_ids"] != [b["id"] for b in plan["source_blocks"] if b["page"] == number]
        ):
            raise ValueError("OCR page identity/order/dimensions mismatch")
        page_map[number] = page
    seen = set()
    used_observations = set()
    cells_total = 0
    edges = []
    for region in regions:
        gate.fields(
            region,
            {
                "block_id",
                "page",
                "kind",
                "bbox",
                "crop_sha256",
                "text",
                "block_sha256",
                "ocr_region_id",
                "correction_reason",
                "cells",
                "relations",
            },
        )
        key = region["block_id"]
        if not isinstance(key, str) or key not in blocks or key in seen:
            raise ValueError("OCR region block coverage mismatch")
        block = blocks[key]
        if (
            type(region["page"]) is not int
            or region["page"] != block["page"]
            or region["page"] not in page_map
            or region["kind"] != block["kind"]
            or region["text"] != block["text"]
            or not nonempty(region["text"])
            or region["block_sha256"] != gate.digest(encode(block))
            or not gate.sha_value(region["crop_sha256"])
        ):
            raise ValueError("OCR region block content/location mismatch")
        page = page_map[region["page"]]
        box(region["bbox"], page["width"], page["height"])
        seen.add(key)
        observation_id = region["ocr_region_id"]
        if (
            not isinstance(observation_id, str)
            or observation_id not in observed
            or observation_id in used_observations
        ):
            raise ValueError("OCR region observation linkage mismatch")
        original = observed[observation_id]
        if (
            type(original["page"]) is not int
            or original["page"] != region["page"]
            or encode(original["bbox"]) != encode(region["bbox"])
            or not isinstance(region["correction_reason"], str)
            or len(region["correction_reason"]) > 2000
            or (original["text"] != region["text"] and not region["correction_reason"].strip())
            or (original["text"] == region["text"] and region["correction_reason"] != "")
        ):
            raise ValueError("OCR geometry or correction record mismatch")
        used_observations.add(observation_id)
        cells = region["cells"]
        if not isinstance(cells, list):
            raise ValueError("invalid OCR cells")
        expected_cells = (
            [
                (row, column, value)
                for row, values in enumerate(block.get("cells", []))
                for column, value in enumerate(values)
            ]
            if block["kind"] == "table"
            else []
        )
        if len(cells) != len(expected_cells):
            raise ValueError("OCR cell coverage mismatch")
        cells_total += len(cells)
        if cells_total > MAX_CELLS:
            raise ValueError("OCR cell budget exceeded")
        for cell, (row, column, value) in zip(cells, expected_cells):
            gate.fields(cell, {"row", "column", "bbox", "crop_sha256", "text"})
            bounds = box(cell["bbox"], page["width"], page["height"])
            if (
                type(cell["row"]) is not int
                or type(cell["column"]) is not int
                or cell["row"] != row
                or cell["column"] != column
                or cell["text"] != value
                or not gate.sha_value(cell["crop_sha256"])
                or bounds[0] < region["bbox"][0]
                or bounds[1] < region["bbox"][1]
                or bounds[2] > region["bbox"][2]
                or bounds[3] > region["bbox"][3]
            ):
                raise ValueError("OCR cell content/location mismatch")
        for index, first in enumerate(cells):
            if any(overlap(first["bbox"], second["bbox"]) for second in cells[index + 1 :]):
                raise ValueError("overlapping OCR cells")
        if not isinstance(region["relations"], list) or len(region["relations"]) > MAX_REGIONS:
            raise ValueError("OCR relation budget exceeded")
        for relation in region["relations"]:
            gate.fields(relation, {"kind", "target"})
            if (
                not isinstance(relation["kind"], str)
                or relation["kind"] not in RELATIONS
                or not isinstance(relation["target"], str)
                or relation["target"] not in blocks
                or relation["target"] == key
                or (key, relation["kind"], relation["target"]) in edges
            ):
                raise ValueError("invalid/duplicate OCR relation")
            edges.append((key, relation["kind"], relation["target"]))
    if used_observations != set(observed) or [r["block_id"] for r in regions] != list(blocks):
        raise ValueError("OCR observation coverage/region order mismatch")
    positions = {key: n for n, key in enumerate(blocks)}
    adjacency: dict[str, list[str]] = {key: [] for key in blocks}
    for first, kind, target in edges:
        if kind == "continuation_of" and (
            positions[target] >= positions[first] or blocks[target]["page"] > blocks[first]["page"]
        ):
            raise ValueError("OCR continuation order invalid")
        adjacency[first].append(target)
    # Iterative traversal, bounded by regions and edges, rejects any relation cycle.
    ready = [key for key, values in adjacency.items() if not values]
    removed = set()
    while ready:
        item = ready.pop()
        if item in removed:
            continue
        removed.add(item)
        ready.extend(
            key
            for key, values in adjacency.items()
            if key not in removed and all(v in removed for v in values)
        )
    if len(removed) != len(blocks):
        raise ValueError("cyclic OCR relations")
    for number, page in page_map.items():
        local = [r for r in regions if r["page"] == number]
        for index, first in enumerate(local):
            if any(overlap(first["bbox"], second["bbox"]) for second in local[index + 1 :]):
                raise ValueError("overlapping OCR regions")
        raster = render_page(source, number, contract["runtime"])
        header = re.match(rb"P6\s+(\d+)\s+(\d+)\s+255\s", raster)
        if header is None:
            raise ValueError("unsupported OCR raster header")
        if (int(header[1]), int(header[2])) != (page["width"], page["height"]) or gate.digest(
            raster
        ) != page["raster_sha256"]:
            raise ValueError("original page raster identity mismatch")
        for region in local:
            if gate.digest(crop(raster, region["bbox"])) != region["crop_sha256"]:
                raise ValueError("original region crop identity mismatch")
            for cell in region["cells"]:
                if gate.digest(crop(raster, cell["bbox"])) != cell["crop_sha256"]:
                    raise ValueError("original cell crop identity mismatch")
    return {
        "schema": SCHEMA,
        "passed": True,
        "contract_sha256": gate.digest(raw),
        "source_sha256": gate.digest(source),
        "observation_sha256": gate.digest(observation_raw),
        "regions": regions,
        "pages": pages,
        "production_approval": False,
        "semantic_fidelity_proven": False,
        "transcription_accuracy_proven": False,
        "reviewer_authenticated": False,
        "ocr_execution_authenticated": False,
        "runtime_pin_scope": "Poppler executable hashes; full libraries/fonts/image not pinned",
        "limits": "Reference identity/declared inventory under trusted host approval; no independent proof of visual coverage or transcription truth.",
    }
