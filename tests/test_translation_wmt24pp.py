"""Adversarial controls for a public diagnostic, not linguistic quality tests."""

from copy import deepcopy
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

import pytest

PATH = Path(__file__).parents[1] / "scripts/translation_wmt24pp.py"
SPEC = importlib.util.spec_from_file_location("wmt_tool", PATH)
assert SPEC and SPEC.loader
tool = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(tool)


def row(index=0, **changes):
    data = {
        "lp": "en-pt_BR",
        "domain": "news",
        "document_id": "context-document",
        "segment_id": index,
        "is_bad_source": False,
        "source": "Keep the valve closed.",
        "target": "Mantenha a válvula fechada.",
        "original_target": "Deixe a válvula fechada.",
    }
    return dict(data, **changes)


def raw(rows):
    return ("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n").encode()


def test_source_only_panel_keeps_context_excludes_bad_and_canary(tmp_path):
    dataset = tmp_path / "raw.jsonl"
    dataset.write_bytes(
        raw(
            [
                row(0, domain="canary", document_id="canary"),
                row(1, is_bad_source=True, source="Excluded neighbouring context."),
                row(2),
                row(3, source="Check the seal before opening."),
            ]
        )
    )
    output = tmp_path / "panels"
    basis = tool.prepare(dataset, tool.digest(dataset.read_bytes()), output)
    assert basis["eligible_order"] == [2, 3]
    assert basis["eligible_documents"] == 1
    source = json.loads((output / "candidate/documents.json").read_text())
    assert len(source["documents"]) == 1
    assert [s["evaluate"] for s in source["documents"][0]["segments"]] == [False, True, True]
    source_keys = set(source["documents"][0]["segments"][0])
    assert not {"target", "reference", "original_target"} & source_keys
    assert "Mantenha" not in (output / "candidate/documents.json").read_text()
    refs = json.loads((output / "auditor/references.json").read_text())["segments"]
    assert [r["segment_id"] for r in refs] == [2, 3]
    assert refs[0]["reference"] == "Mantenha a válvula fechada."
    assert basis["human_MQM_of_candidate"] is False
    assert basis["production_approval"] is False


@pytest.mark.parametrize(
    "changes",
    [
        {"lp": "en-pt_PT"},
        {"is_bad_source": 0},
        {"segment_id": True},
        {"domain": "unexpected"},
        {"domain": []},
        {"source": ""},
        {"target": None},
        {"document_id": ""},
        {"extra": "ignored approval"},
    ],
)
def test_malformed_dataset_cannot_enter_evaluation(changes):
    with pytest.raises(tool.InvalidEvidence):
        tool.rows_from_bytes(raw([row(**changes)]))


@pytest.mark.parametrize(
    "rows",
    [
        [row(1), row(1)],
        [row(2), row(1)],
        [row(1), row(2, domain="social")],
    ],
)
def test_duplicate_reorder_or_document_domain_change_rejected(rows):
    with pytest.raises(tool.InvalidEvidence):
        tool.rows_from_bytes(raw(rows))


@pytest.mark.parametrize("value", ['{"a":1,"a":2}', '{"a":NaN}', '{"a":Infinity}'])
def test_ambiguous_json_rejected(value):
    with pytest.raises(tool.InvalidEvidence):
        tool.parse(value)


def evidence():
    refs = {
        "schema": "wmt24pp-references-v1",
        "segments": [
            {
                "segment_id": 1,
                "document_id": "doc",
                "domain": "news",
                "source_sha256": tool.text_digest("Keep it closed."),
                "reference": "Mantenha fechado.",
                "reference_sha256": tool.text_digest("Mantenha fechado."),
            }
        ],
    }
    candidate = {
        "schema": "wmt24pp-candidate-v1",
        "model": "fixed-baseline",
        "segments": [
            {
                "segment_id": 1,
                "document_id": "doc",
                "source_sha256": tool.text_digest("Keep it closed."),
                "target": "Mantenha fechado.",
            }
        ],
    }
    return refs, candidate


@pytest.mark.parametrize(
    "mutation", ["omit", "repeat", "replay-source", "rename-doc", "bool-id", "empty", "approval"]
)
def test_candidate_cannot_hide_coverage_replay_or_add_authority(mutation):
    refs, candidate = evidence()
    if mutation == "omit":
        candidate["segments"] = []
    elif mutation == "repeat":
        candidate["segments"] *= 2
    elif mutation == "replay-source":
        candidate["segments"][0]["source_sha256"] = "0" * 64
    elif mutation == "rename-doc":
        candidate["segments"][0]["document_id"] = "new"
    elif mutation == "bool-id":
        candidate["segments"][0]["segment_id"] = True
    elif mutation == "empty":
        candidate["segments"][0]["target"] = " "
    else:
        candidate["production_approval"] = True
    with pytest.raises(tool.InvalidEvidence):
        tool.aligned_targets(refs, candidate)


