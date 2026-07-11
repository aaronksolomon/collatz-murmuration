#!/usr/bin/env python3
"""Constraint-ladder census for terminal-full zero-return transversals."""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import math
import random
import time
from collections import Counter
from dataclasses import dataclass
from datetime import date
from fractions import Fraction
from pathlib import Path
from typing import TextIO

import sympy as sp

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_aperiodic_geo_near_failures import build_record  # noqa: E402
from tools.probe_local_ladder_chain_charging import canonical  # noqa: E402

CSV_FIELDS = [
    "m",
    "N",
    "d",
    "u",
    "tau",
    "zeta",
    "Z",
    "canonical_Z",
    "stabilizer_size",
    "least_stabilizer",
    "transversal_aperiodic",
    "stage",
    "defect_compatible",
    "return_consistent",
    "return_rank",
    "return_aug_rank",
    "return_nullity",
    "kernel_is_ones",
    "integer_solution_exists",
    "nonnegative_solution_exists",
    "minimal_shift",
    "candidate_g",
    "candidate_z",
    "candidate_primitive",
    "candidate_positive_multiplier",
    "audit_accepted",
    "audit_terminal_full_all_active",
    "audit_tau",
    "audit_N",
    "audit_matches_orientation",
    "column_baselines",
    "column_baseline_constant",
    "baseline_range",
    "baseline_n_sequence",
    "baseline_n_integral",
    "global_min",
    "global_max",
    "global_range",
    "notes",
]


@dataclass(frozen=True)
class LinearSolution:
    rank: int
    aug_rank: int
    nullity: int
    particular: tuple[sp.Rational, ...]
    basis: tuple[tuple[sp.Rational, ...], ...]


def _fraction_string(value: Fraction | sp.Rational | int | str) -> str:
    if isinstance(value, str):
        return value
    frac = Fraction(int(value.p), int(value.q)) if isinstance(value, sp.Rational) else Fraction(value)
    if frac.denominator == 1:
        return str(frac.numerator)
    return f"{frac.numerator}/{frac.denominator}"


def _json_fraction_list(values: list[Fraction] | tuple[Fraction, ...]) -> str:
    return json.dumps([_fraction_string(value) for value in values])


def _orbit_indices(u: int, tau: int, residue: int, n: int) -> tuple[int, ...]:
    return tuple((residue + step * tau) % u for step in range(n))


def _segment_indices(u: int, start: int, length: int) -> range:
    # Caller applies modulo to avoid allocating for simple counting loops.
    return range(start, start + length)


def _canonical_bitset(indices: set[int], u: int) -> tuple[int, ...]:
    bits = tuple(1 if index in indices else 0 for index in range(u))
    return min(tuple(bits[(shift + index) % u] for index in range(u)) for shift in range(u))


def _stabilizers(indices: set[int], u: int) -> tuple[int, ...]:
    return tuple(
        shift
        for shift in range(u)
        if all(((index + shift) % u) in indices for index in indices)
    )


def _least_period(values: tuple[int, ...]) -> int:
    u = len(values)
    for period in range(1, u):
        if u % period == 0 and all(values[index] == values[(index + period) % u] for index in range(u)):
            return period
    return u


def _defect_forcing(z_set: set[int], u: int) -> tuple[int, ...]:
    return tuple(2 * ((1 if index in z_set else 0) - (1 if (index + 1) % u in z_set else 0)) for index in range(u))


def _defect_compatible(forcing: tuple[int, ...], u: int, tau: int, m: int, n: int) -> bool:
    return all(sum(forcing[index] for index in _orbit_indices(u, tau, residue, n)) == 0 for residue in range(m))


def _phi_solution(forcing: tuple[int, ...], u: int, tau: int, m: int, n: int) -> tuple[int, ...]:
    phi = [0] * u
    for residue in range(m):
        orbit = _orbit_indices(u, tau, residue, n)
        values = [0]
        for step in range(n - 1):
            values.append(values[-1] - forcing[orbit[step]])
        for index, value in zip(orbit, values, strict=True):
            phi[index] = value
    return tuple(phi)


def _build_return_system(
    z_set: set[int], phi: tuple[int, ...], u: int, tau: int, m: int, n: int
) -> tuple[list[list[sp.Rational]], list[sp.Rational]]:
    phi_total = sum(phi)
    rows: list[list[sp.Rational]] = []
    rhs: list[sp.Rational] = []
    for a in sorted(z_set):
        for start in (0, tau):
            counts = [0] * m
            phi_segment = 0
            for raw_index in _segment_indices(u, start, a):
                index = raw_index % u
                counts[index % m] += 1
                phi_segment += phi[index]
            rows.append([sp.Rational(counts[residue]) - sp.Rational(a, m) for residue in range(m)])
            rhs.append(sp.Rational(a * phi_total, u) - sp.Rational(phi_segment))
    return rows, rhs


