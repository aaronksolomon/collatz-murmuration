"""Audit direct centered-damage certificates for the L1B HSE branch."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from fractions import Fraction
from math import isfinite
from pathlib import Path
from statistics import median

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile
from collatz.cycles import uniform_ab_parity_vector
from tools.probe_high_suffix_escape import (
    integer_shadow_values,
    parse_word,
    prefix_multipliers,
    ratio_to_float,
)
from tools.probe_l1b_hse_interval import _centered_negative_ab_defect


@dataclass(frozen=True)
class DirectDamageRecord:
    """One direct centered-damage audit record."""

    length: int
    odd_steps: int
    start: int
    floor_ratio: float
    centered_scaled_n: float
    suffix_min_x_over_ab_floor: float
    point_eta_over_ab_floor: float
    point_eta_scaled_n: float
    certifies_10_over_n: int
    interval_degenerate: int
    alpha_lower_at_10_over_n: float
    alpha_upper_at_10_over_n: float | None
    alpha_actual_over_ab_floor: float
    active_point_witness: int
    word: str


def _barrier(
    *,
    index: int,
    suffix_indices: range,
    ab_heights: tuple[Fraction, ...],
    floor_gate: Fraction,
    upper_gate: Fraction,
    eta: Fraction,
    ab_floor: Fraction,
) -> Fraction:
    values = [floor_gate, ab_heights[index] / ab_floor + floor_gate - eta]
    if index in suffix_indices:
        values.append(upper_gate)
    return max(values)


def _alpha_interval(
    *,
    shadow: tuple[Fraction, ...],
    coeffs: tuple[Fraction, ...],
    suffix_indices: range,
    ab_heights: tuple[Fraction, ...],
    floor_gate: Fraction,
    upper_gate: Fraction,
    eta: Fraction,
    ab_floor: Fraction,
) -> tuple[Fraction, Fraction | None]:
    lower_bounds: list[Fraction] = []
    upper_bounds: list[Fraction] = []
    for index, (q_value, coeff) in enumerate(zip(shadow, coeffs, strict=True)):
        rhs = (
            _barrier(
                index=index,
                suffix_indices=suffix_indices,
                ab_heights=ab_heights,
                floor_gate=floor_gate,
                upper_gate=upper_gate,
                eta=eta,
                ab_floor=ab_floor,
            )
            - q_value / ab_floor
        )
        if coeff > 0:
            lower_bounds.append(rhs / coeff)
        elif coeff < 0:
            upper_bounds.append(rhs / coeff)
        elif rhs > 0:
            return Fraction(1), Fraction(0)
    lower = max(lower_bounds) if lower_bounds else Fraction(-(10**100))
    upper = min(upper_bounds) if upper_bounds else None
    return lower, upper


def score_row(
    row: dict[str, str],
    *,
    deficit_cap: int,
    floor_gate: Fraction,
    upper_gate: Fraction,
) -> DirectDamageRecord | None:
    """Return direct damage audit for one HSE/floor low-entry row."""
    word = parse_word(row["word"])
    length = int(row["length"])
    odd_steps = int(row["odd_steps"])
    cap_bits = int(row["cap_bits"])
    suffix_start = cap_bits
    suffix_stop = length - deficit_cap
    if suffix_start >= suffix_stop:
        raise ValueError("suffix window is empty; reduce cap or deficit")

    start = int(row["start"])
    terminal = int(row["terminal"])
    profile = cyclic_cocycle_profile(word)
    ab_profile = cyclic_cocycle_profile(uniform_ab_parity_vector(length, odd_steps))
    ab_floor = ab_profile.floor_coordinate
    floor_ratio = ratio_to_float(profile.floor_coordinate, ab_floor)
    suffix_indices = range(suffix_start, suffix_stop)
    suffix_min_x = min(profile.fixed_points[index] for index in suffix_indices)
    if profile.floor_coordinate < floor_gate * ab_floor:
        return None
    if suffix_min_x <= upper_gate * ab_floor:
        return None

    centered_defect, _ = _centered_negative_ab_defect(profile, ab_profile)
    centered_scaled_n = ratio_to_float(centered_defect, ab_floor) * length
    ab_heights = tuple(value - ab_floor for value in ab_profile.fixed_points)
    shadow = tuple(Fraction(value, 1) for value in integer_shadow_values(start, word)[:-1])
    coeffs = prefix_multipliers(word)[:-1]
    actual_alpha = Fraction(terminal - start, 1) / (1 - profile.linear_part) / ab_floor
    x_values = tuple(q_value / ab_floor + coeff * actual_alpha for q_value, coeff in zip(shadow, coeffs, strict=True))
    point_terms = tuple(
        ab_height / ab_floor + floor_gate - x_value for ab_height, x_value in zip(ab_heights, x_values, strict=True)
    )
    witness, point_eta = max(enumerate(point_terms), key=lambda item: item[1])
    point_eta = max(Fraction(0), point_eta)
    eta_10 = Fraction(10, length)
    alpha_lower, alpha_upper = _alpha_interval(
        shadow=shadow,
        coeffs=coeffs,
        suffix_indices=suffix_indices,
        ab_heights=ab_heights,
        floor_gate=floor_gate,
        upper_gate=upper_gate,
        eta=eta_10,
        ab_floor=ab_floor,
    )
    interval_degenerate = int(alpha_upper is None and all(coeff > 0 for coeff in coeffs))
    return DirectDamageRecord(
        length=length,
        odd_steps=odd_steps,
        start=start,
        floor_ratio=floor_ratio,
        centered_scaled_n=centered_scaled_n,
        suffix_min_x_over_ab_floor=ratio_to_float(suffix_min_x, ab_floor),
        point_eta_over_ab_floor=float(point_eta),
        point_eta_scaled_n=float(point_eta * length),
        certifies_10_over_n=int(point_eta > eta_10),
        interval_degenerate=interval_degenerate,
        alpha_lower_at_10_over_n=float(alpha_lower),
        alpha_upper_at_10_over_n=None if alpha_upper is None else float(alpha_upper),
        alpha_actual_over_ab_floor=float(actual_alpha),
        active_point_witness=witness,
        word=row["word"],
    )


def read_records(
    paths: tuple[Path, ...],
    *,
    deficit_cap: int,
    floor_gate: Fraction,
    upper_gate: Fraction,
) -> tuple[DirectDamageRecord, ...]:
    """Read low-entry CSVs and return HSE/floor direct-damage records."""
    records: list[DirectDamageRecord] = []
    for path in paths:
        with path.open() as handle:
            for row in csv.DictReader(handle):
                record = score_row(
                    row,
                    deficit_cap=deficit_cap,
                    floor_gate=floor_gate,
                    upper_gate=upper_gate,
                )
                if record is not None:
                    records.append(record)
    return tuple(records)


def write_records(path: Path, records: tuple[DirectDamageRecord, ...]) -> None:
    """Write audit records."""
    fields = list(DirectDamageRecord.__dataclass_fields__)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for record in records:
            writer.writerow([getattr(record, field) for field in fields])


def fmt(value: float | None) -> str:
    """Format a compact float."""
    if value is None or not isfinite(value):
        return "-"
    if abs(value) >= 100:
        return f"{value:.2f}"
    if abs(value) >= 10:
        return f"{value:.3f}"
    return f"{value:.5f}"


def quantiles(values: list[float]) -> str:
    """Return q50/q90/top for finite values."""
    finite = sorted(value for value in values if isfinite(value))
    if not finite:
        return "-/-/-"
    return "/".join(
        fmt(value)
        for value in (
            median(finite),
            finite[round(0.9 * (len(finite) - 1))],
            finite[-1],
        )
    )


def print_summary(records: tuple[DirectDamageRecord, ...]) -> None:
    """Print markdown summary."""
    print("# L1B HSE Direct Damage Audit")
    print()
    print(f"HSE/floor records: `{len(records)}`")
    print()
    print(
        "| row | records | point cert 10/n | interval degenerate | point eta*n q50/q90/top | centered nG q50/q90/top |"
    )
    print("|---:|---:|---:|---:|---:|---:|")
    for row in sorted({(record.length, record.odd_steps) for record in records}):
        selected = [record for record in records if (record.length, record.odd_steps) == row]
        print(
            f"| ({row[0]},{row[1]}) | {len(selected)} | "
            f"{sum(record.certifies_10_over_n for record in selected)} | "
            f"{sum(record.interval_degenerate for record in selected)} | "
            f"{quantiles([record.point_eta_scaled_n for record in selected])} | "
            f"{quantiles([record.centered_scaled_n for record in selected])} |"
        )
    print()
    if records:
        weakest = min(records, key=lambda record: record.point_eta_scaled_n)
        print("Weakest point certificate:")
        print(
            f"- row=({weakest.length},{weakest.odd_steps}) start={weakest.start} "
            f"eta*n={fmt(weakest.point_eta_scaled_n)} "
            f"nG={fmt(weakest.centered_scaled_n)} "
            f"witness={weakest.active_point_witness}"
        )
        if all(record.interval_degenerate for record in records):
            print()
            print(
                "Free-alpha interval/Farkas certificates degenerate here: all prefix "
                "multipliers are positive, so lower bounds alone leave alpha unbounded above."
            )


def main() -> None:
    """Run the direct-damage audit."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--low-entry-csv", action="append", type=Path, required=True)
    parser.add_argument("--deficit-cap", type=int, default=24)
    parser.add_argument("--floor-gate", type=str, default="0.15")
    parser.add_argument("--upper-gate", type=str, default="0.25")
    parser.add_argument("--record-csv", type=Path)
    args = parser.parse_args()

    records = read_records(
        tuple(args.low_entry_csv),
        deficit_cap=args.deficit_cap,
        floor_gate=Fraction(args.floor_gate),
        upper_gate=Fraction(args.upper_gate),
    )
    print_summary(records)
    if args.record_csv is not None:
        write_records(args.record_csv, records)


if __name__ == "__main__":
    main()
