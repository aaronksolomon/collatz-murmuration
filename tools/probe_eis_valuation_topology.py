#!/usr/bin/env python3
"""Audit dyadic--ternary tree coupling on pinned EIS control triples."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import sys
import time
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Sequence, TextIO

PAIR_SHA256 = "18b9997f5a874c16e7f6bb0052901fb020edfbe3092c62689073719955db9e5c"
PAIR_RECORDS = 3_622
TRIPLE_SHA256 = "00bbd0bb18df1a45324628035a2b7addd57947c33c518797ca49717dcc0fce81"
TRIPLE_RECORDS = 762
ACCEPTED_TRIPLES = 54
SCHEMA_VERSION = 1
SIGNATURES = ("eq", "01", "02", "12")
PAIR_LABELS = SIGNATURES[1:]


@dataclass(frozen=True)
class OutputPaths:
    """Durable output paths for one valuation-topology run."""

    triples: Path
    rows: Path
    controls: Path
    contingency: Path
    events: Path
    checkpoint: Path
    summary: Path

    def all_paths(self) -> tuple[Path, ...]:
        return (
            self.triples,
            self.rows,
            self.controls,
            self.contingency,
            self.events,
            self.checkpoint,
            self.summary,
        )


def output_paths(prefix: Path) -> OutputPaths:
    """Return all paths derived from an output prefix."""
    return OutputPaths(
        triples=prefix.with_name(prefix.name + "-triples.jsonl"),
        rows=prefix.with_name(prefix.name + "-rows.csv"),
        controls=prefix.with_name(prefix.name + "-controls.csv"),
        contingency=prefix.with_name(prefix.name + "-contingency.csv"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def file_identity(path: Path) -> tuple[str, int]:
    """Return the SHA-256 digest and line count of ``path``."""
    digest = hashlib.sha256()
    records = 0
    with path.open("rb") as handle:
        for line in handle:
            digest.update(line)
            records += 1
    return digest.hexdigest(), records


def valuation(value: int, prime: int) -> int:
    """Return the nonnegative ``prime``-adic valuation of a nonzero integer."""
    value = abs(value)
    if value == 0:
        raise ValueError("valuation of zero is not finite")
    depth = 0
    while value % prime == 0:
        value //= prime
        depth += 1
    return depth


def tree_signature(values: dict[str, int]) -> tuple[str, int, int]:
    """Return signature, baseline, and excess for one ultrametric triple."""
    ordered = tuple(values[label] for label in PAIR_LABELS)
    baseline = min(ordered)
    if ordered.count(baseline) < 2:
        raise ArithmeticError("ultrametric minimum is not attained twice")
    maximum = max(ordered)
    if maximum == baseline:
        return "eq", baseline, 0
    close = [label for label in PAIR_LABELS if values[label] == maximum]
    if len(close) != 1:
        raise ArithmeticError("non-equilateral tree lacks a unique close pair")
    return close[0], baseline, maximum - baseline


def convolve(left: Counter[int], right: Counter[int]) -> Counter[int]:
    """Convolve two exact integer distributions."""
    result: Counter[int] = Counter()
    for left_value, left_count in left.items():
        for right_value, right_count in right.items():
            result[left_value + right_value] += left_count * right_count
    return result


def row_alignment_distribution(fixed: Sequence[str], movable: Sequence[str]) -> Counter[int]:
    """Count aligned forks under every permutation of rowwise movable labels."""
    counts = tuple(Counter(movable)[label] for label in SIGNATURES)
    states: dict[tuple[tuple[int, ...], int], int] = {(counts, 0): 1}
    for fixed_label in fixed:
        next_states: dict[tuple[tuple[int, ...], int], int] = defaultdict(int)
        for (remaining, aligned), ways in states.items():
            for index, available in enumerate(remaining):
                if available == 0:
                    continue
                movable_label = SIGNATURES[index]
                updated = list(remaining)
                updated[index] -= 1
                gain = int(fixed_label != "eq" and fixed_label == movable_label)
                next_states[(tuple(updated), aligned + gain)] += ways * available
        states = next_states
    distribution: Counter[int] = Counter()
    for (remaining, aligned), ways in states.items():
        if any(remaining):
            raise ArithmeticError("permutation dynamic program did not exhaust labels")
        distribution[aligned] += ways
    if sum(distribution.values()) != math.factorial(len(fixed)):
        raise ArithmeticError("row permutation denominator mismatch")
    return distribution


def stratified_alignment_distribution(
    records: Sequence[dict[str, object]],
) -> tuple[Counter[int], int]:
    """Return the exact row-stratified cross-prime alignment distribution."""
    by_row: dict[tuple[int, int], list[dict[str, object]]] = defaultdict(list)
    for record in records:
        by_row[(int(record["n"]), int(record["u"]))].append(record)
    distribution: Counter[int] = Counter({0: 1})
    denominator = 1
    for row_records in by_row.values():
        fixed = [str(record["v2_signature"]) for record in row_records]
        movable = [str(record["v3_signature"]) for record in row_records]
        row_distribution = row_alignment_distribution(fixed, movable)
        distribution = convolve(distribution, row_distribution)
        denominator *= math.factorial(len(row_records))
    if sum(distribution.values()) != denominator:
        raise ArithmeticError("stratified permutation denominator mismatch")
    return distribution, denominator


def label_symmetry_distribution(favorable_counts: Iterable[int]) -> Counter[int]:
    """Count successes under independent uniform labels in each triple."""
    distribution: Counter[int] = Counter({0: 1})
    trials = 0
    for favorable in favorable_counts:
        if favorable not in {1, 2, 3}:
            raise ArithmeticError("invalid favorable pair-label count")
        distribution = convolve(distribution, Counter({0: 3 - favorable, 1: favorable}))
        trials += 1
    if sum(distribution.values()) != 3**trials:
        raise ArithmeticError("pair-label symmetry denominator mismatch")
    return distribution


def upper_tail(distribution: Counter[int], observed: int) -> tuple[int, int]:
    """Return the exact upper-tail numerator and denominator."""
    denominator = sum(distribution.values())
    numerator = sum(count for value, count in distribution.items() if value >= observed)
    return numerator, denominator


def _write_json_line(handle: TextIO, payload: dict[str, object]) -> None:
    handle.write(json.dumps(payload, separators=(",", ":"), sort_keys=True) + "\n")


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def checkpoint(
    path: Path,
    *,
    status: str,
    scanned: int,
    accepted: int,
    command: str,
    session_name: str,
) -> None:
    """Write a durable atomic checkpoint."""
    _write_json_atomic(
        path,
        {
            "schema_version": SCHEMA_VERSION,
            "status": status,
            "scanned_triples": scanned,
            "accepted_triples": accepted,
            "command": command,
            "session_name": session_name,
            "updated_at": time.time(),
        },
    )


def _pair_label(root_ids: Sequence[str], left: str, right: str) -> str:
    indices = sorted((root_ids.index(left), root_ids.index(right)))
    return f"{indices[0]}{indices[1]}"


def _collect_pair_data(
    triple: dict[str, object],
    pair_by_id: dict[int, dict[str, object]],
    root_ids: list[str],
) -> tuple[dict[str, dict[str, int]], dict[str, int]]:
    """Validate and collect the three pair records for one triple."""
    n, u, determinant, residue = (int(triple[key]) for key in ("n", "u", "D", "residue"))
    pair_data: dict[str, dict[str, int]] = {}
    root_rho: dict[str, int] = {}
    for pair_id in triple["pair_ids"]:
        pair = pair_by_id[int(pair_id)]
        pair_context = tuple(int(pair[key]) for key in ("n", "u", "D", "residue"))
        if pair_context != (n, u, determinant, residue):
            raise ArithmeticError("pair and triple row/residue mismatch")
        left_id, right_id = str(pair["left_id"]), str(pair["right_id"])
        if left_id not in root_ids or right_id not in root_ids:
            raise ArithmeticError("pair endpoints do not belong to triple")
        left_rho, right_rho = int(pair["left_rho"]), int(pair["right_rho"])
        stored_q = int(pair["wrap_quotient"])
        if right_rho - left_rho != stored_q * determinant:
            raise ArithmeticError("stored affine quotient does not reconstruct numerator difference")
        for identity, numerator in ((left_id, left_rho), (right_id, right_rho)):
            previous = root_rho.setdefault(identity, numerator)
            if previous != numerator:
                raise ArithmeticError("root numerator is inconsistent across pair records")
        label = _pair_label(root_ids, left_id, right_id)
        if label in pair_data:
            raise ArithmeticError("duplicate pair label in triple")
        pair_data[label] = {
            "pair_id": int(pair["pair_id"]),
            "difference_arc": int(pair["difference_arc"]),
            "common_arc": int(pair["longest_common_cyclic_arc"]),
        }
    if set(pair_data) != set(PAIR_LABELS) or set(root_rho) != set(root_ids):
        raise ArithmeticError("triple does not contain its three complete pairs")
    return pair_data, root_rho


def _quotient_valuations(
    root_ids: Sequence[str], root_rho: dict[str, int], determinant: int
) -> tuple[dict[str, int], dict[int, dict[str, int]]]:
    """Return exact ordered quotients and their dyadic/ternary valuations."""
    quotients: dict[str, int] = {}
    valuations: dict[int, dict[str, int]] = {2: {}, 3: {}}
    for label in PAIR_LABELS:
        first, second = int(label[0]), int(label[1])
        difference = root_rho[root_ids[second]] - root_rho[root_ids[first]]
        quotient, remainder = divmod(difference, determinant)
        if remainder or quotient == 0:
            raise ArithmeticError("ordered affine quotient is not a nonzero integer")
        quotients[label] = quotient
        for prime in (2, 3):
            valuations[prime][label] = valuation(quotient, prime)
    return quotients, valuations


def analyze_triple(triple: dict[str, object], pair_by_id: dict[int, dict[str, object]]) -> dict[str, object]:
    """Construct and validate one complete valuation-topology record."""
    root_ids = sorted(str(value) for value in triple["root_ids"])
    if len(root_ids) != 3 or len(set(root_ids)) != 3:
        raise ArithmeticError("triple does not contain three distinct roots")
    if int(triple["distinct_necklaces"]) != 3:
        raise ArithmeticError("accepted control triple is not cross-necklace")
    n = int(triple["n"])
    u = int(triple["u"])
    determinant = int(triple["D"])
    residue = int(triple["residue"])
    pair_data, root_rho = _collect_pair_data(triple, pair_by_id, root_ids)
    quotients, valuations = _quotient_valuations(root_ids, root_rho, determinant)

    signatures: dict[int, tuple[str, int, int]] = {prime: tree_signature(valuations[prime]) for prime in (2, 3)}
    arc_values = {label: pair_data[label]["difference_arc"] for label in PAIR_LABELS}
    common_values = {label: pair_data[label]["common_arc"] for label in PAIR_LABELS}
    result: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "triple_id": int(triple["triple_id"]),
        "n": n,
        "u": u,
        "D": determinant,
        "residue": residue,
        "root_ids": root_ids,
        "root_numerators": [root_rho[identity] for identity in root_ids],
        "pair_ids": {label: pair_data[label]["pair_id"] for label in PAIR_LABELS},
        "quotients": quotients,
        "v2": valuations[2],
        "v3": valuations[3],
        "v2_signature": signatures[2][0],
        "v3_signature": signatures[3][0],
        "v2_baseline": signatures[2][1],
        "v3_baseline": signatures[3][1],
        "v2_excess": signatures[2][2],
        "v3_excess": signatures[3][2],
        "difference_arcs": arc_values,
        "common_arcs": common_values,
    }
    for prime in (2, 3):
        signature = signatures[prime][0]
        result[f"v{prime}_arc_min"] = signature != "eq" and arc_values[signature] == min(arc_values.values())
        result[f"v{prime}_common_max"] = signature != "eq" and common_values[signature] == max(common_values.values())
    return result


def _joint_class(record: dict[str, object]) -> str:
    left = str(record["v2_signature"])
    right = str(record["v3_signature"])
    if left == "eq" and right == "eq":
        return "eq_eq"
    if left != "eq" and right == "eq":
        return "fork_eq"
    if left == "eq" and right != "eq":
        return "eq_fork"
    return "fork_aligned" if left == right else "fork_transverse"


def _metric_control(records: Sequence[dict[str, object]], prime: int, metric: str) -> tuple[int, Counter[int]]:
    signature_key = f"v{prime}_signature"
    values_key = "difference_arcs" if metric == "arc_min" else "common_arcs"
    observed_key = f"v{prime}_{metric}"
    selected = [record for record in records if record[signature_key] != "eq"]
    observed = sum(bool(record[observed_key]) for record in selected)
    favorable_counts = []
    for record in selected:
        values = {label: int(record[values_key][label]) for label in PAIR_LABELS}
        target = min(values.values()) if metric == "arc_min" else max(values.values())
        favorable_counts.append(sum(value == target for value in values.values()))
    return observed, label_symmetry_distribution(favorable_counts)


def _summary_text(
    *,
    status: str,
    pair_path: Path,
    triple_path: Path,
    accepted: int,
    controls: Sequence[dict[str, object]],
    command: str,
    session_name: str,
    paths: OutputPaths,
) -> str:
    flagged = [str(control["control"]) for control in controls if control["flagged"]]
    classification = "candidate_control_deviation" if flagged else "generic_at_preregistered_threshold"
    return f"""# EIS Valuation Topology 01 — Operational Manifest

