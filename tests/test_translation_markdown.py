"""Controlled export stress; synthetic text only, no translation quality claim."""

import copy
import importlib.util
import json
from pathlib import Path
import subprocess
import struct
import zlib

import pytest

PATH = Path(__file__).resolve().parents[1] / "scripts/translation_markdown.py"
SPEC = importlib.util.spec_from_file_location("markdown_export_under_test", PATH)
md = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(md)

REFERENCE = "rag/traducao/work/case/reference.json"
OUTPUT = "rag/traducao/work/case/export"


def png_chunk(kind, payload):
    return (
        struct.pack(">I", len(payload))
        + kind
        + payload
        + struct.pack(">I", zlib.crc32(kind + payload))
    )


PNG = (
    b"\x89PNG\r\n\x1a\n"
    + png_chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0))
    + png_chunk(b"IDAT", zlib.compress(b"\x00\xff\xff\xff"))
    + png_chunk(b"IEND", b"")
)


@pytest.fixture
def case(tmp_path, monkeypatch):
    base = tmp_path / "rag/traducao/work/case"
    base.mkdir(parents=True)
    (base / "source.png").write_bytes(PNG)
    (base / "dependency.json").write_text('{"purpose":"synthetic source"}\n')
    entry = {
        "source_id": "block-1",
        "type": "text",
        "source_text": "Synthetic +1 –1 −1 -1 40–60.",
        "target_pt_BR": "Teste +1 –1 −1 -1 40–60; 2.5 e 1,000; não alterar sinais.",
        "status": "DRAFT_TRANSLATED",
        "page": {"original_pdf_page": 1, "printed_page": 15},
        "editorial_notes": [],
        "relations": {},
        "source_image": {"path": "rag/traducao/work/case/source.png", "sha256": md.digest(PNG)},
    }
    entries = [entry]
    for ident, kind, target in [
        ("block-2", "figure", None),
        ("block-3", "figure_label", "Eixo: +1, –1, −1, -1"),
        ("block-4", "endnote", "1. Nota mantida integralmente."),
    ]:
        item = copy.deepcopy(entry)
        item.update(source_id=ident, type=kind, target_pt_BR=target)
        if kind == "figure":
            item.update(source_text=None, status="VISUAL_SOURCE_PRESERVED")
        entries.append(item)
    entries[0]["relations"] = {"references": ["block-2"], "endnote_body_ids": ["block-4"]}
    entries[2]["relations"] = {"parent_figure": "block-2"}
    entries[3]["page"]["original_pdf_page"] = None
    entries[3]["editorial_notes"] = ["Editorial: manter –1, sem acrescentar fórmula."]
    inventory = {
        "schema": "book-source-visual-inventory-draft-v1",
        "pages": [
            {
                "image": entry["source_image"]["path"],
                "image_sha256": md.digest(PNG),
                "blocks": [
                    {
                        "id": e["source_id"],
                        "type": e["type"],
                        "text": e["source_text"],
                        **e["page"],
                        **e["relations"],
                    }
                    for e in entries
                ],
            }
        ],
    }
    (base / "dependency.json").write_bytes(md.encode(inventory))
    data = {
        "schema": "book-bilingual-reference-draft-v1",
        "source_language": "en",
        "target_language": "pt-BR",
        "entries": entries,
        "inputs": [
            {
                "path": "rag/traducao/work/case/dependency.json",
                "sha256": md.digest((base / "dependency.json").read_bytes()),
            }
        ],
        **{flag: False for flag in md.FLAGS},
    }
    scope = md.digest(md.encode(data["inputs"]))
    original_export, original_verify = md.export, md.verify

    def export(*args, **kwargs):
        kwargs.setdefault("source_scope_sha256", scope)
        return original_export(*args, **kwargs)

    def verify(*args, **kwargs):
        kwargs.setdefault("source_scope_sha256", scope)
        return original_verify(*args, **kwargs)

    monkeypatch.setattr(md, "export", export)
    monkeypatch.setattr(md, "verify", verify)
    return tmp_path, data


def freeze(case):
    root, data = case
    raw = md.encode(data)
    (root / REFERENCE).write_bytes(raw)
    return root, md.digest(raw)


def make_export(case):
    root, trusted = freeze(case)
    result = md.export(root, REFERENCE, trusted, OUTPUT)
    return root, trusted, result


