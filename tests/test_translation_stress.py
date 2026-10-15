"""Integrity of the paired stress corpus and evaluation partition."""

from collections import Counter
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import translation_stress as stress


def test_partitions_are_balanced_disjoint_and_deterministic():
    cases = stress.corpus()
    assert cases == stress.corpus()
    assert len({c["id"] for c in cases}) == len(cases) == 48
    assert set(Counter(c["family"] for c in cases).values()) == {4}
    for split, count in (("development", 36), ("reserved", 12)):
        group = [c for c in cases if c["split"] == split]
        assert len(group) == count
        assert sum(c["error"] for c in group) == count // 2
        assert len({c["family"] for c in group}) == (12 if split == "development" else 6)
    sources = {
        split: {c["source"][0]["text"] for c in cases if c["split"] == split}
        for split in ("development", "reserved")
    }
    assert sources["development"].isdisjoint(sources["reserved"])


def test_literal_controls_and_mutations_preserve_declared_content():
    for case in stress.corpus():
        if case["family"] not in ("code_identity", "unicode_formula"):
            continue
        for side in ("source", "target"):
            block = case[side][0]
            assert block["text"] == block["preserved_content"]
        equal = case["source"][0]["text"] == case["target"][0]["text"]
        assert equal != case["error"]


def test_visual_mutations_require_pdf_not_textual_comparison():
    for case in stress.corpus():
        if case["family"] == "visual":
            assert (
                case["visual_mode"] in ("swapped", "tiny")
                if case["error"]
                else case["visual_mode"] == "reflow"
            )
    # Bad legend association must remain invisible to the objective scanner.
    bad = next(
        c for c in stress.corpus() if c["family"] == "visual" and c["visual_mode"] == "swapped"
    )
    assert stress.verify.scan(bad["source"], bad["target"])["findings"] == []


def test_integrity_survives_large_batches():
    rows = stress.load_checks()
    assert len(rows) == 15
    assert all(row["passed"] for row in rows)
