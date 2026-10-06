"""Audit exact AB-ridge threshold reductions for L1B HSE records."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from math import isfinite
from pathlib import Path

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
class RidgeThresholdRecord:
    """One exact ridge-threshold audit row."""

    length: int
    odd_steps: int
    start: int
    cap_bits: int
    suffix_stop: int
    floor_ratio: float
    suffix_min_x_over_ab_floor: float
    alpha_over_ab_floor: float
    alpha_minus_sj: float
    max_theta_phase: int
    max_theta_is_ridge: int
    max_theta_over_ab_floor: float
    max_ridge_theta_phase: int
    max_ridge_theta_over_ab_floor: float
    theta_gap_scaled_n: float
    max_f_phase: int
    max_f_is_ridge: int
    max_f_scaled_n: float
    max_ridge_f_phase: int
    max_ridge_f_scaled_n: float
    positive_f_count: int
    positive_ridge_f_count: int
    hse_ridge_family_count: int
    hse_ridge_active_phase: int
    hse_ridge_active_rank: int
    hse_ridge_active_value: float
    witness_phase: int
    witness_is_ridge: int
    witness_ab_height_rank: int
    word: str


def _fmt(value: float | int | None) -> str:
    if value is None:
        return "-"
    if isinstance(value, int):
        return str(value)
    if not isfinite(value):
        return "-"
    if abs(value) >= 100:
        return f"{value:.2f}"
    if abs(value) >= 10:
        return f"{value:.3f}"
    return f"{value:.6f}"


def _quantile(values: list[float], fraction: float) -> float:
    finite = sorted(value for value in values if isfinite(value))
    if not finite:
        return float("nan")
    return finite[round(fraction * (len(finite) - 1))]


def _ridge_phases(ab_word: tuple[int, ...], ab_heights: tuple[Fraction, ...]) -> set[int]:
    """Return AB local maxima, cross-checking the block-end description."""
    local_max = {
        phase
        for phase in range(len(ab_word))
        if ab_heights[phase] >= ab_heights[(phase - 1) % len(ab_word)]
        and ab_heights[phase] >= ab_heights[(phase + 1) % len(ab_word)]
    }
    block_ends = {phase for phase, bit in enumerate(ab_word) if bit == 0 and ab_word[(phase - 1) % len(ab_word)] == 1}
    if local_max != block_ends:
        raise ValueError(f"AB ridge descriptions disagree: {sorted(local_max ^ block_ends)[:8]}")
    return local_max


def _argmax(values: tuple[Fraction, ...], phases: set[int] | None = None) -> tuple[int, Fraction]:
    if phases is None:
        iterable = enumerate(values)
    else:
        iterable = ((phase, values[phase]) for phase in sorted(phases))
    return max(iterable, key=lambda item: item[1])


def _score_row(
    row: dict[str, str],
    *,
    deficit_cap: int,
    floor_gate: Fraction,
    upper_gate: Fraction,
) -> RidgeThresholdRecord | None:
    word = parse_word(row["word"])
    length = int(row["length"])
    odd_steps = int(row["odd_steps"])
    cap_bits = int(row["cap_bits"])
    suffix_stop = length - deficit_cap
    if suffix_stop <= cap_bits:
        raise ValueError("suffix window is empty")

    profile = cyclic_cocycle_profile(word)
    ab_word = uniform_ab_parity_vector(length, odd_steps)
    ab_profile = cyclic_cocycle_profile(ab_word)
    ab_floor = ab_profile.floor_coordinate
    if profile.floor_coordinate < floor_gate * ab_floor:
        return None

    suffix_indices = range(cap_bits, suffix_stop)
    suffix_argmin_x, suffix_min_x = min(
        ((index, profile.fixed_points[index]) for index in suffix_indices),
        key=lambda item: item[1],
    )
    if suffix_min_x <= upper_gate * ab_floor:
        return None

    centered_defect, _ = _centered_negative_ab_defect(profile, ab_profile)
    d = floor_gate - Fraction(10, length)
    ab_heights = tuple(value - ab_floor for value in ab_profile.fixed_points)
    ridge_phases = _ridge_phases(ab_word, ab_heights)
    height_ranks = {
        phase: rank
        for rank, phase in enumerate(
            sorted(range(length), key=lambda index: ab_heights[index], reverse=True),
            start=1,
        )
    }

    start = int(row["start"])
    terminal = int(row["terminal"])
    endpoint_delta = terminal - start
    shadow = integer_shadow_values(start, word)
    multipliers = prefix_multipliers(word)
    alpha = Fraction(endpoint_delta, 1) / (1 - profile.linear_part) / ab_floor
    q_values = tuple(Fraction(value, 1) / ab_floor for value in shadow[:-1])
    c_values = multipliers[:-1]
    z_values = tuple(q + c * alpha for q, c in zip(q_values, c_values, strict=True))
    if z_values != tuple(value / ab_floor for value in profile.fixed_points):
        raise AssertionError("shadow chart does not reconstruct fixed points")

    h_values = tuple(value / ab_floor for value in ab_heights)
    theta_values = tuple((h + d - q) / c for h, q, c in zip(h_values, q_values, c_values, strict=True))
    f_values = tuple(h + d - q - c * alpha for h, q, c in zip(h_values, q_values, c_values, strict=True))
    max_theta_phase, max_theta = _argmax(theta_values)
    max_ridge_theta_phase, max_ridge_theta = _argmax(theta_values, ridge_phases)
    max_f_phase, max_f = _argmax(f_values)
    max_ridge_f_phase, max_ridge_f = _argmax(f_values, ridge_phases)

    sj_values = tuple((upper_gate - q_values[index]) / c_values[index] for index in suffix_indices)
    sj_phase, sj = max(zip(suffix_indices, sj_values, strict=True), key=lambda item: item[1])
    if sj_phase != suffix_argmin_x:
        # This is not logically required, but it is a useful guard against
        # mixing incompatible suffix charts.
        pass
    e_values = tuple(h + d - q - c * sj for h, q, c in zip(h_values, q_values, c_values, strict=True))
    hse_ridges = {phase for phase in ridge_phases if e_values[phase] > 0}
    hse_active_phase, hse_active_value = _argmax(
        tuple(e_values[index] / c_values[index] for index in range(length)),
        hse_ridges or ridge_phases,
    )

    witness_phase, witness_f = _argmax(f_values)
    if witness_f < 0:
        witness_phase = -1

    return RidgeThresholdRecord(
        length=length,
        odd_steps=odd_steps,
        start=start,
        cap_bits=cap_bits,
        suffix_stop=suffix_stop,
        floor_ratio=ratio_to_float(profile.floor_coordinate, ab_floor),
        suffix_min_x_over_ab_floor=ratio_to_float(suffix_min_x, ab_floor),
        alpha_over_ab_floor=float(alpha),
        alpha_minus_sj=float(alpha - sj),
        max_theta_phase=max_theta_phase,
        max_theta_is_ridge=int(max_theta_phase in ridge_phases),
        max_theta_over_ab_floor=float(max_theta),
        max_ridge_theta_phase=max_ridge_theta_phase,
        max_ridge_theta_over_ab_floor=float(max_ridge_theta),
        theta_gap_scaled_n=float((max_theta - max_ridge_theta) * length),
        max_f_phase=max_f_phase,
        max_f_is_ridge=int(max_f_phase in ridge_phases),
        max_f_scaled_n=float(max_f * length),
        max_ridge_f_phase=max_ridge_f_phase,
        max_ridge_f_scaled_n=float(max_ridge_f * length),
        positive_f_count=sum(1 for value in f_values if value > 0),
        positive_ridge_f_count=sum(1 for phase in ridge_phases if f_values[phase] > 0),
        hse_ridge_family_count=len(hse_ridges),
        hse_ridge_active_phase=hse_active_phase,
        hse_ridge_active_rank=height_ranks[hse_active_phase],
        hse_ridge_active_value=float(hse_active_value),
        witness_phase=witness_phase,
        witness_is_ridge=int(witness_phase in ridge_phases),
        witness_ab_height_rank=height_ranks[witness_phase] if witness_phase >= 0 else -1,
        word=row["word"],
    )


def read_records(
    paths: tuple[Path, ...],
    *,
    deficit_cap: int,
    floor_gate: Fraction,
    upper_gate: Fraction,
) -> tuple[RidgeThresholdRecord, ...]:
    records: list[RidgeThresholdRecord] = []
    for path in paths:
        with path.open() as handle:
            for row in csv.DictReader(handle):
                record = _score_row(
                    row,
                    deficit_cap=deficit_cap,
                    floor_gate=floor_gate,
                    upper_gate=upper_gate,
                )
                if record is not None:
                    records.append(record)
    return tuple(records)


def write_records(path: Path, records: tuple[RidgeThresholdRecord, ...]) -> None:
    fields = list(RidgeThresholdRecord.__dataclass_fields__)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for record in records:
            writer.writerow([getattr(record, field) for field in fields])


def print_summary(records: tuple[RidgeThresholdRecord, ...]) -> None:
    print("# L1B HSE Ridge Threshold Audit")
    print()
    print(f"Records: `{len(records)}`")
    print()
    if not records:
        return
    print("## Global Checks")
    print()
    print(f"`max theta` off ridge: `{sum(1 for record in records if not record.max_theta_is_ridge)}`")
    print(f"`max F(alpha*)` off ridge: `{sum(1 for record in records if not record.max_f_is_ridge)}`")
    no_positive_ridge = sum(1 for record in records if record.positive_ridge_f_count == 0)
    print(f"positive records with no positive ridge F: `{no_positive_ridge}`")
    print(f"theta gap scaled n max: `{_fmt(max(record.theta_gap_scaled_n for record in records))}`")
    print()
    print("## By Row")
    print()
    print(
        "| row | records | theta off ridge | F off ridge | no positive ridge | "
        "ridge family q50/q90/max | active rank q50/q90/max | max ridge F*n min/q50 | alpha-SJ q50 |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    row_keys = sorted({(record.length, record.odd_steps) for record in records})
    for row_key in row_keys:
        selected = [record for record in records if (record.length, record.odd_steps) == row_key]
        family_counts = [float(record.hse_ridge_family_count) for record in selected]
        active_ranks = [float(record.hse_ridge_active_rank) for record in selected]
        ridge_f = [record.max_ridge_f_scaled_n for record in selected]
        alpha_slack = [record.alpha_minus_sj for record in selected]
        print(
            f"| {row_key} | {len(selected)} | "
            f"{sum(1 for record in selected if not record.max_theta_is_ridge)} | "
            f"{sum(1 for record in selected if not record.max_f_is_ridge)} | "
            f"{sum(1 for record in selected if record.positive_ridge_f_count == 0)} | "
            f"{_fmt(_quantile(family_counts, 0.5))}/{_fmt(_quantile(family_counts, 0.9))}/{_fmt(max(family_counts))} | "
            f"{_fmt(_quantile(active_ranks, 0.5))}/{_fmt(_quantile(active_ranks, 0.9))}/{_fmt(max(active_ranks))} | "
            f"{_fmt(min(ridge_f))}/{_fmt(_quantile(ridge_f, 0.5))} | "
            f"{_fmt(_quantile(alpha_slack, 0.5))} |"
        )
    print()
    print("## Top Active HSE Ridge Phases")
    print()
    for row_key in row_keys:
        selected = [record for record in records if (record.length, record.odd_steps) == row_key]
        counts = Counter(record.hse_ridge_active_phase for record in selected)
        print(f"- row {row_key}: `{counts.most_common(12)}`")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path, nargs="+")
    parser.add_argument("--deficit-cap", type=int, default=24)
    parser.add_argument("--floor-gate", type=Fraction, default=Fraction(3, 20))
    parser.add_argument("--upper-gate", type=Fraction, default=Fraction(1, 4))
    parser.add_argument("--record-csv", type=Path)
    args = parser.parse_args()
    records = read_records(
        tuple(args.csv),
        deficit_cap=args.deficit_cap,
        floor_gate=args.floor_gate,
        upper_gate=args.upper_gate,
    )
    print_summary(records)
    if args.record_csv is not None:
        write_records(args.record_csv, records)


if __name__ == "__main__":
    main()