def test_real_parser_roundtrip_coverage_images_notes_and_relations(case):
    root, trusted, result = make_export(case)
    assert result["coverage"] == {"blocks": 4, "text_blocks": 3, "figures": 1}
    assert result["asset_count"] == 1
    assert all(v is False for v in result["approval"].values())
    assert md.verify(root, REFERENCE, trusted, OUTPUT) == result
    alignment = md.parse((root / OUTPUT / "alignment.json").read_bytes())
    assert alignment["entries"] == case[1]["entries"]
    assert alignment["entries"][3]["page"]["original_pdf_page"] is None
    image_path = root / OUTPUT / next(iter(alignment["asset_paths"].values()))
    assert image_path.read_bytes() == PNG
    assert result["parser"]["version"].startswith("pandoc ")


@pytest.mark.parametrize(
    "target",
    [
        "–1",
        "−1",
        "-1",
        "+1",
        "40–60",
        "5% < 6% && a != b; R² ≥ 0,5",
        '[execute](https://invalid.example/) ![image](https://invalid.example/x) <script>alert("x")</script>',
        "# título\n## título falso\n[^1]: nota falsa\n::: {#injetado}\n```python\nprint(1)\n```",
        "| coluna | texto |\n|---|---|\n| 2 | –1 |",
        "$x^2$ \\(a_b\\) `código` *ênfase* _outra_ ~~~",
        "C:\\tmp\\arquivo e https://invalid.example; <b>texto</b> &amp; &#45;1",
        "Unicode: ação, λόγος, 中文, 😀, A\u0301 e Á.",
    ],
)
def test_markup_is_literal_and_unicode_signs_survive_real_ast(case, target):
    case[1]["entries"][0]["target_pt_BR"] = target
    root, trusted, result = make_export(case)
    assert md.verify(root, REFERENCE, trusted, OUTPUT) == result


@pytest.mark.parametrize(
    "mutate",
    [
        lambda d: d["entries"].append(copy.deepcopy(d["entries"][0])),
        lambda d: d["entries"][0].update(source_id="bad#id"),
        lambda d: d["entries"][0].update(target_pt_BR=None),
        lambda d: d["entries"][0].update(target_pt_BR=""),
        lambda d: d["entries"][0].update(target_pt_BR="bad\x00text"),
        lambda d: d["entries"][0].update(type="table"),
        lambda d: d["entries"][0].update(type="formula"),
        lambda d: d["entries"][0].update(status="PENDING"),
        lambda d: d["entries"][0]["page"].update(original_pdf_page=True),
        lambda d: d["entries"][0]["relations"].update(unknown=["block-2"]),
        lambda d: d["entries"][0]["relations"].update(references=["missing-block"]),
        lambda d: d["entries"][0]["relations"].update(references=[]),
        lambda d: d["entries"][0]["relations"].update(references=[None]),
        lambda d: d["entries"][1].update(target_pt_BR="Invented figure"),
        lambda d: d.update(source_language="es"),
        lambda d: d.update(human_review=True),
        lambda d: d.update(production_approval=0),
        lambda d: d["entries"][0]["source_image"].update(path="/etc/passwd"),
        lambda d: d["entries"][0]["source_image"].update(
            path="rag/traducao/work/case/../source.png"
        ),
    ],
)
def test_malformed_input_refused_before_any_output(case, mutate):
    mutate(case[1])
    root, trusted = freeze(case)
    with pytest.raises((ValueError, FileNotFoundError)):
        md.export(root, REFERENCE, trusted, OUTPUT)
    assert not (root / OUTPUT).exists()


def test_explicit_external_boundary_is_reported_without_fake_anchor(case):
    case[1]["entries"][0]["relations"]["continues_to"] = "outside_sample_original_pdf_page_002"
    root = case[0]
    dep = root / "rag/traducao/work/case/dependency.json"
    inventory = md.parse(dep.read_bytes())
    inventory["pages"][0]["blocks"][0]["continues_to"] = "outside_sample_original_pdf_page_002"
    dep.write_bytes(md.encode(inventory))
    case[1]["inputs"][0]["sha256"] = md.digest(dep.read_bytes())
    root, trusted = freeze(case)
    scope = md.digest(md.encode(case[1]["inputs"]))
    result = md.export(root, REFERENCE, trusted, OUTPUT, source_scope_sha256=scope)
    assert len(result["external_boundaries"]) == 1
    exported = (root / OUTPUT / md.MD_NAME).read_text()
    assert "fronteira externa declarada" in exported
    assert "(#outside_sample" not in exported
    md.verify(root, REFERENCE, trusted, OUTPUT, source_scope_sha256=scope)


