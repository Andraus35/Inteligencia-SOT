"""Local draft export, with exact reconstruction and a real Pandoc text round trip.

This is a host helper, not a production approval gate or translation engine.
Hashes identify bytes; they do not authenticate reviewers or certify semantics.
"""

from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import string
import struct
import subprocess
import sys
import zlib

PROFILE = "translation-markdown-draft-v1"
READER = "markdown-smart-implicit_figures+pipe_tables+raw_html+footnotes+tex_math_dollars"
TEXT_TYPES = {
    "chapter_header",
    "title",
    "text",
    "section_title",
    "subsection_title",
    "running_header",
    "header_page_number",
    "footer_page_number",
    "note_marker",
    "figure_label",
    "caption_number",
    "caption",
    "display_rule",
    "endnote",
    "endnote_continuation",
    "text_continuation",
}
RELATIONS = {
    "continues_from",
    "continues_to",
    "endnote_body_ids",
    "extension_continues_from",
    "extension_continues_to",
    "note_markers",
    "occurrence_in",
    "parent_figure",
    "referenced_marker_id",
    "references",
}
FLAGS = (
    "human_review",
    "gold_reference",
    "production_approval",
    "corpus_approval",
    "complete_for_production",
)
MAX_JSON = 5_000_000
MAX_ASSET = 8_000_000
MAX_TOTAL = 64_000_000
MAX_BLOCKS = 1000
MD_NAME = "parte-1.pt-BR.md"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def encode(value):
    return (
        json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False) + "\n"
    ).encode("utf-8")


def parse(raw):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result, "Duplicate JSON key")
            result[key] = value
        return result

    def invalid(value):
        raise ValueError("Non-finite JSON")

    value = json.loads(raw.decode("utf-8"), object_pairs_hook=unique, parse_constant=invalid)
    encode(value)  # Reject escaped lone surrogates too.
    return value


def sha(value):
    return isinstance(value, str) and re.fullmatch(r"[a-f0-9]{64}", value) is not None


def text(value):
    return (
        isinstance(value, str)
        and 0 < len(value.strip()) <= 100_000
        and all(ord(c) >= 32 or c in "\n\r\t" for c in value)
    )


def local(root, relative, area="rag/traducao/work", missing=False):
    require(isinstance(relative, str) and "\\" not in relative, "Invalid local path")
    parts = relative.split("/")
    require(
        all(p not in ("", ".", "..") and all(ord(c) >= 32 for c in p) for p in parts),
        "Invalid local path components",
    )
    require(relative.startswith(area + "/"), "Path outside allowed private area")
    current = root
    for index, part in enumerate(parts):
        current = current / part
        try:
            mode = current.lstat().st_mode
        except FileNotFoundError:
            require(missing and index == len(parts) - 1, "Missing local path")
            break
        require(not stat.S_ISLNK(mode), "Symlink path forbidden")
        if index < len(parts) - 1:
            require(stat.S_ISDIR(mode), "Non-directory path component")
    return current


def read(path, maximum):
    descriptor = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(descriptor, "rb") as stream:
        info = os.fstat(stream.fileno())
        require(
            stat.S_ISREG(info.st_mode) and info.st_size <= maximum,
            "File type or byte budget exceeded",
        )
        raw = stream.read(maximum + 1)
    require(len(raw) <= maximum, "File byte budget exceeded")
    return raw


def norm(value):
    return " ".join(value.split())


