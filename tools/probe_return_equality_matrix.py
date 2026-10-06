#!/usr/bin/env python3
"""Dump zero-return equality matrices for terminal-full all-active cases.

For a terminal-full all-active case, write the cohomology solutions as

    g_i = g_i^(0) + K_{rho(i)}.

This probe forms the linear system imposed only by the zero-return equalities

    S_{q+a} = S_q,  S_{r+a} = S_r

for all nontrivial zero returns a.  It streams one row per terminal-full case
to CSV and writes a compact markdown summary.
"""

from __future__ import annotations

import argparse
import csv
import json
import time
from dataclasses import dataclass
from datetime import date
from fractions import Fraction
from math import comb
from pathlib import Path
from typing import TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_aperiodic_geo_near_failures import (  # noqa: E402
    build_record,
    compositions,
    iter_exhaustive,
    iter_sampled,
)
from tools.probe_plateau_realizable_k_polytope import _minimal_profile_and_k  # noqa: E402


@dataclass(frozen=True)
class EqualityMatrixRecord:
    case_id: int
    source: str
    mode: str
    ordinal: int
    u: int
    z: int
    q: int
    r: int
    tau: int
    tau_gcd: int
    orbit_length: int
    zero_returns: tuple[int, ...]
    g: tuple[int, ...]
    minimal_g: tuple[int, ...]
    observed_k: tuple[int, ...]
    observed_sum_k: int
    z0: int
    theta: float
    matrix: tuple[tuple[Fraction, ...], ...]
    rhs: tuple[Fraction, ...]
    labels: tuple[str, ...]
    rank: int
    augmented_rank: int
    observed_satisfies: bool
    equality_solution_count: int | None
    normalized_solution_count: int | None
    normalized_singleton: bool | None
    min_sum_solution_k: tuple[int, ...] | None
    min_sum_solution_sum: int | None
    observed_is_min_sum_solution: bool | None
    solution_examples: tuple[tuple[int, ...], ...]
    enumeration_skipped: bool


CSV_FIELDS = [
    "case_id",
    "source",
    "mode",
    "ordinal",
    "u",
    "z",
    "q",
    "r",
    "tau",
    "tau_gcd",
    "orbit_length",
    "zero_returns",
    "g",
    "minimal_g",
    "observed_K",
    "observed_sum_K",
    "z0",
    "theta",
    "matrix",
    "rhs",
    "labels",
    "rank",
    "augmented_rank",
    "observed_satisfies",
    "equality_solution_count_up_to_observed",
    "normalized_solution_count_up_to_observed",
    "normalized_singleton_up_to_observed",
    "min_sum_solution_K",
    "min_sum_solution_sum",
    "observed_is_min_sum_solution",
    "solution_examples",
    "enumeration_skipped",
]


def _fraction_to_string(value: Fraction) -> str:
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def _fraction_matrix_to_json(matrix: tuple[tuple[Fraction, ...], ...]) -> str:
    return json.dumps([[ _fraction_to_string(value) for value in row] for row in matrix])


def _fraction_vector_to_json(vector: tuple[Fraction, ...]) -> str:
    return json.dumps([_fraction_to_string(value) for value in vector])


def _cyclic_interval(start: int, length: int, u: int) -> tuple[int, ...]:
    return tuple((start + offset) % u for offset in range(length))


def _interval_sum(g: tuple[int, ...], start: int, length: int) -> int:
    return sum(g[index] for index in _cyclic_interval(start, length, len(g)))


def _orbit_counts(
    *,
    orbits: tuple[tuple[int, ...], ...],
    start: int,
    length: int,
    u: int,
) -> tuple[int, ...]:
    interval = set(_cyclic_interval(start, length, u))
    return tuple(sum(1 for index in orbit if index in interval) for orbit in orbits)


def _row_for_interval(
    *,
    minimal_g: tuple[int, ...],
    z0: int,
    orbits: tuple[tuple[int, ...], ...],
    start: int,
    length: int,
    m: int,
) -> tuple[tuple[Fraction, ...], Fraction]:
    u = len(minimal_g)
    counts = _orbit_counts(orbits=orbits, start=start, length=length, u=u)
    coefficients = tuple(Fraction(count) - Fraction(length, m) for count in counts)
    base_slack = Fraction(_interval_sum(minimal_g, start, length)) - Fraction(length * z0, u)
    return coefficients, -base_slack


