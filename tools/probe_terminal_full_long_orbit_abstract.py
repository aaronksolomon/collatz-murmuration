#!/usr/bin/env python3
"""Probe abstract N>2 terminal-full profiles and their first obstruction."""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import math
import time
from collections import Counter
from datetime import date
from fractions import Fraction
from pathlib import Path
from typing import TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_aperiodic_geo_near_failures import build_record  # noqa: E402
from tools.probe_local_ladder_chain_charging import canonical, centered_walk  # noqa: E402

CSV_FIELDS = [
    "u",
    "tau",
    "m",
    "N",
    "zero_positions",
    "C",
    "c",
    "cohomology_solvable",
    "minimal_g",
    "minimal_g_sum",
    "minimal_g_nonnegative",
    "candidate_g",
    "candidate_g_sum",
    "original_H",
    "elementary_h",
    "global_min_relative",
    "global_max_relative",
    "global_range",
    "lower_overshoot",
    "upper_overshoot",
    "total_overshoot",
    "expected_overshoot_h",
    "range_equals_two",
    "total_overshoot_equals_h",
    "first_below_phase",
    "first_above_phase",
    "first_below_residue",
    "first_below_tau_coord",
    "first_above_residue",
    "first_above_tau_coord",
    "zeta_by_residue",
    "zeta_change_count",
    "zeta_is_constant",
    "zeta_lift_increments",
    "zeta_lift_cumulative",
    "zeta_lift_range",
    "range_formula_H_plus_hD",
    "range_formula_matches",
    "range_minus_H_over_h",
    "column_baselines",
    "column_baseline_range",
    "column_baseline_range_over_h",
    "column_baseline_deltas",
    "column_baseline_deltas_over_h",
    "column_baseline_delta_plus_z_over_u",
    "column_baseline_delta_plus_z_over_u_over_h",
    "column_zeta_deltas_mod_N",
    "scaled_baselines",
    "scaled_baseline_deltas",
    "scaled_baseline_congruence_residuals",
    "scaled_baseline_congruence_holds",
    "column_transition_records",
    "baseline_n_sequence",
    "baseline_n_sum",
    "baseline_n_sum_expected",
    "baseline_n_sum_matches",
    "baseline_n_mean",
    "z_over_2m",
    "z_divisible_by_2m",
    "baseline_centered_steps",
    "baseline_centered_partial_sums",
    "baseline_n_constant",
    "column_baseline_constant",
    "zeta_nonconstant_and_n_constant",
    "zeta_nonconstant_and_B_constant",
    "phase_deltas_mod_N",
    "two_phase_deltas_mod_N",
    "z_over_m",
    "z_divisible_by_m",
    "constant_B_phase_congruence_holds",
    "phase_delta_distinct_values",
    "phase_delta_constant",
    "phase_delta_values_differ_by_N_over_2",
    "affine_phase_symmetry_exists",
    "affine_phase_symmetry_a",
    "affine_phase_symmetry_b",
    "affine_phase_symmetry_period",
    "primitive_root_length",
    "global_range_minus_H",
    "global_range_minus_H_over_h",
    "first_zeta_mismatch_residue",
    "first_zeta_mismatch_next_residue",
    "first_zeta_mismatch_delta",
    "mismatch_phases",
    "mismatch_levels",
    "mismatch_pair_differences",
    "mismatch_max_abs_difference",
    "mismatch_realizes_range_two",
    "mismatch_realizing_pairs",
    "adjacent_q",
    "adjacent_r",
    "adjacent_H",
    "adjacent_H_matches_2_minus_H",
    "adjacent_complement_identity",
    "adjacent_terminal_binary",
    "adjacent_q_is_global_min",
    "adjacent_r_is_global_max",
    "adjacent_height_positive",
    "global_min_locations",
    "global_max_locations",
    "audit_q",
    "audit_r",
    "audit_q_original",
    "audit_r_original",
    "audit_H",
    "audit_delta_profile",
    "audit_q_on_original_tau_ladder",
    "audit_r_on_original_tau_ladder",
    "adjacent_q_distance_to_nearest_min",
    "candidate_primitive",
    "candidate_positive_multiplier",
    "audit_accepted",
    "audit_terminal_full_all_active",
    "audit_tau",
    "audit_N",
    "audit_tau_is_u_half",
    "failure_stage",
]


def _period(g: tuple[int, ...]) -> int | None:
    u = len(g)
    for period in range(1, u):
        if u % period == 0 and all(g[index] == g[index % period] for index in range(u)):
            return period
    return None


def _is_primitive(g: tuple[int, ...]) -> bool:
    return _period(g) is None


