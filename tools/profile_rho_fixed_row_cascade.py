"""Profile fixed-row shifted-rho cascade moments and small-row quantiles."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
from fractions import Fraction
from math import comb, log, sqrt
from random import Random
from statistics import mean

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.rho_cascade import (
    empirical_quantile,
    fixed_row_f_extrema,
    fixed_row_f_moments,
    fixed_row_f_values,
    normalized_offset_terms,
)

LOG3_2 = log(2) / log(3)


def parse_row(value: str) -> tuple[int, int]:
    """Parse a row as `n,u`."""
    parts = value.split(",")
    if len(parts) != 2:
        raise argparse.ArgumentTypeError("row must be formatted as n,u")
    try:
        length, odd_steps = (int(part) for part in parts)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("row entries must be integers") from exc
    if length <= 0 or not 1 <= odd_steps <= length:
        raise argparse.ArgumentTypeError("row must satisfy 1 <= u <= n")
    return length, odd_steps


def default_rows() -> list[tuple[int, int]]:
    """Return near-critical rows used in the research note."""
    return [(length, round(length * LOG3_2)) for length in (12, 16, 20, 24, 30, 40, 65, 100)]


def format_float(value: float) -> str:
    """Format a diagnostic float compactly."""
    if value == 0:
        return "0"
    if abs(value) < 0.001 or abs(value) >= 10000:
        return f"{value:.3e}"
    return f"{value:.6g}"


def f_from_address_float(address: list[int]) -> float:
    """Return floating-point ``F`` for sampled diagnostics."""
    value = 5.0
    for bit in address:
        if bit == 0:
            value = 2 * value + 1 / 3
        else:
            value = (2 * value - 1) / 3
    return value


def inversion_fraction(address: list[int]) -> float:
    """Return fraction of one-before-zero address pairs."""
    ones = 0
    inversions = 0
    zeros = address.count(0)
    for bit in address:
        if bit == 1:
            ones += 1
        else:
            inversions += ones
    pairs = ones * zeros
    if pairs == 0:
        return 0.0
    return inversions / pairs


def max_prefix_weight(address: list[int]) -> float:
    """Return maximum absolute term in the normalized offset functional."""
    return max((abs(float(term)) for term in normalized_offset_terms(tuple(address))), default=0.0)


def print_moment_table(rows: list[tuple[int, int]]) -> None:
    """Print exact-DP moment summaries."""
    print("## Moment DP")
    print()
    print("| row | count | E[F] | sd(F) | skew(F) | kurt(F) | E[G] | sd(G) | F min | F max |")
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for length, odd_steps in rows:
        moments = fixed_row_f_moments(length, odd_steps, max_power=4)
        mean = moments[1]
        variance = moments[2] - moments[1] ** 2
        mu3 = moments[3] - 3 * mean * moments[2] + 2 * mean**3
        mu4 = moments[4] - 4 * mean * moments[3] + 6 * mean**2 * moments[2] - 3 * mean**4
        skew = float(mu3) / (float(variance) ** 1.5)
        kurtosis = float(mu4) / (float(variance) ** 2)
        scale = Fraction(4, 3) ** (length - 1)
        f_min, f_max = fixed_row_f_extrema(length, odd_steps)
        count = comb(length - 1, odd_steps - 1)
        print(
            f"| ({length},{odd_steps}) | {count} | "
            f"{format_float(float(moments[1]))} | {format_float(sqrt(float(variance)))} | "
            f"{format_float(skew)} | {format_float(kurtosis)} | "
            f"{format_float(float(moments[1] / scale))} | "
            f"{format_float(sqrt(float(variance / scale**2)))} | "
            f"{format_float(float(f_min))} | {format_float(float(f_max))} |"
        )


def print_quantile_table(rows: list[tuple[int, int]], max_enum_count: int) -> None:
    """Print exact quantiles for rows small enough to enumerate."""
    probabilities = (
        Fraction(0),
        Fraction(1, 100),
        Fraction(5, 100),
        Fraction(1, 2),
        Fraction(95, 100),
        Fraction(99, 100),
        Fraction(1),
    )
    print()
    print("## Exact Quantiles")
    print()
    print("| row | count | q00 | q01 | q05 | q50 | q95 | q99 | q100 |")
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for length, odd_steps in rows:
        count = comb(length - 1, odd_steps - 1)
        if count > max_enum_count:
            continue
        values = fixed_row_f_values(length, odd_steps, sort=True)
        quantiles = [empirical_quantile(values, probability) for probability in probabilities]
        print(
            f"| ({length},{odd_steps}) | {count} | "
            + " | ".join(format_float(float(value)) for value in quantiles)
            + " |"
        )


def print_sample_table(rows: list[tuple[int, int]], samples: int, seed: int) -> None:
    """Print sampled lower-tail diagnostics for larger rows."""
    if samples <= 0:
        return
    print()
    print("## Sampled Lower Tail")
    print()
    print(
        "| row | samples | q001 | q01 | q05 | q50 | q95 | "
        "mean inv low 1% | mean inv mid | max wt low 1% | max wt mid |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for length, odd_steps in rows:
        rng = Random(seed + length * 1009 + odd_steps)
        address_depth = length - 1
        address_ones = odd_steps - 1
        records: list[tuple[float, float, float]] = []
        for _ in range(samples):
            one_positions = set(rng.sample(range(address_depth), address_ones))
            address = [1 if position in one_positions else 0 for position in range(address_depth)]
            records.append(
                (
                    f_from_address_float(address),
                    inversion_fraction(address),
                    max_prefix_weight(address),
                )
            )
        records.sort(key=lambda record: record[0])
        low_count = max(1, samples // 100)
        mid_start = max(0, samples // 2 - low_count // 2)
        mid_end = min(samples, mid_start + low_count)
        quantiles = [
            records[int(probability * (samples - 1))][0]
            for probability in (0.001, 0.01, 0.05, 0.5, 0.95)
        ]
        print(
            f"| ({length},{odd_steps}) | {samples} | "
            + " | ".join(format_float(value) for value in quantiles)
            + f" | {format_float(mean(record[1] for record in records[:low_count]))} | "
            + f"{format_float(mean(record[1] for record in records[mid_start:mid_end]))} | "
            + f"{format_float(mean(record[2] for record in records[:low_count]))} | "
            + f"{format_float(mean(record[2] for record in records[mid_start:mid_end]))} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--row",
        action="append",
        type=parse_row,
        help="Row as n,u. May be repeated. Defaults to near-critical rows.",
    )
    parser.add_argument(
        "--max-enum-count",
        type=int,
        default=1_000_000,
        help="Maximum row count to enumerate for quantiles.",
    )
    parser.add_argument(
        "--samples",
        type=int,
        default=0,
        help="Sample count for large-row lower-tail diagnostics.",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=1,
        help="Random seed for sampled diagnostics.",
    )
    args = parser.parse_args()

    rows = args.row or default_rows()
    print("# Fixed-Row Rho Cascade Profile")
    print()
    print_moment_table(rows)
    print_quantile_table(rows, args.max_enum_count)
    print_sample_table(rows, args.samples, args.seed)


if __name__ == "__main__":
    main()
