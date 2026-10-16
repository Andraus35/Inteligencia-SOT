"""Trusted synthetic controller inside an offline experimental container.

No role jobs, models or human approvals are executed here. Harness callbacks are real.
"""

import argparse
from datetime import datetime, timezone
import hashlib
import importlib
import importlib.metadata
import importlib.util
import json
import os
from pathlib import Path
import resource
import shutil
import socket
import sqlite3
import time
from typing import Any, TypedDict

import translation_benchmark as fixtures


def load_harness(stage: Path) -> Any:
    spec = importlib.util.spec_from_file_location(
        "experimental_harness", stage / "harness/harness.py"
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Flow(TypedDict):
    blocked: bool
    state: str


STEPS = (
    "init",
    "freeze",
    "translate-pilot",
    "audit-pilot",
    "translate-full",
    "audit-full",
    "deliver",
)


class Driver:
    """Same callbacks and durable receipt boundary for every candidate."""

    def __init__(self, root: Path, size: int, variant: str):
        self.root = root
        self.stage = root / "project/rag/traducao"
        if not self.stage.exists():
            shutil.copytree("/seed", root / "project")
            (self.stage / "input").mkdir()
            self.source, self.target = fixtures.blocks(size)
            (self.stage / "input/source.pdf").write_bytes(fixtures.pdf(self.source))
        else:
            self.source, self.target = fixtures.blocks(size)
        self.h = load_harness(self.stage)
        self.variant = variant
        self.db = sqlite3.connect(root / "effects.sqlite")
        self.db.execute(
            "CREATE TABLE IF NOT EXISTS effects "
            "(id TEXT PRIMARY KEY, status TEXT, before_hash TEXT, after_hash TEXT, result TEXT)"
        )
        self.db.commit()
        self.callback_ns = 0
        self.checkpoint_ns = 0

    def close(self) -> None:
        self.db.close()

    def world_hash(self) -> str:
        """Bind receipts to all control/document bytes, not a claimed state string."""
        digest = hashlib.sha256()
        for path in sorted(self.stage.rglob("*")):
            if path.is_file() and "work" not in path.relative_to(self.stage).parts:
                digest.update(str(path.relative_to(self.stage)).encode())
                digest.update(path.read_bytes())
        return digest.hexdigest()

    def state(self) -> str:
        path = self.stage / "runs/case/control/manifest.json"
        if not path.exists():
            return "ABSENT"
        # Revalidate source, governance and contracts through the actual harness.
        return str(self.h.load_run("case")[1]["state"])

    def validate_receipts(self) -> None:
        rows = list(self.db.execute("SELECT status, after_hash FROM effects ORDER BY rowid"))
        if any(row[0] != "done" for row in rows):
            raise ValueError("Uncertain effect: pending receipt blocks resume")
        if rows and rows[-1][1] != self.world_hash():
            raise ValueError("Changed artifacts: last receipt no longer matches")
        self.state()

    def step(self, operation: str, flow: Flow) -> Flow:
        if operation not in getattr(self, "operations", STEPS):
            raise ValueError("Unknown operation")
        if flow["blocked"]:
            return flow
        before = self.world_hash()
        row = self.db.execute(
            "SELECT status, after_hash, result FROM effects WHERE id=?", (operation,)
        ).fetchone()
        if row:
            self.state()
            if row[0] != "done" or row[1] != before:
                raise ValueError(
                    "Uncertain effect or changed artifacts: blocked, never replay blindly"
                )
            return json.loads(row[2])
        self.db.execute(
            "INSERT INTO effects VALUES (?, 'pending', ?, NULL, NULL)", (operation, before)
        )
        self.db.commit()
        if os.environ.get("EXPERIMENT_FAULT") == f"before:{operation}":
            os._exit(75)
        callback_started = time.monotonic_ns()
        try:
            result = self.callback(operation)
        finally:
            self.callback_ns += time.monotonic_ns() - callback_started
        if os.environ.get("EXPERIMENT_FAULT") == f"after:{operation}":
            os._exit(75)
        self.db.execute(
            "UPDATE effects SET status='done', after_hash=?, result=? WHERE id=?",
            (self.world_hash(), json.dumps(result), operation),
        )
        self.db.commit()
        return result

    def callback(self, operation: str) -> Flow:
        h = self.h
        root = self.stage / "runs/case"
        blocked = False
        if operation == "init":
            h.init_run("case", "input/source.pdf", "en", "pt-BR")
        elif operation == "freeze":
            h.write_json(
                root / "coordenador/plan.json",
                {
                    "schema_version": 1,
                    "source_language": "en",
                    "target_language": "pt-BR",
                    "privacy": "local",
                    "glossary_approved_by": "SYNTHETIC-TEST-ONLY-NO-HUMAN",
                    "glossary": [],
                    "source_blocks": self.source,
                    "pilot_block_ids": [item["id"] for item in self.source],
                    "tools": [{"name": "fabricated-response", "version": "v2"}],
                    "models": [{"id": "NO-MODEL", "parameters": {}}],
                    "prompt_sha256": "a" * 64,
                },
            )
            h.freeze_plan("case", "runs/case/coordenador/plan.json")
        elif operation.startswith("translate-"):
            batch = operation.split("-", 1)[1]
            target = json.loads(json.dumps(self.target))
            if self.variant == "missing-block":
                target.pop()
            elif self.variant == "number":
                target[1]["text"] = target[1]["text"].replace("10", "100")
            elif self.variant == "table-cell":
                target[3]["cells"][0][1], target[3]["cells"][1][1] = (
                    target[3]["cells"][1][1],
                    target[3]["cells"][0][1],
                )
            elif self.variant == "formula":
                target[4]["preserved_content"] = "R=3*C"
            elif self.variant == "protected-token":
                target[1]["text"] = target[1]["text"].replace("USD", "EUR")
            h.write_json(h.translation_path(root, batch), target)
            (root / f"tradutor/{batch}/translated.pdf").write_bytes(fixtures.pdf(target))
            h.mark_translated("case", batch)
        elif operation.startswith("audit-"):
            batch = operation.split("-", 1)[1]
            _, manifest = h.load_run("case")
            h.write_json(
                root / f"auditor/{batch}/review.json",
                {
                    "schema_version": 1,
                    "role": "auditor",
                    "reviewer": "SYNTHETIC-NOT-A-REVIEW",
                    "batch": batch,
                    "bundle_sha256": h.bundle(root, manifest, batch),
                    "reviewed_block_ids": [item["id"] for item in self.source],
                    "checks": {key: True for key in h.policy()["required_review_checks"]},
                    "findings": [],
                    "limitations": "Fabricated declarations for deterministic tests only.",
                },
            )
            blocked = not h.evaluate("case", batch)["passed"]
        else:
            h.deliver("case")
        return {"blocked": blocked, "state": self.state()}


def checkpoint_fault(phase: str, operation: str) -> None:
    if os.environ.get("EXPERIMENT_FAULT") == f"{phase}-checkpoint:{operation}":
        os._exit(75)


def save_cursor(driver: Driver, cursor: Path, value: Any, operation: str) -> None:
    started = time.monotonic_ns()
    checkpoint_fault("before", operation)
    temporary = cursor.with_suffix(".tmp")
    with temporary.open("w") as stream:
        json.dump(value, stream)
        stream.flush()
        os.fsync(stream.fileno())
    temporary.replace(cursor)
    directory = os.open(cursor.parent, os.O_DIRECTORY)
    try:
        os.fsync(directory)
    finally:
        os.close(directory)
    driver.checkpoint_ns += time.monotonic_ns() - started
    checkpoint_fault("after", operation)


def execute(
    candidate: str, driver: Driver, resume: bool = False, operations: tuple[str, ...] = STEPS
) -> Flow:
    initial: Flow = {"blocked": False, "state": "ABSENT"}
    if candidate == "python":
        # Explicit durable cursor; same receipt reconciliation as other candidates.
        cursor = driver.root / "cursor.json"
        state = json.loads(cursor.read_text()) if cursor.exists() else {"index": 0, "flow": initial}
        for index in range(state["index"], len(operations)):
            state = {"index": index + 1, "flow": driver.step(operations[index], state["flow"])}
            save_cursor(driver, cursor, state, operations[index])
        return state["flow"]
    if candidate == "langchain":
        RunnableLambda = importlib.import_module("langchain_core.runnables").RunnableLambda

        # Actual LCEL composition/dispatch, not a token import; cursor persisted by wrapper.
        cursor = driver.root / "cursor.json"
        state = json.loads(cursor.read_text()) if cursor.exists() else {"index": 0, "flow": initial}
        nodes = []
        for index in range(state["index"], len(operations)):

            def call(flow: Flow, i: int = index) -> Flow:
                result = driver.step(operations[i], flow)
                save_cursor(driver, cursor, {"index": i + 1, "flow": result}, operations[i])
                return result

            nodes.append(RunnableLambda(call))
        if not nodes:
            return state["flow"]
        chain = nodes[0]
        for node in nodes[1:]:
            chain = chain | node
        return chain.invoke(state["flow"], config={"callbacks": [], "recursion_limit": 100})
    if candidate == "langgraph":
        SqliteSaver: Any = importlib.import_module("langgraph.checkpoint.sqlite").SqliteSaver
        graph_api = importlib.import_module("langgraph.graph")
        END, START, StateGraph = graph_api.END, graph_api.START, graph_api.StateGraph

        class MeasuredSaver(SqliteSaver):
            def put(self, config: Any, checkpoint: Any, metadata: Any, new_versions: Any) -> Any:
                operation = (
                    "freeze"
                    if checkpoint.get("channel_values", {}).get("state") == "PLANNED"
                    else "other"
                )
                checkpoint_fault("before", operation)
                started = time.monotonic_ns()
                result = super().put(config, checkpoint, metadata, new_versions)
                driver.checkpoint_ns += time.monotonic_ns() - started
                checkpoint_fault("after", operation)
                return result

            def put_writes(
                self, config: Any, writes: Any, task_id: str, task_path: str = ""
            ) -> None:
                started = time.monotonic_ns()
                try:
                    return super().put_writes(config, writes, task_id, task_path)
                finally:
                    driver.checkpoint_ns += time.monotonic_ns() - started

        graph = StateGraph(Flow)
        previous = START
        for operation in operations:

            def node(flow: Flow, op: str = operation) -> Flow:
                return driver.step(op, flow)

            graph.add_node(operation, node)
            graph.add_edge(previous, operation)
            previous = operation
        graph.add_edge(previous, END)
        with MeasuredSaver.from_conn_string(str(driver.root / "graph.sqlite")) as saver:
            compiled = graph.compile(checkpointer=saver)
            config = {"configurable": {"thread_id": "synthetic-case"}}
            return compiled.invoke(None if resume else initial, config=config, durability="sync")
    raise ValueError("Unknown candidate")


def isolation() -> dict[str, Any]:
    """Observe container controls before importing frameworks or processing data."""
    if os.getuid() == 0:
        raise ValueError("Root runtime forbidden")
    denied = []
    for path in (
        "/root/experiment-forbidden",
        "/app/experiment-forbidden",
        "/seed/experiment-forbidden",
    ):
        try:
            Path(path).write_text("should be denied")
        except OSError:
            denied.append(path)
        else:
            raise ValueError(f"Unexpected write: {path}")
    for name, value in os.environ.items():
        if (
            any(
                token in name.upper()
                for token in ("PROXY", "TOKEN", "SECRET", "API_KEY", "CREDENTIAL")
            )
            and value
        ):
            raise ValueError(f"Unexpected runtime variable: {name}")
    if Path("/var/run/docker.sock").exists() or Path("/run/secrets/proxy_ca").exists():
        raise ValueError("Unexpected host socket/build secret")
    # Network none has only loopback; inspect without sending external traffic.
    interfaces = sorted(path.name for path in Path("/sys/class/net").iterdir())
    if interfaces != ["lo"]:
        raise ValueError(f"Unexpected interfaces: {interfaces}")
    with socket.socket() as sock:
        sock.settimeout(1)
        try:
            sock.connect(("1.1.1.1", 443))
        except OSError:
            pass
        else:
            raise ValueError("Unexpected external connection")
    return {
        "uid": os.getuid(),
        "writes_denied": denied,
        "interfaces": interfaces,
        "network_denied": True,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--candidate", choices=("python", "langgraph", "langchain"), required=True)
    parser.add_argument("--blocks", type=int, choices=(8, 80), default=8)
    parser.add_argument(
        "--variant",
        choices=("valid", "missing-block", "number", "table-cell", "formula", "protected-token"),
        default="valid",
    )
    parser.add_argument("--resume", action="store_true")
    args = parser.parse_args()
    started = time.monotonic_ns()
    started_at = datetime.now(timezone.utc).isoformat()
    limits = isolation()
    root = Path("/work/case")
    root.mkdir(exist_ok=True)
    configuration = {"candidate": args.candidate, "blocks": args.blocks, "variant": args.variant}
    config_path = root / "configuration.json"
    report_path = Path("/work") / ("resume-result.json" if args.resume else "result.json")
    if report_path.exists():
        raise ValueError("Attempt report already exists; preserve history")
    if config_path.exists():
        if not args.resume:
            raise ValueError("Existing case requires explicit --resume")
        if json.loads(config_path.read_text()) != configuration:
            raise ValueError("Checkpoint configuration changed")
    elif args.resume:
        raise ValueError("No configuration to resume")
    else:
        config_path.write_text(json.dumps(configuration))
    driver = Driver(root, args.blocks, args.variant)
    status = "failed"
    artifact_hash: str | None = None
    artifact_hash_error: str | None = None
    observed_state: str | None = None
    observed_state_error: str | None = None
    error = None
    result = None
    try:
        if args.resume:
            driver.validate_receipts()
        result = execute(args.candidate, driver, args.resume)
        driver.validate_receipts()
        expected = "DELIVERED" if args.variant == "valid" else "PILOT_FAILED"
        status = (
            "passed"
            if (
                result["state"] == expected
                and driver.state() == expected
                and result["blocked"] == (args.variant != "valid")
            )
            else "failed"
        )
    except Exception as exc:
        error = f"{type(exc).__name__}: {exc}"
        status = "blocked"
    finally:
        effects = list(driver.db.execute("SELECT id, status FROM effects ORDER BY rowid"))
        try:
            observed_state = driver.state()
            observed_state_error = None
        except Exception as exc:
            observed_state = None
            observed_state_error = f"{type(exc).__name__}: {exc}"
        try:
            artifact_hash = driver.world_hash()
            artifact_hash_error = None
        except Exception as exc:
            artifact_hash = None
            artifact_hash_error = f"{type(exc).__name__}: {exc}"
        driver.close()
    packages = sorted(
        (dist.metadata["Name"], dist.version) for dist in importlib.metadata.distributions()
    )
    report = {
        "schema_version": 1,
        "candidate": args.candidate,
        "blocks": args.blocks,
        "variant": args.variant,
        "status": status,
        "result": result,
        "observed_state": observed_state,
        "observed_state_error": observed_state_error,
        "artifact_hash": artifact_hash,
        "artifact_hash_error": artifact_hash_error,
        "error": error,
        "started_at": started_at,
        "duration_ns": time.monotonic_ns() - started,
        "peak_rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        "effects": effects,
        "isolation": limits,
        "packages": packages,
        "limits": "Synthetic trusted controller, fabricated reviews; not role-job sandbox or translation approval.",
    }
    with report_path.open("x") as stream:
        stream.write(json.dumps(report, indent=2) + "\n")
    print(
        json.dumps(
            {key: report[key] for key in ("candidate", "blocks", "variant", "status", "error")}
        )
    )
    raise SystemExit(0 if status == "passed" else 2)


if __name__ == "__main__":
    main()