def _positive_multiplier(g: tuple[int, ...]) -> bool:
    u = len(g)
    z = sum(g)
    return 2 ** (u + z) > 3**u


def _canonical_with_shift(g: tuple[int, ...]) -> tuple[tuple[int, ...], int]:
    u = len(g)
    value, shift = min((tuple(g[(shift + index) % u] for index in range(u)), shift) for shift in range(u))
    return value, shift


def _orbit_indices(u: int, tau: int, residue: int, n: int) -> tuple[int, ...]:
    return tuple((residue + step * tau) % u for step in range(n))


def _tau_coordinate(index: int, tau: int, m: int, n: int) -> int:
    residue = index % m
    value = residue
    for step in range(n):
        if value == index:
            return step
        value = (value + tau) % (m * n)
    raise ValueError(f"index {index} is not on residue orbit {residue}")


def _balanced_mod_delta(left: int, right: int, modulus: int) -> int:
    delta = (right - left) % modulus
    if delta > modulus // 2:
        delta -= modulus
    return delta


def _affine_phase_symmetry(
    zeta_by_residue: list[int | None], tau: int, m: int, n: int
) -> tuple[bool, int | str, int | str, int | str]:
    if any(value is None for value in zeta_by_residue):
        return False, "", "", ""
    d = tau // m
    for a in range(m):
        for b in range(n):
            if a == 0 and b == 0:
                continue
            if all(
                zeta_by_residue[(s + a) % m] == (zeta_by_residue[s] + b) % n
                for s in range(m)
            ):
                period = a + m * ((b * d) % n)
                if period % (m * n) != 0:
                    return True, a, b, period
    return False, "", "", ""


def _solve_minimal_g(c_values: tuple[int, ...], tau: int, m: int, n: int) -> tuple[bool, tuple[int, ...]]:
    u = len(c_values)
    g = [0] * u
    for residue in range(m):
        orbit = _orbit_indices(u, tau, residue, n)
        b = tuple(c_values[index] for index in orbit)
        if sum(b) != 0:
            return False, ()
        values = [0]
        for step in range(n - 1):
            values.append(values[-1] - 2 * b[step])
        shift = -min(values)
        for index, value in zip(orbit, values, strict=True):
            g[index] = value + shift
    return True, tuple(g)


def _classify_candidate(g: tuple[int, ...], tau: int, n: int) -> dict[str, object]:
    primitive = _is_primitive(g)
    positive = _positive_multiplier(g)
    record = build_record(source="abstract", mode="long_orbit", ordinal=0, attempts=0, g=canonical(g))
    audit_accepted = record is not None
    if not primitive:
        failure = "imprimitive"
    elif not positive:
        failure = "nonpositive_multiplier"
    elif not audit_accepted:
        failure = "audit_rejected"
    elif not record.terminal_full_all_active:
        failure = "not_terminal_full_after_audit"
    elif record.tau != tau:
        failure = "changed_tau_after_audit"
    elif record.u // record.tau_gcd != n:
        failure = "changed_N_after_audit"
    else:
        failure = "survives_as_terminal_full"
    return {
        "candidate_primitive": primitive,
        "candidate_positive_multiplier": positive,
        "audit_accepted": audit_accepted,
        "audit_terminal_full_all_active": record.terminal_full_all_active if record is not None else False,
        "audit_tau": record.tau if record is not None else "",
        "audit_N": record.u // record.tau_gcd if record is not None else "",
        "audit_tau_is_u_half": (2 * record.tau == record.u) if record is not None else False,
        "failure_stage": failure,
        **_audit_endpoint_features(g, record, tau),
    }


def _fraction_to_string(value) -> str:
    if value == "":
        return ""
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def _json_fraction_list(values: list[Fraction]) -> str:
    return json.dumps([_fraction_to_string(value) for value in values])


def _segment_delta(g: tuple[int, ...], start: int, length: int):
    u = len(g)
    z = sum(g)
    return sum(g[(start + offset) % u] for offset in range(length)) - length * Fraction(z, u)


def _pair_delta_profile(g: tuple[int, ...], q: int, r: int) -> tuple:
    u = len(g)
    return tuple(_segment_delta(g, q, length) - _segment_delta(g, r, length) for length in range(u))


