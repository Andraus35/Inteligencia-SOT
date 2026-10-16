"""Owned synthetic originals; no book text and no claim of competent OCR gold."""

import copy
import importlib.util
from pathlib import Path
import struct
import sys
import zlib

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
fixtures = __import__("translation_artifact_stress")
sys.path.pop(0)

SPEC = importlib.util.spec_from_file_location(
    "projection_under_test", ROOT / "scripts/translation_ocr_projection.py"
)
p = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(p)
BASE = "rag/traducao/work/case"
OUTPUT = BASE + "/output"


def put(root, name, value):
    raw = value if isinstance(value, bytes) else p.encode(value)
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)
    return {"path": name, "sha256": p.digest(raw)}


@pytest.fixture
def case(tmp_path):
    source = fixtures.pdf([["Controlled source 12."]])
    composite = put(tmp_path, BASE + "/source.pdf", source)
    original = put(tmp_path, "rag/traducao/input/source.pdf", source)
    ocr, packet = p.module("translation_ocr_source.py"), p.packet_module()
    tools = ocr.checker().runtime()
    raster = ocr.render_page(source, 1, tools)
    width, height, _ = packet.ppm(raster)
    image = put(tmp_path, BASE + "/page.png", packet.png(raster))
    records = [{"id": "text-1", "type": "text", "text": "Controlled source 12.", "panel": 1}]
    primary = put(
        tmp_path,
        BASE + "/inventory.json",
        {
            "schema": "book-source-visual-inventory-draft-v1",
            "pages": [
                {
                    "original_pdf_page": 1,
                    "blocks": [{k: v for k, v in records[0].items() if k != "panel"}],
                }
            ],
        },
    )
    extension = put(
        tmp_path,
        BASE + "/extension.json",
        {"schema": "book-source-extension-draft-v1", "blocks": [], "marker_to_endnote": []},
    )
    blocks, _, _, aliases = p.group(records, [])
    seed = {
        "schema": "ocr-region-measurement-seeds-v1",
        "source_inventory": primary,
        "source_extension": extension,
        "source_composite_path": composite["path"],
        "source_composite_sha256": composite["sha256"],
        "runtime": tools,
        "pages": [
            {
                "page": 1,
                "source_part": 1,
                "source_pdf_local_page": 1,
                "source_path": original["path"],
                "source_sha256": original["sha256"],
                "image_path": image["path"],
                "image_sha256": image["sha256"],
                "width": width,
                "height": height,
                "raster_sha256": p.digest(raster),
            }
        ],
        "canonical_records": records,
        "alias_to_primary": aliases,
        "groups": blocks,
    }
    seed_binding = put(tmp_path, BASE + "/seed.json", seed)
    measurements = {
        "schema": "ocr-region-measurements-draft-v1",
        "seed_sha256": seed_binding["sha256"],
        "human_review": False,
        "gold_reference": False,
        "production_approval": False,
        "model_version": None,
        "examined_pages": [1],
        "groups": [
            {
                "id": "text-1",
                "page": 1,
                "bbox": [75, 75, 500, 110],
                "measurement_method": "Known synthetic text position",
            }
        ],
    }
    measurement_binding = put(tmp_path, BASE + "/measurements.json", measurements)
    return tmp_path, seed_binding, measurement_binding


def build(case):
    root, seed, measured = case
    return p.build(root, seed["path"], seed["sha256"], measured["path"], measured["sha256"], OUTPUT)


def repin(root, manifest, name, value):
    binding = put(root, OUTPUT + "/" + name, value)
    manifest["files"][name] = {
        "sha256": binding["sha256"],
        "bytes": (root / binding["path"]).stat().st_size,
    }
    put(root, OUTPUT + "/manifest.json", manifest)
    return p.digest(p.encode(manifest))