def _solve_return_system(rows: list[list[sp.Rational]], rhs: list[sp.Rational], m: int) -> LinearSolution:
    if not rows:
        return LinearSolution(0, 0, m, tuple(sp.Rational(0) for _ in range(m)), tuple())
    matrix = sp.Matrix(rows)
    vector = sp.Matrix(rhs)
    augmented = matrix.row_join(vector)
    rank = int(matrix.rank())
    aug_rank = int(augmented.rank())
    nullspace = tuple(tuple(value for value in basis) for basis in matrix.nullspace())
    if rank != aug_rank:
        return LinearSolution(rank, aug_rank, m - rank, tuple(), nullspace)
    solution, params = matrix.gauss_jordan_solve(vector, freevar=True)[:2]
    substitutions = {param: 0 for param in params}
    particular = tuple(sp.Rational(value.subs(substitutions)) for value in solution)
    return LinearSolution(rank, aug_rank, m - rank, particular, nullspace)


def _kernel_is_ones(solution: LinearSolution, m: int) -> bool:
    if solution.nullity != 1 or len(solution.basis) != 1:
        return False
    basis = solution.basis[0]
    if any(value == 0 for value in basis):
        return False
    first = basis[0]
    return all(value == first for value in basis) and first != 0


def _integer_shift_for_particular(values: tuple[sp.Rational, ...]) -> sp.Rational | None:
    # Kernel is the all-ones line in the intended case.  A common shift makes
    # all K values integral iff their fractional parts agree.
    fractional_parts = {value - sp.floor(value) for value in values}
    if len(fractional_parts) != 1:
        return None
    frac = next(iter(fractional_parts))
    return sp.Rational(0) if frac == 0 else 1 - frac


def _candidate_from_solution(
    solution: LinearSolution, phi: tuple[int, ...], u: int, m: int
) -> tuple[bool, bool, sp.Rational | str, tuple[int, ...] | tuple[()]]:
    if solution.nullity != 1 or not _kernel_is_ones(solution, m):
        return False, False, "", ()
    shift = _integer_shift_for_particular(solution.particular)
    if shift is None:
        return False, False, "", ()
    k_values = [value + shift for value in solution.particular]
    g_values = [sp.Rational(phi[index]) + k_values[index % m] for index in range(u)]
    min_value = min(g_values)
    if min_value < 0:
        extra = -sp.floor(min_value)
        if min_value + extra < 0:
            extra += 1
        shift += extra
        k_values = [value + extra for value in k_values]
        g_values = [value + extra for value in g_values]
    if any(value.q != 1 for value in g_values):
        return True, False, shift, ()
    candidate = tuple(int(value) for value in g_values)
    return True, all(value >= 0 for value in candidate), shift, candidate


def _centered_walk(g: tuple[int, ...]) -> tuple[Fraction, ...]:
    u = len(g)
    z = sum(g)
    levels = [Fraction(0)]
    current = Fraction(0)
    for value in g[:-1]:
        current += Fraction(value) - Fraction(z, u)
        levels.append(current)
    return tuple(levels)


def _candidate_features(g: tuple[int, ...], tau: int, m: int, n: int) -> dict[str, object]:
    if not g:
        return {
            "candidate_z": "",
            "candidate_primitive": False,
            "candidate_positive_multiplier": False,
            "audit_accepted": False,
            "audit_terminal_full_all_active": False,
            "audit_tau": "",
            "audit_N": "",
            "audit_matches_orientation": False,
            "column_baselines": "[]",
            "column_baseline_constant": False,
            "baseline_range": "",
            "baseline_n_sequence": "[]",
            "baseline_n_integral": False,
            "global_min": "",
            "global_max": "",
            "global_range": "",
        }
    record = build_record(source="transversal_census", mode="audit", ordinal=0, attempts=0, g=canonical(g))
    audit_n = record.u // record.tau_gcd if record is not None else ""
    levels = _centered_walk(g)
    baselines = [min(levels[index] for index in _orbit_indices(len(g), tau, residue, n)) for residue in range(m)]
    baseline_range = max(baselines) - min(baselines)
    h = Fraction(2, n)
    z_over_u = Fraction(sum(g), len(g))
    n_sequence = [((baselines[(s + 1) % m] - baselines[s]) + z_over_u) / h for s in range(m)]
    return {
        "candidate_z": sum(g),
        "candidate_primitive": _least_period(g) == len(g),
        "candidate_positive_multiplier": 2 ** (len(g) + sum(g)) > 3 ** len(g),
        "audit_accepted": record is not None,
        "audit_terminal_full_all_active": record.terminal_full_all_active if record is not None else False,
        "audit_tau": record.tau if record is not None else "",
        "audit_N": audit_n,
        "audit_matches_orientation": (
            record is not None and record.terminal_full_all_active and record.tau == tau and audit_n == n
        ),
        "column_baselines": _json_fraction_list(baselines),
        "column_baseline_constant": len(set(baselines)) == 1,
        "baseline_range": _fraction_string(baseline_range),
        "baseline_n_sequence": _json_fraction_list(n_sequence),
        "baseline_n_integral": all(value.denominator == 1 for value in n_sequence),
        "global_min": _fraction_string(min(levels)),
        "global_max": _fraction_string(max(levels)),
        "global_range": _fraction_string(max(levels) - min(levels)),
    }


