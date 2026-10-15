"""Adversarial input/provenance tests; fixtures are not translation-quality gold."""

from copy import deepcopy
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys

import pytest

PATH = Path(__file__).parents[1] / "scripts/translation_run_preflight.py"
SPEC = importlib.util.spec_from_file_location("preflight", PATH)
assert SPEC and SPEC.loader
tool = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(tool)


def bind(root, name, value):
    raw = value if isinstance(value, bytes) else tool.encode(value)
    (root / name).write_bytes(raw)
    return {"path": name, "sha256": tool.digest(raw)}


@pytest.fixture
def sample(tmp_path):
    sources = ["Do not open valve X9.", "Keep the seal in place.", "Check the gauge first."]
    document = {
        "document_id": "doc-A",
        "domain": "news",
        "segments": [
            {
                "segment_id": i + 1,
                "source": s,
                "source_sha256": tool.digest(s.encode()),
                "evaluate": True,
            }
            for i, s in enumerate(sources)
        ],
    }
    source_panel = {
        "schema": "wmt24pp-source-documents-v1",
        "lp": "en-pt_BR",
        "documents": [document],
    }
    candidate = {
        "schema": "wmt24pp-candidate-v1",
        "model": "test-baseline@v1",
        "segments": [
            {
                "segment_id": x["segment_id"],
                "document_id": "doc-A",
                "source_sha256": x["source_sha256"],
                "target": "Alvo baseline " + str(x["segment_id"]),
            }
            for x in document["segments"]
        ],
    }
    blocks = [
        {"id": "p-" + str(i + 1), "page": 1, "kind": "text", "text": s, "protected_tokens": []}
        for i, s in enumerate(sources[:2])
    ]
    blocks.append(
        {
            "id": "control-A",
            "page": 1,
            "kind": "text",
            "text": "Print X9 X9 X9.",
            "protected_tokens": ["X9"],
        }
    )
    contexts = [
        {
            "id": b["id"],
            "document_id": "doc-A",
            "domain": "news",
            "source_document": deepcopy(document),
        }
        for b in blocks[:2]
    ]
    contexts.append(
        {
            "id": "control-A",
            "source_document": {
                "domain": "synthetic control",
                "segments": [{"source": blocks[-1]["text"]}],
            },
        }
    )
    source = bind(tmp_path, "source.json", blocks)
    context = bind(tmp_path, "context.json", contexts)
    plan = {
        "schema": "translation-run-plan-v1",
        "run_id": "test-run",
        "purpose": "public-regression-preparation",
        "source": source,
        "context": context,
        "inventory": [
            {
                "id": b["id"],
                "scope": "public" if i < 2 else "external-control",
                "segment_id": i + 1 if i < 2 else None,
                "action": "translate" if i < 2 else "carry-forward",
            }
            for i, b in enumerate(blocks)
        ],
        "assignments": {
            "tradutor": {
                "source": bind(tmp_path, "assigned.json", blocks[:2]),
                "context": bind(tmp_path, "assigned-context.json", contexts[:2]),
                "ids": [b["id"] for b in blocks[:2]],
            },
            "auditor": {"source": source, "context": context, "ids": [b["id"] for b in blocks]},
        },
        "public_basis": {
            "sources": bind(tmp_path, "basis.json", source_panel),
            "candidate": bind(tmp_path, "baseline.json", candidate),
        },
        "models": {
            "tradutor": {"identifier": None, "revision": None, "parameters": {}},
            "auditor": {
                "identifier": "fixture",
                "revision": "test-v1",
                "parameters": {"temperature": 0},
            },
        },
        "prompts": {
            role: bind(tmp_path, role + ".txt", ("Source-only " + role).encode())
            for role in ["tradutor", "auditor"]
        },
        "pending_outputs": ["future-target.json", "future-P.json"],
    }
    return tmp_path, plan


def call(sample, output="freeze.json", frozen=None):
    root, plan = sample
    binding = bind(root, "plan.json", plan)
    return tool.run(
        root,
        binding["path"],
        binding["sha256"],
        tool.digest(PATH.read_bytes()),
        output,
        None if frozen is None else frozen["path"],
        None if frozen is None else frozen["sha256"],
    )


