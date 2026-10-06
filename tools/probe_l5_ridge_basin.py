"""Probe L5 forced-phase ridge-basin geometry on low-entry records.

This probe is intentionally scale-aware.  Existing low-entry records are often
non-lift-zero downward-return records, so a ridge-basin *shape* can appear while
the absolute lift-zero scale ``q_* <= U m_A`` fails.  The output keeps those
quantities separate.
"""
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
    centered_negative_ab_defect,
    fraction_to_float,
    integer_shadow_values,
    parse_word,
    prefix_multipliers,
    ratio_to_float,
)
from tools.probe_integer_itinerary_phase_lock import parity_cylinder_residue


@dataclass(frozen=True)
class RidgeBasinRecord:
    """One L5 ridge-basin diagnostic record."""

    source_csv: str
    row: tuple[int, int]
    cap_bits: int
    suffix_start: int
    suffix_stop: int
    suffix_length: int
    start: int
    terminal: int
    endpoint_delta: int
    is_endpoint_cycle: bool
    homogeneous_correction_over_ab_floor: float
    floor_ratio: float
    centered_green_defect: float
    centered_green_scaled_n: float
    q_b: int
    q_b_over_ab_floor: float
    suffix_residue_r2: int
    suffix_modulus: int
    q_b_mod_suffix: int
    q_b_suffix_congruent: bool
    q_b_minus_suffix_residue: int
    q_b_pinned_by_suffix: bool
    prefix_odd_steps_s_b: int
    prefix_offset_a_b: int
    prefix_low_residue_r_p: int
    prefix_low_residue_positive: bool
    prefix_base_q_p: int
    q_b_minus_prefix_base_q_p: int
    r2_prefix_lift: int
    r2_prefix_lift_low: bool
    r2_prefix_lift_zero: bool
    q_min_over_ab_floor: float
    q_min_arg: int
    q_min_in_suffix: bool
    suffix_min_q_over_ab_floor: float
    high_suffix_escape: bool
    scale_gate_pass: bool
    theta_all_over_ab_floor: float
    theta_out_over_ab_floor: float
    theta_arg: int
    theta_arg_in_suffix: bool
    entrance_gap_all_over_ab_floor: float
    entrance_gap_out_over_ab_floor: float
    lambda_out_over_ab_floor: float
    lambda_out_arg: int
    lambda_out_pass: bool
    s_j_u_arg: int
    s_out_u_arg: int
    s_j_u_gap_over_ab_floor: float
    s_out_u_gap_over_ab_floor: float
    bad_interval_lower_over_ab_floor: float
    bad_interval_upper_over_ab_floor: float
    bad_interval_nonempty: bool
    bad_alpha_suffix_x: int
    bad_alpha_lambda_x: int
    bad_alpha_source: str
    bad_first_x: int
    bad_last_x: int
    bad_last_ge_suffix_modulus: bool
    bad_integer_count: int
    q_p_in_bad_interval: bool
    q_p_minus_bad_last_x: int
    r2_in_bad_interval: bool
    bad_low_prefix_lift_count: int
    first_bad_low_prefix_x: int | None
    first_bad_low_prefix_r: int | None
    bad_suffix_prefix_lift_count: int
    first_bad_suffix_prefix_x: int | None
    entrance_arg: int
    entrance_arg_in_suffix: bool
    ridge_basin_all_score: float
    ridge_basin_out_score: float
    ridge_basin_suffix_score: float
    ridge_basin_out_arg: int
    ridge_basin_out_ab_height: float
    ridge_basin_out_q_rel: float
    s_out_contact_height_margin: float
    ridge_basin_threshold: float
    ridge_basin_moving_threshold: float
    ridge_basin_moving_margin: float
    ridge_basin_out_pass: bool
    ridge_basin_moving_pass: bool
    entrance_bad_cell: bool
    moving_bad_cell: bool
    moving_lambda_disagreement: bool
    theorem_shape_pass: bool
    theorem_moving_shape_pass: bool
    theorem_gate_pass: bool
    word: str


def cyclic_segment_multiplier(
    prefix: tuple[Fraction, ...],
    *,
    linear_part: Fraction,
    start: int,
    stop: int,
) -> Fraction:
    """Return homogeneous product from ``start`` forward cyclically to ``stop``."""
    if start <= stop:
        return prefix[stop] / prefix[start]
    return linear_part * prefix[stop] / prefix[start]


def finite_quantile(values: tuple[float, ...], fraction: float) -> float:
    """Return nearest-rank quantile over finite values."""
    finite = sorted(value for value in values if isfinite(value))
    if not finite:
        return float("nan")
    return finite[round(fraction * (len(finite) - 1))]


