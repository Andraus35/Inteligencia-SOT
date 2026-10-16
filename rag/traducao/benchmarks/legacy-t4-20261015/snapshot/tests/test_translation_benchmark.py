"""Synthetic fixtures exercise existing gates, not linguistic quality."""

import importlib.util
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


b = load("translation_benchmark", "scripts/translation_benchmark.py")
h = load("benchmark_gate", "rag/traducao/harness/harness.py")


class FixtureTests(unittest.TestCase):
    def setUp(self):
        work = b.STAGE / "work"
        work.mkdir(exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(dir=work)
        self.addCleanup(self.temp.cleanup)
        self.stage = Path(self.temp.name)
        self.addCleanup(patch.stopall)
        patch.object(b, "STAGE", self.stage).start()

    def test_fixture_is_repeatable_and_cannot_replace_history(self):
        first, second = b.prepare("one"), b.prepare("two")
        for path in first.iterdir():
            self.assertEqual(path.read_bytes(), (second / path.name).read_bytes())
        with self.assertRaises(FileExistsError):
            b.prepare("one")
        for name in ("../escape", "/absolute", "", "a/b"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                b.prepare(name)
        alias = self.stage / "work/benchmarks/alias"
        alias.symlink_to(first, target_is_directory=True)
        with self.assertRaises(ValueError):
            b.prepare("alias")

    def test_valid_pdf_is_readable_and_contains_all_locators(self):
        folder = b.prepare("render")
        if not shutil.which("pdfinfo") or not shutil.which("pdftotext"):
            self.skipTest("Poppler indisponível; não alegar validação do PDF")
        for name in ("source", "translated"):
            path = folder / f"{name}.pdf"
            info = subprocess.run(["pdfinfo", str(path)], capture_output=True, check=True)
            self.assertRegex(info.stdout.decode(), r"Pages:\s+2")
            text = subprocess.run(
                ["pdftotext", str(path), "-"], capture_output=True, check=True
            ).stdout.decode()
            for index in range(1, 9):
                self.assertIn(f"b{index:03}", text)
            self.assertIn("20 USD", text)
            self.assertIn("30 USD", text)
            self.assertIn("10 USD", text)

    def test_eighty_blocks_keep_ids_pages_and_last_page_in_pdf(self):
        folder = b.prepare("eighty", 80)
        source = json.loads((folder / "source-blocks.json").read_text())
        self.assertEqual(len(source), 80)
        self.assertEqual(len({item["id"] for item in source}), 80)
        self.assertEqual({item["page"] for item in source}, set(range(1, 21)))
        h.validate_blocks(source)
        if not shutil.which("pdfinfo") or not shutil.which("pdftotext"):
            self.skipTest("Poppler indisponível")
        for name in ("source", "translated"):
            path = folder / f"{name}.pdf"
            info = subprocess.run(["pdfinfo", str(path)], capture_output=True, check=True)
            self.assertRegex(info.stdout.decode(), r"Pages:\s+20")
            text = subprocess.run(
                ["pdftotext", str(path), "-"], capture_output=True, check=True
            ).stdout.decode()
            for index in range(1, 81):
                self.assertIn(f"b{index:03}", text)

    def test_campaign_oracles_use_real_gates_for_all_nonfault_cases(self):
        with patch.dict(sys.modules, {"translation_benchmark": b}):
            worker = load("campaign_driver_test", "scripts/translation_worker.py")
        with patch.dict(sys.modules, {"translation_worker": worker}):
            campaign = load("campaign_cases_test", "scripts/translation_campaign_worker.py")
        seed = self.stage / "seed"
        stage_names = {
            "AGENTS.md",
            "MASTER-AGENTES.md",
            "MASTER-PROJETO-TRADUCAO.md",
            "README-HARNESS.md",
            "harness/policy.json",
            "harness/harness.py",
        }
        for contract in h.agent_contracts().values():
            stage_names.update(contract["documents"])
        names = {*h.PROJECT_DOCUMENTS, "docs/governanca/registro.json"}
        names.update(f"rag/traducao/{name}" for name in stage_names)
        for name in names:
            target = seed / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, target)
        original_copytree = shutil.copytree

        def copytree(source, destination, *args, **kwargs):
            return original_copytree(
                seed if str(source) == "/seed" else source, destination, *args, **kwargs
            )

        with patch.object(worker.shutil, "copytree", copytree):
            for case, _, _ in campaign.CASES:
                with self.subTest(case=case):
                    record = campaign.evaluate_case(self.stage / "matrix" / case, "python", case)
                    self.assertEqual(record["status"], "passed", record)
            real_execute = campaign.execute

            def broken_checkpoint(*args, **kwargs):
                real_execute(*args, **kwargs)
                raise OSError("Injected checkpoint failure after real gate refusal")

            with patch.object(campaign, "execute", broken_checkpoint):
                record = campaign.evaluate_case(
                    self.stage / "matrix" / "extra-checkpoint-error", "python", "D08.number"
                )
                self.assertEqual(record["status"], "failed")
                self.assertIn("Valores numéricos", " ".join(record["gate_errors"]))

    def test_warm_timeout_terminates_worker_before_next_measurement(self):
        with patch.object(sys, "path", [str(ROOT / "scripts"), *sys.path]):
            control = load("campaign_supervision_test", "scripts/translation_campaign.py")
        events = []
        processes = {}

        class Process:
            def __init__(self, command, **kwargs):
                self.identifier = command[command.index("--name") + 1]
                self.candidate = command[command.index("--candidate") + 1]
                self.stdin = io.StringIO()
                self.stdout = io.StringIO()
                self.returncode = None
                self.ready = False
                processes[self.identifier] = self

            def poll(self):
                return self.returncode

            def wait(self, timeout):
                events.append(f"wait:{self.candidate}")
                if self.returncode is None:
                    self.returncode = 0
                return self.returncode

        def kill(command, **kwargs):
            process = processes[command[-1]]
            process.returncode = 137
            events.append(f"kill:{process.candidate}")
            return subprocess.CompletedProcess(command, 0)

        def response(process, deadline):
            if not process.ready:
                process.ready = True
                return {"ready": True}
            if process.candidate == "python":
                raise TimeoutError("injected active-worker timeout")
            self.assertIn("wait:python", events)
            events.append(f"measure:{process.candidate}")
            return {"status": "passed"}

        with (
            patch.object(control.subprocess, "Popen", Process),
            patch.object(control.subprocess, "run", kill),
            patch.object(control, "response", response),
        ):
            rows = control.warm_phase(
                self.stage,
                {name: "synthetic-image" for name in control.CANDIDATES},
                list(control.CANDIDATES),
                set(),
                8,
                control.time.monotonic() + 60,
            )
        self.assertLess(events.index("kill:python"), events.index("measure:langgraph"))
        self.assertLess(events.index("wait:python"), events.index("measure:langgraph"))
        self.assertEqual(rows[0]["status"], "failed")

    def test_terminal_receipt_rejects_changed_artifact_and_pending_effect(self):
        with patch.dict(sys.modules, {"translation_benchmark": b}):
            worker = load("translation_worker", "scripts/translation_worker.py")
        root = self.stage / "receipt"
        stage = root / "project/rag/traducao"
        stage_names = {
            "AGENTS.md",
            "MASTER-AGENTES.md",
            "MASTER-PROJETO-TRADUCAO.md",
            "README-HARNESS.md",
            "harness/policy.json",
            "harness/harness.py",
        }
        for contract in h.agent_contracts().values():
            stage_names.update(contract["documents"])
        names = {*h.PROJECT_DOCUMENTS, "docs/governanca/registro.json"}
        names.update(f"rag/traducao/{name}" for name in stage_names)
        for name in names:
            target = root / "project" / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, target)
        (stage / "input").mkdir()
        (stage / "input/source.pdf").write_bytes(b.pdf(b.blocks()[0]))
        driver = worker.Driver(root, 8, "valid")
        self.addCleanup(driver.close)
        result = worker.execute("python", driver)
        self.assertEqual(result["state"], "DELIVERED")
        driver.validate_receipts()
        self.assertEqual(worker.execute("python", driver, resume=True), result)
        self.assertEqual(driver.db.execute("SELECT COUNT(*) FROM effects").fetchone()[0], 7)
        path = stage / "runs/case/tradutor/full/translated.pdf"
        original = path.read_bytes()
        path.write_bytes(original + b"changed")
        with self.assertRaisesRegex(ValueError, "Changed artifacts"):
            driver.validate_receipts()
        path.write_bytes(original)
        driver.db.execute("UPDATE effects SET status='pending' WHERE id='deliver'")
        driver.db.commit()
        with self.assertRaisesRegex(ValueError, "Uncertain effect"):
            driver.validate_receipts()

    def test_unmodified_response_passes_and_each_mutation_fails_real_gate(self):
        folder = b.prepare("gates")
        original, translated = b.blocks()
        # Separate copied stage: never mutate real governance, source or runs.
        for name in (
            "AGENTS.md",
            "MASTER-AGENTES.md",
            "MASTER-PROJETO-TRADUCAO.md",
            "README-HARNESS.md",
            "harness/policy.json",
        ):
            target = self.stage / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / "rag/traducao" / name, target)
        for contract in h.agent_contracts().values():
            for name in contract["documents"]:
                target = self.stage / name
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / "rag/traducao" / name, target)
        # project_governance resolves two parents above STAGE, so use nested copy.
        nested = self.stage / "project/rag/traducao"
        shutil.copytree(self.stage, nested, ignore=shutil.ignore_patterns("project", "work"))
        for name in (*h.PROJECT_DOCUMENTS, "docs/governanca/registro.json"):
            target = nested.parent.parent / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, target)
        (nested / "input").mkdir()
        shutil.copyfile(folder / "source.pdf", nested / "input/source.pdf")
        patch.object(h, "STAGE", nested).start()
        variants = {"valid": translated, **json.loads((folder / "mutations.json").read_text())}
        for index, (label, response) in enumerate(variants.items()):
            with self.subTest(label=label):
                run_id = f"fixture-{index}"
                h.init_run(run_id, "input/source.pdf", "en", "pt-BR")
                root = h.run_root(run_id)
                plan = {
                    "schema_version": 1,
                    "source_language": "en",
                    "target_language": "pt-BR",
                    "privacy": "local",
                    "glossary_approved_by": "synthetic-test-only",
                    "glossary": [],
                    "source_blocks": original,
                    "pilot_block_ids": [item["id"] for item in original],
                    "tools": [{"name": "synthetic", "version": "1"}],
                    "models": [{"id": "no-model", "parameters": {}}],
                    "prompt_sha256": "a" * 64,
                }
                h.write_json(root / "coordenador/plan.json", plan)
                h.freeze_plan(run_id, f"runs/{run_id}/coordenador/plan.json")
                h.write_json(h.translation_path(root, "pilot"), response)
                shutil.copyfile(folder / "translated.pdf", root / "tradutor/pilot/translated.pdf")
                h.mark_translated(run_id, "pilot")
                _, manifest = h.load_run(run_id)
                h.write_json(
                    root / "auditor/pilot/review.json",
                    {
                        "schema_version": 1,
                        "role": "auditor",
                        "reviewer": "test-only",
                        "batch": "pilot",
                        "bundle_sha256": h.bundle(root, manifest, "pilot"),
                        "reviewed_block_ids": [item["id"] for item in original],
                        "checks": {key: True for key in h.policy()["required_review_checks"]},
                        "findings": [],
                        "limitations": "Synthetic positive declarations; no real audit.",
                    },
                )
                self.assertEqual(h.evaluate(run_id, "pilot")["passed"], label == "valid")
