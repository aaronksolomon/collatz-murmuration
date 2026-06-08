"""Probe symbolic fixed-row structure forced by high AB floor."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.correction_budget import (
    candidate_cycle_correction_share,
    dominant_candidate_correction_index,
    low_candidate_coordinate_count,
)
from collatz.cycles import boundary_run_pairs, uniform_ab_parity_vector
from tools.probe_weighted_recovery_profiles import ab_profile_context, profile_word
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class SymbolicFloorRecord:
    """One symbolic fixed-row word scored by floor and placement metrics."""

    floor_ratio: float
    local_minima: int
    weighted_loss_bits: float
    deficit_area: float
    share32: float
    candidate_top1_share: float
    candidate_top5_share: float
    dominant_rel_haar_root: int
    low_count_1_1: int
    low_count_1_5: int
    low_count_2: int
    max_one_run: int
    max_zero_run: int


@dataclass(frozen=True)
class CohortSummary:
    """Summary of one floor-threshold cohort."""

    label: str
    count: int
    floor: tuple[float, float, float]
    local_minima: tuple[float, float, float]
    loss: tuple[float, float, float]
    deficit_area: tuple[float, float, float]
    share32: tuple[float, float, float]
    candidate_top1: tuple[float, float, float]
    candidate_top5: tuple[float, float, float]
    dominant_rel_root: tuple[float, float, float]
    low_count_1_1: tuple[float, float, float]
    low_count_1_5: tuple[float, float, float]
    low_count_2: tuple[float, float, float]
    max_one_run: tuple[float, float, float]
    max_zero_run: tuple[float, float, float]


def random_fixed_row_word(row: tuple[int, int], rng: random.Random) -> tuple[int, ...]:
    """Return a uniformly sampled fixed-row binary word."""
    length, odd_steps = row
    one_positions = set(rng.sample(range(length), odd_steps))
    return tuple(1 if index in one_positions else 0 for index in range(length))


def score_word(
    word: tuple[int, ...],
    *,
    ab_weight: float,
    ab_prefixes: tuple[float, ...],
) -> SymbolicFloorRecord:
    """Return symbolic floor and placement metrics for one word."""
    profile = profile_word(word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)
    run_pairs = boundary_run_pairs(word)
    return SymbolicFloorRecord(
        floor_ratio=minimum_reciprocal_prefix_weight(word) / ab_weight,
        local_minima=len(run_pairs),
        weighted_loss_bits=profile.weighted_loss_bits,
        deficit_area=profile.ab_deficit_area,
        share32=profile.early_share_32,
        candidate_top1_share=candidate_cycle_correction_share(word, 1),
        candidate_top5_share=candidate_cycle_correction_share(word, 5),
        dominant_rel_haar_root=(
            dominant_candidate_correction_index(word) - profile.minimum_root
        )
        % len(word),
        low_count_1_1=low_candidate_coordinate_count(word, 1.1),
        low_count_1_5=low_candidate_coordinate_count(word, 1.5),
        low_count_2=low_candidate_coordinate_count(word, 2.0),
        max_one_run=profile.max_one_run,
        max_zero_run=profile.max_zero_run,
    )


def quantile(values: list[float], fraction: float) -> float:
    """Return nearest-rank quantile."""
    if not values:
        raise ValueError("values must not be empty")
    ordered = sorted(values)
    index = round(fraction * (len(ordered) - 1))
    return ordered[index]


def triples(values: list[float]) -> tuple[float, float, float]:
    """Return q50/q90/top triple."""
    return quantile(values, 0.5), quantile(values, 0.9), quantile(values, 1.0)


def summarize(label: str, records: tuple[SymbolicFloorRecord, ...]) -> CohortSummary:
    """Return one cohort summary."""
    if not records:
        return CohortSummary(
            label=label,
            count=0,
            floor=(0.0, 0.0, 0.0),
            local_minima=(0.0, 0.0, 0.0),
            loss=(0.0, 0.0, 0.0),
            deficit_area=(0.0, 0.0, 0.0),
            share32=(0.0, 0.0, 0.0),
            candidate_top1=(0.0, 0.0, 0.0),
            candidate_top5=(0.0, 0.0, 0.0),
            dominant_rel_root=(0.0, 0.0, 0.0),
            low_count_1_1=(0.0, 0.0, 0.0),
            low_count_1_5=(0.0, 0.0, 0.0),
            low_count_2=(0.0, 0.0, 0.0),
            max_one_run=(0.0, 0.0, 0.0),
            max_zero_run=(0.0, 0.0, 0.0),
        )
    return CohortSummary(
        label=label,
        count=len(records),
        floor=triples([record.floor_ratio for record in records]),
        local_minima=triples([float(record.local_minima) for record in records]),
        loss=triples([record.weighted_loss_bits for record in records]),
        deficit_area=triples([record.deficit_area for record in records]),
        share32=triples([record.share32 for record in records]),
        candidate_top1=triples([record.candidate_top1_share for record in records]),
        candidate_top5=triples([record.candidate_top5_share for record in records]),
        dominant_rel_root=triples([float(record.dominant_rel_haar_root) for record in records]),
        low_count_1_1=triples([float(record.low_count_1_1) for record in records]),
        low_count_1_5=triples([float(record.low_count_1_5) for record in records]),
        low_count_2=triples([float(record.low_count_2) for record in records]),
        max_one_run=triples([float(record.max_one_run) for record in records]),
        max_zero_run=triples([float(record.max_zero_run) for record in records]),
    )


def threshold_summaries(
    records: tuple[SymbolicFloorRecord, ...],
    *,
    thresholds: tuple[float, ...],
    max_losses: tuple[float, ...] = (),
    max_deficits: tuple[float, ...] = (),
    max_share32s: tuple[float, ...] = (),
) -> tuple[CohortSummary, ...]:
    """Summarize all records and floor/placement threshold cohorts."""
    summaries = [summarize("all", records)]
    for threshold in thresholds:
        selected = tuple(record for record in records if record.floor_ratio >= threshold)
        summaries.append(summarize(f"floor>={threshold:g}", selected))
    for threshold in max_losses:
        selected = tuple(
            record for record in records if record.weighted_loss_bits <= threshold
        )
        summaries.append(summarize(f"loss<={threshold:g}", selected))
    for threshold in max_deficits:
        selected = tuple(record for record in records if record.deficit_area <= threshold)
        summaries.append(summarize(f"deficit<={threshold:g}", selected))
    for threshold in max_share32s:
        selected = tuple(record for record in records if record.share32 <= threshold)
        summaries.append(summarize(f"share32<={threshold:g}", selected))
    return tuple(summaries)


def format_triple(values: tuple[float, float, float], *, digits: int = 3) -> str:
    """Return q50/q90/top display text."""
    return f"{values[0]:.{digits}f}/{values[1]:.{digits}f}/{values[2]:.{digits}f}"


def print_report(row: tuple[int, int], summaries: tuple[CohortSummary, ...]) -> None:
    """Print markdown cohort report."""
    length, odd_steps = row
    ab_m = length - odd_steps
    print("# Symbolic Floor Structure")
    print()
    print(f"row: ({length},{odd_steps})")
    print(f"AB local minima: {ab_m}")
    print()
    print(
        "| cohort | count | floor q50/q90/top | m q50/q90/top | m/AB top | "
        "loss q50/q90/top | deficit q50/q90/top | share32 q50/q90/top | "
        "cand top1 q50/q90/top | cand top5 q50/q90/top | dominant-root q50/q90/top | "
        "N1.1 | N1.5 | N2 | max 1-run | max 0-run |"
    )
    print(
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"
    )
    for summary in summaries:
        m_top_ratio = summary.local_minima[2] / ab_m if ab_m else 0.0
        print(
            f"| {summary.label} | {summary.count} | "
            f"{format_triple(summary.floor)} | "
            f"{format_triple(summary.local_minima, digits=1)} | "
            f"{m_top_ratio:.3f} | "
            f"{format_triple(summary.loss)} | "
            f"{format_triple(summary.deficit_area)} | "
            f"{format_triple(summary.share32)} | "
            f"{format_triple(summary.candidate_top1)} | "
            f"{format_triple(summary.candidate_top5)} | "
            f"{format_triple(summary.dominant_rel_root, digits=1)} | "
            f"{format_triple(summary.low_count_1_1, digits=1)} | "
            f"{format_triple(summary.low_count_1_5, digits=1)} | "
            f"{format_triple(summary.low_count_2, digits=1)} | "
            f"{format_triple(summary.max_one_run, digits=1)} | "
            f"{format_triple(summary.max_zero_run, digits=1)} |"
        )


def run_probe(
    *,
    row: tuple[int, int],
    samples: int,
    thresholds: tuple[float, ...],
    max_losses: tuple[float, ...] = (),
    max_deficits: tuple[float, ...] = (),
    max_share32s: tuple[float, ...] = (),
    rng: random.Random,
) -> tuple[CohortSummary, ...]:
    """Run a symbolic fixed-row floor-structure probe."""
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    records = tuple(
        score_word(
            random_fixed_row_word(row, rng),
            ab_weight=ab_weight,
            ab_prefixes=ab_prefixes,
        )
        for _ in range(samples)
    )
    ab_record = score_word(ab_word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)
    return (
        summarize("AB", (ab_record,)),
        *threshold_summaries(
            records,
            thresholds=thresholds,
            max_losses=max_losses,
            max_deficits=max_deficits,
            max_share32s=max_share32s,
        ),
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, default=(317, 200))
    parser.add_argument("--samples", type=int, default=20_000)
    parser.add_argument("--threshold", type=float, action="append", default=None)
    parser.add_argument("--max-loss", type=float, action="append", default=None)
    parser.add_argument("--max-deficit", type=float, action="append", default=None)
    parser.add_argument("--max-share32", type=float, action="append", default=None)
    parser.add_argument("--seed", type=int, default=20260604)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.samples <= 0:
        raise SystemExit("--samples must be positive")
    summaries = run_probe(
        row=args.row,
        samples=args.samples,
        thresholds=tuple(args.threshold or [0.15, 0.25, 0.40]),
        max_losses=tuple(args.max_loss or []),
        max_deficits=tuple(args.max_deficit or []),
        max_share32s=tuple(args.max_share32 or []),
        rng=random.Random(args.seed),
    )
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        import contextlib

        with args.output.open("w", encoding="utf-8") as handle, contextlib.redirect_stdout(handle):
            print_report(args.row, summaries)
    else:
        print_report(args.row, summaries)


if __name__ == "__main__":
    main()
