"""Probe word-only candidate correction distribution on integer-supplied windows."""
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
    candidate_cycle_correction_share,
    candidate_cycle_min_bits,
    candidate_cycle_xi_ratio,
    dominant_candidate_correction_index,
)
from collatz.cycles import parity_vector_to_int, uniform_ab_parity_vector
from tools.adversarial_trace_floor import candidate_for_window, local_minimum_offsets
from tools.probe_torus_closure_metrics import odd_step_values, torus_target, xi_for_odd_values
from tools.probe_weighted_recovery_profiles import ab_profile_context, profile_word
from tools.run_adversarial_trace_grid import chunked
from tools.survey_integer_near_cycles import BitScan, parse_bit_scan, parse_row, seeds_for_scan


@dataclass(frozen=True)
class CandidateCorrectionRecord:
    """One integer window scored by candidate correction distribution."""

    row: tuple[int, int]
    seed: int
    left_index: int
    word_int: int
    floor_ratio: float
    weighted_loss_bits: float
    actual_xi_ratio: float
    candidate_xi_ratio: float
    candidate_top1_share: float
    candidate_top5_share: float
    candidate_min_bits: float
    actual_local_min_bits: float
    scale_gap_bits: float
    haar_root: int
    dominant_correction_index: int
    dominant_rel_haar_root: int
    local_minima: int


@dataclass(frozen=True)
class CohortSummary:
    """Summary for one candidate-correction cohort."""

    label: str
    count: int
    scale_gap: tuple[float, float, float]
    floor: tuple[float, float, float]
    loss: tuple[float, float, float]
    actual_xi_ratio: tuple[float, float, float]
    candidate_top1: tuple[float, float, float]
    candidate_top5: tuple[float, float, float]
    dominant_rel_root: tuple[float, float, float]
    local_minima: tuple[float, float, float]


@dataclass(frozen=True)
class RowSummary:
    """Candidate correction distribution summary for one row."""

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


def local_minimum_values(values: tuple[int, ...], word: tuple[int, ...]) -> tuple[int, ...]:
    """Return trajectory values at local-minimum offsets."""
    return tuple(values[offset] for offset in local_minimum_offsets(word))


def summarize_cohort(
    label: str,
    records: tuple[CandidateCorrectionRecord, ...],
) -> CohortSummary:
    """Return compact quantile summary for one cohort."""
    return CohortSummary(
        label=label,
        count=len(records),
        scale_gap=triple(record.scale_gap_bits for record in records),
        floor=triple(record.floor_ratio for record in records),
        loss=triple(record.weighted_loss_bits for record in records),
        actual_xi_ratio=triple(record.actual_xi_ratio for record in records),
        candidate_top1=triple(record.candidate_top1_share for record in records),
        candidate_top5=triple(record.candidate_top5_share for record in records),
        dominant_rel_root=triple(float(record.dominant_rel_haar_root) for record in records),
        local_minima=triple(float(record.local_minima) for record in records),
    )


def top_fraction(
    records: tuple[CandidateCorrectionRecord, ...],
    fraction: float,
    *,
    key: str,
    reverse: bool,
) -> tuple[CandidateCorrectionRecord, ...]:
    """Return a top fraction by one record attribute."""
    if not records:
        return ()
    ordered = sorted(records, key=lambda record: getattr(record, key), reverse=reverse)
    return tuple(ordered[: max(1, round(len(ordered) * fraction))])


