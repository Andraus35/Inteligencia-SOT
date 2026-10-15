"""Deliberately false reviewer judgments must not override objective failures.

Synthetic judgments below are NOT executed LLM measurements. The independent
textual LLM experiment is reported separately, without claiming human MQM gold.
"""

import copy

import pytest

from test_translation_hybrid_review import hybrid, blocks, probability
from test_translation_production_gate import case as production_case, h

case = production_case
SIGNS = list("+−±∓‐‑‒–—―﹘﹣－＋﹢-") + ["+/-", "-/+", "+-", "-+", "--", "+ / -", "- / +"]


@pytest.mark.parametrize("sign", SIGNS)
@pytest.mark.parametrize("replacement", ["", "OTHER_GLYPH"])
def test_sign_change_is_blocked_despite_false_favorable_judgment(sign, replacement):
    original = sign + "1"
    altered = "1" if not replacement else ("-" if sign != "-" else "−") + "1"
    source, target = blocks("Output " + original + "."), blocks("Saída " + altered + ".")
    report = hybrid.envelope(source, target, "a" * 64, probability())
    result = hybrid.validate(source, target, "a" * 64, report)
    assert not result["passed"]
    assert "literal_numbers:b1" in result["errors"]
    assert result["production_approval"] is False
    assert h.numeric_tokens(source[0]["text"]) != h.numeric_tokens(target[0]["text"])


@pytest.mark.parametrize("sign", SIGNS)
@pytest.mark.parametrize("gap", ["", " ", "\n", "\u00a0", "\u202f"])
def test_literal_signs_preserved_with_layout_whitespace(sign, gap):
    source = blocks("Output " + sign + gap + "12.5%.")
    target = blocks("Saída " + sign + "12.5%.")
    assert hybrid.deterministic(source, target)["passed"]
    assert hybrid.numeric_tokens(source[0]["text"]) == h.numeric_tokens(target[0]["text"])


@pytest.mark.parametrize("tokens", ["X9", ["imagined-token"], ["X9", "X9"], [""], [True], [["X9"]]])
def test_llm_invented_or_malformed_protected_inventory_refused(tokens):
    source = blocks("Use X9.")
    source[0]["protected_tokens"] = tokens
    with pytest.raises(ValueError, match="protected token"):
        hybrid.deterministic(source, blocks("Use X9."))


def test_currencies_and_identifiers_protected_by_frozen_literals_not_model_opinion():
    source = blocks("Pay 7 USD using X9.")
    source[0]["protected_tokens"] = ["USD", "X9"]
    target = blocks("Pague 7 EUR usando Y9.")
    report = hybrid.envelope(source, target, "a" * 64, probability())
    result = hybrid.validate(source, target, "a" * 64, report)
    assert not result["passed"]
    assert {"protected_token:b1"} <= set(result["errors"])


def test_numbers_are_bound_to_table_cells_not_just_whole_table_counts():
    source = blocks("Buy 10; sell 20.")
    target = blocks("Compre 20; venda 10.")
    for collection in (source, target):
        collection[0]["kind"] = "table"
    source[0]["cells"] = [["Buy", "10"], ["Sell", "20"]]
    target[0]["cells"] = [["Compre", "20"], ["Venda", "10"]]
    result = hybrid.validate(
        source, target, "a" * 64, hybrid.envelope(source, target, "a" * 64, probability())
    )
    assert not result["passed"]
    assert "table_cell:b1" in result["errors"]


def test_free_prose_association_remains_explicitly_unproven():
    source, target = blocks("Buy 10; sell 20."), blocks("Compre 20; venda 10.")
    actual = hybrid.deterministic(source, target)
    assert actual["passed"] is True
    assert actual["semantic_proof"] is False
    assert actual["production_approval"] is False