def test_reference_tamper_and_candidate_reordering_rejected():
    refs, candidate = evidence()
    refs["segments"][0]["reference"] = "Mantenha aberto."
    with pytest.raises(tool.InvalidEvidence):
        tool.aligned_targets(refs, candidate)
    refs, candidate = evidence()
    refs["segments"].append(dict(deepcopy(refs["segments"][0]), segment_id=2))
    candidate["segments"].append(dict(deepcopy(candidate["segments"][0]), segment_id=2))
    candidate["segments"].reverse()
    with pytest.raises(tool.InvalidEvidence):
        tool.aligned_targets(refs, candidate)


def test_input_sha_symlink_and_output_overwrite_rejected(tmp_path):
    dataset = tmp_path / "raw.jsonl"
    dataset.write_bytes(raw([row()]))
    expected = tool.digest(dataset.read_bytes())
    with pytest.raises(tool.InvalidEvidence):
        tool.read_bound(dataset, "0" * 64)
    symlink = tmp_path / "linked.jsonl"
    symlink.symlink_to(dataset)
    with pytest.raises(tool.InvalidEvidence):
        tool.read_bound(symlink, expected)
    output = tmp_path / "existing.json"
    output.write_text("preserve this")
    with pytest.raises(FileExistsError):
        tool.write_new(output, {"approval": True})
    assert output.read_text() == "preserve this"


def test_preparation_cannot_overwrite_previous_panel(tmp_path):
    dataset = tmp_path / "raw.jsonl"
    dataset.write_bytes(raw([row()]))
    output = tmp_path / "panels"
    tool.prepare(dataset, tool.digest(dataset.read_bytes()), output)
    before = (output / "basis.json").read_bytes()
    with pytest.raises(tool.InvalidEvidence):
        tool.prepare(dataset, tool.digest(dataset.read_bytes()), output)
    assert (output / "basis.json").read_bytes() == before


def test_canary_only_cannot_produce_evaluation_panel(tmp_path):
    data = raw([row(domain="canary", document_id="canary")])
    dataset = tmp_path / "raw.jsonl"
    dataset.write_bytes(data)
    with pytest.raises(tool.InvalidEvidence):
        tool.prepare(dataset, tool.digest(data), tmp_path / "panels")
    assert not (tmp_path / "panels").exists()


@pytest.mark.parametrize(
    "field,value,error",
    [
        ("segment_id", -1, "Invalid or duplicate reference ID"),
        ("document_id", "", "Invalid document ID"),
        ("document_id", " ", "Invalid document ID"),
        ("document_id", [], "Invalid document ID"),
        ("document_id", None, "Invalid document ID"),
        ("document_id", "a" * 513, "Invalid document ID"),
        ("source_sha256", 17, "Invalid source SHA-256"),
        ("source_sha256", "A" * 64, "Invalid source SHA-256"),
        ("source_sha256", "0" * 63, "Invalid source SHA-256"),
        ("source_sha256", {"sha": "0" * 64}, "Invalid source SHA-256"),
    ],
)
def test_malformed_joint_reference_and_candidate_rejected_before_metrics(
    tmp_path, field, value, error
):
    refs, candidate = evidence()
    refs["segments"][0][field] = value
    candidate["segments"][0][field] = value
    with pytest.raises(tool.InvalidEvidence, match=error):
        tool.aligned_targets(refs, candidate)
    ref_file, candidate_file, output = (
        tmp_path / "references.json",
        tmp_path / "candidate.json",
        tmp_path / "score.json",
    )
    ref_file.write_text(json.dumps(refs))
    candidate_file.write_text(json.dumps(candidate))
    result = subprocess.run(
        [
            sys.executable,
            "-I",
            str(PATH),
            "score",
            "--references",
            str(ref_file),
            "--reference-sha256",
            tool.digest(ref_file.read_bytes()),
            "--candidate",
            str(candidate_file),
            "--candidate-sha256",
            tool.digest(candidate_file.read_bytes()),
            "--output",
            str(output),
        ],
        capture_output=True,
        text=True,
        timeout=10,
    )
    assert result.returncode == 2
    rejected = json.loads(result.stdout)
    assert rejected["status"] == "REJECTED"
    assert error in rejected["error"]
    assert not output.exists()
