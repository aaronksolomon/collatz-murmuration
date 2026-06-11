"""Probe symbolic scale/cap frontiers for high-floor fixed-row words."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
import random
from dataclasses import dataclass
from math import log, log1p, log2
from pathlib import Path
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.correction_budget import (
    candidate_cycle_numerators,
    one_runs_from_word,
    row_min_odd_cap,
    run_profile_max_fraction,
    run_profile_minimum_cap,
)
from collatz.cycles import cycle_denominator, parity_vector_to_int, uniform_ab_parity_vector
from tools.probe_symbolic_floor_structure import random_fixed_row_word
from tools.probe_weighted_recovery_profiles import ab_profile_context, profile_word
from tools.survey_integer_near_cycles import parse_row

_LOG_2 = log(2.0)
_LOG2_THREE = log2(3.0)


@dataclass(frozen=True)
class ScaleCapRecord:
    """One symbolic word scored by floor, candidate scale, and cap slack."""

    word_int: int
    floor_ratio: float
    weighted_loss_bits: float
    candidate_min_bits: float
    row_slack_bits: float
    profile_cap_bits: float
    profile_slack_bits: float
    candidate_top1_share: float
    candidate_top5_share: float
    candidate_top13_share: float
    low_count_1_1: int
    low_count_1_5: int
    low_count_2: int
    profile_bound_by_gap: tuple[float, ...]
    local_minima: int
    max_one_run: int
    max_zero_run: int


@dataclass(frozen=True)
class CohortSummary:
    """Compact quantile summary for one symbolic scale/cap cohort."""

    label: str
    count: int
    floor: tuple[float, float, float]
    loss: tuple[float, float, float]
    candidate_min: tuple[float, float, float]
    row_slack: tuple[float, float, float]
    profile_slack: tuple[float, float, float]
    top1: tuple[float, float, float]
    top5: tuple[float, float, float]
    low_count_2: tuple[float, float, float]
    gap_bounds: tuple[tuple[float, float, float], ...]
    local_minima: tuple[float, float, float]
    max_one_run: tuple[float, float, float]


@dataclass(frozen=True)
class RowSummary:
    """Summary of one fixed row."""

    row: tuple[int, int]
    samples: int
    row_cap_bits: float
    gap_bits: tuple[float, ...]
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


def correction_distribution_metrics(
    word: tuple[int, ...],
) -> tuple[float, float, float, float, int, int, int]:
    """Return candidate min bits, Lorenz shares, and low-coordinate counts."""
    denominator = cycle_denominator(word)
    rhos = candidate_cycle_numerators(word)
    log_denominator = log2(denominator)
    candidate_min_bits = min(log2(rho) - log_denominator for rho in rhos)
    minimum = min(rhos)
    low_count_1_1 = sum(10 * rho <= 11 * minimum for rho in rhos)
    low_count_1_5 = sum(2 * rho <= 3 * minimum for rho in rhos)
    low_count_2 = sum(rho <= 2 * minimum for rho in rhos)
    corrections = tuple(
        _log2_one_plus_pow2(log_denominator - _LOG2_THREE - log2(rho))
        for bit, rho in zip(word, rhos, strict=True)
        if bit == 1
    )
    total = sum(corrections)
    shares = tuple(correction / total for correction in sorted(corrections, reverse=True))
    return (
        candidate_min_bits,
        shares[0] if shares else 0.0,
        sum(shares[:5]),
        sum(shares[:13]),
        low_count_1_1,
        low_count_1_5,
        low_count_2,
    )


def _log2_one_plus_pow2(exponent: float) -> float:
    """Return log2(1 + 2**exponent) without large-int float conversion."""
    if exponent < -54.0:
        return 2.0**exponent / _LOG_2
    if exponent > 54.0:
        return exponent + log1p(2.0 ** (-exponent)) / _LOG_2
    return log1p(2.0**exponent) / _LOG_2


def score_word(
    word: tuple[int, ...],
    *,
    row: tuple[int, int],
    ab_weight: float,
    ab_prefixes: tuple[float, ...],
    row_cap_bits: float,
    gap_bits: tuple[float, ...],
    profile_cap_cache: dict[tuple[int, ...], float],
) -> ScaleCapRecord:
    """Score one symbolic word for the coupled scale/cap frontier."""
    length, odd_steps = row
    profile = profile_word(word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)
    floor_ratio = 2.0 ** (-profile.weighted_loss_bits)
    one_runs = one_runs_from_word(word)
    profile_cap_bits = profile_cap_cache.get(one_runs)
    if profile_cap_bits is None:
        profile_cap = run_profile_minimum_cap(length, odd_steps, one_runs)
        profile_cap_bits = log2(profile_cap) if profile_cap > 0 else float("-inf")
        profile_cap_cache[one_runs] = profile_cap_bits
    (
        candidate_min_bits,
        top1,
        top5,
        top13,
        low_count_1_1,
        low_count_1_5,
        low_count_2,
    ) = correction_distribution_metrics(word)
    profile_bounds = tuple(
        run_profile_max_fraction(
            length,
            odd_steps,
            one_runs,
            2.0 ** (candidate_min_bits + gap),
        )
        for gap in gap_bits
    )
    return ScaleCapRecord(
        word_int=parity_vector_to_int(word),
        floor_ratio=floor_ratio,
        weighted_loss_bits=profile.weighted_loss_bits,
        candidate_min_bits=candidate_min_bits,
        row_slack_bits=row_cap_bits - candidate_min_bits,
        profile_cap_bits=profile_cap_bits,
        profile_slack_bits=profile_cap_bits - candidate_min_bits,
        candidate_top1_share=top1,
        candidate_top5_share=top5,
        candidate_top13_share=top13,
        low_count_1_1=low_count_1_1,
        low_count_1_5=low_count_1_5,
        low_count_2=low_count_2,
        profile_bound_by_gap=profile_bounds,
        local_minima=len(one_runs),
        max_one_run=profile.max_one_run,
        max_zero_run=profile.max_zero_run,
    )


def summarize(
    label: str,
    records: tuple[ScaleCapRecord, ...],
    *,
    gap_bits: tuple[float, ...],
) -> CohortSummary:
    """Return one cohort summary."""
    return CohortSummary(
        label=label,
        count=len(records),
        floor=triple(record.floor_ratio for record in records),
        loss=triple(record.weighted_loss_bits for record in records),
        candidate_min=triple(record.candidate_min_bits for record in records),
        row_slack=triple(record.row_slack_bits for record in records),
        profile_slack=triple(record.profile_slack_bits for record in records),
        top1=triple(record.candidate_top1_share for record in records),
        top5=triple(record.candidate_top5_share for record in records),
        low_count_2=triple(float(record.low_count_2) for record in records),
        gap_bounds=tuple(
            triple(record.profile_bound_by_gap[index] for record in records)
            for index, _gap in enumerate(gap_bits)
        ),
        local_minima=triple(float(record.local_minima) for record in records),
        max_one_run=triple(float(record.max_one_run) for record in records),
    )


def build_summary(
    *,
    row: tuple[int, int],
    samples: int,
    row_cap_bits: float,
    records: tuple[ScaleCapRecord, ...],
    floor_thresholds: tuple[float, ...],
    max_losses: tuple[float, ...],
    gap_bits: tuple[float, ...],
) -> RowSummary:
    """Build a row summary with floor/loss intersection cohorts."""
    cohorts = [summarize("all", records, gap_bits=gap_bits)]
    for threshold in floor_thresholds:
        selected = tuple(record for record in records if record.floor_ratio >= threshold)
        cohorts.append(summarize(f"floor>={threshold:g}", selected, gap_bits=gap_bits))
    for max_loss in max_losses:
        selected = tuple(record for record in records if record.weighted_loss_bits <= max_loss)
        cohorts.append(summarize(f"loss<={max_loss:g}", selected, gap_bits=gap_bits))
    for threshold in floor_thresholds:
        for max_loss in max_losses:
            selected = tuple(
                record
                for record in records
                if record.floor_ratio >= threshold
                and record.weighted_loss_bits <= max_loss
            )
            cohorts.append(
                summarize(
                    f"floor>={threshold:g} & loss<={max_loss:g}",
                    selected,
                    gap_bits=gap_bits,
                )
            )
    return RowSummary(
        row=row,
        samples=samples,
        row_cap_bits=row_cap_bits,
        gap_bits=gap_bits,
        cohorts=tuple(cohorts),
    )


def format_triple(values: tuple[float, float, float]) -> str:
    """Return q50/q90/top display text."""
    return f"{values[0]:.4g}/{values[1]:.4g}/{values[2]:.4g}"


def top_records(
    records: tuple[ScaleCapRecord, ...],
    *,
    count: int,
) -> tuple[ScaleCapRecord, ...]:
    """Return records with largest profile slack, then floor."""
    return tuple(
        sorted(
            records,
            key=lambda record: (
                record.profile_slack_bits,
                record.floor_ratio,
                -record.candidate_top1_share,
            ),
            reverse=True,
        )[:count]
    )


def print_report(
    summary: RowSummary,
    records: tuple[ScaleCapRecord, ...],
    *,
    top_count: int,
) -> None:
    """Print one markdown report."""
    print("# Symbolic Scale/Cap Frontier")
    print()
    print(f"row: ({summary.row[0]},{summary.row[1]})")
    print(f"samples: {summary.samples}")
    print(f"row cap bits for Xi=R: {summary.row_cap_bits:.6g}")
    print(f"imposed scale gaps: {', '.join(f'{gap:g}' for gap in summary.gap_bits)}")
    print()
    gap_columns = " | ".join(
        f"profile Xi/R cap @ +{gap:g}b q50/q90/top" for gap in summary.gap_bits
    )
    print(
        "| cohort | count | floor q50/q90/top | loss q50/q90/top | "
        "cand min bits q50/q90/top | row slack bits q50/q90/top | "
        "profile slack bits q50/q90/top | top1 q50/q90/top | top5 q50/q90/top | "
        f"N2 q50/q90/top | {gap_columns} | m q50/q90/top | max 1-run q50/q90/top |"
    )
    print(
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"
        + "---:|" * len(summary.gap_bits)
        + "---:|---:|"
    )
    for cohort in summary.cohorts:
        gap_text = " | ".join(format_triple(values) for values in cohort.gap_bounds)
        print(
            f"| {cohort.label} | {cohort.count} | "
            f"{format_triple(cohort.floor)} | "
            f"{format_triple(cohort.loss)} | "
            f"{format_triple(cohort.candidate_min)} | "
            f"{format_triple(cohort.row_slack)} | "
            f"{format_triple(cohort.profile_slack)} | "
            f"{format_triple(cohort.top1)} | "
            f"{format_triple(cohort.top5)} | "
            f"{format_triple(cohort.low_count_2)} | "
            f"{gap_text} | "
            f"{format_triple(cohort.local_minima)} | "
            f"{format_triple(cohort.max_one_run)} |"
        )
    print()
    print("## Top Profile-Slack Records")
    print()
    print(
        "| rank | word int | floor | loss | cand min bits | profile cap bits | "
        "profile slack bits | top1 | top5 | N2 | m | max 1-run |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for rank, record in enumerate(top_records(records, count=top_count), start=1):
        print(
            f"| {rank} | {record.word_int} | {record.floor_ratio:.4g} | "
            f"{record.weighted_loss_bits:.4g} | {record.candidate_min_bits:.4g} | "
            f"{record.profile_cap_bits:.4g} | {record.profile_slack_bits:.4g} | "
            f"{record.candidate_top1_share:.4g} | {record.candidate_top5_share:.4g} | "
            f"{record.low_count_2} | {record.local_minima} | {record.max_one_run} |"
        )


def run_probe(
    *,
    row: tuple[int, int],
    samples: int,
    floor_thresholds: tuple[float, ...],
    max_losses: tuple[float, ...],
    gap_bits: tuple[float, ...],
    seed: int,
    output: Path | None,
    top_count: int,
    progress_every: int,
) -> RowSummary:
    """Run the symbolic scale/cap frontier probe."""
    rng = random.Random(seed)
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    row_cap_bits = log2(row_min_odd_cap(*row))
    profile_cap_cache: dict[tuple[int, ...], float] = {}
    records = []
    for index in range(samples):
        records.append(
            score_word(
                random_fixed_row_word(row, rng),
                row=row,
                ab_weight=ab_weight,
                ab_prefixes=ab_prefixes,
                row_cap_bits=row_cap_bits,
                gap_bits=gap_bits,
                profile_cap_cache=profile_cap_cache,
            )
        )
        if progress_every > 0 and (index + 1) % progress_every == 0:
            print(
                f"PROGRESS row={row[0]},{row[1]} {index + 1}/{samples} "
                f"profiles={len(profile_cap_cache)}",
                flush=True,
            )
    record_tuple = tuple(records)
    summary = build_summary(
        row=row,
        samples=samples,
        row_cap_bits=row_cap_bits,
        records=record_tuple,
        floor_thresholds=floor_thresholds,
        max_losses=max_losses,
        gap_bits=gap_bits,
    )
    if output is not None:
        output.parent.mkdir(parents=True, exist_ok=True)
        with output.open("w", encoding="utf-8") as handle, contextlib.redirect_stdout(handle):
            print_report(summary, record_tuple, top_count=top_count)
    else:
        print_report(summary, record_tuple, top_count=top_count)
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, required=True)
    parser.add_argument("--samples", type=int, default=20_000)
    parser.add_argument("--threshold", type=float, action="append", default=None)
    parser.add_argument("--max-loss", type=float, action="append", default=None)
    parser.add_argument("--gap-bit", type=float, action="append", default=None)
    parser.add_argument("--seed", type=int, default=20260607)
    parser.add_argument("--top-count", type=int, default=10)
    parser.add_argument("--progress-every", type=int, default=1000)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.samples <= 0:
        raise SystemExit("--samples must be positive")
    if args.top_count <= 0:
        raise SystemExit("--top-count must be positive")
    if args.progress_every < 0:
        raise SystemExit("--progress-every must be non-negative")
    run_probe(
        row=args.row,
        samples=args.samples,
        floor_thresholds=tuple(args.threshold or (0.10, 0.15, 0.20, 0.25)),
        max_losses=tuple(args.max_loss or (2.0, 2.5)),
        gap_bits=tuple(args.gap_bit or (0.0, 4.0, 8.0, 12.0)),
        seed=args.seed,
        output=args.output,
        top_count=args.top_count,
        progress_every=args.progress_every,
    )
    if args.output is not None:
        print(f"wrote report: {args.output}")


if __name__ == "__main__":
    main()
