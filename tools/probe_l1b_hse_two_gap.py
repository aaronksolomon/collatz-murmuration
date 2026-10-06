"""Probe two-gap geometry for the L1B HSE corrected-profile barrier."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from fractions import Fraction
from math import inf, isfinite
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
from tools.probe_l1b_hse_failure_classifier import (
    lower_bound_for_phase,
    upper_bound_for_phase,
)
from tools.probe_l1b_hse_interval import _centered_negative_ab_defect


@dataclass(frozen=True)
class TwoGapRecord:
    """One phase-level two-gap record."""

    length: int
    odd_steps: int
    start: int
    phase: int
    floor_ratio: float
    centered_scaled_n: float
    suffix_min_x_over_ab_floor: float
    omega_over_ab_floor: float | None
    delta_over_ab_floor: float | None
    quadrant: str
    r_value_over_ab_floor: float | None
    p_value_over_ab_floor: float | None
    b_value_over_ab_floor: float
    a_r_over_ab_floor: float
    witness_k: int | None
    witness_ell: int | None
    witness_s: int
    finite_margin_over_ab_floor: float | None
    l_ell_over_ab_floor: float | None
    c_r_minus_c_ell: float | None
    c_k_minus_c_r: float | None
    theta_ell_minus_theta_r: float | None
    theta_r_minus_theta_s: float
    word: str


def classify_quadrant(omega: Fraction | None, delta: Fraction | None) -> str:
    """Return two-gap quadrant label."""
    if omega is None:
        return "no_higher_coeff"
    if delta is None:
        return "no_lower_coeff"
    if omega <= 0 and delta > 0:
        return "forbidden"
    if omega <= 0 and delta <= 0:
        return "right_viable_barrier"
    if omega > 0 and delta > 0:
        return "right_negative_left_fails"
    return "right_negative_barrier"


def score_row(
    row: dict[str, str],
    *,
    deficit_cap: int,
    floor_gate: Fraction,
    centered_scaled_gate: Fraction,
    upper_gate: Fraction,
) -> tuple[TwoGapRecord, ...]:
    """Return two-gap records for one HSE/floor row."""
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
    suffix_min_ratio = ratio_to_float(suffix_min_x, ab_floor)
    if floor_ratio < ratio_to_float(floor_gate, Fraction(1)):
        return ()
    if suffix_min_x <= upper_gate * ab_floor:
        return ()

    centered_defect, _ = _centered_negative_ab_defect(profile, ab_profile)
    centered_scaled_n = ratio_to_float(centered_defect, ab_floor) * length
    shadow = tuple(Fraction(value, 1) for value in integer_shadow_values(start, word)[:-1])
    coeffs = prefix_multipliers(word)[:-1]
    theta = tuple(value / coeff for value, coeff in zip(shadow, coeffs, strict=True))
    alpha_heights = tuple(value - ab_floor for value in ab_profile.fixed_points)
    alpha = tuple(value / ab_floor for value in alpha_heights)
    e = centered_scaled_gate / length
    clipped_e = tuple(max(Fraction(0), value - e * ab_floor) for value in alpha_heights)
    admissible_phases = tuple(index for index, value in enumerate(alpha) if value <= e)
    actual_a = Fraction(terminal - start, 1) / (1 - profile.linear_part)

    records: list[TwoGapRecord] = []
    for phase in admissible_phases:
        lower = lower_bound_for_phase(
            phase=phase,
            shadow=shadow,
            coeffs=coeffs,
            targets=clipped_e,
        )
        upper = upper_bound_for_phase(
            phase=phase,
            shadow=shadow,
            coeffs=coeffs,
            targets=clipped_e,
        )
        b_value, witness_s = max(
            (
                (
                    theta[phase] - theta[index] + upper_gate * ab_floor / coeffs[index],
                    index,
                )
                for index in suffix_indices
            ),
            key=lambda item: item[0],
        )
        a_r = actual_a + theta[phase]
        r_value = None if lower.value is None else theta[phase] + lower.value
        p_value = None if upper.value is None else theta[phase] + upper.value
        omega = None if r_value is None else r_value - a_r
        delta = None if p_value is None else p_value - b_value

        finite_margin = None if delta is None else -delta
        l_ell = None
        c_r_minus_c_ell = None
        theta_ell_minus_theta_r = None
        if upper.witness is not None:
            ell = upper.witness
            l_ell = clipped_e[ell]
            c_r_minus_c_ell = coeffs[phase] - coeffs[ell]
            theta_ell_minus_theta_r = theta[ell] - theta[phase]
        else:
            ell = None
        c_k_minus_c_r = None
        if lower.witness is not None:
            c_k_minus_c_r = coeffs[lower.witness] - coeffs[phase]

        records.append(
            TwoGapRecord(
                length=length,
                odd_steps=odd_steps,
                start=start,
                phase=phase,
                floor_ratio=floor_ratio,
                centered_scaled_n=centered_scaled_n,
                suffix_min_x_over_ab_floor=suffix_min_ratio,
                omega_over_ab_floor=None if omega is None else ratio_to_float(omega, ab_floor),
                delta_over_ab_floor=None if delta is None else ratio_to_float(delta, ab_floor),
                quadrant=classify_quadrant(omega, delta),
                r_value_over_ab_floor=None if r_value is None else ratio_to_float(r_value, ab_floor),
                p_value_over_ab_floor=None if p_value is None else ratio_to_float(p_value, ab_floor),
                b_value_over_ab_floor=ratio_to_float(b_value, ab_floor),
                a_r_over_ab_floor=ratio_to_float(a_r, ab_floor),
                witness_k=lower.witness,
                witness_ell=ell,
                witness_s=witness_s,
                finite_margin_over_ab_floor=None
                if finite_margin is None
                else ratio_to_float(finite_margin, ab_floor),
                l_ell_over_ab_floor=None if l_ell is None else ratio_to_float(l_ell, ab_floor),
                c_r_minus_c_ell=None if c_r_minus_c_ell is None else float(c_r_minus_c_ell),
                c_k_minus_c_r=None if c_k_minus_c_r is None else float(c_k_minus_c_r),
                theta_ell_minus_theta_r=None
                if theta_ell_minus_theta_r is None
                else ratio_to_float(theta_ell_minus_theta_r, ab_floor),
                theta_r_minus_theta_s=ratio_to_float(theta[phase] - theta[witness_s], ab_floor),
                word=row["word"],
            )
        )
    return tuple(records)


def read_records(
    paths: tuple[Path, ...],
    *,
    deficit_cap: int,
    floor_gate: Fraction,
    centered_scaled_gate: Fraction,
    upper_gate: Fraction,
) -> tuple[TwoGapRecord, ...]:
    """Read low-entry CSVs and emit two-gap records."""
    records: list[TwoGapRecord] = []
    for path in paths:
        with path.open() as handle:
            for row in csv.DictReader(handle):
                records.extend(
                    score_row(
                        row,
                        deficit_cap=deficit_cap,
                        floor_gate=floor_gate,
                        centered_scaled_gate=centered_scaled_gate,
                        upper_gate=upper_gate,
                    )
                )
    return tuple(records)


def write_records(path: Path, records: tuple[TwoGapRecord, ...]) -> None:
    """Write two-gap records."""
    fields = list(TwoGapRecord.__dataclass_fields__)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for record in records:
            writer.writerow([getattr(record, field) for field in fields])


def fmt(value: float | None) -> str:
    """Format compact floats."""
    if value is None or not isfinite(value):
        return "-"
    if abs(value) >= 100:
        return f"{value:.2f}"
    if abs(value) >= 10:
        return f"{value:.3f}"
    return f"{value:.5f}"


def profile(values: list[float]) -> str:
    """Return median/q90/top."""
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


def print_summary(records: tuple[TwoGapRecord, ...]) -> None:
    """Print markdown summary."""
    print("# L1B HSE Two-Gap Probe")
    print()
    print(f"Phase records: `{len(records)}`")
    print()
    print(
        "| row | phases | forbidden | viable barrier | right neg barrier | "
        "right neg left fails | no side | Delta q50/q90/top | Omega q50/q90/top |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for row in sorted({(record.length, record.odd_steps) for record in records}):
        selected = [
            record
            for record in records
            if (record.length, record.odd_steps) == row
        ]
        counts = {}
        for record in selected:
            counts[record.quadrant] = counts.get(record.quadrant, 0) + 1
        deltas = [record.delta_over_ab_floor for record in selected if record.delta_over_ab_floor is not None]
        omegas = [record.omega_over_ab_floor for record in selected if record.omega_over_ab_floor is not None]
        print(
            f"| ({row[0]},{row[1]}) | {len(selected)} | "
            f"{counts.get('forbidden', 0)} | "
            f"{counts.get('right_viable_barrier', 0)} | "
            f"{counts.get('right_negative_barrier', 0)} | "
            f"{counts.get('right_negative_left_fails', 0)} | "
            f"{counts.get('no_higher_coeff', 0) + counts.get('no_lower_coeff', 0)} | "
            f"{profile(deltas)} | {profile(omegas)} |"
        )
    print()
    forbidden = [record for record in records if record.quadrant == "forbidden"]
    print(f"Forbidden quadrant records: `{len(forbidden)}`")
    right_fail = [
        record
        for record in records
        if record.quadrant == "right_negative_left_fails"
    ]
    print(f"Right-negative / left-fails records: `{len(right_fail)}`")
    for record in sorted(
        right_fail,
        key=lambda item: item.delta_over_ab_floor or -inf,
        reverse=True,
    )[:12]:
        print(
            f"- row=({record.length},{record.odd_steps}) start={record.start} "
            f"r={record.phase} Delta={fmt(record.delta_over_ab_floor)} "
            f"Omega={fmt(record.omega_over_ab_floor)} "
            f"nG={fmt(record.centered_scaled_n)}"
        )


def main() -> None:
    """Run the two-gap probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--low-entry-csv", action="append", type=Path, required=True)
    parser.add_argument("--deficit-cap", type=int, default=24)
    parser.add_argument("--floor-gate", type=float, default=0.15)
    parser.add_argument("--centered-scaled-gate", type=float, default=10.0)
    parser.add_argument("--upper-gate", type=float, default=0.25)
    parser.add_argument("--record-csv", type=Path)
    args = parser.parse_args()
    records = read_records(
        tuple(args.low_entry_csv),
        deficit_cap=args.deficit_cap,
        floor_gate=Fraction(str(args.floor_gate)),
        centered_scaled_gate=Fraction(str(args.centered_scaled_gate)),
        upper_gate=Fraction(str(args.upper_gate)),
    )
    print_summary(records)
    if args.record_csv is not None:
        write_records(args.record_csv, records)


if __name__ == "__main__":
    main()