def _adjacent_pair_features(  # noqa: C901
    g: tuple[int, ...], tau: int, c_profile: tuple[int, ...]
) -> dict[str, object]:
    if not g:
        return {
            "original_H": "",
            "elementary_h": "",
            "global_min_relative": "",
            "global_max_relative": "",
            "global_range": "",
            "lower_overshoot": "",
            "upper_overshoot": "",
            "total_overshoot": "",
            "expected_overshoot_h": "",
            "range_equals_two": False,
            "total_overshoot_equals_h": False,
            "first_below_phase": "",
            "first_above_phase": "",
            "first_below_residue": "",
            "first_below_tau_coord": "",
            "first_above_residue": "",
            "first_above_tau_coord": "",
            "zeta_by_residue": "[]",
            "zeta_change_count": "",
            "zeta_is_constant": False,
            "zeta_lift_increments": "[]",
            "zeta_lift_cumulative": "[]",
            "zeta_lift_range": "",
            "range_formula_H_plus_hD": "",
            "range_formula_matches": False,
            "range_minus_H_over_h": "",
            "column_baselines": "[]",
            "column_baseline_range": "",
            "column_baseline_range_over_h": "",
            "column_baseline_deltas": "[]",
            "column_baseline_deltas_over_h": "[]",
            "column_baseline_delta_plus_z_over_u": "[]",
            "column_baseline_delta_plus_z_over_u_over_h": "[]",
            "column_zeta_deltas_mod_N": "[]",
            "scaled_baselines": "[]",
            "scaled_baseline_deltas": "[]",
            "scaled_baseline_congruence_residuals": "[]",
            "scaled_baseline_congruence_holds": False,
            "column_transition_records": "[]",
            "baseline_n_sequence": "[]",
            "baseline_n_sum": "",
            "baseline_n_sum_expected": "",
            "baseline_n_sum_matches": False,
            "baseline_n_mean": "",
            "z_over_2m": "",
            "z_divisible_by_2m": False,
            "baseline_centered_steps": "[]",
            "baseline_centered_partial_sums": "[]",
            "baseline_n_constant": False,
            "column_baseline_constant": False,
            "zeta_nonconstant_and_n_constant": False,
            "zeta_nonconstant_and_B_constant": False,
            "phase_deltas_mod_N": "[]",
            "two_phase_deltas_mod_N": "[]",
            "z_over_m": "",
            "z_divisible_by_m": False,
            "constant_B_phase_congruence_holds": False,
            "phase_delta_distinct_values": "[]",
            "phase_delta_constant": False,
            "phase_delta_values_differ_by_N_over_2": False,
            "affine_phase_symmetry_exists": False,
            "affine_phase_symmetry_a": "",
            "affine_phase_symmetry_b": "",
            "affine_phase_symmetry_period": "",
            "primitive_root_length": "",
            "global_range_minus_H": "",
            "global_range_minus_H_over_h": "",
            "first_zeta_mismatch_residue": "",
            "first_zeta_mismatch_next_residue": "",
            "first_zeta_mismatch_delta": "",
            "mismatch_phases": "[]",
            "mismatch_levels": "[]",
            "mismatch_pair_differences": "[]",
            "mismatch_max_abs_difference": "",
            "mismatch_realizes_range_two": False,
            "mismatch_realizing_pairs": "[]",
            "adjacent_q": "",
            "adjacent_r": "",
            "adjacent_H": "",
            "adjacent_H_matches_2_minus_H": False,
            "adjacent_complement_identity": False,
            "adjacent_terminal_binary": False,
            "adjacent_q_is_global_min": False,
            "adjacent_r_is_global_max": False,
            "adjacent_height_positive": False,
            "global_min_locations": "[]",
            "global_max_locations": "[]",
            "adjacent_q_distance_to_nearest_min": "",
        }
    u = len(g)
    m = math.gcd(u, tau)
    n = u // m
    levels = centered_walk(g)
    original_h = levels[tau]
    elementary_h = 2 - original_h
    min_relative = min(levels)
    max_relative = max(levels)
    global_range = max_relative - min_relative
    lower_overshoot = max(Fraction(0), -min_relative)
    upper_overshoot = max(Fraction(0), max_relative - original_h)
    total_overshoot = lower_overshoot + upper_overshoot
    first_below = next((index for index, value in enumerate(levels) if value < 0), "")
    first_above = next((index for index, value in enumerate(levels) if value > original_h), "")
    z = sum(g)
    z_over_u = Fraction(z, u)
    z_over_m = Fraction(z, m)
    z_over_2m = Fraction(z, 2 * m)
    zeta_by_residue = []
    column_baselines = []
    for residue in range(m):
        orbit = _orbit_indices(u, tau, residue, n)
        zero_steps = [step for step, index in enumerate(orbit) if c_profile[index] == 0]
        zeta_by_residue.append(zero_steps[0] if zero_steps else None)
        column_baselines.append(min(levels[index] for index in orbit))
    zeta_changes = sum(
        1
        for index, value in enumerate(zeta_by_residue)
        if value != zeta_by_residue[(index + 1) % len(zeta_by_residue)]
    )
    baseline_deltas = [
        column_baselines[(index + 1) % m] - column_baselines[index] for index in range(m)
    ]
    baseline_range = max(column_baselines) - min(column_baselines)
    global_range_minus_h = global_range - original_h
    if elementary_h == 0:
        baseline_deltas_over_h: list[Fraction] = []
        baseline_range_over_h: Fraction | str = ""
        baseline_delta_plus_z_over_u_over_h: list[Fraction] = []
        global_range_minus_h_over_h: Fraction | str = ""
        baseline_n_sequence: list[Fraction] = []
        baseline_centered_steps: list[Fraction] = []
        baseline_centered_partial_sums: list[Fraction] = []
        baseline_n_sum: Fraction | str = ""
        baseline_n_mean: Fraction | str = ""
    else:
        baseline_deltas_over_h = [value / elementary_h for value in baseline_deltas]
        baseline_range_over_h = baseline_range / elementary_h
        baseline_delta_plus_z_over_u_over_h = [
            (value + z_over_u) / elementary_h for value in baseline_deltas
        ]
        global_range_minus_h_over_h = global_range_minus_h / elementary_h
        baseline_n_sequence = baseline_delta_plus_z_over_u_over_h
        baseline_centered_steps = [value - z_over_2m for value in baseline_n_sequence]
        baseline_centered_partial_sums = [Fraction(0)]
        running_centered = Fraction(0)
        for step in baseline_centered_steps[:-1]:
            running_centered += step
            baseline_centered_partial_sums.append(running_centered)
        baseline_n_sum = sum(baseline_n_sequence, Fraction(0))
        baseline_n_mean = baseline_n_sum / m
    baseline_delta_plus_z_over_u = [value + z_over_u for value in baseline_deltas]
    scaled_baselines = [n * value for value in column_baselines]
    scaled_baseline_deltas = [n * value for value in baseline_deltas]
    column_baseline_constant = len(set(column_baselines)) == 1
    if any(value is None for value in zeta_by_residue):
        lift_increments: list[int] = []
        lift_cumulative: list[int] = []
        lift_range: int | str = ""
        range_formula: Fraction | str = ""
        range_formula_matches = False
        range_minus_h_over_h: Fraction | str = ""
        zeta_deltas_mod_n: list[int] = []
        two_zeta_deltas_mod_n: list[int] = []
        congruence_residuals: list[Fraction] = []
        congruence_holds = False
        transition_records: list[dict[str, object]] = []
        constant_b_phase_congruence_holds = False
        phase_delta_values: list[int] = []
        phase_delta_constant = False
        phase_delta_values_differ_by_half = False
        affine_symmetry_exists = False
        affine_symmetry_a: int | str = ""
        affine_symmetry_b: int | str = ""
        affine_symmetry_period: int | str = ""
    else:
        zeta_deltas_mod_n = [
            (zeta_by_residue[(index + 1) % m] - zeta_by_residue[index]) % n
            for index in range(m)
        ]
        two_zeta_deltas_mod_n = [(2 * value) % n for value in zeta_deltas_mod_n]
        phase_delta_values = sorted(set(zeta_deltas_mod_n))
        phase_delta_constant = len(phase_delta_values) == 1
        phase_delta_values_differ_by_half = (
            n % 2 == 0
            and len(phase_delta_values) == 2
            and (phase_delta_values[1] - phase_delta_values[0]) % n == n // 2
        )
        constant_b_phase_congruence_holds = (
            column_baseline_constant
            and z_over_m.denominator == 1
            and all((2 * value - z_over_m.numerator) % n == 0 for value in zeta_deltas_mod_n)
        )
        (
            affine_symmetry_exists,
            affine_symmetry_a,
            affine_symmetry_b,
            affine_symmetry_period,
        ) = _affine_phase_symmetry(zeta_by_residue, tau, m, n)
        lift_increments = [
            _balanced_mod_delta(zeta_by_residue[index], zeta_by_residue[(index + 1) % m], n)
            for index in range(m)
        ]
        lift_cumulative = [0]
        running = 0
        for delta in lift_increments[:-1]:
            running += delta
            lift_cumulative.append(running)
        lift_range = max(lift_cumulative) - min(lift_cumulative)
        range_formula = original_h + elementary_h * lift_range
        range_formula_matches = global_range == range_formula
        range_minus_h_over_h = (
            (global_range - original_h) / elementary_h if elementary_h != 0 else ""
        )
        congruence_residuals = [
            scaled_baseline_deltas[index] - (2 * zeta_deltas_mod_n[index] - sum(g))
            for index in range(m)
        ]
        congruence_holds = all(
            residual.denominator == 1 and residual.numerator % n == 0
            for residual in congruence_residuals
        )
        transition_records = [
            {
                "s": index,
                "zeta_s": zeta_by_residue[index],
                "zeta_next": zeta_by_residue[(index + 1) % m],
                "d_mod_N": zeta_deltas_mod_n[index],
                "B_s": _fraction_to_string(column_baselines[index]),
                "B_next": _fraction_to_string(column_baselines[(index + 1) % m]),
                "delta_B": _fraction_to_string(baseline_deltas[index]),
                "delta_B_over_h": (
                    _fraction_to_string(baseline_deltas_over_h[index])
                    if baseline_deltas_over_h
                    else ""
                ),
                "delta_B_plus_z_over_u": _fraction_to_string(
                    baseline_delta_plus_z_over_u[index]
                ),
                "delta_B_plus_z_over_u_over_h": (
                    _fraction_to_string(baseline_delta_plus_z_over_u_over_h[index])
                    if baseline_delta_plus_z_over_u_over_h
                    else ""
                ),
                "scaled_delta_B": _fraction_to_string(scaled_baseline_deltas[index]),
                "scaled_congruence_residual": _fraction_to_string(
                    congruence_residuals[index]
                ),
                "n_s": (
                    _fraction_to_string(baseline_n_sequence[index])
                    if baseline_n_sequence
                    else ""
                ),
                "centered_step": (
                    _fraction_to_string(baseline_centered_steps[index])
                    if baseline_centered_steps
                    else ""
                ),
            }
            for index in range(m)
        ]
    zeta_is_constant = len(set(zeta_by_residue)) == 1
    baseline_n_constant = (
        bool(baseline_n_sequence) and len(set(baseline_n_sequence)) == 1
    )
    baseline_n_sum_expected = Fraction(z, 2)
    mismatch_index = next(
        (
            index
            for index, value in enumerate(zeta_by_residue)
            if value != zeta_by_residue[(index + 1) % len(zeta_by_residue)]
        ),
        None,
    )
    if mismatch_index is None:
        mismatch_next = ""
        mismatch_delta = ""
        mismatch_phases: tuple[int, ...] = ()
        mismatch_levels: tuple[str, ...] = ()
        pair_differences: list[dict[str, object]] = []
        max_abs_difference = ""
        realizes_range_two = False
        realizing_pairs: list[dict[str, int]] = []
    else:
        mismatch_next = (mismatch_index + 1) % m
        zeta_left = zeta_by_residue[mismatch_index]
        zeta_right = zeta_by_residue[mismatch_next]
        mismatch_delta = (zeta_right - zeta_left) % n
        mismatch_phases = (
            (mismatch_index + zeta_left * tau) % u,
            (mismatch_next + zeta_left * tau) % u,
            (mismatch_index + zeta_right * tau) % u,
            (mismatch_next + zeta_right * tau) % u,
        )
        mismatch_levels = tuple(_fraction_to_string(levels[phase]) for phase in mismatch_phases)
        pair_differences = []
        differences = []
        for left_pos, left_phase in enumerate(mismatch_phases):
            for right_pos, right_phase in enumerate(mismatch_phases):
                diff = levels[right_phase] - levels[left_phase]
                differences.append(diff)
                if abs(diff) == 2:
                    pair_differences.append(
                        {
                            "from_pos": left_pos,
                            "to_pos": right_pos,
                            "from_phase": left_phase,
                            "to_phase": right_phase,
                            "difference": _fraction_to_string(diff),
                        }
                    )
        max_abs_difference_fraction = max(abs(value) for value in differences)
        max_abs_difference = _fraction_to_string(max_abs_difference_fraction)
        realizes_range_two = max_abs_difference_fraction == 2
        realizing_pairs = pair_differences
    adjacent_q = (2 * tau) % u
    adjacent_r = tau
    adjacent_h = levels[adjacent_r] - levels[adjacent_q]
    old_delta = tuple(Fraction(2 * value) for value in c_profile)
    adjacent_delta = _pair_delta_profile(g, adjacent_q, adjacent_r)
    complement_identity = all(
        adjacent_delta[length] == 2 - old_delta[(length + tau) % u] for length in range(u)
    )
    terminal_binary = set(adjacent_delta).issubset({Fraction(0), Fraction(2)})
    min_level = min(levels)
    max_level = max(levels)
    min_locations = tuple(index for index, value in enumerate(levels) if value == min_level)
    max_locations = tuple(index for index, value in enumerate(levels) if value == max_level)
    adjacent_min_distance = min((adjacent_q - item) % u for item in min_locations)
    return {
        "original_H": _fraction_to_string(original_h),
        "elementary_h": _fraction_to_string(elementary_h),
        "global_min_relative": _fraction_to_string(min_relative),
        "global_max_relative": _fraction_to_string(max_relative),
        "global_range": _fraction_to_string(global_range),
        "lower_overshoot": _fraction_to_string(lower_overshoot),
        "upper_overshoot": _fraction_to_string(upper_overshoot),
        "total_overshoot": _fraction_to_string(total_overshoot),
        "expected_overshoot_h": _fraction_to_string(elementary_h),
        "range_equals_two": global_range == 2,
        "total_overshoot_equals_h": total_overshoot == elementary_h,
        "first_below_phase": first_below,
        "first_above_phase": first_above,
        "first_below_residue": first_below % m if first_below != "" else "",
        "first_below_tau_coord": _tau_coordinate(first_below, tau, m, n) if first_below != "" else "",
        "first_above_residue": first_above % m if first_above != "" else "",
        "first_above_tau_coord": _tau_coordinate(first_above, tau, m, n) if first_above != "" else "",
        "zeta_by_residue": json.dumps(zeta_by_residue),
        "zeta_change_count": zeta_changes,
        "zeta_is_constant": zeta_is_constant,
        "zeta_lift_increments": json.dumps(lift_increments),
        "zeta_lift_cumulative": json.dumps(lift_cumulative),
        "zeta_lift_range": lift_range,
        "range_formula_H_plus_hD": _fraction_to_string(range_formula),
        "range_formula_matches": range_formula_matches,
        "range_minus_H_over_h": _fraction_to_string(range_minus_h_over_h),
        "column_baselines": _json_fraction_list(column_baselines),
        "column_baseline_range": _fraction_to_string(baseline_range),
        "column_baseline_range_over_h": _fraction_to_string(baseline_range_over_h),
        "column_baseline_deltas": _json_fraction_list(baseline_deltas),
        "column_baseline_deltas_over_h": _json_fraction_list(baseline_deltas_over_h),
        "column_baseline_delta_plus_z_over_u": _json_fraction_list(
            baseline_delta_plus_z_over_u
        ),
        "column_baseline_delta_plus_z_over_u_over_h": _json_fraction_list(
            baseline_delta_plus_z_over_u_over_h
        ),
        "column_zeta_deltas_mod_N": json.dumps(zeta_deltas_mod_n),
        "scaled_baselines": _json_fraction_list(scaled_baselines),
        "scaled_baseline_deltas": _json_fraction_list(scaled_baseline_deltas),
        "scaled_baseline_congruence_residuals": _json_fraction_list(
            congruence_residuals
        ),
        "scaled_baseline_congruence_holds": congruence_holds,
        "column_transition_records": json.dumps(transition_records),
        "baseline_n_sequence": _json_fraction_list(baseline_n_sequence),
        "baseline_n_sum": _fraction_to_string(baseline_n_sum),
        "baseline_n_sum_expected": _fraction_to_string(baseline_n_sum_expected),
        "baseline_n_sum_matches": baseline_n_sum == baseline_n_sum_expected,
        "baseline_n_mean": _fraction_to_string(baseline_n_mean),
        "z_over_2m": _fraction_to_string(z_over_2m),
        "z_divisible_by_2m": z_over_2m.denominator == 1,
        "baseline_centered_steps": _json_fraction_list(baseline_centered_steps),
        "baseline_centered_partial_sums": _json_fraction_list(
            baseline_centered_partial_sums
        ),
        "baseline_n_constant": baseline_n_constant,
        "column_baseline_constant": column_baseline_constant,
        "zeta_nonconstant_and_n_constant": (not zeta_is_constant) and baseline_n_constant,
        "zeta_nonconstant_and_B_constant": (not zeta_is_constant)
        and column_baseline_constant,
        "phase_deltas_mod_N": json.dumps(zeta_deltas_mod_n),
        "two_phase_deltas_mod_N": json.dumps(two_zeta_deltas_mod_n),
        "z_over_m": _fraction_to_string(z_over_m),
        "z_divisible_by_m": z_over_m.denominator == 1,
        "constant_B_phase_congruence_holds": constant_b_phase_congruence_holds,
        "phase_delta_distinct_values": json.dumps(phase_delta_values),
        "phase_delta_constant": phase_delta_constant,
        "phase_delta_values_differ_by_N_over_2": phase_delta_values_differ_by_half,
        "affine_phase_symmetry_exists": affine_symmetry_exists,
        "affine_phase_symmetry_a": affine_symmetry_a,
        "affine_phase_symmetry_b": affine_symmetry_b,
        "affine_phase_symmetry_period": affine_symmetry_period,
        "primitive_root_length": _period(g) or u,
        "global_range_minus_H": _fraction_to_string(global_range_minus_h),
        "global_range_minus_H_over_h": _fraction_to_string(global_range_minus_h_over_h),
        "first_zeta_mismatch_residue": mismatch_index if mismatch_index is not None else "",
        "first_zeta_mismatch_next_residue": mismatch_next,
        "first_zeta_mismatch_delta": mismatch_delta,
        "mismatch_phases": json.dumps(mismatch_phases),
        "mismatch_levels": json.dumps(mismatch_levels),
        "mismatch_pair_differences": json.dumps(pair_differences),
        "mismatch_max_abs_difference": max_abs_difference,
        "mismatch_realizes_range_two": realizes_range_two,
        "mismatch_realizing_pairs": json.dumps(realizing_pairs),
        "adjacent_q": adjacent_q,
        "adjacent_r": adjacent_r,
        "adjacent_H": _fraction_to_string(adjacent_h),
        "adjacent_H_matches_2_minus_H": adjacent_h == 2 - original_h,
        "adjacent_complement_identity": complement_identity,
        "adjacent_terminal_binary": terminal_binary,
        "adjacent_q_is_global_min": levels[adjacent_q] == min_level,
        "adjacent_r_is_global_max": levels[adjacent_r] == max_level,
        "adjacent_height_positive": adjacent_h > 0,
        "global_min_locations": json.dumps(min_locations),
        "global_max_locations": json.dumps(max_locations),
        "adjacent_q_distance_to_nearest_min": adjacent_min_distance,
    }


