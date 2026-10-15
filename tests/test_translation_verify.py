"""Adversarial checks for offline triage and its explicit limits."""

import importlib.util
import json
from pathlib import Path
import subprocess
import unittest
from unittest.mock import patch

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("verify", REPO / "scripts/translation_verify.py")
verify = importlib.util.module_from_spec(spec)
spec.loader.exec_module(verify)


def block(text, **fields):
    return {"id": "b1", "page": 1, "kind": "text", "text": text, **fields}


class VerificationTests(unittest.TestCase):
    def test_literal_code_does_not_require_portuguese_action_word(self):
        source = block("buy(5)", kind="code", preserved_content="buy(5)")
        self.assertEqual(verify.scan([source], [dict(source)])["findings"], [])
        changed = dict(source, text="sell(5)", preserved_content="sell(5)")
        self.assertEqual(verify.scan([source], [changed])["objective"], "failed")
        forged = dict(source, text="sell(5)")
        self.assertIn("buy", [f["rule"] for f in verify.scan([source], [forged])["findings"]])
        prose = block("Buy 5 shares.")
        self.assertIn("buy", [f["rule"] for f in verify.scan([prose], [dict(prose)])["findings"]])

    def test_same_numbers_inverted_action_is_risk(self):
        report = verify.scan([block("Buy 5 shares.")], [block("Venda 5 ações.")])
        self.assertEqual(report["objective"], "passed")
        self.assertIn("buy", [f["rule"] for f in report["findings"]])
        self.assertFalse(report["approval"])

    def test_duplicate_ids_cannot_be_hidden_by_dictionary(self):
        with self.assertRaises(ValueError):
            verify.scan([block("Rule")], [block("Regra"), block("Regra")])

    def test_missing_block_and_same_id_different_type(self):
        report = verify.scan([block("Rule")], [block("Regra", kind="note")])
        self.assertEqual(report["objective"], "failed")
        source = [block("Rule"), block("Exception", id="b2")]
        report = verify.scan(source, [block("Regra")])
        self.assertIn("missing_block", [f["rule"] for f in report["findings"]])

    def test_exact_formula_and_table_cell_relations(self):
        a = block("x = 1", kind="formula", preserved_content="x = 1")
        b = block("x = 1", kind="formula", preserved_content="y = 1")
        self.assertEqual(verify.scan([a], [b])["objective"], "failed")
        a = block("1 2", kind="table", cells=[["1", "2"]])
        b = block("1 2", kind="table", cells=[["2", "1"]])
        self.assertIn("table_numbers", [f["rule"] for f in verify.scan([a], [b])["findings"]])

    def test_mandatory_glossary_counts_whole_terms(self):
        glossary = [
            {"source": "technical analysis", "target": "análise técnica", "mandatory": True}
        ]
        source = [block("Technical analysis is useful.")]
        good = verify.scan(source, [block("A análise técnica é útil.")], glossary)
        bad = verify.scan(source, [block("A análise é útil.")], glossary)
        self.assertEqual(good["objective"], "passed")
        self.assertIn("glossary", [f["rule"] for f in bad["findings"]])
        protected = verify.scan(
            [block("The signal is X.", protected_tokens=["X"])], [block("O sinal é Y.")]
        )
        self.assertEqual(protected["objective"], "failed")

    def test_valid_paraphrase_and_unhandled_semantics_stay_explicit(self):
        good = verify.scan([block("The price rose.")], [block("O preço aumentou.")])
        bad = verify.scan([block("The price rose.")], [block("O preço caiu.")])
        self.assertEqual(good["findings"], [])
        self.assertEqual(bad["findings"], [])  # Document the detector's blind spot.
        self.assertEqual(bad["semantic"], "not_executed")
        self.assertFalse(bad["approval"])

    def test_pdf_empty_or_outside_page_never_passes_geometry(self):
        xml = b'<html><page width="100" height="100"><word xMin="90" yMin="10" xMax="110" yMax="20">cut</word></page><page width="100" height="100"/></html>'
        result = subprocess.CompletedProcess([], 0, stdout=xml)
        with (
            patch.object(verify.subprocess, "run", return_value=result),
            patch.object(Path, "read_bytes", return_value=b"PDF"),
        ):
            report = verify.pdf_geometry(Path("unused.pdf"))
        self.assertEqual(report["status"], "failed")
        self.assertEqual(report["pages_without_text"], [2])
        self.assertEqual(report["out_of_bounds"][0]["page"], 1)

    def test_strict_pdf_detects_overlap_and_tiny_text(self):
        xml = b'<html><page width="100" height="100"><word xMin="10" yMin="10" xMax="40" yMax="22">BUY</word><word xMin="10" yMin="10" xMax="45" yMax="22">SELL</word><word xMin="10" yMin="40" xMax="20" yMax="43">tiny</word></page></html>'
        result = subprocess.CompletedProcess([], 0, stdout=xml)
        with (
            patch.object(verify.subprocess, "run", return_value=result),
            patch.object(Path, "read_bytes", return_value=b"PDF"),
        ):
            report = verify.pdf_geometry(Path("unused.pdf"), strict=True)
        self.assertEqual(report["status"], "failed")
        self.assertEqual(len(report["overlaps"]), 1)
        self.assertEqual(report["small_text"][0]["text"], "tiny")

    def test_duplicate_json_keys_and_nonfinite_rejected(self):
        with patch.object(Path, "read_bytes", return_value=b'{"text":"a","text":"b"}'):
            with self.assertRaises(ValueError):
                verify.read(Path("unused"))
        with patch.object(Path, "read_bytes", return_value=b'{"score": NaN}'):
            with self.assertRaises(ValueError):
                verify.read(Path("unused"))

    def test_binding_regressions_found_by_independent_review(self):
        pairs = [
            ("Buy above 10 and sell below 5", "Venda acima de 10 e compre abaixo de 5"),
            ("Buy if x > 10; sell if y < 5", "Compre se x < 10; venda se y > 5"),
            ("Do not buy; sell", "Compre; não venda"),
        ]
        for source, target in pairs:
            with self.subTest(source=source):
                report = verify.scan([block(source)], [block(target)])
                self.assertTrue(report["findings"])
                self.assertEqual(report["objective"], "passed")
        good = verify.scan([block(pairs[0][0])], [block("Compre acima de 10 e venda abaixo de 5")])
        self.assertFalse(good["findings"])

    def test_snapshot_hashes_exactly_the_parsed_bytes(self):
        import hashlib

        data = b'{"text":"first"}'
        with patch.object(Path, "read_bytes", side_effect=[data, b'{"text":"changed"}']) as read:
            value, digest = verify.snapshot(Path("unused"))
        self.assertEqual(value["text"], "first")
        self.assertEqual(digest, hashlib.sha256(data).hexdigest())
        self.assertEqual(read.call_count, 1)

    def test_protected_output_and_invalid_labels_are_rejected(self):
        import tempfile

        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "protected.md"
            output.write_text("governance")
            with self.assertRaises(ValueError):
                verify.atomic_report(output, {"schema_version": 1})
            self.assertEqual(output.read_text(), "governance")
        with self.assertRaises(ValueError):
            verify.benchmark([{"id": "x", "family": "quantity", "error": "false"}], 1)

    def test_semantic_evidence_hash_coverage_and_forgery(self):
        import copy
        import hashlib
        import tempfile

        cases = [
            {
                "id": "c1",
                "family": "quantity",
                "error": True,
                "source": [block("The value is 5.")],
                "target": [block("O valor é 7.")],
            }
        ]
        cases_hash = "fixed"
        packet = verify.semantic_packet(cases, cases_hash)
        with tempfile.TemporaryDirectory() as directory:
            packet_path, review_path = (
                Path(directory) / "packet.json",
                Path(directory) / "review.json",
            )
            packet_path.write_text(json.dumps(packet))
            review = {
                "schema_version": 1,
                "reviewer": "synthetic-test",
                "packet_sha256": hashlib.sha256(packet_path.read_bytes()).hexdigest(),
                "cases_sha256": cases_hash,
                "cases": [
                    {
                        "id": "c1",
                        "examined_block_ids": ["b1"],
                        "error": True,
                        "findings": [
                            {
                                "block_id": "b1",
                                "source": "5",
                                "target": "7",
                                "severity": "critical",
                                "category": "accuracy",
                                "reason": "number changed",
                            }
                        ],
                    }
                ],
            }
            review_path.write_text(json.dumps(review))
            report = verify.benchmark(cases, 1)
            verify.combine_semantic(report, cases, cases_hash, packet_path, review_path)
            self.assertTrue(report["combined_unique_cases"]["criterion_passed"])
            for mutation in ("stale", "forged", "coverage"):
                changed = copy.deepcopy(review)
                if mutation == "stale":
                    changed["packet_sha256"] = "old"
                elif mutation == "forged":
                    changed["cases"][0]["findings"][0]["source"] = "invented quotation"
                else:
                    changed["cases"][0]["examined_block_ids"] = []
                review_path.write_text(json.dumps(changed))
                with self.subTest(mutation=mutation), self.assertRaises(ValueError):
                    verify.combine_semantic(
                        verify.benchmark(cases, 1), cases, cases_hash, packet_path, review_path
                    )

    def test_benchmark_does_not_hide_undetected_errors(self):
        cases = json.loads((REPO / "tests/fixtures/translation-verification.json").read_text())
        report = verify.benchmark(cases, 3)
        self.assertEqual(report["judgments"], 90)
        self.assertGreater(report["false_negative"], 0)
        self.assertFalse(report["criterion_passed"])
        self.assertEqual(report["false_positive"], 0)
        self.assertEqual(
            {r["family"] for r in report["rows"]},
            {"condition", "polarity", "quantity", "coverage", "hallucination", "structure"},
        )


if __name__ == "__main__":
    unittest.main()
