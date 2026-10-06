"""Scan positive rows whose row-level return quality can support near cycles."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from math import expm1, log, log2

LOG2_THREE = log2(3)
LOG_TWO = log(2)


@dataclass(frozen=True)
class NearCriticalRow:
    """One positive-denominator row ranked by asymptotic return quality."""

    length: int
    odd_steps: int
    row_gap_bits: float
    asymptotic_return_bits: float


def positive_row_gap(length: int, odd_steps: int) -> float | None:
    """Return ``D/2^n`` for a positive row, evaluated without huge integers."""
    exponent_gap = length - odd_steps * LOG2_THREE
    if exponent_gap <= 0:
        return None
    return -expm1(-exponent_gap * LOG_TWO)


def row_gap_bits(length: int, odd_steps: int) -> float | None:
    """Return ``-log2(D/2^n)`` for a positive row."""
    gap = positive_row_gap(length, odd_steps)
    if gap is None:
        return None
    return -log2(gap)


def asymptotic_return_bits(length: int, odd_steps: int) -> float | None:
    """Return large-lift endpoint quality for positive-row integer cylinders."""
    gap = positive_row_gap(length, odd_steps)
    if gap is None:
        return None
    return -log2(gap / (1 - gap))


def best_rows(max_odd_steps: int, *, min_bits: float = 0.0) -> tuple[NearCriticalRow, ...]:
    """Return record-improving rows up to ``max_odd_steps``."""
    rows = []
    best = min_bits
    for odd_steps in range(1, max_odd_steps + 1):
        length = int(odd_steps * LOG2_THREE) + 1
        gap_bits = row_gap_bits(length, odd_steps)
        return_bits = asymptotic_return_bits(length, odd_steps)
        if gap_bits is None or return_bits is None:
            continue
        if return_bits > best:
            rows.append(
                NearCriticalRow(
                    length=length,
                    odd_steps=odd_steps,
                    row_gap_bits=gap_bits,
                    asymptotic_return_bits=return_bits,
                )
            )
            best = return_bits
    return tuple(rows)


def print_rows(rows: tuple[NearCriticalRow, ...]) -> None:
    """Print a compact markdown table."""
    print("# Near-Critical Positive Rows")
    print()
    print("| row | row gap bits | asymptotic return bits |")
    print("|---:|---:|---:|")
    for row in rows:
        print(
            f"| ({row.length},{row.odd_steps}) | "
            f"{row.row_gap_bits:.3f} | {row.asymptotic_return_bits:.3f} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-odd-steps", type=int, default=100_000)
    parser.add_argument("--min-bits", type=float, default=0.0)
    parser.add_argument("--top", type=int, default=30)
    args = parser.parse_args()

    if args.max_odd_steps <= 0:
        raise SystemExit("--max-odd-steps must be positive")
    if args.top <= 0:
        raise SystemExit("--top must be positive")

    rows = best_rows(args.max_odd_steps, min_bits=args.min_bits)
    print_rows(rows[-args.top :])


if __name__ == "__main__":
    main()
