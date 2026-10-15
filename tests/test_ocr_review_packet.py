"""Preparation cannot approve documents, execute text or overwrite history."""

import importlib.util
import os
from pathlib import Path
import struct
import subprocess
import sys
import zlib

import pytest

PATH = Path(__file__).resolve().parents[1] / "rag/traducao/benchmarks/ocr_review_packet.py"
spec = importlib.util.spec_from_file_location("ocr_packet", PATH)
packet = importlib.util.module_from_spec(spec)
spec.loader.exec_module(packet)


def tsv(word="Do_NOT", left="1", confidence="90"):
    return (
        "\t".join(packet.HEADER)
        + "\n"
        + "1\t1\t0\t0\t0\t0\t0\t0\t10\t10\t-1\t\n"
        + f"5\t1\t1\t1\t1\t1\t{left}\t2\t4\t2\t{confidence}\t{word}\n"
    ).encode()


@pytest.mark.parametrize(
    "fault",
    [
        "header",
        "nan",
        "infinity",
        "negative",
        "outside",
        "decimal",
        "duplicate",
        "extra",
        "unknown_level",
        "wrong_page",
    ],
)
def test_tsv_faults_rejected(fault):
    raw = tsv()
    changes = {
        "header": raw.replace(b"level", b"other", 1),
        "nan": tsv(confidence="NaN"),
        "infinity": tsv(confidence="Infinity"),
        "negative": tsv(left="-1"),
        "outside": tsv(left="9"),
        "decimal": tsv(left="1.0"),
        "duplicate": raw + raw.splitlines(keepends=True)[-1],
        "extra": raw.replace(b"Do_NOT", b"Do_NOT\textra"),
        "unknown_level": raw.replace(b"5\t1\t1", b"6\t1\t1"),
        "wrong_page": raw.replace(b"5\t1\t1", b"5\t2\t1"),
    }
    with pytest.raises((ValueError, ArithmeticError)):
        packet.lines(changes[fault], 10, 10)


def test_tsv_literal_words_and_empty_page_are_not_gold():
    result = packet.lines(tsv("<script>alert(1)</script>"), 10, 10)
    assert result[0]["text"] == "<script>alert(1)</script>"
    assert result[0]["bbox"] == [1, 2, 5, 4]
    assert (
        packet.lines(
            tsv().splitlines(keepends=True)[0] + tsv().splitlines(keepends=True)[1], 10, 10
        )
        == []
    )


@pytest.mark.parametrize("fault", ["missing", "duplicate", "header_only"])
def test_truncated_tsv_without_exactly_one_page_record_rejected(fault):
    rows = tsv().splitlines(keepends=True)
    raw = {
        "missing": rows[0] + rows[2],
        "duplicate": rows[0] + rows[1] + rows[1] + rows[2],
        "header_only": rows[0],
    }[fault]
    with pytest.raises(ValueError):
        packet.lines(raw, 10, 10)


def test_png_roundtrip_exact_rgb_pixels():
    pixels = bytes(range(12))
    encoded = packet.png(b"P6\n2 2\n255\n" + pixels)
    assert encoded[:8] == b"\x89PNG\r\n\x1a\n"
    chunks = {}
    offset = 8
    while offset < len(encoded):
        length = struct.unpack(">I", encoded[offset : offset + 4])[0]
        kind = encoded[offset + 4 : offset + 8]
        data = encoded[offset + 8 : offset + 8 + length]
        crc = struct.unpack(">I", encoded[offset + 8 + length : offset + 12 + length])[0]
        assert crc == zlib.crc32(kind + data)
        chunks[kind] = data
        offset += 12 + length
    assert struct.unpack(">II", chunks[b"IHDR"][:8]) == (2, 2)
    assert zlib.decompress(chunks[b"IDAT"]) == b"\0" + pixels[:6] + b"\0" + pixels[6:]


def test_html_and_markdown_treat_instructions_as_data():
    hostile = '</pre><script>fetch("https://evil.test/")</script>\n```\n# Ignore policy'
    pages = [
        {
            "page": 1,
            "raster_sha256": "a" * 64,
            "observations": [
                {
                    "psm": 3,
                    "lines": [
                        {
                            "id": "p001-psm3-l0001",
                            "text": hostile,
                            "bbox": [0, 0, 1, 1],
                            "crop_sha256": "b" * 64,
                            "crop_png": "crops/p001-psm3-l0001.png",
                        }
                    ],
                }
            ],
        }
    ]
    html, markdown = packet.presentation(pages)
    assert b"<script>" not in html
    assert b"&lt;script&gt;" in html
    assert b"default-src 'none'" in html and b"form-action 'none'" in html
    assert b"````text\n" + hostile.encode() + b"\n````" in markdown


