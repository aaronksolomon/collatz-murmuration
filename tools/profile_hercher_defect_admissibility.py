"""Profile Hercher-style block defect against quotient admissibility fields."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from fractions import Fraction
from math import gcd, isnan, log2
from statistics import median
from time import perf_counter
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.cycles import boundary_run_pairs, cycle_denominator, uniform_ab_parity_vector
from collatz.hercher_analysis import (
    odd_reciprocal_sum,
    parity_from_run_pairs,
    run_pair_cycle_affine,
    run_pair_offset_terms,
    validate_run_pair_affine_bridge,
)
from tools.probe_cycle_obstructions import factor_string, primitive_period
from tools.probe_floor_cokernel import (
    as_word,
    exact_necklaces,
    parse_row,
    sampled_fixed_row_words,
)
from tools.profile_parity_cylinders import profile_cylinder


@dataclass(frozen=True)
class HercherDefectRecord:
    """One word in Hercher run-block coordinates plus quotient diagnostics."""

    word: tuple[int, ...]
    run_pairs: tuple[tuple[int, int], ...]
    local_minima: int
    defect: int
    max_one_run: int
    max_zero_run: int
    block_log_drift_range: float
    reciprocal_load_bits: float
    denominator: int
    rho: int
    absorbed_gcd: int
    floor_ratio: float
    largest_block_term_share: float
    residual_density_bits: float
    cylinder_start_bits: int
    bridge_ok: bool

    @property
    def absorbed_bits(self) -> float:
        """Return base-2 size of the absorbed denominator factor."""
        return log2(self.absorbed_gcd)

    @property
    def missing_denominator(self) -> int:
        """Return denominator left after rooted numerator absorption."""
        return self.denominator // self.absorbed_gcd

    @property
    def missing_bits(self) -> float:
        """Return approximate base-2 size of the missing denominator."""
        return log2(self.missing_denominator)


@dataclass(frozen=True)
class DefectBucketSummary:
    """Summary of one fixed-defect bucket."""

    defect: int
    count: int
    local_minima: int
    max_floor: float
    max_absorbed_bits: float
    best_gcd: int
    best_missing_bits: float
    best_residual_bits: float
    residual_range: tuple[float, float, float]
    drift_range: tuple[float, float, float]
    max_runs: tuple[int, int]
    best_absorption_word: tuple[int, ...]
    best_residual_word: tuple[int, ...]
    same_best_word: bool


def log2_fraction(value: Fraction) -> float:
    """Return an approximate base-2 logarithm of an absolute rational value."""
    if value < 0:
        value = -value
    if value == 0:
        return float("-inf")
    return log2(value.numerator) - log2(value.denominator)


def range_summary(values: Iterable[float]) -> tuple[float, float, float]:
    """Return min/median/max for a non-empty numeric iterable."""
    ordered = sorted(values)
    if not ordered:
        raise ValueError("cannot summarize an empty collection")
    return ordered[0], float(median(ordered)), ordered[-1]


def block_log_drift_range(run_pairs: tuple[tuple[int, int], ...]) -> float:
    """Return range of cumulative block drift in local-minimum coordinates."""
    total = 0.0
    values = [0.0]
    log2_three = log2(3)
    for one_run, zero_run in run_pairs:
        total += one_run * log2_three - (one_run + zero_run)
        values.append(total)
    return max(values) - min(values)


def reciprocal_load_bits(word: tuple[int, ...]) -> float:
    """Return log2 of the odd-coordinate reciprocal load when positive."""
    try:
        load = odd_reciprocal_sum(word)
    except ValueError:
        return float("nan")
    if load <= 0:
        return float("nan")
    return log2_fraction(load)


def hercher_defect_record(
    word: tuple[int, ...],
    *,
    denominator: int,
    ab_weight: float,
    cylinder_radius: int,
    include_reciprocal_load: bool,
) -> HercherDefectRecord:
    """Return one defect/admissibility record for a word."""
    run_pairs = boundary_run_pairs(word)
    if not run_pairs:
        raise ValueError("record requires both one-runs and zero-runs")
    block_word = parity_from_run_pairs(run_pairs)
    affine = run_pair_cycle_affine(run_pairs)
    cylinder = profile_cylinder(block_word, radius=cylinder_radius)
    residual = abs(affine.offset - denominator * cylinder.best_start)
    residual_density = Fraction(residual, affine.denominator)
    offset_terms = run_pair_offset_terms(run_pairs)
    largest_share = max(offset_terms) / affine.offset if affine.offset else 0.0
    return HercherDefectRecord(
        word=block_word,
        run_pairs=run_pairs,
        local_minima=len(run_pairs),
        defect=sum(zero_run - 1 for _one_run, zero_run in run_pairs),
        max_one_run=max(one_run for one_run, _zero_run in run_pairs),
        max_zero_run=max(zero_run for _one_run, zero_run in run_pairs),
        block_log_drift_range=block_log_drift_range(run_pairs),
        reciprocal_load_bits=(
            reciprocal_load_bits(block_word) if include_reciprocal_load else float("nan")
        ),
        denominator=denominator,
        rho=affine.offset,
        absorbed_gcd=gcd(abs(denominator), affine.offset),
        floor_ratio=minimum_reciprocal_prefix_weight(block_word) / ab_weight,
        largest_block_term_share=largest_share,
        residual_density_bits=log2_fraction(residual_density),
        cylinder_start_bits=cylinder.start_bits,
        bridge_ok=validate_run_pair_affine_bridge(run_pairs),
    )


def select_words(
    *,
    length: int,
    odd_steps: int,
    samples: int,
    seed: int,
    primitive_only: bool,
) -> tuple[str, tuple[tuple[int, ...], ...]]:
    """Return exact or sampled fixed-row words."""
    if samples:
        rng = random.Random(seed)
        return (
            f"sampled {samples} seed={seed}",
            sampled_fixed_row_words(length, odd_steps, samples=samples, rng=rng),
        )
    return (
        "primitive necklaces" if primitive_only else "necklaces",
        exact_necklaces(length, odd_steps, primitive_only=primitive_only),
    )


def summarize_bucket(records: tuple[HercherDefectRecord, ...]) -> DefectBucketSummary:
    """Return summary fields for one fixed defect bucket."""
    if not records:
        raise ValueError("cannot summarize an empty bucket")
    best_absorption = max(
        records,
        key=lambda record: (
            record.absorbed_gcd,
            record.floor_ratio,
            -record.residual_density_bits,
        ),
    )
    best_residual = min(
        records,
        key=lambda record: (
            record.residual_density_bits,
            -record.absorbed_gcd,
            -record.floor_ratio,
        ),
    )
    best_floor = max(records, key=lambda record: record.floor_ratio)
    max_runs_record = max(records, key=lambda record: (record.max_one_run, record.max_zero_run))
    return DefectBucketSummary(
        defect=records[0].defect,
        count=len(records),
        local_minima=records[0].local_minima,
        max_floor=best_floor.floor_ratio,
        max_absorbed_bits=best_absorption.absorbed_bits,
        best_gcd=best_absorption.absorbed_gcd,
        best_missing_bits=best_absorption.missing_bits,
        best_residual_bits=best_residual.residual_density_bits,
        residual_range=range_summary(record.residual_density_bits for record in records),
        drift_range=range_summary(record.block_log_drift_range for record in records),
        max_runs=(max_runs_record.max_one_run, max_runs_record.max_zero_run),
        best_absorption_word=best_absorption.word,
        best_residual_word=best_residual.word,
        same_best_word=best_absorption.word == best_residual.word,
    )


def group_by_defect(
    records: tuple[HercherDefectRecord, ...],
) -> tuple[tuple[int, tuple[HercherDefectRecord, ...]], ...]:
    """Return records grouped by fixed defect."""
    buckets: dict[int, list[HercherDefectRecord]] = {}
    for record in records:
        buckets.setdefault(record.defect, []).append(record)
    return tuple((defect, tuple(buckets[defect])) for defect in sorted(buckets))


def format_range(values: tuple[float, float, float], *, digits: int = 2) -> str:
    """Return compact min/median/max text."""
    low, center, high = values
    return f"{low:.{digits}f}/{center:.{digits}f}/{high:.{digits}f}"


def short_word(word: tuple[int, ...], *, limit: int) -> str:
    """Return a compact parity word for markdown tables."""
    text = as_word(word)
    if len(text) > limit:
        return text[:limit] + "..."
    return text


def denominator_display(value: int) -> str:
    """Return factor text for modest denominators and a size label otherwise."""
    if abs(value).bit_length() > 80:
        return f"{abs(value).bit_length()} bits"
    return factor_string(abs(value))


def print_summary(
    *,
    length: int,
    odd_steps: int,
    source: str,
    records: tuple[HercherDefectRecord, ...],
    elapsed_seconds: float,
    word_limit: int,
    top: int,
    reciprocal_load: bool,
) -> None:
    """Print a markdown defect/admissibility profile."""
    denominator = records[0].denominator
    zero_count = length - odd_steps
    print(f"# Hercher Defect Admissibility Profile: row=({length},{odd_steps})")
    print()
    print(
        f"source={source}; records={len(records)}; L={zero_count}; "
        f"D={denominator}; factors={denominator_display(denominator)}; "
        f"reciprocal_load={reciprocal_load}; elapsed={elapsed_seconds:.3f}s"
    )
    print()
    print("## Defect Buckets")
    print()
    print(
        "| defect r=L-m | m | words | max floor | max absorbed bits | "
        "best gcd | missing bits | best resid bits | resid min/med/max | "
        "drift min/med/max | max runs | same best? |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|")
    for _defect, bucket in group_by_defect(records):
        summary = summarize_bucket(bucket)
        max_one, max_zero = summary.max_runs
        print(
            f"| {summary.defect} | {summary.local_minima} | {summary.count} | "
            f"{summary.max_floor:.3f} | {summary.max_absorbed_bits:.2f} | "
            f"{summary.best_gcd} | {summary.best_missing_bits:.2f} | "
            f"{summary.best_residual_bits:.2f} | "
            f"{format_range(summary.residual_range)} | "
            f"{format_range(summary.drift_range)} | "
            f"{max_one}/{max_zero} | {summary.same_best_word} |"
        )

    print()
    print("## Best Absorption By Defect")
    print()
    print(
        "| r | m | gcd | absorbed bits | floor | resid bits | start bits | "
        "max runs | drift | recip bits | term share | word |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---|")
    for _defect, bucket in group_by_defect(records):
        record = max(
            bucket,
            key=lambda item: (item.absorbed_gcd, item.floor_ratio, -item.residual_density_bits),
        )
        print_record(record, word_limit=word_limit)

    print()
    print("## Top Residual Records")
    print()
    print(
        "| r | m | gcd | absorbed bits | floor | resid bits | start bits | "
        "max runs | drift | recip bits | term share | word |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---|")
    for record in sorted(records, key=lambda item: item.residual_density_bits)[:top]:
        print_record(record, word_limit=word_limit)


def print_record(record: HercherDefectRecord, *, word_limit: int) -> None:
    """Print one detailed record row."""
    reciprocal_text = (
        "-" if isnan(record.reciprocal_load_bits) else f"{record.reciprocal_load_bits:.2f}"
    )
    print(
        f"| {record.defect} | {record.local_minima} | {record.absorbed_gcd} | "
        f"{record.absorbed_bits:.2f} | {record.floor_ratio:.3f} | "
        f"{record.residual_density_bits:.2f} | {record.cylinder_start_bits} | "
        f"{record.max_one_run}/{record.max_zero_run} | "
        f"{record.block_log_drift_range:.2f} | {reciprocal_text} | "
        f"{record.largest_block_term_share:.3f} | "
        f"`{short_word(record.word, limit=word_limit)}` |"
    )


def parse_rows(values: list[tuple[int, int]] | None) -> tuple[tuple[int, int], ...]:
    """Return CLI rows or a small default exact set."""
    return tuple(values or [(18, 11), (20, 12), (23, 14), (24, 15)])


def validate_args(args: argparse.Namespace) -> None:
    """Reject invalid CLI arguments."""
    if args.samples < 0:
        raise SystemExit("--samples must be non-negative")
    if args.top <= 0:
        raise SystemExit("--top must be positive")
    if args.cylinder_radius < 0:
        raise SystemExit("--cylinder-radius must be non-negative")
    if args.word_limit <= 0:
        raise SystemExit("--word-limit must be positive")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--row", action="append", type=parse_row)
    parser.add_argument("--samples", type=int, default=0)
    parser.add_argument("--seed", type=int, default=20260525)
    parser.add_argument("--top", type=int, default=12)
    parser.add_argument("--primitive-only", action="store_true", default=True)
    parser.add_argument("--cylinder-radius", type=int, default=3)
    parser.add_argument("--reciprocal-load", action="store_true")
    parser.add_argument("--word-limit", type=int, default=72)
    args = parser.parse_args()
    validate_args(args)

    print("# Hercher Defect Admissibility Profiles")
    print()
    print(
        "Buckets use Hercher rise/fall blocks.  The defect is "
        "$r=L-m=\\sum_i(\\ell_i-1)$, and quotient fields are measured with "
        "$D=2^n-3^u$ and the rooted cyclic numerator $\\rho$."
    )
    for length, odd_steps in parse_rows(args.row):
        denominator = cycle_denominator((1,) * odd_steps + (0,) * (length - odd_steps))
        if denominator <= 0:
            print(f"\n## row ({length},{odd_steps}) skipped: non-positive denominator")
            continue
        try:
            ab_word = uniform_ab_parity_vector(length, odd_steps)
        except ValueError:
            print(f"\n## row ({length},{odd_steps}) skipped: no AB control")
            continue
        ab_weight = minimum_reciprocal_prefix_weight(ab_word)
        source, words = select_words(
            length=length,
            odd_steps=odd_steps,
            samples=args.samples,
            seed=args.seed,
            primitive_only=args.primitive_only,
        )
        start = perf_counter()
        records = tuple(
            hercher_defect_record(
                word,
                denominator=denominator,
                ab_weight=ab_weight,
                cylinder_radius=args.cylinder_radius,
                include_reciprocal_load=args.reciprocal_load,
            )
            for word in words
            if primitive_period(word) == len(word)
        )
        if not records:
            print(f"\n## row ({length},{odd_steps}) skipped: no records")
            continue
        print()
        print_summary(
            length=length,
            odd_steps=odd_steps,
            source=source,
            records=records,
            elapsed_seconds=perf_counter() - start,
            word_limit=args.word_limit,
            top=args.top,
            reciprocal_load=args.reciprocal_load,
        )


if __name__ == "__main__":
    main()
