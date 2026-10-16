"""Build and smoke-test isolated synthetic candidates; never mount the real stage."""

import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import time
from typing import Any

import translation_benchmark as fixtures

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "rag/traducao/benchmarks"
CANDIDATES = ("python", "langgraph", "langchain")
DOCKER = ["docker", "--host=unix:///var/run/docker.sock"]


def docker_env() -> dict[str, str]:
    return {
        key: value
        for key, value in os.environ.items()
        if key
        not in (
            "DOCKER_HOST",
            "DOCKER_CONTEXT",
            "DOCKER_TLS",
            "DOCKER_TLS_VERIFY",
            "DOCKER_CERT_PATH",
        )
    }


def context(name: str) -> Path:
    folder = fixtures.prepare(name)
    target = folder / "context"
    (target / "scripts").mkdir(parents=True)
    (target / "dependencies").mkdir()
    for filename in (
        "langgraph.in",
        "langgraph.lock",
        "langchain.in",
        "langchain.lock",
        "provenance.json",
    ):
        source = BASE / "dependencies" / filename
        if any(path.is_symlink() for path in (source, *source.parents)):
            raise ValueError("Symlink in dependencies")
        shutil.copyfile(source, target / "dependencies" / filename)
    for filename in ("Dockerfile", ".dockerignore"):
        shutil.copyfile(BASE / "runtime" / filename, target / filename)
    for filename in (
        "translation_worker.py",
        "translation_benchmark.py",
        "translation_campaign_worker.py",
    ):
        shutil.copyfile(ROOT / "scripts" / filename, target / "scripts" / filename)
    spec = importlib.util.spec_from_file_location(
        "seed_harness", fixtures.STAGE / "harness/harness.py"
    )
    assert spec is not None and spec.loader is not None
    h = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(h)
    names = {"docs/governanca/registro.json", *h.PROJECT_DOCUMENTS}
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
    names.update(f"rag/traducao/{path}" for path in stage_names)
    for name in sorted(names):
        source = ROOT / name
        if any(path.is_symlink() for path in (source, *source.parents)):
            raise ValueError("Symlink in seed")
        destination = target / "seed" / name
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)
    hashes = {
        str(path.relative_to(target)): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in sorted(target.rglob("*"))
        if path.is_file()
    }
    (folder / "context-hashes.json").write_text(json.dumps(hashes, indent=2) + "\n")
    return folder


def build(name: str) -> Path:
    folder = context(name)
    images = {}
    ca = "/etc/ssl/certs/ca-certificates.crt"
    for candidate in CANDIDATES:
        iid = folder / f"{candidate}.iid"
        command = [
            *DOCKER,
            "build",
            "--secret",
            f"id=proxy_ca,src={ca}",
            "--build-arg",
            f"CANDIDATE={candidate}",
            "--iidfile",
            str(iid),
            str(folder / "context"),
        ]
        with (folder / f"build-{candidate}.log").open("w") as log:
            subprocess.run(
                command,
                check=True,
                stdout=log,
                stderr=subprocess.STDOUT,
                env=docker_env(),
                timeout=900,
            )
        image = iid.read_text().strip()
        if not re.fullmatch(r"sha256:[0-9a-f]{64}", image):
            raise ValueError("Invalid image ID")
        images[candidate] = image
        (folder / "images.json").write_text(json.dumps(images, indent=2) + "\n")
        print(f"Built {candidate}: {image}", flush=True)
    return folder


def existing(name: str) -> Path:
    if not re.fullmatch(r"[a-z0-9_-]+", name):
        raise ValueError("Invalid experiment name")
    path = fixtures.STAGE / "work/benchmarks" / name
    if any(p.is_symlink() for p in (path, *path.parents)):
        raise ValueError("Symlink in experiment path")
    if not path.is_dir():
        raise ValueError("Experiment not prepared")
    return path


