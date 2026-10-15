"""Local OCR preparation only. Never creates reviewed references or approval."""

from __future__ import annotations

import argparse
import csv
from decimal import Decimal
import hashlib
import html
import io
import json
from math import isfinite
from pathlib import Path
import re
import struct
import subprocess
import sys
import tempfile
from types import ModuleType
from typing import Any
import xml.etree.ElementTree as ET
import zlib

STAGE = Path(__file__).resolve().parents[1]
REPO = STAGE.parents[1]
ENGINE = Path("/usr/bin/tesseract")
DATA = Path("/usr/share/tesseract-ocr/5/tessdata")
SCHEMA = "ocr-review-packet-draft-v1"
CONFIG: dict[str, Any] = {
    "language": "eng",
    "psm": [3, 6],
    "dpi": 144,
    "threads": 2,
    "create_txt": True,
    "create_tsv": True,
}
HEADER = (
    "level page_num block_num par_num line_num word_num left top width height conf text".split()
)
MAX_PACKET_BYTES = 200_000_000


def module(name):
    path = REPO / "scripts" / name
    result = ModuleType(name[:-3])
    result.__file__ = str(path)
    exec(compile(path.read_bytes(), str(path), "exec"), result.__dict__)
    return result


def encode(value):
    return (
        json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False) + "\n"
    ).encode()


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def inside(relative, area):
    path = Path(relative)
    if path.is_absolute() or not path.parts or any(p in (".", "..") for p in path.parts):
        raise ValueError("invalid relative path")
    current = STAGE
    for part in path.parts:
        current /= part
        if current.is_symlink():
            raise ValueError("symlink path forbidden")
    if not current.is_relative_to(STAGE / area):
        raise ValueError("path outside admitted area")
    return current


def toolchain():
    gate = module("translation_artifact_gate.py")
    return {
        **{
            str(p): digest(gate.bounded_read(p, 50_000_000))
            for p in [ENGINE, DATA / "eng.traineddata", *gate.TOOLS.values()]
        },
        "configuration": digest(encode(CONFIG)),
        "helper": digest(Path(__file__).read_bytes()),
        "ocr_helpers": digest((REPO / "scripts/translation_ocr_source.py").read_bytes()),
        "artifact_helpers": digest((REPO / "scripts/translation_artifact_gate.py").read_bytes()),
    }


def run(command, work):
    gate = module("translation_artifact_gate.py")
    with tempfile.TemporaryFile(dir=work) as out, tempfile.TemporaryFile(dir=work) as err:
        try:
            subprocess.run(
                command,
                stdout=out,
                stderr=err,
                check=True,
                timeout=30,
                env={
                    "PATH": "/usr/bin",
                    "LC_ALL": "C",
                    "TZ": "UTC",
                    "TMPDIR": str(work),
                    "OMP_THREAD_LIMIT": "2",
                },
                preexec_fn=gate.subprocess_limits,
            )
        except subprocess.SubprocessError as error:
            truncated = max(out.tell(), err.tell()) > 8_000_000
            for name, stream in [("stdout", out), ("stderr", err)]:
                stream.seek(0)
                with (work.parent / f"failure.{name}").open("xb") as log:
                    log.write(stream.read(8_000_000))
            with (work.parent / "failure.json").open("xb") as log:
                log.write(
                    encode(
                        {
                            "status": "INCOMPLETE",
                            "error_type": type(error).__name__,
                            "logs_truncated": truncated,
                            "production_approval": False,
                        }
                    )
                )
            raise
        if max(out.tell(), err.tell()) > 8_000_000:
            raise ValueError("process output budget exceeded")
        out.seek(0)
        err.seek(0)
        return out.read(), err.read()


def ppm(raw):
    ocr = module("translation_ocr_source.py")
    ocr.crop(raw, [0, 0, 1, 1])
    match = re.match(rb"P6\s+(\d+)\s+(\d+)\s+255\s", raw)
    if match is None:
        raise ValueError("invalid PPM header")
    return int(match[1]), int(match[2]), raw[match.end() :]


def png(raw):
    width, height, pixels = ppm(raw)

    def chunk(kind, value):
        return (
            struct.pack(">I", len(value))
            + kind
            + value
            + struct.pack(">I", zlib.crc32(kind + value))
        )

    filtered = b"".join(b"\0" + pixels[y * width * 3 : (y + 1) * width * 3] for y in range(height))
    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(filtered))
        + chunk(b"IEND", b"")
    )