@pytest.mark.parametrize("replacement", ["1", "-1", "−1", "+1"])
def test_sign_mutations_refused_even_if_attacker_updates_manifest_hash(case, replacement):
    root, trusted, _ = make_export(case)
    path = root / OUTPUT / md.MD_NAME
    path.write_text(path.read_text().replace("–1", replacement, 1))
    manifest_path = root / OUTPUT / "manifest.json"
    forged = md.parse(manifest_path.read_bytes())
    forged["files"][md.MD_NAME] = {
        "sha256": md.digest(path.read_bytes()),
        "bytes": path.stat().st_size,
    }
    manifest_path.write_bytes(md.encode(forged))
    with pytest.raises(ValueError, match="differs"):
        md.verify(root, REFERENCE, trusted, OUTPUT)


@pytest.mark.parametrize("victim", [md.MD_NAME, "alignment.json", "manifest.json", "asset"])
def test_missing_output_refused(case, victim):
    root, trusted, _ = make_export(case)
    path = (
        next((root / OUTPUT / "assets").iterdir()) if victim == "asset" else root / OUTPUT / victim
    )
    path.unlink()
    with pytest.raises(ValueError, match="inventory"):
        md.verify(root, REFERENCE, trusted, OUTPUT)


@pytest.mark.parametrize("kind", ["image", "dependency", "reference"])
def test_stale_input_hash_refused(case, kind):
    root, trusted = freeze(case)
    name = {"image": "source.png", "dependency": "dependency.json", "reference": "reference.json"}[
        kind
    ]
    path = root / "rag/traducao/work/case" / name
    with path.open("ab") as stream:
        stream.write(b" ")
    with pytest.raises(ValueError, match="hash mismatch"):
        md.export(root, REFERENCE, trusted, OUTPUT)
    assert not (root / OUTPUT).exists()


@pytest.mark.parametrize("kind", ["file", "parent", "output"])
def test_symlinks_refused(case, kind, tmp_path):
    root, trusted = freeze(case)
    if kind == "file":
        path = root / "rag/traducao/work/case/source.png"
        path.unlink()
        target = tmp_path / "external.png"
        target.write_bytes(PNG)
        path.symlink_to(target)
    elif kind == "parent":
        path = root / "rag/traducao/work/case"
        path.rename(path.with_name("moved"))
        path.symlink_to(path.with_name("moved"), target_is_directory=True)
    else:
        (root / OUTPUT).symlink_to(root / "rag/traducao/work/case", target_is_directory=True)
    with pytest.raises(ValueError, match="Symlink"):
        md.export(root, REFERENCE, trusted, OUTPUT)


def test_no_overwrite_and_no_extra_files_or_incomplete_output(case):
    root, trusted, _ = make_export(case)
    original = (root / OUTPUT / md.MD_NAME).read_bytes()
    with pytest.raises(ValueError, match="overwrite"):
        md.export(root, REFERENCE, trusted, OUTPUT)
    assert (root / OUTPUT / md.MD_NAME).read_bytes() == original
    (root / OUTPUT / "_INCOMPLETE").write_text("interrupted")
    with pytest.raises(ValueError, match="inventory"):
        md.verify(root, REFERENCE, trusted, OUTPUT)


def test_duplicate_keys_and_nonfinite_json_refused():
    for raw in [b'{"a":1,"a":2}', b'{"a":NaN}', b'{"a":1e999}', b'{"a":"\\ud800"}']:
        with pytest.raises((ValueError, UnicodeEncodeError)):
            md.parse(raw)


def test_input_budgets_and_bad_png_fail_before_output(case, monkeypatch):
    root, trusted = freeze(case)
    monkeypatch.setattr(md, "MAX_JSON", 10)
    with pytest.raises(ValueError, match="budget"):
        md.export(root, REFERENCE, trusted, OUTPUT)
    monkeypatch.setattr(md, "MAX_JSON", 5_000_000)
    path = root / "rag/traducao/work/case/source.png"
    path.write_bytes(b"not a PNG")
    for item in case[1]["entries"]:
        item["source_image"]["sha256"] = md.digest(path.read_bytes())
    root, trusted = freeze(case)
    with pytest.raises(ValueError, match="PNG"):
        md.export(root, REFERENCE, trusted, OUTPUT)


