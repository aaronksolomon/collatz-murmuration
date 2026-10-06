"""Probe Xi closure budget against descent and local-minimum structure."""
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
from collatz.cycles import parity_vector_to_int, uniform_ab_parity_vector
from tools.adversarial_trace_floor import candidate_for_window, local_minimum_offsets
from tools.probe_torus_closure_metrics import (
    contribution_share,
    odd_step_values,
    torus_target,
    xi_for_odd_values,
)
from tools.probe_weighted_recovery_profiles import ab_profile_context, profile_word
from tools.run_adversarial_trace_grid import chunked
from tools.survey_integer_near_cycles import BitScan, parse_bit_scan, parse_row, seeds_for_scan


@dataclass(frozen=True)
class XiDescentRecord:
    """One integer window with Xi and descent diagnostics."""

    row: tuple[int, int]
    seed: int
    left_index: int
    word_int: int
    start_bits: float
    end_bits: float
    floor_ratio: float
    weighted_loss_bits: float
    return_bits: float
    xi_ratio: float
    xi_gap: float
    xi_top1_share: float
    xi_top5_share: float
    odd_min_bits: float
    odd_min_rel_start_bits: float
    max_drawdown_bits: float
    endpoint_drop_bits: float
    local_minima: int
    local_min_min_bits: float
    local_min_rel_start_bits: float


@dataclass(frozen=True)
class CohortSummary:
    """Summary for one Xi/descent cohort."""

    label: str
    count: int
    xi_ratio: tuple[float, float, float]
    floor: tuple[float, float, float]
    loss: tuple[float, float, float]
    return_bits: tuple[float, float, float]
    odd_min_bits: tuple[float, float, float]
    odd_min_rel_start: tuple[float, float, float]
    max_drawdown: tuple[float, float, float]
    endpoint_drop: tuple[float, float, float]
    xi_top1: tuple[float, float, float]
    xi_top5: tuple[float, float, float]
    local_minima: tuple[float, float, float]
    local_min_rel_start: tuple[float, float, float]


@dataclass(frozen=True)
class RowSummary:
    """All Xi/descent summaries for one row."""

    row: tuple[int, int]
    seen: int
    eligible: int
    matched: int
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


def max_drawdown_bits(values: tuple[int, ...]) -> float:
    """Return the maximum later drop from a previous high, in log2 bits."""
    if not values:
        return 0.0
    running_high = log2(values[0])
    drawdown = 0.0
    for value in values[1:]:
        value_bits = log2(value)
        drawdown = max(drawdown, running_high - value_bits)
        running_high = max(running_high, value_bits)
    return drawdown


def local_minimum_values(values: tuple[int, ...], word: tuple[int, ...]) -> tuple[int, ...]:
    """Return trajectory values at local-minimum offsets."""
    return tuple(values[offset] for offset in local_minimum_offsets(word))


def summarize_cohort(label: str, records: tuple[XiDescentRecord, ...]) -> CohortSummary:
    """Return compact quantile summary for one cohort."""
    return CohortSummary(
        label=label,
        count=len(records),
        xi_ratio=triple(record.xi_ratio for record in records),
        floor=triple(record.floor_ratio for record in records),
        loss=triple(record.weighted_loss_bits for record in records),
        return_bits=triple(record.return_bits for record in records),
        odd_min_bits=triple(record.odd_min_bits for record in records),
        odd_min_rel_start=triple(record.odd_min_rel_start_bits for record in records),
        max_drawdown=triple(record.max_drawdown_bits for record in records),
        endpoint_drop=triple(record.endpoint_drop_bits for record in records),
        xi_top1=triple(record.xi_top1_share for record in records),
        xi_top5=triple(record.xi_top5_share for record in records),
        local_minima=triple(float(record.local_minima) for record in records),
        local_min_rel_start=triple(record.local_min_rel_start_bits for record in records),
    )


def top_fraction(
    records: tuple[XiDescentRecord, ...],
    fraction: float,
) -> tuple[XiDescentRecord, ...]:
    """Return the top Xi/R fraction, always keeping at least one record."""
    if not records:
        return ()
    ordered = sorted(records, key=lambda record: record.xi_ratio, reverse=True)
    keep = max(1, round(len(ordered) * fraction))
    return tuple(ordered[:keep])


