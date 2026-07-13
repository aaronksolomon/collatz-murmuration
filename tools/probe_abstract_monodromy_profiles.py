#!/usr/bin/env python3
"""Profile diagnostics directly on abstract terminal-full transversals.

This bypasses the integer gap-word gate.  For each census row with
``m,N,d,zeta`` it reconstructs the rational return-system solution, applies a
common rational nonnegative shift, and computes the predecessor/distinguished
tau-block forcing profile in column-floor coordinates.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import time
from collections import Counter
from datetime import date
from fractions import Fraction
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_terminal_full_transversal_census import (  # noqa: E402
    _build_return_system,
    _defect_compatible,
    _defect_forcing,
    _fraction_string,
    _kernel_is_ones,
    _orbit_indices,
    _phi_solution,
    _solve_return_system,
)

CSV_FIELDS = [
    "case_id",
    "source",
    "source_stage",
    "m",
    "N",
    "d",
    "u",
    "tau",
    "zeta",
    "abstract_status",
    "shift",
    "z",
    "min_g",
    "max_g",
    "baseline_range",
    "C_predecessor",
    "C_distinguished",
    "C_difference",
    "predecessor_ratio",
    "height_delta_word",
    "baseline_tail_delta_word",
    "baseline_tail_all_zero",
    "term_delta_sign_word",
    "min_prefix_delta",
    "min_tail_delta",
    "debt",
    "recovery",
    "recovery_ratio",
    "g_word",
]


def _json_fraction(values: tuple[Fraction, ...] | list[Fraction]) -> str:
    return json.dumps([_fraction_string(value) for value in values])


def _parse_fraction(text: str) -> Fraction:
    return Fraction(text)


def _parse_zeta(text: str) -> tuple[int, ...] | None:
    if not text:
        return None
    try:
        values = json.loads(text)
    except json.JSONDecodeError:
        return None
    if not isinstance(values, list) or not all(isinstance(value, int) for value in values):
        return None
    return tuple(values)


def _stage(row: dict[str, str]) -> str:
    return row.get("stage") or row.get("source_stage") or "missing_stage"


def _centered_levels(g: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
    u = len(g)
    mean = sum(g, Fraction(0)) / u
    levels = [Fraction(0)]
    current = Fraction(0)
    for value in g[:-1]:
        current += value - mean
        levels.append(current)
    return tuple(levels)


def _column_floor_decomposition(
    g: tuple[Fraction, ...],
    *,
    tau: int,
    m: int,
    n: int,
) -> tuple[tuple[Fraction, ...], tuple[Fraction, ...], Fraction]:
    u = len(g)
    mean = sum(g, Fraction(0)) / u
    levels = _centered_levels(g)
    floors = [
        min(levels[index] for index in _orbit_indices(u, tau, residue, n))
        for residue in range(m)
    ]
    inner = [levels[index] - floors[index % m] for index in range(u)]
    max_inner = max(inner)
    h = tuple(max_inner - value for value in inner)
    b = tuple(mean + floors[(index + 1) % m] - floors[index % m] for index in range(u))
    return b, h, max(floors) - min(floors)


def _block_values(values: tuple[Fraction, ...], start: int, length: int) -> tuple[Fraction, ...]:
    u = len(values)
    return tuple(values[(start + offset) % u] for offset in range(length))


def _translation_terms(b_block: tuple[Fraction, ...], h_block: tuple[Fraction, ...]) -> tuple[float, ...]:
    length = len(b_block)
    terms: list[float] = []
    for offset in range(length):
        exponent = h_block[offset] + b_block[offset] + 1
        tail_b = sum((b_block[later] + 1 for later in range(offset + 1, length)), Fraction(0))
        terms.append((3.0 ** (length - 1 - offset)) * math.exp(-math.log(2.0) * float(exponent + tail_b)))
    return tuple(terms)


def _forcing_exponents(b_block: tuple[Fraction, ...], h_block: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
    length = len(b_block)
    return tuple(
        h_block[offset]
        + b_block[offset]
        + 1
        + sum((b_block[later] + 1 for later in range(offset + 1, length)), Fraction(0))
        for offset in range(length)
    )


def _baseline_tail_exponents(b_block: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
    length = len(b_block)
    return tuple(
        b_block[offset]
        + 1
        + sum((b_block[later] + 1 for later in range(offset + 1, length)), Fraction(0))
        for offset in range(length)
    )


def _sign(value: float, tolerance: float = 1e-14) -> str:
    if value > tolerance:
        return "+"
    if value < -tolerance:
        return "-"
    return "0"


def _abstract_g(m: int, n: int, d: int, zeta: tuple[int, ...]) -> tuple[str, tuple[Fraction, ...], Fraction]:
    u = m * n
    tau = m * d
    z_set = {(s + zeta[s] * tau) % u for s in range(m)}
    forcing = _defect_forcing(z_set, u)
    if not _defect_compatible(forcing, u, tau, m, n):
        return "defect_incompatible", (), Fraction(0)
    phi = _phi_solution(forcing, u, tau, m, n)
    rows, rhs = _build_return_system(z_set, phi, u, tau, m, n)
    solution = _solve_return_system(rows, rhs, m)
    if solution.rank != solution.aug_rank:
        return "return_inconsistent", (), Fraction(0)
    if solution.nullity != 1 or not _kernel_is_ones(solution, m):
        return "kernel_not_ones", (), Fraction(0)
    base = tuple(Fraction(phi[index]) + Fraction(solution.particular[index % m]) for index in range(u))
    min_value = min(base)
    shift = -min_value if min_value < 0 else Fraction(0)
    return "rational_profile", tuple(value + shift for value in base), shift


def _profile_row(
    case_id: int,
    source: str,
    stage: str,
    m: int,
    n: int,
    d: int,
    zeta: tuple[int, ...],
) -> dict[str, object]:
    u = m * n
    tau = m * d
    status, g, shift = _abstract_g(m, n, d, zeta)
    base = {
        "case_id": case_id,
        "source": source,
        "source_stage": stage,
        "m": m,
        "N": n,
        "d": d,
        "u": u,
        "tau": tau,
        "zeta": json.dumps(zeta),
        "abstract_status": status,
        "shift": _fraction_string(shift),
    }
    if not g:
        return {
            **base,
            **{field: "" for field in CSV_FIELDS if field not in base},
        }

    b, h, baseline_range = _column_floor_decomposition(g, tau=tau, m=m, n=n)
    predecessor_start = (-tau) % u
    distinguished_start = 0
    b_pre = _block_values(b, predecessor_start, tau)
    h_pre = _block_values(h, predecessor_start, tau)
    b_dist = _block_values(b, distinguished_start, tau)
    h_dist = _block_values(h, distinguished_start, tau)
    terms_pre = _translation_terms(b_pre, h_pre)
    terms_dist = _translation_terms(b_dist, h_dist)
    deltas = tuple(left - right for left, right in zip(terms_pre, terms_dist, strict=True))
    prefix: list[float] = []
    running = 0.0
    for delta in deltas:
        running += delta
        prefix.append(running)
    tail: list[float] = []
    running_tail = 0.0
    for delta in reversed(deltas):
        running_tail += delta
        tail.append(running_tail)
    tail = list(reversed(tail))
    debt = -sum(delta for delta in deltas if delta < 0)
    recovery = sum(delta for delta in deltas if delta > 0)
    baseline_tail_pre = _baseline_tail_exponents(b_pre)
    baseline_tail_dist = _baseline_tail_exponents(b_dist)
    baseline_tail_delta = tuple(
        left - right for left, right in zip(baseline_tail_pre, baseline_tail_dist, strict=True)
    )
    height_delta = tuple(left - right for left, right in zip(h_pre, h_dist, strict=True))
    return {
        **base,
        "z": _fraction_string(sum(g, Fraction(0))),
        "min_g": _fraction_string(min(g)),
        "max_g": _fraction_string(max(g)),
        "baseline_range": _fraction_string(baseline_range),
        "C_predecessor": f"{sum(terms_pre):.17g}",
        "C_distinguished": f"{sum(terms_dist):.17g}",
        "C_difference": f"{(sum(terms_pre) - sum(terms_dist)):.17g}",
        "predecessor_ratio": f"{(sum(terms_pre) / sum(terms_dist)):.17g}" if sum(terms_dist) else "inf",
        "height_delta_word": _json_fraction(height_delta),
        "baseline_tail_delta_word": _json_fraction(baseline_tail_delta),
        "baseline_tail_all_zero": all(value == 0 for value in baseline_tail_delta),
        "term_delta_sign_word": "".join(_sign(delta) for delta in deltas),
        "min_prefix_delta": f"{min(prefix):.17g}",
        "min_tail_delta": f"{min(tail):.17g}",
        "debt": f"{debt:.17g}",
        "recovery": f"{recovery:.17g}",
        "recovery_ratio": f"{(recovery / debt):.17g}" if debt else "inf",
        "g_word": _json_fraction(g),
    }


def _iter_rows(args: argparse.Namespace):
    counts: Counter[tuple[str, str]] = Counter()
    seen: set[tuple[str, int, int, int, tuple[int, ...]]] = set()
    for path in args.input_csv:
        with path.open(newline="") as handle:
            reader = csv.DictReader(handle)
            for row in reader:
                if not row.get("m") or not row.get("N") or not row.get("d"):
                    continue
                zeta = _parse_zeta(row.get("zeta", ""))
                if zeta is None:
                    continue
                stage = row.get("stage") or row.get("source_stage") or "missing_stage"
                if args.stage and stage not in args.stage:
                    continue
                key = (path.name, int(row["m"]), int(row["N"]), int(row["d"]), zeta)
                if args.unique and key in seen:
                    continue
                seen.add(key)
                stage_key = (path.name, stage)
                if args.max_per_source_stage is not None and counts[stage_key] >= args.max_per_source_stage:
                    continue
                counts[stage_key] += 1
                yield path.name, stage, int(row["m"]), int(row["N"]), int(row["d"]), zeta


def _write_summary(
    output_md: Path,
    output_csv: Path,
    scanned: int,
    accepted: int,
    rows: list[dict[str, object]],
    elapsed: float,
) -> None:
    n_counts = Counter(str(row["N"]) for row in rows)
    status_counts = Counter(str(row["abstract_status"]) for row in rows)
    positive = sum(float(row["C_difference"] or 0) > 0 for row in rows)
    baseline_tail_zero = sum(str(row["baseline_tail_all_zero"]) == "True" for row in rows)
    lines = [
        "# Abstract Monodromy Profile Probe",
        "",
        f"Generated: {date.today()}",
        "",
        f"- output CSV: `{output_csv}`",
        f"- scanned selected rows: `{scanned}`",
        f"- profile rows: `{accepted}`",
        f"- elapsed seconds: `{elapsed:.3f}`",
        "",
        "## Counts",
        "",
        "```text",
        f"N counts: {dict(sorted(n_counts.items()))}",
        f"status counts: {dict(sorted(status_counts.items()))}",
        f"C_predecessor > C_distinguished: {positive}/{accepted}",
        f"baseline-tail delta all zero: {baseline_tail_zero}/{accepted}",
        "```",
        "",
        "## Sample Rows",
        "",
        "| case | source | stage | m | N | d | status | Cdiff | ratio | sign word | baseline-tail zero |",
        "|---:|---|---|---:|---:|---:|---|---:|---:|---|---|",
    ]
    for row in rows[:40]:
        lines.append(
            f"| {row['case_id']} | `{row['source']}` | `{row['source_stage']}` | "
            f"{row['m']} | {row['N']} | {row['d']} | "
            f"`{row['abstract_status']}` | {row['C_difference']} | {row['predecessor_ratio']} | "
            f"`{row['term_delta_sign_word']}` | {row['baseline_tail_all_zero']} |"
        )
    output_md.write_text("\n".join(lines) + "\n")


def run(args: argparse.Namespace) -> None:
    args.output_csv.parent.mkdir(parents=True, exist_ok=True)
    args.output_md.parent.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    scanned = 0
    rows: list[dict[str, object]] = []
    with args.output_csv.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        handle.flush()
        for source, stage, m, n, d, zeta in _iter_rows(args):
            scanned += 1
            row = _profile_row(len(rows) + 1, source, stage, m, n, d, zeta)
            if row["abstract_status"] != "rational_profile":
                continue
            rows.append(row)
            writer.writerow(row)
            handle.flush()
            if len(rows) % args.progress_interval == 0:
                print(f"PROGRESS scanned={scanned} profiles={len(rows)}", flush=True)
    elapsed = time.monotonic() - start
    _write_summary(args.output_md, args.output_csv, scanned, len(rows), rows, elapsed)
    print("=" * 72, flush=True)
    print(f"Scanned selected rows: {scanned}", flush=True)
    print(f"Profile rows:          {len(rows)}", flush=True)
    print(f"Wrote CSV:             {args.output_csv}", flush=True)
    print(f"Wrote markdown:        {args.output_md}", flush=True)


def _parse_args() -> argparse.Namespace:
    today = date.today().strftime("%Y%m%d")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-csv", type=Path, action="append", required=True)
    parser.add_argument("--stage", action="append", default=[])
    parser.add_argument("--max-per-source-stage", type=int, default=20)
    parser.add_argument("--unique", action="store_true")
    parser.add_argument("--progress-interval", type=int, default=10)
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(f"working_data/abstract_monodromy_profiles_{today}.csv"),
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path(f"working_data/abstract_monodromy_profiles_{today}.md"),
    )
    return parser.parse_args()


def main() -> None:
    args = _parse_args()
    print("Abstract monodromy profile probe", flush=True)
    print(f"Outputs: {args.output_csv}, {args.output_md}", flush=True)
    run(args)


if __name__ == "__main__":
    main()