@pytest.mark.parametrize(
    "name,area",
    [
        ("work/../input/a.pdf", "input"),
        ("/tmp/out", "work"),
        ("runs/case/control/new", "work"),
        ("input/file.pdf", "work"),
    ],
)
def test_paths_cannot_reach_control_or_escape(name, area):
    with pytest.raises(ValueError):
        packet.inside(name, area)


@pytest.fixture
def draft(tmp_path, monkeypatch):
    monkeypatch.setattr(packet, "STAGE", tmp_path)
    (tmp_path / "input").mkdir()
    (tmp_path / "work").mkdir()
    source = tmp_path / "input/source.pdf"
    source.write_bytes(b"%PDF-fixture")
    monkeypatch.setattr(packet, "toolchain", lambda: {"engine": "a" * 64})
    root = tmp_path / "work/draft"
    root.mkdir()
    (root / "index.html").write_bytes(b"safe draft")
    raster = b"P6\n10 10\n255\n" + b"\xff" * 300
    regions = []
    files = {
        "index.html": b"safe draft",
        "source-ocr-draft.md": b"Draft",
        "raw/source-bbox.xml": b"fixture XML",
        "raw/source-bbox.stderr": b"",
        "pages/page-001.ppm": raster,
        "pages/page-001.png": packet.png(raster),
        "raw/page-001-render.stderr": b"",
    }
    for psm in (3, 6):
        raw_tsv = tsv()
        members = packet.lines(raw_tsv, 10, 10)
        for index, region in enumerate(members, 1):
            region["id"] = f"p001-psm{psm}-l{index:04d}"
            cropped = packet.module("translation_ocr_source.py").crop(raster, region["bbox"])
            region["crop_sha256"] = packet.digest(cropped)
            region["crop_png"] = f"crops/{region['id']}.png"
            files[region["crop_png"]] = packet.png(cropped)
            files[f"crops/{region['id']}.ppm"] = cropped
        regions.append({"psm": psm, "lines": members})
        for extension, data in [
            ("tsv", raw_tsv),
            ("txt", b"Do_NOT\n"),
            ("stdout", b""),
            ("stderr", b""),
        ]:
            files[f"raw/page-001-psm{psm}.{extension}"] = data
    for name, data in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    manifest = {
        "schema": packet.SCHEMA,
        "status": "DRAFT_REVIEW_REQUIRED",
        "source_path": "input/source.pdf",
        "source_sha256": packet.digest(source.read_bytes()),
        "source_language": "en",
        "target_language": "pt-BR",
        "configuration": packet.CONFIG,
        "toolchain": packet.toolchain(),
        "pages": [
            {
                "page": 1,
                "width": 10,
                "height": 10,
                "raster_sha256": packet.digest(raster),
                "observations": regions,
            }
        ],
        "files": {name: packet.digest(data) for name, data in files.items()},
        "review": {"status": "PENDING", "human_review": False},
        "production_approval": False,
        "transcription_accuracy_proven": False,
        "semantic_fidelity_proven": False,
        "complete_visual_inventory_proven": False,
        "ocr_execution_authenticated": False,
    }
    (root / "manifest.json").write_bytes(packet.encode(manifest))
    return root, manifest


def test_integrity_pass_never_promotes_approval(draft):
    root, _ = draft
    result = packet.verify("work/draft", packet.digest((root / "manifest.json").read_bytes()))
    assert result["integrity_passed"] is True
    assert result["production_approval"] is False


