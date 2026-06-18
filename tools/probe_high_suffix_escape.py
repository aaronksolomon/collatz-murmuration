"""Probe the high-suffix escape branch for exact low-entry records.

This reads low-entry language CSVs and scores the integer-shadow identity

    X_t = q_t + A_t * (T(R) - R) / (1 - 3^u / 2^n)

on a suffix window.  The goal is to separate records that supply a Step 4
upper contact from records that might represent a genuine high-suffix escape.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from fractions import Fraction
from math import isfinite, log2
from pathlib import Path
from statistics import median

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile
from collatz.cycles import uniform_ab_parity_vector


@dataclass(frozen=True)
class HighSuffixRecord:
    """One low-entry record scored in integer-shadow coordinates."""

    source_csv: str
    row: tuple[int, int]
    cap_bits: int
    suffix_start: int
    suffix_stop: int
    start: int
    terminal: int
    endpoint_delta: int
    endpoint_delta_over_start: float
    homogeneous_correction_over_ab_floor: float
    closure_k_bits: float
    return_bits: float
    floor_ratio: float
    centered_green_defect: float
    centered_green_scaled_n: float
    global_damage_arg: int
    global_damage_ab_height: float
    global_damage_word_height: float
    global_damage_in_suffix: bool
    suffix_min_x_over_ab_floor: float
    suffix_max_x_over_ab_floor: float
    suffix_min_q_over_ab_floor: float
    suffix_min_correction_over_ab_floor: float
    suffix_damage_max: float
    suffix_damage_arg: int
    suffix_damage_ab_height: float
    suffix_damage_word_height: float
    suffix_argmin_x: int
    pullback_theta_over_ab_floor: float
    pullback_slack_over_ab_floor: float
    pullback_arg: int
    global_pullback_theta_over_ab_floor: float
    global_pullback_slack_over_ab_floor: float
    global_pullback_arg: int
    max_shadow_identity_residual: int
    word: str


def int_log2(value: int) -> float:
    """Return stable log2 for a positive integer."""
    if value <= 0:
        raise ValueError("value must be positive")
    shift = max(0, value.bit_length() - 53)
    return shift + log2(value >> shift)


def fraction_to_float(value: Fraction) -> float:
    """Convert a fraction to float."""
    return value.numerator / value.denominator


def ratio_to_float(value: Fraction, scale: Fraction) -> float:
    """Return ``value / scale`` as a float."""
    if scale <= 0:
        raise ValueError("scale must be positive")
    return fraction_to_float(value / scale)


def bits_for_endpoint_delta(length: int, endpoint_delta: int) -> float:
    """Return closure bits for ``K=-Delta/2^(n-1)``."""
    if endpoint_delta == 0:
        return float("inf")
    return length - 1 - int_log2(abs(endpoint_delta))


def accelerated_step(value: int, bit: int) -> int:
    """Apply one accelerated branch."""
    if bit:
        if value % 2 != 1:
            raise ValueError("odd branch received even value")
        return (3 * value + 1) // 2
    if value % 2:
        raise ValueError("zero branch received odd value")
    return value // 2


def integer_shadow_values(start: int, word: tuple[int, ...]) -> tuple[int, ...]:
    """Return integer values ``q_t`` for ``t=0..n``."""
    value = start
    values = [value]
    for bit in word:
        value = accelerated_step(value, bit)
        values.append(value)
    return tuple(values)


def prefix_multipliers(word: tuple[int, ...]) -> tuple[Fraction, ...]:
    """Return homogeneous branch products ``A_t`` for ``t=0..n``."""
    value = Fraction(1)
    values = [value]
    for bit in word:
        value *= Fraction(3, 2) if bit else Fraction(1, 2)
        values.append(value)
    return tuple(values)


def centered_negative_ab_defect(profile, ab_profile) -> tuple[float, tuple[Fraction, ...]]:
    """Return global centered AB defect and the defect vector."""
    floor = profile.floor_coordinate
    ab_floor = ab_profile.floor_coordinate
    defects = tuple(
        (ab_value - ab_floor) - (value - floor)
        for value, ab_value in zip(profile.fixed_points, ab_profile.fixed_points, strict=True)
    )
    max_defect = max(Fraction(0), *defects)
    return ratio_to_float(max_defect, ab_floor), defects


def parse_word(text: str) -> tuple[int, ...]:
    """Parse a bitstring word."""
    bits = tuple(int(char) for char in text.strip())
    if not bits or any(bit not in {0, 1} for bit in bits):
        raise ValueError("word must be a nonempty bitstring")
    return bits


def score_row(
    row: dict[str, str],
    *,
    source_csv: Path,
    deficit_cap: int,
    floor_gate: float,
    centered_scaled_gate: float,
    analysis_upper_gate: float,
) -> HighSuffixRecord:
    """Score one low-entry CSV row."""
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
    terminal = int(row["terminal"])
    endpoint_delta = terminal - start
    profile = cyclic_cocycle_profile(word)
    ab_profile = cyclic_cocycle_profile(uniform_ab_parity_vector(length, odd_steps))
    ab_floor = ab_profile.floor_coordinate
    floor_ratio = ratio_to_float(profile.floor_coordinate, ab_floor)
    centered_green, defect_vector = centered_negative_ab_defect(profile, ab_profile)

    shadow = integer_shadow_values(start, word)
    multipliers = prefix_multipliers(word)
    delta_gap = 1 - profile.linear_part
    correction = Fraction(endpoint_delta, 1) / delta_gap
    reconstructed = tuple(
        Fraction(value, 1) + multiplier * correction
        for value, multiplier in zip(shadow[:-1], multipliers[:-1], strict=True)
    )
    residuals = tuple(
        fixed - rebuilt
        for fixed, rebuilt in zip(profile.fixed_points, reconstructed, strict=True)
    )
    max_residual = max(abs(value.numerator) for value in residuals)
    if any(value.denominator != 1 for value in residuals):
        raise AssertionError("integer-shadow residual is not integral")

    suffix_indices = range(suffix_start, suffix_stop)
    suffix_x = tuple(profile.fixed_points[index] for index in suffix_indices)
    suffix_q = tuple(Fraction(shadow[index], 1) for index in suffix_indices)
    suffix_correction = tuple(
        multipliers[index] * correction for index in suffix_indices
    )
    suffix_defects = tuple(defect_vector[index] for index in suffix_indices)
    centered_epsilon = centered_scaled_gate / length
    homogeneous_correction_over_ab_floor = ratio_to_float(correction, ab_floor)
    pullback_terms = tuple(
        (
            max(
                analysis_upper_gate,
                floor_gate
                + ratio_to_float(ab_profile.fixed_points[index] - ab_floor, ab_floor)
                - centered_epsilon,
            )
            - ratio_to_float(Fraction(shadow[index], 1), ab_floor)
        )
        / fraction_to_float(multipliers[index])
        for index in suffix_indices
    )
    pullback_arg, pullback_theta = max(
        zip(suffix_indices, pullback_terms, strict=True),
        key=lambda item: item[1],
    )
    global_pullback_terms = tuple(
        (
            floor_gate
            + ratio_to_float(ab_profile.fixed_points[index] - ab_floor, ab_floor)
            - centered_epsilon
            - ratio_to_float(Fraction(shadow[index], 1), ab_floor)
        )
        / fraction_to_float(multipliers[index])
        for index in range(length)
    )
    global_pullback_arg, global_pullback_theta = max(
        enumerate(global_pullback_terms),
        key=lambda item: item[1],
    )
    global_damage_index, global_damage = max(
        enumerate(defect_vector),
        key=lambda item: item[1],
    )
    damage_index, damage = max(
        zip(suffix_indices, suffix_defects, strict=True),
        key=lambda item: item[1],
    )
    min_x_index, min_x = min(
        zip(suffix_indices, suffix_x, strict=True),
        key=lambda item: item[1],
    )
    word_floor = profile.floor_coordinate
    return HighSuffixRecord(
        source_csv=str(source_csv),
        row=(length, odd_steps),
        cap_bits=cap_bits,
        suffix_start=suffix_start,
        suffix_stop=suffix_stop,
        start=start,
        terminal=terminal,
        endpoint_delta=endpoint_delta,
        endpoint_delta_over_start=endpoint_delta / start,
        homogeneous_correction_over_ab_floor=homogeneous_correction_over_ab_floor,
        closure_k_bits=bits_for_endpoint_delta(length, endpoint_delta),
        return_bits=float(row["return_bits"]),
        floor_ratio=floor_ratio,
        centered_green_defect=centered_green,
        centered_green_scaled_n=centered_green * length,
        global_damage_arg=global_damage_index,
        global_damage_ab_height=ratio_to_float(
            ab_profile.fixed_points[global_damage_index] - ab_floor,
            ab_floor,
        ),
        global_damage_word_height=ratio_to_float(
            profile.fixed_points[global_damage_index] - word_floor,
            ab_floor,
        ),
        global_damage_in_suffix=suffix_start <= global_damage_index < suffix_stop,
        suffix_min_x_over_ab_floor=ratio_to_float(min_x, ab_floor),
        suffix_max_x_over_ab_floor=ratio_to_float(max(suffix_x), ab_floor),
        suffix_min_q_over_ab_floor=ratio_to_float(min(suffix_q), ab_floor),
        suffix_min_correction_over_ab_floor=ratio_to_float(min(suffix_correction), ab_floor),
        suffix_damage_max=ratio_to_float(max(Fraction(0), damage), ab_floor),
        suffix_damage_arg=damage_index,
        suffix_damage_ab_height=ratio_to_float(
            ab_profile.fixed_points[damage_index] - ab_floor,
            ab_floor,
        ),
        suffix_damage_word_height=ratio_to_float(
            profile.fixed_points[damage_index] - word_floor,
            ab_floor,
        ),
        suffix_argmin_x=min_x_index,
        pullback_theta_over_ab_floor=pullback_theta,
        pullback_slack_over_ab_floor=homogeneous_correction_over_ab_floor - pullback_theta,
        pullback_arg=pullback_arg,
        global_pullback_theta_over_ab_floor=global_pullback_theta,
        global_pullback_slack_over_ab_floor=homogeneous_correction_over_ab_floor
        - global_pullback_theta,
        global_pullback_arg=global_pullback_arg,
        max_shadow_identity_residual=max_residual,
        word=row["word"],
    )


def read_records(
    paths: tuple[Path, ...],
    *,
    deficit_cap: int,
    floor_gate: float,
    centered_scaled_gate: float,
    analysis_upper_gate: float,
) -> tuple[HighSuffixRecord, ...]:
    """Read and score low-entry CSV paths."""
    records: list[HighSuffixRecord] = []
    for path in paths:
        with path.open() as handle:
            for row in csv.DictReader(handle):
                records.append(
                    score_row(
                        row,
                        source_csv=path,
                        deficit_cap=deficit_cap,
                        floor_gate=floor_gate,
                        centered_scaled_gate=centered_scaled_gate,
                        analysis_upper_gate=analysis_upper_gate,
                    )
                )
    return tuple(records)


def finite_quantile(values: tuple[float, ...], fraction: float) -> float:
    """Return finite nearest-rank quantile."""
    finite = sorted(value for value in values if isfinite(value))
    if not finite:
        return float("nan")
    return finite[round(fraction * (len(finite) - 1))]


def profile(values: tuple[float, ...]) -> tuple[float, float, float]:
    """Return q50/q90/top."""
    finite = tuple(value for value in values if isfinite(value))
    if not finite:
        return (float("nan"), float("nan"), float("nan"))
    return median(finite), finite_quantile(finite, 0.9), max(finite)


def fmt(value: float) -> str:
    """Format compact float."""
    if not isfinite(value):
        return "-"
    if abs(value) >= 100:
        return f"{value:.2f}"
    if abs(value) >= 10:
        return f"{value:.3f}"
    return f"{value:.4f}"


def fmt_profile(values: tuple[float, float, float]) -> str:
    """Format q50/q90/top profile."""
    return "/".join(fmt(value) for value in values)


def write_records(path: Path, records: tuple[HighSuffixRecord, ...]) -> None:
    """Write scored records."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "source_csv",
        "length",
        "odd_steps",
        "cap_bits",
        "suffix_start",
        "suffix_stop",
        "start",
        "terminal",
        "endpoint_delta",
        "endpoint_delta_over_start",
        "homogeneous_correction_over_ab_floor",
        "closure_k_bits",
        "return_bits",
        "floor_ratio",
        "centered_green_defect",
        "centered_green_scaled_n",
        "global_damage_arg",
        "global_damage_ab_height",
        "global_damage_word_height",
        "global_damage_in_suffix",
        "suffix_min_x_over_ab_floor",
        "suffix_max_x_over_ab_floor",
        "suffix_min_q_over_ab_floor",
        "suffix_min_correction_over_ab_floor",
        "suffix_damage_max",
        "suffix_damage_arg",
        "suffix_damage_ab_height",
        "suffix_damage_word_height",
        "suffix_argmin_x",
        "pullback_theta_over_ab_floor",
        "pullback_slack_over_ab_floor",
        "pullback_arg",
        "global_pullback_theta_over_ab_floor",
        "global_pullback_slack_over_ab_floor",
        "global_pullback_arg",
        "max_shadow_identity_residual",
        "word",
    ]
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
                    record.terminal,
                    record.endpoint_delta,
                    f"{record.endpoint_delta_over_start:.17g}",
                    f"{record.homogeneous_correction_over_ab_floor:.17g}",
                    f"{record.closure_k_bits:.17g}",
                    f"{record.return_bits:.17g}",
                    f"{record.floor_ratio:.17g}",
                    f"{record.centered_green_defect:.17g}",
                    f"{record.centered_green_scaled_n:.17g}",
                    record.global_damage_arg,
                    f"{record.global_damage_ab_height:.17g}",
                    f"{record.global_damage_word_height:.17g}",
                    int(record.global_damage_in_suffix),
                    f"{record.suffix_min_x_over_ab_floor:.17g}",
                    f"{record.suffix_max_x_over_ab_floor:.17g}",
                    f"{record.suffix_min_q_over_ab_floor:.17g}",
                    f"{record.suffix_min_correction_over_ab_floor:.17g}",
                    f"{record.suffix_damage_max:.17g}",
                    record.suffix_damage_arg,
                    f"{record.suffix_damage_ab_height:.17g}",
                    f"{record.suffix_damage_word_height:.17g}",
                    record.suffix_argmin_x,
                    f"{record.pullback_theta_over_ab_floor:.17g}",
                    f"{record.pullback_slack_over_ab_floor:.17g}",
                    record.pullback_arg,
                    f"{record.global_pullback_theta_over_ab_floor:.17g}",
                    f"{record.global_pullback_slack_over_ab_floor:.17g}",
                    record.global_pullback_arg,
                    record.max_shadow_identity_residual,
                    record.word,
                )
            )