def build_summary(
    *,
    row: tuple[int, int],
    seen: int,
    eligible: int,
    records: tuple[CandidateCorrectionRecord, ...],
    floor_thresholds: tuple[float, ...],
    scale_gap_thresholds: tuple[float, ...],
    top_fractions: tuple[float, ...],
) -> RowSummary:
    """Build row summary with scale-gap and correction-concentration cohorts."""
    cohorts = [summarize_cohort("all", records)]
    for fraction in top_fractions:
        cohorts.append(
            summarize_cohort(
                f"smallest scale gap {fraction:g}",
                top_fraction(records, fraction, key="scale_gap_bits", reverse=False),
            )
        )
        cohorts.append(
            summarize_cohort(
                f"top candidate top1 {fraction:g}",
                top_fraction(records, fraction, key="candidate_top1_share", reverse=True),
            )
        )
        cohorts.append(
            summarize_cohort(
                f"top actual Xi/R {fraction:g}",
                top_fraction(records, fraction, key="actual_xi_ratio", reverse=True),
            )
        )
    for threshold in floor_thresholds:
        selected = tuple(record for record in records if record.floor_ratio >= threshold)
        cohorts.append(summarize_cohort(f"floor>={threshold:g}", selected))
        for gap in scale_gap_thresholds:
            cohorts.append(
                summarize_cohort(
                    f"floor>={threshold:g} & gap<={gap:g}",
                    tuple(record for record in selected if record.scale_gap_bits <= gap),
                )
            )
    for gap in scale_gap_thresholds:
        cohorts.append(
            summarize_cohort(
                f"gap<={gap:g}",
                tuple(record for record in records if record.scale_gap_bits <= gap),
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
) -> tuple[int, int, tuple[CandidateCorrectionRecord, ...]]:
    """Scan integer windows and score candidate correction distribution."""
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    stop_below = (1 << floor_bits) if floor_bits is not None else None
    length, _odd_steps = row
    target = torus_target(row)
    seen = 0
    eligible = 0
    records: list[CandidateCorrectionRecord] = []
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
                    profile = profile_word(
                        candidate.word,
                        ab_weight=ab_weight,
                        ab_prefixes=ab_prefixes,
                    )
                    candidate_min = candidate_cycle_min_bits(candidate.word)
                    actual_local_min = log2(min(local_values))
                    dominant_index = dominant_candidate_correction_index(candidate.word)
                    records.append(
                        CandidateCorrectionRecord(
                            row=row,
                            seed=seed,
                            left_index=left_index,
                            word_int=parity_vector_to_int(candidate.word),
                            floor_ratio=candidate.ab_floor_ratio,
                            weighted_loss_bits=profile.weighted_loss_bits,
                            actual_xi_ratio=xi / target if target else float("inf"),
                            candidate_xi_ratio=candidate_cycle_xi_ratio(candidate.word),
                            candidate_top1_share=candidate_cycle_correction_share(
                                candidate.word,
                                1,
                            ),
                            candidate_top5_share=candidate_cycle_correction_share(
                                candidate.word,
                                5,
                            ),
                            candidate_min_bits=candidate_min,
                            actual_local_min_bits=actual_local_min,
                            scale_gap_bits=actual_local_min - candidate_min,
                            haar_root=profile.minimum_root,
                            dominant_correction_index=dominant_index,
                            dominant_rel_haar_root=(dominant_index - profile.minimum_root)
                            % length,
                            local_minima=candidate.local_minima,
                        )
                    )
            print(f"PROGRESS row={row[0]},{row[1]} {seen}/{total_samples}", flush=True)
    return seen, eligible, tuple(records)


def format_triple(values: tuple[float, float, float]) -> str:
    """Return q50/q90/top display text."""
    return f"{values[0]:.4g}/{values[1]:.4g}/{values[2]:.4g}"


def print_report(
    summaries: tuple[RowSummary, ...],
    records_by_row: dict[tuple[int, int], tuple[CandidateCorrectionRecord, ...]],
    *,
    top_records: int,
) -> None:
    """Print markdown report."""
    print("# Candidate Correction Distribution Probe")
    print()
    print(
        "This report uses the identity `Xi_cycle(b)=R(n,u)` as a baseline and "
        "tests the non-tautological distribution of the forced candidate "
        "correction load."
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
            "| cohort | count | scale gap q50/q90/top | floor q50/q90/top | "
            "loss q50/q90/top | actual Xi/R q50/q90/top | candidate top1 q50/q90/top | "
            "candidate top5 q50/q90/top | dominant-root q50/q90/top | m q50/q90/top |"
        )
        print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
        for cohort in summary.cohorts:
            print(
                f"| {cohort.label} | {cohort.count} | "
                f"{format_triple(cohort.scale_gap)} | "
                f"{format_triple(cohort.floor)} | "
                f"{format_triple(cohort.loss)} | "
                f"{format_triple(cohort.actual_xi_ratio)} | "
                f"{format_triple(cohort.candidate_top1)} | "
                f"{format_triple(cohort.candidate_top5)} | "
                f"{format_triple(cohort.dominant_rel_root)} | "
                f"{format_triple(cohort.local_minima)} |"
            )
        print()
        print("### Smallest Scale-Gap Records")
        print()
        print(
            "| rank | seed | left | word int | gap bits | floor | loss | actual Xi/R | "
            "candidate Xi/R | top1 | top5 | cand min bits | actual min bits | "
            "haar root | dominant | dominant-root |"
        )
        print(
            "|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"
        )
        for rank, record in enumerate(
            sorted(
                records_by_row[summary.row],
                key=lambda item: (item.scale_gap_bits, -item.floor_ratio),
            )[:top_records],
            start=1,
        ):
            print(
                f"| {rank} | {record.seed} | {record.left_index} | "
                f"{record.word_int} | {record.scale_gap_bits:.3f} | "
                f"{record.floor_ratio:.4g} | "
                f"{record.weighted_loss_bits:.4g} | {record.actual_xi_ratio:.6g} | "
                f"{record.candidate_xi_ratio:.6g} | {record.candidate_top1_share:.3f} | "
                f"{record.candidate_top5_share:.3f} | {record.candidate_min_bits:.3f} | "
                f"{record.actual_local_min_bits:.3f} | {record.haar_root} | "
                f"{record.dominant_correction_index} | {record.dominant_rel_haar_root} |"
            )
        print()


def write_csv(path: Path, records: Iterable[CandidateCorrectionRecord]) -> None:
    """Write per-window candidate correction records as CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = tuple(CandidateCorrectionRecord.__dataclass_fields__)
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
    scale_gap_thresholds: tuple[float, ...],
    top_fractions: tuple[float, ...],
    output: Path | None,
    csv_output: Path | None,
    top_records: int,
) -> tuple[RowSummary, ...]:
    """Run the candidate correction distribution probe."""
    records_by_row = {}
    summaries = []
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
                scale_gap_thresholds=scale_gap_thresholds,
                top_fractions=top_fractions,
            )
        )
    result = tuple(summaries)
    if output is not None:
        output.parent.mkdir(parents=True, exist_ok=True)
        with output.open("w", encoding="utf-8") as handle, contextlib.redirect_stdout(handle):
            print_report(result, records_by_row, top_records=top_records)
    if csv_output is not None:
        write_csv(csv_output, (record for row in rows for record in records_by_row[row]))
    return result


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
    parser.add_argument("--scale-gap-threshold", type=float, action="append", default=None)
    parser.add_argument("--top-fraction", type=float, action="append", default=None)
    parser.add_argument("--seed", type=int, default=20260606)
    parser.add_argument("--top-records", type=int, default=12)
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
        scale_gap_thresholds=tuple(args.scale_gap_threshold or (8.0, 16.0, 24.0, 32.0)),
        top_fractions=tuple(args.top_fraction or (0.01, 0.05, 0.10)),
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
