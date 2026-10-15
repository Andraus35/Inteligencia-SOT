"""Metric regressions: false alarms cannot disappear behind high recall."""

import importlib.util
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
spec = importlib.util.spec_from_file_location(
    "challenge_score", ROOT / "scripts/translation_challenge_score.py"
)
score = importlib.util.module_from_spec(spec)
spec.loader.exec_module(score)


class ChallengeScoreTests(unittest.TestCase):
    def test_zero_findings_cannot_hide_missing_visual_coverage(self):
        import copy
        import tempfile

        with tempfile.TemporaryDirectory() as directory:
            work = Path(directory)
            review = {"visual_coverage": {"source": [], "target": []}}
            for side in ("source", "target"):
                for page in (1, 2):
                    path = work / f"{side}-{page:02d}.png"
                    path.write_bytes(f"{side}{page}".encode())
                    review["visual_coverage"][side].append(
                        {"page": page, "image_sha256": score.verify.sha(path)}
                    )
            score.validate_visual_coverage(review, work, 2)
            for mutation in ("missing", "duplicate", "stale"):
                bad = copy.deepcopy(review)
                if mutation == "missing":
                    bad["visual_coverage"]["source"].pop()
                elif mutation == "duplicate":
                    bad["visual_coverage"]["target"][1]["page"] = 1
                else:
                    bad["visual_coverage"]["target"][1]["image_sha256"] = "stale"
                with self.subTest(mutation=mutation), self.assertRaises(ValueError):
                    score.validate_visual_coverage(bad, work, 2)

    def test_visual_confirmation_rejects_missing_stale_and_invalid_regions(self):
        import copy
        import tempfile

        with tempfile.TemporaryDirectory() as directory:
            work = Path(directory)
            evidence = {"confirmed": True, "comparison": "labels overlap on target"}
            for side in ("source", "target"):
                path = work / f"{side}-02.png"
                path.write_bytes(side.encode())
                evidence[f"{side}_image_sha256"] = score.verify.sha(path)
                evidence[f"{side}_region"] = [0.1, 0.2, 0.8, 0.9]
                for inspection in ("first", "second"):
                    evidence[f"{side}_{inspection}_observation"] = "located label positions"
            finding = {"page": 2, "visual_confirmation": evidence}
            score.validate_visual_confirmation(finding, work)
            for mutation in ("missing", "stale", "region", "nan", "boolean", "observation"):
                bad = copy.deepcopy(finding)
                if mutation == "missing":
                    bad.pop("visual_confirmation")
                elif mutation == "stale":
                    bad["visual_confirmation"]["target_image_sha256"] = "stale"
                elif mutation == "region":
                    bad["visual_confirmation"]["target_region"] = [0.8, 0.2, 0.1, 0.9]
                elif mutation == "nan":
                    bad["visual_confirmation"]["target_region"][0] = float("nan")
                elif mutation == "boolean":
                    bad["visual_confirmation"]["target_region"][0] = False
                else:
                    bad["visual_confirmation"]["source_second_observation"] = ""
                with self.subTest(mutation=mutation), self.assertRaises(ValueError):
                    score.validate_visual_confirmation(bad, work)

    def test_perfect_recall_with_false_alarm_fails(self):
        rows = (
            [{"expected_error": True, "detected": True}] * 24
            + [{"expected_error": False, "detected": False}] * 15
            + [{"expected_error": False, "detected": True}]
        )
        result = score.metrics(rows, "detected")
        self.assertEqual((result["tp"], result["fn"], result["fp"], result["tn"]), (24, 0, 1, 15))
        self.assertEqual(result["precision"], 0.96)
        self.assertEqual(result["false_positive_rate"], 1 / 16)
        self.assertFalse(result["criterion_passed"])

    def test_no_predictions_is_not_perfect_precision(self):
        result = score.metrics([{"expected_error": True, "detected": False}], "detected")
        self.assertIsNone(result["precision"])
        self.assertEqual(result["recall"], 0)
        self.assertFalse(result["criterion_passed"])

    def test_forged_evidence_and_wrong_visual_page_rejected(self):
        import copy

        case = {
            "source": [{"id": "b1", "text": "Buy above 5."}],
            "target": [{"id": "b1", "text": "Venda abaixo de 5."}],
        }
        decision = {
            "text_error": True,
            "visual_error": False,
            "findings": [
                {
                    "block_id": "b1",
                    "source": "Buy above 5.",
                    "target": "Venda abaixo de 5.",
                    "page": 2,
                    "severity": "critical",
                    "category": "accuracy",
                    "reason": "action inverted",
                    "evidence_channel": "text",
                }
            ],
        }
        score.validate_findings(case, decision, 2)
        for mutation in ("empty", "quote", "page", "channel"):
            bad = copy.deepcopy(decision)
            if mutation == "empty":
                bad["findings"] = [{}]
            elif mutation == "quote":
                bad["findings"][0]["source"] = "invented"
            elif mutation == "page":
                bad["findings"][0]["page"] = 3
            else:
                bad["findings"][0]["evidence_channel"] = "visual"
            with self.subTest(mutation=mutation), self.assertRaises(ValueError):
                score.validate_findings(case, bad, 2)


if __name__ == "__main__":
    unittest.main()