def test_real_poppler_tesseract_roundtrip_and_draft_production_refusal(case):
    result = build(case)
    root = case[0]
    assert result["coverage"] == {
        "pages": 1,
        "canonical_ids": 1,
        "primary_regions": 1,
        "incorporated_ids": 0,
    }
    assert p.verify(root, OUTPUT, p.digest(p.encode(result))) == result
    md = p.module("translation_markdown.py")
    contract_raw = (root / OUTPUT / "source-contract-draft.json").read_bytes()
    contract = md.parse(contract_raw)
    assert contract["schema"] == "translation-ocr-source-draft-v1"
    assert not any(contract["review"]["checks"].values())
    ocr = p.module("translation_ocr_source.py")
    # Actual production validator must refuse; never promote checks to force a pass.
    source = (root / BASE / "source.pdf").read_bytes()
    observation = (root / OUTPUT / "observations.json").read_bytes()
    manifest = {
        key: contract[key] for key in ("run_id", "plan_sha256", "source_sha256", "source_language")
    }
    with pytest.raises(ValueError, match="OCR source/run/plan/language/DPI/observation mismatch"):
        ocr.validate(contract_raw, p.digest(contract_raw), manifest, {}, source, observation)
    with pytest.raises(ValueError, match="overwrite"):
        build(case)


@pytest.mark.parametrize(
    "kind",
    [
        "source-text",
        "approval",
        "observation",
        "configuration",
        "lineage",
        "coverage",
        "extra",
        "missing",
        "symlink",
        "incomplete",
        "stale-tool",
        "old-seal",
    ],
)
def test_freshly_rehashed_forgery_and_incomplete_packages_refused(case, kind):
    manifest = build(case)
    root = case[0]
    trusted = p.digest(p.encode(manifest))
    md = p.module("translation_markdown.py")
    name = "source-contract-draft.json"
    value = md.parse((root / OUTPUT / name).read_bytes())
    if kind == "source-text":
        value["regions"][0]["text"] = "Fabricated 12."
    elif kind == "approval":
        value["review"]["checks"]["raster"] = True
    elif kind == "observation":
        name = "observations.json"
        value = md.parse((root / OUTPUT / name).read_bytes())
        value["regions"][0]["text"] = "Invented OCR"
    elif kind == "configuration":
        name, value = "configuration.json", {**p.CONFIG, "psm": 3}
    elif kind == "lineage":
        name = "projection.json"
        value = md.parse((root / OUTPUT / name).read_bytes())
        value["lineage"][0]["canonical_text"] = "Changed source"
    elif kind == "coverage":
        manifest["coverage"]["canonical_ids"] = 999
    elif kind in {"extra", "incomplete"}:
        put(root, OUTPUT + "/" + ("extra.txt" if kind == "extra" else "_INCOMPLETE"), b"new")
    elif kind == "missing":
        (root / OUTPUT / "raw/text-1.txt").unlink()
    elif kind == "symlink":
        path = root / OUTPUT / "raw/text-1.txt"
        path.unlink()
        path.symlink_to(root / BASE / "seed.json")
    elif kind == "stale-tool":
        manifest["tools"]["helper_sha256"] = "0" * 64
    elif kind == "old-seal":
        put(root, OUTPUT + "/manifest.json", {**manifest, "human_review": True})
    if kind in {"source-text", "approval", "observation", "configuration", "lineage"}:
        trusted = repin(root, manifest, name, value)
    elif kind in {"coverage", "stale-tool"}:
        trusted = put(root, OUTPUT + "/manifest.json", manifest)["sha256"]
    with pytest.raises((ValueError, OSError)):
        p.verify(root, OUTPUT, trusted)


def hierarchy():
    records = [
        {"id": "figure-1", "type": "figure", "text": None, "panel": 1},
        {
            "id": "label-1",
            "type": "figure_label",
            "text": "Axis 10",
            "parent_figure": "figure-1",
            "panel": 1,
        },
        {
            "id": "caption-num",
            "type": "caption_number",
            "text": "1.1",
            "parent_figure": "figure-1",
            "panel": 1,
        },
        {
            "id": "caption-1",
            "type": "caption",
            "text": "Synthetic",
            "parent_figure": "figure-1",
            "panel": 1,
        },
        {"id": "paragraph", "type": "text", "text": "Clause¹", "panel": 1},
        {
            "id": "marker-1",
            "type": "note_marker",
            "text": "1",
            "occurrence_in": "paragraph",
            "panel": 1,
        },
        {
            "id": "note-1",
            "type": "endnote",
            "text": "1. Note",
            "referenced_marker_id": "marker-1",
            "panel": 2,
        },
        {
            "id": "note-cont",
            "type": "endnote_continuation",
            "text": "continued",
            "referenced_marker_id": "marker-1",
            "continues_from": "note-1",
            "panel": 3,
        },
    ]
    return records, [{"marker_id": "marker-1", "note_body_ids": ["note-1", "note-cont"]}]


