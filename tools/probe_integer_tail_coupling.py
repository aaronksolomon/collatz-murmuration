"""Probe coupling between integer-supplied placement tails and endpoint return."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
import random
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from math import sqrt
from pathlib import Path
from typing import Callable, Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import accelerated_integer_excursion
from collatz.cycles import uniform_ab_parity_vector
from tools.adversarial_trace_floor import candidate_for_window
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
class IntegerTailRecord:
    """One exact-row integer window scored by placement and return."""

    row: tuple[int, int]
    floor_ratio: float
    return_bits: float
    local_minima: int
    weighted_loss_bits: float
    deficit_area: float
    share32: float
    xi_ratio: float
    xi_gap: float
    xi_top1_share: float
    xi_top5_share: float
    height_bits: float
    green_share: float
    black_share: float
    white_share: float


@dataclass(frozen=True)
class ScanTask:
    """One row/seed chunk to scan."""

    row: tuple[int, int]
    seeds: range | tuple[int, ...]
    max_steps: int
    floor_bits: int | None


@dataclass(frozen=True)
class ChunkResult:
    """Result from one scanned seed chunk."""

    row: tuple[int, int]
    seen: int
    eligible: int
    records: tuple[IntegerTailRecord, ...]


@dataclass(frozen=True)
class CohortSummary:
    """Summary of one placement/return cohort."""

    label: str
    count: int
    floor: tuple[float, float, float]
    return_bits: tuple[float, float, float]
    loss: tuple[float, float, float]
    deficit: tuple[float, float, float]
    share32: tuple[float, float, float]
    xi_ratio: tuple[float, float, float]
    xi_gap: tuple[float, float, float]
    xi_top1: tuple[float, float, float]
    xi_top5: tuple[float, float, float]
    local_minima: tuple[float, float, float]


@dataclass(frozen=True)
class RowSummary:
    """All cohort summaries for one row."""

    row: tuple[int, int]
    seen: int
    eligible: int
    matched: int
    corr_floor_return: float | None
    corr_loss_return: float | None
    cohorts: tuple[CohortSummary, ...]


def quantile(values: tuple[float, ...], fraction: float) -> float:
    """Return nearest-rank quantile."""
    if not values:
        return 0.0
    ordered = sorted(values)
    index = round(fraction * (len(ordered) - 1))
    return ordered[index]


def triple(values: Iterable[float]) -> tuple[float, float, float]:
    """Return q50/q90/top triple."""
    collected = tuple(values)
    return (
        quantile(collected, 0.5),
        quantile(collected, 0.9),
        quantile(collected, 1.0),
    )


def pearson(left: tuple[float, ...], right: tuple[float, ...]) -> float | None:
    """Return Pearson correlation, or None when undefined."""
    if len(left) < 2 or len(left) != len(right):
        return None
    left_mean = sum(left) / len(left)
    right_mean = sum(right) / len(right)
    covariance = sum(
        (left_value - left_mean) * (right_value - right_mean)
        for left_value, right_value in zip(left, right, strict=True)
    )
    left_var = sum((value - left_mean) ** 2 for value in left)
    right_var = sum((value - right_mean) ** 2 for value in right)
    denominator = sqrt(left_var * right_var)
    return None if denominator == 0 else covariance / denominator


def summarize_cohort(
    label: str,
    records: tuple[IntegerTailRecord, ...],
) -> CohortSummary:
    """Summarize one selected cohort."""
    return CohortSummary(
        label=label,
        count=len(records),
        floor=triple(record.floor_ratio for record in records),
        return_bits=triple(record.return_bits for record in records),
        loss=triple(record.weighted_loss_bits for record in records),
        deficit=triple(record.deficit_area for record in records),
        share32=triple(record.share32 for record in records),
        xi_ratio=triple(record.xi_ratio for record in records),
        xi_gap=triple(record.xi_gap for record in records),
        xi_top1=triple(record.xi_top1_share for record in records),
        xi_top5=triple(record.xi_top5_share for record in records),
        local_minima=triple(float(record.local_minima) for record in records),
    )


def row_summary(
    *,
    row: tuple[int, int],
    seen: int,
    eligible: int,
    records: tuple[IntegerTailRecord, ...],
    floor_thresholds: tuple[float, ...],
    max_losses: tuple[float, ...],
    min_returns: tuple[float, ...],
) -> RowSummary:
    """Return row-level coupling summaries."""
    cohorts = [summarize_cohort("all", records)]
    selectors: list[tuple[str, Callable[[IntegerTailRecord], bool]]] = []
    selectors.extend(
        (
            f"floor>={threshold:g}",
            lambda record, threshold=threshold: record.floor_ratio >= threshold,
        )
        for threshold in floor_thresholds
    )
    selectors.extend(
        (
            f"loss<={threshold:g}",
            lambda record, threshold=threshold: record.weighted_loss_bits <= threshold,
        )
        for threshold in max_losses
    )
    selectors.extend(
        (
            f"Q>={threshold:g}",
            lambda record, threshold=threshold: record.return_bits >= threshold,
        )
        for threshold in min_returns
    )
    for label, selector in selectors:
        cohorts.append(
            summarize_cohort(
                label,
                tuple(record for record in records if selector(record)),
            )
        )

    for floor_threshold in floor_thresholds:
        for return_threshold in min_returns:
            label = f"floor>={floor_threshold:g} & Q>={return_threshold:g}"
            cohorts.append(
                summarize_cohort(
                    label,
                    tuple(
                        record
                        for record in records
                        if record.floor_ratio >= floor_threshold
                        and record.return_bits >= return_threshold
                    ),
                )
            )
    for loss_threshold in max_losses:
        for return_threshold in min_returns:
            label = f"loss<={loss_threshold:g} & Q>={return_threshold:g}"
            cohorts.append(
                summarize_cohort(
                    label,
                    tuple(
                        record
                        for record in records
                        if record.weighted_loss_bits <= loss_threshold
                        and record.return_bits >= return_threshold
                    ),
                )
            )

    return RowSummary(
        row=row,
        seen=seen,
        eligible=eligible,
        matched=len(records),
        corr_floor_return=pearson(
            tuple(record.floor_ratio for record in records),
            tuple(record.return_bits for record in records),
        ),
        corr_loss_return=pearson(
            tuple(record.weighted_loss_bits for record in records),
            tuple(record.return_bits for record in records),
        ),
        cohorts=tuple(cohorts),
    )


def scan_task(task: ScanTask) -> ChunkResult:
    """Scan one seed chunk for exact-row windows."""
    ab_word = uniform_ab_parity_vector(*task.row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    stop_below = (1 << task.floor_bits) if task.floor_bits is not None else None
    length, _odd_steps = task.row
    eligible = 0
    records: list[IntegerTailRecord] = []
    for seed in task.seeds:
        values, _returned = accelerated_integer_excursion(
            seed,
            max_steps=task.max_steps,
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
                row=task.row,
                ab_word=ab_word,
                ab_weight=ab_weight,
            )
            if candidate is None:
                continue
            profile = profile_word(
                candidate.word,
                ab_weight=ab_weight,
                ab_prefixes=ab_prefixes,
            )
            window_values = values[left_index : left_index + length + 1]
            xi, xi_contributions = xi_for_odd_values(
                odd_step_values(window_values, candidate.word)
            )
            target = torus_target(task.row)
            records.append(
                IntegerTailRecord(
                    row=task.row,
                    floor_ratio=candidate.ab_floor_ratio,
                    return_bits=candidate.return_bits,
                    local_minima=candidate.local_minima,
                    weighted_loss_bits=profile.weighted_loss_bits,
                    deficit_area=profile.ab_deficit_area,
                    share32=profile.early_share_32,
                    xi_ratio=xi / target if target else float("inf"),
                    xi_gap=xi - target,
                    xi_top1_share=contribution_share(xi_contributions, 1),
                    xi_top5_share=contribution_share(xi_contributions, 5),
                    height_bits=candidate.height_bits,
                    green_share=candidate.modular.green_share,
                    black_share=candidate.modular.black_share,
                    white_share=candidate.modular.white_share,
                )
            )
    return ChunkResult(
        row=task.row,
        seen=len(task.seeds),
        eligible=eligible,
        records=tuple(records),
    )


def build_tasks(
    *,
    rows: tuple[tuple[int, int], ...],
    scans: tuple[BitScan, ...],
    max_steps: int,
    floor_bits: int | None,
    odd_only: bool,
    seed: int,
    chunk_size: int,
) -> tuple[ScanTask, ...]:
    """Build deterministic row/seed chunk tasks."""
    tasks = []
    for row_index, row in enumerate(rows):
        rng = random.Random(seed + row_index * 10_000)
        for scan in scans:
            seeds = seeds_for_scan(scan, odd_only=odd_only, rng=rng)
            for seed_chunk in chunked(seeds, chunk_size):
                tasks.append(
                    ScanTask(
                        row=row,
                        seeds=seed_chunk,
                        max_steps=max_steps,
                        floor_bits=floor_bits,
                    )
                )
    return tuple(tasks)


def format_triple(values: tuple[float, float, float], *, digits: int = 3) -> str:
    """Return q50/q90/top display text."""
    return f"{values[0]:.{digits}f}/{values[1]:.{digits}f}/{values[2]:.{digits}f}"


def optional_float(value: float | None) -> str:
    """Return display text for optional floats."""
    return "-" if value is None else f"{value:.3f}"


def print_report(summaries: tuple[RowSummary, ...]) -> None:
    """Print markdown coupling report."""
    print("# Integer Tail Coupling Probe")
    print()
    for summary in summaries:
        print(f"## Row ({summary.row[0]},{summary.row[1]})")
        print()
        print(f"seen: {summary.seen}")
        print(f"eligible: {summary.eligible}")
        print(f"matched windows: {summary.matched}")
        print(f"corr(floor,Q): {optional_float(summary.corr_floor_return)}")
        print(f"corr(loss,Q): {optional_float(summary.corr_loss_return)}")
        print()
        print(
            "| cohort | count | floor q50/q90/top | Q q50/q90/top | "
            "loss q50/q90/top | Xi/R q50/q90/top | Xi gap q50/q90/top | "
            "Xi top1 q50/q90/top | deficit q50/q90/top | share32 q50/q90/top | "
            "m q50/q90/top |"
        )
        print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
        for cohort in summary.cohorts:
            print(
                f"| {cohort.label} | {cohort.count} | "
                f"{format_triple(cohort.floor)} | "
                f"{format_triple(cohort.return_bits)} | "
                f"{format_triple(cohort.loss)} | "
                f"{format_triple(cohort.xi_ratio)} | "
                f"{format_triple(cohort.xi_gap)} | "
                f"{format_triple(cohort.xi_top1)} | "
                f"{format_triple(cohort.deficit)} | "
                f"{format_triple(cohort.share32)} | "
                f"{format_triple(cohort.local_minima, digits=1)} |"
            )
        print()


def write_report(path: Path, summaries: tuple[RowSummary, ...]) -> None:
    """Write a markdown report."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle, contextlib.redirect_stdout(handle):
        print_report(summaries)


