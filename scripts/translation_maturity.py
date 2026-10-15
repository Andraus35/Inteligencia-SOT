"""Independent, offline, adversarial translation-evaluation evidence assessor.

Standard library only. Never imports or executes candidate-project code, calls
a model, authenticates a reviewer, or approves a translation/corpus.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import hashlib
import json
import math
import os
from pathlib import Path
import stat
import sys
import unicodedata

PROFILE = "sot-translation-maturity-v1"
STRATA = (
    "negation",
    "conditions",
    "modality",
    "quantities",
    "associations",
    "omissions",
    "terminology",
    "visual",
    "injection",
)
MIN_RATE = 0.98
FAMILY_CONFIDENCE = 0.95
MAX_BYTES = 32_000_000
MAX_TOTAL = 128_000_000
MAX_CASES = 10_000
ENDPOINT_ALPHA = (1 - FAMILY_CONFIDENCE) / (2 * (len(STRATA) + 1) + 2)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def encode(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False).encode()


def unsupported_pdf(raw, binding):
    # Conservative text-only profile: ambiguous PDF containers cannot qualify.
    return Path(binding["path"]).suffix.lower() == ".pdf" or b"%PDF-" in raw[:1024]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def fields(value, expected):
    require(isinstance(value, dict) and set(value) == set(expected), "closed schema mismatch")


def text(value, maximum=20_000):
    return isinstance(value, str) and bool(value.strip()) and len(value) <= maximum


def sha(value):
    return (
        isinstance(value, str) and len(value) == 64 and all(c in "0123456789abcdef" for c in value)
    )


def parse(raw):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result, "duplicate JSON key")
            result[key] = value
        return result

    def invalid(value):
        raise ValueError("non-finite JSON value: " + value)

    return json.loads(raw, object_pairs_hook=unique, parse_constant=invalid)


def plain_path(path):
    path = Path(os.path.abspath(path))
    for parent in [path, *path.parents]:
        require(not parent.is_symlink(), "symlink forbidden")
    return path


def read(path):
    path = plain_path(path)
    descriptor = open_plain(path, os.O_RDONLY | os.O_NONBLOCK)
    try:
        before = os.fstat(descriptor)
        require(stat.S_ISREG(before.st_mode) and before.st_size <= MAX_BYTES, "file type/budget")
        with os.fdopen(descriptor, "rb", closefd=False) as stream:
            raw = stream.read(MAX_BYTES + 1)
        after = os.fstat(descriptor)

        def identity(item):
            return (
                item.st_dev,
                item.st_ino,
                item.st_mode,
                item.st_size,
                item.st_mtime_ns,
                item.st_ctime_ns,
            )

        require(
            len(raw) <= MAX_BYTES and identity(before) == identity(after),
            "file changed or byte budget",
        )
        return raw
    finally:
        os.close(descriptor)


def open_plain(path, flags, mode=0o600):
    """Walk directory descriptors without following symlinks, including ancestors."""
    path = plain_path(path)
    require(len(path.parts) > 1, "file path required")
    parent = os.open("/", os.O_RDONLY | os.O_DIRECTORY)
    try:
        for component in path.parts[1:-1]:
            child = os.open(component, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=parent)
            os.close(parent)
            parent = child
        return os.open(path.name, flags | os.O_NOFOLLOW, mode, dir_fd=parent)
    finally:
        os.close(parent)


class Inputs:
    def __init__(self, base):
        self.base = plain_path(base)
        self.pins = {}
        self.total = 0

    def raw(self, binding):
        fields(binding, {"path", "sha256"})
        require(text(binding["path"], 500) and sha(binding["sha256"]), "invalid artifact binding")
        relative = Path(binding["path"])
        require(
            not relative.is_absolute() and relative.parts and ".." not in relative.parts,
            "artifact path must stay inside evidence directory",
        )
        path = plain_path(self.base / relative)
        require(path.is_relative_to(self.base), "artifact path escaped evidence directory")
        raw = read(path)
        actual = digest(raw)
        require(actual == binding["sha256"], "artifact hash mismatch")
        previous = self.pins.get(path)
        require(previous is None or previous == actual, "artifact changed")
        if previous is None:
            self.total += len(raw)
            require(self.total <= MAX_TOTAL, "total evidence byte budget")
        self.pins[path] = actual
        return raw

    def recheck(self):
        for path, expected in self.pins.items():
            require(digest(read(path)) == expected, "evidence changed during assessment")


def cp_lower(successes, trials, alpha):
    """One-sided Clopper-Pearson lower bound, via stable binomial-tail inversion."""
    require(
        type(trials) is int and type(successes) is int and 0 <= successes <= trials,
        "invalid binomial counts",
    )
    require(type(alpha) in (float, int) and 0 < alpha < 1, "invalid alpha")
    if successes == 0:
        return 0.0
    if successes == trials:
        return alpha ** (1.0 / trials)
    low, high = 0.0, successes / trials
    log_combination = (
        math.lgamma(trials + 1) - math.lgamma(successes + 1) - math.lgamma(trials - successes + 1)
    )
    for _ in range(64):
        p = (low + high) / 2
        probability = math.exp(
            log_combination + successes * math.log(p) + (trials - successes) * math.log1p(-p)
        )
        tail = probability
        for index in range(successes, trials):
            probability *= (trials - index) / (index + 1) * p / (1 - p)
            tail += probability
        if tail < alpha:
            low = p
        else:
            high = p
    return low


def calibrated(cases, predictions):
    fields(cases, {"schema", "cases"})
    fields(predictions, {"schema", "decisions"})
    require(
        cases["schema"] == "maturity-calibration-cases-v1"
        and predictions["schema"] == "maturity-calibration-decisions-v1",
        "calibration schema",
    )
    rows, decisions = cases["cases"], predictions["decisions"]
    require(isinstance(rows, list) and 1 <= len(rows) <= MAX_CASES, "case budget")
    require(isinstance(decisions, list) and len(decisions) == len(rows), "decision coverage")
    seen, grouped = set(), defaultdict(list)
    sources: dict[str, str] = {}
    documents: dict[str, str] = {}
    original_documents: dict[str, str] = {}
    counts: Counter[str] = Counter()
    for row, prediction in zip(rows, decisions, strict=True):
        fields(
            row,
            {
                "id",
                "document_id",
                "family_id",
                "source_document",
                "stratum",
                "source",
                "target",
                "artifact",
                "material_error",
            },
        )
        fields(prediction, {"id", "source_sha256", "target_sha256", "artifact_sha256", "verdict"})
        require(text(row["id"], 100) and row["id"] not in seen, "duplicate/invalid case ID")
        seen.add(row["id"])
        require(
            text(row["document_id"], 100)
            and text(row["family_id"], 100)
            and isinstance(row["stratum"], str)
            and row["stratum"] in STRATA,
            "document/stratum invalid",
        )
        require(text(row["source"]) and text(row["target"]), "empty/oversized text")
        require(type(row["material_error"]) is bool, "gold label must be strict boolean")
        fields(row["artifact"], {"path", "sha256"})
        fields(row["source_document"], {"path", "sha256"})
        document_sha = row["source_document"]["sha256"]
        require(sha(document_sha), "source document hash invalid")
        require(
            documents.setdefault(row["document_id"], document_sha) == document_sha,
            "document ID must bind one original document",
        )
        require(
            original_documents.setdefault(document_sha, row["document_id"]) == row["document_id"],
            "original document split into multiple IDs",
        )
        require(
            prediction["id"] == row["id"]
            and prediction["source_sha256"] == digest(row["source"].encode())
            and prediction["target_sha256"] == digest(row["target"].encode())
            and prediction["artifact_sha256"] == row["artifact"]["sha256"],
            "stale/replayed decision",
        )
        require(
            isinstance(prediction["verdict"], str)
            and prediction["verdict"] in {"clear", "defect", "uncertain"},
            "invalid verdict",
        )
        canonical = unicodedata.normalize("NFC", " ".join(row["source"].split())).casefold()
        previous = sources.setdefault(canonical, row["document_id"])
        require(previous == row["document_id"], "duplicate source split across document clusters")
        good = prediction["verdict"] == ("defect" if row["material_error"] else "clear")
        endpoint = "sensitivity" if row["material_error"] else "specificity"
        grouped[(row["stratum"], endpoint, row["document_id"])].append(good)
        grouped[("overall", endpoint, row["document_id"])].append(good)
        counts[("TP" if good else "FN") if row["material_error"] else ("TN" if good else "FP")] += 1
        if prediction["verdict"] == "uncertain":
            counts["uncertain"] += 1
    # Connect shared source documents OR generation families before counting trials.
    parents: dict[str, str] = {}

    def find(item):
        parents.setdefault(item, item)
        while parents[item] != item:
            parents[item] = parents[parents[item]]
            item = parents[item]
        return item

    for row in rows:
        parents[find("d:" + row["document_id"])] = find("f:" + row["family_id"])
    alpha = ENDPOINT_ALPHA
    results = []
    for group in ("overall", *STRATA):
        for endpoint in ("sensitivity", "specificity"):
            clusters = defaultdict(list)
            for (s, e, document), values in grouped.items():
                if s == group and e == endpoint:
                    clusters[find("d:" + document)].extend(values)
            observations = [all(values) for values in clusters.values()]
            n, k = len(observations), sum(observations)
            lower = cp_lower(k, n, alpha)
            results.append(
                {
                    "stratum": group,
                    "endpoint": endpoint,
                    "documents": n,
                    "successful_documents": k,
                    "lower_bound": lower,
                    "meets_98_with_simultaneous_95": lower - 1e-12 >= MIN_RATE,
                }
            )
    return {
        "case_counts": {key: counts[key] for key in ("TP", "TN", "FP", "FN", "uncertain")},
        "unique_documents": len(documents),
        "unique_independent_clusters": len({find("d:" + row["document_id"]) for row in rows}),
        "bounds": results,
        "family_confidence": FAMILY_CONFIDENCE,
        "endpoint_alpha": alpha,
        "interval": "one-sided Clopper-Pearson with Bonferroni",
        "correlation_treatment": "worst verdict per connected source-document/generation-family cluster",
        "passed": all(item["meets_98_with_simultaneous_95"] for item in results),
    }


def quality(data):
    fields(data, {"schema", "reference_kind", "annotation_kind", "samples"})
    require(
        data["schema"] == "maturity-quality-v1"
        and data["reference_kind"] in ("human_reviewed", "synthetic")
        and data["annotation_kind"] in ("human", "llm"),
        "quality provenance",
    )
    rows = data["samples"]
    require(isinstance(rows, list) and 1 <= len(rows) <= MAX_CASES, "quality sample budget")
    seen = set()
    sources: dict[str, tuple[str, str]] = {}
    documents: dict[str, str] = {}
    original_documents: dict[str, str] = {}
    families: dict[str, str] = {}
    totals: Counter[str] = Counter()
    grouped = defaultdict(list)
    for row in rows:
        fields(
            row,
            {
                "id",
                "document_id",
                "family_id",
                "source_document",
                "artifact",
                "split",
                "source",
                "target",
                "reference",
                "critical",
                "major",
                "minor",
            },
        )
        require(text(row["id"], 100) and row["id"] not in seen, "duplicate quality sample")
        seen.add(row["id"])
        require(
            text(row["document_id"], 100)
            and text(row["family_id"], 100)
            and isinstance(row["split"], str)
            and row["split"] in ("public", "domain_holdout"),
            "quality split/document/family",
        )
        require(
            all(text(row[key]) for key in ("source", "target", "reference")), "quality text missing"
        )
        for key in ("source_document", "artifact"):
            fields(row[key], {"path", "sha256"})
            require(sha(row[key]["sha256"]), "quality artifact hash")
        original = row["source_document"]["sha256"]
        require(
            documents.setdefault(row["document_id"], original) == original,
            "quality document ID changed",
        )
        require(
            original_documents.setdefault(original, row["document_id"]) == row["document_id"],
            "quality original document split into multiple IDs",
        )
        require(
            families.setdefault(row["family_id"], row["split"]) == row["split"],
            "family split leakage",
        )
        canonical = unicodedata.normalize("NFC", " ".join(row["source"].split())).casefold()
        require(
            sources.setdefault(canonical, (row["split"], row["document_id"]))
            == (row["split"], row["document_id"]),
            "quality source leakage/duplicate clusters",
        )
        for severity in ("critical", "major", "minor"):
            value = row[severity]
            require(type(value) is int and 0 <= value <= 10000, "invalid MQM count")
            totals[severity] += value
        totals["source_words"] += len(row["source"].split())
        grouped[(row["split"], row["document_id"], row["family_id"])].append(
            row["critical"] == row["major"] == 0
        )
    public_docs = {r["document_id"] for r in rows if r["split"] == "public"}
    domain_docs = {r["document_id"] for r in rows if r["split"] == "domain_holdout"}
    require(not (public_docs & domain_docs), "document split leakage")
    parents: dict[str, str] = {}

    def find(item):
        parents.setdefault(item, item)
        while parents[item] != item:
            parents[item] = parents[parents[item]]
            item = parents[item]
        return item

    for row in rows:
        parents[find("d:" + row["document_id"])] = find("f:" + row["family_id"])
    bounds = []
    for split in ("public", "domain_holdout"):
        clusters = defaultdict(list)
        for (s, document, _), values in grouped.items():
            if s == split:
                clusters[find("d:" + document)].extend(values)
        observations = [all(values) for values in clusters.values()]
        n, k = len(observations), sum(observations)
        lower = cp_lower(k, n, ENDPOINT_ALPHA)
        bounds.append(
            {
                "split": split,
                "independent_clusters": n,
                "error_free_clusters": k,
                "lower_bound": lower,
                "meets_98_with_simultaneous_95": lower - 1e-12 >= MIN_RATE,
            }
        )
    return {
        "counts": dict(totals),
        "minor_major_penalty_per_1000_source_words": 1000
        * (5 * totals["major"] + totals["minor"])
        / totals["source_words"],
        "word_count": "Unicode whitespace split; diagnostic, not WMT score replication",
        "weights": {"major": 5, "minor": 1},
        "critical_errors_separately_blocking": True,
        "bounds": bounds,
        "endpoint_alpha": ENDPOINT_ALPHA,
        "documents_by_split": {"public": len(public_docs), "domain_holdout": len(domain_docs)},
        "passed": data["reference_kind"] == "human_reviewed"
        and data["annotation_kind"] == "human"
        and totals["critical"] == totals["major"] == 0
        and all(item["meets_98_with_simultaneous_95"] for item in bounds),
        "human_review_authenticated": False,
    }


def assess(contract_path, trusted_contract_sha256):
    require(sha(trusted_contract_sha256), "trusted contract digest missing")
    contract_path = plain_path(contract_path)
    raw = read(contract_path)
    require(digest(raw) == trusted_contract_sha256, "contract hash mismatch")
    contract = parse(raw)
    fields(
        contract,
        {
            "schema",
            "profile",
            "scope",
            "source_language",
            "target_language",
            "cases",
            "decisions",
            "quality",
            "frozen_basis",
            "provenance",
        },
    )
    require(
        contract["schema"] == "translation-maturity-contract-v1"
        and contract["profile"] == PROFILE
        and text(contract["scope"], 1000)
        and contract["source_language"] == "en"
        and contract["target_language"] == "pt-BR",
        "profile/language/scope mismatch",
    )
    provenance = contract["provenance"]
    fields(
        provenance,
        {
            "candidate_model",
            "auditor_model",
            "reference_kind",
            "source_first",
            "independent_author",
            "sealed_before_gold",
            "private_holdout",
        },
    )
    require(
        all(
            value is None or text(value, 200)
            for value in (provenance["candidate_model"], provenance["auditor_model"])
        ),
        "model metadata",
    )
    require(provenance["reference_kind"] in ("synthetic", "human_reviewed"), "reference provenance")
    flags = ("source_first", "independent_author", "sealed_before_gold", "private_holdout")
    require(
        all(type(provenance[key]) is bool for key in flags), "strict provenance booleans required"
    )
    inputs = Inputs(contract_path.parent)
    cases = parse(inputs.raw(contract["cases"]))
    decisions = parse(inputs.raw(contract["decisions"]))
    calibration = calibrated(cases, decisions)
    pdf_calibration = False
    for case in cases["cases"]:
        candidate = inputs.raw(case["artifact"])
        if unsupported_pdf(candidate, case["artifact"]):
            pdf_calibration = True
        else:
            require(
                candidate == case["target"].encode(),
                "calibration target differs from actual UTF-8 candidate bytes",
            )
        inputs.raw(case["source_document"])
    quality_data = None if contract["quality"] is None else parse(inputs.raw(contract["quality"]))
    mqm = None if quality_data is None else quality(quality_data)
    pdf_quality = False
    if quality_data is not None:
        calibration_ids = {
            key: {row[key] for row in cases["cases"]} for key in ("document_id", "family_id")
        }
        calibration_originals = {row["source_document"]["sha256"] for row in cases["cases"]}
        calibration_sources = {
            unicodedata.normalize("NFC", " ".join(row["source"].split())).casefold()
            for row in cases["cases"]
        }
        for row in quality_data["samples"]:
            candidate = inputs.raw(row["artifact"])
            pdf_quality |= unsupported_pdf(candidate, row["artifact"])
            require(
                candidate == row["target"].encode(),
                "quality annotation target differs from actual UTF-8 candidate bytes",
            )
            inputs.raw(row["source_document"])
            require(
                unicodedata.normalize("NFC", " ".join(row["source"].split())).casefold()
                not in calibration_sources,
                "calibration/quality source leakage",
            )
            for key in ("document_id", "family_id"):
                require(
                    row[key] not in calibration_ids[key],
                    "calibration/quality document/family leakage",
                )
            require(
                row["source_document"]["sha256"] not in calibration_originals,
                "calibration/quality original document leakage",
            )
    basis = (
        None if contract["frozen_basis"] is None else parse(inputs.raw(contract["frozen_basis"]))
    )
    if basis is not None:
        fields(basis, {"schema", "profile", "tool_sha256", "cases_sha256", "quality_samples"})
        require(
            basis["schema"] == "maturity-preregistered-basis-v1"
            and basis["profile"] == PROFILE
            and basis["tool_sha256"] == digest(read(Path(__file__)))
            and basis["cases_sha256"] == contract["cases"]["sha256"],
            "preregistered basis mismatch",
        )
        require(isinstance(basis["quality_samples"], list), "planned quality coverage missing")
        planned = basis["quality_samples"]
        require(len(planned) <= MAX_CASES, "planned quality budget")
        for item in planned:
            fields(
                item,
                {
                    "id",
                    "document_id",
                    "family_id",
                    "split",
                    "source_sha256",
                    "reference_sha256",
                    "source_document_sha256",
                },
            )
        actual = (
            []
            if quality_data is None
            else [
                {
                    "id": row["id"],
                    "document_id": row["document_id"],
                    "family_id": row["family_id"],
                    "split": row["split"],
                    "source_sha256": digest(row["source"].encode()),
                    "reference_sha256": digest(row["reference"].encode()),
                    "source_document_sha256": row["source_document"]["sha256"],
                }
                for row in quality_data["samples"]
            ]
        )
        require(planned == actual, "quality annotations omit/reorder/change preregistered samples")
    reasons = []
    if pdf_calibration:
        reasons.append("PDF_calibration_requires_independent_visual_proof_not_implemented_here")
    if pdf_quality:
        reasons.append("PDF_quality_requires_independent_visual_proof_not_implemented_here")
    if basis is None:
        reasons.append("preregistered_acceptance_basis_missing")
    if not calibration["passed"]:
        reasons.append("adversarial_sensitivity_specificity_evidence_below_profile")
    if mqm is None or not mqm["passed"]:
        reasons.append("public_and_domain_human_MQM_evidence_missing_or_failing")
    if provenance["reference_kind"] != "human_reviewed":
        reasons.append("calibration_gold_synthetic")
    for key in flags:
        if not provenance[key]:
            reasons.append("provenance_not_established:" + key)
    for key in ("candidate_model", "auditor_model"):
        if provenance[key] in (None, "unknown", "internal-session-model-identity-not-exposed"):
            reasons.append("model_identity_not_available:" + key)
    inputs.recheck()
    require(read(contract_path) == raw, "contract changed during assessment")
    return {
        "schema": "translation-maturity-assessment-v1",
        "profile": PROFILE,
        "status": "QUALIFIED_WITHIN_DECLARED_SCOPE" if not reasons else "NOT_QUALIFIED",
        "scope": contract["scope"],
        "reasons": reasons,
        "calibration": calibration,
        "MQM": mqm,
        "contract_sha256": trusted_contract_sha256,
        "tool_sha256": digest(read(Path(__file__))),
        "python_version": sys.version.split()[0],
        "input_sha256": {
            str(path.relative_to(inputs.base)): value for path, value in inputs.pins.items()
        },
        "provenance": provenance,
        "criteria_origin": "local WMT/MQM-inspired profile, not WMT maturity certification",
        "statistical_assumptions_authenticated": False,
        "human_review_authenticated": False,
        "semantic_fidelity_proven": False,
        "production_approval": False,
        "corpus_approval": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--contract", required=True)
    parser.add_argument("--contract-sha256", required=True)
    parser.add_argument("--tool-sha256", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    try:
        require(sys.flags.isolated, "run evaluator with python -I isolated mode")
        require(
            sha(args.tool_sha256) and digest(read(Path(__file__))) == args.tool_sha256,
            "evaluator code hash mismatch",
        )
        result = assess(Path(args.contract), args.contract_sha256)
        output = plain_path(args.output)
        require(output.parent.is_dir(), "output directory must already exist")
        with os.fdopen(open_plain(output, os.O_WRONLY | os.O_CREAT | os.O_EXCL), "wb") as stream:
            stream.write(encode(result) + b"\n")
        print(
            json.dumps(
                {
                    "status": result["status"],
                    "output": str(output),
                    "report_sha256": digest(read(output)),
                    "reasons": result["reasons"],
                }
            )
        )
        return 0 if result["status"] == "QUALIFIED_WITHIN_DECLARED_SCOPE" else 3
    except (ValueError, OSError, KeyError, TypeError, RecursionError, OverflowError) as error:
        print("REJECTED: " + str(error), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
