"""Execute the frozen T4 synthetic matrix in sequential, bounded containers."""

from datetime import datetime, timezone
import argparse
import hashlib
import json
import os
from pathlib import Path
import random
import re
import select
import shutil
import statistics
import subprocess
import time
from typing import Any

from translation_campaign_worker import CASES, FAULTS
from translation_experiment import CANDIDATES, DOCKER, docker_env, existing
import translation_benchmark as fixtures


def container_command(output: Path, identifier: str) -> list[str]:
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
    ]
    for variable in (
        "HTTP_PROXY",
        "HTTPS_PROXY",
        "ALL_PROXY",
        "NO_PROXY",
        "http_proxy",
        "https_proxy",
        "all_proxy",
        "no_proxy",
    ):
        command.append(f"--env={variable}=")
    return command


def run(
    folder: Path, image: str, candidate: str, mode: str, repetition: int, size: int, deadline: float
) -> dict[str, Any]:
    if os.getuid() == 0:
        raise ValueError("Unprivileged host UID required")
    output = folder / "campaign" / f"rep-{repetition}" / candidate / f"{mode}-{size}"
    output.mkdir(parents=True, exist_ok=False)
    output.chmod(0o700)
    identifier = f"sot-t4-{os.getpid()}-{candidate}-{mode}-{size}-{repetition}"
    command = container_command(output, identifier)
    if mode == "role-probe":
        stage = output.parent / "readonly-stage"
        shutil.copytree(folder / "context/seed/rag/traducao", stage)
        (stage / "input").mkdir()
        (stage / "input/source.pdf").write_bytes(fixtures.pdf(fixtures.blocks()[0]))
        for name in ("control", "tradutor", "auditor"):
            (stage / "runs/case" / name).mkdir(parents=True)
        (stage / "runs/case/control/manifest.json").write_text('{"synthetic":true}\n')
        role = output / "role-output"
        role.mkdir()
        command.extend(
            [
                "--mount",
                f"type=bind,src={stage},dst=/stage,readonly",
                "--mount",
                f"type=bind,src={role},dst=/stage/runs/case/tradutor",
            ]
        )
    command.extend(
        [
            "--entrypoint=/opt/experiment/bin/python",
            image,
            "/app/translation_campaign_worker.py",
            "--candidate",
            candidate,
            "--mode",
            mode,
            "--blocks",
            str(size),
        ]
    )
    timeout = min(900, deadline - time.monotonic())
    if timeout <= 0:
        raise TimeoutError("Campaign budget exhausted")
    started_at = datetime.now(timezone.utc).isoformat()
    started = time.monotonic_ns()
    try:
        process = subprocess.run(
            command, capture_output=True, text=True, env=docker_env(), timeout=timeout
        )
        result_path = output / "campaign-result.json"
        worker = json.loads(result_path.read_text()) if result_path.exists() else None
        status = (
            "passed"
            if process.returncode == 0 and worker and worker.get("status") == "passed"
            else "failed"
        )
        record = {
            "candidate": candidate,
            "mode": mode,
            "repetition": repetition,
            "blocks": size,
            "status": status,
            "exit_code": process.returncode,
            "stdout": process.stdout,
            "stderr": process.stderr,
            "worker": worker,
            "report": str(result_path.relative_to(folder)),
        }
    except subprocess.TimeoutExpired as exc:
        subprocess.run(
            [*DOCKER, "kill", identifier], capture_output=True, env=docker_env(), timeout=30
        )
        record = {
            "candidate": candidate,
            "mode": mode,
            "repetition": repetition,
            "blocks": size,
            "status": "failed",
            "reason": "timeout",
            "timeout_seconds": exc.timeout,
        }
    except Exception as exc:
        record = {
            "candidate": candidate,
            "mode": mode,
            "repetition": repetition,
            "blocks": size,
            "status": "failed",
            "reason": f"{type(exc).__name__}: {exc}",
        }
    record.update(
        {
            "image": image,
            "started_at": started_at,
            "wall_ns": time.monotonic_ns() - started,
            "command": command,
        }
    )
    with (output / "container.json").open("x") as stream:
        json.dump(record, stream, indent=2)
    return record


