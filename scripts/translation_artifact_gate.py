#!/usr/bin/env python3
"""Experimental identity gate: trusted references, actual PDF, no approval effects."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import re
import resource
import subprocess
import stat
import sys
import tempfile
from typing import Any
import xml.etree.ElementTree as ET

SCHEMA = "artifact-identity-v1"
PROFILE_SCHEMA = "artifact-identity-profiles-v2"
DPI = 144
MAX_PAGES = 64
MAX_BYTES = 40_000_000
MAX_CONTRACT_BYTES = 1_000_000
REPO = Path(__file__).resolve().parents[1]
TOOLS = {"text": Path("/usr/bin/pdftotext"), "raster": Path("/usr/bin/pdftoppm")}
KINDS = {"exact_page_text", "exact_page_raster", "semantic_equivalence"}


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha_value(value: Any) -> bool:
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{64}", value) is not None


def parse(data: bytes) -> Any:
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("duplicate JSON key")
            result[key] = value
        return result

    def invalid(value):
        raise ValueError(f"invalid JSON constant: {value}")

    return json.loads(data, object_pairs_hook=unique, parse_constant=invalid)


def fields(value: Any, expected: set[str]) -> None:
    if not isinstance(value, dict) or set(value) != expected:
        raise ValueError("closed schema mismatch")


def integer(value: Any, lower: int, upper: int) -> bool:
    return type(value) is int and lower <= value <= upper


def runtime() -> dict[str, str]:
    return {name: digest(path.read_bytes()) for name, path in TOOLS.items()}


def normalize_text(value: str) -> str:
    # Only whitespace layout is relaxed; no Unicode/case/number normalization.
    return " ".join(value.split())


def bounded_read(path: Path, limit: int) -> bytes:
    descriptor = os.open(path, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW)
    with os.fdopen(descriptor, "rb") as stream:
        if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
            raise ValueError("input must be a regular non-symlink file")
        data = stream.read(limit + 1)
    if len(data) > limit:
        raise ValueError("input byte budget exceeded")
    return data


def subprocess_limits() -> None:
    resource.setrlimit(resource.RLIMIT_AS, (768 * 1024 * 1024, 768 * 1024 * 1024))
    resource.setrlimit(resource.RLIMIT_FSIZE, (24_000_000, 24_000_000))
    resource.setrlimit(resource.RLIMIT_CPU, (30, 30))
    resource.setrlimit(resource.RLIMIT_NOFILE, (128, 128))


def run_bounded(command: list[str], directory: Path, output_limit: int) -> bytes:
    # Files and OS resource limits avoid accumulating unbounded PIPE output.
    with (
        tempfile.TemporaryFile(dir=directory) as stdout,
        tempfile.TemporaryFile(dir=directory) as stderr,
    ):
        subprocess.run(
            command,
            stdout=stdout,
            stderr=stderr,
            check=True,
            timeout=30,
            env={"PATH": "/usr/bin", "LC_ALL": "C", "TZ": "UTC"},
            preexec_fn=subprocess_limits,
        )
        if stderr.tell() > 1_000_000:
            raise ValueError("stderr budget exceeded")
        stdout.seek(0)
        result = stdout.read(output_limit + 1)
        if len(result) > output_limit:
            raise ValueError("process output budget exceeded")
        return result


def confined_output(path: Path) -> Path:
    destination = path.resolve()
    work = REPO / "rag/traducao/work"
    docs = REPO / "docs"
    if not (
        destination.is_relative_to(work)
        or destination.parent == docs
        and destination.name.startswith("translation-verification-")
    ):
        raise ValueError("report output outside experimental area")
    if destination.exists():
        raise ValueError("refusing to overwrite historical report")
    return destination


def snapshot_pdf(
    data: bytes, expected_runtime: dict[str, str], render: bool = True
) -> list[dict[str, Any]]:
    if not data.startswith(b"%PDF-") or len(data) > MAX_BYTES:
        raise ValueError("PDF signature/size outside supported profile")
    if runtime() != expected_runtime:
        raise ValueError("runtime binary hash changed")
    with tempfile.TemporaryDirectory(prefix="artifact-gate-") as directory:
        frozen = Path(directory) / "frozen.pdf"
        frozen.write_bytes(data)
        extracted = run_bounded(
            [str(TOOLS["text"]), "-bbox", str(frozen), "-"],
            Path(directory),
            8_000_000,
        )
        raw = re.sub(rb"<!DOCTYPE[^>]*>", b"", extracted)
        pages = ET.fromstring(raw).findall(".//{*}page")
        if not 1 <= len(pages) <= MAX_PAGES:
            raise ValueError("PDF page budget exceeded or empty")
        result = []
        for number, page in enumerate(pages, 1):
            width, height = float(page.attrib["width"]), float(page.attrib["height"])
            if not all(math.isfinite(v) and 0 < v <= 1000 for v in (width, height)):
                raise ValueError("page dimensions outside bounded render profile")
            text = normalize_text(" ".join(word.text or "" for word in page.findall(".//{*}word")))
            if not render:
                result.append({"page": number, "text": text})
                continue
            prefix = Path(directory) / f"render-{number}"
            run_bounded(
                [
                    str(TOOLS["raster"]),
                    "-f",
                    str(number),
                    "-l",
                    str(number),
                    "-r",
                    str(DPI),
                    "-singlefile",
                    str(frozen),
                    str(prefix),
                ],
                Path(directory),
                1_000_000,
            )
            raster = bounded_read(prefix.with_suffix(".ppm"), 12_000_100)
            match = re.match(rb"P6\s+(\d+)\s+(\d+)\s+255\s", raster)
            if not match:
                raise ValueError("unsupported raster format")
            w, h = int(match[1]), int(match[2])
            if not 0 < w * h <= 4_000_000 or len(raster) - match.end() != w * h * 3:
                raise ValueError("raster truncated or pixel budget exceeded")
            result.append(
                {
                    "page": number,
                    "text": text,
                    "raster_sha256": digest(raster),
                    "width": w,
                    "height": h,
                }
            )
        if runtime() != expected_runtime:
            raise ValueError("runtime changed during verification")
        return result


def validate_contract(contract: Any) -> None:
    if not isinstance(contract, dict):
        raise ValueError("contract must be an object")
    expected_fields = {"schema", "source_sha256", "target_pages", "runtime", "requirements"}
    if contract.get("schema") == PROFILE_SCHEMA:
        expected_fields.add("profiles")
    fields(contract, expected_fields)
    if contract["schema"] not in (SCHEMA, PROFILE_SCHEMA) or not sha_value(
        contract["source_sha256"]
    ):
        raise ValueError("invalid contract version/source hash")
    if not integer(contract["target_pages"], 1, MAX_PAGES):
        raise ValueError("invalid target page count")
    fields(contract["runtime"], set(TOOLS))
    if not all(sha_value(v) for v in contract["runtime"].values()):
        raise ValueError("invalid runtime hashes")
    profiles = ["legacy"]
    if contract["schema"] == PROFILE_SCHEMA:
        profiles = contract["profiles"]
        if (
            not isinstance(profiles, list)
            or not 1 <= len(profiles) <= 8
            or any(not isinstance(p, str) or not p or len(p) > 80 for p in profiles)
            or len(set(profiles)) != len(profiles)
        ):
            raise ValueError("invalid approved profiles")
    requirements = contract["requirements"]
    if not isinstance(requirements, list) or not 1 <= len(requirements) <= MAX_PAGES * 3:
        raise ValueError("invalid requirement budget")
    seen = set()
    locations = set()
    for req in requirements:
        fields(req, {"id", "kind", "page", "source_page", "source_quote", "expected"})
        if not isinstance(req["id"], str) or not req["id"] or req["id"] in seen:
            raise ValueError("invalid/duplicate requirement ID")
        seen.add(req["id"])
        if req["kind"] not in KINDS:
            raise ValueError("unknown checker")
        if not integer(req["page"], 1, contract["target_pages"]) or not integer(
            req["source_page"], 1, MAX_PAGES
        ):
            raise ValueError("invalid physical page")
        if not isinstance(req["source_quote"], str) or not normalize_text(req["source_quote"]):
            raise ValueError("source anchor required")
        key = (req["kind"], req["page"])
        if key in locations:
            raise ValueError("duplicate checker/page")
        locations.add(key)
        expected = req["expected"]
        if req["kind"] == "semantic_equivalence":
            if expected is not None:
                raise ValueError("semantic proof unsupported; expected must be null")
            continue
        if contract["schema"] == PROFILE_SCHEMA:
            fields(expected, set(profiles))
            values = list(expected.values())
        else:
            values = [expected]
        for value in values:
            if req["kind"] == "exact_page_text":
                if not isinstance(value, str) or not value or value != normalize_text(value):
                    raise ValueError("noncanonical/empty expected page text")
            elif not sha_value(value):
                raise ValueError("invalid expected raster hash")
    for page in range(1, contract["target_pages"] + 1):
        if any((kind, page) not in locations for kind in ("exact_page_text", "exact_page_raster")):
            raise ValueError("missing whole-page text/raster obligation")


def evaluate(
    contract_bytes: bytes, trusted_sha256: str, source: bytes, target: bytes
) -> dict[str, Any]:
    report: dict[str, Any] = {
        "schema": SCHEMA,
        "production_approval": False,
        "status": "BLOCKED",
        "contract_sha256": digest(contract_bytes),
        "source_sha256": digest(source),
        "target_sha256": digest(target),
        "checker_sha256": digest(Path(__file__).read_bytes()),
        "requirements": [],
        "scope": "static Poppler text/raster identity with independently trusted references",
        "pdf_file_safety_verified": False,
        "runtime_pin_scope": "two executable files; libraries/fonts require environment freeze",
        "semantic_fidelity_proven": False,
    }
    try:
        if len(contract_bytes) > MAX_CONTRACT_BYTES:
            raise ValueError("contract byte budget exceeded")
        if not sha_value(trusted_sha256) or digest(contract_bytes) != trusted_sha256:
            raise ValueError("untrusted contract digest")
        contract = parse(contract_bytes)
        validate_contract(contract)
        report["contract_schema"] = contract["schema"]
        if digest(source) != contract["source_sha256"]:
            raise ValueError("source hash mismatch")
        source_pages = snapshot_pdf(source, contract["runtime"], render=False)
        target_pages = snapshot_pdf(target, contract["runtime"])
        if len(target_pages) != contract["target_pages"]:
            raise ValueError("target page count mismatch")
        profiles = contract.get("profiles", ["legacy"])
        compatible = set(profiles)
        for req in contract["requirements"]:
            anchor = req["source_page"]
            if (
                anchor > len(source_pages)
                or normalize_text(req["source_quote"]) not in source_pages[anchor - 1]["text"]
            ):
                raise ValueError("source anchor missing")
            actual = target_pages[req["page"] - 1]
            matching = set()
            if req["kind"] == "semantic_equivalence":
                status, observed = "UNPROVEN", None
            else:
                observed = actual["text" if req["kind"] == "exact_page_text" else "raster_sha256"]
                expected_by_profile = (
                    req["expected"]
                    if contract["schema"] == PROFILE_SCHEMA
                    else {"legacy": req["expected"]}
                )
                matching = {p for p, value in expected_by_profile.items() if value == observed}
                compatible.intersection_update(matching)
                status = "PASS" if matching else "FAIL"
            report["requirements"].append(
                {
                    "id": req["id"],
                    "kind": req["kind"],
                    "page": req["page"],
                    "status": status,
                    "expected": req["expected"],
                    "observed": observed,
                    "matching_profiles": sorted(matching),
                }
            )
        report["compatible_profiles"] = sorted(compatible)
        if all(r["status"] == "PASS" for r in report["requirements"]) and compatible:
            report["status"] = "CONSTRAINTS_PASSED"
        elif not compatible and all(r["status"] == "PASS" for r in report["requirements"]):
            report["failure"] = "incoherent approved profile across pages/checkers"
        report["render"] = {
            "dpi": DPI,
            "format": "PPM RGB",
            "runtime": contract["runtime"],
            "pages": len(target_pages),
        }
    except (
        ValueError,
        TypeError,
        KeyError,
        OSError,
        subprocess.SubprocessError,
        ET.ParseError,
        RecursionError,
    ) as error:
        report["failure"] = str(error)
    return report


def verify_saved_report(
    report_bytes: bytes, contract_bytes: bytes, trusted_sha256: str, source: bytes, target: bytes
) -> dict[str, Any]:
    # A stored report is untrusted: recompute from current artifacts, never trust passed/reason.
    actual = evaluate(contract_bytes, trusted_sha256, source, target)
    try:
        if len(report_bytes) > MAX_CONTRACT_BYTES * 4:
            raise ValueError("report byte budget exceeded")
        supplied = parse(report_bytes)
        # Python equality merges bool/int/float; canonical JSON preserves these types.
        matches = json.dumps(supplied, sort_keys=True, ensure_ascii=False) == json.dumps(
            actual, sort_keys=True, ensure_ascii=False
        )
    except (ValueError, RecursionError):
        matches = False
    return {
        "matches_recomputed": matches,
        "recomputed_status": actual["status"],
        "production_approval": False,
        "semantic_fidelity_proven": False,
        "target_sha256": digest(target),
    }


def publish_report(path: Path, result: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor, temporary = tempfile.mkstemp(prefix=".artifact-gate-", dir=path.parent)
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8") as stream:
            json.dump(result, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        # Atomic publication of a complete report, with no overwrite even in races.
        os.link(temporary, path)
    finally:
        Path(temporary).unlink(missing_ok=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--contract", type=Path, required=True)
    parser.add_argument("--trusted-contract-sha256", required=True)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--target", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        destination = confined_output(args.output)
        result = evaluate(
            bounded_read(args.contract, MAX_CONTRACT_BYTES),
            args.trusted_contract_sha256,
            bounded_read(args.source, MAX_BYTES),
            bounded_read(args.target, MAX_BYTES),
        )
        publish_report(destination, result)
    except (OSError, ValueError) as error:
        print(
            json.dumps(
                {
                    "status": "INPUT_OR_EXECUTION_FAILED",
                    "production_approval": False,
                    "failure": str(error),
                }
            ),
            file=sys.stderr,
        )
        return 3
    return 0 if result["status"] == "CONSTRAINTS_PASSED" else 2


if __name__ == "__main__":
    raise SystemExit(main())
