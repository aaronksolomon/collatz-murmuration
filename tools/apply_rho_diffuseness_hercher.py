"""Apply high-rho effective diffuseness to Hercher-facing block metrics."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from math import log2
from statistics import median
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.cycles import cycle_denominator, min_rho, uniform_ab_parity_vector
from tools.probe_floor_cokernel import parse_row, sampled_fixed_row_words
from tools.profile_run_block_bridge import BlockBridgeRecord, block_bridge_record
from tools.search_rho_filter_counterexamples import (
    beam_search,
    build_initial_candidates,
)


@dataclass(frozen=True)
class CohortSummary:
    """Summary of one cohort in the Hercher application panel."""

    label: str
    count: int
    rho_ratio: str
    eff_ratio: str
    load: str
    residual_bits: str
    floor_ratio: str
    missing_bits: str
    local_minima: str
    top_share: str


def range_text(values: Iterable[float], *, digits: int = 3) -> str:
    """Return min/median/max text."""
    ordered = sorted(values)
    if not ordered:
        return "-"
    return f"{ordered[0]:.{digits}f}/{median(ordered):.{digits}f}/{ordered[-1]:.{digits}f}"


def effective_ratio(record: BlockBridgeRecord) -> float:
    """Return normalized inverse-Simpson effective block term count."""
    total = sum(record.offset_terms)
    if total <= 0:
        return 0.0
    shares = [term / total for term in record.offset_terms]
    effective = 1 / sum(share * share for share in shares)
    return effective / record.local_minima


def missing_bits(record: BlockBridgeRecord) -> float:
    """Return log2 of missing denominator after gcd absorption."""
    missing = record.missing_denominator
    return log2(missing) if missing > 0 else float("-inf")


def summarize(label: str, records: list[BlockBridgeRecord]) -> CohortSummary:
    """Summarize one record cohort."""
    return CohortSummary(
        label=label,
        count=len(records),
        rho_ratio=range_text((record.min_rho_ratio for record in records)),
        eff_ratio=range_text((effective_ratio(record) for record in records)),
        load=range_text((record.reciprocal_load for record in records)),
        residual_bits=range_text((record.residual_density_bits for record in records)),
        floor_ratio=range_text((record.floor_ratio for record in records)),
        missing_bits=range_text((missing_bits(record) for record in records), digits=2),
        local_minima=range_text((float(record.local_minima) for record in records), digits=1),
        top_share=range_text((record.largest_block_term_share for record in records)),
    )


def print_summaries(row: tuple[int, int], summaries: list[CohortSummary]) -> None:
    """Print cohort table."""
    print(f"# Rho Diffuseness Hercher Application: row={row}")
    print()
    print(
        "| cohort | count | R | E/m | load | residual bits | floor | "
        "missing bits | m | top share |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for summary in summaries:
        print(
            f"| {summary.label} | {summary.count} | {summary.rho_ratio} | "
            f"{summary.eff_ratio} | {summary.load} | {summary.residual_bits} | "
            f"{summary.floor_ratio} | {summary.missing_bits} | "
            f"{summary.local_minima} | {summary.top_share} |"
        )


def records_for_words(
    words: Iterable[tuple[int, ...]],
    *,
    denominator: int,
    ab_weight: float,
    ab_min_rho: int,
    cylinder_radius: int,
) -> list[BlockBridgeRecord]:
    """Return block bridge records for words."""
    seen = set()
    records = []
    for word in words:
        if word in seen:
            continue
        seen.add(word)
        records.append(
            block_bridge_record(
                word,
                denominator=denominator,
                ab_weight=ab_weight,
                ab_min_rho=ab_min_rho,
                cylinder_radius=cylinder_radius,
            )
        )
    return records


def main() -> None:
    """Run Hercher application panel."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, default=(120, 76))
    parser.add_argument("--threshold", type=float, default=0.9)
    parser.add_argument("--eff-threshold", type=float, default=0.8)
    parser.add_argument("--samples", type=int, default=2500)
    parser.add_argument("--seed", type=int, default=20260601)
    parser.add_argument("--ab-shell-radius", type=int, default=6)
    parser.add_argument("--beam-rounds", type=int, default=4)
    parser.add_argument("--beam-width", type=int, default=80)
    parser.add_argument("--beam-children", type=int, default=8)
    parser.add_argument("--beam-swaps", type=int, default=1)
    parser.add_argument("--cylinder-radius", type=int, default=3)
    args = parser.parse_args()

    rng = random.Random(args.seed)
    length, odd_steps = args.row
    denominator = cycle_denominator((1,) * odd_steps + (0,) * (length - odd_steps))
    if denominator <= 0:
        raise SystemExit("row must have positive cycle denominator")
    ab_word = uniform_ab_parity_vector(length, odd_steps)
    ab_weight = minimum_reciprocal_prefix_weight(ab_word)
    ab_min_rho = min_rho(ab_word)

    sampled_words = sampled_fixed_row_words(
        length,
        odd_steps,
        samples=args.samples,
        rng=rng,
    )
    sample_records = records_for_words(
        sampled_words,
        denominator=denominator,
        ab_weight=ab_weight,
        ab_min_rho=ab_min_rho,
        cylinder_radius=args.cylinder_radius,
    )

    seeds = build_initial_candidates(
        args.row,
        ab_min_rho=ab_min_rho,
        ab_shell_radius=args.ab_shell_radius,
        random_samples=args.samples,
        rng=rng,
    )
    adversarial = beam_search(
        seeds,
        ab_min_rho=ab_min_rho,
        threshold=args.threshold,
        objective="min-eff",
        rounds=args.beam_rounds,
        width=args.beam_width,
        children=args.beam_children,
        swaps=args.beam_swaps,
        rng=rng,
    )
    adversarial_records = records_for_words(
        (candidate.word for candidate in adversarial),
        denominator=denominator,
        ab_weight=ab_weight,
        ab_min_rho=ab_min_rho,
        cylinder_radius=args.cylinder_radius,
    )

    sample_high = [
        record for record in sample_records if record.min_rho_ratio >= args.threshold
    ]
    sample_diffuse = [
        record for record in sample_high if effective_ratio(record) >= args.eff_threshold
    ]
    adversarial_high = [
        record
        for record in adversarial_records
        if record.min_rho_ratio >= args.threshold
    ]
    adversarial_worst = sorted(adversarial_high, key=effective_ratio)[:20]

    summaries = [summarize("random sample", sample_records)]
    if sample_high:
        summaries.append(summarize(f"random R>={args.threshold:g}", sample_high))
    if sample_diffuse:
        summaries.append(
            summarize(
                f"random R>={args.threshold:g}, E/m>={args.eff_threshold:g}",
                sample_diffuse,
            )
        )
    if adversarial_high:
        summaries.append(summarize("beam min-eff high-R", adversarial_high))
    if adversarial_worst:
        summaries.append(summarize("beam worst 20 E/m", adversarial_worst))
    print_summaries(args.row, summaries)


if __name__ == "__main__":
    main()