def replace_input(sample, path, value):
    root, plan = sample
    binding = bind(root, path, value)

    def walk(obj):
        if isinstance(obj, dict):
            if obj.get("path") == path and "sha256" in obj:
                obj["sha256"] = binding["sha256"]
            else:
                for item in obj.values():
                    walk(item)
        elif isinstance(obj, list):
            for item in obj:
                walk(item)

    walk(plan)


def test_freeze_and_verify_derive_counts_and_preserve_unknown_version(sample):
    root, plan = sample
    first = call(sample)
    frozen = json.loads((root / "freeze.json").read_bytes())
    assert frozen["derived_counts"] == {
        "review_blocks": 3,
        "public_selected": 2,
        "external_controls": 1,
        "to_translate": 2,
        "carry_forward": 1,
        "public_baseline": 3,
        "public_unchanged_expected": 1,
    }
    assert frozen["assignments"][1]["source"] == plan["assignments"]["tradutor"]["source"]
    assert frozen["source"]["sha256"] != frozen["assignments"][1]["source"]["sha256"]
    assert frozen["model_versions_declared"] == {"auditor": True, "tradutor": False}
    assert frozen["all_model_versions_declared"] is False
    assert all(
        frozen[k] is False
        for k in [
            "chronology_authenticated",
            "model_identity_authenticated",
            "human_review",
            "semantic_fidelity_proven",
            "production_approval",
            "corpus_approval",
        ]
    )
    checked = call(sample, "verified.json", first["receipt"])
    assert checked["status"] == "INPUT_BINDINGS_VERIFIED"
    assert (root / "future-target.json").exists() is False


def test_alternative_serialization_has_own_binding_without_false_parent_hash_alarm(sample):
    root, plan = sample
    child = json.loads((root / "assigned.json").read_bytes())
    replace_input(
        sample,
        "assigned.json",
        json.dumps(child, ensure_ascii=True, separators=(",", ":")).encode(),
    )
    assert call(sample)["status"] == "INPUTS_FROZEN"