def png(raw):
    """Bounded RGB8 non-interlaced PNG, including CRC and scanline stream.

    No semantic figure interpretation. Unsupported image encodings fail closed.
    """
    require(raw.startswith(b"\x89PNG\r\n\x1a\n"), "Invalid PNG signature")
    offset = 8
    types: list[bytes] = []
    compressed = bytearray()
    width = height = depth = color = 0
    while offset < len(raw):
        require(offset + 12 <= len(raw), "Truncated PNG chunk")
        size = int.from_bytes(raw[offset : offset + 4], "big")
        require(size <= MAX_ASSET and offset + size + 12 <= len(raw), "Truncated PNG data")
        kind = raw[offset + 4 : offset + 8]
        require(re.fullmatch(rb"[A-Za-z]{2}[A-Z][A-Za-z]", kind), "Invalid PNG chunk name")
        payload = raw[offset + 8 : offset + 8 + size]
        crc = int.from_bytes(raw[offset + 8 + size : offset + 12 + size], "big")
        require(zlib.crc32(kind + payload) == crc, "Invalid PNG CRC")
        require(len(types) < 10_000, "PNG chunk budget")
        if not types:
            require(kind == b"IHDR" and size == 13, "Missing PNG IHDR")
            width, height, depth, color, method, filtering, interlace = struct.unpack(
                ">IIBBBBB", payload
            )
            require(
                0 < width * height <= 4_000_000 and method == filtering == interlace == 0,
                "PNG dimensions or encoding unsupported",
            )
            require(color == 2 and depth == 8, "PNG profile requires RGB8")
        elif kind == b"IHDR":
            raise ValueError("Duplicate PNG IHDR")
        if kind == b"IDAT":
            require(
                b"IDAT" not in types or types[-1] == b"IDAT",
                "Non-contiguous PNG IDAT",
            )
            compressed.extend(payload)
        if kind == b"IEND":
            require(size == 0 and offset + 12 == len(raw), "PNG trailing data")
        if kind[0] < 97:
            require(kind in {b"IHDR", b"IDAT", b"IEND"}, "Unsupported critical PNG chunk")
        types.append(kind)
        offset += size + 12
    require(types and types[-1] == b"IEND" and compressed, "Incomplete PNG image")
    stride = width * 3 + 1
    expected_size = stride * height
    require(expected_size <= 32_000_000, "PNG decoded byte budget")
    decoder = zlib.decompressobj()
    try:
        pixels = decoder.decompress(compressed, expected_size + 1)
    except zlib.error as error:
        raise ValueError("Invalid PNG compressed data") from error
    require(
        len(pixels) == expected_size
        and decoder.eof
        and not decoder.unused_data
        and not decoder.unconsumed_tail,
        "PNG scanline size mismatch",
    )
    require(all(pixels[row * stride] <= 4 for row in range(height)), "Invalid PNG filter")


def escape(value):
    # ASCII punctuation is escaped, including HTML, autolinks, code and math.
    # Do not normalize Unicode glyphs: en dash and minus have different bytes.
    return "".join("\\" + c if c in string.punctuation else c for c in norm(value))


def runtime(pandoc):
    path = Path(pandoc)
    require(path.is_absolute() and path.is_file(), "Absolute Pandoc executable required")
    version = (
        subprocess.run([str(path), "--version"], check=True, capture_output=True, timeout=10)
        .stdout.decode("utf-8")
        .splitlines()[0]
    )
    require(version.startswith("pandoc "), "Unexpected parser")
    with path.open("rb") as stream:
        binary_sha = hashlib.file_digest(stream, "sha256").hexdigest()
    return {"version": version, "binary_sha256": binary_sha, "reader": READER}


def bind_inventory(entries, dependencies):
    """Bind candidate coverage/source/relations to the earlier source drafts.

    These inventories are still drafts, not competent OCR gold. This prevents a
    translation author from silently omitting or changing their declared source.
    """
    primary = [
        d
        for d in dependencies
        if isinstance(d, dict) and d.get("schema") == "book-source-visual-inventory-draft-v1"
    ]
    extensions = [
        d
        for d in dependencies
        if isinstance(d, dict) and d.get("schema") == "book-source-extension-draft-v1"
    ]
    require(len(primary) == 1 and len(extensions) <= 1, "Source inventory dependency required")
    expected = []
    for page in primary[0]["pages"]:
        for block in page["blocks"]:
            expected.append(
                {
                    "source_id": block["id"],
                    "type": block["type"],
                    "source_text": block.get("text"),
                    "page": {
                        "original_pdf_page": block.get("original_pdf_page"),
                        "printed_page": block.get("printed_page"),
                    },
                    "source_image": {"path": page["image"], "sha256": page["image_sha256"]},
                    "relations": {k: v for k, v in block.items() if k in RELATIONS},
                    "bbox_px_144dpi_estimated": block.get("bbox_px_144dpi_estimated"),
                }
            )
    primary_ids = {b["source_id"] for b in expected}
    if extensions:
        extension = extensions[0]
        images = {a["path"]: a["sha256"] for a in extension["assets"]}
        for block in extension["blocks"]:
            expected.append(
                {
                    "source_id": block["id"],
                    "type": block["type"],
                    "source_text": block.get("text"),
                    "page": {
                        "original_pdf_page": block.get("original_pdf_page"),
                        "printed_page": block.get("printed_page"),
                    },
                    "source_image": {
                        "path": block["image_path"],
                        "sha256": images[block["image_path"]],
                    },
                    "relations": {k: v for k, v in block.items() if k in RELATIONS},
                    "bbox_px_144dpi_estimated": block.get("bbox_px_144dpi_estimated"),
                }
            )
        by_id = {b["source_id"]: b for b in expected}
        for mapping in extension["marker_to_endnote"]:
            by_id[mapping["marker_id"]]["relations"]["endnote_body_ids"] = mapping["note_body_ids"]
        for block in extension["blocks"]:
            previous = block.get("continues_from")
            if previous in primary_ids:
                by_id[previous]["relations"]["extension_continues_to"] = block["id"]
                by_id[block["id"]]["relations"]["extension_continues_from"] = previous
    require(
        [e["source_id"] for e in entries] == [e["source_id"] for e in expected],
        "Candidate coverage/order differs from source inventory",
    )
    for entry, original in zip(entries, expected):
        actual = {k: entry.get(k) for k in original}
        require(
            encode(actual) == encode(original),
            "Source inventory binding mismatch: " + entry["source_id"],
        )