def winansi_pdf(blocks_to_render):
    """Real CP1252 PDF with correct xref; en dash survives text extraction."""
    objects = [
        b"",
        b"",
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>",
    ]
    pages = []
    for page in range(1, max(b["page"] for b in blocks_to_render) + 1):
        ident = len(objects) + 1
        pages.append(ident)
        objects.append(
            f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 500 400] /Resources << /Font << /F1 3 0 R >> >> /Contents {ident + 1} 0 R >>".encode()
        )
        lines = [b["text"] for b in blocks_to_render if b["page"] == page]
        commands = []
        for index, line in enumerate(lines):
            safe = line.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
            commands.append(
                f"BT /F1 12 Tf 40 {350 - index * 30} Td ({safe}) Tj ET".encode("cp1252")
            )
        payload = b"\n".join(commands)
        objects.append(
            f"<< /Length {len(payload)} >>\nstream\n".encode() + payload + b"\nendstream"
        )
    objects[0] = b"<< /Type /Catalog /Pages 2 0 R >>"
    objects[1] = (
        f"<< /Type /Pages /Count {len(pages)} /Kids [{' '.join(str(i) + ' 0 R' for i in pages)}] >>".encode()
    )
    raw = bytearray(b"%PDF-1.4\n")
    offsets = [0]
    for ident, obj in enumerate(objects, 1):
        offsets.append(len(raw))
        raw.extend(f"{ident} 0 obj\n".encode() + obj + b"\nendobj\n")
    start = len(raw)
    raw.extend(f"xref\n0 {len(offsets)}\n0000000000 65535 f \n".encode())
    for offset in offsets[1:]:
        raw.extend(f"{offset:010d} 00000 n \n".encode())
    raw.extend(
        f"trailer\n<< /Size {len(offsets)} /Root 1 0 R >>\nstartxref\n{start}\n%%EOF\n".encode()
    )
    return bytes(raw)


@pytest.mark.parametrize("altered", [False, True])
def test_real_production_gate_recomputes_en_dash_even_with_favorable_review(case, altered):
    case.original[0]["text"] = "Stop above –10 USD."
    case.translated[0]["text"] = "Stop acima de –10 USD."
    case.pdf_blocks = winansi_pdf
    source_path = case.stage / "input/source.pdf"
    source_path.write_bytes(winansi_pdf(case.original))
    # A fresh synthetic fixture before freeze, never an edit to a real run.
    manifest_path = case.root / "control/manifest.json"
    manifest = h.read_json(manifest_path)
    manifest["source_sha256"] = h.digest(source_path)
    h.write_json(manifest_path, manifest)
    candidate = copy.deepcopy(case.translated)
    if altered:
        candidate[0]["text"] = candidate[0]["text"].replace("–10", "10")
    case.prepare(blocks=candidate)
    # The fixture reviewer declares all checks true and no findings.
    review = h.read_json(case.root / "auditor/pilot/review.json")
    assert all(review["checks"].values()) and not review["findings"]
    result = h.evaluate("case", "pilot")
    assert result["passed"] is (not altered)
    assert h.load_run("case")[1]["state"] == ("PILOT_FAILED" if altered else "PILOT_ACCEPTED")
    if altered:
        assert not h.load_run("case")[1]["accepted"]
    source_pages = hybrid.checker().snapshot_pdf(
        source_path.read_bytes(), hybrid.checker().runtime(), render=False
    )
    assert "–10" in source_pages[0]["text"]


def test_hybrid_and_harness_patterns_remain_equivalent():
    assert hybrid.NUMBERS.pattern == h.NUMBERS.pattern
    assert hybrid.NOTATION.pattern == h.NOTATION.pattern
    value = "1/2 1:3 1,000 1.5 2‰ +4% – 10 −20 -30 40–60"
    assert hybrid.numeric_tokens(value) == h.numeric_tokens(value)
    assert "–10" in h.numeric_tokens(value)


def test_punctuation_dash_before_number_requires_manual_disposition_not_silent_pass():
    result = hybrid.deterministic(blocks("Values — 10 and 20."), blocks("Valores: 10 e 20."))
    # Conservative lexical ambiguity; this is a known false positive, not
    # evidence of a bad translation. A model's assurance cannot waive it.
    assert result["passed"] is False
    assert result["semantic_proof"] is False


def test_long_nonnumeric_sign_run_does_not_restart_a_greedy_prefix_at_each_character():
    assert not hybrid.numeric_tokens("-" * 20_000 + " text")
    assert h.numeric_tokens("-" * 20_000 + "1") == hybrid.numeric_tokens("-" * 20_000 + "1")


@pytest.mark.parametrize(
    "original,altered",
    [
        ("⁻1", "1"),
        ("⁺1", "1"),
        ("₋1", "1"),
        ("(10 USD)", "10 USD"),
        ("(USD 10)", "USD 10"),
        ("(10)", "10"),
        ("10-", "10"),
        ("10−", "10"),
    ],
)
def test_additional_numeric_notation_cannot_disappear_under_favorable_opinion(original, altered):
    source, target = blocks(original), blocks(altered)
    assert not hybrid.deterministic(source, target)["passed"]
    assert h.numeric_tokens(original) != h.numeric_tokens(altered)
    assert hybrid.deterministic(source, blocks(original))["passed"]