@pytest.mark.parametrize(
    "fault",
    [
        "missing_child_binding",
        "duplicate_id",
        "boolean_page",
        "alter_child_text",
        "reordered_child",
        "omit_child_context",
        "extra_child",
        "child_parent_hash",
        "source_text_changed",
        "wrong_context_document",
        "partial_context",
        "context_extra_target",
        "context_nested_reference",
        "source_extra_target",
        "public_boolean_id",
        "public_duplicate_id",
        "control_public_id",
        "control_scope_public",
        "inventory_count_field",
        "missing_role",
        "author_omission",
        "auditor_reorder",
        "control_reference",
        "control_partial_text",
        "wrong_locale",
        "source_bad_sha",
        "source_bool_evaluate",
        "baseline_omit",
        "baseline_reorder",
        "baseline_wrong_document",
        "baseline_boolean_id",
        "baseline_extra_code",
        "model_unknown",
        "model_latest",
        "model_empty",
        "model_parameters_list",
        "model_extra_authenticated",
        "pending_duplicate",
        "pending_overlaps",
        "pending_input",
        "empty_prompt",
        "holdout_claim",
        "wrong_purpose_basis",
    ],
)
def test_rehashed_invalid_inputs_are_still_rejected(sample, fault):
    root, plan = sample
    child = json.loads((root / "assigned.json").read_bytes())
    context = json.loads((root / "context.json").read_bytes())
    blocks = json.loads((root / "source.json").read_bytes())
    basis = json.loads((root / "basis.json").read_bytes())
    baseline = json.loads((root / "baseline.json").read_bytes())
    if fault == "missing_child_binding":
        del plan["assignments"]["tradutor"]["source"]
    elif fault == "duplicate_id":
        child[1]["id"] = child[0]["id"]
        replace_input(sample, "assigned.json", child)
    elif fault == "boolean_page":
        child[0]["page"] = True
        replace_input(sample, "assigned.json", child)
    elif fault == "alter_child_text":
        child[0]["text"] = "Open valve X9."
        replace_input(sample, "assigned.json", child)
    elif fault == "reordered_child":
        replace_input(sample, "assigned.json", child[::-1])
    elif fault == "omit_child_context":
        replace_input(sample, "assigned-context.json", context[:1])
    elif fault == "extra_child":
        replace_input(sample, "assigned.json", blocks)
    elif fault == "child_parent_hash":
        plan["assignments"]["tradutor"]["source"]["sha256"] = plan["source"]["sha256"]
    elif fault == "source_text_changed":
        blocks[0]["text"] = "Open valve X9."
        child[0]["text"] = blocks[0]["text"]
        replace_input(sample, "source.json", blocks)
        replace_input(sample, "assigned.json", child)
    elif fault == "wrong_context_document":
        context[0]["document_id"] = "doc-B"
        replace_input(sample, "context.json", context)
    elif fault == "partial_context":
        context[0]["source_document"]["segments"].pop()
        replace_input(sample, "context.json", context)
    elif fault == "context_extra_target":
        context[0]["target"] = "gold"
        replace_input(sample, "context.json", context)
    elif fault == "context_nested_reference":
        context[0]["source_document"]["segments"][0]["reference"] = "gold"
        replace_input(sample, "context.json", context)
    elif fault == "source_extra_target":
        blocks[0]["target"] = "gold"
        replace_input(sample, "source.json", blocks)
    elif fault == "public_boolean_id":
        plan["inventory"][0]["segment_id"] = True
    elif fault == "public_duplicate_id":
        plan["inventory"][1]["segment_id"] = 1
    elif fault == "control_public_id":
        plan["inventory"][2]["segment_id"] = 3
    elif fault == "control_scope_public":
        plan["inventory"][2]["scope"] = "public"
        plan["inventory"][2]["segment_id"] = 3
    elif fault == "inventory_count_field":
        plan["counts"] = {"unchanged": 0}
    elif fault == "missing_role":
        del plan["assignments"]["auditor"]
    elif fault == "author_omission":
        plan["assignments"]["tradutor"]["ids"].pop()
    elif fault == "auditor_reorder":
        plan["assignments"]["auditor"]["ids"].reverse()
    elif fault == "control_reference":
        context[2]["source_document"]["segments"][0]["target"] = "gold"
        replace_input(sample, "context.json", context)
    elif fault == "control_partial_text":
        context[2]["source_document"]["segments"][0]["source"] = "Print X9."
        replace_input(sample, "context.json", context)
    elif fault == "wrong_locale":
        basis["lp"] = "en-pt_PT"
        replace_input(sample, "basis.json", basis)
    elif fault == "source_bad_sha":
        basis["documents"][0]["segments"][0]["source_sha256"] = "f" * 64
        replace_input(sample, "basis.json", basis)
    elif fault == "source_bool_evaluate":
        basis["documents"][0]["segments"][0]["evaluate"] = 1
        replace_input(sample, "basis.json", basis)
    elif fault == "baseline_omit":
        baseline["segments"].pop()
        replace_input(sample, "baseline.json", baseline)
    elif fault == "baseline_reorder":
        baseline["segments"].reverse()
        replace_input(sample, "baseline.json", baseline)
    elif fault == "baseline_wrong_document":
        baseline["segments"][0]["document_id"] = "doc-B"
        replace_input(sample, "baseline.json", baseline)
    elif fault == "baseline_boolean_id":
        baseline["segments"][0]["segment_id"] = True
        replace_input(sample, "baseline.json", baseline)
    elif fault == "baseline_extra_code":
        baseline["code"] = "exec()"
        replace_input(sample, "baseline.json", baseline)
    elif fault == "model_unknown":
        plan["models"]["tradutor"]["revision"] = "unknown"
    elif fault == "model_latest":
        plan["models"]["tradutor"]["revision"] = "latest"
    elif fault == "model_empty":
        plan["models"]["tradutor"]["revision"] = ""
    elif fault == "model_parameters_list":
        plan["models"]["tradutor"]["parameters"] = []
    elif fault == "model_extra_authenticated":
        plan["models"]["tradutor"]["authenticated"] = True
    elif fault == "pending_duplicate":
        plan["pending_outputs"].append("future-target.json")
    elif fault == "pending_overlaps":
        plan["pending_outputs"] = ["future", "future/target.json"]
    elif fault == "pending_input":
        plan["pending_outputs"] = ["source.json"]
    elif fault == "empty_prompt":
        replace_input(sample, "tradutor.txt", b" ")
    elif fault == "holdout_claim":
        plan["purpose"] = "private-holdout"
    elif fault == "wrong_purpose_basis":
        plan["purpose"] = "controlled-stress"
    with pytest.raises((ValueError, OSError)):
        call(sample)
    assert not (root / "freeze.json").exists()