def _row_for_zeta(m: int, n: int, d: int, zeta: tuple[int, ...]) -> dict[str, object]:
    u = m * n
    tau = m * d
    z_set = {(s + zeta[s] * tau) % u for s in range(m)}
    stabilizers = _stabilizers(z_set, u)
    forcing = _defect_forcing(z_set, u)
    compatible = _defect_compatible(forcing, u, tau, m, n)
    stage = "defect_incompatible"
    notes = ""
    solution = LinearSolution(0, 0, m, tuple(), tuple())
    integer_exists = False
    nonnegative_exists = False
    shift: sp.Rational | str = ""
    candidate: tuple[int, ...] | tuple[()] = ()
    if compatible:
        phi = _phi_solution(forcing, u, tau, m, n)
        rows, rhs = _build_return_system(z_set, phi, u, tau, m, n)
        solution = _solve_return_system(rows, rhs, m)
        if solution.rank != solution.aug_rank:
            stage = "return_inconsistent"
        else:
            stage = "return_consistent"
            if solution.nullity != 1 or not _kernel_is_ones(solution, m):
                stage = "return_kernel_not_ones"
            else:
                integer_exists, nonnegative_exists, shift, candidate = _candidate_from_solution(
                    solution, phi, u, m
                )
                if not integer_exists:
                    stage = "no_integer_shift"
                elif not nonnegative_exists:
                    stage = "no_nonnegative_shift"
                else:
                    features = _candidate_features(candidate, tau, m, n)
                    if not bool(features["candidate_primitive"]):
                        stage = "valid_imprimitive"
                    elif not bool(features["candidate_positive_multiplier"]):
                        stage = "valid_nonpositive_multiplier"
                    elif not bool(features["audit_matches_orientation"]):
                        stage = (
                            "aperiodic_constant_B_pre_plateau_survivor"
                            if bool(features["column_baseline_constant"])
                            else "aperiodic_nonconstant_B_pre_plateau_survivor"
                        )
                    elif bool(features["column_baseline_constant"]):
                        stage = "aperiodic_constant_B_full_plateau_survivor"
                    else:
                        stage = "aperiodic_nonconstant_B_full_plateau_survivor"
    features = _candidate_features(candidate, tau, m, n)
    return {
        "m": m,
        "N": n,
        "d": d,
        "u": u,
        "tau": tau,
        "zeta": json.dumps(zeta),
        "Z": json.dumps(sorted(z_set)),
        "canonical_Z": json.dumps(_canonical_bitset(z_set, u)),
        "stabilizer_size": len(stabilizers),
        "least_stabilizer": next((value for value in stabilizers if value), ""),
        "transversal_aperiodic": len(stabilizers) == 1,
        "stage": stage,
        "defect_compatible": compatible,
        "return_consistent": solution.rank == solution.aug_rank,
        "return_rank": solution.rank,
        "return_aug_rank": solution.aug_rank,
        "return_nullity": solution.nullity,
        "kernel_is_ones": _kernel_is_ones(solution, m),
        "integer_solution_exists": integer_exists,
        "nonnegative_solution_exists": nonnegative_exists,
        "minimal_shift": _fraction_string(shift),
        "candidate_g": json.dumps(candidate),
        **features,
        "notes": notes,
    }