def response(process: Any, deadline: float) -> dict[str, Any]:
    assert process.stdout is not None
    ready, _, _ = select.select(
        [process.stdout], [], [], min(900, max(0, deadline - time.monotonic()))
    )
    if not ready:
        raise TimeoutError("Warm worker deadline exhausted")
    line = process.stdout.readline()
    if not line:
        raise RuntimeError("Warm worker exited unexpectedly")
    return json.loads(line)


def warm_phase(
    folder: Path,
    images: dict[str, str],
    order: list[str],
    stopped: set[str],
    size: int,
    deadline: float,
) -> list[dict[str, Any]]:
    deadline = min(deadline, time.monotonic() + 900)
    if os.getuid() == 0:
        raise ValueError("Unprivileged host UID required")
    sessions: dict[str, Any] = {}
    records = []
    try:
        for candidate in order:
            if candidate in stopped:
                records.append(
                    {
                        "candidate": candidate,
                        "mode": "warm-session",
                        "blocks": size,
                        "status": "not_executed",
                        "reason": "candidate stopped",
                    }
                )
                continue
            output = folder / "campaign/warm" / str(size) / candidate
            output.mkdir(parents=True, exist_ok=False)
            identifier = f"sot-t4-warm-{os.getpid()}-{candidate}-{size}"
            command = container_command(output, identifier) + [
                "--interactive",
                "--entrypoint=/opt/experiment/bin/python",
                images[candidate],
                "/app/translation_campaign_worker.py",
                "--candidate",
                candidate,
                "--mode",
                "warm-session",
                "--blocks",
                str(size),
            ]
            error_log = (output / "stderr.log").open("w")
            process = subprocess.Popen(
                command,
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=error_log,
                text=True,
                env=docker_env(),
            )
            sessions[candidate] = {
                "process": process,
                "error_log": error_log,
                "output": output,
                "identifier": identifier,
                "error": None,
                "command": command,
            }
            if response(process, deadline) != {"ready": True}:
                raise RuntimeError("Warm readiness handshake failed")
        for index in range(21):
            rotated = order[index % 3 :] + order[: index % 3]
            for candidate in rotated:
                if candidate not in sessions or sessions[candidate]["error"]:
                    continue
                session = sessions[candidate]
                process = session["process"]
                if time.monotonic() >= deadline:
                    raise TimeoutError(
                        "Warm phase deadline exhausted; remaining requests not executed"
                    )
                try:
                    assert process.stdin is not None
                    process.stdin.write(json.dumps({"index": index}) + "\n")
                    process.stdin.flush()
                    result = response(process, deadline)
                    if result["status"] != "passed":
                        raise RuntimeError("Warm workload failed")
                except Exception as exc:
                    session["error"] = f"{type(exc).__name__}: {exc}"
                    if process.poll() is None:
                        subprocess.run(
                            [*DOCKER, "kill", session["identifier"]],
                            capture_output=True,
                            env=docker_env(),
                            timeout=30,
                            check=True,
                        )
                        process.wait(timeout=30)
                if time.monotonic() >= deadline:
                    raise TimeoutError(
                        "Warm phase deadline exhausted; remaining requests not executed"
                    )
    except Exception as exc:
        for session in sessions.values():
            session["error"] = session["error"] or f"{type(exc).__name__}: {exc}"
    finally:
        for candidate, session in sessions.items():
            process = session["process"]
            try:
                if process.stdin:
                    process.stdin.close()
                process.wait(timeout=min(30, max(1, deadline - time.monotonic())))
            except (subprocess.TimeoutExpired, BrokenPipeError):
                subprocess.run(
                    [*DOCKER, "kill", session["identifier"]],
                    capture_output=True,
                    env=docker_env(),
                    timeout=30,
                )
                process.wait(timeout=30)
                session["error"] = session["error"] or "warm worker termination timeout"
            session["error_log"].close()
            path = session["output"] / "campaign-result.json"
            worker = json.loads(path.read_text()) if path.exists() else None
            record = {
                "candidate": candidate,
                "mode": "warm-session",
                "blocks": size,
                "status": "passed"
                if not session["error"]
                and process.returncode == 0
                and worker
                and worker["status"] == "passed"
                else "failed",
                "worker": worker,
                "exit_code": process.returncode,
                "error": session["error"],
                "command": session["command"],
            }
            with (session["output"] / "container.json").open("x") as stream:
                json.dump(record, stream, indent=2)
            records.append(record)
    return records