def load(root, reference, reference_sha256, source_scope_sha256):
    require(sha(reference_sha256), "Trusted reference SHA-256 required")
    require(sha(source_scope_sha256), "Trusted source scope SHA-256 required")
    raw = read(local(root, reference), MAX_JSON)
    require(digest(raw) == reference_sha256, "Reference hash mismatch")
    data = parse(raw)
    require(
        isinstance(data, dict) and data.get("schema") == "book-bilingual-reference-draft-v1",
        "Unsupported reference schema",
    )
    require(
        data.get("source_language") == "en" and data.get("target_language") == "pt-BR",
        "Unsupported language pair",
    )
    require(all(data.get(key) is False for key in FLAGS), "Draft-only export: approval flags")
    entries = data.get("entries")
    require(isinstance(entries, list) and 0 < len(entries) <= MAX_BLOCKS, "Invalid block count")
    dependencies = data.get("inputs")
    require(
        isinstance(dependencies, list) and len(dependencies) <= 64, "Invalid dependency inventory"
    )
    require(
        digest(encode(dependencies)) == source_scope_sha256,
        "Source dependency scope differs from independently pinned scope",
    )
    total = len(raw)
    source_dependencies = []
    for item in dependencies:
        require(isinstance(item, dict) and sha(item.get("sha256")), "Invalid dependency")
        dep = read(local(root, item.get("path")), MAX_JSON)
        require(digest(dep) == item["sha256"], "Dependency hash mismatch")
        total += len(dep)
        require(total <= MAX_TOTAL, "Total input byte budget exceeded")
        if item["path"].endswith(".json"):
            source_dependencies.append(parse(dep))
    ids = set()
    assets = {}
    boundaries = []
    for entry in entries:
        require(isinstance(entry, dict), "Invalid block")
        ident = entry.get("source_id")
        require(
            isinstance(ident, str)
            and re.fullmatch(r"[a-z][a-z0-9-]{0,79}", ident)
            and ident not in ids,
            "Invalid or duplicate block ID",
        )
        ids.add(ident)
        kind = entry.get("type")
        require(kind in TEXT_TYPES | {"figure"}, "Unsupported block type; no silent flattening")
        if kind == "figure":
            require(
                entry.get("source_text") is None
                and entry.get("target_pt_BR") is None
                and entry.get("status") == "VISUAL_SOURCE_PRESERVED",
                "Invalid visual block",
            )
        else:
            require(
                text(entry.get("source_text")) and text(entry.get("target_pt_BR")),
                "Missing source or translation text",
            )
            require(
                entry.get("status") in {"DRAFT_TRANSLATED", "USER_SCOPED_WORDING_SELECTED"},
                "Unresolved translation status",
            )
        page = entry.get("page")
        require(
            isinstance(page, dict) and set(page) == {"original_pdf_page", "printed_page"},
            "Invalid page metadata",
        )
        require(
            all(v is None or type(v) is int and 0 < v <= 100_000 for v in page.values()),
            "Invalid page number",
        )
        notes = entry.get("editorial_notes")
        require(
            isinstance(notes, list) and len(notes) <= 64 and all(text(n) for n in notes),
            "Invalid editorial notes",
        )
        relations = entry.get("relations")
        require(
            isinstance(relations, dict) and set(relations) <= RELATIONS, "Unknown relation kind"
        )
        image = entry.get("source_image")
        require(isinstance(image, dict) and sha(image.get("sha256")), "Invalid asset binding")
        image_path = image.get("path")
        require(isinstance(image_path, str) and image_path.endswith(".png"), "PNG asset required")
        if image_path not in assets:
            blob = read(local(root, image_path), MAX_ASSET)
            require(digest(blob) == image["sha256"], "Asset hash mismatch")
            png(blob)
            assets[image_path] = blob
            total += len(blob)
        require(digest(assets[image_path]) == image["sha256"], "Asset hash mismatch")
        require(total <= MAX_TOTAL, "Total input byte budget exceeded")
    for entry in entries:
        for relation, value in entry["relations"].items():
            targets = value if isinstance(value, list) else [value]
            require(0 < len(targets) <= MAX_BLOCKS, "Empty or excessive relation")
            for target in targets:
                require(isinstance(target, str), "Invalid relation target")
                if target not in ids:
                    require(
                        re.fullmatch(r"outside_sample_[a-zA-Z0-9_]{1,100}", target),
                        "Dangling relation target",
                    )
                    boundaries.append(
                        {
                            "source_id": entry["source_id"],
                            "relation": relation,
                            "target": target,
                            "status": "EXPLICIT_SOURCE_BOUNDARY",
                        }
                    )
    try:
        bind_inventory(entries, source_dependencies)
    except (KeyError, TypeError, IndexError) as error:
        raise ValueError("Malformed source inventory dependency") from error
    return data, assets, boundaries