def row_summary(
    *,
    row: tuple[int, int],
    seen: int,
    eligible: int,
    records: tuple[XiDescentRecord, ...],
    floor_thresholds: tuple[float, ...],
    max_losses: tuple[float, ...],
    top_xi_fractions: tuple[float, ...],
) -> RowSummary:
    """Return row-level obstruction summaries."""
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
) -> tuple[int, int, tuple[XiDescentRecord, ...]]:
    """Scan one row for exact windows and score Xi/descent structure."""
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    stop_below = (1 << floor_bits) if floor_bits is not None else None
    length, _odd_steps = row
    target = torus_target(row)
    seen = 0
    eligible = 0
    records: list[XiDescentRecord] = []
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
                    xi, contributions = xi_for_odd_values(odds)
                    profile = profile_word(
                        candidate.word,
                        ab_weight=ab_weight,
                        ab_prefixes=ab_prefixes,
                    )
                    local_values = local_minimum_values(window_values, candidate.word)
                    start_bits = log2(window_values[0])
                    end_bits = log2(window_values[-1])
                    odd_min = min(odds) if odds else window_values[0]
                    local_min = min(local_values) if local_values else window_values[0]
                    records.append(
                        XiDescentRecord(
                            row=row,
                            seed=seed,
                            left_index=left_index,
                            word_int=parity_vector_to_int(candidate.word),
                            start_bits=start_bits,
                            end_bits=end_bits,
                            floor_ratio=candidate.ab_floor_ratio,
                            weighted_loss_bits=profile.weighted_loss_bits,
                            return_bits=candidate.return_bits,
                            xi_ratio=xi / target if target else float("inf"),
                            xi_gap=xi - target,
                            xi_top1_share=contribution_share(contributions, 1),
                            xi_top5_share=contribution_share(contributions, 5),
                            odd_min_bits=log2(odd_min),
                            odd_min_rel_start_bits=log2(odd_min) - start_bits,
                            max_drawdown_bits=max_drawdown_bits(window_values),
                            endpoint_drop_bits=start_bits - end_bits,
                            local_minima=candidate.local_minima,
                            local_min_min_bits=log2(local_min),
                            local_min_rel_start_bits=log2(local_min) - start_bits,
                        )
                    )
            print(f"PROGRESS row={row[0]},{row[1]} {seen}/{total_samples}", flush=True)
    return seen, eligible, tuple(records)


def format_triple(values: tuple[float, float, float]) -> str:
    """Return q50/q90/top display text."""
    return f"{values[0]:.4g}/{values[1]:.4g}/{values[2]:.4g}"


def print_report_with_records(
    summaries: tuple[RowSummary, ...],
    records_by_row: dict[tuple[int, int], tuple[XiDescentRecord, ...]],
    *,
    top_records: int,
) -> None:
    """Print markdown report including top-record tables."""
    print("# Xi Budget vs Descent Probe")
    print()
    print(
        "This report ranks exact-row integer windows by `Xi/R` and asks whether "
        "closure correction requires small odd values, steep drawdowns, or "
        "local-minimum structure that conflicts with high Haar floor."
    )
    print()
    for summary in summaries:
        print(f"## Row ({summary.row[0]},{summary.row[1]})")
        print()
        print(f"seen: {summary.seen}")
        print(f"eligible: {summary.eligible}")
        print(f"matched windows: {summary.matched}")
        print()
        print(
            "| cohort | count | Xi/R q50/q90/top | floor q50/q90/top | "
            "loss q50/q90/top | Q q50/q90/top | odd min bits q50/q90/top | "
            "odd min-start q50/q90/top | drawdown q50/q90/top | "
            "endpoint drop q50/q90/top | Xi top1 q50/q90/top | "
            "Xi top5 q50/q90/top | m q50/q90/top | local min-start q50/q90/top |"
        )
        print(
            "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"
        )
        for cohort in summary.cohorts:
            print(
                f"| {cohort.label} | {cohort.count} | "
                f"{format_triple(cohort.xi_ratio)} | "
                f"{format_triple(cohort.floor)} | "
                f"{format_triple(cohort.loss)} | "
                f"{format_triple(cohort.return_bits)} | "
                f"{format_triple(cohort.odd_min_bits)} | "
                f"{format_triple(cohort.odd_min_rel_start)} | "
                f"{format_triple(cohort.max_drawdown)} | "
                f"{format_triple(cohort.endpoint_drop)} | "
                f"{format_triple(cohort.xi_top1)} | "
                f"{format_triple(cohort.xi_top5)} | "
                f"{format_triple(cohort.local_minima)} | "
                f"{format_triple(cohort.local_min_rel_start)} |"
            )
        print()
        print("### Top Xi/R Records")
        print()
        print(
            "| rank | seed | left | word int | Xi/R | Xi-R | floor | loss | Q | odd min bits | "
            "odd min-start | drawdown | endpoint drop | top1 | top5 | m |"
        )
        print(
            "|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"
        )
        for rank, record in enumerate(
            sorted(records_by_row[summary.row], key=lambda item: item.xi_ratio, reverse=True)[
                :top_records
            ],
            start=1,
        ):
            print(
                f"| {rank} | {record.seed} | {record.left_index} | "
                f"{record.word_int} | "
                f"{record.xi_ratio:.6g} | {record.xi_gap:.4g} | "
                f"{record.floor_ratio:.4g} | {record.weighted_loss_bits:.4g} | "
                f"{record.return_bits:.4g} | {record.odd_min_bits:.3f} | "
                f"{record.odd_min_rel_start_bits:.3f} | "
                f"{record.max_drawdown_bits:.3f} | {record.endpoint_drop_bits:.3f} | "
                f"{record.xi_top1_share:.3f} | {record.xi_top5_share:.3f} | "
                f"{record.local_minima} |"
            )
        print()


