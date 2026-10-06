"""Probe additive spread inside the local-minimum affine system."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from fractions import Fraction
from math import log2
from statistics import median
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_cycle_obstructions import primitive_period
from tools.probe_floor_cokernel import as_word, exact_necklaces, parse_row, sampled_fixed_row_words
from tools.probe_hercher_diffusion_filters import block_term_shares, effective_block_ratio
from tools.probe_hercher_local_affine import local_affine_system


@dataclass(frozen=True)
class HercherAffineRecord:
    """One primitive word scored in local-minimum affine coordinates."""

    word: tuple[int, ...]
    local_minima: int
    max_one_run: int
    max_zero_run: int
    expansion_blocks: int
    max_modulus_bits: int
    local_minimum_load: float
    local_profile_spread: float
    forcing_effective_ratio: float
    forcing_top_share: float
    additive_pressure: float
    fixed_point_bits: float
    integral: bool


@dataclass(frozen=True)
class CohortSummary:
    """Min/median/max summary for one cohort."""

    label: str
    count: int
    local_minima: str
    max_runs: str
    expansion_blocks: str
    modulus_bits: str
    local_load: str
    profile_spread: str
    forcing_effective_ratio: str
    forcing_top_share: str
    additive_pressure: str
    fixed_point_bits: str


def range_text(values: Iterable[float], *, digits: int = 3) -> str:
    """Return min/median/max text for values."""
    ordered = sorted(values)
    if not ordered:
        return "-"
    return f"{ordered[0]:.{digits}f}/{median(ordered):.{digits}f}/{ordered[-1]:.{digits}f}"


def quantile(values: Iterable[float], fraction: float) -> float:
    """Return a nearest-rank quantile."""
    if not 0 <= fraction <= 1:
        raise ValueError("fraction must be between 0 and 1")
    ordered = sorted(values)
    if not ordered:
        raise ValueError("cannot compute quantile of empty values")
    return ordered[round(fraction * (len(ordered) - 1))]


def log2_fraction(value: Fraction) -> float:
    """Return a stable approximate base-2 logarithm of a positive fraction."""
    if value <= 0:
        raise ValueError("value must be positive")
    return log2(value.numerator) - log2(value.denominator)


def local_minimum_values(word: tuple[int, ...]) -> tuple[Fraction, ...]:
    """Return rational local-minimum values from the block affine recurrence."""
    system = local_affine_system(word)
    values = [system.fixed_point]
    for transition in system.transitions[:-1]:
        values.append(
            Fraction(
                transition.coefficient * values[-1] + transition.offset,
                transition.denominator,
            )
        )
    return tuple(values)


def local_minimum_reciprocal_load(values: tuple[Fraction, ...]) -> float:
    """Return min(x_i) times the average reciprocal local-minimum load."""
    minimum = min(values)
    if minimum <= 0:
        return 0.0
    load = minimum * sum((Fraction(1, value) for value in values), start=Fraction(0))
    return float(load / len(values))


def local_profile_spread(values: tuple[Fraction, ...]) -> float:
    """Return max local minimum divided by min local minimum."""
    minimum = min(values)
    if minimum <= 0:
        return float("inf")
    return float(max(values) / minimum)


def additive_pressure(word: tuple[int, ...]) -> float:
    """Return block forcing normalized by the minimum local value.

    This stays in the local affine recurrence
    ``x_{i+1} = lambda_i x_i + c_i / d_i`` and measures how large the summed
    additive forcing is relative to the smallest local minimum.
    """
    system = local_affine_system(word)
    values = local_minimum_values(word)
    minimum = min(values)
    if minimum <= 0:
        return float("inf")
    forcing = sum(
        (transition.forcing for transition in system.transitions),
        start=Fraction(0),
    )
    return float(forcing / minimum)


def record_for_word(word: tuple[int, ...]) -> HercherAffineRecord:
    """Return a local-minimum affine pressure record."""
    system = local_affine_system(word)
    values = local_minimum_values(system.word)
    shares = block_term_shares(system.run_pairs)
    max_modulus = max(transition.denominator for transition in system.transitions)
    return HercherAffineRecord(
        word=system.word,
        local_minima=len(system.run_pairs),
        max_one_run=max(one_run for one_run, _zero_run in system.run_pairs),
        max_zero_run=max(zero_run for _one_run, zero_run in system.run_pairs),
        expansion_blocks=sum(
            transition.coefficient > transition.denominator for transition in system.transitions
        ),
        max_modulus_bits=max_modulus.bit_length() - 1,
        local_minimum_load=local_minimum_reciprocal_load(values),
        local_profile_spread=local_profile_spread(values),
        forcing_effective_ratio=effective_block_ratio(system.run_pairs),
        forcing_top_share=shares[0],
        additive_pressure=additive_pressure(system.word),
        fixed_point_bits=log2_fraction(system.fixed_point),
        integral=system.fixed_point.denominator == 1,
    )


def select_records(
    *,
    row: tuple[int, int],
    samples: int,
    seed: int,
    primitive_only: bool,
) -> tuple[str, tuple[HercherAffineRecord, ...]]:
    """Return local-affine records for a fixed row."""
    length, odd_steps = row
    if samples:
        rng = random.Random(seed)
        source = f"sampled {samples} seed={seed}"
        words = sampled_fixed_row_words(length, odd_steps, samples=samples, rng=rng)
    else:
        source = "exact necklaces"
        words = exact_necklaces(length, odd_steps, primitive_only=primitive_only)

    records = []
    seen = set()
    for word in words:
        if primitive_only and primitive_period(word) != len(word):
            continue
        record = record_for_word(word)
        if record.word in seen:
            continue
        seen.add(record.word)
        records.append(record)
    return source, tuple(records)


def summarize(label: str, records: tuple[HercherAffineRecord, ...]) -> CohortSummary:
    """Return min/median/max summary for a cohort."""
    return CohortSummary(
        label=label,
        count=len(records),
        local_minima=range_text((record.local_minima for record in records), digits=1),
        max_runs=range_text(
            (max(record.max_one_run, record.max_zero_run) for record in records),
            digits=1,
        ),
        expansion_blocks=range_text(
            (record.expansion_blocks for record in records),
            digits=1,
        ),
        modulus_bits=range_text((record.max_modulus_bits for record in records), digits=1),
        local_load=range_text((record.local_minimum_load for record in records)),
        profile_spread=range_text((record.local_profile_spread for record in records)),
        forcing_effective_ratio=range_text((record.forcing_effective_ratio for record in records)),
        forcing_top_share=range_text((record.forcing_top_share for record in records)),
        additive_pressure=range_text((record.additive_pressure for record in records)),
        fixed_point_bits=range_text((record.fixed_point_bits for record in records), digits=1),
    )


def pressure_cohorts(
    records: tuple[HercherAffineRecord, ...],
    *,
    diffuse_quantile: float,
    concentrated_quantile: float,
) -> tuple[tuple[str, tuple[HercherAffineRecord, ...]], dict[str, float]]:
    """Split records by additive forcing spread in local-affine coordinates."""
    eff_min = quantile(
        (record.forcing_effective_ratio for record in records),
        diffuse_quantile,
    )
    top_min = quantile(
        (record.forcing_top_share for record in records),
        concentrated_quantile,
    )
    diffuse = tuple(record for record in records if record.forcing_effective_ratio >= eff_min)
    concentrated = tuple(record for record in records if record.forcing_top_share >= top_min)
    high_m_min = quantile((record.local_minima for record in records), 0.75)
    high_m_diffuse = tuple(record for record in diffuse if record.local_minima >= high_m_min)
    high_m_concentrated = tuple(
        record for record in concentrated if record.local_minima >= high_m_min
    )
    return (
        (
            ("all primitive", records),
            (f"diffuse E/m >= q{diffuse_quantile:g}", diffuse),
            (f"concentrated top >= q{concentrated_quantile:g}", concentrated),
            ("high-m diffuse", high_m_diffuse),
            ("high-m concentrated", high_m_concentrated),
        ),
        {
            "eff_min": eff_min,
            "top_min": top_min,
            "high_m_min": high_m_min,
        },
    )


def print_report(
    *,
    row: tuple[int, int],
    source: str,
    cohorts: tuple[tuple[str, tuple[HercherAffineRecord, ...]], ...],
    thresholds: dict[str, float],
    top: int,
) -> None:
    """Print a markdown local-affine pressure report."""
    print(f"# Hercher Local-Affine Pressure Probe: row={row}")
    print()
    print(f"source={source}")
    print(
        "thresholds: "
        f"E/m>={thresholds['eff_min']:.3g}, "
        f"top_share>={thresholds['top_min']:.3g}, "
        f"high_m>={thresholds['high_m_min']:.3g}"
    )
    print()
    print("## Cohort Summary")
    print()
    print(
        "| cohort | count | m | max run | exp blocks | mod bits | local load | "
        "x spread | E/m | top share | add pressure | log2 x0 |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for label, records in cohorts:
        summary = summarize(label, records)
        print(
            f"| {summary.label} | {summary.count} | {summary.local_minima} | "
            f"{summary.max_runs} | {summary.expansion_blocks} | "
            f"{summary.modulus_bits} | {summary.local_load} | "
            f"{summary.profile_spread} | {summary.forcing_effective_ratio} | "
            f"{summary.forcing_top_share} | {summary.additive_pressure} | "
            f"{summary.fixed_point_bits} |"
        )

    for label, records in cohorts[1:]:
        if not records:
            continue
        print()
        print(f"## Lowest-Scale {label}")
        print()
        print("| rank | log2 x0 | local load | x spread | E/m | top share | m | max runs | word |")
        print("|---:|---:|---:|---:|---:|---:|---:|---|---|")
        for index, record in enumerate(
            sorted(records, key=lambda item: item.fixed_point_bits)[:top],
            start=1,
        ):
            print(
                f"| {index} | {record.fixed_point_bits:.1f} | "
                f"{record.local_minimum_load:.3f} | "
                f"{record.local_profile_spread:.3f} | "
                f"{record.forcing_effective_ratio:.3f} | "
                f"{record.forcing_top_share:.3f} | "
                f"{record.local_minima} | "
                f"{record.max_one_run}/{record.max_zero_run} | "
                f"`{as_word(record.word)}` |"
            )


def main() -> None:
    """Run the local-affine Hercher pressure probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, default=(65, 41))
    parser.add_argument("--samples", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=20260602)
    parser.add_argument("--top", type=int, default=6)
    parser.add_argument("--diffuse-quantile", type=float, default=0.75)
    parser.add_argument("--concentrated-quantile", type=float, default=0.75)
    parser.add_argument("--include-imprimitive", action="store_true")
    args = parser.parse_args()

    if args.samples < 0:
        raise SystemExit("--samples must be non-negative")
    if args.top <= 0:
        raise SystemExit("--top must be positive")

    source, records = select_records(
        row=args.row,
        samples=args.samples,
        seed=args.seed,
        primitive_only=not args.include_imprimitive,
    )
    if not records:
        raise SystemExit("no records selected")
    cohorts, thresholds = pressure_cohorts(
        records,
        diffuse_quantile=args.diffuse_quantile,
        concentrated_quantile=args.concentrated_quantile,
    )
    print_report(
        row=args.row,
        source=source,
        cohorts=cohorts,
        thresholds=thresholds,
        top=args.top,
    )


if __name__ == "__main__":
    main()