def _rank(rows: list[list[Fraction]]) -> int:
    if not rows:
        return 0
    matrix = [row[:] for row in rows if any(value != 0 for value in row)]
    if not matrix:
        return 0
    n_rows = len(matrix)
    n_cols = len(matrix[0])
    rank = 0
    pivot_col = 0
    while rank < n_rows and pivot_col < n_cols:
        pivot = next((row for row in range(rank, n_rows) if matrix[row][pivot_col] != 0), None)
        if pivot is None:
            pivot_col += 1
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        pivot_value = matrix[rank][pivot_col]
        matrix[rank] = [value / pivot_value for value in matrix[rank]]
        for row in range(n_rows):
            if row == rank or matrix[row][pivot_col] == 0:
                continue
            factor = matrix[row][pivot_col]
            matrix[row] = [
                value - factor * pivot_value
                for value, pivot_value in zip(matrix[row], matrix[rank], strict=True)
            ]
        rank += 1
        pivot_col += 1
    return rank


def _satisfies(matrix: tuple[tuple[Fraction, ...], ...], rhs: tuple[Fraction, ...], k: tuple[int, ...]) -> bool:
    return all(
        sum(coefficient * value for coefficient, value in zip(row, k, strict=True)) == target
        for row, target in zip(matrix, rhs, strict=True)
    )


def _enumerate_solutions(
    *,
    matrix: tuple[tuple[Fraction, ...], ...],
    rhs: tuple[Fraction, ...],
    m: int,
    observed_sum_k: int,
    max_simplex_size: int,
) -> tuple[int | None, int | None, bool | None, tuple[int, ...] | None, int | None, tuple[tuple[int, ...], ...], bool]:
    simplex_size = comb(observed_sum_k + m, m)
    if simplex_size > max_simplex_size:
        return None, None, None, None, None, (), True
    solutions: list[tuple[int, ...]] = []
    normalized: set[tuple[int, ...]] = set()
    min_solution: tuple[int, ...] | None = None
    min_sum: int | None = None
    examples: list[tuple[int, ...]] = []
    for total in range(observed_sum_k + 1):
        for candidate in compositions(total, m):
            if not _satisfies(matrix, rhs, candidate):
                continue
            solutions.append(candidate)
            minimum = min(candidate, default=0)
            normalized_candidate = tuple(value - minimum for value in candidate)
            normalized.add(normalized_candidate)
            if len(examples) < 12:
                examples.append(candidate)
            if min_sum is None or total < min_sum:
                min_sum = total
                min_solution = candidate
    return (
        len(solutions),
        len(normalized),
        len(normalized) == 1,
        min_solution,
        min_sum,
        tuple(examples),
        False,
    )


def build_equality_record(
    *,
    case_id: int,
    source: str,
    mode: str,
    ordinal: int,
    record,
    max_simplex_size: int,
) -> EqualityMatrixRecord:
    minimal_g, observed_k, orbits = _minimal_profile_and_k(
        g=record.g,
        tau=record.tau,
        tau_gcd=record.tau_gcd,
    )
    observed_sum_k = sum(observed_k)
    orbit_length = record.u // record.tau_gcd
    z0 = record.z - orbit_length * observed_sum_k
    rows: list[tuple[Fraction, ...]] = []
    rhs_values: list[Fraction] = []
    labels: list[str] = []
    for a in record.zero_returns[1:-1]:
        q_row, q_rhs = _row_for_interval(
            minimal_g=minimal_g,
            z0=z0,
            orbits=orbits,
            start=record.q,
            length=a,
            m=record.tau_gcd,
        )
        rows.append(q_row)
        rhs_values.append(q_rhs)
        labels.append(f"q+a={a}")
        r_row, r_rhs = _row_for_interval(
            minimal_g=minimal_g,
            z0=z0,
            orbits=orbits,
            start=record.r,
            length=a,
            m=record.tau_gcd,
        )
        rows.append(r_row)
        rhs_values.append(r_rhs)
        labels.append(f"r+a={a}")
    matrix = tuple(rows)
    rhs = tuple(rhs_values)
    rank = _rank([list(row) for row in matrix])
    augmented_rank = _rank([list(row) + [target] for row, target in zip(matrix, rhs, strict=True)])
    (
        solution_count,
        normalized_count,
        normalized_singleton,
        min_solution,
        min_solution_sum,
        examples,
        skipped,
    ) = _enumerate_solutions(
        matrix=matrix,
        rhs=rhs,
        m=record.tau_gcd,
        observed_sum_k=observed_sum_k,
        max_simplex_size=max_simplex_size,
    )
    return EqualityMatrixRecord(
        case_id=case_id,
        source=source,
        mode=mode,
        ordinal=ordinal,
        u=record.u,
        z=record.z,
        q=record.q,
        r=record.r,
        tau=record.tau,
        tau_gcd=record.tau_gcd,
        orbit_length=orbit_length,
        zero_returns=record.zero_returns,
        g=record.g,
        minimal_g=minimal_g,
        observed_k=observed_k,
        observed_sum_k=observed_sum_k,
        z0=z0,
        theta=record.theta,
        matrix=matrix,
        rhs=rhs,
        labels=tuple(labels),
        rank=rank,
        augmented_rank=augmented_rank,
        observed_satisfies=_satisfies(matrix, rhs, observed_k),
        equality_solution_count=solution_count,
        normalized_solution_count=normalized_count,
        normalized_singleton=normalized_singleton,
        min_sum_solution_k=min_solution,
        min_sum_solution_sum=min_solution_sum,
        observed_is_min_sum_solution=None if min_solution is None else observed_k == min_solution,
        solution_examples=examples,
        enumeration_skipped=skipped,
    )