def run_case(
    folder: Path,
    image: str,
    candidate: str,
    size: int,
    variant: str,
    deadline: float,
    fault: str | None = None,
    resume: bool = False,
    scenario: str = "",
) -> dict[str, Any]:
    if os.getuid() == 0:
        raise ValueError("Synthetic controller requires an unprivileged host UID")
    suffix = ("-fault-" + fault.split(":")[0]) if fault else scenario
    output = folder / "smoke" / f"{candidate}-{size}-{variant}{suffix}"
    if not resume:
        output.mkdir(parents=True, exist_ok=False)
        output.chmod(0o700)
    identifier = f"sot-experiment-{os.getpid()}-{candidate}-{size}-{variant}{suffix}"
    command = [
        *DOCKER,
        "run",
        "--rm",
        "--name",
        identifier,
        "--pull=never",
        "--network=none",
        "--read-only",
        "--cap-drop=ALL",
        "--security-opt=no-new-privileges",
        "--cpus=2",
        "--memory=1g",
        "--pids-limit=128",
        f"--user={os.getuid()}:{os.getgid()}",
        "--tmpfs=/tmp:rw,noexec,nosuid,size=64m",
        "--mount",
        f"type=bind,src={output},dst=/work",
        "--env=HTTP_PROXY=",
        "--env=HTTPS_PROXY=",
        "--env=ALL_PROXY=",
        "--env=NO_PROXY=",
        "--env=http_proxy=",
        "--env=https_proxy=",
        "--env=all_proxy=",
        "--env=no_proxy=",
    ]
    if fault and not resume:
        command.extend(["--env", f"EXPERIMENT_FAULT={fault}"])
    command.extend([image, "--candidate", candidate, "--blocks", str(size), "--variant", variant])
    if resume:
        command.append("--resume")
    timeout = min(900, deadline - time.monotonic())
    if timeout <= 0:
        raise TimeoutError("Campaign budget exhausted")
    start = time.monotonic_ns()
    try:
        completed = subprocess.run(
            command, capture_output=True, text=True, env=docker_env(), timeout=timeout
        )
    except subprocess.TimeoutExpired:
        subprocess.run(
            [*DOCKER, "kill", identifier], capture_output=True, env=docker_env(), timeout=30
        )
        raise
    log = "resume-container.json" if resume else "container.json"
    record = {
        "image": image,
        "candidate": candidate,
        "blocks": size,
        "variant": variant,
        "fault": fault,
        "resume": resume,
        "exit_code": completed.returncode,
        "wall_ns": time.monotonic_ns() - start,
        "stdout": completed.stdout,
        "stderr": completed.stderr,
        "timeout_seconds": timeout,
    }
    (output / log).write_text(json.dumps(record, indent=2) + "\n")
    return record


def smoke(name: str) -> None:
    folder = existing(name)
    images = json.loads((folder / "images.json").read_text())
    if set(images) != set(CANDIDATES) or not all(
        re.fullmatch(r"sha256:[0-9a-f]{64}", v) for v in images.values()
    ):
        raise ValueError("Incomplete or invalid images manifest")
    deadline = time.monotonic() + 7200
    results = []
    for candidate in CANDIDATES:
        for size in (8, 80):
            for variant in (
                "valid",
                "missing-block",
                "number",
                "table-cell",
                "formula",
                "protected-token",
            ):
                record = run_case(folder, images[candidate], candidate, size, variant, deadline)
                results.append(record)
                (folder / "smoke-summary.json").write_text(json.dumps(results, indent=2) + "\n")
                print(candidate, size, variant, record["exit_code"], flush=True)
                if record["exit_code"]:
                    raise RuntimeError("Smoke failed; campaign stopped, inspect artifacts")
        # Completed cursors must revalidate artifacts even when no node is executed.
        for scenario in ("-terminal-good", "-terminal-stale"):
            original = folder / "smoke" / f"{candidate}-8-valid"
            copied = original.with_name(original.name + scenario)
            shutil.copytree(original, copied)
            copied.chmod(0o700)
            if scenario.endswith("stale"):
                with (
                    copied / "case/project/rag/traducao/runs/case/tradutor/full/translated.pdf"
                ).open("ab") as stream:
                    stream.write(b"\nchanged-after-DELIVERED\n")
            record = run_case(
                folder,
                images[candidate],
                candidate,
                8,
                "valid",
                deadline,
                resume=True,
                scenario=scenario,
            )
            report = json.loads((copied / "resume-result.json").read_text())
            expected = 2 if scenario.endswith("stale") else 0
            if record["exit_code"] != expected:
                raise RuntimeError("Completed checkpoint reconciliation failed")
            if expected and (
                report["status"] != "blocked" or "Changed artifacts" not in (report["error"] or "")
            ):
                raise RuntimeError("Stale checkpoint was not rejected for artifact mismatch")
            if len(report["effects"]) != 7:
                raise RuntimeError("Terminal resume changed the effect inventory")
            results.append(record)
        # Inject a real abrupt process exit around an effect, then restart the container.
        for operation in ("before:freeze", "after:freeze"):
            variant = "valid"
            record = run_case(
                folder, images[candidate], candidate, 8, variant, deadline, fault=operation
            )
            if record["exit_code"] != 75:
                raise RuntimeError("Fault injection did not terminate as expected")
            resumed = run_case(
                folder,
                images[candidate],
                candidate,
                8,
                variant,
                deadline,
                fault=operation,
                resume=True,
            )
            report_path = (
                folder
                / "smoke"
                / f"{candidate}-8-valid-fault-{operation.split(':')[0]}"
                / "resume-result.json"
            )
            report = json.loads(report_path.read_text())
            expected_state = "CREATED" if operation.startswith("before:") else "PLANNED"
            if (
                resumed["exit_code"] != 2
                or report["status"] != "blocked"
                or "Uncertain effect" not in (report["error"] or "")
                or report["observed_state"] != expected_state
                or report["effects"] != [["init", "done"], ["freeze", "pending"]]
            ):
                raise RuntimeError("Uncertain effect was not blocked with its original evidence")
            results.extend([record, resumed])
        (folder / "smoke-summary.json").write_text(json.dumps(results, indent=2) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("build", "smoke"))
    parser.add_argument("--name", required=True)
    args = parser.parse_args()
    if args.action == "build":
        print(build(args.name))
    else:
        smoke(args.name)


if __name__ == "__main__":
    main()
