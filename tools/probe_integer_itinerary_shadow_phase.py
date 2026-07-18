"""Probe the shadow-phase identity for forced integer itineraries.

On a zero-address suffix, the real periodic coordinate ``X_j`` and the
integer quotient orbit ``q_j`` follow the same affine branches.  Therefore

    X_{B+t} = q_{B+t} + P_t (X_B - q_B),

where ``P_t = 3**S_t / 2**t`` is the suffix multiplier prefix.  This probe
checks whether the active Green wells of forced low-entry records align with
the minima of the multiplier shadow ``P_t`` and/or the integer quotient
trajectory ``q_t``.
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

from collatz.ab_green import CocycleProfile, cyclic_cocycle_profile
from collatz.cycles import uniform_ab_parity_vector
from tools.probe_integer_itinerary_diagnostics import max_arc_errors, quotient_values
from tools.probe_low_entry_language_certificate import LanguageRecord, scan_row_cap
from tools.survey_integer_near_cycles import parse_row

AB_RIDGE_HEIGHT_GATES = (1.0, 1.5, 1.8, 1.9)


@dataclass(frozen=True)
class CenteredDefectWitness:
    """One coordinate attaining the centered negative AB envelope defect."""

    index: int
    defect_ratio: Fraction
    ab_height_ratio: Fraction
    word_height_ratio: Fraction


@dataclass(frozen=True)
class ShadowRecord:
    """One forced itinerary record with shadow-phase diagnostics."""

    record: LanguageRecord
    suffix_start: int
    suffix_stop: int
    x_minus_q_sign: int
    x_minus_q_log2_abs: float
    x_b_log2: float
    centered_green_defect: float
    centered_green_scaled_n: float
    centered_green_witness: int
    centered_green_witness_to_ab_distance: float
    centered_green_witness_to_shadow_distance: float
    centered_green_witness_to_basin_distance: float
    centered_green_witness_shadow_basin_lambda: float
    centered_green_witness_ab_height: float
    centered_green_witness_word_height: float
    arc_sigma: float
    active_wells: tuple[int, ...]
    shadow_positions: tuple[int, ...]
    quotient_positions: tuple[int, ...]
    ab_wells: tuple[int, ...]
    shadow_first_fraction: float
    shadow_last_fraction: float
    ab_first_fraction: float
    active_to_shadow_distance: float
    active_to_quotient_distance: float
    active_to_combined_distance: float
    shadow_to_ab_distance: float
    active_to_shadow_basin_distance: float
    shadow_basin_to_ab_distance: float
    offset_spread_over_x: float
    offset_spread_over_x_log2: float
    offset_spread_over_ab_floor: float
    offset_spread_over_ab_floor_log2: float
    quotient_spread_bits: float
    shadow_spread_bits: float
    active_well_in_suffix: bool
    suffix_min_word_height: float
    ridge_lambda_ge_1_0: float
    ridge_word_height_ge_1_0: float
    ridge_lambda_ge_1_5: float
    ridge_word_height_ge_1_5: float
    ridge_lambda_ge_1_8: float
    ridge_word_height_ge_1_8: float
    ridge_lambda_ge_1_9: float
    ridge_word_height_ge_1_9: float


def cyclic_distance(first: int, second: int, modulus: int) -> int:
    """Return cyclic distance between two indices."""
    gap = (first - second) % modulus
    return min(gap, modulus - gap)


def set_distance_fraction(first: tuple[int, ...], second: tuple[int, ...], modulus: int) -> float:
    """Return normalized cyclic distance between two nonempty index sets."""
    if not first or not second:
        return float("nan")
    return min(cyclic_distance(a, b, modulus) for a in first for b in second) / modulus


def fraction_log2_abs(value: Fraction) -> float:
    """Return approximate log2(abs(value)) for a nonzero fraction."""
    numerator = abs(value.numerator)
    denominator = value.denominator
    return log2(numerator) - log2(denominator)


def fraction_to_float(value: Fraction) -> float:
    """Return a stable float for an exact fraction."""
    return value.numerator / value.denominator


def centered_negative_ab_witness(
    profile: CocycleProfile,
    ab_profile: CocycleProfile,
) -> CenteredDefectWitness:
    """Return a theorem-facing centered negative AB envelope witness."""
    word_floor = profile.floor_coordinate
    ab_floor = ab_profile.floor_coordinate
    best = CenteredDefectWitness(
        index=0,
        defect_ratio=Fraction(0),
        ab_height_ratio=Fraction(0),
        word_height_ratio=Fraction(0),
    )
    for index, (value, ab_value) in enumerate(zip(profile.fixed_points, ab_profile.fixed_points, strict=True)):
        ab_height = ab_value - ab_floor
        word_height = value - word_floor
        defect_ratio = (ab_height - word_height) / ab_floor
        if defect_ratio > best.defect_ratio:
            best = CenteredDefectWitness(
                index=index,
                defect_ratio=defect_ratio,
                ab_height_ratio=ab_height / ab_floor,
                word_height_ratio=word_height / ab_floor,
            )
    return best


def ab_gap_ratio(ab_profile: CocycleProfile, *, min_distance_fraction: float) -> Fraction:
    """Return ``Gamma_A(delta) / m_A`` for a normalized cyclic distance gate."""
    length = len(ab_profile.word)
    wells = ab_profile.active_wells
    floor = ab_profile.floor_coordinate
    gaps = (
        value - floor
        for index, value in enumerate(ab_profile.fixed_points)
        if min(cyclic_distance(index, well, length) for well in wells) / length >= min_distance_fraction
    )
    return min(gaps, default=Fraction(0)) / floor


def suffix_shadow_exponents(bits: tuple[int, ...]) -> tuple[float, ...]:
    """Return log2 multiplier prefixes ``log2(P_t)`` for ``t=0..len(bits)``."""
    exponents = [0.0]
    ones = 0
    for step, bit in enumerate(bits, start=1):
        ones += bit
        exponents.append(ones * log2(3) - step)
    return tuple(exponents)


def suffix_multiplier_prefixes(bits: tuple[int, ...]) -> tuple[Fraction, ...]:
    """Return exact multiplier prefixes ``P_t`` for ``t=0..len(bits)``."""
    values = [Fraction(1)]
    current = Fraction(1)
    for bit in bits:
        current *= Fraction(3, 2) if bit else Fraction(1, 2)
        values.append(current)
    return tuple(values)


def suffix_affine_offsets(bits: tuple[int, ...]) -> tuple[Fraction, ...]:
    """Return exact suffix affine offsets ``H_t`` for ``t=0..len(bits)``."""
    values = [Fraction(0)]
    current = Fraction(0)
    for bit in bits:
        current = (3 * current + 1) / 2 if bit else current / 2
        values.append(current)
    return tuple(values)


def minima_positions(values: tuple[float, ...], *, offset: int, tolerance: float = 1e-12) -> tuple[int, ...]:
    """Return offset positions attaining the minimum up to tolerance."""
    floor = min(values)
    return tuple(offset + index for index, value in enumerate(values) if value <= floor + tolerance)


def basin_positions(
    multipliers: tuple[Fraction, ...],
    *,
    offset: int,
    width: Fraction,
) -> tuple[int, ...]:
    """Return positions whose multiplier is within ``width`` of the minimum."""
    floor = min(multipliers)
    threshold = floor + width
    return tuple(offset + index for index, value in enumerate(multipliers) if value <= threshold)


def shadow_basin_lambda(
    index: int,
    multipliers: tuple[Fraction, ...],
    *,
    offset: int,
    width: Fraction,
) -> float:
    """Return how many basin widths above the shadow minimum an index lies."""
    local_index = index - offset
    if local_index < 0 or local_index >= len(multipliers) or width <= 0:
        return float("nan")
    floor = min(multipliers)
    return fraction_to_float((multipliers[local_index] - floor) / width)


def ridge_intersection_metrics(
    *,
    profile: CocycleProfile,
    ab_profile: CocycleProfile,
    suffix_start: int,
    suffix_stop: int,
    multipliers: tuple[Fraction, ...],
    width: Fraction,
    height_gate: float,
) -> tuple[float, float]:
    """Return min basin lambda and word height over suffix AB ridge coordinates."""
    if width <= 0:
        return float("nan"), float("nan")
    ab_floor = ab_profile.floor_coordinate
    word_floor = profile.floor_coordinate
    multiplier_floor = min(multipliers)
    best_lambda: Fraction | None = None
    best_word_height: Fraction | None = None
    for index in range(suffix_start, suffix_stop):
        ab_height = (ab_profile.fixed_points[index] - ab_floor) / ab_floor
        if fraction_to_float(ab_height) < height_gate:
            continue
        local_index = index - suffix_start
        basin_lambda = (multipliers[local_index] - multiplier_floor) / width
        word_height = (profile.fixed_points[index] - word_floor) / ab_floor
        if best_lambda is None or basin_lambda < best_lambda:
            best_lambda = basin_lambda
            best_word_height = word_height
    if best_lambda is None or best_word_height is None:
        return float("nan"), float("nan")
    return fraction_to_float(best_lambda), fraction_to_float(best_word_height)


def quotient_minima_positions(values: tuple[int, ...], *, offset: int) -> tuple[int, ...]:
    """Return offset positions attaining the minimum quotient value."""
    floor = min(values)
    return tuple(offset + index for index, value in enumerate(values) if value == floor)


def positions_text(values: tuple[int, ...]) -> str:
    """Return comma-separated positions for CSV output."""
    return ",".join(str(value) for value in values)


def shadow_record(
    record: LanguageRecord,
    *,
    suffix_start: int,
    suffix_stop: int,
    min_arc_length: int,
    ab_profile: CocycleProfile,
) -> ShadowRecord:
    """Return one shadow diagnostic record."""
    length, odd_steps = record.row
    profile = cyclic_cocycle_profile(record.word)
    active_wells = profile.active_wells
    ab_wells = ab_profile.active_wells
    centered_witness = centered_negative_ab_witness(profile, ab_profile)
    q_values = quotient_values(
        record.start,
        record.word,
        suffix_start=suffix_start,
        suffix_stop=suffix_stop,
    )
    x_b = profile.fixed_points[suffix_start]
    x_minus_q = x_b - q_values[0]
    sign = 1 if x_minus_q > 0 else -1 if x_minus_q < 0 else 0
    log_abs = float("-inf") if x_minus_q == 0 else fraction_log2_abs(x_minus_q)
    suffix = record.word[suffix_start:suffix_stop]
    _arc_density, arc_sigma = max_arc_errors(
        suffix,
        density=odd_steps / length,
        min_length=min_arc_length,
    )
    shadow_exponents = suffix_shadow_exponents(suffix)
    multipliers = suffix_multiplier_prefixes(suffix)
    offsets = suffix_affine_offsets(suffix)
    offset_spread = max(offsets) - min(offsets)
    offset_spread_over_x = offset_spread / x_b
    offset_spread_over_ab_floor = offset_spread / ab_profile.floor_coordinate
    basin = basin_positions(
        multipliers,
        offset=suffix_start,
        width=offset_spread_over_x,
    )
    shadow_positions = minima_positions(shadow_exponents, offset=suffix_start)
    quotient_positions = quotient_minima_positions(q_values, offset=suffix_start)
    combined_positions = tuple(sorted(set(shadow_positions) | set(quotient_positions)))
    q_bits = tuple(log2(value) for value in q_values)
    ridge_metrics = {
        gate: ridge_intersection_metrics(
            profile=profile,
            ab_profile=ab_profile,
            suffix_start=suffix_start,
            suffix_stop=suffix_stop,
            multipliers=multipliers,
            width=offset_spread_over_x,
            height_gate=gate,
        )
        for gate in AB_RIDGE_HEIGHT_GATES
    }
    suffix_min_height = min(
        profile.fixed_points[index] - profile.floor_coordinate for index in range(suffix_start, suffix_stop)
    )
    return ShadowRecord(
        record=record,
        suffix_start=suffix_start,
        suffix_stop=suffix_stop,
        x_minus_q_sign=sign,
        x_minus_q_log2_abs=log_abs,
        x_b_log2=fraction_log2_abs(x_b),
        centered_green_defect=fraction_to_float(centered_witness.defect_ratio),
        centered_green_scaled_n=fraction_to_float(centered_witness.defect_ratio * length),
        centered_green_witness=centered_witness.index,
        centered_green_witness_to_ab_distance=set_distance_fraction((centered_witness.index,), ab_wells, length),
        centered_green_witness_to_shadow_distance=set_distance_fraction(
            (centered_witness.index,),
            shadow_positions,
            length,
        ),
        centered_green_witness_to_basin_distance=set_distance_fraction((centered_witness.index,), basin, length),
        centered_green_witness_shadow_basin_lambda=shadow_basin_lambda(
            centered_witness.index,
            multipliers,
            offset=suffix_start,
            width=offset_spread_over_x,
        ),
        centered_green_witness_ab_height=fraction_to_float(centered_witness.ab_height_ratio),
        centered_green_witness_word_height=fraction_to_float(centered_witness.word_height_ratio),
        arc_sigma=arc_sigma,
        active_wells=active_wells,
        shadow_positions=shadow_positions,
        quotient_positions=quotient_positions,
        ab_wells=ab_wells,
        shadow_first_fraction=shadow_positions[0] / length,
        shadow_last_fraction=shadow_positions[-1] / length,
        ab_first_fraction=ab_wells[0] / length,
        active_to_shadow_distance=set_distance_fraction(active_wells, shadow_positions, length),
        active_to_quotient_distance=set_distance_fraction(active_wells, quotient_positions, length),
        active_to_combined_distance=set_distance_fraction(active_wells, combined_positions, length),
        shadow_to_ab_distance=set_distance_fraction(shadow_positions, ab_wells, length),
        active_to_shadow_basin_distance=set_distance_fraction(active_wells, basin, length),
        shadow_basin_to_ab_distance=set_distance_fraction(basin, ab_wells, length),
        offset_spread_over_x=float(offset_spread_over_x),
        offset_spread_over_x_log2=fraction_log2_abs(offset_spread_over_x),
        offset_spread_over_ab_floor=float(offset_spread_over_ab_floor),
        offset_spread_over_ab_floor_log2=fraction_log2_abs(offset_spread_over_ab_floor),
        quotient_spread_bits=max(q_bits) - min(q_bits),
        shadow_spread_bits=max(shadow_exponents) - min(shadow_exponents),
        active_well_in_suffix=any(suffix_start <= well < suffix_stop for well in active_wells),
        suffix_min_word_height=fraction_to_float(suffix_min_height / ab_profile.floor_coordinate),
        ridge_lambda_ge_1_0=ridge_metrics[1.0][0],
        ridge_word_height_ge_1_0=ridge_metrics[1.0][1],
        ridge_lambda_ge_1_5=ridge_metrics[1.5][0],
        ridge_word_height_ge_1_5=ridge_metrics[1.5][1],
        ridge_lambda_ge_1_8=ridge_metrics[1.8][0],
        ridge_word_height_ge_1_8=ridge_metrics[1.8][1],
        ridge_lambda_ge_1_9=ridge_metrics[1.9][0],
        ridge_word_height_ge_1_9=ridge_metrics[1.9][1],
    )


def quantile(values: tuple[float, ...], fraction: float) -> float:
    """Return nearest-rank quantile over finite values."""
    finite = tuple(sorted(value for value in values if isfinite(value)))
    if not finite:
        return float("nan")
    return finite[round(fraction * (len(finite) - 1))]


def profile(values: tuple[float, ...]) -> tuple[float, float, float, float]:
    """Return q50/q90/q99/top over finite values."""
    finite = tuple(value for value in values if isfinite(value))
    if not finite:
        return (float("nan"), float("nan"), float("nan"), float("nan"))
    return median(finite), quantile(finite, 0.9), quantile(finite, 0.99), max(finite)


def fmt(value: float) -> str:
    """Format compact finite float."""
    return "-" if not isfinite(value) else f"{value:.3f}"


def fmt_profile(values: tuple[float, float, float, float]) -> str:
    """Format q50/q90/q99/top."""
    return "/".join(fmt(value) for value in values)


def write_records(path: Path, records: tuple[ShadowRecord, ...]) -> None:
    """Write shadow records to CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "length",
        "odd_steps",
        "cap_bits",
        "start",
        "floor",
        "green_loss",
        "green_well_distance_fraction",
        "suffix_start",
        "suffix_stop",
        "x_minus_q_sign",
        "x_minus_q_log2_abs",
        "x_b_log2",
        "centered_green_defect",
        "centered_green_scaled_n",
        "centered_green_witness",
        "centered_green_witness_to_ab_distance",
        "centered_green_witness_to_shadow_distance",
        "centered_green_witness_to_basin_distance",
        "centered_green_witness_shadow_basin_lambda",
        "centered_green_witness_ab_height",
        "centered_green_witness_word_height",
        "arc_sigma",
        "active_wells",
        "shadow_positions",
        "quotient_positions",
        "ab_wells",
        "shadow_first_fraction",
        "shadow_last_fraction",
        "ab_first_fraction",
        "active_to_shadow_distance",
        "active_to_quotient_distance",
        "active_to_combined_distance",
        "shadow_to_ab_distance",
        "active_to_shadow_basin_distance",
        "shadow_basin_to_ab_distance",
        "offset_spread_over_x",
        "offset_spread_over_x_log2",
        "offset_spread_over_ab_floor",
        "offset_spread_over_ab_floor_log2",
        "quotient_spread_bits",
        "shadow_spread_bits",
        "active_well_in_suffix",
        "suffix_min_word_height",
        "ridge_lambda_ge_1_0",
        "ridge_word_height_ge_1_0",
        "ridge_lambda_ge_1_5",
        "ridge_word_height_ge_1_5",
        "ridge_lambda_ge_1_8",
        "ridge_word_height_ge_1_8",
        "ridge_lambda_ge_1_9",
        "ridge_word_height_ge_1_9",
    ]
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for item in records:
            record = item.record
            writer.writerow(
                (
                    record.row[0],
                    record.row[1],
                    record.cap_bits,
                    record.start,
                    f"{record.floor_ratio:.17g}",
                    f"{record.green_floor_loss_bits:.17g}",
                    f"{record.green_well_distance_fraction:.17g}",
                    item.suffix_start,
                    item.suffix_stop,
                    item.x_minus_q_sign,
                    f"{item.x_minus_q_log2_abs:.17g}",
                    f"{item.x_b_log2:.17g}",
                    f"{item.centered_green_defect:.17g}",
                    f"{item.centered_green_scaled_n:.17g}",
                    item.centered_green_witness,
                    f"{item.centered_green_witness_to_ab_distance:.17g}",
                    f"{item.centered_green_witness_to_shadow_distance:.17g}",
                    f"{item.centered_green_witness_to_basin_distance:.17g}",
                    f"{item.centered_green_witness_shadow_basin_lambda:.17g}",
                    f"{item.centered_green_witness_ab_height:.17g}",
                    f"{item.centered_green_witness_word_height:.17g}",
                    f"{item.arc_sigma:.17g}",
                    positions_text(item.active_wells),
                    positions_text(item.shadow_positions),
                    positions_text(item.quotient_positions),
                    positions_text(item.ab_wells),
                    f"{item.shadow_first_fraction:.17g}",
                    f"{item.shadow_last_fraction:.17g}",
                    f"{item.ab_first_fraction:.17g}",
                    f"{item.active_to_shadow_distance:.17g}",
                    f"{item.active_to_quotient_distance:.17g}",
                    f"{item.active_to_combined_distance:.17g}",
                    f"{item.shadow_to_ab_distance:.17g}",
                    f"{item.active_to_shadow_basin_distance:.17g}",
                    f"{item.shadow_basin_to_ab_distance:.17g}",
                    f"{item.offset_spread_over_x:.17g}",
                    f"{item.offset_spread_over_x_log2:.17g}",
                    f"{item.offset_spread_over_ab_floor:.17g}",
                    f"{item.offset_spread_over_ab_floor_log2:.17g}",
                    f"{item.quotient_spread_bits:.17g}",
                    f"{item.shadow_spread_bits:.17g}",
                    int(item.active_well_in_suffix),
                    f"{item.suffix_min_word_height:.17g}",
                    f"{item.ridge_lambda_ge_1_0:.17g}",
                    f"{item.ridge_word_height_ge_1_0:.17g}",
                    f"{item.ridge_lambda_ge_1_5:.17g}",
                    f"{item.ridge_word_height_ge_1_5:.17g}",
                    f"{item.ridge_lambda_ge_1_8:.17g}",
                    f"{item.ridge_word_height_ge_1_8:.17g}",
                    f"{item.ridge_lambda_ge_1_9:.17g}",
                    f"{item.ridge_word_height_ge_1_9:.17g}",
                )
            )