def row_to_csv(record: EqualityMatrixRecord) -> dict[str, object]:
    return {
        "case_id": record.case_id,
        "source": record.source,
        "mode": record.mode,
        "ordinal": record.ordinal,
        "u": record.u,
        "z": record.z,
        "q": record.q,
        "r": record.r,
        "tau": record.tau,
        "tau_gcd": record.tau_gcd,
        "orbit_length": record.orbit_length,
        "zero_returns": json.dumps(record.zero_returns),
        "g": json.dumps(record.g),
        "minimal_g": json.dumps(record.minimal_g),
        "observed_K": json.dumps(record.observed_k),
        "observed_sum_K": record.observed_sum_k,
        "z0": record.z0,
        "theta": f"{record.theta:.17g}",
        "matrix": _fraction_matrix_to_json(record.matrix),
        "rhs": _fraction_vector_to_json(record.rhs),
        "labels": json.dumps(record.labels),
        "rank": record.rank,
        "augmented_rank": record.augmented_rank,
        "observed_satisfies": record.observed_satisfies,
        "equality_solution_count_up_to_observed": (
            "" if record.equality_solution_count is None else record.equality_solution_count
        ),
        "normalized_solution_count_up_to_observed": (
            "" if record.normalized_solution_count is None else record.normalized_solution_count
        ),
        "normalized_singleton_up_to_observed": (
            "" if record.normalized_singleton is None else record.normalized_singleton
        ),
        "min_sum_solution_K": "" if record.min_sum_solution_k is None else json.dumps(record.min_sum_solution_k),
        "min_sum_solution_sum": "" if record.min_sum_solution_sum is None else record.min_sum_solution_sum,
        "observed_is_min_sum_solution": (
            "" if record.observed_is_min_sum_solution is None else record.observed_is_min_sum_solution
        ),
        "solution_examples": json.dumps(record.solution_examples),
        "enumeration_skipped": record.enumeration_skipped,
    }


def _iter_records(args: argparse.Namespace):
    if args.mode == "exhaustive":
        yield from (
            ("exhaustive", mode, g, ordinal, ordinal)
            for mode, g, ordinal in iter_exhaustive(args.max_uz)
        )
    else:
        yield from iter_sampled(
            samples=args.samples,
            seed=args.seed,
            min_u=args.min_u,
            max_u=args.max_u,
            max_z_ratio=args.max_z_ratio,
            max_attempts_factor=args.max_attempts_factor,
        )