def profile(values: tuple[float, ...]) -> tuple[float, float, float, float]:
    """Return min/q50/q90/top over finite values."""
    finite = tuple(value for value in values if isfinite(value))
    if not finite:
        return (float("nan"), float("nan"), float("nan"), float("nan"))
    return min(finite), median(finite), finite_quantile(finite, 0.9), max(finite)


def fmt(value: float) -> str:
    """Format compact floats for Markdown tables."""
    if not isfinite(value):
        return "-"
    if abs(value) >= 100:
        return f"{value:.2f}"
    if abs(value) >= 10:
        return f"{value:.3f}"
    return f"{value:.4f}"


def fmt_profile(values: tuple[float, float, float, float]) -> str:
    """Format min/q50/q90/top."""
    return "/".join(fmt(value) for value in values)


def floor_fraction(value: Fraction) -> int:
    """Return ``floor(value)``."""
    return value.numerator // value.denominator


def ceil_fraction(value: Fraction) -> int:
    """Return ``ceil(value)``."""
    return -((-value.numerator) // value.denominator)


def ceil_div(numerator: int, denominator: int) -> int:
    """Return ``ceil(numerator / denominator)`` for positive denominator."""
    if denominator <= 0:
        raise ValueError("denominator must be positive")
    return -((-numerator) // denominator)


def residue_hits_interval(
    *,
    residue: int,
    modulus: int,
    first: int,
    last: int,
) -> tuple[int, int | None]:
    """Count integers in ``[first,last]`` congruent to ``residue`` modulo ``modulus``."""
    if modulus <= 0:
        raise ValueError("modulus must be positive")
    if first > last:
        return 0, None
    residue %= modulus
    first_k = ceil_div(first - residue, modulus)
    last_k = (last - residue) // modulus
    if first_k > last_k:
        return 0, None
    return last_k - first_k + 1, residue + first_k * modulus


def prefix_affine_data(word: tuple[int, ...]) -> tuple[int, int]:
    """Return ``(s_B,A_B)`` for ``q_B=(3^s_B R + A_B)/2^B``."""
    odd_steps = 0
    offset = 0
    for index, bit in enumerate(word):
        if bit:
            offset = 3 * offset + (1 << index)
            odd_steps += 1
    return odd_steps, offset


def score_row(
    row: dict[str, str],
    *,
    source_csv: Path,
    deficit_cap: int,
    floor_gate: float,
    centered_scaled_gate: float,
    scale_u: float,
) -> RidgeBasinRecord:
    """Score one low-entry CSV row for L5 ridge-basin geometry."""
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
    suffix_length = suffix_stop - suffix_start
    suffix_modulus = 1 << suffix_length

    start = int(row["start"])
    terminal = int(row["terminal"])
    endpoint_delta = terminal - start
    profile_obj = cyclic_cocycle_profile(word)
    ab_profile = cyclic_cocycle_profile(uniform_ab_parity_vector(length, odd_steps))
    ab_floor = ab_profile.floor_coordinate
    delta_gap = 1 - profile_obj.linear_part
    correction = Fraction(endpoint_delta, 1) / delta_gap
    correction_over_ab_floor = ratio_to_float(correction, ab_floor)
    floor_ratio = ratio_to_float(profile_obj.floor_coordinate, ab_floor)
    centered_green, _defects = centered_negative_ab_defect(profile_obj, ab_profile)

    shadow = integer_shadow_values(start, word)[:-1]
    multipliers = prefix_multipliers(word)[:-1]
    q_b = shadow[suffix_start]
    suffix = word[suffix_start:suffix_stop]
    suffix_residue = parity_cylinder_residue(suffix)
    q_b_mod_suffix = q_b % suffix_modulus
    q_b_suffix_congruent = q_b_mod_suffix == suffix_residue
    prefix_odd_steps, prefix_offset = prefix_affine_data(word[:suffix_start])
    prefix_modulus = 1 << suffix_start
    prefix_lift_modulus = 1 << suffix_stop
    inverse_prefix_multiplier = pow(
        pow(3, prefix_odd_steps, prefix_lift_modulus),
        -1,
        prefix_lift_modulus,
    )
    prefix_low_residue = (-inverse_prefix_multiplier * prefix_offset) % prefix_modulus
    prefix_low_residue_positive = prefix_low_residue != 0
    prefix_base_q = (pow(3, prefix_odd_steps) * prefix_low_residue + prefix_offset) // prefix_modulus
    r2_prefix_lift = (
        inverse_prefix_multiplier * (prefix_modulus * suffix_residue - prefix_offset)
    ) % prefix_lift_modulus
    r2_prefix_lift_low = 1 <= r2_prefix_lift < prefix_modulus
    r2_prefix_lift_zero = r2_prefix_lift == 0
    q_min = min(shadow)
    q_min_arg = shadow.index(q_min)
    q_min_over_ab_floor = ratio_to_float(Fraction(q_min, 1), ab_floor)
    q_rel = tuple(Fraction(value - q_min, 1) / ab_floor for value in shadow)
    ab_height = tuple((value - ab_floor) / ab_floor for value in ab_profile.fixed_points)

    floor_gate_fraction = Fraction(str(floor_gate))
    centered_epsilon_fraction = Fraction(str(centered_scaled_gate)) / length
    scale_u_fraction = Fraction(str(scale_u))
    centered_epsilon = fraction_to_float(centered_epsilon_fraction)
    lower_gap = tuple(
        fraction_to_float(
            floor_gate_fraction + ab_height[index] - centered_epsilon_fraction - Fraction(shadow[index], 1) / ab_floor
        )
        for index in range(length)
    )
    theta_terms = tuple(lower_gap[index] / fraction_to_float(multipliers[index]) for index in range(length))
    theta_arg, theta_all = max(enumerate(theta_terms), key=lambda item: item[1])
    out_indices = tuple(index for index in range(length) if not suffix_start <= index < suffix_stop)
    theta_out_arg, theta_out = max(
        ((index, theta_terms[index]) for index in out_indices),
        key=lambda item: item[1],
    )

    entrance_terms: list[tuple[int, float]] = []
    entrance_out_terms: list[tuple[int, float]] = []
    u_terms: list[tuple[int, float]] = []
    u_suffix_terms: list[tuple[int, float]] = []
    u_out_terms: list[tuple[int, float]] = []
    entrance_out_exact_terms: list[tuple[int, Fraction]] = []
    u_suffix_exact_terms: list[tuple[int, Fraction]] = []
    u_out_exact_terms: list[tuple[int, Fraction]] = []
    linear_part = profile_obj.linear_part
    for index in range(length):
        product_to_entrance = cyclic_segment_multiplier(
            multipliers + (linear_part,),
            linear_part=linear_part,
            start=index,
            stop=suffix_start,
        )
        q_over_ab_floor = Fraction(shadow[index], 1) / ab_floor
        lower_gap_exact = floor_gate_fraction + ab_height[index] - centered_epsilon_fraction - q_over_ab_floor
        entrance_exact = Fraction(q_b, 1) + ab_floor * product_to_entrance * lower_gap_exact
        u_gap_exact = product_to_entrance * (scale_u_fraction - q_over_ab_floor)
        u_endpoint_exact = Fraction(q_b, 1) + ab_floor * u_gap_exact
        value = fraction_to_float(product_to_entrance) * lower_gap[index]
        entrance_terms.append((index, value))
        if index in out_indices:
            entrance_out_terms.append((index, value))
            entrance_out_exact_terms.append((index, entrance_exact))
        u_gap = fraction_to_float(u_gap_exact)
        u_terms.append((index, u_gap))
        if suffix_start <= index < suffix_stop:
            u_suffix_terms.append((index, u_gap))
            u_suffix_exact_terms.append((index, u_endpoint_exact))
        else:
            u_out_terms.append((index, u_gap))
            u_out_exact_terms.append((index, u_endpoint_exact))
    entrance_arg, entrance_gap = max(entrance_terms, key=lambda item: item[1])
    entrance_out_arg, entrance_out_gap = max(entrance_out_terms, key=lambda item: item[1])
    s_j_arg, s_j_u_gap = max(u_suffix_terms, key=lambda item: item[1])
    s_out_arg, s_out_u_gap = max(u_out_terms, key=lambda item: item[1])
    _lambda_out_exact_arg, lambda_out_exact = max(
        entrance_out_exact_terms,
        key=lambda item: item[1],
    )
    _s_j_exact_arg, s_j_exact = max(u_suffix_exact_terms, key=lambda item: item[1])
    _s_out_exact_arg, s_out_exact = max(u_out_exact_terms, key=lambda item: item[1])
    bad_alpha_suffix = floor_fraction(s_j_exact) + 1
    bad_alpha_lambda = ceil_fraction(lambda_out_exact)
    bad_first_x = max(bad_alpha_suffix, bad_alpha_lambda)
    if bad_alpha_suffix > bad_alpha_lambda:
        bad_alpha_source = "suffix"
    elif bad_alpha_lambda > bad_alpha_suffix:
        bad_alpha_source = "lambda"
    else:
        bad_alpha_source = "tie"
    bad_last_x = floor_fraction(s_out_exact)
    bad_last_ge_suffix_modulus = bad_last_x >= suffix_modulus
    bad_integer_count = max(0, bad_last_x - bad_first_x + 1)
    q_p_in_bad_interval = bad_first_x <= prefix_base_q <= bad_last_x
    q_p_minus_bad_last_x = prefix_base_q - bad_last_x
    r2_in_bad_interval = bad_first_x <= suffix_residue <= bad_last_x
    if prefix_low_residue_positive:
        bad_low_prefix_lift_count, first_bad_low_prefix_x = residue_hits_interval(
            residue=prefix_base_q,
            modulus=suffix_modulus,
            first=bad_first_x,
            last=bad_last_x,
        )
    else:
        bad_low_prefix_lift_count = 0
        first_bad_low_prefix_x = None
    first_bad_low_prefix_r = prefix_low_residue if first_bad_low_prefix_x is not None else None
    if prefix_low_residue_positive and q_b_suffix_congruent:
        bad_suffix_prefix_lift_count, first_bad_suffix_prefix_x = residue_hits_interval(
            residue=suffix_residue,
            modulus=suffix_modulus,
            first=bad_first_x,
            last=bad_last_x,
        )
    else:
        bad_suffix_prefix_lift_count = 0
        first_bad_suffix_prefix_x = None

    ridge_basin_terms = tuple(fraction_to_float(ab_height[index] - q_rel[index]) for index in range(length))
    ridge_basin_all = max(ridge_basin_terms)
    ridge_basin_out_arg, ridge_basin_out = max(
        ((index, ridge_basin_terms[index]) for index in out_indices),
        key=lambda item: item[1],
    )
    ridge_basin_suffix = max(ridge_basin_terms[index] for index in range(suffix_start, suffix_stop))
    ridge_basin_threshold = scale_u - floor_gate + centered_epsilon
    ridge_basin_moving_threshold = q_min_over_ab_floor - floor_gate + centered_epsilon
    s_out_contact_height_margin = fraction_to_float(ab_height[s_out_arg]) + floor_gate - centered_epsilon - scale_u
    suffix_min_q = min(shadow[suffix_start:suffix_stop])
    suffix_min_q_over_ab_floor = ratio_to_float(Fraction(suffix_min_q, 1), ab_floor)
    high_suffix_escape = suffix_min_q_over_ab_floor > scale_u
    scale_gate_pass = q_min_over_ab_floor <= scale_u
    ridge_basin_out_pass = ridge_basin_out > ridge_basin_threshold
    ridge_basin_moving_pass = ridge_basin_out > ridge_basin_moving_threshold
    ridge_basin_moving_margin = ridge_basin_out - ridge_basin_moving_threshold
    lambda_out_pass = entrance_out_gap > 0
    q_b_over_ab_floor = ratio_to_float(Fraction(q_b, 1), ab_floor)
    lambda_out_over_ab_floor = q_b_over_ab_floor + entrance_out_gap
    s_j_u_over_ab_floor = q_b_over_ab_floor + s_j_u_gap
    s_out_u_over_ab_floor = q_b_over_ab_floor + s_out_u_gap
    bad_interval_lower = max(s_j_u_over_ab_floor, lambda_out_over_ab_floor)
    bad_interval_upper = s_out_u_over_ab_floor
    bad_interval_nonempty = bad_interval_upper > s_j_u_over_ab_floor and bad_interval_upper >= lambda_out_over_ab_floor
    entrance_bad_cell = q_b == suffix_residue and high_suffix_escape and scale_gate_pass and not lambda_out_pass
    moving_bad_cell = q_b == suffix_residue and high_suffix_escape and scale_gate_pass and not ridge_basin_moving_pass
    theorem_shape_pass = high_suffix_escape and scale_gate_pass and ridge_basin_out_pass
    theorem_moving_shape_pass = high_suffix_escape and scale_gate_pass and ridge_basin_moving_pass
    theorem_gate_pass = floor_ratio >= floor_gate and centered_green * length <= centered_scaled_gate

    return RidgeBasinRecord(
        source_csv=str(source_csv),
        row=(length, odd_steps),
        cap_bits=cap_bits,
        suffix_start=suffix_start,
        suffix_stop=suffix_stop,
        suffix_length=suffix_length,
        start=start,
        terminal=terminal,
        endpoint_delta=endpoint_delta,
        is_endpoint_cycle=endpoint_delta == 0,
        homogeneous_correction_over_ab_floor=correction_over_ab_floor,
        floor_ratio=floor_ratio,
        centered_green_defect=centered_green,
        centered_green_scaled_n=centered_green * length,
        q_b=q_b,
        q_b_over_ab_floor=q_b_over_ab_floor,
        suffix_residue_r2=suffix_residue,
        suffix_modulus=suffix_modulus,
        q_b_mod_suffix=q_b_mod_suffix,
        q_b_suffix_congruent=q_b_suffix_congruent,
        q_b_minus_suffix_residue=q_b - suffix_residue,
        q_b_pinned_by_suffix=q_b == suffix_residue,
        prefix_odd_steps_s_b=prefix_odd_steps,
        prefix_offset_a_b=prefix_offset,
        prefix_low_residue_r_p=prefix_low_residue,
        prefix_low_residue_positive=prefix_low_residue_positive,
        prefix_base_q_p=prefix_base_q,
        q_b_minus_prefix_base_q_p=q_b - prefix_base_q,
        r2_prefix_lift=r2_prefix_lift,
        r2_prefix_lift_low=r2_prefix_lift_low,
        r2_prefix_lift_zero=r2_prefix_lift_zero,
        q_min_over_ab_floor=q_min_over_ab_floor,
        q_min_arg=q_min_arg,
        q_min_in_suffix=suffix_start <= q_min_arg < suffix_stop,
        suffix_min_q_over_ab_floor=suffix_min_q_over_ab_floor,
        high_suffix_escape=high_suffix_escape,
        scale_gate_pass=scale_gate_pass,
        theta_all_over_ab_floor=theta_all,
        theta_out_over_ab_floor=theta_out,
        theta_arg=theta_arg,
        theta_arg_in_suffix=suffix_start <= theta_arg < suffix_stop,
        entrance_gap_all_over_ab_floor=entrance_gap,
        entrance_gap_out_over_ab_floor=entrance_out_gap,
        lambda_out_over_ab_floor=lambda_out_over_ab_floor,
        lambda_out_arg=entrance_out_arg,
        lambda_out_pass=lambda_out_pass,
        s_j_u_arg=s_j_arg,
        s_out_u_arg=s_out_arg,
        s_j_u_gap_over_ab_floor=s_j_u_gap,
        s_out_u_gap_over_ab_floor=s_out_u_gap,
        bad_interval_lower_over_ab_floor=bad_interval_lower,
        bad_interval_upper_over_ab_floor=bad_interval_upper,
        bad_interval_nonempty=bad_interval_nonempty,
        bad_alpha_suffix_x=bad_alpha_suffix,
        bad_alpha_lambda_x=bad_alpha_lambda,
        bad_alpha_source=bad_alpha_source,
        bad_first_x=bad_first_x,
        bad_last_x=bad_last_x,
        bad_last_ge_suffix_modulus=bad_last_ge_suffix_modulus,
        bad_integer_count=bad_integer_count,
        q_p_in_bad_interval=q_p_in_bad_interval,
        q_p_minus_bad_last_x=q_p_minus_bad_last_x,
        r2_in_bad_interval=r2_in_bad_interval,
        bad_low_prefix_lift_count=bad_low_prefix_lift_count,
        first_bad_low_prefix_x=first_bad_low_prefix_x,
        first_bad_low_prefix_r=first_bad_low_prefix_r,
        bad_suffix_prefix_lift_count=bad_suffix_prefix_lift_count,
        first_bad_suffix_prefix_x=first_bad_suffix_prefix_x,
        entrance_arg=entrance_arg,
        entrance_arg_in_suffix=suffix_start <= entrance_arg < suffix_stop,
        ridge_basin_all_score=ridge_basin_all,
        ridge_basin_out_score=ridge_basin_out,
        ridge_basin_suffix_score=ridge_basin_suffix,
        ridge_basin_out_arg=ridge_basin_out_arg,
        ridge_basin_out_ab_height=fraction_to_float(ab_height[ridge_basin_out_arg]),
        ridge_basin_out_q_rel=fraction_to_float(q_rel[ridge_basin_out_arg]),
        s_out_contact_height_margin=s_out_contact_height_margin,
        ridge_basin_threshold=ridge_basin_threshold,
        ridge_basin_moving_threshold=ridge_basin_moving_threshold,
        ridge_basin_moving_margin=ridge_basin_moving_margin,
        ridge_basin_out_pass=ridge_basin_out_pass,
        ridge_basin_moving_pass=ridge_basin_moving_pass,
        entrance_bad_cell=entrance_bad_cell,
        moving_bad_cell=moving_bad_cell,
        moving_lambda_disagreement=lambda_out_pass != ridge_basin_moving_pass,
        theorem_shape_pass=theorem_shape_pass,
        theorem_moving_shape_pass=theorem_moving_shape_pass,
        theorem_gate_pass=theorem_gate_pass,
        word=row["word"],
    )


def read_records(
    paths: tuple[Path, ...],
    *,
    deficit_cap: int,
    floor_gate: float,
    centered_scaled_gate: float,
    scale_u: float,
) -> tuple[RidgeBasinRecord, ...]:
    """Read and score low-entry CSVs."""
    records: list[RidgeBasinRecord] = []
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
                        scale_u=scale_u,
                    )
                )
    return tuple(records)