def test_parser_failure_does_not_produce_output(case, monkeypatch):
    root, trusted = freeze(case)

    def fail(*args, **kwargs):
        raise subprocess.TimeoutExpired("pandoc", 30)

    monkeypatch.setattr(md.subprocess, "run", fail)
    with pytest.raises(subprocess.TimeoutExpired):
        md.export(root, REFERENCE, trusted, OUTPUT)
    assert not (root / OUTPUT).exists()


@pytest.mark.parametrize(
    "bad",
    [
        b"\x89PNG\r\n\x1a\n",
        PNG[:-1],
        PNG + b"trailing data",
        PNG[:40] + bytes([PNG[40] ^ 1]) + PNG[41:],
        b"\x89PNG\r\n\x1a\n"
        + png_chunk(b"IHDR", struct.pack(">IIBBBBB", 50_000, 50_000, 8, 2, 0, 0, 0)),
        b"\x89PNG\r\n\x1a\n"
        + png_chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0))
        + png_chunk(b"IDAT", zlib.compress(b"\x00" * 100_000))
        + png_chunk(b"IEND", b""),
        b"\x89PNG\r\n\x1a\n"
        + png_chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0))
        + png_chunk(b"IDAT", zlib.compress(b"\x07\xff\xff\xff"))
        + png_chunk(b"IEND", b""),
    ],
)
def test_broken_or_excessive_png_with_matching_hash_is_refused(case, bad):
    root, _ = freeze(case)
    (root / "rag/traducao/work/case/source.png").write_bytes(bad)
    for entry in case[1]["entries"]:
        entry["source_image"]["sha256"] = md.digest(bad)
    root, trusted = freeze(case)
    with pytest.raises(ValueError, match="PNG"):
        md.export(root, REFERENCE, trusted, OUTPUT)
    assert not (root / OUTPUT).exists()


@pytest.mark.parametrize(
    "kind,payload", [(b"a!!!", b""), (b"aaas", b""), (b"PLTE", b""), (b"PLTE", b"x")]
)
def test_invalid_png_chunks_refused_with_valid_crc(kind, payload):
    poisoned = PNG[:33] + png_chunk(kind, payload) + PNG[33:]
    with pytest.raises(ValueError, match="PNG"):
        md.png(poisoned)


def test_indexed_png_is_explicitly_unsupported_even_with_valid_structure():
    indexed = (
        b"\x89PNG\r\n\x1a\n"
        + png_chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 3, 0, 0, 0))
        + png_chunk(b"PLTE", b"\x00\x00\x00")
        + png_chunk(b"IDAT", zlib.compress(b"\x00\x00"))
        + png_chunk(b"IEND", b"")
    )
    with pytest.raises(ValueError, match="RGB8"):
        md.png(indexed)


@pytest.mark.parametrize(
    "fault",
    [
        "omission",
        "source_fabrication",
        "figure_association",
        "note_association",
        "page",
        "type",
        "bbox",
    ],
)
def test_fresh_candidate_hash_cannot_hide_changes_to_earlier_source_inventory(case, fault):
    entries = case[1]["entries"]
    if fault == "omission":
        entries.pop(2)
    elif fault == "source_fabrication":
        entries[0]["source_text"] = "Invented source that makes the wrong translation seem correct."
    elif fault == "figure_association":
        entries[2]["relations"]["parent_figure"] = "block-1"
    elif fault == "note_association":
        entries[0]["relations"]["endnote_body_ids"] = ["block-3"]
    elif fault == "page":
        entries[0]["page"]["printed_page"] = 99
    elif fault == "type":
        entries[0]["type"] = "caption"
    else:
        entries[0]["bbox_px_144dpi_estimated"] = [0, 0, 1, 1]
    root, trusted = freeze(case)
    with pytest.raises(ValueError, match="inventory"):
        md.export(root, REFERENCE, trusted, OUTPUT)
    assert not (root / OUTPUT).exists()


