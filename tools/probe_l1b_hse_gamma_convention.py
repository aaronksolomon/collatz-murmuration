"""Audit Gamma/sign conventions for the L1B HSE two-gap barrier."""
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
from tools.probe_l1b_hse_failure_classifier import (
    lower_bound_for_phase,
    upper_bound_for_phase,
)
from tools.probe_l1b_hse_interval import _centered_negative_ab_defect


@dataclass(frozen=True)
class GammaConventionRecord:
    """One phase-level convention audit."""

    length: int
    odd_steps: int
    start: int
    phase: int
    centered_scaled_n: float
    delta_over_ab_floor: float | None
    code_gamma_min_over_ab_floor_sq: float | None
    prompt_gamma_min_over_ab_floor_sq: float | None
    margin_max_over_ab_floor: float | None
    code_sign_matches_delta: int
    prompt_sign_matches_delta: int
    margin_sign_matches_delta: int
    code_minus_prompt_gap_over_ab_floor_sq: float | None
    code_l: int | None
    code_s: int | None
    prompt_l: int | None
    prompt_s: int | None
    margin_l: int | None
    margin_s: int | None
    quadrant: str
    word: str


def _sign(value: Fraction | None) -> int | None:
    if value is None:
        return None
    if value > 0:
        return 1
    if value < 0:
        return -1
    return 0


def _classify(delta: Fraction | None, omega: Fraction | None) -> str:
    if omega is None:
        return "no_higher_coeff"
    if delta is None:
        return "no_lower_coeff"
    if omega <= 0 and delta > 0:
        return "forbidden"
    if omega <= 0:
        return "right_viable_barrier"
    if delta > 0:
        return "right_negative_left_fails"
    return "right_negative_barrier"