Status: {status}

## Inputs

- `{pair_path}` — SHA-256 `{PAIR_SHA256}`, {PAIR_RECORDS} records
- `{triple_path}` — SHA-256 `{TRIPLE_SHA256}`, {TRIPLE_RECORDS} records

## Exact Domain And Counters

- accepted same-critical-type control triples: {accepted}
- preregistered classification: `{classification}`
- flagged controls: {", ".join(flagged) if flagged else "none"}

## Execution

- session: `{session_name}`
- command: `{command}`

## Artifacts

- accepted triples: `{paths.triples}`
- row counts: `{paths.rows}`
- exact controls: `{paths.controls}`
- signature contingency: `{paths.contingency}`
- events: `{paths.events}`
- checkpoint: `{paths.checkpoint}`

## Scope

This is an exact finite nonzero-fiber control. It contains no zero necklace,
positive orbit-state triple, same-necklace triple, asymptotic conclusion, or
cycle exclusion.
"""


def _load_pairs(pair_path: Path) -> dict[int, dict[str, object]]:
    """Load the pinned pair stream with unique identifiers."""
    pair_by_id: dict[int, dict[str, object]] = {}
    with pair_path.open(encoding="utf-8") as handle:
        for line in handle:
            record = json.loads(line)
            pair_id = int(record["pair_id"])
            if pair_id in pair_by_id:
                raise ArithmeticError("duplicate pair identifier")
            pair_by_id[pair_id] = record
    return pair_by_id


def _scan_triples(
    *,
    triple_path: Path,
    pair_by_id: dict[int, dict[str, object]],
    triple_out: TextIO,
    checkpoint_path: Path,
    command: str,
    session_name: str,
    out: TextIO,
) -> tuple[list[dict[str, object]], int]:
    """Scan, validate, stream, and checkpoint the accepted triples."""
    records: list[dict[str, object]] = []
    scanned = 0
    with triple_path.open(encoding="utf-8") as handle:
        for line in handle:
            scanned += 1
            triple = json.loads(line)
            if not bool(triple["same_critical_type"]):
                continue
            record = analyze_triple(triple, pair_by_id)
            record["joint_class"] = _joint_class(record)
            records.append(record)
            _write_json_line(triple_out, record)
            triple_out.flush()
            checkpoint(
                checkpoint_path,
                status="running",
                scanned=scanned,
                accepted=len(records),
                command=command,
                session_name=session_name,
            )
            if len(records) % 10 == 0:
                print(
                    f"[progress] scanned={scanned}/{TRIPLE_RECORDS} accepted={len(records)}/{ACCEPTED_TRIPLES}",
                    file=out,
                    flush=True,
                )
    if scanned != TRIPLE_RECORDS or len(records) != ACCEPTED_TRIPLES:
        raise ArithmeticError("triple population did not reconcile")
    return records, scanned


def _control_rows(records: Sequence[dict[str, object]]) -> list[dict[str, object]]:
    """Construct the five preregistered exact control records."""
    alignment_observed = sum(
        record["v2_signature"] != "eq" and record["v2_signature"] == record["v3_signature"] for record in records
    )
    alignment_distribution, alignment_denominator = stratified_alignment_distribution(records)
    if sum(alignment_distribution.values()) != alignment_denominator:
        raise ArithmeticError("alignment denominator did not reconcile")
    rows: list[dict[str, object]] = []

    def append(name: str, observed: int, population: int, distribution: Counter[int], scope: str) -> None:
        numerator, denominator = upper_tail(distribution, observed)
        rows.append(
            {
                "schema_version": SCHEMA_VERSION,
                "control": name,
                "observed": observed,
                "population": population,
                "tail_numerator": numerator,
                "tail_denominator": denominator,
                "tail_probability": numerator / denominator,
                "flagged": 100 * numerator < denominator,
                "universal": observed == population,
                "scope": scope,
            }
        )

    both_fork = sum(record["v2_signature"] != "eq" and record["v3_signature"] != "eq" for record in records)
    append(
        "row_stratified_cross_prime_alignment",
        alignment_observed,
        both_fork,
        alignment_distribution,
        "permute ternary signatures within row",
    )
    for prime in (2, 3):
        for metric in ("arc_min", "common_max"):
            observed, distribution = _metric_control(records, prime, metric)
            population = sum(record[f"v{prime}_signature"] != "eq" for record in records)
            append(
                f"v{prime}_{metric}",
                observed,
                population,
                distribution,
                "exchange close-pair label within each fork triple",
            )
    return rows


def _write_analysis_tables(
    paths: OutputPaths,
    records: Sequence[dict[str, object]],
    controls: Sequence[dict[str, object]],
) -> None:
    """Write exact control, contingency, and per-row tables."""
    with paths.controls.open("x", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=tuple(controls[0]))
        writer.writeheader()
        writer.writerows(controls)

    contingency = Counter((str(record["v2_signature"]), str(record["v3_signature"])) for record in records)
    with paths.contingency.open("x", newline="", encoding="utf-8") as handle:
        fields = ("schema_version", "v2_signature", "v3_signature", "count")
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for left in SIGNATURES:
            for right in SIGNATURES:
                writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "v2_signature": left,
                        "v3_signature": right,
                        "count": contingency[left, right],
                    }
                )
    if sum(contingency.values()) != ACCEPTED_TRIPLES:
        raise ArithmeticError("contingency table did not reconcile")

    by_row: dict[tuple[int, int, int], list[dict[str, object]]] = defaultdict(list)
    for record in records:
        by_row[(int(record["n"]), int(record["u"]), int(record["D"]))].append(record)
    fields = (
        "schema_version",
        "n",
        "u",
        "D",
        "triples",
        "v2_equilateral",
        "v3_equilateral",
        "both_fork",
        "fork_aligned",
        "fork_transverse",
    )
    with paths.rows.open("x", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for (n, u, determinant), row_records in sorted(by_row.items()):
            classes = Counter(str(record["joint_class"]) for record in row_records)
            writer.writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "n": n,
                    "u": u,
                    "D": determinant,
                    "triples": len(row_records),
                    "v2_equilateral": sum(record["v2_signature"] == "eq" for record in row_records),
                    "v3_equilateral": sum(record["v3_signature"] == "eq" for record in row_records),
                    "both_fork": classes["fork_aligned"] + classes["fork_transverse"],
                    "fork_aligned": classes["fork_aligned"],
                    "fork_transverse": classes["fork_transverse"],
                }
            )


def run_probe(
    *,
    pair_path: Path,
    triple_path: Path,
    output_prefix: Path,
    session_name: str,
    command: str,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    """Run the pinned valuation-topology control."""
    paths = output_paths(output_prefix)
    existing = [path for path in paths.all_paths() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite outputs: {existing}")
    pair_identity = file_identity(pair_path)
    triple_identity = file_identity(triple_path)
    if pair_identity != (PAIR_SHA256, PAIR_RECORDS):
        raise ArithmeticError(f"pair input identity mismatch: {pair_identity}")
    if triple_identity != (TRIPLE_SHA256, TRIPLE_RECORDS):
        raise ArithmeticError(f"triple input identity mismatch: {triple_identity}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    print(f"[start] pairs={PAIR_RECORDS} triples={TRIPLE_RECORDS}", file=out, flush=True)

    pair_by_id = _load_pairs(pair_path)

    accepted_records: list[dict[str, object]] = []
    scanned = 0
    status = "running"
    with (
        paths.triples.open("x", encoding="utf-8") as triple_out,
        paths.events.open("x", encoding="utf-8") as event_out,
    ):
        try:
            _write_json_line(event_out, {"event": "start", "time": time.time(), "command": command})
            event_out.flush()
            accepted_records, scanned = _scan_triples(
                triple_path=triple_path,
                pair_by_id=pair_by_id,
                triple_out=triple_out,
                checkpoint_path=paths.checkpoint,
                command=command,
                session_name=session_name,
                out=out,
            )
            status = "analyzing"
        except BaseException as error:
            status = "failed"
            _write_json_line(event_out, {"event": "failure", "time": time.time(), "error": repr(error)})
            event_out.flush()
            checkpoint(
                paths.checkpoint,
                status=status,
                scanned=scanned,
                accepted=len(accepted_records),
                command=command,
                session_name=session_name,
            )
            raise

        control_rows = _control_rows(accepted_records)
        _write_analysis_tables(paths, accepted_records, control_rows)

        status = "complete"
        _write_json_line(
            event_out,
            {
                "event": "complete",
                "time": time.time(),
                "scanned": scanned,
                "accepted": len(accepted_records),
                "flagged_controls": [row["control"] for row in control_rows if row["flagged"]],
            },
        )
        event_out.flush()
        checkpoint(
            paths.checkpoint,
            status=status,
            scanned=scanned,
            accepted=len(accepted_records),
            command=command,
            session_name=session_name,
        )

    paths.summary.write_text(
        _summary_text(
            status=status,
            pair_path=pair_path,
            triple_path=triple_path,
            accepted=len(accepted_records),
            controls=control_rows,
            command=command,
            session_name=session_name,
            paths=paths,
        ),
        encoding="utf-8",
    )
    flagged = [row["control"] for row in control_rows if row["flagged"]]
    print(f"[complete] accepted={len(accepted_records)} flagged={flagged}", file=out, flush=True)
    return {
        "status": status,
        "accepted_triples": len(accepted_records),
        "flagged_controls": flagged,
    }


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line parser."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pairs", type=Path, required=True)
    parser.add_argument("--triples", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--session-name", default="eis_valtop_01")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the command-line probe."""
    args = build_parser().parse_args(argv)
    run_probe(
        pair_path=args.pairs,
        triple_path=args.triples,
        output_prefix=args.output_prefix,
        session_name=args.session_name,
        command=" ".join(sys.argv),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