def write_csv(path: Path, records: Iterable[XiDescentRecord]) -> None:
    """Write per-window records as CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = tuple(XiDescentRecord.__dataclass_fields__)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for record in records:
            row = {field: getattr(record, field) for field in fieldnames}
            row["row"] = f"{record.row[0]},{record.row[1]}"
            writer.writerow(row)


def write_report(
    path: Path,
    summaries: tuple[RowSummary, ...],
    records_by_row: dict[tuple[int, int], tuple[XiDescentRecord, ...]],
    *,
    top_records: int,
) -> None:
    """Write markdown report."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle, contextlib.redirect_stdout(handle):
        print_report_with_records(summaries, records_by_row, top_records=top_records)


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
    top_records: int,
) -> tuple[RowSummary, ...]:
    """Run the Xi/descent obstruction probe."""
    seen_by_row = {}
    eligible_by_row = {}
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
        seen_by_row[row] = seen
        eligible_by_row[row] = eligible
        records_by_row[row] = records
    summaries = tuple(
        row_summary(
            row=row,
            seen=seen_by_row[row],
            eligible=eligible_by_row[row],
            records=records_by_row[row],
            floor_thresholds=floor_thresholds,
            max_losses=max_losses,
            top_xi_fractions=top_xi_fractions,
        )
        for row in rows
    )
    if output is not None:
        write_report(output, summaries, records_by_row, top_records=top_records)
    if csv_output is not None:
        write_csv(
            csv_output,
            (record for row in rows for record in records_by_row[row]),
        )
    return summaries


def validate_args(args: argparse.Namespace) -> None:
    """Reject invalid CLI inputs."""
    if args.max_steps <= 0:
        raise SystemExit("--max-steps must be positive")
    if args.floor_bits is not None and args.floor_bits < 0:
        raise SystemExit("--floor-bits must be non-negative")
    if args.top_records <= 0:
        raise SystemExit("--top-records must be positive")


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
    parser.add_argument("--top-records", type=int, default=12)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--csv-output", type=Path)
    args = parser.parse_args()
    validate_args(args)
    summaries = run_probe(
        rows=tuple(args.row),
        scans=tuple(args.scan or (BitScan(38, 96, samples=50_000),)),
        max_steps=args.max_steps,
        floor_bits=args.floor_bits,
        odd_only=not args.include_even,
        seed=args.seed,
        floor_thresholds=tuple(args.floor_threshold or (0.10, 0.15, 0.20)),
        max_losses=tuple(args.max_loss or (2.5, 3.0, 3.5)),
        top_xi_fractions=tuple(args.top_xi_fraction or (0.01, 0.05, 0.10)),
        output=args.output,
        csv_output=args.csv_output,
        top_records=args.top_records,
    )
    if args.output is None:
        print("No --output supplied; summary tables are only written to report files.")
        print(f"rows scanned: {len(summaries)}")
    else:
        print(f"wrote report: {args.output}")
    if args.csv_output is not None:
        print(f"wrote csv: {args.csv_output}")


if __name__ == "__main__":
    main()