def print_report(
    records: tuple[ShadowRecord],
    *,
    output: Path | None,
    parity_sigma_gate: float,
    ab_profile: CocycleProfile,
    ab_gap_deltas: tuple[float, ...],
) -> None:
    """Print compact Markdown report."""
    print("# Integer-Itinerary Shadow-Phase Probe")
    print()
    if not records:
        print("No matched low-entry records.")
        return
    row = records[0].record.row
    cap_bits = records[0].record.cap_bits
    suffix_start = records[0].suffix_start
    suffix_stop = records[0].suffix_stop
    print(f"Row `({row[0]},{row[1]})`, cap `B={cap_bits}`, suffix `[{suffix_start},{suffix_stop})`.")
    print()
    print(f"Records: `{len(records)}`")
    print()
    if ab_gap_deltas:
        print("| AB gap delta | Gamma_A(delta)/m_A | n * gap |")
        print("|---:|---:|---:|")
        for delta in ab_gap_deltas:
            gap = ab_gap_ratio(ab_profile, min_distance_fraction=delta)
            print(f"| `{delta:.3f}` | `{fraction_to_float(gap):.6g}` | `{fraction_to_float(gap * row[0]):.6g}` |")
        print()
    print("| diagnostic | q50/q90/q99/top |")
    print("|---|---:|")
    print(f"| log2 X_B | {fmt_profile(profile(tuple(r.x_b_log2 for r in records)))} |")
    print(f"| centered G_A^- | {fmt_profile(profile(tuple(r.centered_green_defect for r in records)))} |")
    print(f"| n * centered G_A^- | {fmt_profile(profile(tuple(r.centered_green_scaled_n for r in records)))} |")
    print(
        "| G_A^- witness to AB distance | "
        f"{fmt_profile(profile(tuple(r.centered_green_witness_to_ab_distance for r in records)))} |"
    )
    print(
        "| G_A^- witness to shadow distance | "
        f"{fmt_profile(profile(tuple(r.centered_green_witness_to_shadow_distance for r in records)))} |"
    )
    print(
        "| G_A^- witness shadow-basin lambda | "
        f"{fmt_profile(profile(tuple(r.centered_green_witness_shadow_basin_lambda for r in records)))} |"
    )
    print(
        "| G_A^- witness word height / m_A | "
        f"{fmt_profile(profile(tuple(r.centered_green_witness_word_height for r in records)))} |"
    )
    print(
        "| G_A^- witness AB height / m_A | "
        f"{fmt_profile(profile(tuple(r.centered_green_witness_ab_height for r in records)))} |"
    )
    print(
        "| active to shadow-min distance | "
        f"{fmt_profile(profile(tuple(r.active_to_shadow_distance for r in records)))} |"
    )
    print(
        "| active to quotient-min distance | "
        f"{fmt_profile(profile(tuple(r.active_to_quotient_distance for r in records)))} |"
    )
    print(
        "| active to combined-min distance | "
        f"{fmt_profile(profile(tuple(r.active_to_combined_distance for r in records)))} |"
    )
    print(
        f"| shadow-min to AB-well distance | {fmt_profile(profile(tuple(r.shadow_to_ab_distance for r in records)))} |"
    )
    print(
        "| active to shadow basin distance | "
        f"{fmt_profile(profile(tuple(r.active_to_shadow_basin_distance for r in records)))} |"
    )
    print(
        "| shadow basin to AB-well distance | "
        f"{fmt_profile(profile(tuple(r.shadow_basin_to_ab_distance for r in records)))} |"
    )
    print(f"| log2 offset spread / X_B | {fmt_profile(profile(tuple(r.offset_spread_over_x_log2 for r in records)))} |")
    print(
        "| log2 offset spread / m_A | "
        f"{fmt_profile(profile(tuple(r.offset_spread_over_ab_floor_log2 for r in records)))} |"
    )
    print(f"| shadow first phase | {fmt_profile(profile(tuple(r.shadow_first_fraction for r in records)))} |")
    print(f"| shadow last phase | {fmt_profile(profile(tuple(r.shadow_last_fraction for r in records)))} |")
    print(f"| AB first well phase | {fmt_profile(profile(tuple(r.ab_first_fraction for r in records)))} |")
    print(f"| arc sigma | {fmt_profile(profile(tuple(r.arc_sigma for r in records)))} |")
    print(f"| quotient spread bits | {fmt_profile(profile(tuple(r.quotient_spread_bits for r in records)))} |")
    print(f"| shadow spread bits | {fmt_profile(profile(tuple(r.shadow_spread_bits for r in records)))} |")
    print(f"| log2 abs X_B-q_B | {fmt_profile(profile(tuple(r.x_minus_q_log2_abs for r in records)))} |")
    print(
        "| suffix min word height / m_A | "
        f"{fmt_profile(profile(tuple(r.suffix_min_word_height for r in records)))} |"
    )
    print(f"| ridge lambda h_A>=1.9m_A | {fmt_profile(profile(tuple(r.ridge_lambda_ge_1_9 for r in records)))} |")
    print(
        "| ridge word height h_A>=1.9m_A | "
        f"{fmt_profile(profile(tuple(r.ridge_word_height_ge_1_9 for r in records)))} |"
    )
    print()
    low_sigma = tuple(r for r in records if r.arc_sigma <= parity_sigma_gate)
    print(f"Low-sigma records (`arc_sigma <= {parity_sigma_gate}`): `{len(low_sigma)}`")
    if low_sigma:
        print()
        print("| diagnostic | q50/q90/q99/top |")
        print("|---|---:|")
        print(f"| log2 X_B | {fmt_profile(profile(tuple(r.x_b_log2 for r in low_sigma)))} |")
        print(f"| centered G_A^- | {fmt_profile(profile(tuple(r.centered_green_defect for r in low_sigma)))} |")
        print(f"| n * centered G_A^- | {fmt_profile(profile(tuple(r.centered_green_scaled_n for r in low_sigma)))} |")
        print(
            "| G_A^- witness to AB distance | "
            f"{fmt_profile(profile(tuple(r.centered_green_witness_to_ab_distance for r in low_sigma)))} |"
        )
        print(
            "| G_A^- witness to shadow distance | "
            f"{fmt_profile(profile(tuple(r.centered_green_witness_to_shadow_distance for r in low_sigma)))} |"
        )
        print(
            "| G_A^- witness shadow-basin lambda | "
            f"{fmt_profile(profile(tuple(r.centered_green_witness_shadow_basin_lambda for r in low_sigma)))} |"
        )
        print(
            "| G_A^- witness word height / m_A | "
            f"{fmt_profile(profile(tuple(r.centered_green_witness_word_height for r in low_sigma)))} |"
        )
        print(
            "| G_A^- witness AB height / m_A | "
            f"{fmt_profile(profile(tuple(r.centered_green_witness_ab_height for r in low_sigma)))} |"
        )
        print(
            "| active to shadow-min distance | "
            f"{fmt_profile(profile(tuple(r.active_to_shadow_distance for r in low_sigma)))} |"
        )
        print(
            "| active to combined-min distance | "
            f"{fmt_profile(profile(tuple(r.active_to_combined_distance for r in low_sigma)))} |"
        )
        print(
            "| shadow-min to AB-well distance | "
            f"{fmt_profile(profile(tuple(r.shadow_to_ab_distance for r in low_sigma)))} |"
        )
        print(
            "| active to shadow basin distance | "
            f"{fmt_profile(profile(tuple(r.active_to_shadow_basin_distance for r in low_sigma)))} |"
        )
        print(
            "| shadow basin to AB-well distance | "
            f"{fmt_profile(profile(tuple(r.shadow_basin_to_ab_distance for r in low_sigma)))} |"
        )
        print(
            "| log2 offset spread / X_B | "
            f"{fmt_profile(profile(tuple(r.offset_spread_over_x_log2 for r in low_sigma)))} |"
        )
        print(
            "| log2 offset spread / m_A | "
            f"{fmt_profile(profile(tuple(r.offset_spread_over_ab_floor_log2 for r in low_sigma)))} |"
        )
        print(f"| shadow first phase | {fmt_profile(profile(tuple(r.shadow_first_fraction for r in low_sigma)))} |")
        print(f"| shadow last phase | {fmt_profile(profile(tuple(r.shadow_last_fraction for r in low_sigma)))} |")
        print(
            "| suffix min word height / m_A | "
            f"{fmt_profile(profile(tuple(r.suffix_min_word_height for r in low_sigma)))} |"
        )
        print(
            "| ridge lambda h_A>=1.9m_A | "
            f"{fmt_profile(profile(tuple(r.ridge_lambda_ge_1_9 for r in low_sigma)))} |"
        )
        print(
            "| ridge word height h_A>=1.9m_A | "
            f"{fmt_profile(profile(tuple(r.ridge_word_height_ge_1_9 for r in low_sigma)))} |"
        )
    print()
    top_floor = max(records, key=lambda item: item.record.floor_ratio)
    top_shadow = min(records, key=lambda item: item.active_to_shadow_distance)
    print(
        "| selected | start | floor | Green | n*G_A^- | well dist | arc sigma | active-shadow | shadow-AB | q spread |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for label, item in (("top floor", top_floor), ("best shadow align", top_shadow)):
        record = item.record
        print(
            f"| {label} | {record.start} | {record.floor_ratio:.3f} | "
            f"{record.green_floor_loss_bits:.3f} | {item.centered_green_scaled_n:.3f} | "
            f"{record.green_well_distance_fraction:.3f} | "
            f"{item.arc_sigma:.3f} | {item.active_to_shadow_distance:.3f} | "
            f"{item.shadow_to_ab_distance:.3f} | {item.quotient_spread_bits:.3f} |"
        )
    if output is not None:
        print()
        print(f"CSV: `{output}`")


def main() -> None:
    """Run the shadow-phase probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, required=True)
    parser.add_argument("--cap-bits", type=int, required=True)
    parser.add_argument("--suffix-stop-deficit", type=int, default=32)
    parser.add_argument("--min-arc-length", type=int, default=24)
    parser.add_argument("--parity-sigma-gate", type=float, default=1.2)
    parser.add_argument("--ab-gap-deltas", type=float, nargs="+", default=(0.1, 0.15, 0.2))
    parser.add_argument("--progress-every", type=int, default=0)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    length, odd_steps = args.row
    suffix_start = args.cap_bits
    suffix_stop = length - args.suffix_stop_deficit
    if suffix_stop <= suffix_start:
        raise SystemExit("suffix-stop-deficit leaves no suffix interval")

    ab_profile = cyclic_cocycle_profile(uniform_ab_parity_vector(length, odd_steps))
    _summary, language_records = scan_row_cap(
        args.row,
        cap_bits=args.cap_bits,
        return_thresholds=(0.0,),
        progress_every=args.progress_every,
        max_starts=None,
        l5_config=None,
        l5_stop_after=None,
        l5_stop_min_centered_scaled_above=None,
    )
    records = tuple(
        shadow_record(
            record,
            suffix_start=suffix_start,
            suffix_stop=suffix_stop,
            min_arc_length=args.min_arc_length,
            ab_profile=ab_profile,
        )
        for record in language_records
    )
    if args.output is not None:
        write_records(args.output, records)
    print_report(
        records,
        output=args.output,
        parity_sigma_gate=args.parity_sigma_gate,
        ab_profile=ab_profile,
        ab_gap_deltas=tuple(args.ab_gap_deltas),
    )


if __name__ == "__main__":
    main()
