"""Probe coefficient-descent witnesses for L1B high-suffix escape."""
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
class UpperBound:
    """One fixed-phase upper-bound witness."""

    value: Fraction | None
    witness: int | None
    zero_obstruction: bool
    no_lower_coeff_witness: bool


@dataclass(frozen=True)
class DescentRecord:
    """One candidate minimum phase in the HSE descent certificate."""

    source_csv: str
    row: tuple[int, int]
    cap_bits: int
    suffix_start: int
    suffix_stop: int
    start: int
    floor_ratio: float
    centered_scaled_n: float
    suffix_min_x_over_ab_floor: float
    phase: int
    alpha_phase: float
    lambda_m_over_ab_floor: float
    lambda_arg: int
    u_e_over_ab_floor: float | None
    u0_over_ab_floor: float | None
    margin_e_over_ab_floor: float | None
    margin0_over_ab_floor: float | None
    witness_t_e: int | None
    witness_t0: int | None
    zero_obstruction_e: bool
    zero_obstruction0: bool
    no_lower_coeff_witness: bool
    coeff_r_minus_min: float
    coeff_spread: float
    coeff_r: float
    word: str


def _fmt(value: float | None) -> str:
    if value is None or not isfinite(value):
        return "-"
    if abs(value) >= 100:
        return f"{value:.2f}"
    if abs(value) >= 10:
        return f"{value:.3f}"
    return f"{value:.5f}"


def _profile(values: list[float]) -> str:
    finite = sorted(value for value in values if isfinite(value))
    if not finite:
        return "-/-/-"
    return "/".join(
        _fmt(value)
        for value in (
            median(finite),
            finite[round(0.9 * (len(finite) - 1))],
            finite[-1],
        )
    )


def upper_bound_for_phase(
    *,
    phase: int,
    shadow: tuple[Fraction, ...],
    coeffs: tuple[Fraction, ...],
    lower_targets: tuple[Fraction, ...],
) -> UpperBound:
    """Return U_r and witness t for one clipped lower-target vector."""
    candidates: list[tuple[Fraction, int]] = []
    zero_obstruction = False
    for index in range(len(shadow)):
        delta_c = coeffs[index] - coeffs[phase]
        rhs = lower_targets[index] - (shadow[index] - shadow[phase])
        if delta_c == 0:
            zero_obstruction = zero_obstruction or rhs > 0
        elif delta_c < 0:
            candidates.append((rhs / delta_c, index))

    if not candidates:
        return UpperBound(
            value=None,
            witness=None,
            zero_obstruction=zero_obstruction,
            no_lower_coeff_witness=True,
        )
    value, witness = min(candidates, key=lambda item: item[0])
    return UpperBound(
        value=value,
        witness=witness,
        zero_obstruction=zero_obstruction,
        no_lower_coeff_witness=False,
    )