def test_hierarchical_grouping_preserves_all_ids_glyph_offsets_and_relations():
    records, mapping = hierarchy()
    blocks, lineage, edges, aliases = p.group(records, mapping)
    assert len(blocks) == 5 and len(lineage) == 8
    assert blocks[1]["text"] == "1.1\nSynthetic"
    marker = next(item for item in lineage if item["canonical_id"] == "marker-1")
    assert marker["canonical_text"] == "1" and marker["embedded_glyph"] == "¹"
    assert marker["start"] == 6 and marker["end"] == 7
    assert aliases["label-1"] == "figure-1"
    assert ("note-cont", "continuation_of", "note-1") in edges
    assert ("note-cont", "note_of", "paragraph") in edges


@pytest.mark.parametrize(
    "kind",
    [
        "duplicate",
        "unknown-type",
        "empty-figure",
        "orphan-label",
        "orphan-caption",
        "orphan-marker",
        "wrong-page",
        "missing-glyph",
        "repeated-glyph",
        "unmapped-note",
        "duplicate-note",
        "reverse-continuation",
        "relation-cycle",
    ],
)
def test_hierarchy_ambiguities_never_silently_flatten(kind):
    records, mapping = hierarchy()
    if kind == "duplicate":
        records.append(copy.deepcopy(records[0]))
    elif kind == "unknown-type":
        records[4]["type"] = "table"
    elif kind == "empty-figure":
        records.pop(1)
    elif kind == "orphan-label":
        records[1]["parent_figure"] = "missing"
    elif kind == "orphan-caption":
        records[3]["parent_figure"] = "paragraph"
    elif kind == "orphan-marker":
        records[5]["occurrence_in"] = "missing"
    elif kind == "wrong-page":
        records[1]["panel"] = 2
    elif kind == "missing-glyph":
        records[4]["text"] = "Clause"
    elif kind == "repeated-glyph":
        records[4]["text"] += "¹"
    elif kind == "unmapped-note":
        mapping.clear()
    elif kind == "duplicate-note":
        mapping[0]["note_body_ids"].append("note-1")
    elif kind == "reverse-continuation":
        records[6]["continues_from"] = "note-cont"
    elif kind == "relation-cycle":
        records[4]["continues_from"] = "note-cont"
    with pytest.raises(ValueError):
        p.group(records, mapping)


@pytest.mark.parametrize(
    "kind", ["overlap", "outside", "zero", "bool", "approval", "omitted", "version", "page"]
)
def test_measurement_mutations_refused(kind):
    blocks = [{"id": "a", "page": 1}, {"id": "b", "page": 1}]
    data = {
        "schema": "ocr-region-measurements-draft-v1",
        "human_review": False,
        "production_approval": False,
        "gold_reference": False,
        "model_version": None,
        "examined_pages": [1],
        "groups": [
            {"id": "a", "page": 1, "bbox": [0, 0, 10, 10], "measurement_method": "fixture"},
            {"id": "b", "page": 1, "bbox": [10, 0, 20, 10], "measurement_method": "fixture"},
        ],
    }
    if kind == "overlap":
        data["groups"][1]["bbox"][0] = 9
    elif kind == "outside":
        data["groups"][1]["bbox"][2] = 21
    elif kind == "zero":
        data["groups"][1]["bbox"][2] = 10
    elif kind == "bool":
        data["groups"][0]["bbox"][0] = False
    elif kind == "approval":
        data["human_review"] = True
    elif kind == "omitted":
        data["groups"].pop()
    elif kind == "version":
        data["model_version"] = "fabricated"
    elif kind == "page":
        data["examined_pages"] = []
    with pytest.raises(ValueError):
        p.geometry(blocks, data, [{"page": 1, "width": 20, "height": 20}])