def _audit_endpoint_features(g: tuple[int, ...], record, tau: int) -> dict[str, object]:
    if record is None:
        return {
            "audit_q": "",
            "audit_r": "",
            "audit_q_original": "",
            "audit_r_original": "",
            "audit_H": "",
            "audit_delta_profile": "[]",
            "audit_q_on_original_tau_ladder": False,
            "audit_r_on_original_tau_ladder": False,
        }
    canonical_g, shift = _canonical_with_shift(g)
    levels = centered_walk(canonical_g)
    audit_h = levels[record.r] - levels[record.q]
    ladder = set(_orbit_indices(len(g), tau, 0, len(g) // math.gcd(len(g), tau)))
    audit_q_original = (shift + record.q) % len(g)
    audit_r_original = (shift + record.r) % len(g)
    return {
        "audit_q": record.q,
        "audit_r": record.r,
        "audit_q_original": audit_q_original,
        "audit_r_original": audit_r_original,
        "audit_H": _fraction_to_string(audit_h),
        "audit_delta_profile": json.dumps(record.delta_path),
        "audit_q_on_original_tau_ladder": audit_q_original in ladder,
        "audit_r_on_original_tau_ladder": audit_r_original in ladder,
    }


def iter_profiles(max_u: int):
    for u in range(6, max_u + 1):
        for tau in range(1, u):
            m = math.gcd(u, tau)
            n = u // m
            if n <= 2:
                continue
            residues = list(range(m))
            orbit_choices = [_orbit_indices(u, tau, residue, n) for residue in residues]
            for zero_positions in itertools.product(*orbit_choices):
                if 0 not in zero_positions:
                    continue
                c_profile = [1] * u
                for zero in zero_positions:
                    c_profile[zero] = 0
                c_values = tuple(c_profile[(index + 1) % u] - c_profile[index] for index in range(u))
                yield u, tau, m, n, tuple(zero_positions), tuple(c_profile), c_values


def run_probe(args: argparse.Namespace, output: TextIO | None) -> None:
    args.output_csv.parent.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    scanned = 0
    rows: list[dict[str, object]] = []
    failures = Counter()
    last = start
    with args.output_csv.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        handle.flush()
        for u, tau, m, n, zeros, c_profile, c_values in iter_profiles(args.max_u):
            scanned += 1
            solvable, minimal_g = _solve_minimal_g(c_values, tau, m, n)
            candidate = minimal_g
            classification: dict[str, object]
            if solvable:
                adjacent_features = _adjacent_pair_features(candidate, tau, c_profile)
                classification = _classify_candidate(candidate, tau, n)
                failure_stage = str(classification["failure_stage"])
            else:
                adjacent_features = _adjacent_pair_features((), tau, c_profile)
                classification = {
                    "candidate_primitive": False,
                    "candidate_positive_multiplier": False,
                    "audit_accepted": False,
                    "audit_terminal_full_all_active": False,
                    "audit_tau": "",
                    "audit_N": "",
                    "audit_tau_is_u_half": False,
                    "audit_q": "",
                    "audit_r": "",
                    "audit_q_original": "",
                    "audit_r_original": "",
                    "audit_H": "",
                    "audit_delta_profile": "[]",
                    "audit_q_on_original_tau_ladder": False,
                    "audit_r_on_original_tau_ladder": False,
                    "failure_stage": "cohomology_unsolvable",
                }
                failure_stage = "cohomology_unsolvable"
            row = {
                "u": u,
                "tau": tau,
                "m": m,
                "N": n,
                "zero_positions": json.dumps(zeros),
                "C": json.dumps(c_profile),
                "c": json.dumps(c_values),
                "cohomology_solvable": solvable,
                "minimal_g": json.dumps(minimal_g),
                "minimal_g_sum": sum(minimal_g) if solvable else "",
                "minimal_g_nonnegative": bool(solvable),
                "candidate_g": json.dumps(candidate),
                "candidate_g_sum": sum(candidate) if solvable else "",
                **adjacent_features,
                **classification,
            }
            rows.append(row)
            failures[failure_stage] += 1
            writer.writerow(row)
            handle.flush()
            now = time.monotonic()
            if scanned % args.progress_interval == 0 or now - last >= args.heartbeat_seconds:
                print(
                    f"PROGRESS scanned={scanned} rows={len(rows)} failures={dict(failures)} "
                    f"elapsed={now - start:.2f}s",
                    file=output,
                    flush=True,
                )
                last = now
            if args.max_profiles is not None and scanned >= args.max_profiles:
                break
    elapsed = time.monotonic() - start
    survivors = [row for row in rows if row["failure_stage"] == "survives_as_terminal_full"]
    complement_failures = [
        row for row in rows if row["cohomology_solvable"] and not row["adjacent_complement_identity"]
    ]
    adjacent_terminal = [row for row in rows if row["adjacent_terminal_binary"]]
    adjacent_global_legal = [
        row
        for row in rows
        if row["adjacent_terminal_binary"]
        and row["adjacent_q_is_global_min"]
        and row["adjacent_r_is_global_max"]
        and row["adjacent_height_positive"]
    ]
    lines = [
        "# Terminal-Full Long-Orbit Abstract Probe",
        "",
        f"Generated: {date.today()}",
        "",
        f"- max_u: `{args.max_u}`",
        f"- max_profiles: `{args.max_profiles}`",
        f"- elapsed seconds: `{elapsed:.3f}`",
        f"- CSV: `{args.output_csv}`",
        "",
        "## Summary",
        "",
        f"- abstract profiles scanned: `{scanned}`",
        f"- survivors as audited terminal-full: `{len(survivors)}`",
        f"- adjacent complement identity failures: `{len(complement_failures)}`",
        f"- adjacent terminal-binary rows: `{len(adjacent_terminal)}`",
        f"- adjacent globally legal lower/upper rows: `{len(adjacent_global_legal)}`",
        f"- failure histogram: `{dict(failures)}`",
    ]
    args.output_md.write_text("\n".join(lines) + "\n")
    print("=" * 72, file=output, flush=True)
    print(f"Abstract profiles scanned: {scanned}", file=output, flush=True)
    print(f"Survivors:                  {len(survivors)}", file=output, flush=True)
    print(f"Complement failures:        {len(complement_failures)}", file=output, flush=True)
    print(f"Adjacent terminal-binary:   {len(adjacent_terminal)}", file=output, flush=True)
    print(f"Adjacent globally legal:    {len(adjacent_global_legal)}", file=output, flush=True)
    print(f"Failure histogram:          {dict(failures)}", file=output, flush=True)
    print(f"Elapsed seconds:            {elapsed:.3f}", file=output, flush=True)
    print(f"Wrote CSV:                  {args.output_csv}", file=output, flush=True)
    print(f"Wrote markdown:             {args.output_md}", file=output, flush=True)


def main() -> None:
    today = date.today().strftime("%Y%m%d")
    parser = argparse.ArgumentParser(description="Probe abstract terminal-full long-orbit obstructions")
    parser.add_argument("--max-u", type=int, default=18)
    parser.add_argument("--max-profiles", type=int, default=None)
    parser.add_argument("--progress-interval", type=int, default=100)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(f"working_data/terminal_full_long_orbit_abstract_{today}.csv"),
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path(f"working_data/terminal_full_long_orbit_abstract_{today}.md"),
    )
    args = parser.parse_args()
    run_probe(args, output=None)


if __name__ == "__main__":
    main()