@pytest.mark.parametrize(
    "raw",
    [
        b'{"a":1,"a":2}',
        b'{"a":{"b":1,"b":2}}',
        b'{"a":NaN}',
        b'{"a":Infinity}',
        b'{"a":1e999}',
        b"\xff",
        b"\xef\xbb\xbf{}",
        b'{"a":"\\ud800"}',
        b"[]",
        b"null",
    ],
)
def test_ambiguous_or_wrong_root_plan_json_rejected_without_output(sample, raw):
    root, _ = sample
    binding = bind(root, "invalid.json", raw)
    with pytest.raises((ValueError, OSError)):
        tool.run(
            root, binding["path"], binding["sha256"], tool.digest(PATH.read_bytes()), "result.json"
        )
    assert not (root / "result.json").exists()


@pytest.mark.parametrize(
    "path", ["../source.json", "/source.json", "./source.json", "a//b", "a\\b", "a/../b", "a\n/b"]
)
def test_path_escape_rejected(sample, path):
    root, plan = sample
    plan["source"]["path"] = path
    with pytest.raises(ValueError):
        call(sample)
    assert not (root / "freeze.json").exists()


@pytest.mark.parametrize(
    "fault",
    [
        "symlink_input",
        "symlink_parent",
        "hardlink",
        "fifo",
        "existing_output",
        "output_input",
        "pending_exists",
        "pending_symlink",
        "pending_parent_symlink",
    ],
)
def test_filesystem_effects_fail_closed(sample, fault):
    root, plan = sample
    output = "freeze.json"
    if fault == "symlink_input":
        (root / "source.json").rename(root / "real.json")
        (root / "source.json").symlink_to("real.json")
    elif fault == "symlink_parent":
        (root / "alias").symlink_to(root, target_is_directory=True)
        plan["source"]["path"] = "alias/source.json"
    elif fault == "hardlink":
        os.link(root / "source.json", root / "hard.json")
    elif fault == "fifo":
        (root / "source.json").unlink()
        os.mkfifo(root / "source.json")
    elif fault == "existing_output":
        (root / output).write_text("prior")
    elif fault == "output_input":
        output = "source.json"
    elif fault == "pending_exists":
        (root / "future-target.json").write_text("already produced")
    elif fault == "pending_symlink":
        (root / "future-target.json").symlink_to("nonexistent")
    elif fault == "pending_parent_symlink":
        (root / "alias").symlink_to(root, target_is_directory=True)
        plan["pending_outputs"] = ["alias/future-target.json"]
    before = (root / output).read_bytes() if (root / output).is_file() else None
    with pytest.raises((ValueError, OSError)):
        call(sample, output)
    if before is not None:
        assert (root / output).read_bytes() == before
    else:
        assert not (root / output).exists()


@pytest.mark.parametrize(
    "fault",
    [
        "changed_file",
        "rehashed_plan",
        "new_run_id",
        "modified_freeze",
        "missing_binding",
        "tool_hash",
    ],
)
def test_replay_and_drift_rejected(sample, fault):
    root, plan = sample
    receipt = call(sample)["receipt"]
    if fault == "changed_file":
        (root / "tradutor.txt").write_text("Changed instruction")
    elif fault == "rehashed_plan":
        replace_input(sample, "tradutor.txt", b"Changed instruction")
    elif fault == "new_run_id":
        plan["run_id"] = "another-run"
    elif fault == "modified_freeze":
        value = json.loads((root / "freeze.json").read_text())
        value["derived_counts"]["public_unchanged_expected"] = 999
        receipt = bind(root, "freeze.json", value)
    elif fault == "missing_binding":
        value = json.loads((root / "freeze.json").read_text())
        value["files"].pop()
        receipt = bind(root, "freeze.json", value)
    if fault == "tool_hash":
        p = bind(root, "plan.json", plan)
        with pytest.raises(ValueError):
            tool.run(
                root,
                p["path"],
                p["sha256"],
                "0" * 64,
                "checked.json",
                receipt["path"],
                receipt["sha256"],
            )
    else:
        with pytest.raises((ValueError, OSError)):
            call(sample, "checked.json", receipt)
    assert not (root / "checked.json").exists()