def write_summary(
    *,
    records: list[EqualityMatrixRecord],
    path: Path,
    args: argparse.Namespace,
    elapsed: float,
    scanned: int,
) -> None:
    skipped = sum(record.enumeration_skipped for record in records)
    observed_failures = sum(not record.observed_satisfies for record in records)
    singleton_count = sum(record.normalized_singleton is True for record in records)
    min_observed_count = sum(record.observed_is_min_sum_solution is True for record in records)
    lines = [
        "# Return Equality Matrix Probe",
        "",
        f"Generated: {date.today()}",
        "",
        f"- mode: `{args.mode}`",
        f"- max_uz: `{args.max_uz}`",
        f"- samples: `{args.samples}`",
        f"- seed: `{args.seed}`",
        f"- elapsed seconds: `{elapsed:.3f}`",
        f"- CSV: `{args.output_csv}`",
        "",
        "## Summary",
        "",
        f"- accepted mixed records scanned: `{scanned}`",
        f"- terminal-full all-active matrices: `{len(records)}`",
        f"- observed K equality failures: `{observed_failures}`",
        f"- enumeration skips: `{skipped}`",
        f"- normalized singleton solution sets: `{singleton_count}`",
        f"- observed K is minimum-sum solution: `{min_observed_count}`",
        "",
        "## Matrices",
        "",
    ]
    for record in records:
        lines.extend(
            [
                f"### Case {record.case_id}: row `({record.u},{record.z})`",
                "",
                f"- g: `{list(record.g)}`",
                f"- tau/gcd/orbit length: `{record.tau}`, `{record.tau_gcd}`, `{record.orbit_length}`",
                f"- zero returns: `{list(record.zero_returns)}`",
                f"- observed K: `{list(record.observed_k)}`",
                f"- rank / augmented rank: `{record.rank}` / `{record.augmented_rank}`",
                f"- observed satisfies: `{record.observed_satisfies}`",
                f"- normalized singleton up to observed sum: `{record.normalized_singleton}`",
                f"- equality solutions up to observed sum: `{record.equality_solution_count}`",
                f"- normalized solutions up to observed sum: `{record.normalized_solution_count}`",
                "- min-sum solution: "
                f"`{None if record.min_sum_solution_k is None else list(record.min_sum_solution_k)}`",
                f"- solution examples: `{[list(item) for item in record.solution_examples]}`",
                f"- labels: `{list(record.labels)}`",
                f"- matrix: `{json.loads(_fraction_matrix_to_json(record.matrix))}`",
                f"- rhs: `{json.loads(_fraction_vector_to_json(record.rhs))}`",
                "",
            ]
        )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines))


def run_probe(args: argparse.Namespace, output: TextIO | None) -> None:
    args.output_csv.parent.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    scanned = 0
    case_id = 0
    records: list[EqualityMatrixRecord] = []
    last = start
    with args.output_csv.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        handle.flush()
        for source, mode, g, ordinal, attempt in _iter_records(args):
            record = build_record(source=source, mode=mode, ordinal=ordinal, attempts=attempt, g=g)
            if record is None:
                continue
            scanned += 1
            if not record.terminal_full_all_active:
                continue
            case_id += 1
            matrix_record = build_equality_record(
                case_id=case_id,
                source=source,
                mode=mode,
                ordinal=ordinal,
                record=record,
                max_simplex_size=args.max_simplex_size,
            )
            records.append(matrix_record)
            writer.writerow(row_to_csv(matrix_record))
            handle.flush()
            now = time.monotonic()
            if case_id % args.progress_interval == 0 or now - last >= args.heartbeat_seconds:
                print(
                    f"PROGRESS mode={args.mode} scanned={scanned} cases={case_id} "
                    f"elapsed={now - start:.2f}s",
                    file=output,
                    flush=True,
                )
                last = now
    elapsed = time.monotonic() - start
    write_summary(records=records, path=args.output_md, args=args, elapsed=elapsed, scanned=scanned)
    print("=" * 72, file=output, flush=True)
    print(f"Accepted records scanned: {scanned}", file=output, flush=True)
    print(f"Matrices:                 {len(records)}", file=output, flush=True)
    print(f"Elapsed seconds:          {elapsed:.3f}", file=output, flush=True)
    print(f"Wrote CSV:                {args.output_csv}", file=output, flush=True)
    print(f"Wrote markdown:           {args.output_md}", file=output, flush=True)


def main() -> None:
    today = date.today().strftime("%Y%m%d")
    parser = argparse.ArgumentParser(description="Dump return equality matrices")
    parser.add_argument("--mode", choices=["exhaustive", "sample"], default="exhaustive")
    parser.add_argument("--max-uz", type=int, default=18)
    parser.add_argument("--samples", type=int, default=10000)
    parser.add_argument("--seed", type=int, default=20260710)
    parser.add_argument("--min-u", type=int, default=4)
    parser.add_argument("--max-u", type=int, default=160)
    parser.add_argument("--max-z-ratio", type=float, default=2.0)
    parser.add_argument("--max-attempts-factor", type=int, default=300)
    parser.add_argument("--max-simplex-size", type=int, default=200_000)
    parser.add_argument("--progress-interval", type=int, default=1)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(f"working_data/return_equality_matrix_{today}.csv"),
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path(f"working_data/return_equality_matrix_{today}.md"),
    )
    args = parser.parse_args()
    print(
        f"Return equality matrix probe: mode={args.mode} max_uz={args.max_uz} "
        f"samples={args.samples} seed={args.seed}",
        flush=True,
    )
    print(f"Outputs: {args.output_csv}, {args.output_md}", flush=True)
    run_probe(args, None)


if __name__ == "__main__":
    main()
