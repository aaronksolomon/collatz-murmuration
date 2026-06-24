"""Probe the corrected-profile barrier for L1B HSE phase records."""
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
class BarrierRecord:
    """One phase-level corrected-profile barrier check."""

    length: int
    odd_steps: int
    start: int
    phase: int
    floor_ratio: float
    centered_scaled_n: float
    suffix_min_x_over_ab_floor: float
    actual_a_over_ab_floor: float
    lambda_over_ab_floor: float
    eta_over_ab_floor: float
    v_e_over_ab_floor: float | None
    u_e_over_ab_floor: float | None
    mu_plus_over_ab_floor: float | None
    mu_minus_over_ab_floor: float | None
    barrier_margin_over_ab_floor: float | None
    barrier_class: str
    lower_witness: int | None
    upper_witness: int | None
    lambda_witness: int
    word: str


def barrier_class(
    *,
    mu_plus: Fraction | None,
    mu_minus: Fraction | None,
    eta: Fraction,
) -> str:
    """Classify the barrier implication at a phase."""
    if mu_plus is None:
        return "no_higher_coeff"
    if mu_plus < 0:
        return "right_negative_slack"
    if mu_minus is None:
        return "barrier_fails_no_lower"
    if mu_minus + eta <= 0:
        return "barrier_holds"
    return "barrier_fails_positive_margin"


def score_row(
    row: dict[str, str],
    *,
    deficit_cap: int,
    floor_gate: Fraction,
    centered_scaled_gate: Fraction,
    upper_gate: Fraction,
) -> tuple[BarrierRecord, ...]:
    """Return barrier records for one HSE/floor row."""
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
    actual_a = Fraction(terminal - start, 1) / (1 - profile.linear_part)
    eta = actual_a - lambda_m

    records: list[BarrierRecord] = []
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
        mu_plus = None if lower.value is None else actual_a - lower.value
        mu_minus = None if upper.value is None else upper.value - actual_a
        margin = None if mu_minus is None else mu_minus + eta
        records.append(
            BarrierRecord(
                length=length,
                odd_steps=odd_steps,
                start=start,
                phase=phase,
                floor_ratio=floor_ratio,
                centered_scaled_n=centered_scaled_n,
                suffix_min_x_over_ab_floor=suffix_min_ratio,
                actual_a_over_ab_floor=ratio_to_float(actual_a, ab_floor),
                lambda_over_ab_floor=ratio_to_float(lambda_m, ab_floor),
                eta_over_ab_floor=ratio_to_float(eta, ab_floor),
                v_e_over_ab_floor=None
                if lower.value is None
                else ratio_to_float(lower.value, ab_floor),
                u_e_over_ab_floor=None
                if upper.value is None
                else ratio_to_float(upper.value, ab_floor),
                mu_plus_over_ab_floor=None
                if mu_plus is None
                else ratio_to_float(mu_plus, ab_floor),
                mu_minus_over_ab_floor=None
                if mu_minus is None
                else ratio_to_float(mu_minus, ab_floor),
                barrier_margin_over_ab_floor=None
                if margin is None
                else ratio_to_float(margin, ab_floor),
                barrier_class=barrier_class(
                    mu_plus=mu_plus,
                    mu_minus=mu_minus,
                    eta=eta,
                ),
                lower_witness=lower.witness,
                upper_witness=upper.witness,
                lambda_witness=lambda_witness,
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
) -> tuple[BarrierRecord, ...]:
    """Read low-entry CSVs and check barrier records."""
    records: list[BarrierRecord] = []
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


def write_records(path: Path, records: tuple[BarrierRecord, ...]) -> None:
    """Write barrier records."""
    fields = list(BarrierRecord.__dataclass_fields__)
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


def print_summary(records: tuple[BarrierRecord, ...]) -> None:
    """Print markdown summary."""
    print("# L1B HSE Corrected-Profile Barrier Probe")
    print()
    print(f"Phase records: `{len(records)}`")
    print()
    print("| row | phases | right negative | barrier holds | barrier failures | no higher | margin q50/q90/top |")
    print("|---:|---:|---:|---:|---:|---:|---:|")
    for row in sorted({(record.length, record.odd_steps) for record in records}):
        selected = [
            record
            for record in records
            if (record.length, record.odd_steps) == row
        ]
        counts = {}
        for record in selected:
            counts[record.barrier_class] = counts.get(record.barrier_class, 0) + 1
        margins = [
            record.barrier_margin_over_ab_floor
            for record in selected
            if record.barrier_margin_over_ab_floor is not None
        ]
        print(
            f"| ({row[0]},{row[1]}) | {len(selected)} | "
            f"{counts.get('right_negative_slack', 0)} | "
            f"{counts.get('barrier_holds', 0)} | "
            f"{counts.get('barrier_fails_positive_margin', 0) + counts.get('barrier_fails_no_lower', 0)} | "
            f"{counts.get('no_higher_coeff', 0)} | "
            f"{profile(margins)} |"
        )
    print()
    failures = [
        record
        for record in records
        if record.barrier_class.startswith("barrier_fails")
    ]
    print(f"Barrier failures: `{len(failures)}`")
    for record in sorted(
        failures,
        key=lambda item: (
            -inf
            if item.barrier_margin_over_ab_floor is None
            else item.barrier_margin_over_ab_floor
        ),
        reverse=True,
    )[:12]:
        print(
            f"- row=({record.length},{record.odd_steps}) start={record.start} "
            f"r={record.phase} class={record.barrier_class} "
            f"B={fmt(record.barrier_margin_over_ab_floor)} "
            f"mu+={fmt(record.mu_plus_over_ab_floor)} "
            f"mu-={fmt(record.mu_minus_over_ab_floor)} "
            f"eta={fmt(record.eta_over_ab_floor)} "
            f"nG={fmt(record.centered_scaled_n)}"
        )


def main() -> None:
    """Run the barrier probe."""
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