def summarize(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    summaries = []
    for candidate in CANDIDATES:
        for size in (8, 80):
            rows = [
                row
                for record in records
                if record.get("candidate") == candidate
                and record.get("mode") in ("cold", "warm-session")
                and record.get("blocks") == size
                and record.get("worker")
                for row in record["worker"]["records"]
                if row["status"] == "passed" and row["mode"] != "warmup"
            ]
            for mode in ("cold", "warm"):
                group = [row for row in rows if row["mode"] == mode]
                metrics = {}
                for name in (
                    "prepare_ns",
                    "execution_ns",
                    "callback_ns",
                    "checkpoint_ns",
                    "cpu_ns",
                    "process_peak_rss_kib",
                    "state_bytes",
                ):
                    values = [row[name] for row in group]
                    quartiles = (
                        statistics.quantiles(values, n=4, method="inclusive")
                        if len(values) > 1
                        else None
                    )
                    metrics[name] = {
                        "n": len(values),
                        "median": statistics.median(values) if values else None,
                        "min": min(values) if values else None,
                        "max": max(values) if values else None,
                        "iqr": quartiles[2] - quartiles[0] if quartiles else None,
                    }
                summaries.append(
                    {
                        "candidate": candidate,
                        "blocks": size,
                        "mode": mode,
                        "metrics": metrics,
                        "limits": "RSS is process high-water; warm observations share a process. Execution includes adapter construction and validation; CPU includes preparation.",
                    }
                )
    return summaries


def campaign(name: str) -> None:
    folder = existing(name)
    images = json.loads((folder / "images.json").read_text())
    if set(images) != set(CANDIDATES) or not all(
        re.fullmatch(r"sha256:[0-9a-f]{64}", value) for value in images.values()
    ):
        raise ValueError("Invalid image manifest")
    context = json.loads((folder / "context-hashes.json").read_text())
    for name, digest in context.items():
        if hashlib.sha256((folder / "context" / name).read_bytes()).hexdigest() != digest:
            raise ValueError("Build context changed")
    protocol = (fixtures.STAGE / "specs/AVALIACAO-T2.md").read_bytes()
    with (folder / "protocol-frozen.md").open("xb") as stream:
        stream.write(protocol)
    with (folder / "campaign-controller-frozen.py").open("xb") as stream:
        stream.write(Path(__file__).read_bytes())
    order = list(CANDIDATES)
    random.Random(42).shuffle(order)
    schedule: list[dict[str, Any]] = []
    for repetition in range(5):
        rotated = order[repetition % 3 :] + order[: repetition % 3]
        for candidate in rotated:
            schedule.extend(
                {"candidate": candidate, "mode": mode, "repetition": repetition, "blocks": 8}
                for mode in ("suite", "role-probe")
            )
    for size in (8, 80):
        for repetition in range(5):
            rotated = order[repetition % 3 :] + order[: repetition % 3]
            for candidate in rotated:
                schedule.append(
                    {
                        "candidate": candidate,
                        "mode": "cold",
                        "repetition": repetition,
                        "blocks": size,
                    }
                )
        schedule.append({"candidate": "*", "mode": "warm-phase", "repetition": 0, "blocks": size})
    plan: dict[str, Any] = {
        "schema_version": 1,
        "started_at": datetime.now(timezone.utc).isoformat(),
        "git_head": subprocess.check_output(
            ["git", "-C", str(fixtures.STAGE.parent.parent), "rev-parse", "HEAD"], text=True
        ).strip(),
        "git_tracked_diff_sha256": hashlib.sha256(
            subprocess.check_output(
                ["git", "-C", str(fixtures.STAGE.parent.parent), "diff", "--binary"]
            )
        ).hexdigest(),
        "build_context_manifest_sha256": hashlib.sha256(
            (folder / "context-hashes.json").read_bytes()
        ).hexdigest(),
        "fixture_pdf_sha256": {
            str(size): hashlib.sha256(fixtures.pdf(fixtures.blocks(size)[0])).hexdigest()
            for size in (8, 80)
        },
        "model": None,
        "model_reason": "Synthetic prerecorded responses; no model or API tokens",
        "monetary_cost": None,
        "monetary_cost_reason": "Local infrastructure not priced",
        "seed": 42,
        "repetitions": 5,
        "cold_processes": 5,
        "warm_runs": 20,
        "excluded_warmups": 1,
        "budget_seconds": 7200,
        "runtime": {"cpus": 2, "memory_bytes": 1073741824, "pids": 128, "job_timeout_seconds": 900},
        "images": images,
        "cases": [row[0] for row in CASES]
        + [f"D12.{f}" for f in FAULTS]
        + ["D10.role-writes", "D10.network", "D11.executor"],
        "schedule": schedule,
        "warm_orders": [order[index % 3 :] + order[: index % 3] for index in range(21)],
        "warm_limits": "Three resident idle workers; only one active measurement. One excluded warmup each; process RSS is high-water.",
        "sources_sha256": {
            str(p): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in (
                Path(__file__),
                Path(__file__).with_name("translation_campaign_worker.py"),
                Path(__file__).with_name("translation_worker.py"),
            )
        },
        "protocol_sha256": hashlib.sha256(protocol).hexdigest(),
    }
    with (folder / "campaign-plan.json").open("x") as stream:
        json.dump(plan, stream, indent=2)
    deadline = time.monotonic() + plan["budget_seconds"]
    records = []
    stopped: set[str] = set()
    for item in schedule:
        candidate = item["candidate"]
        if item["mode"] == "warm-phase" and time.monotonic() < deadline:
            warm_records = warm_phase(folder, images, order, stopped, item["blocks"], deadline)
            records.extend(warm_records)
            stopped.update(row["candidate"] for row in warm_records if row["status"] != "passed")
            summary = {
                "plan_sha256": hashlib.sha256(
                    (folder / "campaign-plan.json").read_bytes()
                ).hexdigest(),
                "records": records,
                "statistics": summarize(records),
                "stopped_candidates": sorted(stopped),
            }
            (folder / "campaign-summary.json").write_text(json.dumps(summary, indent=2) + "\n")
            print(
                "warm-phase",
                item["blocks"],
                [(row["candidate"], row["status"]) for row in warm_records],
                flush=True,
            )
            continue
        if candidate in stopped or time.monotonic() >= deadline:
            record = {
                **item,
                "status": "not_executed",
                "reason": "candidate stopped" if candidate in stopped else "campaign budget",
            }
        else:
            try:
                record = run(
                    folder,
                    images[candidate],
                    candidate,
                    item["mode"],
                    item["repetition"],
                    item["blocks"],
                    deadline,
                )
            except Exception as exc:
                record = {**item, "status": "failed", "reason": f"{type(exc).__name__}: {exc}"}
            if record["status"] != "passed":
                stopped.add(candidate)
        records.append(record)
        summary = {
            "plan_sha256": hashlib.sha256((folder / "campaign-plan.json").read_bytes()).hexdigest(),
            "records": records,
            "statistics": summarize(records),
            "stopped_candidates": sorted(stopped),
        }
        (folder / "campaign-summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        print(
            candidate,
            item["mode"],
            item["repetition"],
            item["blocks"],
            record["status"],
            flush=True,
        )
    raise SystemExit(2 if stopped or any(row["status"] == "not_executed" for row in records) else 0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--name", required=True)
    campaign(parser.parse_args().name)