def score_row(
    row: dict[str, str],
    *,
    deficit_cap: int,
    floor_gate: Fraction,
    centered_scaled_gate: Fraction,
    upper_gate: Fraction,
) -> tuple[GammaConventionRecord, ...]:
    """Return convention audit records for one low-entry row."""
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
    if profile.floor_coordinate < floor_gate * ab_floor:
        return ()
    suffix_indices = range(suffix_start, suffix_stop)
    suffix_min_x = min(profile.fixed_points[index] for index in suffix_indices)
    if suffix_min_x <= upper_gate * ab_floor:
        return ()

    centered_defect, _ = _centered_negative_ab_defect(profile, ab_profile)
    centered_scaled_n = ratio_to_float(centered_defect, ab_floor) * length
    shadow = tuple(Fraction(value, 1) for value in integer_shadow_values(start, word)[:-1])
    coeffs = prefix_multipliers(word)[:-1]
    theta = tuple(value / coeff for value, coeff in zip(shadow, coeffs, strict=True))
    ab_heights = tuple(value - ab_floor for value in ab_profile.fixed_points)
    alpha = tuple(value / ab_floor for value in ab_heights)
    epsilon = centered_scaled_gate / length
    clipped = tuple(max(Fraction(0), value - epsilon * ab_floor) for value in ab_heights)
    admissible_phases = tuple(index for index, value in enumerate(alpha) if value <= epsilon)
    actual_a = Fraction(terminal - start, 1) / (1 - profile.linear_part)

    records: list[GammaConventionRecord] = []
    for phase in admissible_phases:
        lower = lower_bound_for_phase(
            phase=phase,
            shadow=shadow,
            coeffs=coeffs,
            targets=clipped,
        )
        upper = upper_bound_for_phase(
            phase=phase,
            shadow=shadow,
            coeffs=coeffs,
            targets=clipped,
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

        code_min: tuple[Fraction, int, int] | None = None
        prompt_min: tuple[Fraction, int, int] | None = None
        margin_max: tuple[Fraction, int, int] | None = None
        if delta is not None and upper.witness is not None:
            ell = upper.witness
            suffix = witness_s
            c_gap = coeffs[phase] - coeffs[ell]
            code_value = coeffs[suffix] * c_gap * delta
            prompt_value = code_value - 2 * c_gap * clipped[suffix]
            margin_value = (
                clipped[ell]
                - coeffs[ell] * (theta[ell] - theta[phase])
                + c_gap * (theta[phase] - theta[suffix] + upper_gate * ab_floor / coeffs[suffix])
            )
            code_min = (code_value, ell, suffix)
            prompt_min = (prompt_value, ell, suffix)
            margin_max = (margin_value, ell, suffix)

        delta_sign = _sign(delta)
        code_sign = _sign(None if code_min is None else code_min[0])
        prompt_sign = _sign(None if prompt_min is None else prompt_min[0])
        margin_sign = _sign(None if margin_max is None else -margin_max[0])
        gap = None if code_min is None or prompt_min is None else code_min[0] - prompt_min[0]
        records.append(
            GammaConventionRecord(
                length=length,
                odd_steps=odd_steps,
                start=start,
                phase=phase,
                centered_scaled_n=centered_scaled_n,
                delta_over_ab_floor=None if delta is None else ratio_to_float(delta, ab_floor),
                code_gamma_min_over_ab_floor_sq=None
                if code_min is None
                else float(code_min[0] / (ab_floor * ab_floor)),
                prompt_gamma_min_over_ab_floor_sq=None
                if prompt_min is None
                else float(prompt_min[0] / (ab_floor * ab_floor)),
                margin_max_over_ab_floor=None if margin_max is None else ratio_to_float(margin_max[0], ab_floor),
                code_sign_matches_delta=int(code_sign == delta_sign),
                prompt_sign_matches_delta=int(prompt_sign == delta_sign),
                margin_sign_matches_delta=int(margin_sign == delta_sign),
                code_minus_prompt_gap_over_ab_floor_sq=None if gap is None else float(gap / (ab_floor * ab_floor)),
                code_l=None if code_min is None else code_min[1],
                code_s=None if code_min is None else code_min[2],
                prompt_l=None if prompt_min is None else prompt_min[1],
                prompt_s=None if prompt_min is None else prompt_min[2],
                margin_l=None if margin_max is None else margin_max[1],
                margin_s=None if margin_max is None else margin_max[2],
                quadrant=_classify(delta, omega),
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
) -> tuple[GammaConventionRecord, ...]:
    """Read low-entry CSVs and return convention audit records."""
    records: list[GammaConventionRecord] = []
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


def write_records(path: Path, records: tuple[GammaConventionRecord, ...]) -> None:
    """Write convention records."""
    fields = list(GammaConventionRecord.__dataclass_fields__)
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


def print_summary(records: tuple[GammaConventionRecord, ...]) -> None:
    """Print markdown summary."""
    print("# L1B HSE Gamma Convention Audit")
    print()
    print(f"Phase records: `{len(records)}`")
    print()
    print("| row | phases | code sign ok | prompt sign ok | margin sign ok | gap q50/q90/top |")
    print("|---:|---:|---:|---:|---:|---:|")
    for row in sorted({(record.length, record.odd_steps) for record in records}):
        selected = [record for record in records if (record.length, record.odd_steps) == row]
        print(
            f"| ({row[0]},{row[1]}) | {len(selected)} | "
            f"{sum(record.code_sign_matches_delta for record in selected)} | "
            f"{sum(record.prompt_sign_matches_delta for record in selected)} | "
            f"{sum(record.margin_sign_matches_delta for record in selected)} | "
            f"{quantiles([record.code_minus_prompt_gap_over_ab_floor_sq or 0.0 for record in selected])} |"
        )
    print()
    mismatches = [record for record in records if not record.prompt_sign_matches_delta]
    print(f"Prompt-Gamma sign mismatches: `{len(mismatches)}`")
    for record in mismatches[:8]:
        print(
            f"- row=({record.length},{record.odd_steps}) start={record.start} "
            f"r={record.phase} quadrant={record.quadrant} "
            f"Delta={fmt(record.delta_over_ab_floor)} "
            f"codeG={fmt(record.code_gamma_min_over_ab_floor_sq)} "
            f"promptG={fmt(record.prompt_gamma_min_over_ab_floor_sq)}"
        )


def main() -> None:
    """Run the convention audit."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--low-entry-csv", action="append", type=Path, required=True)
    parser.add_argument("--deficit-cap", type=int, default=24)
    parser.add_argument("--floor-gate", type=str, default="0.15")
    parser.add_argument("--centered-scaled-gate", type=str, default="10")
    parser.add_argument("--upper-gate", type=str, default="0.25")
    parser.add_argument("--record-csv", type=Path)
    args = parser.parse_args()

    records = read_records(
        tuple(args.low_entry_csv),
        deficit_cap=args.deficit_cap,
        floor_gate=Fraction(args.floor_gate),
        centered_scaled_gate=Fraction(args.centered_scaled_gate),
        upper_gate=Fraction(args.upper_gate),
    )
    print_summary(records)
    if args.record_csv is not None:
        write_records(args.record_csv, records)


if __name__ == "__main__":
    main()