def lines(raw, width, height):
    if len(raw) > 2_000_000:
        raise ValueError("TSV byte budget exceeded")
    reader = csv.reader(io.StringIO(raw.decode("utf-8")), delimiter="\t", quoting=csv.QUOTE_NONE)
    if next(reader, None) != HEADER:
        raise ValueError("invalid TSV header")
    grouped: dict[tuple[int, int, int], list[dict[str, Any]]] = {}
    seen = set()
    page_rows = 0
    for index, row in enumerate(reader):
        if index >= 50_000 or len(row) != 12:
            raise ValueError("TSV row budget/shape mismatch")
        if any(not re.fullmatch(r"[0-9]+", v) for v in row[:10]):
            raise ValueError("invalid TSV integer")
        level, page, block, para, line, word, left, top, w, h = map(int, row[:10])
        confidence = Decimal(row[10])
        if not confidence.is_finite() or not -1 <= confidence <= 100:
            raise ValueError("invalid TSV confidence")
        if not 1 <= level <= 5 or page != 1 or left + w > width or top + h > height:
            raise ValueError("invalid TSV location")
        if level == 1:
            page_rows += 1
            if index != 0 or page_rows != 1 or (left, top, w, h) != (0, 0, width, height):
                raise ValueError("TSV page/raster mismatch")
        if level != 5 or not row[11].strip():
            continue
        identity = (block, para, line, word)
        if min(identity) <= 0 or identity in seen or w == 0 or h == 0:
            raise ValueError("invalid/duplicate TSV word")
        seen.add(identity)
        key = (block, para, line)
        grouped.setdefault(key, []).append(
            {
                "word": word,
                "bbox": [left, top, left + w, top + h],
                "text": row[11],
                "confidence": row[10],
            }
        )
    if page_rows != 1:
        raise ValueError("TSV page record missing")
    if len(grouped) > 2048:
        raise ValueError("OCR line budget exceeded")
    result = []
    for key, words in grouped.items():
        if [w["word"] for w in words] != sorted(w["word"] for w in words):
            raise ValueError("TSV word order mismatch")
        boxes = [w["bbox"] for w in words]
        result.append(
            {
                "group": list(key),
                "bbox": [
                    min(b[0] for b in boxes),
                    min(b[1] for b in boxes),
                    max(b[2] for b in boxes),
                    max(b[3] for b in boxes),
                ],
                "text": " ".join(w["text"] for w in words),
                "words": words,
            }
        )
    return result


def presentation(pages):
    markup = [
        '<!doctype html><meta charset="utf-8">',
        "<meta http-equiv=\"Content-Security-Policy\" content=\"default-src 'none'; img-src 'self'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'\">",
        "<title>Rascunho OCR para revisão</title>",
        "<style>body{font:16px sans-serif;max-width:1100px;margin:auto;padding:24px}img{max-width:100%}pre{white-space:pre-wrap}article{border:1px solid #aaa;padding:12px;margin:12px 0}</style>",
        "<h1>Rascunho OCR — revisão pendente</h1><p>Texto gerado automaticamente. Examine a página inteira: linhas podem omitir figuras/notas ou misturar colunas. PSM3/6 são configurações do mesmo motor, sem consenso de significado. Não é referência aprovada.</p>",
    ]
    markdown = [
        "# Rascunho OCR — revisão pendente",
        "Origem é o PDF; Markdown é derivado. Agrupamento segue TSV; espaços entre palavras são inseridos. Não é gold nem inventário completo.",
    ]
    for page in pages:
        number = page["page"]
        markup.append(
            f'<h2>Página física {number}</h2><img src="pages/page-{number:03d}.png" alt="Página física {number}">'
        )
        markdown.append(f"\n## Página física {number}\nRaster SHA256: {page['raster_sha256']}")
        for observation in page["observations"]:
            psm = observation["psm"]
            markup.append(f"<h3>Tesseract PSM {psm}</h3>")
            markdown.append(f"\n### Tesseract PSM {psm}")
            for region in observation["lines"]:
                key = region["id"]
                text = region["text"]
                markup.append(
                    f'<article id="{key}"><b>{key}</b> bbox {region["bbox"]}<br><img src="{region["crop_png"]}" alt="Recorte {key}"><pre>{html.escape(text)}</pre></article>'
                )
                fence = "`" * max(3, 1 + max((len(s) for s in re.findall(r"`+", text)), default=0))
                markdown.append(
                    f"\n{key}; bbox={region['bbox']}; crop SHA256={region['crop_sha256']}\n{fence}text\n{text}\n{fence}"
                )
    return "\n".join(markup).encode(), "\n\n".join(markdown).encode()


