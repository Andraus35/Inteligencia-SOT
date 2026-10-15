"""Prepare source-only WMT24++ panels and score a complete public baseline.

This diagnostic does not produce MQM labels, certify models, or approve PDFs.
Download and model execution are separate trusted operations.
"""

from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import stat
import sys
from typing import Any

REVISION = "fd7405c06494bc66a57b25f55d217a72f96e60dc"
MAX_BYTES = 16_000_000
DOMAINS = {"canary", "news", "social", "speech", "literary"}
ROW_FIELDS = {
    "lp",
    "domain",
    "document_id",
    "segment_id",
    "is_bad_source",
    "source",
    "target",
    "original_target",
}


class InvalidEvidence(ValueError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise InvalidEvidence(message)


def digest(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def text_digest(text: str) -> str:
    return digest(text.encode("utf-8"))


def pairs(items: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in items:
        require(key not in result, f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def reject_constant(value: str) -> None:
    raise InvalidEvidence(f"Non-finite JSON: {value}")


def parse(raw: str | bytes) -> Any:
    return json.loads(raw, object_pairs_hook=pairs, parse_constant=reject_constant)


def read_bound(path: Path, expected: str) -> bytes:
    require(
        len(expected) == 64 and all(c in "0123456789abcdef" for c in expected),
        "Expected SHA-256 required",
    )
    # Refuse ordinary symlink/FIFO inputs. This is a trusted-host experiment
    # helper, not the production evaluator's openat race-resistant gate.
    require(not any(p.is_symlink() for p in (path, *path.parents)), "Symlink input")
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, "rb") as stream:
        metadata = os.fstat(stream.fileno())
        require(stat.S_ISREG(metadata.st_mode), "Regular input required")
        require(0 < metadata.st_size <= MAX_BYTES, "Input size outside budget")
        raw = stream.read(MAX_BYTES + 1)
    require(len(raw) <= MAX_BYTES and digest(raw) == expected, "Input SHA mismatch")
    return raw


def write_new(path: Path, value: Any) -> dict[str, str]:
    raw = (json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode()
    require(not any(p.is_symlink() for p in path.parents), "Symlink output parent")
    with path.open("xb") as stream:
        stream.write(raw)
    return {"path": str(path), "sha256": digest(raw)}


def rows_from_bytes(raw: bytes) -> list[dict[str, Any]]:
    rows = [parse(line) for line in raw.decode("utf-8").splitlines()]
    require(0 < len(rows) <= 10_000, "Row budget")
    ids: set[int] = set()
    doc_domains: dict[str, str] = {}
    previous = -1
    for row in rows:
        require(isinstance(row, dict) and set(row) == ROW_FIELDS, "Closed WMT row schema")
        require(row["lp"] == "en-pt_BR", "Expected Brazilian Portuguese locale")
        require(isinstance(row["domain"], str) and row["domain"] in DOMAINS, "Unknown domain")
        require(type(row["is_bad_source"]) is bool, "Strict is_bad_source boolean required")
        require(type(row["segment_id"]) is int and row["segment_id"] >= 0, "Invalid segment ID")
        require(
            row["segment_id"] not in ids and row["segment_id"] > previous,
            "Duplicate or reordered segment ID",
        )
        previous = row["segment_id"]
        ids.add(previous)
        for key in ("document_id", "source", "target", "original_target"):
            require(isinstance(row[key], str) and bool(row[key].strip()), f"Invalid {key}")
        require(len(row["document_id"]) <= 512, "Document ID budget")
        document = row["document_id"]
        require(
            doc_domains.setdefault(document, row["domain"]) == row["domain"],
            "Document crosses domains",
        )
    return rows


def prepare(dataset: Path, dataset_sha: str, output: Path) -> dict[str, Any]:
    raw = read_bound(dataset, dataset_sha)
    rows = rows_from_bytes(raw)
    retained = [r for r in rows if not r["is_bad_source"] and r["domain"] != "canary"]
    require(bool(retained), "No eligible evaluation segments")
    eligible = {r["segment_id"] for r in retained}
    # A source-only document includes excluded neighbouring source text for
    # context. Those rows remain excluded from translation and scoring.
    documents: dict[str, dict[str, Any]] = {}
    for row in rows:
        if row["domain"] == "canary":
            continue
        doc = documents.setdefault(
            row["document_id"],
            {
                "document_id": row["document_id"],
                "domain": row["domain"],
                "segments": [],
            },
        )
        doc["segments"].append(
            {
                "segment_id": row["segment_id"],
                "source": row["source"],
                "source_sha256": text_digest(row["source"]),
                "evaluate": row["segment_id"] in eligible,
            }
        )
    references = [
        {
            "segment_id": r["segment_id"],
            "document_id": r["document_id"],
            "domain": r["domain"],
            "source_sha256": text_digest(r["source"]),
            "reference": r["target"],
            "reference_sha256": text_digest(r["target"]),
        }
        for r in retained
    ]
    excluded = [
        {
            "segment_id": r["segment_id"],
            "document_id": r["document_id"],
            "reason": "canary" if r["domain"] == "canary" else "is_bad_source",
        }
        for r in rows
        if r["segment_id"] not in eligible
    ]
    require(not output.exists() and not output.is_symlink(), "Output directory must be new")
    output.mkdir()
    (output / "candidate").mkdir()
    (output / "auditor").mkdir()
    inputs = write_new(
        output / "candidate/documents.json",
        {
            "schema": "wmt24pp-source-documents-v1",
            "lp": "en-pt_BR",
            "documents": list(documents.values()),
        },
    )
    refs = write_new(
        output / "auditor/references.json",
        {
            "schema": "wmt24pp-references-v1",
            "segments": references,
        },
    )
    exclusions = write_new(output / "auditor/exclusions.json", excluded)
    basis = {
        "schema": "wmt24pp-diagnostic-basis-v1",
        "dataset": "google/wmt24pp",
        "revision": REVISION,
        "dataset_sha256": dataset_sha,
        "lp": "en-pt_BR",
        "reference_field": "target",
        "raw_segments": len(rows),
        "eligible_segments": len(retained),
        "excluded_segments": len(excluded),
        "eligible_documents": len({r["document_id"] for r in retained}),
        "eligible_domains": dict(Counter(r["domain"] for r in retained)),
        "source_panel": inputs,
        "reference_panel": refs,
        "exclusions": exclusions,
        "eligible_order": [r["segment_id"] for r in retained],
        "public_data_contamination_status": "UNKNOWN",
        "human_MQM_of_candidate": False,
        "production_approval": False,
    }
    write_new(output / "basis.json", basis)
    return basis


def aligned_targets(references: Any, candidate: Any) -> tuple[list[str], list[str]]:
    require(
        isinstance(references, dict)
        and set(references) == {"schema", "segments"}
        and references["schema"] == "wmt24pp-references-v1",
        "Invalid references",
    )
    require(
        isinstance(candidate, dict)
        and set(candidate) == {"schema", "model", "segments"}
        and candidate["schema"] == "wmt24pp-candidate-v1",
        "Invalid candidate",
    )
    require(
        isinstance(candidate["model"], str) and bool(candidate["model"].strip()),
        "Model identifier required",
    )
    refs, targets = references["segments"], candidate["segments"]
    require(
        isinstance(refs, list)
        and isinstance(targets, list)
        and 0 < len(refs) == len(targets) <= 10_000,
        "Coverage mismatch",
    )
    seen: set[int] = set()
    for ref, target in zip(refs, targets):
        require(
            isinstance(ref, dict)
            and set(ref)
            == {
                "segment_id",
                "document_id",
                "domain",
                "source_sha256",
                "reference",
                "reference_sha256",
            },
            "Closed reference schema",
        )
        require(
            isinstance(target, dict)
            and set(target)
            == {
                "segment_id",
                "document_id",
                "source_sha256",
                "target",
            },
            "Closed candidate segment schema",
        )
        require(
            type(ref["segment_id"]) is int
            and ref["segment_id"] >= 0
            and ref["segment_id"] not in seen,
            "Invalid or duplicate reference ID",
        )
        seen.add(ref["segment_id"])
        require(type(target["segment_id"]) is int, "Strict candidate ID required")
        for record in (ref, target):
            require(
                isinstance(record["document_id"], str)
                and bool(record["document_id"].strip())
                and len(record["document_id"]) <= 512,
                "Invalid document ID",
            )
            source_sha = record["source_sha256"]
            require(
                isinstance(source_sha, str)
                and len(source_sha) == 64
                and all(c in "0123456789abcdef" for c in source_sha),
                "Invalid source SHA-256",
            )
        for key in ("segment_id", "document_id", "source_sha256"):
            require(target[key] == ref[key], f"Candidate alignment mismatch: {key}")
        require(
            isinstance(ref["domain"], str) and ref["domain"] in DOMAINS - {"canary"},
            "Invalid scored domain",
        )
        require(
            isinstance(ref["reference"], str)
            and bool(ref["reference"].strip())
            and text_digest(ref["reference"]) == ref["reference_sha256"],
            "Reference mismatch",
        )
        require(
            isinstance(target["target"], str) and bool(target["target"].strip()),
            "Empty or malformed candidate target",
        )
    return [t["target"] for t in targets], [r["reference"] for r in refs]


def score(
    references: Path, reference_sha: str, candidate: Path, candidate_sha: str, output: Path
) -> dict[str, Any]:
    refs = parse(read_bound(references, reference_sha))
    targets = parse(read_bound(candidate, candidate_sha))
    hypotheses, gold = aligned_targets(refs, targets)
    # Installed trusted dependency, never code or plugins from the candidate.
    import sacrebleu  # type: ignore[import-not-found]
    from sacrebleu.metrics import BLEU, CHRF  # type: ignore[import-not-found]

    require(sacrebleu.__version__ == "2.5.1", "Pinned SacreBLEU 2.5.1 required")

    def metrics(hyp: list[str], ref: list[str]) -> dict[str, Any]:
        bleu = BLEU(tokenize="13a", smooth_method="exp", effective_order=False)
        chrf = CHRF(char_order=6, word_order=0, beta=2)
        return {
            "BLEU": {
                "score": bleu.corpus_score(hyp, [ref]).score,
                "signature": str(bleu.get_signature()),
            },
            "chrF2": {
                "score": chrf.corpus_score(hyp, [ref]).score,
                "signature": str(chrf.get_signature()),
            },
        }

    domains: dict[str, Any] = {}
    for domain in sorted({r["domain"] for r in refs["segments"]}):
        indices = [idx for idx, r in enumerate(refs["segments"]) if r["domain"] == domain]
        domains[domain] = {
            "segments": len(indices),
            "documents": len({refs["segments"][idx]["document_id"] for idx in indices}),
            **metrics([hypotheses[idx] for idx in indices], [gold[idx] for idx in indices]),
        }
    report = {
        "schema": "wmt24pp-diagnostic-score-v1",
        "status": "DIAGNOSTIC_ONLY",
        "model": targets["model"],
        "reference_sha256": reference_sha,
        "candidate_sha256": candidate_sha,
        "segments": len(hypotheses),
        "documents": len({r["document_id"] for r in refs["segments"]}),
        "metrics": metrics(hypotheses, gold),
        "domains": domains,
        "metric_implementation": "sacrebleu==2.5.1",
        "score_is_fidelity_percentage": False,
        "global_maturity_percentage": None,
        "human_MQM_of_candidate": False,
        "production_approval": False,
        "corpus_approval": False,
    }
    write_new(output, report)
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    prep = commands.add_parser("prepare")
    prep.add_argument("--dataset", type=Path, required=True)
    prep.add_argument("--dataset-sha256", required=True)
    prep.add_argument("--output", type=Path, required=True)
    scoring = commands.add_parser("score")
    scoring.add_argument("--references", type=Path, required=True)
    scoring.add_argument("--reference-sha256", required=True)
    scoring.add_argument("--candidate", type=Path, required=True)
    scoring.add_argument("--candidate-sha256", required=True)
    scoring.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.command == "prepare":
            result = prepare(args.dataset, args.dataset_sha256, args.output)
        else:
            result = score(
                args.references,
                args.reference_sha256,
                args.candidate,
                args.candidate_sha256,
                args.output,
            )
        print(json.dumps(result, ensure_ascii=False, allow_nan=False))
        return 0
    except (InvalidEvidence, ValueError, OSError, ImportError) as exc:
        print(json.dumps({"status": "REJECTED", "error": str(exc)}))
        return 2


if __name__ == "__main__":
    sys.exit(main())
