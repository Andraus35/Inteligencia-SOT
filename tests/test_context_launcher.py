"""Continuity drift and mandatory bootstrap tests; all source data synthetic."""

import copy
import importlib.util
import os
from pathlib import Path
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "rag/traducao/harness/context_bootstrap.py"
SPEC = importlib.util.spec_from_file_location("context_bootstrap_under_test", PATH)
bootstrap = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(bootstrap)
sys.path.insert(0, str(ROOT / "rag/traducao/harness/tests"))
helper = __import__("test_harness")
sys.path.pop(0)


@pytest.fixture
def case():
    owner = helper.HarnessTests()
    owner.setUp()
    try:
        yield owner, helper.h
    finally:
        owner.tearDown()


@pytest.mark.parametrize(
    "name",
    [
        "ROADMAP.md",
        "CATÁLOGO.md",
        "atomic-spec.md",
        "docs/HANDOFF-ATUAL.md",
        "rag/traducao/AGENTS.md",
        "rag/traducao/MASTER-AGENTES.md",
        "rag/traducao/MASTER-PROJETO-TRADUCAO.md",
        "rag/traducao/README-HARNESS.md",
    ],
)
def test_real_run_control_refuses_context_drift(case, name):
    owner, h = case
    path = owner.stage.parent.parent / name
    path.write_text(path.read_text() + "\nUnbound changed instructions.\n")
    with pytest.raises(h.GateError):
        h.load_run("case")


def test_legacy_manifest_requires_new_run(case):
    owner, h = case
    path = owner.root / "control/manifest.json"
    manifest = h.read_json(path)
    del manifest["continuity_sha256"]
    h.write_json(path, manifest)
    with pytest.raises(h.GateError):
        h.load_run("case")


def context_for(case):
    owner, h = case
    argv, _ = h.launch_command("case", "coordenador", ["python", "-c", "pass"])
    context = h.read_json(owner.stage / "work/case/coordenador/context.json")
    return argv, context


def test_launcher_always_bootstraps_and_challenges_each_delivery(case):
    argv, context = context_for(case)
    index = argv.index("/stage/harness/context_bootstrap.py")
    assert argv[index - 3 : index + 2] == [
        "python",
        "-I",
        "-B",
        "/stage/harness/context_bootstrap.py",
        "--",
    ]
    proof = bootstrap.proof(context)
    assert proof["verified_before_child"] is True
    assert proof["cognitive_reading_proven"] is False
    _, another = context_for(case)
    assert proof["nonce"] != bootstrap.proof(another)["nonce"]


@pytest.mark.parametrize(
    "kind",
    ["fingerprint", "role", "scope", "nonce", "doc", "local", "general", "contract", "assurance"],
)
def test_bootstrap_refuses_corrupt_or_inconsistent_delivery(case, kind):
    _, original = context_for(case)
    context = copy.deepcopy(original)
    env = context["continuity"]
    snapshot = env["snapshot"]
    if kind == "fingerprint":
        env["fingerprint"] = "0" * 64
    elif kind == "nonce":
        env["nonce"] = "invalid"
    elif kind == "local":
        context["instructions"] += "Changed"
    elif kind == "general":
        context["project_governance"]["documents"]["AGENTS.md"] += "Changed"
    elif kind == "contract":
        name = next(iter(context["agent_contract"]["documents"]))
        context["agent_contract"]["documents"][name] += "Changed"
    else:
        if kind == "role":
            snapshot["role"] = "auditor"
        elif kind == "scope":
            snapshot["scope"] = "."
        elif kind == "doc":
            snapshot["documents"]["ROADMAP.md"]["text"] += "Changed"
        else:
            snapshot["production_approval"] = True
        env["fingerprint"] = helper.hashlib.sha256(bootstrap.encode(snapshot)).hexdigest()
    with pytest.raises(ValueError):
        bootstrap.proof(context)


@pytest.mark.skipif(os.environ.get("TRANSLATION_TEST_DOCKER") != "1", reason="Real Docker opt-in")
@pytest.mark.parametrize("kind", ["valid", "missing", "nonce"])
def test_real_container_delivery_and_receipt_tamper(case, kind):
    owner, h = case
    command = "from pathlib import Path; Path('/stage/runs/case/coordenador/marker.txt').write_text('verified')"
    if kind == "missing":
        command += "; Path('/scratch/context-delivery.json').unlink()"
    elif kind == "nonce":
        command += "; import json; p=Path('/scratch/context-delivery.json'); v=json.loads(p.read_text()); v['nonce']='0'*64; p.write_text(json.dumps(v))"
    if kind == "valid":
        result = h.launch("case", "coordenador", ["python", "-c", command], timeout=30)
        assert result == 0
    else:
        with pytest.raises(h.GateError):
            h.launch("case", "coordenador", ["python", "-c", command], timeout=30)
    assert (owner.root / "coordenador/marker.txt").read_text() == "verified"


@pytest.mark.parametrize("name", ["docs/CONTEXTO-OPERACAO.md", "docs/CONTEXTO-SPEC.md"])
def test_mandatory_context_protocol_is_delivered_and_bound(case, name):
    owner, h = case
    context = h.continuity_context()
    path = owner.stage.parent.parent / name
    assert context["documents"][name]["text"] == path.read_text()
    path.write_text(path.read_text() + "\nChanged mandatory protocol.\n")
    with pytest.raises(h.GateError):
        h.load_run("case")
