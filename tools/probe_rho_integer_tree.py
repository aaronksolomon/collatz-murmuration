"""Map fixed-row rho trees onto actual integer Collatz cylinders."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from math import inf, log2
from statistics import median
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import cycle_denominator
from tools.probe_floor_cokernel import as_word, parse_row
from tools.probe_rho_divisibility_tree import TreeRecord, records_for_row
from tools.profile_parity_cylinders import apply_word, profile_cylinder


@dataclass(frozen=True)
class IntegerTreeRecord:
    """One rho-tree record annotated with actual integer cylinder witnesses."""

    tree: TreeRecord
    residue: int
    modulus: int
    least_start: int
    least_end: int
    nearest_start: int
    nearest_end: int
    endpoint_gap: int
    relative_gap: Fraction
    return_bits: float
    fixed_point_bits: float
    nearest_start_bits: int
    least_start_bits: int


def positive_residue_witness(residue: int, modulus: int) -> int:
    """Return the least positive integer in one residue class modulo 2^n."""
    if residue == 0:
        return modulus
    return residue


def relative_return_bits(relative_gap: Fraction) -> float:
    """Return ``-log2(relative_gap)`` with exact returns sent to infinity."""
    if relative_gap == 0:
        return inf
    return -log2(float(relative_gap))


def integer_tree_records(
    length: int,
    odd_steps: int,
    *,
    primitive_only: bool,
    radius: int,
) -> tuple[IntegerTreeRecord, ...]:
    """Return fixed-row rho records annotated by integer cylinder data."""
    records = []
    for tree_record in records_for_row(length, odd_steps, primitive_only=primitive_only):
        profile = profile_cylinder(tree_record.word, radius=radius)
        least_start = positive_residue_witness(profile.residue, profile.modulus)
        records.append(
            IntegerTreeRecord(
                tree=tree_record,
                residue=profile.residue,
                modulus=profile.modulus,
                least_start=least_start,
                least_end=apply_word(tree_record.word, least_start),
                nearest_start=profile.best_start,
                nearest_end=profile.best_end,
                endpoint_gap=profile.best_gap,
                relative_gap=profile.best_relative_gap,
                return_bits=relative_return_bits(profile.best_relative_gap),
                fixed_point_bits=profile.fixed_point_bits,
                nearest_start_bits=profile.start_bits,
                least_start_bits=least_start.bit_length(),
            )
        )
    return tuple(records)


def range_summary(values: Iterable[float | int]) -> tuple[float, float, float]:
    """Return min/median/max for non-empty finite or infinite values."""
    ordered = sorted(float(value) for value in values)
    if not ordered:
        raise ValueError("cannot summarize empty values")
    return ordered[0], float(median(ordered)), ordered[-1]


def format_float(value: float, digits: int = 3) -> str:
    """Format finite/infinite floats for markdown tables."""
    if value == inf:
        return "inf"
    if value == -inf:
        return "-inf"
    return f"{value:.{digits}f}"


def format_range(values: tuple[float, float, float], digits: int = 3) -> str:
    """Format min/median/max."""
    low, center, high = values
    return (
        f"{format_float(low, digits)}/"
        f"{format_float(center, digits)}/"
        f"{format_float(high, digits)}"
    )


def summarize_records(label: str, records: tuple[IntegerTreeRecord, ...]) -> str:
    """Return one markdown summary row."""
    if not records:
        return f"| {label} | 0 | - | - | - | - | - | - |"
    return (
        f"| {label} | {len(records)} | "
        f"{format_range(range_summary(record.tree.rank_percentile for record in records))} | "
        f"{format_range(range_summary(record.tree.floor_ratio for record in records))} | "
        f"{format_range(range_summary(record.return_bits for record in records), 2)} | "
        f"{format_range(range_summary(record.nearest_start_bits for record in records), 1)} | "
        f"{format_range(range_summary(record.least_start_bits for record in records), 1)} | "
        f"{sum(record.endpoint_gap == 0 for record in records)} |"
    )


def compact_int(value: int, *, digits: int = 18) -> str:
    """Return compact decimal text for possibly large integers."""
    text = str(value)
    if len(text) <= digits:
        return text
    return text[: digits // 2] + "..." + text[-digits // 2 :]


def print_record_row(record: IntegerTreeRecord) -> None:
    """Print one detailed markdown row."""
    depth = (
        "-"
        if record.tree.monotone_depth_to_top is None
        else str(record.tree.monotone_depth_to_top)
    )
    print(
        f"| {record.tree.rank} | {record.tree.rank_percentile:.3f} | "
        f"{record.tree.floor_ratio:.3f} | {format_float(record.return_bits, 2)} | "
        f"{record.nearest_start_bits} | {record.fixed_point_bits:.1f} | "
        f"{record.endpoint_gap} | {record.tree.absorbed_gcd} | {depth} | "
        f"{record.least_start_bits} | {compact_int(record.nearest_start)} | "
        f"`{as_word(record.tree.word)}` |"
    )


def print_record_table(records: tuple[IntegerTreeRecord, ...]) -> None:
    """Print detailed integer tree records."""
    print(
        "| rank | rank pct | floor | return bits | start bits | fixed bits | gap | "
        "gcd | depth | least bits | nearest start | word |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|")
    for record in records:
        print_record_row(record)


def print_row_report(
    length: int,
    odd_steps: int,
    *,
    primitive_only: bool,
    radius: int,
    top: int,
) -> None:
    """Print integer-cylinder placement for one fixed row."""
    denominator = cycle_denominator((1,) * odd_steps + (0,) * (length - odd_steps))
    if denominator <= 0:
        print(f"## row ({length},{odd_steps}): skipped because D={denominator} <= 0")
        print()
        return
    records = integer_tree_records(
        length,
        odd_steps,
        primitive_only=primitive_only,
        radius=radius,
    )
    if not records:
        print(f"## row ({length},{odd_steps}): no records")
        print()
        return
    exact = tuple(record for record in records if record.endpoint_gap == 0)
    nontrivial_absorption = tuple(record for record in records if record.tree.absorbed_gcd > 1)
    top_rho = records[:top]
    best_returns = tuple(
        sorted(
            records,
            key=lambda record: (
                record.relative_gap != 0,
                -record.return_bits,
                record.endpoint_gap,
                record.tree.rank,
            ),
        )[:top]
    )
    smallest_witnesses = tuple(sorted(records, key=lambda record: record.least_start)[:top])

    print(f"## row ({length},{odd_steps}) D bits={denominator.bit_length()} records={len(records)}")
    print()
    print(
        "| cohort | count | rank pct | floor | return bits | nearest start bits | "
        "least witness bits | exact returns |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|")
    print(summarize_records("all", records))
    print(summarize_records("gcd>1", nontrivial_absorption))
    print(summarize_records("exact", exact))
    print(summarize_records(f"top rho {len(top_rho)}", top_rho))
    print(summarize_records(f"best return {len(best_returns)}", best_returns))
    print(summarize_records(f"least witness {len(smallest_witnesses)}", smallest_witnesses))
    print()
    print("Top rho words:")
    print()
    print_record_table(top_rho)
    print()
    print("Best near-return integer cylinders:")
    print()
    print_record_table(best_returns)
    print()


def main() -> None:
    """Run rho-tree integer-cylinder reports."""
    parser = argparse.ArgumentParser()
    parser.add_argument("rows", nargs="+", type=parse_row)
    parser.add_argument("--include-imprimitive", action="store_true")
    parser.add_argument("--radius", type=int, default=1)
    parser.add_argument("--top", type=int, default=8)
    args = parser.parse_args()

    if args.radius < 0:
        raise SystemExit("--radius must be non-negative")
    if args.top <= 0:
        raise SystemExit("--top must be positive")

    for length, odd_steps in args.rows:
        print_row_report(
            length,
            odd_steps,
            primitive_only=not args.include_imprimitive,
            radius=args.radius,
            top=args.top,
        )


if __name__ == "__main__":
    main()
