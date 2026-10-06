"""Profile the run-block affine bridge to bit-level cycle numerators."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from fractions import Fraction
from math import gcd, log2
from time import perf_counter

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.cycles import boundary_run_pairs, cycle_denominator, min_rho, uniform_ab_parity_vector
from collatz.hercher_analysis import (
    normalized_odd_reciprocal_load,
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
class BlockBridgeRecord:
    """One word viewed through bit-level and run-block coordinates."""

    word: tuple[int, ...]
    run_pairs: tuple[tuple[int, int], ...]
    local_minima: int
    max_one_run: int
    max_zero_run: int
    denominator: int
    rho: int
    min_rho: int
    min_rho_ratio: float
    absorbed_gcd: int
    floor_ratio: float
    reciprocal_load: float
    offset_terms: tuple[int, ...]
    fixed_point_bits: float
    cylinder_start_bits: int
    cylinder_gap_bits: float
    residual_density_bits: float
    bridge_ok: bool

    @property
    def missing_denominator(self) -> int:
        """Return denominator left after rooted numerator absorption."""
        return self.denominator // self.absorbed_gcd

    @property
    def largest_block_term_share(self) -> float:
        """Return largest block numerator contribution as a share of rho."""
        if self.rho == 0:
            return 0.0
        return max(self.offset_terms) / self.rho


def block_bridge_record(
    word: tuple[int, ...],
    *,
    denominator: int,
    ab_weight: float,
    ab_min_rho: int,
    cylinder_radius: int = 3,
) -> BlockBridgeRecord:
    """Return bit/SNF and run-block bridge fields for one word."""
    run_pairs = boundary_run_pairs(word)
    if not run_pairs:
        raise ValueError("run-block bridge requires both one-runs and zero-runs")
    block_word = parity_from_run_pairs(run_pairs)
    affine = run_pair_cycle_affine(run_pairs)
    terms = run_pair_offset_terms(run_pairs)
    cylinder = profile_cylinder(block_word, radius=cylinder_radius)
    residual = abs(affine.offset - denominator * cylinder.best_start)
    residual_density = Fraction(residual, affine.denominator)
    minimum_rho = min_rho(block_word)
    return BlockBridgeRecord(
        word=block_word,
        run_pairs=run_pairs,
        local_minima=len(run_pairs),
        max_one_run=max(ones for ones, _zeros in run_pairs),
        max_zero_run=max(zeros for _ones, zeros in run_pairs),
        denominator=denominator,
        rho=affine.offset,
        min_rho=minimum_rho,
        min_rho_ratio=minimum_rho / ab_min_rho,
        absorbed_gcd=gcd(abs(denominator), affine.offset),
        floor_ratio=minimum_reciprocal_prefix_weight(block_word) / ab_weight,
        reciprocal_load=float(normalized_odd_reciprocal_load(block_word)),
        offset_terms=terms,
        fixed_point_bits=cylinder.fixed_point_bits,
        cylinder_start_bits=cylinder.start_bits,
        cylinder_gap_bits=log2_fraction(cylinder.fixed_gap_to_cylinder),
        residual_density_bits=log2_fraction(residual_density),
        bridge_ok=validate_run_pair_affine_bridge(run_pairs),
    )


def log2_fraction(value: Fraction) -> float:
    """Return an approximate base-2 logarithm of an absolute rational value."""
    if value < 0:
        value = -value
    if value == 0:
        return float("-inf")
    return log2(value.numerator) - log2(value.denominator)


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
        "exact necklaces",
        exact_necklaces(length, odd_steps, primitive_only=primitive_only),
    )


def print_record(record: BlockBridgeRecord, *, word_limit: int) -> None:
    """Print one block bridge record row."""
    word = as_word(record.word)
    if len(word) > word_limit:
        word = word[:word_limit] + "..."
    terms = ",".join(f"{log2(term):.1f}" for term in record.offset_terms[:6])
    if len(record.offset_terms) > 6:
        terms += ",..."
    print(
        f"| {record.local_minima} | {record.floor_ratio:.3f} | "
        f"{record.min_rho_ratio:.3f} | {record.reciprocal_load:.3f} | "
        f"{record.absorbed_gcd}/{record.missing_denominator} | "
        f"{log2(record.missing_denominator):.2f} | "
        f"{record.max_one_run}/{record.max_zero_run} | "
        f"{record.largest_block_term_share:.3f} | {record.bridge_ok} | "
        f"{record.fixed_point_bits:.1f}/{record.cylinder_start_bits}/"
        f"{record.cylinder_gap_bits:.1f}/{record.residual_density_bits:.2f} | "
        f"`{terms}` | `{word}` |"
    )


def print_profile(
    *,
    length: int,
    odd_steps: int,
    source: str,
    records: tuple[BlockBridgeRecord, ...],
    top: int,
    elapsed_seconds: float,
) -> None:
    """Print a markdown bridge profile."""
    denominator = records[0].denominator
    factor_text = (
        factor_string(abs(denominator)) if abs(denominator).bit_length() <= 80 else "large"
    )
    print(f"# Run-Block Bridge Profile: row=({length},{odd_steps})")
    print()
    print(
        f"source={source}; records={len(records)}; D={denominator}; "
        f"factors={factor_text}; elapsed={elapsed_seconds:.3f}s"
    )
    print()
    print("## Best Floor By Block Count")
    print()
    print(
        "| m | floor | rho-min/AB | load | gcd/missing | missing bits | max runs | "
        "max term share | ok | fixed/start/gap/resid bits | term bits | word |"
    )
    print("|---:|---:|---:|---:|---|---:|---|---:|---|---|---|---|")
    best_by_m: dict[int, BlockBridgeRecord] = {}
    for record in records:
        current = best_by_m.get(record.local_minima)
        if current is None or record.floor_ratio > current.floor_ratio:
            best_by_m[record.local_minima] = record
    for record in sorted(best_by_m.values(), key=lambda item: item.local_minima):
        print_record(record, word_limit=64)

    print()
    print("## Top Floor Records")
    print()
    print(
        "| m | floor | rho-min/AB | load | gcd/missing | missing bits | max runs | "
        "max term share | ok | fixed/start/gap/resid bits | term bits | word |"
    )
    print("|---:|---:|---:|---:|---|---:|---|---:|---|---|---|---|")
    for record in sorted(records, key=lambda item: item.floor_ratio, reverse=True)[:top]:
        print_record(record, word_limit=64)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--row", type=parse_row, default=(20, 12))
    parser.add_argument("--samples", type=int, default=0)
    parser.add_argument("--seed", type=int, default=20260524)
    parser.add_argument("--top", type=int, default=12)
    parser.add_argument("--primitive-only", action="store_true", default=True)
    parser.add_argument("--cylinder-radius", type=int, default=3)
    args = parser.parse_args()

    if args.samples < 0:
        raise SystemExit("--samples must be non-negative")
    if args.top <= 0:
        raise SystemExit("--top must be positive")
    if args.cylinder_radius < 0:
        raise SystemExit("--cylinder-radius must be non-negative")

    length, odd_steps = args.row
    denominator = cycle_denominator((1,) * odd_steps + (0,) * (length - odd_steps))
    if denominator <= 0:
        raise SystemExit("row must have positive cycle denominator")
    ab_word = uniform_ab_parity_vector(length, odd_steps)
    ab_weight = minimum_reciprocal_prefix_weight(ab_word)
    ab_min_rho = min_rho(ab_word)
    source, words = select_words(
        length=length,
        odd_steps=odd_steps,
        samples=args.samples,
        seed=args.seed,
        primitive_only=args.primitive_only,
    )

    start = perf_counter()
    records = tuple(
        record
        for word in words
        if primitive_period(word) == len(word)
        for record in (
            block_bridge_record(
                word,
                denominator=denominator,
                ab_weight=ab_weight,
                ab_min_rho=ab_min_rho,
                cylinder_radius=args.cylinder_radius,
            ),
        )
    )
    if not records:
        raise SystemExit("no records generated")
    print_profile(
        length=length,
        odd_steps=odd_steps,
        source=source,
        records=records,
        top=args.top,
        elapsed_seconds=perf_counter() - start,
    )


if __name__ == "__main__":
    main()