def _iter_parameter_triples(
    min_m: int, max_m: int, min_n: int, max_n: int, d_mode: str
) -> tuple[tuple[int, int, int], ...]:
    triples: list[tuple[int, int, int]] = []
    for n in range(min_n, max_n + 1):
        units = [value for value in range(1, n) if math.gcd(value, n) == 1]
        if d_mode == "one":
            units = [1]
        elif d_mode == "sample":
            units = sorted(set([1, *units[:1], *units[-1:]]))
        for m in range(min_m, max_m + 1):
            triples.extend((m, n, d) for d in units)
    return tuple(triples)


def _write_summary(
    output_md: Path,
    output_csv: Path,
    output_log: Path | None,
    args: argparse.Namespace,
    scanned: int,
    stage_counts: Counter[str],
    elapsed: float,
) -> None:
    lines = [
        "# Terminal-Full Transversal Constraint Census",
        "",
        f"Generated: {date.today()}",
        "",
        f"- min_m: `{args.min_m}`",
        f"- max_m: `{args.max_m}`",
        f"- min_N: `{args.min_n}`",
        f"- max_N: `{args.max_n}`",
        f"- d_mode: `{args.d_mode}`",
        f"- max_transversals: `{args.max_transversals}`",
        f"- elapsed seconds: `{elapsed:.3f}`",
        f"- CSV: `{output_csv}`",
    ]
    if output_log is not None:
        lines.append(f"- log: `{output_log}`")
    lines.extend(
        [
            "",
            "## Stage Counts",
            "",
            "```text",
            *[f"{key}: {stage_counts[key]}" for key in sorted(stage_counts)],
            "```",
            "",
            f"Total scanned: `{scanned}`",
        ]
    )
    output_md.write_text("\n".join(lines) + "\n")


def run_probe(args: argparse.Namespace, output: TextIO | None = None) -> None:
    args.output_csv.parent.mkdir(parents=True, exist_ok=True)
    args.output_md.parent.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    scanned = 0
    stage_counts: Counter[str] = Counter()
    last = start
    triples = _iter_parameter_triples(args.min_m, args.max_m, args.min_n, args.max_n, args.d_mode)
    with args.output_csv.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        handle.flush()
        rng = random.Random(args.seed)
        for m, n, d in triples:
            if args.sample_per_param is None:
                iterator = itertools.product(range(n), repeat=m - 1)
            else:
                iterator = (
                    tuple(rng.randrange(n) for _ in range(m - 1))
                    for _ in range(args.sample_per_param)
                )
            for tail in iterator:
                zeta = (0, *tail)
                row = _row_for_zeta(m, n, d, zeta)
                scanned += 1
                stage = str(row["stage"])
                stage_counts[stage] += 1
                writer.writerow(row)
                handle.flush()
                now = time.monotonic()
                if scanned % args.progress_interval == 0 or now - last >= args.heartbeat_seconds:
                    print(
                        f"PROGRESS scanned={scanned} m={m} N={n} d={d} "
                        f"stage_counts={dict(stage_counts)} elapsed={now - start:.2f}s",
                        file=output,
                        flush=True,
                    )
                    last = now
                if args.max_transversals is not None and scanned >= args.max_transversals:
                    break
            if args.max_transversals is not None and scanned >= args.max_transversals:
                break
    elapsed = time.monotonic() - start
    _write_summary(args.output_md, args.output_csv, args.log_path, args, scanned, stage_counts, elapsed)
    print("=" * 72, file=output, flush=True)
    print(f"Transversals scanned: {scanned}", file=output, flush=True)
    print(f"Stage counts:         {dict(stage_counts)}", file=output, flush=True)
    print(f"Elapsed seconds:      {elapsed:.3f}", file=output, flush=True)
    print(f"Wrote CSV:            {args.output_csv}", file=output, flush=True)
    print(f"Wrote markdown:       {args.output_md}", file=output, flush=True)


def _parse_args() -> argparse.Namespace:
    today = date.today().strftime("%Y%m%d")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-m", type=int, default=1)
    parser.add_argument("--max-m", type=int, default=4)
    parser.add_argument("--min-N", dest="min_n", type=int, default=3)
    parser.add_argument("--max-N", dest="max_n", type=int, default=6)
    parser.add_argument("--d-mode", choices=("one", "sample", "all"), default="one")
    parser.add_argument("--max-transversals", type=int)
    parser.add_argument("--sample-per-param", type=int)
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--progress-interval", type=int, default=100)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(f"working_data/terminal_full_transversal_census_{today}.csv"),
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path(f"working_data/terminal_full_transversal_census_{today}.md"),
    )
    parser.add_argument("--log-path", type=Path)
    return parser.parse_args()


def main() -> None:
    run_probe(_parse_args())


if __name__ == "__main__":
    main()
