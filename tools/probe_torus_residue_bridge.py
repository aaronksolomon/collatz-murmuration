"""Bridge formal torus closure metrics with finite residue obstruction.

The formal rational cycle for every positive-denominator parity word satisfies
``candidate Xi/R = 1``.  This probe keeps that identity visible while placing
it next to finite residue distance, torus address, AB floor, and weighted loss.
Actual integer-window Xi/R can be joined later through the existing integer
trajectory probes.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
from dataclasses import dataclass
from math import floor, gcd, log2

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.correction_budget import (
    candidate_cycle_correction_share,
    candidate_cycle_effective_support,
    candidate_cycle_xi_ratio,
)
from collatz.cycles import cycle_denominator, cyclic_numerator, parity_vector_to_int
from tools.probe_cycle_obstructions import factor_string
from tools.probe_residue_spectrum import (
    default_modulus,
    family_words,
    fixed_row_words,
    parse_row,
    residue_distance,
)
from tools.sequence_structure_panel import ab_reference


@dataclass(frozen=True)
class TorusResidueRecord:
    """One formal fixed-row word scored on real and finite obstruction axes."""

    word: tuple[int, ...]
    word_int: int
    rho: int
    residue_mod_d: int
    distance_mod_d: int
    lattice_distance: float
    residue_mod_q: int
    distance_mod_q: int
    gcd_with_d: int
    missing_denominator: int
    torus_address: float
    candidate_xi_ratio: float
    candidate_top1_share: float
    candidate_effective_support: float
    floor_ratio: float | None
    weighted_loss_bits: float | None


def int_log2(value: int) -> float:
    """Return a stable approximate log2 for a positive integer."""
    if value <= 0:
        raise ValueError("value must be positive")
    shift = max(0, value.bit_length() - 53)
    return shift + log2(value >> shift)


def torus_address_for_word(word: tuple[int, ...]) -> float:
    """Return ``{log2(rho(word)/D)}`` for a positive-denominator word."""
    denominator = cycle_denominator(word)
    if denominator <= 0:
        raise ValueError("word must have positive cycle denominator")
    value = int_log2(cyclic_numerator(word)) - int_log2(denominator)
    return value - floor(value)


def score_word(word: tuple[int, ...], *, modulus: int) -> TorusResidueRecord:
    """Return torus/residue bridge metrics for one word."""
    denominator = cycle_denominator(word)
    if denominator <= 0:
        raise ValueError("word must have positive cycle denominator")
    if modulus <= 1:
        raise ValueError("modulus must be greater than 1")

    numerator = cyclic_numerator(word)
    residue_d = numerator % denominator
    distance_d = residue_distance(residue_d, denominator)
    residue_q = numerator % modulus
    factor_gcd = gcd(denominator, numerator)
    floor_ratio, weighted_loss = ab_reference(word)

    return TorusResidueRecord(
        word=word,
        word_int=parity_vector_to_int(word),
        rho=numerator,
        residue_mod_d=residue_d,
        distance_mod_d=distance_d,
        lattice_distance=distance_d / denominator,
        residue_mod_q=residue_q,
        distance_mod_q=residue_distance(residue_q, modulus),
        gcd_with_d=factor_gcd,
        missing_denominator=denominator // factor_gcd,
        torus_address=torus_address_for_word(word),
        candidate_xi_ratio=candidate_cycle_xi_ratio(word),
        candidate_top1_share=candidate_cycle_correction_share(word, 1),
        candidate_effective_support=candidate_cycle_effective_support(word),
        floor_ratio=floor_ratio,
        weighted_loss_bits=weighted_loss,
    )


def score_family(
    words: tuple[tuple[int, ...], ...],
    *,
    family: str,
    minimum_ab_ratio: float,
    modulus: int,
) -> tuple[TorusResidueRecord, ...]:
    """Score one named word family."""
    selected = family_words(family, words, minimum_ab_ratio=minimum_ab_ratio)
    return tuple(score_word(word, modulus=modulus) for word in selected)


def top_records(
    records: tuple[TorusResidueRecord, ...],
    *,
    top: int,
) -> tuple[TorusResidueRecord, ...]:
    """Return best finite near misses by full-denominator lattice distance."""
    return tuple(
        sorted(
            records,
            key=lambda record: (
                record.distance_mod_d,
                record.distance_mod_q,
                -record.gcd_with_d,
                record.word_int,
            ),
        )[:top]
    )


def quantile(values: tuple[float, ...], fraction: float) -> float:
    """Return nearest-rank quantile."""
    if not values:
        return 0.0
    ordered = sorted(values)
    return ordered[round(fraction * (len(ordered) - 1))]


def optional(value: float | None, *, digits: int = 4) -> str:
    """Return display text for an optional float."""
    return "-" if value is None else f"{value:.{digits}f}"


def print_report(
    records: tuple[TorusResidueRecord, ...],
    *,
    row: tuple[int, int],
    denominator: int,
    modulus: int,
    family: str,
    top: int,
) -> None:
    """Print a markdown torus/residue bridge report."""
    print("# Torus Plus Finite Residue Bridge")
    print()
    print(
        f"row={row} family={family} D={denominator} factors={factor_string(denominator)} "
        f"modulus={modulus} records={len(records)}"
    )
    print()
    if records:
        lattice = tuple(record.lattice_distance for record in records)
        xi = tuple(record.candidate_xi_ratio for record in records)
        print("## Cohort")
        print()
        print("| count | lattice dist q50/q90/min | candidate Xi/R q50/q90/top | q-zero | exact |")
        print("|---:|---:|---:|---:|---:|")
        print(
            f"| {len(records)} | "
            f"{quantile(lattice, 0.5):.3g}/{quantile(lattice, 0.9):.3g}/{min(lattice):.3g} | "
            f"{quantile(xi, 0.5):.6g}/{quantile(xi, 0.9):.6g}/{max(xi):.6g} | "
            f"{sum(record.residue_mod_q == 0 for record in records)} | "
            f"{sum(record.distance_mod_d == 0 for record in records)} |"
        )
    print()
    print("## Best Full-Denominator Near Misses")
    print()
    print(
        "| rank | word int | dist/D | dist D | residue q | dist q | gcd D | missing | "
        "theta | Xi/R | top1 | eff | floor | loss |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for rank, record in enumerate(top_records(records, top=top), start=1):
        print(
            f"| {rank} | {record.word_int} | {record.lattice_distance:.4g} | "
            f"{record.distance_mod_d} | {record.residue_mod_q} | {record.distance_mod_q} | "
            f"{record.gcd_with_d} | {record.missing_denominator} | "
            f"{record.torus_address:.4f} | {record.candidate_xi_ratio:.6g} | "
            f"{record.candidate_top1_share:.3f} | {record.candidate_effective_support:.3f} | "
            f"{optional(record.floor_ratio)} | {optional(record.weighted_loss_bits)} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, default=(18, 11))
    parser.add_argument("--modulus", type=int, default=None)
    parser.add_argument("--rooted", action="store_true")
    parser.add_argument("--primitive-only", action="store_true")
    parser.add_argument(
        "--family",
        choices=("all", "high_floor", "ab_admissible", "has_00", "long_one_run"),
        default="all",
    )
    parser.add_argument("--minimum-ab-ratio", type=float, default=0.9)
    parser.add_argument("--top", type=int, default=12)
    parser.add_argument("--allow-nonfactor", action="store_true")
    args = parser.parse_args()

    length, odd_steps = args.row
    denominator = cycle_denominator((1,) * odd_steps + (0,) * (length - odd_steps))
    if denominator <= 0:
        raise SystemExit("row must have positive D=2^n-3^u")
    modulus = args.modulus or default_modulus(denominator)
    if denominator % modulus != 0 and not args.allow_nonfactor:
        raise SystemExit("--modulus must divide D unless --allow-nonfactor is set")

    words = fixed_row_words(
        length,
        odd_steps,
        rooted=args.rooted,
        primitive_only=args.primitive_only,
    )
    records = score_family(
        words,
        family=args.family,
        minimum_ab_ratio=args.minimum_ab_ratio,
        modulus=modulus,
    )
    print_report(
        records,
        row=args.row,
        denominator=denominator,
        modulus=modulus,
        family=args.family,
        top=args.top,
    )


if __name__ == "__main__":
    main()
