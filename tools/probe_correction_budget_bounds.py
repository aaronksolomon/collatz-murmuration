"""Probe algebraic correction-budget caps against integer windows."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
import csv
import random
from dataclasses import dataclass
from math import log2
from pathlib import Path
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import accelerated_integer_excursion
from collatz.correction_budget import (
    max_fraction_from_min_odd,
    one_runs_from_word,
    row_min_odd_cap,
    run_profile_max_fraction,
    run_profile_minimum_cap,
)
from collatz.cycles import parity_vector_to_int, uniform_ab_parity_vector
from tools.adversarial_trace_floor import candidate_for_window, local_minimum_offsets
from tools.probe_torus_closure_metrics import odd_step_values, torus_target, xi_for_odd_values
from tools.probe_weighted_recovery_profiles import ab_profile_context, profile_word
from tools.run_adversarial_trace_grid import chunked
from tools.survey_integer_near_cycles import BitScan, parse_bit_scan, parse_row, seeds_for_scan


@dataclass(frozen=True)
class BudgetRecord:
    """One window scored by algebraic correction-budget caps."""

    row: tuple[int, int]
    seed: int
    left_index: int
    word_int: int
    floor_ratio: float
    weighted_loss_bits: float
    xi_ratio: float
    odd_min_bits: float
    local_min_bits: float
    row_cap_bits: float
    profile_cap_bits: float
    odd_min_over_row_cap_bits: float
    local_min_over_profile_cap_bits: float
    row_bound_xi_ratio: float
    profile_bound_xi_ratio: float
    local_minima: int
    max_one_run: int


@dataclass(frozen=True)
class CohortSummary:
    """Summary for one budget-cap cohort."""

    label: str
    count: int
    xi_ratio: tuple[float, float, float]
    floor: tuple[float, float, float]
    loss: tuple[float, float, float]
    odd_gap: tuple[float, float, float]
    local_gap: tuple[float, float, float]
    row_bound: tuple[float, float, float]
    profile_bound: tuple[float, float, float]
    cap_bits: tuple[float, float, float]
    local_minima: tuple[float, float, float]
    max_one_run: tuple[float, float, float]


@dataclass(frozen=True)
class RowSummary:
    """Budget-cap summaries for one row."""

    row: tuple[int, int]
    seen: int
    eligible: int
    matched: int
    row_cap_bits: float
    target: float
    cohorts: tuple[CohortSummary, ...]


def quantile(values: tuple[float, ...], fraction: float) -> float:
    """Return nearest-rank quantile."""
    if not values:
        return 0.0
    ordered = sorted(values)
    return ordered[round(fraction * (len(ordered) - 1))]


def triple(values: Iterable[float]) -> tuple[float, float, float]:
    """Return q50/q90/top triple."""
    collected = tuple(values)
    return (
        quantile(collected, 0.5),
        quantile(collected, 0.9),
        quantile(collected, 1.0),
    )


def local_minimum_values(values: tuple[int, ...], word: tuple[int, ...]) -> tuple[int, ...]:
    """Return trajectory values at local-minimum offsets."""
    return tuple(values[offset] for offset in local_minimum_offsets(word))


def summarize_cohort(label: str, records: tuple[BudgetRecord, ...]) -> CohortSummary:
    """Return quantile summary for one cohort."""
    return CohortSummary(
        label=label,
        count=len(records),
        xi_ratio=triple(record.xi_ratio for record in records),
        floor=triple(record.floor_ratio for record in records),
        loss=triple(record.weighted_loss_bits for record in records),
        odd_gap=triple(record.odd_min_over_row_cap_bits for record in records),
        local_gap=triple(record.local_min_over_profile_cap_bits for record in records),
        row_bound=triple(record.row_bound_xi_ratio for record in records),
        profile_bound=triple(record.profile_bound_xi_ratio for record in records),
        cap_bits=triple(record.profile_cap_bits for record in records),
        local_minima=triple(float(record.local_minima) for record in records),
        max_one_run=triple(float(record.max_one_run) for record in records),
    )


def top_fraction(records: tuple[BudgetRecord, ...], fraction: float) -> tuple[BudgetRecord, ...]:
    """Return the top Xi/R fraction, always keeping at least one record."""
    if not records:
        return ()
    ordered = sorted(records, key=lambda record: record.xi_ratio, reverse=True)
    return tuple(ordered[: max(1, round(len(ordered) * fraction))])


def build_summary(
    *,
    row: tuple[int, int],
    seen: int,
    eligible: int,
    records: tuple[BudgetRecord, ...],
    floor_thresholds: tuple[float, ...],
    max_losses: tuple[float, ...],
    top_xi_fractions: tuple[float, ...],
) -> RowSummary:
    """Build row summary with cap gaps and bounds."""
    cohorts = [summarize_cohort("all", records)]
    for fraction in top_xi_fractions:
        cohorts.append(summarize_cohort(f"top Xi/R {fraction:g}", top_fraction(records, fraction)))
    for threshold in floor_thresholds:
        selected = tuple(record for record in records if record.floor_ratio >= threshold)
        cohorts.append(summarize_cohort(f"floor>={threshold:g}", selected))
        for fraction in top_xi_fractions:
            cohorts.append(
                summarize_cohort(
                    f"floor>={threshold:g} & top Xi/R {fraction:g}",
                    top_fraction(selected, fraction),
                )
            )
    for threshold in max_losses:
        selected = tuple(record for record in records if record.weighted_loss_bits <= threshold)
        cohorts.append(summarize_cohort(f"loss<={threshold:g}", selected))
        for fraction in top_xi_fractions:
            cohorts.append(
                summarize_cohort(
                    f"loss<={threshold:g} & top Xi/R {fraction:g}",
                    top_fraction(selected, fraction),
                )
            )
    return RowSummary(
        row=row,
        seen=seen,
        eligible=eligible,
        matched=len(records),
        row_cap_bits=log2(row_min_odd_cap(*row)),
        target=torus_target(row),
        cohorts=tuple(cohorts),
    )


def scan_row(
    *,
    row: tuple[int, int],
    scans: tuple[BitScan, ...],
    max_steps: int,
    floor_bits: int | None,
    odd_only: bool,
    rng: random.Random,
) -> tuple[int, int, tuple[BudgetRecord, ...]]:
    """Scan integer windows and score algebraic correction caps."""
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    stop_below = (1 << floor_bits) if floor_bits is not None else None
    length, odd_steps = row
    target = torus_target(row)
    row_cap = row_min_odd_cap(*row)
    row_cap_bits = log2(row_cap)
    profile_cap_cache: dict[tuple[int, ...], float] = {}
    seen = 0
    eligible = 0
    records: list[BudgetRecord] = []
    total_samples = sum(scan.samples or 0 for scan in scans)
    for scan in scans:
        for seed_chunk in chunked(seeds_for_scan(scan, odd_only=odd_only, rng=rng), 10_000):
            for seed in seed_chunk:
                seen += 1
                values, _returned = accelerated_integer_excursion(
                    seed,
                    max_steps=max_steps,
                    stop_below=stop_below,
                )
                if len(values) <= length:
                    continue
                eligible += 1
                for left_index in range(len(values) - length):
                    candidate = candidate_for_window(
                        seed=seed,
                        values=values,
                        left_index=left_index,
                        row=row,
                        ab_word=ab_word,
                        ab_weight=ab_weight,
                    )
                    if candidate is None:
                        continue
                    window_values = values[left_index : left_index + length + 1]
                    odds = odd_step_values(window_values, candidate.word)
                    local_values = local_minimum_values(window_values, candidate.word)
                    if not odds or not local_values:
                        continue
                    xi, _contributions = xi_for_odd_values(odds)
                    one_runs = one_runs_from_word(candidate.word)
                    profile_cap = profile_cap_cache.get(one_runs)
                    if profile_cap is None:
                        profile_cap = run_profile_minimum_cap(
                            length,
                            odd_steps,
                            one_runs,
                        )
                        profile_cap_cache[one_runs] = profile_cap
                    profile_cap_bits = log2(profile_cap) if profile_cap > 0 else float("-inf")
                    odd_min = min(odds)
                    local_min = min(local_values)
                    profile = profile_word(
                        candidate.word,
                        ab_weight=ab_weight,
                        ab_prefixes=ab_prefixes,
                    )
                    records.append(
                        BudgetRecord(
                            row=row,
                            seed=seed,
                            left_index=left_index,
                            word_int=parity_vector_to_int(candidate.word),
                            floor_ratio=candidate.ab_floor_ratio,
                            weighted_loss_bits=profile.weighted_loss_bits,
                            xi_ratio=xi / target if target else float("inf"),
                            odd_min_bits=log2(odd_min),
                            local_min_bits=log2(local_min),
                            row_cap_bits=row_cap_bits,
                            profile_cap_bits=profile_cap_bits,
                            odd_min_over_row_cap_bits=log2(odd_min / row_cap),
                            local_min_over_profile_cap_bits=(
                                log2(local_min / profile_cap)
                                if profile_cap > 0
                                else float("inf")
                            ),
                            row_bound_xi_ratio=max_fraction_from_min_odd(
                                length,
                                odd_steps,
                                odd_min,
                            ),
                            profile_bound_xi_ratio=run_profile_max_fraction(
                                length,
                                odd_steps,
                                one_runs,
                                local_min,
                            ),
                            local_minima=candidate.local_minima,
                            max_one_run=max(one_runs),
                        )
                    )
            print(f"PROGRESS row={row[0]},{row[1]} {seen}/{total_samples}", flush=True)
    return seen, eligible, tuple(records)


def format_triple(values: tuple[float, float, float]) -> str:
    """Return q50/q90/top display text."""
    return f"{values[0]:.4g}/{values[1]:.4g}/{values[2]:.4g}"


def print_report(summaries: tuple[RowSummary, ...]) -> None:
    """Print markdown report."""
    print("# Correction Budget Bound Probe")
    print()
    print(
        "This report tests algebraic consequences of `Xi = R`: row-only odd-min "
        "caps and run-profile local-minimum caps."
    )
    print()
    for summary in summaries:
        print(f"## Row ({summary.row[0]},{summary.row[1]})")
        print()
        print(f"target R: {summary.target:.6g}")
        print(f"row odd-min cap bits for Xi=R: {summary.row_cap_bits:.6g}")
        print(f"seen: {summary.seen}")
        print(f"eligible: {summary.eligible}")
        print(f"matched windows: {summary.matched}")
        print()
        print(
            "| cohort | count | Xi/R q50/q90/top | floor q50/q90/top | "
            "loss q50/q90/top | odd-min above row cap bits q50/q90/top | "
            "local-min above profile cap bits q50/q90/top | "
            "row bound Xi/R q50/q90/top | profile bound Xi/R q50/q90/top | "
            "profile cap bits q50/q90/top | m q50/q90/top | max one-run q50/q90/top |"
        )
        print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
        for cohort in summary.cohorts:
            print(
                f"| {cohort.label} | {cohort.count} | "
                f"{format_triple(cohort.xi_ratio)} | "
                f"{format_triple(cohort.floor)} | "
                f"{format_triple(cohort.loss)} | "
                f"{format_triple(cohort.odd_gap)} | "
                f"{format_triple(cohort.local_gap)} | "
                f"{format_triple(cohort.row_bound)} | "
                f"{format_triple(cohort.profile_bound)} | "
                f"{format_triple(cohort.cap_bits)} | "
                f"{format_triple(cohort.local_minima)} | "
                f"{format_triple(cohort.max_one_run)} |"
            )
        print()


def write_csv(path: Path, records: Iterable[BudgetRecord]) -> None:
    """Write per-window correction-budget records as CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = tuple(BudgetRecord.__dataclass_fields__)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for record in records:
            row = {field: getattr(record, field) for field in fieldnames}
            row["row"] = f"{record.row[0]},{record.row[1]}"
            writer.writerow(row)