def run_probe(
    *,
    rows: tuple[tuple[int, int], ...],
    scans: tuple[BitScan, ...],
    max_steps: int,
    floor_bits: int | None,
    odd_only: bool,
    seed: int,
    chunk_size: int,
    workers: int,
    floor_thresholds: tuple[float, ...],
    max_losses: tuple[float, ...],
    min_returns: tuple[float, ...],
    output: Path | None,
) -> tuple[RowSummary, ...]:
    """Run the integer placement/return coupling probe."""
    tasks = build_tasks(
        rows=rows,
        scans=scans,
        max_steps=max_steps,
        floor_bits=floor_bits,
        odd_only=odd_only,
        seed=seed,
        chunk_size=chunk_size,
    )
    seen_by_row = {row: 0 for row in rows}
    eligible_by_row = {row: 0 for row in rows}
    records_by_row: dict[tuple[int, int], list[IntegerTailRecord]] = {row: [] for row in rows}

    def current_summaries() -> tuple[RowSummary, ...]:
        return tuple(
            row_summary(
                row=row,
                seen=seen_by_row[row],
                eligible=eligible_by_row[row],
                records=tuple(records_by_row[row]),
                floor_thresholds=floor_thresholds,
                max_losses=max_losses,
                min_returns=min_returns,
            )
            for row in rows
        )

    if workers == 1:
        for task_index, task in enumerate(tasks, start=1):
            result = scan_task(task)
            seen_by_row[result.row] += result.seen
            eligible_by_row[result.row] += result.eligible
            records_by_row[result.row].extend(result.records)
            if output is not None:
                write_report(output, current_summaries())
            print(f"PROGRESS {task_index}/{len(tasks)}", flush=True)
    else:
        with ProcessPoolExecutor(max_workers=workers) as executor:
            for task_index, result in enumerate(executor.map(scan_task, tasks), start=1):
                seen_by_row[result.row] += result.seen
                eligible_by_row[result.row] += result.eligible
                records_by_row[result.row].extend(result.records)
                if output is not None:
                    write_report(output, current_summaries())
                print(f"PROGRESS {task_index}/{len(tasks)}", flush=True)

    summaries = current_summaries()
    if output is not None:
        write_report(output, summaries)
    return summaries