def build(source_relative, output_relative, expected_sha256):
    gate = module("translation_artifact_gate.py")
    ocr = module("translation_ocr_source.py")
    source = inside(source_relative, "input")
    output = inside(output_relative, "work")
    raw = gate.bounded_read(source, gate.MAX_BYTES)
    if (
        not gate.sha_value(expected_sha256)
        or digest(raw) != expected_sha256
        or not raw.startswith(b"%PDF-")
    ):
        raise ValueError("source PDF/digest mismatch")
    if source.suffix.lower() != ".pdf":
        raise ValueError("source must be a PDF in input")
    pinned = toolchain()
    output.mkdir(mode=0o700, parents=False, exist_ok=False)
    files = {}
    total_bytes = 0

    def save(name, data):
        nonlocal total_bytes
        total_bytes += len(data)
        if total_bytes > MAX_PACKET_BYTES or len(data) > 12_000_100:
            raise ValueError("packet byte budget exceeded")
        path = output / name
        path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        with path.open("xb") as stream:
            stream.write(data)
        files[name] = digest(data)

    pages = []
    with tempfile.TemporaryDirectory(prefix=".processing-", dir=output) as temporary:
        work = Path(temporary)
        frozen = work / "source.pdf"
        frozen.write_bytes(raw)
        xml, error = run(["/usr/bin/pdftotext", "-bbox", str(frozen), "-"], work)
        save("raw/source-bbox.xml", xml)
        save("raw/source-bbox.stderr", error)
        physical = ET.fromstring(re.sub(rb"<!DOCTYPE[^>]*>", b"", xml)).findall(".//{*}page")
        if not 1 <= len(physical) <= 8:
            raise ValueError("preparation PDF page budget exceeded")
        for number, physical_page in enumerate(physical, 1):
            if not all(
                isfinite(float(physical_page.attrib[k]))
                and 0 < float(physical_page.attrib[k]) <= 1000
                for k in ("width", "height")
            ):
                raise ValueError("source dimensions outside render budget")
            prefix = work / "page"
            _, error = run(
                [
                    "/usr/bin/pdftoppm",
                    "-f",
                    str(number),
                    "-l",
                    str(number),
                    "-r",
                    "144",
                    "-singlefile",
                    str(frozen),
                    str(prefix),
                ],
                work,
            )
            raster = gate.bounded_read(prefix.with_suffix(".ppm"), 12_000_100)
            width, height, _ = ppm(raster)
            save(f"pages/page-{number:03d}.ppm", raster)
            save(f"pages/page-{number:03d}.png", png(raster))
            save(f"raw/page-{number:03d}-render.stderr", error)
            page = {
                "page": number,
                "width": width,
                "height": height,
                "raster_sha256": digest(raster),
                "observations": [],
            }
            for psm in CONFIG["psm"]:
                engine_prefix = work / f"ocr-{psm}"
                stdout, stderr = run(
                    [
                        str(ENGINE),
                        str(prefix.with_suffix(".ppm")),
                        str(engine_prefix),
                        "--tessdata-dir",
                        str(DATA),
                        "-l",
                        "eng",
                        "--psm",
                        str(psm),
                        "--dpi",
                        "144",
                        "-c",
                        "tessedit_create_txt=1",
                        "-c",
                        "tessedit_create_tsv=1",
                    ],
                    work,
                )
                tsv = gate.bounded_read(engine_prefix.with_suffix(".tsv"), 2_000_000)
                for extension, data in [
                    ("txt", gate.bounded_read(engine_prefix.with_suffix(".txt"), 2_000_000)),
                    ("tsv", tsv),
                    ("stdout", stdout),
                    ("stderr", stderr),
                ]:
                    save(f"raw/page-{number:03d}-psm{psm}.{extension}", data)
                regions = lines(tsv, width, height)
                for index, region in enumerate(regions, 1):
                    region["id"] = f"p{number:03d}-psm{psm}-l{index:04d}"
                    cropped = ocr.crop(raster, region["bbox"])
                    region["crop_sha256"] = digest(cropped)
                    region["crop_png"] = f"crops/{region['id']}.png"
                    save(f"crops/{region['id']}.ppm", cropped)
                    save(region["crop_png"], png(cropped))
                page["observations"].append({"psm": psm, "lines": regions})
            pages.append(page)
    if toolchain() != pinned or gate.bounded_read(source, gate.MAX_BYTES) != raw:
        raise ValueError("source/toolchain changed during preparation")
    document, markdown = presentation(pages)
    save("index.html", document)
    save("source-ocr-draft.md", markdown)
    manifest = {
        "schema": SCHEMA,
        "status": "DRAFT_REVIEW_REQUIRED",
        "source_path": source_relative,
        "source_sha256": expected_sha256,
        "source_language": "en",
        "target_language": "pt-BR",
        "configuration": CONFIG,
        "toolchain": pinned,
        "pages": pages,
        "files": files,
        "review": {"status": "PENDING", "human_review": False},
        "production_approval": False,
        "transcription_accuracy_proven": False,
        "semantic_fidelity_proven": False,
        "complete_visual_inventory_proven": False,
        "ocr_execution_authenticated": False,
    }
    manifest_raw = encode(manifest)
    if len(manifest_raw) > 8_000_000 or total_bytes + len(manifest_raw) > MAX_PACKET_BYTES:
        raise ValueError("manifest byte budget exceeded")
    with (output / "manifest.json").open("xb") as stream:
        stream.write(manifest_raw)
    return {
        "output": str(output),
        "manifest_sha256": digest(encode(manifest)),
        "pages": len(pages),
        "lines": sum(len(o["lines"]) for p in pages for o in p["observations"]),
        "production_approval": False,
    }