def run_probe(
    *,
    rows: tuple[tuple[int, int], ...],
    scans: tuple[BitScan, ...],
    max_steps: int,
    floor_bits: int | None,
    odd_only: bool,
    seed: int,
    floor_thresholds: tuple[float, ...],
    max_losses: tuple[float, ...],
    top_xi_fractions: tuple[float, ...],
    output: Path | None,
    csv_output: Path | None,
) -> tuple[RowSummary, ...]:
    """Run the correction-budget cap probe."""
    summaries = []
    records_by_row = {}
    for row_index, row in enumerate(rows):
        rng = random.Random(seed + row_index * 10_000)
        seen, eligible, records = scan_row(
            row=row,
            scans=scans,
            max_steps=max_steps,
            floor_bits=floor_bits,
            odd_only=odd_only,
            rng=rng,
        )
        records_by_row[row] = records
        summaries.append(
            build_summary(
                row=row,
                seen=seen,
                eligible=eligible,
                records=records,
                floor_thresholds=floor_thresholds,
                max_losses=max_losses,
                top_xi_fractions=top_xi_fractions,
            )
        )
    result = tuple(summaries)
    if output is not None:
        output.parent.mkdir(parents=True, exist_ok=True)
        with output.open("w", encoding="utf-8") as handle, contextlib.redirect_stdout(handle):
            print_report(result)
    if csv_output is not None:
        write_csv(csv_output, (record for row in rows for record in records_by_row[row]))
    return result