def test_verify_after_target_creation_checks_inputs_but_never_approves_output(sample):
    root, _ = sample
    receipt = call(sample)["receipt"]
    (root / "future-target.json").write_text("UNREVIEWED OUTPUT")
    assert call(sample, "verified.json", receipt)["status"] == "INPUT_BINDINGS_VERIFIED"
    result = json.loads((root / "verified.json").read_text())
    assert result["production_approval"] is result["semantic_fidelity_proven"] is False


@pytest.mark.parametrize(
    "location", ["parent_context", "child_context", "freeze_count", "freeze_flag"]
)
@pytest.mark.parametrize("replacement", [1, 1.0])
def test_json_type_confusion_cannot_replay_as_exact_projection(sample, location, replacement):
    root, _ = sample
    if location in ("parent_context", "child_context"):
        name = "context.json" if location == "parent_context" else "assigned-context.json"
        value = json.loads((root / name).read_bytes())
        value[0]["source_document"]["segments"][0]["evaluate"] = replacement
        replace_input(sample, name, value)
        with pytest.raises(ValueError):
            call(sample)
    else:
        receipt = call(sample)["receipt"]
        value = json.loads((root / receipt["path"]).read_bytes())
        if location == "freeze_count":
            value["derived_counts"]["external_controls"] = (
                True if type(replacement) is int else replacement
            )
        else:
            value["pending_locations_absent_at_freeze"] = replacement
        receipt = bind(root, receipt["path"], value)
        with pytest.raises(ValueError):
            call(sample, "checked.json", receipt)
        assert not (root / "checked.json").exists()


def test_pure_synthetic_stress_has_no_public_denominator(sample):
    root, plan = sample
    source = json.loads((root / "source.json").read_bytes())
    plan["purpose"] = "controlled-stress"
    plan["public_basis"] = None
    for item in plan["inventory"]:
        item.update(scope="external-control", segment_id=None, action="translate")
    context = [
        {
            "id": b["id"],
            "source_document": {"domain": "synthetic control", "segments": [{"source": b["text"]}]},
        }
        for b in source
    ]
    replace_input(sample, "context.json", context)
    plan["assignments"]["tradutor"] = deepcopy(plan["assignments"]["auditor"])
    result = call(sample)
    counts = result["derived_counts"]
    assert counts["external_controls"] == counts["to_translate"] == 3
    assert (
        counts["public_baseline"]
        == counts["public_selected"]
        == counts["public_unchanged_expected"]
        == 0
    )


@pytest.mark.parametrize("budget", ["file", "total", "items"])
def test_resource_budget_rejects_before_receipt(sample, monkeypatch, budget):
    root, _ = sample
    monkeypatch.setattr(
        tool, {"file": "MAX_BYTES", "total": "MAX_TOTAL", "items": "MAX_ITEMS"}[budget], 1
    )
    with pytest.raises(ValueError):
        call(sample)
    assert not (root / "freeze.json").exists()


def test_snapshot_CLI_isolated_from_candidate_python_and_rejects_stale_tool_hash(sample):
    root, plan = sample
    snapshot = root / "trusted.py"
    snapshot.write_bytes(PATH.read_bytes())
    poison = root / "poison"
    poison.mkdir()
    marker = root / "executed"
    (poison / "json.py").write_text(
        "from pathlib import Path\nPath("
        + repr(str(marker))
        + ").write_text('executed')\nraise RuntimeError('poison')\n"
    )
    plan_binding = bind(root, "plan.json", plan)
    args = [
        sys.executable,
        "-I",
        "-B",
        str(snapshot),
        "freeze",
        "--root",
        str(root),
        "--plan",
        "plan.json",
        "--plan-sha256",
        plan_binding["sha256"],
        "--tool-sha256",
        hashlib.sha256(snapshot.read_bytes()).hexdigest(),
        "--output",
        "cli-freeze.json",
    ]
    env = dict(os.environ, PYTHONPATH=str(poison))
    result = subprocess.run(args, cwd=poison, env=env, capture_output=True, text=True, timeout=10)
    assert result.returncode == 0, result.stdout + result.stderr
    assert json.loads(result.stdout)["status"] == "INPUTS_FROZEN"
    assert not marker.exists()
    args[-1] = "rejected.json"
    args[-3] = "0" * 64
    result = subprocess.run(args, cwd=poison, env=env, capture_output=True, text=True, timeout=10)
    assert result.returncode == 2 and json.loads(result.stdout)["status"] == "REJECTED"
    assert not (root / "rejected.json").exists()