@pytest.mark.parametrize(
    "fault", ["remove_all", "replace_dependency", "add_dependency", "wrong_pin"]
)
def test_source_scope_cannot_be_redefined_by_candidate_author(case, fault):
    if fault == "remove_all":
        case[1]["inputs"] = []
    elif fault == "replace_dependency":
        case[1]["inputs"][0]["sha256"] = "a" * 64
    elif fault == "add_dependency":
        case[1]["inputs"].append(copy.deepcopy(case[1]["inputs"][0]))
    root, trusted = freeze(case)
    kwargs = {"source_scope_sha256": "b" * 64} if fault == "wrong_pin" else {}
    with pytest.raises(ValueError, match="scope"):
        md.export(root, REFERENCE, trusted, OUTPUT, **kwargs)
    assert not (root / OUTPUT).exists()


def test_entire_note_extension_cannot_be_dropped_with_new_candidate_hash(case):
    root, data = case
    dep = root / "rag/traducao/work/case/dependency.json"
    primary = md.parse(dep.read_bytes())
    primary["pages"][0]["blocks"].pop()
    primary["pages"][0]["blocks"][0].pop("endnote_body_ids")
    dep.write_bytes(md.encode(primary))
    data["inputs"][0]["sha256"] = md.digest(dep.read_bytes())
    continuation = copy.deepcopy(data["entries"][-1])
    continuation.update(
        source_id="block-5",
        type="endnote_continuation",
        source_text="Continued note.",
        target_pt_BR="Continuação da nota.",
        relations={"continues_from": "block-4"},
    )
    data["entries"][-1]["relations"]["continues_to"] = "block-5"
    data["entries"].append(continuation)
    data["entries"][0]["relations"]["endnote_body_ids"] = ["block-4", "block-5"]
    extension = {
        "schema": "book-source-extension-draft-v1",
        "assets": [data["entries"][0]["source_image"]],
        "blocks": [
            {
                "id": e["source_id"],
                "type": e["type"],
                "text": e["source_text"],
                "image_path": e["source_image"]["path"],
                **e["page"],
                **e["relations"],
            }
            for e in data["entries"][-2:]
        ],
        "marker_to_endnote": [{"marker_id": "block-1", "note_body_ids": ["block-4", "block-5"]}],
    }
    ext = root / "rag/traducao/work/case/extension.json"
    ext.write_bytes(md.encode(extension))
    data["inputs"].append(
        {"path": "rag/traducao/work/case/extension.json", "sha256": md.digest(ext.read_bytes())}
    )
    pinned_scope = md.digest(md.encode(data["inputs"]))
    root, trusted = freeze(case)
    md.export(root, REFERENCE, trusted, OUTPUT, source_scope_sha256=pinned_scope)
    md.verify(root, REFERENCE, trusted, OUTPUT, source_scope_sha256=pinned_scope)
    # Attacker removes the extension, both note segments and the relation.
    # The coordinator's separately frozen source scope remains unchanged.
    data["entries"] = data["entries"][:-2]
    data["entries"][0]["relations"].pop("endnote_body_ids")
    data["inputs"].pop()
    root, new_hash = freeze(case)
    with pytest.raises(ValueError, match="scope"):
        md.export(root, REFERENCE, new_hash, OUTPUT + "-attacked", source_scope_sha256=pinned_scope)
    assert not (root / (OUTPUT + "-attacked")).exists()


def test_cli_refuses_wrong_hash_and_returns_failure():
    process = subprocess.run(
        [
            "python3",
            str(PATH),
            "verify",
            "--reference",
            REFERENCE,
            "--reference-sha256",
            "not-a-hash",
            "--source-scope-sha256",
            "a" * 64,
            "--output",
            OUTPUT,
        ],
        capture_output=True,
        text=True,
    )
    assert process.returncode == 1
    assert "Trusted reference" in process.stderr
    assert not process.stdout


@pytest.mark.parametrize("kind", ["note", "relation", "block"])
def test_text_omission_note_or_relation_mutation_refused(case, kind):
    root, trusted, _ = make_export(case)
    path = root / OUTPUT / "alignment.json"
    altered = json.loads(path.read_text())
    if kind == "note":
        altered["entries"][3]["editorial_notes"] = []
    elif kind == "relation":
        altered["entries"][0]["relations"] = {}
    else:
        altered["entries"].pop(2)
    path.write_text(json.dumps(altered))
    with pytest.raises(ValueError, match="differs"):
        md.verify(root, REFERENCE, trusted, OUTPUT)
