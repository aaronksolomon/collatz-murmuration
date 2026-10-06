"""Compare Q-odd row diagnostics with Hercher-style block diagnostics."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
from dataclasses import dataclass
from decimal import Decimal, localcontext
from math import expm1, log, log2

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.cycles import cycle_denominator, uniform_ab_parity_vector
from collatz.hercher_analysis import normalized_odd_reciprocal_load, row_reciprocal_load_frame
from tools.probe_floor_cokernel import cokernel_gcd, exact_necklaces, floor_cokernel_records
from tools.survey_integer_near_cycles import parse_row

LOG2_THREE = log2(3)
LOG_TWO = log(2)
DECIMAL_PRECISION = 100
HERCHER_LOCAL_MINIMA_THRESHOLD = 92
HERCHER_ODD_COUNT_THRESHOLD = 1.375e11
EXACT_AB_DIAGNOSTIC_LIMIT = 2048


@dataclass(frozen=True)
class RowBridge:
    """Row-level bridge between Q-odd and m-cycle-facing diagnostics."""

    length: int
    odd_steps: int
    row_gap_bits: float | None
    asymptotic_bits: float | None
    ab_envelope_bits: float | None
    ab_local_minima: int
    hercher_m_ok: bool
    hercher_k_ok: bool
    ab_load: float | None
    ab_cokernel_bits: float | None


@dataclass(frozen=True)
class ExactBridge:
    """Exact small-row contrast between AB and reciprocal-load filters."""

    length: int
    odd_steps: int
    necklaces: int
    ab_load: float
    load_min: float
    load_median: float
    load_max: float
    ab_floor_ratio: float
    load_cap: float
    cap_count: int
    cap_best_floor_ratio: float | None
    cap_best_absorbed_bits: float | None


def row_exponent_gap(length: int, odd_steps: int) -> float:
    """Return ``length - odd_steps * log2(3)`` with high precision."""
    with localcontext() as context:
        context.prec = DECIMAL_PRECISION
        log2_three = Decimal(3).ln() / Decimal(2).ln()
        gap = Decimal(length) - Decimal(odd_steps) * log2_three
    return float(gap)


def stable_row_gap_bits(length: int, odd_steps: int) -> float | None:
    """Return ``-log2(D/2^n)`` using high-precision row gap arithmetic."""
    exponent_gap = row_exponent_gap(length, odd_steps)
    if exponent_gap <= 0:
        return None
    gap = -expm1(-exponent_gap * LOG_TWO)
    return -log2(gap)


def stable_asymptotic_return_bits(length: int, odd_steps: int) -> float | None:
    """Return large-lift endpoint quality using high-precision row gap arithmetic."""
    exponent_gap = row_exponent_gap(length, odd_steps)
    if exponent_gap <= 0:
        return None
    gap = -expm1(-exponent_gap * LOG_TWO)
    return -log2(gap / (1 - gap))


def ab_envelope_bits(length: int, odd_steps: int) -> float | None:
    """Return log2 of the AB row envelope from the minimax theorem."""
    exponent_gap = row_exponent_gap(length, odd_steps) / odd_steps
    if exponent_gap <= 0:
        return None
    denominator = 3 * expm1(exponent_gap * LOG_TWO)
    return -log2(denominator)


def row_bridge(length: int, odd_steps: int) -> RowBridge:
    """Return row-level Q-odd and Hercher-facing diagnostics."""
    ab_local_minima = length - odd_steps
    ab_gcd = None
    load = None
    if length <= EXACT_AB_DIAGNOSTIC_LIMIT:
        word = uniform_ab_parity_vector(length, odd_steps)
        denominator = cycle_denominator(word)
        ab_gcd = cokernel_gcd(denominator, word) if denominator > 0 else None
        try:
            load = float(normalized_odd_reciprocal_load(word))
        except ValueError:
            load = None
    return RowBridge(
        length=length,
        odd_steps=odd_steps,
        row_gap_bits=stable_row_gap_bits(length, odd_steps),
        asymptotic_bits=stable_asymptotic_return_bits(length, odd_steps),
        ab_envelope_bits=ab_envelope_bits(length, odd_steps),
        ab_local_minima=ab_local_minima,
        hercher_m_ok=ab_local_minima >= HERCHER_LOCAL_MINIMA_THRESHOLD,
        hercher_k_ok=odd_steps > HERCHER_ODD_COUNT_THRESHOLD,
        ab_load=load,
        ab_cokernel_bits=log2(ab_gcd) if ab_gcd is not None else None,
    )


def exact_bridge(length: int, odd_steps: int, *, load_cap: float) -> ExactBridge:
    """Return exact small-row load/floor/cokernel contrast."""
    words = exact_necklaces(length, odd_steps, primitive_only=True)
    denominator = cycle_denominator(uniform_ab_parity_vector(length, odd_steps))
    ab_weight = minimum_reciprocal_prefix_weight(uniform_ab_parity_vector(length, odd_steps))
    records = floor_cokernel_records(words, denominator=denominator, ab_weight=ab_weight)
    load_rows = []
    frame = row_reciprocal_load_frame(length, odd_steps)
    for row in frame.itertuples(index=False):
        load_rows.append((row.canonical, float(row.normalized_odd_reciprocal_load)))
    loads_by_word = dict(load_rows)
    loads = sorted(loads_by_word.values())
    cap_words = {
        tuple(int(bit) for bit in word)
        for word, load_value in loads_by_word.items()
        if load_value <= load_cap
    }
    cap_records = tuple(record for record in records if record.word in cap_words)
    best_cap = (
        max(cap_records, key=lambda record: record.floor_ratio)
        if cap_records
        else None
    )
    ab_word = uniform_ab_parity_vector(length, odd_steps)
    return ExactBridge(
        length=length,
        odd_steps=odd_steps,
        necklaces=len(words),
        ab_load=float(normalized_odd_reciprocal_load(ab_word)),
        load_min=loads[0],
        load_median=loads[len(loads) // 2],
        load_max=loads[-1],
        ab_floor_ratio=1.0,
        load_cap=load_cap,
        cap_count=len(cap_records),
        cap_best_floor_ratio=best_cap.floor_ratio if best_cap is not None else None,
        cap_best_absorbed_bits=best_cap.absorbed_bits if best_cap is not None else None,
    )


def format_optional(value: float | None, digits: int = 3) -> str:
    """Format optional floats."""
    return "-" if value is None else f"{value:.{digits}f}"


def print_row_bridges(rows: tuple[RowBridge, ...]) -> None:
    """Print row-level bridge table."""
    print("## Row Bridge")
    print()
    print(
        "| row | Q row bits | asymptotic Q bits | AB envelope bits | "
        "AB local minima | m>=92 | K>1.375e11 | AB load | AB gcd bits |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for row in rows:
        print(
            f"| ({row.length},{row.odd_steps}) | "
            f"{format_optional(row.row_gap_bits)} | "
            f"{format_optional(row.asymptotic_bits)} | "
            f"{format_optional(row.ab_envelope_bits)} | "
            f"{row.ab_local_minima} | {int(row.hercher_m_ok)} | "
            f"{int(row.hercher_k_ok)} | {format_optional(row.ab_load)} | "
            f"{format_optional(row.ab_cokernel_bits)} |"
        )


def print_exact_bridges(rows: tuple[ExactBridge, ...]) -> None:
    """Print exact small-row contrast table."""
    if not rows:
        return
    print()
    print("## Exact Small-Row Load Contrast")
    print()
    print(
        "| row | primitive necklaces | AB load | load min/med/max | load cap | "
        "cap survivors | best cap floor | best cap gcd bits |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|")
    for row in rows:
        print(
            f"| ({row.length},{row.odd_steps}) | {row.necklaces} | {row.ab_load:.3f} | "
            f"{row.load_min:.3f}/{row.load_median:.3f}/{row.load_max:.3f} | "
            f"{row.load_cap:.3f} | {row.cap_count} | "
            f"{format_optional(row.cap_best_floor_ratio)} | "
            f"{format_optional(row.cap_best_absorbed_bits)} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--row",
        action="append",
        type=parse_row,
        default=[],
        help="Row N,U for row-level bridge diagnostics.",
    )
    parser.add_argument(
        "--exact-row",
        action="append",
        type=parse_row,
        default=[],
        help="Small row N,U for exact primitive-necklace load contrast.",
    )
    parser.add_argument("--load-cap", type=float, default=2 / 3)
    args = parser.parse_args()

    default_rows = ((317, 200), (24727, 15601), (75235, 47468), (217976794617, 137528045312))
    row_inputs = tuple(args.row) or default_rows
    print("# M-Cycle / Q-Odd Bridge Probe")
    print()
    print_row_bridges(tuple(row_bridge(*row) for row in row_inputs))
    print_exact_bridges(tuple(exact_bridge(*row, load_cap=args.load_cap) for row in args.exact_row))


if __name__ == "__main__":
    main()
