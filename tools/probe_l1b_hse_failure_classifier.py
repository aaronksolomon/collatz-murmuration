"""Classify coefficient-descent failures in the L1B HSE branch."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from fractions import Fraction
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
class Bound:
    """A one-sided amplitude bound and its witness."""

    value: Fraction | None
    witness: int | None


@dataclass(frozen=True)
class FailureRecord:
    """Full interval classification for one descent-failure phase."""

    row: tuple[int, int]
    start: int
    phase: int
    floor_ratio: float
    centered_scaled_n: float
    suffix_min_x_over_ab_floor: float
    actual_a_over_ab_floor: float
    lambda_over_ab_floor: float
    v_e_over_ab_floor: float | None
    u_e_over_ab_floor: float | None
    omega1_over_ab_floor: float
    actual_minus_lambda_over_ab_floor: float
    actual_minus_v_e_over_ab_floor: float | None
    u_e_minus_actual_over_ab_floor: float | None
    omega1_minus_actual_over_ab_floor: float
    interval_class: str
    lower_witness: int | None
    upper_witness: int | None
    lambda_witness: int
    actual_defect_phase_scaled_n: float
    actual_defect_witness: int
    d_upper: float | None
    overshoot_upper_scaled: float | None
    theta_gap_minus_l_e: float | None
    word: str


def lower_bound_for_phase(
    *,
    phase: int,
    shadow: tuple[Fraction, ...],
    coeffs: tuple[Fraction, ...],
    targets: tuple[Fraction, ...],
) -> Bound:
    """Return V_r and its witness."""
    candidates: list[tuple[Fraction, int]] = []
    for index in range(len(shadow)):
        delta_c = coeffs[index] - coeffs[phase]
        if delta_c > 0:
            rhs = targets[index] - (shadow[index] - shadow[phase])
            candidates.append((rhs / delta_c, index))
    if not candidates:
        return Bound(value=None, witness=None)
    value, witness = max(candidates, key=lambda item: item[0])
    return Bound(value=value, witness=witness)


def upper_bound_for_phase(
    *,
    phase: int,
    shadow: tuple[Fraction, ...],
    coeffs: tuple[Fraction, ...],
    targets: tuple[Fraction, ...],
) -> Bound:
    """Return U_r and its witness."""
    candidates: list[tuple[Fraction, int]] = []
    for index in range(len(shadow)):
        delta_c = coeffs[index] - coeffs[phase]
        if delta_c < 0:
            rhs = targets[index] - (shadow[index] - shadow[phase])
            candidates.append((rhs / delta_c, index))
    if not candidates:
        return Bound(value=None, witness=None)
    value, witness = min(candidates, key=lambda item: item[0])
    return Bound(value=value, witness=witness)


def phase_defect(
    *,
    phase: int,
    shadow: tuple[Fraction, ...],
    coeffs: tuple[Fraction, ...],
    actual_a: Fraction,
    alpha_heights: tuple[Fraction, ...],
    ab_floor: Fraction,
) -> tuple[float, int]:
    """Return n-scaled centered defect if ``phase`` is treated as the minimum."""
    phase_x = shadow[phase] + coeffs[phase] * actual_a
    defects = [
        alpha_height - ((shadow[index] + coeffs[index] * actual_a) - phase_x)
        for index, alpha_height in enumerate(alpha_heights)
    ]
    witness, defect = max(enumerate(defects), key=lambda item: item[1])
    return ratio_to_float(max(Fraction(0), defect), ab_floor) * len(shadow), witness


def classify_interval(
    *,
    actual_a: Fraction,
    lambda_m: Fraction,
    lower: Bound,
    upper: Bound,
    omega1: Fraction,
) -> str:
    """Classify actual amplitude against the full continuous interval."""
    if actual_a <= lambda_m:
        return "not_high_suffix_at_actual_a"
    if lower.value is not None and actual_a < lower.value:
        return "actual_below_v"
    if upper.value is not None and actual_a > upper.value:
        return "actual_above_u"
    if actual_a >= omega1:
        return "actual_above_omega1"
    return "actual_inside_interval"


def score_row(
    row: dict[str, str],
    *,
    deficit_cap: int,
    floor_gate: Fraction,
    centered_scaled_gate: Fraction,
    upper_gate: Fraction,
) -> tuple[FailureRecord, ...]:
    """Return full-interval classifications for descent failures in one row."""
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
    alpha_heights = tuple(value - ab_floor for value in ab_profile.fixed_points)
    alpha = tuple(value / ab_floor for value in alpha_heights)
    e = centered_scaled_gate / length
    clipped_e = tuple(max(Fraction(0), value - e * ab_floor) for value in alpha_heights)
    admissible_phases = tuple(index for index, value in enumerate(alpha) if value <= e)

    lambda_m, lambda_witness = max(
        (
            ((upper_gate * ab_floor - shadow[index]) / coeffs[index], index)
            for index in suffix_indices
        ),
        key=lambda item: item[0],
    )
    omega1 = min(
        (ab_floor - shadow[index]) / coeffs[index] for index in suffix_indices
    )
    actual_a = Fraction(terminal - start, 1) / (1 - profile.linear_part)

    records: list[FailureRecord] = []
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
        margin = None if upper.value is None else lambda_m - upper.value
        descent_cert = margin is not None and margin >= 0
        if descent_cert:
            continue

        defect_scaled, defect_witness = phase_defect(
            phase=phase,
            shadow=shadow,
            coeffs=coeffs,
            actual_a=actual_a,
            alpha_heights=alpha_heights,
            ab_floor=ab_floor,
        )
        d_upper = None
        overshoot = None
        theta_gap = None
        if upper.value is not None and upper.witness is not None:
            d_value = coeffs[phase] - coeffs[upper.witness]
            d_upper = float(d_value)
            overshoot = ratio_to_float(d_value * (actual_a - upper.value), ab_floor)
            theta_gap = ratio_to_float(
                coeffs[phase]
                * (shadow[upper.witness] / coeffs[upper.witness] - shadow[phase] / coeffs[phase])
                - clipped_e[upper.witness],
                ab_floor,
            )

        records.append(
            FailureRecord(
                row=(length, odd_steps),
                start=start,
                phase=phase,
                floor_ratio=floor_ratio,
                centered_scaled_n=centered_scaled_n,
                suffix_min_x_over_ab_floor=suffix_min_ratio,
                actual_a_over_ab_floor=ratio_to_float(actual_a, ab_floor),
                lambda_over_ab_floor=ratio_to_float(lambda_m, ab_floor),
                v_e_over_ab_floor=None
                if lower.value is None
                else ratio_to_float(lower.value, ab_floor),
                u_e_over_ab_floor=None
                if upper.value is None
                else ratio_to_float(upper.value, ab_floor),
                omega1_over_ab_floor=ratio_to_float(omega1, ab_floor),
                actual_minus_lambda_over_ab_floor=ratio_to_float(actual_a - lambda_m, ab_floor),
                actual_minus_v_e_over_ab_floor=None
                if lower.value is None
                else ratio_to_float(actual_a - lower.value, ab_floor),
                u_e_minus_actual_over_ab_floor=None
                if upper.value is None
                else ratio_to_float(upper.value - actual_a, ab_floor),
                omega1_minus_actual_over_ab_floor=ratio_to_float(omega1 - actual_a, ab_floor),
                interval_class=classify_interval(
                    actual_a=actual_a,
                    lambda_m=lambda_m,
                    lower=lower,
                    upper=upper,
                    omega1=omega1,
                ),
                lower_witness=lower.witness,
                upper_witness=upper.witness,
                lambda_witness=lambda_witness,
                actual_defect_phase_scaled_n=defect_scaled,
                actual_defect_witness=defect_witness,
                d_upper=d_upper,
                overshoot_upper_scaled=overshoot,
                theta_gap_minus_l_e=theta_gap,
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
) -> tuple[FailureRecord, ...]:
    """Read low-entry CSVs and classify descent failures."""
    records: list[FailureRecord] = []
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


def write_records(path: Path, records: tuple[FailureRecord, ...]) -> None:
    """Write classified failure records."""
    fields = [
        "length",
        "odd_steps",
        *[field for field in FailureRecord.__dataclass_fields__ if field != "row"],
    ]
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for record in records:
            row = []
            for field in fields:
                if field == "length":
                    row.append(record.row[0])
                elif field == "odd_steps":
                    row.append(record.row[1])
                else:
                    row.append(getattr(record, field))
            writer.writerow(row)


def fmt(value: float | None) -> str:
    """Format compact floats."""
    if value is None:
        return "-"
    if abs(value) >= 100:
        return f"{value:.2f}"
    if abs(value) >= 10:
        return f"{value:.3f}"
    return f"{value:.5f}"


def profile(values: list[float]) -> str:
    """Return median/q90/max profile."""
    if not values:
        return "-/-/-"
    values = sorted(values)
    return "/".join(
        fmt(value)
        for value in (
            median(values),
            values[round(0.9 * (len(values) - 1))],
            values[-1],
        )
    )


def print_summary(records: tuple[FailureRecord, ...]) -> None:
    """Print markdown classification summary."""
    print("# L1B HSE Descent-Failure Classifier")
    print()
    print(f"Failure phase records: `{len(records)}`")
    print()
    print(
        "| row | failures | actual below v | actual above u | above omega1 | "
        "inside interval | phase defect nG q50/q90/top |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|")
    for row in sorted({record.row for record in records}):
        selected = [record for record in records if record.row == row]
        counts = {
            label: 0
            for label in (
                "actual_below_v",
                "actual_above_u",
                "actual_above_omega1",
                "actual_inside_interval",
            )
        }
        for record in selected:
            counts[record.interval_class] = counts.get(record.interval_class, 0) + 1
        print(
            f"| ({row[0]},{row[1]}) | {len(selected)} | "
            f"{counts.get('actual_below_v', 0)} | {counts.get('actual_above_u', 0)} | "
            f"{counts.get('actual_above_omega1', 0)} | {counts.get('actual_inside_interval', 0)} | "
            f"{profile([record.actual_defect_phase_scaled_n for record in selected])} |"
        )
    print()
    print("Worst inside-interval records:")
    inside = [record for record in records if record.interval_class == "actual_inside_interval"]
    for record in sorted(inside, key=lambda item: item.actual_defect_phase_scaled_n)[:12]:
        print(
            f"- row=({record.row[0]},{record.row[1]}) start={record.start} r={record.phase} "
            f"nG_phase={fmt(record.actual_defect_phase_scaled_n)} "
            f"nG_actual={fmt(record.centered_scaled_n)} "
            f"a-lambda={fmt(record.actual_minus_lambda_over_ab_floor)} "
            f"a-v={fmt(record.actual_minus_v_e_over_ab_floor)} "
            f"u-a={fmt(record.u_e_minus_actual_over_ab_floor)} "
            f"omega1-a={fmt(record.omega1_minus_actual_over_ab_floor)}"
        )


def main() -> None:
    """Run the classifier."""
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