def render(data, boundaries):
    ids = {e["source_id"] for e in data["entries"]}
    lines = [
        "# Parte 1 — rascunho de tradução pt-BR",
        "",
        "RASCUNHO PARA CONFERÊNCIA — não aprovado como piloto, referência gold ou corpus.",
        "",
        "Imagens: páginas originais inteiras, com texto em inglês. Rótulos traduzidos",
        "constam em blocos próprios. Coordenadas estimadas não foram usadas para recortar.",
        "",
        "O alinhamento JSON conserva fonte, páginas, relações e metadados. Cabeçalhos,",
        "marcadores e notas têm IDs próprios; fragmentos não foram unidos automaticamente.",
        "",
    ]
    if boundaries:
        lines.extend(
            ["Há fronteiras externas declaradas no inventário; consultar o alinhamento.", ""]
        )
    for entry in data["entries"]:
        ident = entry["source_id"]
        asset = "assets/" + entry["source_image"]["sha256"] + ".png"
        lines.extend(["## " + ident, ""])
        if entry["type"] == "figure":
            lines.extend([f"![Página original inteira — figura {ident}]({asset})", ""])
        else:
            lines.extend([escape(entry["target_pt_BR"]), ""])
        page = entry["page"]
        lines.extend(
            [
                f"Origem: [página original]({asset}); tipo: {escape(entry['type'])}; "
                f"página PDF: {page['original_pdf_page']}; impressa: {page['printed_page']}.",
                "",
            ]
        )
        for relation, value in entry["relations"].items():
            targets = value if isinstance(value, list) else [value]
            links = [
                f"[{target}](#{target})"
                if target in ids
                else escape(target) + " (fronteira externa declarada)"
                for target in targets
            ]
            lines.extend([escape(relation) + ": " + ", ".join(links), ""])
        for note in entry["editorial_notes"]:
            lines.extend(["Nota editorial: " + escape(note), ""])
    return ("\n".join(lines) + "\n").encode("utf-8")


def inline_text(inlines):
    result = []
    for node in inlines:
        if node["t"] == "Str":
            result.append(node["c"])
        elif node["t"] in {"Space", "SoftBreak", "LineBreak"}:
            result.append(" ")
        else:
            raise ValueError("Target text parsed as markup rather than literal text")
    return norm("".join(result))


def check_ast(markdown, data, pandoc):
    process = subprocess.run(
        [str(pandoc), "--from=" + READER, "--to=json"],
        input=markdown,
        capture_output=True,
        check=True,
        timeout=30,
    )
    require(len(process.stdout) <= 32_000_000, "Parser output budget exceeded")
    document = parse(process.stdout)
    blocks = document["blocks"]
    entries = data["entries"]
    positions = [i for i, node in enumerate(blocks) if node["t"] == "Header" and node["c"][0] == 2]
    require(len(positions) == len(entries), "Parsed block coverage mismatch")
    for position, entry in zip(positions, entries):
        require(
            inline_text(blocks[position]["c"][2]) == entry["source_id"], "Parsed block ID mismatch"
        )
        node = blocks[position + 1]
        require(node["t"] == "Para", "Missing parsed content paragraph")
        if entry["type"] == "figure":
            require(len(node["c"]) == 1 and node["c"][0]["t"] == "Image", "Missing figure image")
            expected = "assets/" + entry["source_image"]["sha256"] + ".png"
            require(node["c"][0]["c"][2][0] == expected, "Parsed figure destination mismatch")
        else:
            require(
                inline_text(node["c"]) == norm(entry["target_pt_BR"]),
                "Parsed translation text mismatch",
            )
    return {
        "blocks": len(entries),
        "text_blocks": sum(e["type"] != "figure" for e in entries),
        "figures": sum(e["type"] == "figure" for e in entries),
    }


