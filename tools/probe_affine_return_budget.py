"""Score retained supplied words by affine return-budget diagnostics."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from fractions import Fraction
from math import log2
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import affine_for_parity_vector
from collatz.maps import accelerated_collatz_step


@dataclass(frozen=True)
class BudgetRecord:
    """Affine return-budget diagnostics for one retained supplied word."""

    source_set: str
    row: tuple[int, int]
    floor: float
    mass_delay: float
    return_bits: float
    local_minima: int
    start: int
    terminal: int
    fixed_point_bits: float
    residual_sign: int
    residual_bits: float
    relative_residual_bits: float
    terminal_error_bits: float
    prefix_relative_error_min_bits: float
    prefix_relative_error_median_bits: float
    prefix_relative_error_max_bits: float
    prefix_relative_error_range_bits: float
    prefix_terminal_amp_min_bits: float
    prefix_terminal_amp_median_bits: float
    prefix_terminal_amp_max_bits: float
    prefix_terminal_amp_range_bits: float


def word_from_text(text: str) -> tuple[int, ...]:
    """Parse a bit-string parity word."""
    if not text or any(character not in {"0", "1"} for character in text):
        raise ValueError("word must be a nonempty string of 0/1 bits")
    return tuple(int(character) for character in text)


def int_log2(value: int) -> float:
    """Return approximate log2 of a positive integer."""
    if value <= 0:
        raise ValueError("value must be positive")
    shift = max(0, value.bit_length() - 53)
    return shift + log2(value >> shift)


def fraction_log2(value: Fraction) -> float:
    """Return approximate log2 of a positive fraction."""
    if value <= 0:
        raise ValueError("value must be positive")
    return int_log2(value.numerator) - int_log2(value.denominator)


def neg_log2_fraction(value: Fraction) -> float:
    """Return -log2(value) for a positive fraction."""
    return -fraction_log2(value)


def prefix_values(start: int, word: tuple[int, ...]) -> tuple[int, ...]:
    """Return actual integer values along a parity word."""
    values = [start]
    current = start
    for bit in word:
        if current & 1 != bit:
            raise ValueError("word does not match supplied start parity")
        current = accelerated_collatz_step(current)
        values.append(current)
    return tuple(values)


def transfer_profile(word: tuple[int, ...]) -> tuple[Fraction, ...]:
    """Return prefix transfer factors 3**u_t / 2**t."""
    transfers = [Fraction(1)]
    ones = 0
    denominator = 1
    for bit in word:
        if bit:
            ones += 1
        denominator *= 2
        transfers.append(Fraction(3**ones, denominator))
    return tuple(transfers)


def quantile(values: tuple[float, ...], fraction: float) -> float:
    """Return nearest-rank quantile."""
    ordered = sorted(values)
    if not ordered:
        raise ValueError("values must not be empty")
    return ordered[round(fraction * (len(ordered) - 1))]


def score_row(row: dict[str, str]) -> BudgetRecord:
    """Return affine return-budget diagnostics for one CSV row."""
    word = word_from_text(row["word"])
    start = int(row["start"])
    terminal = int(row["terminal"])
    affine = affine_for_parity_vector(word)
    fixed_point = affine.fixed_point()
    residual = Fraction(start) - fixed_point
    residual_abs = abs(residual)
    relative_residual = residual_abs / start
    terminal_error = abs(Fraction(terminal - start, start))
    terminal_error_abs = abs(Fraction(terminal - start))
    values = prefix_values(start, word)
    transfers = transfer_profile(word)
    relative_prefix_errors = tuple(
        abs(transfer * residual) / value for transfer, value in zip(transfers, values, strict=True)
    )
    relative_prefix_bits = tuple(
        neg_log2_fraction(error)
        for error in relative_prefix_errors
        if error > 0
    )
    if not relative_prefix_bits:
        relative_prefix_bits = (float("inf"),)
    terminal_amp_bits = tuple(
        fraction_log2(abs(transfer * residual) / terminal_error_abs)
        for transfer in transfers
        if terminal_error_abs > 0 and residual != 0
    )
    if not terminal_amp_bits:
        terminal_amp_bits = (float("inf"),)
    return BudgetRecord(
        source_set=row.get("set", "input"),
        row=(int(row["length"]), int(row["odd_steps"])),
        floor=float(row["floor"]),
        mass_delay=float(row.get("mass_delay", "nan")),
        return_bits=float(row.get("return_bits", "nan")),
        local_minima=int(row["local_minima"]),
        start=start,
        terminal=terminal,
        fixed_point_bits=fraction_log2(fixed_point),
        residual_sign=(residual > 0) - (residual < 0),
        residual_bits=fraction_log2(residual_abs),
        relative_residual_bits=neg_log2_fraction(relative_residual),
        terminal_error_bits=(
            neg_log2_fraction(terminal_error) if terminal_error > 0 else float("inf")
        ),
        prefix_relative_error_min_bits=min(relative_prefix_bits),
        prefix_relative_error_median_bits=quantile(relative_prefix_bits, 0.5),
        prefix_relative_error_max_bits=max(relative_prefix_bits),
        prefix_relative_error_range_bits=max(relative_prefix_bits) - min(relative_prefix_bits),
        prefix_terminal_amp_min_bits=min(terminal_amp_bits),
        prefix_terminal_amp_median_bits=quantile(terminal_amp_bits, 0.5),
        prefix_terminal_amp_max_bits=max(terminal_amp_bits),
        prefix_terminal_amp_range_bits=max(terminal_amp_bits) - min(terminal_amp_bits),
    )


def read_records(path: Path) -> tuple[BudgetRecord, ...]:
    """Read and score a retained frontier CSV."""
    records = []
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            if not row.get("word"):
                continue
            records.append(score_row(row))
    return tuple(records)


def print_records(records: tuple[BudgetRecord, ...], *, top: int) -> None:
    """Print compact budget diagnostics."""
    print("## Top Floor / Delay Budget Records")
    print()
    print(
        "| set | row | floor | delay | Q | m | residual sign | residual bits | "
        "rel residual bits | terminal bits | terminal amp med/max | amp range |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for record in sorted(records, key=lambda item: (-item.floor, item.mass_delay))[:top]:
        print(
            f"| {record.source_set} | ({record.row[0]},{record.row[1]}) | "
            f"{record.floor:.6f} | {record.mass_delay:.6f} | "
            f"{record.return_bits:.3f} | {record.local_minima} | "
            f"{record.residual_sign} | {record.residual_bits:.3f} | "
            f"{record.relative_residual_bits:.3f} | {record.terminal_error_bits:.3f} | "
            f"{record.prefix_terminal_amp_median_bits:.3f}/"
            f"{record.prefix_terminal_amp_max_bits:.3f} | "
            f"{record.prefix_terminal_amp_range_bits:.3f} |"
        )


def print_summary(records: tuple[BudgetRecord, ...]) -> None:
    """Print cohort summary by input set."""
    print("## Cohort Summary")
    print()
    print(
        "| set | count | floor max | delay min | rel residual bits q50/max | "
        "prefix err min q50/min | terminal amp q50/max | amp range q50/max | signs |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|---|")
    for source_set in sorted({record.source_set for record in records}):
        selected = tuple(record for record in records if record.source_set == source_set)
        signs = {
            sign: sum(record.residual_sign == sign for record in selected)
            for sign in (-1, 0, 1)
        }
        rel_bits = tuple(record.relative_residual_bits for record in selected)
        prefix_min_bits = tuple(record.prefix_relative_error_min_bits for record in selected)
        amp_median_bits = tuple(record.prefix_terminal_amp_median_bits for record in selected)
        amp_range_bits = tuple(record.prefix_terminal_amp_range_bits for record in selected)
        print(
            f"| {source_set} | {len(selected)} | "
            f"{max(record.floor for record in selected):.6f} | "
            f"{min(record.mass_delay for record in selected):.6f} | "
            f"{quantile(rel_bits, 0.5):.3f}/"
            f"{max(rel_bits):.3f} | "
            f"{quantile(prefix_min_bits, 0.5):.3f}/"
            f"{min(record.prefix_relative_error_min_bits for record in selected):.3f} | "
            f"{quantile(amp_median_bits, 0.5):.3f}/"
            f"{max(amp_median_bits):.3f} | "
            f"{quantile(amp_range_bits, 0.5):.3f}/"
            f"{max(amp_range_bits):.3f} | "
            f"-:{signs[-1]} 0:{signs[0]} +:{signs[1]} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, action="append", required=True)
    parser.add_argument("--top", type=int, default=20)
    args = parser.parse_args()

    records = tuple(record for path in args.csv for record in read_records(path))
    print("# Affine Return-Budget Probe")
    print()
    for path in args.csv:
        print(f"input: {path}")
    print()
    print_summary(records)
    print()
    print_records(records, top=args.top)


if __name__ == "__main__":
    main()