def print_summary(
    records: tuple[HighSuffixRecord, ...],
    *,
    upper_gates: tuple[float, ...],
    floor_gate: float,
    centered_scaled_gate: float,
) -> None:
    """Print high-suffix escape summary."""
    print("# High-Suffix Escape Probe")
    print()
    print(
        "| row | count | floor q50/q90/top | nG q50/q90/top | "
        "suffix min X q50/q90/top | suffix damage q50/q90/top | "
        "suffix slack q50/q90/top | global slack q50/q90/top | "
        "global damage in suffix | delta signs |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for row in sorted({record.row for record in records}):
        selected = tuple(record for record in records if record.row == row)
        signs = (
            sum(1 for record in selected if record.endpoint_delta < 0),
            sum(1 for record in selected if record.endpoint_delta == 0),
            sum(1 for record in selected if record.endpoint_delta > 0),
        )
        damage_in_suffix = sum(1 for record in selected if record.global_damage_in_suffix)
        print(
            f"| ({row[0]},{row[1]}) | {len(selected)} | "
            f"{fmt_profile(profile(tuple(r.floor_ratio for r in selected)))} | "
            f"{fmt_profile(profile(tuple(r.centered_green_scaled_n for r in selected)))} | "
            f"{fmt_profile(profile(tuple(r.suffix_min_x_over_ab_floor for r in selected)))} | "
            f"{fmt_profile(profile(tuple(r.suffix_damage_max for r in selected)))} | "
            f"{fmt_profile(profile(tuple(r.pullback_slack_over_ab_floor for r in selected)))} | "
            f"{fmt_profile(profile(tuple(r.global_pullback_slack_over_ab_floor for r in selected)))} | "
            f"{damage_in_suffix}/{len(selected)} | "
            f"-/0/+ = {signs[0]}/{signs[1]}/{signs[2]} |"
        )

    print()
    print(
        "| upper gate U | high suffix | high suffix + floor gate | "
        "high suffix + floor + centered gate | best floor in high suffix | "
        "best nG in high suffix |"
    )
    print("|---:|---:|---:|---:|---:|---:|")
    for upper_gate in upper_gates:
        high_suffix = tuple(
            record for record in records if record.suffix_min_x_over_ab_floor > upper_gate
        )
        high_floor = tuple(record for record in high_suffix if record.floor_ratio >= floor_gate)
        centered = tuple(
            record
            for record in high_floor
            if record.centered_green_scaled_n <= centered_scaled_gate
        )
        best_floor = max((record.floor_ratio for record in high_suffix), default=float("nan"))
        best_centered = min(
            (record.centered_green_scaled_n for record in high_suffix),
            default=float("nan"),
        )
        print(
            f"| {upper_gate:g} | {len(high_suffix)} | {len(high_floor)} | "
            f"{len(centered)} | {fmt(best_floor)} | {fmt(best_centered)} |"
        )

    print()
    print("Top high-suffix candidates by floor, then low centered damage:")
    ranked = sorted(
        records,
        key=lambda record: (
            -record.suffix_min_x_over_ab_floor,
            -record.floor_ratio,
            record.centered_green_scaled_n,
        ),
    )[:10]
    for record in ranked:
        print(
            f"- row=({record.row[0]},{record.row[1]}) "
            f"start={record.start} suffix_min={fmt(record.suffix_min_x_over_ab_floor)} "
            f"floor={fmt(record.floor_ratio)} nG={fmt(record.centered_green_scaled_n)} "
            f"suffix_damage={fmt(record.suffix_damage_max)} "
            f"Delta/R={fmt(record.endpoint_delta_over_start)}"
        )


def main() -> None:
    """Run the probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--low-entry-csv", action="append", type=Path, required=True)
    parser.add_argument("--deficit-cap", type=int, default=24)
    parser.add_argument("--upper-gate", action="append", type=float)
    parser.add_argument("--analysis-upper-gate", type=float, default=1.0)
    parser.add_argument("--floor-gate", type=float, default=0.15)
    parser.add_argument("--centered-scaled-gate", type=float, default=10.0)
    parser.add_argument("--record-csv", type=Path)
    args = parser.parse_args()

    records = read_records(
        tuple(args.low_entry_csv),
        deficit_cap=args.deficit_cap,
        floor_gate=args.floor_gate,
        centered_scaled_gate=args.centered_scaled_gate,
        analysis_upper_gate=args.analysis_upper_gate,
    )
    print_summary(
        records,
        upper_gates=tuple(args.upper_gate or (0.2, 0.5, 1.0, 2.0, 5.0)),
        floor_gate=args.floor_gate,
        centered_scaled_gate=args.centered_scaled_gate,
    )
    if args.record_csv is not None:
        write_records(args.record_csv, records)


if __name__ == "__main__":
    main()