def expected(root, reference, reference_sha256, pandoc, source_scope_sha256):
    data, assets, boundaries = load(root, reference, reference_sha256, source_scope_sha256)
    parser = runtime(pandoc)
    markdown = render(data, boundaries)
    require(len(markdown) <= 12_000_000, "Markdown byte budget exceeded")
    check = check_ast(markdown, data, pandoc)
    require(runtime(pandoc) == parser, "Parser changed during export")
    files = {"assets/" + digest(blob) + ".png": blob for blob in assets.values()}
    files[MD_NAME] = markdown
    alignment = {
        "schema": PROFILE,
        "reference_sha256": reference_sha256,
        "source_scope_sha256": source_scope_sha256,
        "entries": data["entries"],
        "external_boundaries": boundaries,
        "asset_paths": {name: "assets/" + digest(blob) + ".png" for name, blob in assets.items()},
    }
    files["alignment.json"] = encode(alignment)
    manifest = {
        "schema": PROFILE,
        "status": "DRAFT_EXPORT_TECHNICALLY_CHECKED",
        "reference": reference,
        "reference_sha256": reference_sha256,
        "source_scope_sha256": source_scope_sha256,
        "direct_dependencies": data["inputs"],
        "parser": parser,
        "tool_sha256": digest(Path(__file__).read_bytes()),
        "coverage": check,
        "asset_count": len(files) - 2,
        "types": dict(Counter(e["type"] for e in data["entries"])),
        "approval": {key: False for key in FLAGS},
        "normalization": "presentation_whitespace_only; no Unicode normalization",
        "external_boundaries": boundaries,
        "scope": "Existing candidate only; no OCR or translation execution; not a production gate",
        "files": {
            name: {"sha256": digest(blob), "bytes": len(blob)}
            for name, blob in sorted(files.items())
        },
    }
    files["manifest.json"] = encode(manifest)
    return files, manifest


def verify(
    root, reference, reference_sha256, output, pandoc="/usr/bin/pandoc", *, source_scope_sha256=None
):
    files, manifest = expected(root, reference, reference_sha256, pandoc, source_scope_sha256)
    destination = local(root, output)
    require(destination.is_dir(), "Missing output directory")
    actual = set()
    for path in destination.rglob("*"):
        require(not path.is_symlink(), "Symlink in output forbidden")
        if path.is_dir():
            require(path == destination / "assets", "Unexpected output directory")
        else:
            actual.add(path.relative_to(destination).as_posix())
    require(actual == set(files), "Output file inventory mismatch or incomplete output")
    for name, blob in files.items():
        require(
            read(local(root, output + "/" + name), max(len(blob), 1)) == blob,
            "Exported file differs from trusted reference: " + name,
        )
    return manifest


def export(
    root, reference, reference_sha256, output, pandoc="/usr/bin/pandoc", *, source_scope_sha256=None
):
    destination = local(root, output, missing=True)
    require(not destination.exists(), "Output already exists; overwrite forbidden")
    files, manifest = expected(root, reference, reference_sha256, pandoc, source_scope_sha256)
    destination.mkdir(mode=0o700)  # Exclusive final component; never reuse a run.
    (destination / "_INCOMPLETE").write_text("Verification not complete\n")
    (destination / "assets").mkdir(mode=0o700)
    for name, blob in files.items():
        with (destination / name).open("xb") as stream:
            stream.write(blob)
    # Compare every file before making this output eligible for verification.
    for name, blob in files.items():
        require(read(destination / name, max(len(blob), 1)) == blob, "Output write mismatch")
    (destination / "_INCOMPLETE").unlink()
    return manifest


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("action", choices=["export", "verify"])
    cli.add_argument("--reference", required=True)
    cli.add_argument("--reference-sha256", required=True)
    cli.add_argument(
        "--source-scope-sha256",
        required=True,
        help="Coordinator-pinned SHA-256 of canonical encode(reference.inputs)",
    )
    cli.add_argument("--output", required=True)
    cli.add_argument("--pandoc", default="/usr/bin/pandoc")
    args = cli.parse_args()
    root = Path(__file__).resolve().parent.parent
    try:
        result = (export if args.action == "export" else verify)(
            root,
            args.reference,
            args.reference_sha256,
            args.output,
            args.pandoc,
            source_scope_sha256=args.source_scope_sha256,
        )
        print(
            json.dumps(
                {"status": result["status"], "coverage": result["coverage"], "output": args.output},
                ensure_ascii=False,
            )
        )
    except (ValueError, OSError, subprocess.SubprocessError) as error:
        print("Markdown export refused: " + str(error), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