def validate_args(args: argparse.Namespace) -> None:
    """Reject invalid CLI inputs."""
    if args.max_steps <= 0:
        raise SystemExit("--max-steps must be positive")
    if args.floor_bits is not None and args.floor_bits < 0:
        raise SystemExit("--floor-bits must be non-negative")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", action="append", type=parse_row, required=True)
    parser.add_argument("--scan", action="append", type=parse_bit_scan)
    parser.add_argument("--max-steps", type=int, default=26_000)
    parser.add_argument("--floor-bits", type=int)
    parser.add_argument("--include-even", action="store_true")
    parser.add_argument("--floor-threshold", type=float, action="append", default=None)
    parser.add_argument("--max-loss", type=float, action="append", default=None)
    parser.add_argument("--top-xi-fraction", type=float, action="append", default=None)
    parser.add_argument("--seed", type=int, default=20260606)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--csv-output", type=Path)
    args = parser.parse_args()
    validate_args(args)
    summaries = run_probe(
        rows=tuple(args.row),
        scans=tuple(args.scan or (BitScan(38, 96, samples=20_000),)),
        max_steps=args.max_steps,
        floor_bits=args.floor_bits,
        odd_only=not args.include_even,
        seed=args.seed,
        floor_thresholds=tuple(args.floor_threshold or (0.10, 0.15, 0.20)),
        max_losses=tuple(args.max_loss or (2.5, 3.0, 3.5)),
        top_xi_fractions=tuple(args.top_xi_fraction or (0.01, 0.05, 0.10)),
        output=args.output,
        csv_output=args.csv_output,
    )
    if args.output is None:
        print_report(summaries)
    else:
        print(f"wrote report: {args.output}")
    if args.csv_output is not None:
        print(f"wrote csv: {args.csv_output}")


if __name__ == "__main__":
    main()