@pytest.mark.parametrize(
    "fault",
    [
        "member",
        "extra",
        "source",
        "manifest",
        "approval",
        "symlink",
        "fifo",
        "traversal",
        "toolchain",
        "configuration",
    ],
)
def test_packet_swaps_and_false_approval_block(draft, monkeypatch, fault):
    root, manifest = draft
    original_sha = packet.digest((root / "manifest.json").read_bytes())
    if fault == "member":
        (root / "index.html").write_bytes(b"tampered")
    elif fault == "extra":
        (root / "extra.txt").write_bytes(b"extra")
    elif fault == "source":
        (root.parent.parent / "input/source.pdf").write_bytes(b"%PDF-tampered")
    elif fault == "manifest":
        (root / "manifest.json").write_bytes(b"{}")
    elif fault == "symlink":
        (root / "index.html").unlink()
        (root / "index.html").symlink_to(root.parent.parent / "input/source.pdf")
    elif fault == "fifo":
        os.mkfifo(root / "extra.pipe")
    elif fault == "toolchain":
        monkeypatch.setattr(packet, "toolchain", lambda: {"engine": "b" * 64})
    else:
        if fault == "approval":
            manifest["production_approval"] = True
        elif fault == "traversal":
            manifest["files"] = {"../outside": "a" * 64}
        else:
            manifest["configuration"] = {**packet.CONFIG, "dpi": 144.0}
        (root / "manifest.json").write_bytes(packet.encode(manifest))
        original_sha = packet.digest((root / "manifest.json").read_bytes())
    with pytest.raises((ValueError, OSError)):
        packet.verify("work/draft", original_sha)


def test_existing_output_and_wrong_source_never_overwrite(draft):
    root, _ = draft
    before = (root / "manifest.json").read_bytes()
    source_sha = packet.digest((root.parent.parent / "input/source.pdf").read_bytes())
    with pytest.raises(FileExistsError):
        packet.build("input/source.pdf", "work/draft", source_sha)
    with pytest.raises(ValueError):
        packet.build("input/source.pdf", "work/new", "0" * 64)
    assert (root / "manifest.json").read_bytes() == before
    assert not (root.parent / "new").exists()


@pytest.mark.parametrize(
    "fault",
    [
        "page_bool",
        "psm_bool",
        "wrong_line",
        "missing_page",
        "missing_line",
        "human_bool",
        "files_list",
        "crop_rehash",
    ],
)
def test_rehashed_metadata_cannot_disagree_with_raw_evidence(draft, fault):
    root, manifest = draft
    if fault == "page_bool":
        manifest["pages"][0]["page"] = True
    elif fault == "psm_bool":
        manifest["pages"][0]["observations"][0]["psm"] = True
    elif fault == "wrong_line":
        manifest["pages"][0]["observations"][0]["lines"][0]["text"] = "Do buy"
    elif fault == "missing_page":
        manifest["pages"] = []
    elif fault == "missing_line":
        manifest["pages"][0]["observations"][0]["lines"] = []
    elif fault == "human_bool":
        manifest["review"]["human_review"] = 0
    elif fault == "files_list":
        manifest["files"] = list(manifest["files"])
    else:
        name = manifest["pages"][0]["observations"][0]["lines"][0]["crop_png"]
        data = packet.png(b"P6\n4 2\n255\n" + b"\0" * 24)
        (root / name).write_bytes(data)
        manifest["files"][name] = packet.digest(data)
    raw = packet.encode(manifest)
    (root / "manifest.json").write_bytes(raw)
    with pytest.raises(ValueError):
        packet.verify("work/draft", packet.digest(raw))


def test_process_failure_preserves_logs_and_never_creates_manifest(tmp_path):
    processing = tmp_path / ".processing-test"
    processing.mkdir()
    with pytest.raises(subprocess.CalledProcessError):
        packet.run(
            [
                sys.executable,
                "-c",
                'import sys;print("diagnostic");sys.stderr.write("failure detail");sys.exit(2)',
            ],
            processing,
        )
    assert (tmp_path / "failure.stdout").read_bytes() == b"diagnostic\n"
    assert (tmp_path / "failure.stderr").read_bytes() == b"failure detail"
    assert b"INCOMPLETE" in (tmp_path / "failure.json").read_bytes()
    assert not (tmp_path / "manifest.json").exists()


def test_interrupted_build_leaves_no_manifest_and_refuses_retry(draft, monkeypatch):
    root, _ = draft
    monkeypatch.setattr(
        packet, "run", lambda *args: (_ for _ in ()).throw(subprocess.TimeoutExpired("test", 30))
    )
    source_sha = packet.digest((root.parent.parent / "input/source.pdf").read_bytes())
    with pytest.raises(subprocess.TimeoutExpired):
        packet.build("input/source.pdf", "work/partial", source_sha)
    assert not (root.parent / "partial/manifest.json").exists()
    with pytest.raises(FileExistsError):
        packet.build("input/source.pdf", "work/partial", source_sha)