def verify(output_relative, expected_manifest_sha256):
    gate = module("translation_artifact_gate.py")
    output = inside(output_relative, "work")
    raw = gate.bounded_read(output / "manifest.json", 8_000_000)
    if not gate.sha_value(expected_manifest_sha256) or digest(raw) != expected_manifest_sha256:
        raise ValueError("packet manifest digest mismatch")
    manifest = gate.parse(raw)
    gate.fields(
        manifest,
        {
            "schema",
            "status",
            "source_path",
            "source_sha256",
            "source_language",
            "target_language",
            "configuration",
            "toolchain",
            "pages",
            "files",
            "review",
            "production_approval",
            "transcription_accuracy_proven",
            "semantic_fidelity_proven",
            "complete_visual_inventory_proven",
            "ocr_execution_authenticated",
        },
    )
    gate.fields(manifest["review"], {"status", "human_review"})
    if (
        manifest["review"]["status"] != "PENDING"
        or manifest["review"]["human_review"] is not False
        or not isinstance(manifest["files"], dict)
        or not 1 <= len(manifest["files"]) <= 66_000
        or not all(isinstance(k, str) and gate.sha_value(v) for k, v in manifest["files"].items())
        or manifest["source_language"] != "en"
        or manifest["target_language"] != "pt-BR"
    ):
        raise ValueError("packet review/file inventory invalid")
    if (
        manifest["schema"] != SCHEMA
        or manifest["status"] != "DRAFT_REVIEW_REQUIRED"
        or any(
            manifest[k] is not False
            for k in (
                "production_approval",
                "transcription_accuracy_proven",
                "semantic_fidelity_proven",
                "complete_visual_inventory_proven",
                "ocr_execution_authenticated",
            )
        )
        or manifest["review"] != {"status": "PENDING", "human_review": False}
    ):
        raise ValueError("packet cannot be an approved reference")
    source = inside(manifest["source_path"], "input")
    if (
        digest(gate.bounded_read(source, gate.MAX_BYTES)) != manifest["source_sha256"]
        or toolchain() != manifest["toolchain"]
        or encode(manifest["configuration"]) != encode(CONFIG)
    ):
        raise ValueError("packet source/toolchain mismatch")
    actual = set()
    for path in output.rglob("*"):
        if path.is_symlink():
            raise ValueError("packet symlink forbidden")
        if path.is_file():
            actual.add(path.relative_to(output).as_posix())
        elif not path.is_dir():
            raise ValueError("special packet member forbidden")
    if actual != set(manifest["files"]) | {"manifest.json"}:
        raise ValueError("packet file inventory mismatch")
    total = len(raw)
    for name, expected in manifest["files"].items():
        if not re.fullmatch(
            r"(?:pages|crops|raw)/[A-Za-z0-9_.-]+|index.html|source-ocr-draft.md", name
        ):
            raise ValueError("unsafe packet member")
        data = gate.bounded_read(output / name, 12_000_100)
        total += len(data)
        if total > MAX_PACKET_BYTES or digest(data) != expected:
            raise ValueError("packet member budget/digest mismatch")
    ocr = module("translation_ocr_source.py")
    if not isinstance(manifest["pages"], list) or not 1 <= len(manifest["pages"]) <= 8:
        raise ValueError("packet page inventory invalid")
    expected_files = {
        "raw/source-bbox.xml",
        "raw/source-bbox.stderr",
        "index.html",
        "source-ocr-draft.md",
    }
    for number, page in enumerate(manifest["pages"], 1):
        gate.fields(page, {"page", "width", "height", "raster_sha256", "observations"})
        if type(page["page"]) is not int or page["page"] != number:
            raise ValueError("packet page order invalid")
        raster_path = f"pages/page-{number:03d}.ppm"
        image_path = f"pages/page-{number:03d}.png"
        expected_files.update({raster_path, image_path, f"raw/page-{number:03d}-render.stderr"})
        raster = gate.bounded_read(output / raster_path, 12_000_100)
        width, height, _ = ppm(raster)
        if (
            type(page["width"]) is not int
            or type(page["height"]) is not int
            or (page["width"], page["height"]) != (width, height)
            or page["raster_sha256"] != digest(raster)
            or gate.bounded_read(output / image_path, 12_000_100) != png(raster)
        ):
            raise ValueError("packet raster/PNG identity mismatch")
        if not isinstance(page["observations"], list) or len(page["observations"]) != 2:
            raise ValueError("packet OCR configuration inventory invalid")
        for psm, observation in zip(CONFIG["psm"], page["observations"], strict=True):
            gate.fields(observation, {"psm", "lines"})
            if type(observation["psm"]) is not int or observation["psm"] != psm:
                raise ValueError("packet PSM identity mismatch")
            for extension in ("txt", "tsv", "stdout", "stderr"):
                expected_files.add(f"raw/page-{number:03d}-psm{psm}.{extension}")
            regenerated = lines(
                gate.bounded_read(output / f"raw/page-{number:03d}-psm{psm}.tsv", 2_000_000),
                width,
                height,
            )
            for index, region in enumerate(regenerated, 1):
                region["id"] = f"p{number:03d}-psm{psm}-l{index:04d}"
                cropped = ocr.crop(raster, region["bbox"])
                region["crop_sha256"] = digest(cropped)
                region["crop_png"] = f"crops/{region['id']}.png"
                region_ppm = f"crops/{region['id']}.ppm"
                expected_files.update({region_ppm, region["crop_png"]})
                if gate.bounded_read(
                    output / region_ppm, 12_000_100
                ) != cropped or gate.bounded_read(output / region["crop_png"], 12_000_100) != png(
                    cropped
                ):
                    raise ValueError("packet crop identity mismatch")
            if encode(regenerated) != encode(observation["lines"]):
                raise ValueError("packet TSV/region metadata mismatch")
    if set(manifest["files"]) != expected_files:
        raise ValueError("packet declared artifact coverage mismatch")
    if (
        toolchain() != manifest["toolchain"]
        or digest(gate.bounded_read(source, gate.MAX_BYTES)) != manifest["source_sha256"]
    ):
        raise ValueError("packet source/toolchain changed during verification")
    return {
        "integrity_passed": True,
        "files": len(actual),
        "pages": len(manifest["pages"]),
        "production_approval": False,
        "semantic_fidelity_proven": False,
        "limits": "Draft byte identity, not visual completeness, competent review or authenticated OCR execution.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("build")
    p.add_argument("--source", required=True)
    p.add_argument("--source-sha256", required=True)
    p.add_argument("--output", required=True)
    p = sub.add_parser("verify")
    p.add_argument("--output", required=True)
    p.add_argument("--manifest-sha256", required=True)
    args = parser.parse_args()
    try:
        result = (
            build(args.source, args.output, args.source_sha256)
            if args.command == "build"
            else verify(args.output, args.manifest_sha256)
        )
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except (
        ValueError,
        OSError,
        KeyError,
        TypeError,
        ArithmeticError,
        ET.ParseError,
        subprocess.SubprocessError,
    ) as error:
        print(f"BLOCKED: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