def score_row(
    row: dict[str, str],
    *,
    source_csv: Path,
    deficit_cap: int,
    floor_gate: Fraction,
    centered_scaled_gate: Fraction,
    upper_gate: Fraction,
) -> tuple[DescentRecord, ...]:
    """Return descent records for one HSE row."""
    word = parse_word(row["word"])
    length = int(row["length"])
    odd_steps = int(row["odd_steps"])
    cap_bits = int(row["cap_bits"])
    if (length, odd_steps) != (len(word), sum(word)):
        raise ValueError("word row does not match length/odd_steps fields")

    suffix_start = cap_bits
    suffix_stop = length - deficit_cap
    if suffix_start >= suffix_stop:
        raise ValueError("suffix window is empty; reduce cap or deficit")

    start = int(row["start"])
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
    clipped0 = alpha_heights
    admissible_phases = tuple(index for index, value in enumerate(alpha) if value <= e)

    lambda_m, lambda_arg = max(
        (
            ((upper_gate * ab_floor - shadow[index]) / coeffs[index], index)
            for index in suffix_indices
        ),
        key=lambda item: item[0],
    )
    min_coeff = min(coeffs)
    max_coeff = max(coeffs)
    records: list[DescentRecord] = []
    for phase in admissible_phases:
        upper_e = upper_bound_for_phase(
            phase=phase,
            shadow=shadow,
            coeffs=coeffs,
            lower_targets=clipped_e,
        )
        upper0 = upper_bound_for_phase(
            phase=phase,
            shadow=shadow,
            coeffs=coeffs,
            lower_targets=clipped0,
        )
        margin_e = None if upper_e.value is None else lambda_m - upper_e.value
        margin0 = None if upper0.value is None else lambda_m - upper0.value
        records.append(
            DescentRecord(
                source_csv=str(source_csv),
                row=(length, odd_steps),
                cap_bits=cap_bits,
                suffix_start=suffix_start,
                suffix_stop=suffix_stop,
                start=start,
                floor_ratio=floor_ratio,
                centered_scaled_n=centered_scaled_n,
                suffix_min_x_over_ab_floor=suffix_min_ratio,
                phase=phase,
                alpha_phase=ratio_to_float(alpha_heights[phase], ab_floor),
                lambda_m_over_ab_floor=ratio_to_float(lambda_m, ab_floor),
                lambda_arg=lambda_arg,
                u_e_over_ab_floor=None
                if upper_e.value is None
                else ratio_to_float(upper_e.value, ab_floor),
                u0_over_ab_floor=None
                if upper0.value is None
                else ratio_to_float(upper0.value, ab_floor),
                margin_e_over_ab_floor=None
                if margin_e is None
                else ratio_to_float(margin_e, ab_floor),
                margin0_over_ab_floor=None
                if margin0 is None
                else ratio_to_float(margin0, ab_floor),
                witness_t_e=upper_e.witness,
                witness_t0=upper0.witness,
                zero_obstruction_e=upper_e.zero_obstruction,
                zero_obstruction0=upper0.zero_obstruction,
                no_lower_coeff_witness=upper_e.no_lower_coeff_witness,
                coeff_r_minus_min=float(coeffs[phase] - min_coeff),
                coeff_spread=float(max_coeff - min_coeff),
                coeff_r=float(coeffs[phase]),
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
) -> tuple[DescentRecord, ...]:
    """Read low-entry CSVs and emit descent records."""
    records: list[DescentRecord] = []
    for path in paths:
        with path.open() as handle:
            for row in csv.DictReader(handle):
                records.extend(
                    score_row(
                        row,
                        source_csv=path,
                        deficit_cap=deficit_cap,
                        floor_gate=floor_gate,
                        centered_scaled_gate=centered_scaled_gate,
                        upper_gate=upper_gate,
                    )
                )
    return tuple(records)


def write_records(path: Path, records: tuple[DescentRecord, ...]) -> None:
    """Write phase-level descent records."""
    fields = [
        "source_csv",
        "length",
        "odd_steps",
        "cap_bits",
        "suffix_start",
        "suffix_stop",
        "start",
        "floor_ratio",
        "centered_scaled_n",
        "suffix_min_x_over_ab_floor",
        "phase",
        "alpha_phase",
        "lambda_m_over_ab_floor",
        "lambda_arg",
        "u_e_over_ab_floor",
        "u0_over_ab_floor",
        "margin_e_over_ab_floor",
        "margin0_over_ab_floor",
        "witness_t_e",
        "witness_t0",
        "zero_obstruction_e",
        "zero_obstruction0",
        "no_lower_coeff_witness",
        "coeff_r_minus_min",
        "coeff_spread",
        "coeff_r",
        "word",
    ]
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for record in records:
            writer.writerow(
                (
                    record.source_csv,
                    record.row[0],
                    record.row[1],
                    record.cap_bits,
                    record.suffix_start,
                    record.suffix_stop,
                    record.start,
                    f"{record.floor_ratio:.17g}",
                    f"{record.centered_scaled_n:.17g}",
                    f"{record.suffix_min_x_over_ab_floor:.17g}",
                    record.phase,
                    f"{record.alpha_phase:.17g}",
                    f"{record.lambda_m_over_ab_floor:.17g}",
                    record.lambda_arg,
                    "" if record.u_e_over_ab_floor is None else f"{record.u_e_over_ab_floor:.17g}",
                    "" if record.u0_over_ab_floor is None else f"{record.u0_over_ab_floor:.17g}",
                    ""
                    if record.margin_e_over_ab_floor is None
                    else f"{record.margin_e_over_ab_floor:.17g}",
                    ""
                    if record.margin0_over_ab_floor is None
                    else f"{record.margin0_over_ab_floor:.17g}",
                    "" if record.witness_t_e is None else record.witness_t_e,
                    "" if record.witness_t0 is None else record.witness_t0,
                    int(record.zero_obstruction_e),
                    int(record.zero_obstruction0),
                    int(record.no_lower_coeff_witness),
                    f"{record.coeff_r_minus_min:.17g}",
                    f"{record.coeff_spread:.17g}",
                    f"{record.coeff_r:.17g}",
                    record.word,
                )
            )


def print_summary(
    records: tuple[DescentRecord, ...],
    *,
    floor_gate: float,
    centered_scaled_gate: float,
    upper_gate: float,
) -> None:
    """Print markdown summary for descent records."""
    starts = {(record.row, record.start) for record in records}
    print("# L1B HSE Coefficient-Descent Probe")
    print()
    print(
        f"Parameters: floor gate `{floor_gate:g}`, high suffix gate `M={upper_gate:g}`, "
        f"admissible phases `h_A/m_A <= {centered_scaled_gate:g}/n`."
    )
    print()
    print(
        "| row | HSE floor records | phase records | cert Ue<=Lambda | cert U0<=Lambda | "
        "zero obs | no lower coeff | margin_e q50/q90/top | margin0 q50/q90/top | d_r min/q50/top |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for row in sorted({record.row for record in records}):
        selected = [record for record in records if record.row == row]
        selected_starts = {(record.row, record.start) for record in selected}
        margin_e = [
            record.margin_e_over_ab_floor
            for record in selected
            if record.margin_e_over_ab_floor is not None
        ]
        margin0 = [
            record.margin0_over_ab_floor
            for record in selected
            if record.margin0_over_ab_floor is not None
        ]
        cert_e = [
            record
            for record in selected
            if record.zero_obstruction_e
            or (
                record.margin_e_over_ab_floor is not None
                and record.margin_e_over_ab_floor >= 0
            )
        ]
        cert0 = [
            record
            for record in selected
            if record.zero_obstruction0
            or (
                record.margin0_over_ab_floor is not None
                and record.margin0_over_ab_floor >= 0
            )
        ]
        print(
            f"| ({row[0]},{row[1]}) | {len(selected_starts)} | {len(selected)} | "
            f"{len(cert_e)} | {len(cert0)} | "
            f"{sum(record.zero_obstruction_e for record in selected)} | "
            f"{sum(record.no_lower_coeff_witness for record in selected)} | "
            f"{_profile(margin_e)} | {_profile(margin0)} | "
            f"{_profile([record.coeff_r_minus_min for record in selected])} |"
        )
    print()
    print(f"Total HSE floor records: `{len(starts)}`")
    print(f"Total phase records: `{len(records)}`")
    failures = [
        record
        for record in records
        if not record.zero_obstruction_e
        and (
            record.margin_e_over_ab_floor is None
            or record.margin_e_over_ab_floor < 0
        )
    ]
    print(f"Uncertified phase records at e=gate: `{len(failures)}`")
    print()
    print("Worst uncertified/descent margins:")
    for record in sorted(
        failures,
        key=lambda item: (
            float("inf")
            if item.margin_e_over_ab_floor is None
            else item.margin_e_over_ab_floor,
            item.centered_scaled_n,
        ),
    )[:12]:
        print(
            f"- row=({record.row[0]},{record.row[1]}) start={record.start} "
            f"r={record.phase} lambda_arg={record.lambda_arg} "
            f"t={record.witness_t_e if record.witness_t_e is not None else '-'} "
            f"margin_e={_fmt(record.margin_e_over_ab_floor)} "
            f"nG={_fmt(record.centered_scaled_n)} "
            f"suffix_min={_fmt(record.suffix_min_x_over_ab_floor)} "
            f"d_r={_fmt(record.coeff_r_minus_min)} "
            f"no_lower={int(record.no_lower_coeff_witness)}"
        )


def main() -> None:
    """Run the descent probe."""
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
    print_summary(
        records,
        floor_gate=args.floor_gate,
        centered_scaled_gate=args.centered_scaled_gate,
        upper_gate=args.upper_gate,
    )
    if args.record_csv is not None:
        write_records(args.record_csv, records)


if __name__ == "__main__":
    main()
