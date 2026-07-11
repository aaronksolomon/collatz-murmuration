#!/usr/bin/env python3
"""Extract periodic-background and seam diagnostics for terminal-full survivors."""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from datetime import date
from fractions import Fraction
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_aperiodic_geo_near_failures import _lambda_value, build_record  # noqa: E402
from tools.probe_local_ladder_chain_charging import canonical  # noqa: E402

CSV_FIELDS = [
    "source_stage",
    "u",
    "z",
    "m",
    "N",
    "d",
    "tau",
    "g",
    "canonical_g",
    "theta",
    "q",
    "r",
    "zero_set",
    "zero_returns",
    "active_set",
    "geo_margin",
    "exact_margin",
    "nearest_period",
    "nearest_period_distance",
    "periodic_background",
    "defect_vector",
    "positive_defect_positions",
    "negative_defect_positions",
    "defect_l1",
    "centered_increments",
    "centered_levels",
    "level_min",
    "level_max",
    "level_range",
    "zeta",
    "eta_word",
    "eta_alphabet",
    "eta_balanced",
    "eta_lift_partial_sums",
    "eta_lift_range",
    "column_words",
]


def _fraction_string(value: Fraction | float | int | str) -> str:
    if isinstance(value, float):
        return f"{value:.12g}"
    if isinstance(value, str):
        return value
    value = Fraction(value)
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def _json_fraction_list(values: list[Fraction] | tuple[Fraction, ...]) -> str:
    return json.dumps([_fraction_string(value) for value in values])


def _least_period(values: tuple[int, ...]) -> int:
    u = len(values)
    for period in range(1, u):
        if u % period == 0 and all(values[index] == values[index % period] for index in range(u)):
            return period
    return u


def _nearest_period(values: tuple[int, ...]) -> tuple[int, int, tuple[int, ...]]:
    u = len(values)
    best_period = u
    best_distance = u + 1
    best_background = values
    for period in range(1, u):
        if u % period != 0:
            continue
        background = tuple(values[index % period] for index in range(u))
        distance = sum(left != right for left, right in zip(values, background, strict=True))
        if (distance, period) < (best_distance, best_period):
            best_period = period
            best_distance = distance
            best_background = background
    return best_period, best_distance, best_background


def _centered(g: tuple[int, ...]) -> tuple[tuple[Fraction, ...], tuple[Fraction, ...]]:
    u = len(g)
    z = sum(g)
    increments = tuple(Fraction(value) - Fraction(z, u) for value in g)
    levels = [Fraction(0)]
    current = Fraction(0)
    for value in increments[:-1]:
        current += value
        levels.append(current)
    return increments, tuple(levels)


def _orbit_indices(u: int, tau: int, residue: int, n: int) -> tuple[int, ...]:
    return tuple((residue + step * tau) % u for step in range(n))


def _zeta_from_zero_set(zero_set: tuple[int, ...], u: int, tau: int, m: int, n: int) -> list[int | str]:
    zero_lookup = set(zero_set)
    zeta: list[int | str] = []
    for residue in range(m):
        steps = [step for step, index in enumerate(_orbit_indices(u, tau, residue, n)) if index in zero_lookup]
        zeta.append(steps[0] if len(steps) == 1 else "")
    return zeta


def _balanced_delta(left: int, right: int, n: int) -> int:
    delta = (right - left) % n
    if delta > n // 2:
        delta -= n
    return delta


def _phase_data(zeta: list[int | str], n: int) -> tuple[list[int], list[int], list[int], int]:
    if any(value == "" for value in zeta):
        return [], [], [], 0
    zeta_int = [int(value) for value in zeta]
    eta = [(zeta_int[(index + 1) % len(zeta_int)] - zeta_int[index]) % n for index in range(len(zeta_int))]
    eta_balanced = [
        _balanced_delta(zeta_int[index], zeta_int[(index + 1) % len(zeta_int)], n)
        for index in range(len(zeta_int))
    ]
    partial = [0]
    running = 0
    for value in eta_balanced[:-1]:
        running += value
        partial.append(running)
    return eta, eta_balanced, partial, max(partial) - min(partial)