@pytest.mark.parametrize("flag", range(5))
def test_lossless_png_inverse_filters(flag):
    def chunk(kind, raw):
        return struct.pack(">I", len(raw)) + kind + raw + struct.pack(">I", zlib.crc32(kind + raw))

    rows = [bytes([1, 200, 45, 9, 3, 255]), bytes([100, 0, 44, 92, 180, 3])]
    filtered = bytearray()
    for y, row in enumerate(rows):
        filtered.append(flag)
        for x, value in enumerate(row):
            a = row[x - 3] if x >= 3 else 0
            b = rows[y - 1][x] if y else 0
            c = rows[y - 1][x - 3] if y and x >= 3 else 0
            pred = 0
            if flag == 1:
                pred = a
            elif flag == 2:
                pred = b
            elif flag == 3:
                pred = (a + b) // 2
            elif flag == 4:
                estimate = a + b - c
                pred = min([a, b, c], key=lambda v: abs(estimate - v))
            filtered.append((value - pred) % 256)
    raw = (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", 2, 2, 8, 2, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(filtered))
        + chunk(b"IEND", b"")
    )
    assert p.decode_png(raw) == (2, 2, b"".join(rows))
    corrupt = bytearray(raw)
    corrupt[-1] ^= 1
    with pytest.raises(ValueError):
        p.decode_png(bytes(corrupt))


@pytest.mark.parametrize(
    "kind",
    ["unresolved", "contradictory", "ambiguous-external", "internal-valid", "external-valid"],
)
def test_outgoing_continuation_requires_unique_consistent_reciprocal_source(kind):
    records = [
        {"id": "one", "type": "text", "panel": 1, "text": "Start", "continues_to": "two"},
        {"id": "two", "type": "text", "panel": 2, "text": "End", "continues_from": "one"},
    ]
    if kind == "unresolved":
        records = records[:1]
        records[0]["continues_to"] = "outside_sample"
    elif kind == "contradictory":
        records[1]["id"] = "three"
        records.append({"id": "two", "type": "text", "panel": 2, "text": "Other"})
    elif kind == "ambiguous-external":
        records[0]["continues_to"] = "outside_sample"
        records.append(
            {"id": "three", "type": "text", "panel": 3, "text": "Other", "continues_from": "one"}
        )
    elif kind == "external-valid":
        records[0]["continues_to"] = "outside_sample"
    if kind.endswith("valid"):
        _, _, edges, _ = p.group(records, [])
        assert edges == [("two", "continuation_of", "one")]
    else:
        with pytest.raises(ValueError):
            p.group(records, [])


@pytest.mark.parametrize(
    "kind",
    [
        "stale-seed",
        "stale-measurement",
        "tampered-original",
        "altered-image",
        "blank-crop",
        "part-html",
        "bool-dimension",
    ],
)
def test_source_provenance_and_visual_input_mutations_stop_build(case, kind):
    root, seed, measured = case
    md = p.module("translation_markdown.py")
    seed_data = md.parse((root / seed["path"]).read_bytes())
    if kind == "stale-seed":
        (root / seed["path"]).write_bytes(b"{}")
    elif kind == "stale-measurement":
        (root / measured["path"]).write_bytes(b"{}")
    elif kind == "tampered-original":
        (root / seed_data["pages"][0]["source_path"]).write_bytes(fixtures.pdf([["Different 12."]]))
    elif kind == "altered-image":
        page = seed_data["pages"][0]
        image = p.packet_module().png(
            p.module("translation_ocr_source.py").render_page(
                fixtures.pdf([["Different"]]), 1, seed_data["runtime"]
            )
        )
        page["image_sha256"] = put(root, page["image_path"], image)["sha256"]
    elif kind == "blank-crop":
        data = md.parse((root / measured["path"]).read_bytes())
        data["groups"][0]["bbox"] = [0, 0, 20, 20]
        measured.update(put(root, measured["path"], data))
    elif kind == "part-html":
        seed_data["pages"][0]["source_part"] = "<script>injected</script>"
    elif kind == "bool-dimension":
        seed_data["pages"][0]["width"] = True
    if kind in {"altered-image", "part-html", "bool-dimension"}:
        seed.update(put(root, seed["path"], seed_data))
        data = md.parse((root / measured["path"]).read_bytes())
        data["seed_sha256"] = seed["sha256"]
        measured.update(put(root, measured["path"], data))
    with pytest.raises((ValueError, OSError)):
        build(case)
    assert not (root / OUTPUT).exists()