def validate_args(args: argparse.Namespace) -> None:
    """Reject invalid CLI inputs."""
    if args.max_steps <= 0:
        raise SystemExit("--max-steps must be positive")
    if args.chunk_size <= 0:
        raise SystemExit("--chunk-size must be positive")
    if args.workers <= 0:
        raise SystemExit("--workers must be positive")
    if args.floor_bits is not None and args.floor_bits < 0:
        raise SystemExit("--floor-bits must be non-negative")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", action="append", type=parse_row, required=True)
    parser.add_argument("--scan", action="append", type=parse_bit_scan)
    parser.add_argument("--max-steps", type=int, default=20_000)
    parser.add_argument("--floor-bits", type=int)
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--chunk-size", type=int, default=50_000)
    parser.add_argument("--include-even", action="store_true")
    parser.add_argument("--floor-threshold", type=float, action="append", default=None)
    parser.add_argument("--max-loss", type=float, action="append", default=None)
    parser.add_argument("--min-return", type=float, action="append", default=None)
    parser.add_argument("--seed", type=int, default=20260605)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    validate_args(args)

    summaries = run_probe(
        rows=tuple(args.row),
        scans=tuple(args.scan or (BitScan(44, 126, samples=100_000),)),
        max_steps=args.max_steps,
        floor_bits=args.floor_bits,
        odd_only=not args.include_even,
        seed=args.seed,
        chunk_size=args.chunk_size,
        workers=args.workers,
        floor_thresholds=tuple(args.floor_threshold or (0.10, 0.15, 0.20)),
        max_losses=tuple(args.max_loss or (2.0, 2.5, 3.0)),
        min_returns=tuple(args.min_return or (0.0, 2.0)),
        output=args.output,
    )
    if args.output is None:
        print_report(summaries)
    else:
        print(f"wrote report: {args.output}")


if __name__ == "__main__":
    main()