def write_records(path: Path, records: tuple[RidgeBasinRecord, ...]) -> None:
    """Write scored records to CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "source_csv",
        "length",
        "odd_steps",
        "cap_bits",
        "suffix_start",
        "suffix_stop",
        "suffix_length",
        "start",
        "terminal",
        "endpoint_delta",
        "is_endpoint_cycle",
        "homogeneous_correction_over_ab_floor",
        "floor_ratio",
        "centered_green_defect",
        "centered_green_scaled_n",
        "q_b",
        "q_b_over_ab_floor",
        "suffix_residue_r2",
        "suffix_modulus",
        "q_b_mod_suffix",
        "q_b_suffix_congruent",
        "q_b_minus_suffix_residue",
        "q_b_pinned_by_suffix",
        "prefix_odd_steps_s_b",
        "prefix_offset_a_b",
        "prefix_low_residue_r_p",
        "prefix_low_residue_positive",
        "prefix_base_q_p",
        "q_b_minus_prefix_base_q_p",
        "r2_prefix_lift",
        "r2_prefix_lift_low",
        "r2_prefix_lift_zero",
        "q_min_over_ab_floor",
        "q_min_arg",
        "q_min_in_suffix",
        "suffix_min_q_over_ab_floor",
        "high_suffix_escape",
        "scale_gate_pass",
        "theta_all_over_ab_floor",
        "theta_out_over_ab_floor",
        "theta_arg",
        "theta_arg_in_suffix",
        "entrance_gap_all_over_ab_floor",
        "entrance_gap_out_over_ab_floor",
        "lambda_out_over_ab_floor",
        "lambda_out_arg",
        "lambda_out_pass",
        "s_j_u_arg",
        "s_out_u_arg",
        "s_j_u_gap_over_ab_floor",
        "s_out_u_gap_over_ab_floor",
        "bad_interval_lower_over_ab_floor",
        "bad_interval_upper_over_ab_floor",
        "bad_interval_nonempty",
        "bad_alpha_suffix_x",
        "bad_alpha_lambda_x",
        "bad_alpha_source",
        "bad_first_x",
        "bad_last_x",
        "bad_last_ge_suffix_modulus",
        "bad_integer_count",
        "q_p_in_bad_interval",
        "q_p_minus_bad_last_x",
        "r2_in_bad_interval",
        "bad_low_prefix_lift_count",
        "first_bad_low_prefix_x",
        "first_bad_low_prefix_r",
        "bad_suffix_prefix_lift_count",
        "first_bad_suffix_prefix_x",
        "entrance_arg",
        "entrance_arg_in_suffix",
        "ridge_basin_all_score",
        "ridge_basin_out_score",
        "ridge_basin_suffix_score",
        "ridge_basin_out_arg",
        "ridge_basin_out_ab_height",
        "ridge_basin_out_q_rel",
        "s_out_contact_height_margin",
        "ridge_basin_threshold",
        "ridge_basin_moving_threshold",
        "ridge_basin_moving_margin",
        "ridge_basin_out_pass",
        "ridge_basin_moving_pass",
        "entrance_bad_cell",
        "moving_bad_cell",
        "moving_lambda_disagreement",
        "theorem_shape_pass",
        "theorem_moving_shape_pass",
        "theorem_gate_pass",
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
                    record.suffix_length,
                    record.start,
                    record.terminal,
                    record.endpoint_delta,
                    int(record.is_endpoint_cycle),
                    f"{record.homogeneous_correction_over_ab_floor:.17g}",
                    f"{record.floor_ratio:.17g}",
                    f"{record.centered_green_defect:.17g}",
                    f"{record.centered_green_scaled_n:.17g}",
                    record.q_b,
                    f"{record.q_b_over_ab_floor:.17g}",
                    record.suffix_residue_r2,
                    record.suffix_modulus,
                    record.q_b_mod_suffix,
                    int(record.q_b_suffix_congruent),
                    record.q_b_minus_suffix_residue,
                    int(record.q_b_pinned_by_suffix),
                    record.prefix_odd_steps_s_b,
                    record.prefix_offset_a_b,
                    record.prefix_low_residue_r_p,
                    int(record.prefix_low_residue_positive),
                    record.prefix_base_q_p,
                    record.q_b_minus_prefix_base_q_p,
                    record.r2_prefix_lift,
                    int(record.r2_prefix_lift_low),
                    int(record.r2_prefix_lift_zero),
                    f"{record.q_min_over_ab_floor:.17g}",
                    record.q_min_arg,
                    int(record.q_min_in_suffix),
                    f"{record.suffix_min_q_over_ab_floor:.17g}",
                    int(record.high_suffix_escape),
                    int(record.scale_gate_pass),
                    f"{record.theta_all_over_ab_floor:.17g}",
                    f"{record.theta_out_over_ab_floor:.17g}",
                    record.theta_arg,
                    int(record.theta_arg_in_suffix),
                    f"{record.entrance_gap_all_over_ab_floor:.17g}",
                    f"{record.entrance_gap_out_over_ab_floor:.17g}",
                    f"{record.lambda_out_over_ab_floor:.17g}",
                    record.lambda_out_arg,
                    int(record.lambda_out_pass),
                    record.s_j_u_arg,
                    record.s_out_u_arg,
                    f"{record.s_j_u_gap_over_ab_floor:.17g}",
                    f"{record.s_out_u_gap_over_ab_floor:.17g}",
                    f"{record.bad_interval_lower_over_ab_floor:.17g}",
                    f"{record.bad_interval_upper_over_ab_floor:.17g}",
                    int(record.bad_interval_nonempty),
                    record.bad_alpha_suffix_x,
                    record.bad_alpha_lambda_x,
                    record.bad_alpha_source,
                    record.bad_first_x,
                    record.bad_last_x,
                    int(record.bad_last_ge_suffix_modulus),
                    record.bad_integer_count,
                    int(record.q_p_in_bad_interval),
                    record.q_p_minus_bad_last_x,
                    int(record.r2_in_bad_interval),
                    record.bad_low_prefix_lift_count,
                    record.first_bad_low_prefix_x if record.first_bad_low_prefix_x is not None else "",
                    record.first_bad_low_prefix_r if record.first_bad_low_prefix_r is not None else "",
                    record.bad_suffix_prefix_lift_count,
                    record.first_bad_suffix_prefix_x if record.first_bad_suffix_prefix_x is not None else "",
                    record.entrance_arg,
                    int(record.entrance_arg_in_suffix),
                    f"{record.ridge_basin_all_score:.17g}",
                    f"{record.ridge_basin_out_score:.17g}",
                    f"{record.ridge_basin_suffix_score:.17g}",
                    record.ridge_basin_out_arg,
                    f"{record.ridge_basin_out_ab_height:.17g}",
                    f"{record.ridge_basin_out_q_rel:.17g}",
                    f"{record.s_out_contact_height_margin:.17g}",
                    f"{record.ridge_basin_threshold:.17g}",
                    f"{record.ridge_basin_moving_threshold:.17g}",
                    f"{record.ridge_basin_moving_margin:.17g}",
                    int(record.ridge_basin_out_pass),
                    int(record.ridge_basin_moving_pass),
                    int(record.entrance_bad_cell),
                    int(record.moving_bad_cell),
                    int(record.moving_lambda_disagreement),
                    int(record.theorem_shape_pass),
                    int(record.theorem_moving_shape_pass),
                    int(record.theorem_gate_pass),
                    record.word,
                )
            )


def print_group(label: str, records: tuple[RidgeBasinRecord, ...]) -> None:
    """Print one aggregate summary row."""
    if not records:
        print(f"| {label} | `0` | - | - | - | - | - | - | - | - | - | - | - | - | - | - |")
        return
    print(
        f"| {label} | `{len(records)}` | "
        f"{fmt_profile(profile(tuple(item.q_min_over_ab_floor for item in records)))} | "
        f"{fmt_profile(profile(tuple(item.theta_all_over_ab_floor for item in records)))} | "
        f"{fmt_profile(profile(tuple(item.entrance_gap_out_over_ab_floor for item in records)))} | "
        f"{fmt_profile(profile(tuple(item.ridge_basin_out_score for item in records)))} | "
        f"`{sum(item.q_b_pinned_by_suffix for item in records)}` | "
        f"`{sum(item.high_suffix_escape for item in records)}` | "
        f"`{sum(item.scale_gate_pass for item in records)}` | "
        f"`{sum(item.lambda_out_pass for item in records)}` | "
        f"`{sum(item.bad_integer_count > 0 for item in records)}` | "
        f"`{sum(item.q_p_in_bad_interval for item in records)}` | "
        f"`{sum(item.bad_low_prefix_lift_count > 0 for item in records)}` | "
        f"`{sum(item.bad_suffix_prefix_lift_count > 0 for item in records)}` | "
        f"`{sum(item.entrance_bad_cell for item in records)}` | "
        f"`{sum(item.moving_lambda_disagreement for item in records)}` |"
    )


def print_report(
    records: tuple[RidgeBasinRecord, ...],
    *,
    floor_gate: float,
    centered_scaled_gate: float,
    scale_u: float,
    top_k: int,
    record_csv: Path | None,
) -> None:
    """Print a compact Markdown report."""
    print("# L5 Ridge-Basin Probe")
    print()
    print("Gates:")
    print()
    print(f"- floor gate `f={floor_gate:g}`")
    print(f"- centered gate `nG_A^- <= {centered_scaled_gate:g}`")
    print(f"- lift-zero scale proxy `q_* <= {scale_u:g} m_A`")
    print()
    print(
        "| group | count | q*/m_A min/q50/q90/top | Theta_all min/q50/q90/top | "
        "entrance out gap min/q50/q90/top | S_out min/q50/q90/top | "
        "q_B pinned | high suffix | scale pass | lambda out pass | "
        "bad interval | Q_p hit | low-prefix hit | suffix-prefix hit | "
        "entrance bad cell | pass disagreement |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    print_group("all", records)
    print_group(
        "high suffix",
        tuple(item for item in records if item.high_suffix_escape),
    )
    print_group(
        "scale pass",
        tuple(item for item in records if item.scale_gate_pass),
    )
    print_group(
        "high suffix + scale",
        tuple(item for item in records if item.high_suffix_escape and item.scale_gate_pass),
    )
    print_group(
        "theorem gate",
        tuple(item for item in records if item.theorem_gate_pass),
    )
    print_group(
        "pinned + high suffix + scale",
        tuple(
            item for item in records if item.q_b_pinned_by_suffix and item.high_suffix_escape and item.scale_gate_pass
        ),
    )
    print_group(
        "entrance bad cell",
        tuple(item for item in records if item.entrance_bad_cell),
    )
    print()

    selected = sorted(
        records,
        key=lambda item: (
            item.high_suffix_escape,
            item.scale_gate_pass,
            item.entrance_bad_cell,
            not item.lambda_out_pass,
            item.entrance_gap_out_over_ab_floor,
            item.floor_ratio,
        ),
        reverse=True,
    )[:top_k]
    if selected:
        print(
            "| selected | row | B | start | floor | nG_A^- | E/m_A | q*/m_A | "
            "q_B pinned | q_B suffix congruent | q_B-Q_p | suffix min q/m_A | "
            "S_out | moving threshold | out arg | h_A/m_A | qrel/m_A | "
            "height margin | Theta_all | lambda out gap | lambda out arg | "
            "alpha source | bad interval count | Q_p-beta | Q_p hit | "
            "low-prefix hits | suffix-prefix hits | bad cell |"
        )
        print(
            "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"
            "---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"
            "---:|---:|"
        )
        for item in selected:
            print(
                f"| top shape | `({item.row[0]},{item.row[1]})` | `{item.cap_bits}` | "
                f"`{item.start}` | {fmt(item.floor_ratio)} | "
                f"{fmt(item.centered_green_scaled_n)} | "
                f"{fmt(item.homogeneous_correction_over_ab_floor)} | "
                f"{fmt(item.q_min_over_ab_floor)} | "
                f"`{int(item.q_b_pinned_by_suffix)}` | "
                f"`{int(item.q_b_suffix_congruent)}` | "
                f"`{item.q_b_minus_prefix_base_q_p}` | "
                f"{fmt(item.suffix_min_q_over_ab_floor)} | "
                f"{fmt(item.ridge_basin_out_score)} | "
                f"{fmt(item.ridge_basin_moving_threshold)} | `{item.ridge_basin_out_arg}` | "
                f"{fmt(item.ridge_basin_out_ab_height)} | "
                f"{fmt(item.ridge_basin_out_q_rel)} | "
                f"{fmt(item.s_out_contact_height_margin)} | "
                f"{fmt(item.theta_all_over_ab_floor)} | "
                f"{fmt(item.entrance_gap_out_over_ab_floor)} | "
                f"`{item.lambda_out_arg}` | "
                f"`{item.bad_alpha_source}` | "
                f"`{item.bad_integer_count}` | "
                f"`{item.q_p_minus_bad_last_x}` | "
                f"`{int(item.q_p_in_bad_interval)}` | "
                f"`{item.bad_low_prefix_lift_count}` | "
                f"`{item.bad_suffix_prefix_lift_count}` | "
                f"`{int(item.entrance_bad_cell)}` |"
            )
    if record_csv is not None:
        print()
        print(f"CSV: `{record_csv}`")


def main() -> None:
    """Run the L5 ridge-basin probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--low-entry-csv", action="append", type=Path, required=True)
    parser.add_argument("--deficit-cap", type=int, default=24)
    parser.add_argument("--floor-gate", type=float, default=0.15)
    parser.add_argument("--centered-scaled-gate", type=float, default=10.0)
    parser.add_argument("--scale-u", type=float, default=1.0)
    parser.add_argument("--top-k", type=int, default=10)
    parser.add_argument("--record-csv", type=Path)
    args = parser.parse_args()

    records = read_records(
        tuple(args.low_entry_csv),
        deficit_cap=args.deficit_cap,
        floor_gate=args.floor_gate,
        centered_scaled_gate=args.centered_scaled_gate,
        scale_u=args.scale_u,
    )
    if args.record_csv is not None:
        write_records(args.record_csv, records)
    print_report(
        records,
        floor_gate=args.floor_gate,
        centered_scaled_gate=args.centered_scaled_gate,
        scale_u=args.scale_u,
        top_k=args.top_k,
        record_csv=args.record_csv,
    )


if __name__ == "__main__":
    main()