def _row(row: dict[str, str]) -> dict[str, object] | None:
    g = tuple(json.loads(row["candidate_g"]))
    canonical_g = canonical(g)
    record = build_record(source="phase_slip", mode="audit", ordinal=0, attempts=0, g=canonical_g)
    if record is None:
        return None
    u = len(canonical_g)
    z = sum(canonical_g)
    n = record.u // record.tau_gcd
    m = record.tau_gcd
    tau = record.tau
    theta = _lambda_value(u, z) ** (1 / u)
    period, distance, background = _nearest_period(canonical_g)
    defect = tuple(value - base for value, base in zip(canonical_g, background, strict=True))
    increments, levels = _centered(canonical_g)
    zeta = _zeta_from_zero_set(record.zero_returns[:-1], u, tau, m, n)
    eta, eta_balanced, eta_partial, eta_range = _phase_data(zeta, n)
    columns = [
        [canonical_g[index] for index in _orbit_indices(u, tau, residue, n)]
        for residue in range(m)
    ]
    return {
        "source_stage": row["stage"],
        "u": u,
        "z": z,
        "m": m,
        "N": n,
        "d": tau // m,
        "tau": tau,
        "g": row["candidate_g"],
        "canonical_g": json.dumps(canonical_g),
        "theta": _fraction_string(theta),
        "q": record.q,
        "r": record.r,
        "zero_set": json.dumps(record.zero_set),
        "zero_returns": json.dumps(record.zero_returns),
        "active_set": json.dumps(record.active_set),
        "geo_margin": _fraction_string(record.geo_margin),
        "exact_margin": _fraction_string(record.exact_margin),
        "nearest_period": period,
        "nearest_period_distance": distance,
        "periodic_background": json.dumps(background),
        "defect_vector": json.dumps(defect),
        "positive_defect_positions": json.dumps([index for index, value in enumerate(defect) if value > 0]),
        "negative_defect_positions": json.dumps([index for index, value in enumerate(defect) if value < 0]),
        "defect_l1": sum(abs(value) for value in defect),
        "centered_increments": _json_fraction_list(increments),
        "centered_levels": _json_fraction_list(levels),
        "level_min": _fraction_string(min(levels)),
        "level_max": _fraction_string(max(levels)),
        "level_range": _fraction_string(max(levels) - min(levels)),
        "zeta": json.dumps(zeta),
        "eta_word": json.dumps(eta),
        "eta_alphabet": json.dumps(sorted(set(eta))),
        "eta_balanced": json.dumps(eta_balanced),
        "eta_lift_partial_sums": json.dumps(eta_partial),
        "eta_lift_range": eta_range,
        "column_words": json.dumps(columns),
    }


def _write_summary(output_md: Path, output_csv: Path, input_csv: Path, rows: list[dict[str, object]]) -> None:
    stage_counts = Counter(str(row["source_stage"]) for row in rows)
    period_counts = Counter(
        (str(row["source_stage"]), str(row["nearest_period"]), str(row["nearest_period_distance"]))
        for row in rows
    )
    defect_counts = Counter((str(row["source_stage"]), str(row["defect_l1"])) for row in rows)
    lines = [
        "# Terminal-Full Phase-Slip Diagnostics",
        "",
        f"Generated: {date.today()}",
        "",
        f"- input CSV: `{input_csv}`",
        f"- output CSV: `{output_csv}`",
        f"- rows analyzed: `{len(rows)}`",
        "",
        "## Stage Counts",
        "",
        "```text",
        *[f"{key}: {stage_counts[key]}" for key in sorted(stage_counts)],
        "```",
        "",
        "## Nearest Period / Distance Counts",
        "",
        "```text",
        *[f"{key}: {period_counts[key]}" for key in sorted(period_counts)],
        "```",
        "",
        "## Defect L1 Counts",
        "",
        "```text",
        *[f"{key}: {defect_counts[key]}" for key in sorted(defect_counts)],
        "```",
    ]
    output_md.write_text("\n".join(lines) + "\n")


def run(args: argparse.Namespace) -> None:
    args.output_csv.parent.mkdir(parents=True, exist_ok=True)
    args.output_md.parent.mkdir(parents=True, exist_ok=True)
    stages = set(args.stage)
    rows: list[dict[str, object]] = []
    seen: set[tuple[int, ...]] = set()
    with args.input_csv.open(newline="") as input_handle, args.output_csv.open("w", newline="") as output_handle:
        reader = csv.DictReader(input_handle)
        writer = csv.DictWriter(output_handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        output_handle.flush()
        for source_index, source_row in enumerate(reader, start=1):
            if source_row["stage"] not in stages:
                continue
            candidate = tuple(json.loads(source_row["candidate_g"]))
            key = canonical(candidate)
            if args.unique_canonical and key in seen:
                continue
            seen.add(key)
            analyzed = _row(source_row)
            if analyzed is None:
                continue
            rows.append(analyzed)
            writer.writerow(analyzed)
            output_handle.flush()
            if len(rows) % args.progress_interval == 0:
                print(f"PROGRESS analyzed={len(rows)} input_row={source_index}", flush=True)
    _write_summary(args.output_md, args.output_csv, args.input_csv, rows)
    print(f"analyzed={len(rows)}")
    print(f"wrote_csv={args.output_csv}")
    print(f"wrote_md={args.output_md}")


def parse_args() -> argparse.Namespace:
    today = date.today().strftime("%Y%m%d")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input-csv",
        type=Path,
        default=Path("working_data/terminal_full_transversal_census_sample_m8_N12_dsample_20260710.csv"),
    )
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(f"working_data/terminal_full_phase_slips_{today}.csv"),
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path(f"working_data/terminal_full_phase_slips_{today}.md"),
    )
    parser.add_argument(
        "--stage",
        action="append",
        default=["aperiodic_constant_B_full_plateau_survivor", "valid_imprimitive"],
    )
    parser.add_argument("--no-unique-canonical", dest="unique_canonical", action="store_false")
    parser.set_defaults(unique_canonical=True)
    parser.add_argument("--progress-interval", type=int, default=10)
    return parser.parse_args()


def main() -> None:
    run(parse_args())


if __name__ == "__main__":
    main()
