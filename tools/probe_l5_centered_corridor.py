"""Word-first probe for L5 centered-corridor and dyadic pinning targets.

This is a targeted companion to the broad exact low-entry sweeps.  It starts
from AB-local words, keeps the formal centered/hard-band scores visible, and
then tests whether the suffix residue can be supplied by a legal low prefix.

The main falsifiable distinction is:

* formal centered hard-band candidates may already be scarce;
* if they are not scarce, the dyadic low-prefix/suffix singleton pin may still
  exclude them.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import random
import sys
import time
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from math import isfinite, log2
from pathlib import Path
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile, h2_moves_from_ab
from collatz.cycles import cycle_denominator, parity_vector_to_int, uniform_ab_parity_vector
from tools.probe_weighted_recovery_profiles import random_swaps, swap_bits
from tools.profile_parity_cylinders import parity_cylinder_residue
from tools.survey_integer_near_cycles import parse_row
from tools.tailored_trace_reverse_probe import word_to_text


@dataclass(frozen=True)
class WordSource:
    """One candidate word with provenance."""

    source: str
    word: tuple[int, ...]


@dataclass(frozen=True)
class ActiveInterval:
    """One exact active-cell interval with endpoint witnesses."""

    index: int
    first: int
    last: int
    lower_source: str | None
    upper_source: str | None


@dataclass(frozen=True)
class ProgressionMiss:
    """Nearest arithmetic-progression representative to an interval."""

    hits: int
    first_hit: int | None
    distance: int
    value: int
    side: str
    endpoint: int


@dataclass(frozen=True)
class ReturnGateScore:
    """Return-gate trichotomy at an active-cell probe point."""

    probe_x: int
    width_over_ab_floor: float
    contact_index: int
    first_mismatch_index: int | None
    first_mismatch_distance: int | None
    first_mismatch_event: str
    first_negative_index: int | None
    first_negative_distance: int | None
    return_class: str
    second_contact_index: int | None
    second_contact_gap: int | None
    lower_margin_over_ab_floor: float | None
    upper_margin_over_ab_floor: float | None
    max_credit_over_ab_floor: float | None
    gamma_over_width: float | None
    gamma_over_3o_rho_min: float | None
    xi_abs_norm: float | None
    xi_over_width: float | None
    xi_is_zero: bool | None


@dataclass(frozen=True)
class CorridorRecord:
    """One centered-corridor candidate with pinning diagnostics."""

    row: tuple[int, int]
    source: str
    word: tuple[int, ...]
    formal_active_index: int
    floor_ratio: float
    centered_scaled_n: float
    formal_centered_margin: float
    formal_width_over_ab_floor: float
    formal_hard_width_margin: float
    formal_centered_pass: bool
    formal_hard_band_pass: bool
    suffix_start: int
    suffix_stop: int
    suffix_length: int
    suffix_residue: int
    prefix_low_residue: int
    prefix_base_q: int
    prefix_base_q_minus_suffix_residue: int
    full_residue: int
    full_low_entry: bool
    r2_prefix_lift: int
    r2_prefix_lift_low: bool
    low_window_distance: int
    low_window_distance_bits: float
    low_window_distance_fraction: float
    r2_prefix_lift_q_b: int
    singleton_q_gap: int
    singleton_q_gap_bits: float
    singleton_low_prefix: bool
    pinned_active_index: int
    pinned_q_min_over_ab_floor: float
    pinned_centered_scaled_n: float
    pinned_centered_margin: float
    pinned_width_over_ab_floor: float
    pinned_hard_width_margin: float
    pinned_floor_window_margin: float
    pinned_centered_cell_pass: bool
    pinned_hard_band_pass: bool
    active_interval_count: int = 0
    active_interval_progression_hits: int = 0
    nearest_interval_index: int | None = None
    nearest_interval_first: int | None = None
    nearest_interval_last: int | None = None
    nearest_interval_width: int | None = None
    nearest_interval_progression_value: int | None = None
    nearest_interval_side: str | None = None
    nearest_interval_endpoint: int | None = None
    nearest_interval_bound_source: str | None = None
    nearest_interval_progression_distance: int | None = None
    nearest_interval_progression_distance_bits: float | None = None
    nearest_interval_singleton_distance: int | None = None
    nearest_interval_singleton_distance_bits: float | None = None
    return_gate_probe_x: int | None = None
    return_gate_width_over_ab_floor: float | None = None
    return_gate_contact_index: int | None = None
    return_gate_first_mismatch_index: int | None = None
    return_gate_first_mismatch_distance: int | None = None
    return_gate_first_mismatch_event: str | None = None
    return_gate_first_negative_index: int | None = None
    return_gate_first_negative_distance: int | None = None
    return_gate_class: str | None = None
    return_gate_second_contact_index: int | None = None
    return_gate_second_contact_gap: int | None = None
    return_gate_lower_margin_over_ab_floor: float | None = None
    return_gate_upper_margin_over_ab_floor: float | None = None
    return_gate_max_credit_over_ab_floor: float | None = None
    return_gate_gamma_over_width: float | None = None
    return_gate_gamma_over_3o_rho_min: float | None = None
    return_gate_xi_abs_norm: float | None = None
    return_gate_xi_over_width: float | None = None
    return_gate_xi_is_zero: bool | None = None

    @property
    def word_int(self) -> int:
        """Return fixed-width integer encoding of the word."""
        return parity_vector_to_int(self.word)

    @property
    def counterexample_shape(self) -> bool:
        """Return whether the legal singleton also lands in the centered cell."""
        return self.singleton_low_prefix and self.pinned_centered_cell_pass


@dataclass(frozen=True)
class RowSummary:
    """Summary for one row pass."""

    row: tuple[int, int]
    generated: int
    unique: int
    scored: int
    structured_seeds: int
    low_window_probability_log2: float
    uniform_expected_low_window_hits: float
    formal_centered: int
    formal_hard_band: int
    full_low_entry: int
    r2_prefix_lift_low: int
    singleton_low_prefix: int
    pinned_centered_hits: int
    pinned_hard_band_hits: int
    counterexample_shape_hits: int
    active_interval_records: int
    active_interval_progression_hits: int
    best_interval_progression_distance_bits: float | None
    best_low_window_distance_bits: float
    best_singleton_q_gap_bits: float
    elapsed_seconds: float


def fraction_to_float(value: Fraction) -> float:
    """Convert a fraction to float."""
    return value.numerator / value.denominator


def ratio_to_float(value: Fraction, scale: Fraction) -> float:
    """Return ``value / scale`` as a float."""
    if scale <= 0:
        raise ValueError("scale must be positive")
    return fraction_to_float(value / scale)


def log2_int_or_zero(value: int) -> float:
    """Return ``log2(abs(value))``, using ``-inf`` for zero."""
    magnitude = abs(value)
    if magnitude == 0:
        return float("-inf")
    return log2(magnitude)


def rotate_word(word: tuple[int, ...], root: int) -> tuple[int, ...]:
    """Return the cyclic rotation rooted at ``root``."""
    root %= len(word)
    return word[root:] + word[:root]


def prefix_affine_data(word: tuple[int, ...]) -> tuple[int, int]:
    """Return ``(s_B,A_B)`` for ``q_B=(3^s_B R + A_B)/2^B``."""
    odd_steps = 0
    offset = 0
    for index, bit in enumerate(word):
        if bit:
            offset = 3 * offset + (1 << index)
            odd_steps += 1
    return odd_steps, offset


def branch_values(start: int, word: tuple[int, ...]) -> tuple[Fraction, ...]:
    """Return affine branch values for ``word`` starting from ``start``."""
    value = Fraction(start, 1)
    values = [value]
    for bit in word:
        value = (3 * value + 1) / 2 if bit else value / 2
        values.append(value)
    return tuple(values)


def low_window_distance(value: int, *, prefix_modulus: int) -> int:
    """Return distance from ``value`` to the legal low-prefix window."""
    if 1 <= value < prefix_modulus:
        return 0
    if value <= 0:
        return 1 - value
    return value - (prefix_modulus - 1)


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


def transport_data_to_entrance(
    word: tuple[int, ...],
    *,
    start: int,
    entrance: int,
) -> tuple[int, int, int]:
    """Return ``(ell,o,c)`` for transport from ``start`` to ``entrance``."""
    length = len(word)
    ell = (entrance - start) % length
    odd = 0
    offset = 0
    for step in range(ell):
        bit = word[(start + step) % length]
        if bit:
            offset = 3 * offset + (1 << step)
            odd += 1
    return ell, odd, offset


def exact_int(value: Fraction, *, label: str) -> int:
    """Return an integer fraction as ``int``."""
    if value.denominator != 1:
        raise ValueError(f"{label} is not integral: {value}")
    return value.numerator


def event_label(bit: int, ab_bit: int) -> str:
    """Return mismatch label."""
    return f"{bit}{ab_bit}"


def first_mismatch(
    word: tuple[int, ...],
    ab_word: tuple[int, ...],
    *,
    start: int,
) -> tuple[int | None, str, int | None]:
    """Return first mismatch distance, event, and index from ``start``."""
    length = len(word)
    for distance in range(length):
        index = (start + distance) % length
        if word[index] != ab_word[index]:
            return distance, event_label(word[index], ab_word[index]), index
    return None, "none", None


def first_negative_mismatch_after(
    word: tuple[int, ...],
    ab_word: tuple[int, ...],
    *,
    start: int,
    after_distance: int,
) -> tuple[int | None, int | None]:
    """Return first ``01`` mismatch after ``after_distance`` from ``start``."""
    length = len(word)
    for distance in range(after_distance + 1, length):
        index = (start + distance) % length
        if word[index] == 0 and ab_word[index] == 1:
            return distance, index
    return None, None


def transported_values_at_entrance(
    word: tuple[int, ...],
    *,
    entrance: int,
    x: int,
) -> tuple[Fraction, ...]:
    """Return all cyclic coordinates transported from entrance value ``x``."""
    values: list[Fraction] = []
    for index in range(len(word)):
        ell, odd, offset = transport_data_to_entrance(word, start=index, entrance=entrance)
        values.append(Fraction((1 << ell) * x - offset, 3**odd))
    return tuple(values)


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


def nearest_progression_miss(
    *,
    residue: int,
    modulus: int,
    first: int,
    last: int,
) -> ProgressionMiss:
    """Return nearest arithmetic-progression representative to an interval."""
    hits, first_hit = residue_hits_interval(
        residue=residue,
        modulus=modulus,
        first=first,
        last=last,
    )
    if hits:
        if first_hit is None:
            raise ValueError("hit count without first hit")
        return ProgressionMiss(
            hits=hits,
            first_hit=first_hit,
            distance=0,
            value=first_hit,
            side="hit",
            endpoint=first_hit,
        )
    residue %= modulus
    left_k = (first - residue) // modulus
    candidates = (
        residue + left_k * modulus,
        residue + (left_k + 1) * modulus,
    )
    best_distance: int | None = None
    best_value: int | None = None
    best_side = ""
    best_endpoint = 0
    for candidate in candidates:
        if candidate < first:
            distance = first - candidate
            side = "below"
            endpoint = first
        else:
            distance = candidate - last
            side = "above"
            endpoint = last
        if best_distance is None or (distance, side) < (best_distance, best_side):
            best_distance = distance
            best_value = candidate
            best_side = side
            best_endpoint = endpoint
    if best_distance is None or best_value is None:
        raise ValueError("failed to compute progression miss")
    return ProgressionMiss(
        hits=0,
        first_hit=None,
        distance=best_distance,
        value=best_value,
        side=best_side,
        endpoint=best_endpoint,
    )


def singleton_distance_to_interval(value: int, *, first: int, last: int) -> int:
    """Return distance from one integer to an interval."""
    if first <= value <= last:
        return 0
    if value < first:
        return first - value
    return value - last


def apply_affine_bound(
    *,
    lower: int | None,
    upper: int | None,
    slope: Fraction,
    intercept: Fraction,
) -> tuple[int | None, int | None, bool]:
    """Apply the inequality ``slope*x + intercept >= 0`` to integer bounds."""
    if slope == 0:
        return lower, upper, intercept >= 0
    threshold = -intercept / slope
    if slope > 0:
        new_lower = ceil_fraction(threshold)
        lower = new_lower if lower is None else max(lower, new_lower)
    else:
        new_upper = floor_fraction(threshold)
        upper = new_upper if upper is None else min(upper, new_upper)
    if lower is not None and upper is not None and lower > upper:
        return lower, upper, False
    return lower, upper, True


def apply_affine_bound_with_source(
    *,
    lower: int | None,
    upper: int | None,
    lower_source: str | None,
    upper_source: str | None,
    slope: Fraction,
    intercept: Fraction,
    source: str,
) -> tuple[int | None, int | None, str | None, str | None, bool]:
    """Apply one affine inequality and remember the active endpoint source."""
    if slope == 0:
        return lower, upper, lower_source, upper_source, intercept >= 0
    threshold = -intercept / slope
    if slope > 0:
        new_lower = ceil_fraction(threshold)
        if lower is None or new_lower > lower:
            lower = new_lower
            lower_source = source
        elif new_lower == lower:
            lower_source = source if lower_source is None else f"{lower_source};{source}"
    else:
        new_upper = floor_fraction(threshold)
        if upper is None or new_upper < upper:
            upper = new_upper
            upper_source = source
        elif new_upper == upper:
            upper_source = source if upper_source is None else f"{upper_source};{source}"
    if lower is not None and upper is not None and lower > upper:
        return lower, upper, lower_source, upper_source, False
    return lower, upper, lower_source, upper_source, True


def active_cell_intervals(
    word: tuple[int, ...],
    *,
    entrance: int,
    ab_values: tuple[Fraction, ...],
    ab_floor: Fraction,
    floor_gate: Fraction,
    epsilon: Fraction,
) -> tuple[ActiveInterval, ...]:
    """Return nonempty active-cell intervals with endpoint witnesses."""
    length = len(word)
    affine: list[tuple[Fraction, Fraction]] = []
    for index in range(length):
        ell, odd, offset = transport_data_to_entrance(word, start=index, entrance=entrance)
        affine.append((Fraction(1 << ell, 3**odd), Fraction(-offset, 3**odd)))

    intervals: list[ActiveInterval] = []
    for minimizer in range(length):
        lower: int | None = None
        upper: int | None = None
        lower_source: str | None = None
        upper_source: str | None = None
        p_slope, p_intercept = affine[minimizer]

        checks = (
            (f"floor:p{minimizer}", p_slope, p_intercept - floor_gate * ab_floor),
            (f"cap:p{minimizer}", -p_slope, ab_floor - p_intercept),
        )
        valid = True
        for source, slope, intercept in checks:
            lower, upper, lower_source, upper_source, valid = apply_affine_bound_with_source(
                lower=lower,
                upper=upper,
                lower_source=lower_source,
                upper_source=upper_source,
                slope=slope,
                intercept=intercept,
                source=source,
            )
            if not valid:
                break
        if not valid:
            continue

        for index, (slope, intercept) in enumerate(affine):
            # z_p <= z_t, i.e. q_t - q_p >= 0.
            lower, upper, lower_source, upper_source, valid = apply_affine_bound_with_source(
                lower=lower,
                upper=upper,
                lower_source=lower_source,
                upper_source=upper_source,
                slope=slope - p_slope,
                intercept=intercept - p_intercept,
                source=f"order:p{minimizer}:t{index}",
            )
            if not valid:
                break

            # z_t - z_p >= a_t - epsilon.
            threshold = (ab_values[index] - ab_floor) - epsilon * ab_floor
            lower, upper, lower_source, upper_source, valid = apply_affine_bound_with_source(
                lower=lower,
                upper=upper,
                lower_source=lower_source,
                upper_source=upper_source,
                slope=slope - p_slope,
                intercept=intercept - p_intercept - threshold,
                source=f"center:p{minimizer}:t{index}",
            )
            if not valid:
                break
        if valid and lower is not None and upper is not None and lower <= upper:
            intervals.append(
                ActiveInterval(
                    index=minimizer,
                    first=lower,
                    last=upper,
                    lower_source=lower_source,
                    upper_source=upper_source,
                )
            )
    return tuple(intervals)


def score_return_gate(
    word: tuple[int, ...],
    *,
    ab_word: tuple[int, ...],
    ab_values: tuple[Fraction, ...],
    ab_floor: Fraction,
    denominator: int,
    entrance: int,
    minimizer: int,
    x: int,
    epsilon: Fraction,
) -> ReturnGateScore:
    """Classify the first negative-mismatch return gate from one active point."""
    values = transported_values_at_entrance(word, entrance=entrance, x=x)
    q_min = values[minimizer]
    width = ab_floor + epsilon * ab_floor - q_min
    width_over = ratio_to_float(width, ab_floor)
    delta_at_contact = ab_values[minimizer] - q_min
    if width <= 0:
        return ReturnGateScore(
            probe_x=x,
            width_over_ab_floor=width_over,
            contact_index=minimizer,
            first_mismatch_index=None,
            first_mismatch_distance=None,
            first_mismatch_event="none",
            first_negative_index=None,
            first_negative_distance=None,
            return_class="no_positive_width",
            second_contact_index=None,
            second_contact_gap=None,
            lower_margin_over_ab_floor=None,
            upper_margin_over_ab_floor=None,
            max_credit_over_ab_floor=None,
            gamma_over_width=None,
            gamma_over_3o_rho_min=None,
            xi_abs_norm=None,
            xi_over_width=None,
            xi_is_zero=None,
        )
    if not (0 <= delta_at_contact <= width):
        return ReturnGateScore(
            probe_x=x,
            width_over_ab_floor=width_over,
            contact_index=minimizer,
            first_mismatch_index=None,
            first_mismatch_distance=None,
            first_mismatch_event="none",
            first_negative_index=None,
            first_negative_distance=None,
            return_class="contact_not_low_credit",
            second_contact_index=None,
            second_contact_gap=None,
            lower_margin_over_ab_floor=None,
            upper_margin_over_ab_floor=None,
            max_credit_over_ab_floor=None,
            gamma_over_width=None,
            gamma_over_3o_rho_min=None,
            xi_abs_norm=None,
            xi_over_width=None,
            xi_is_zero=None,
        )

    first_distance, first_event, first_index = first_mismatch(word, ab_word, start=minimizer)
    if first_distance is None or first_index is None:
        return ReturnGateScore(
            probe_x=x,
            width_over_ab_floor=width_over,
            contact_index=minimizer,
            first_mismatch_index=None,
            first_mismatch_distance=None,
            first_mismatch_event="none",
            first_negative_index=None,
            first_negative_distance=None,
            return_class="no_mismatch",
            second_contact_index=None,
            second_contact_gap=None,
            lower_margin_over_ab_floor=None,
            upper_margin_over_ab_floor=None,
            max_credit_over_ab_floor=None,
            gamma_over_width=None,
            gamma_over_3o_rho_min=None,
            xi_abs_norm=None,
            xi_over_width=None,
            xi_is_zero=None,
        )
    if first_event != "10":
        return ReturnGateScore(
            probe_x=x,
            width_over_ab_floor=width_over,
            contact_index=minimizer,
            first_mismatch_index=first_index,
            first_mismatch_distance=first_distance,
            first_mismatch_event=first_event,
            first_negative_index=None,
            first_negative_distance=None,
            return_class=f"first_{first_event}",
            second_contact_index=None,
            second_contact_gap=None,
            lower_margin_over_ab_floor=None,
            upper_margin_over_ab_floor=None,
            max_credit_over_ab_floor=None,
            gamma_over_width=None,
            gamma_over_3o_rho_min=None,
            xi_abs_norm=None,
            xi_over_width=None,
            xi_is_zero=None,
        )

    ell, odd, offset = transport_data_to_entrance(word, start=first_index, entrance=entrance)
    rho_t = exact_int(ab_values[first_index] * denominator, label="rho_t")
    rho_min = exact_int(ab_floor * denominator, label="rho_min")
    gamma = 3**odd * rho_t - denominator * ((1 << ell) * x - offset)
    width_bound = denominator * 3**odd * width
    gamma_over_width = fraction_to_float(Fraction(gamma, 1) / width_bound)
    gamma_over_floor = fraction_to_float(Fraction(gamma, 3**odd * rho_min))

    negative_distance, negative_index = first_negative_mismatch_after(
        word,
        ab_word,
        start=minimizer,
        after_distance=first_distance,
    )
    if negative_distance is None or negative_index is None:
        max_credit = max(
            values[(minimizer + distance) % len(word)] - ab_values[(minimizer + distance) % len(word)]
            for distance in range(first_distance + 1, len(word) + 1)
        )
        return ReturnGateScore(
            probe_x=x,
            width_over_ab_floor=width_over,
            contact_index=minimizer,
            first_mismatch_index=first_index,
            first_mismatch_distance=first_distance,
            first_mismatch_event=first_event,
            first_negative_index=None,
            first_negative_distance=None,
            return_class="no_negative_after_positive",
            second_contact_index=None,
            second_contact_gap=None,
            lower_margin_over_ab_floor=None,
            upper_margin_over_ab_floor=None,
            max_credit_over_ab_floor=ratio_to_float(max_credit, ab_floor),
            gamma_over_width=gamma_over_width,
            gamma_over_3o_rho_min=gamma_over_floor,
            xi_abs_norm=None,
            xi_over_width=None,
            xi_is_zero=None,
        )

    max_credit = max(
        values[(minimizer + distance) % len(word)] - ab_values[(minimizer + distance) % len(word)]
        for distance in range(first_distance + 1, negative_distance + 1)
    )
    g_negative = values[negative_index] - ab_values[negative_index]
    lower_gate = 2 * ab_values[negative_index] + 1 - 2 * width
    upper_gate = 2 * ab_values[negative_index] + 1
    lower_margin = g_negative - lower_gate
    upper_margin = upper_gate - g_negative
    if lower_margin < 0:
        return_class = "damage"
    elif upper_margin >= 0:
        return_class = "second_contact"
    else:
        return_class = "scale_escape"

    second_contact_index: int | None = None
    second_contact_gap: int | None = None
    xi_abs_norm: float | None = None
    xi_over_width: float | None = None
    xi_is_zero: bool | None = None
    if return_class == "second_contact":
        second_contact_index = (negative_index + 1) % len(word)
        second_contact_gap = (second_contact_index - minimizer) % len(word)

        def contact_gamma(index: int) -> tuple[int, int, int]:
            contact_ell, contact_odd, contact_offset = transport_data_to_entrance(
                word,
                start=index,
                entrance=entrance,
            )
            contact_rho = exact_int(ab_values[index] * denominator, label=f"rho_{index}")
            contact_gamma_value = 3**contact_odd * contact_rho - denominator * (
                (1 << contact_ell) * x - contact_offset
            )
            return contact_ell, contact_odd, contact_gamma_value

        ell_i, odd_i, gamma_i = contact_gamma(minimizer)
        ell_j, odd_j, gamma_j = contact_gamma(second_contact_index)
        xi = (1 << ell_j) * gamma_i - (1 << ell_i) * gamma_j
        scale = rho_min * ((1 << ell_j) * 3**odd_i + (1 << ell_i) * 3**odd_j)
        xi_abs_norm = fraction_to_float(Fraction(abs(xi), scale))
        xi_over_width = xi_abs_norm / width_over if width_over > 0 else None
        xi_is_zero = xi == 0

    return ReturnGateScore(
        probe_x=x,
        width_over_ab_floor=width_over,
        contact_index=minimizer,
        first_mismatch_index=first_index,
        first_mismatch_distance=first_distance,
        first_mismatch_event=first_event,
        first_negative_index=negative_index,
        first_negative_distance=negative_distance,
        return_class=return_class,
        second_contact_index=second_contact_index,
        second_contact_gap=second_contact_gap,
        lower_margin_over_ab_floor=ratio_to_float(lower_margin, ab_floor),
        upper_margin_over_ab_floor=ratio_to_float(upper_margin, ab_floor),
        max_credit_over_ab_floor=ratio_to_float(max_credit, ab_floor),
        gamma_over_width=gamma_over_width,
        gamma_over_3o_rho_min=gamma_over_floor,
        xi_abs_norm=xi_abs_norm,
        xi_over_width=xi_over_width,
        xi_is_zero=xi_is_zero,
    )


def random_neighbor_swaps(
    word: tuple[int, ...],
    *,
    depth: int,
    samples: int,
    rng: random.Random,
) -> Iterable[tuple[int, ...]]:
    """Yield random fixed-row neighbors around ``word``."""
    for _ in range(samples):
        candidate = word
        for _ in range(depth):
            zeros = [index for index, bit in enumerate(candidate) if bit == 0]
            ones = [index for index, bit in enumerate(candidate) if bit == 1]
            candidate = swap_bits(candidate, rng.choice(zeros), rng.choice(ones))
        yield candidate


def source_variants(source: WordSource, *, rotation_stride: int) -> Iterable[WordSource]:
    """Yield source plus optional cyclic-root variants."""
    yield source
    if rotation_stride <= 0:
        return
    for root in range(rotation_stride, len(source.word), rotation_stride):
        yield WordSource(
            source=f"{source.source}:rot{root}",
            word=rotate_word(source.word, root),
        )


def generated_words(
    *,
    row: tuple[int, int],
    random_depth: int,
    random_samples: int,
    rng: random.Random,
    include_h2: bool,
) -> Iterable[WordSource]:
    """Yield AB-local candidate words."""
    ab_word = uniform_ab_parity_vector(*row)
    yield WordSource(source="ab", word=ab_word)
    if include_h2:
        for move in h2_moves_from_ab(*row):
            yield WordSource(source=f"h2:{move.removed_one}->{move.inserted_one}", word=move.word)
    if random_samples:
        for index, word in enumerate(
            random_swaps(
                ab_word,
                depth=random_depth,
                samples=random_samples,
                rng=rng,
            )
        ):
            yield WordSource(source=f"random{random_depth}:{index}", word=word)


def score_word(
    source: WordSource,
    *,
    row: tuple[int, int],
    ab_word: tuple[int, ...],
    ab_values: tuple[Fraction, ...],
    ab_floor: Fraction,
    denominator: int,
    cap_bits: int,
    deficit_cap: int,
    floor_gate: float,
    centered_scaled_gate: float,
    hard_band_width_factor: float,
    compute_active_intervals: bool,
) -> CorridorRecord:
    """Score one word for formal centered-corridor and singleton pinning."""
    length, _odd_steps = row
    word = source.word
    if len(word) != length:
        raise ValueError("candidate word length does not match row")
    suffix_start = cap_bits
    suffix_stop = length - deficit_cap
    if suffix_start >= suffix_stop:
        raise ValueError("suffix window is empty; reduce cap or deficit")
    suffix = word[suffix_start:suffix_stop]
    suffix_length = len(suffix)
    suffix_modulus = 1 << suffix_length
    prefix = word[:suffix_start]
    prefix_modulus = 1 << suffix_start
    prefix_lift_modulus = 1 << suffix_stop

    profile = cyclic_cocycle_profile(word)
    word_floor = profile.floor_coordinate
    formal_values = profile.fixed_points
    defects = tuple(
        (ab_value - ab_floor) - (value - word_floor)
        for value, ab_value in zip(formal_values, ab_values, strict=True)
    )
    centered = max(Fraction(0), *defects)
    formal_active_index = formal_values.index(word_floor)
    floor_ratio = ratio_to_float(word_floor, ab_floor)
    centered_scaled_n = length * ratio_to_float(centered, ab_floor)
    epsilon = Fraction(str(centered_scaled_gate)) / length
    epsilon_float = fraction_to_float(epsilon)
    formal_width = 1 + fraction_to_float(epsilon) - floor_ratio
    formal_centered_margin = centered_scaled_gate - centered_scaled_n
    formal_hard_width_margin = hard_band_width_factor * epsilon_float - formal_width
    formal_centered_pass = (
        floor_gate <= floor_ratio <= 1
        and centered_scaled_n <= centered_scaled_gate
    )
    formal_hard_band_pass = (
        formal_centered_pass
        and 0 <= formal_width <= hard_band_width_factor * fraction_to_float(epsilon)
    )

    suffix_residue = parity_cylinder_residue(suffix)
    prefix_odd_steps, prefix_offset = prefix_affine_data(prefix)
    inverse_prefix_multiplier = pow(
        pow(3, prefix_odd_steps, prefix_lift_modulus),
        -1,
        prefix_lift_modulus,
    )
    prefix_low_residue = (-inverse_prefix_multiplier * prefix_offset) % prefix_modulus
    prefix_base_q = (pow(3, prefix_odd_steps) * prefix_low_residue + prefix_offset) // prefix_modulus
    r2_prefix_lift = (
        inverse_prefix_multiplier * (prefix_modulus * suffix_residue - prefix_offset)
    ) % prefix_lift_modulus
    r2_prefix_lift_low = 1 <= r2_prefix_lift < prefix_modulus
    r2_prefix_lift_q_b = (
        pow(3, prefix_odd_steps) * r2_prefix_lift + prefix_offset
    ) // prefix_modulus
    low_distance = low_window_distance(r2_prefix_lift, prefix_modulus=prefix_modulus)
    singleton_q_gap = r2_prefix_lift_q_b - suffix_residue
    singleton_low_prefix = r2_prefix_lift_low and r2_prefix_lift_q_b == suffix_residue
    full_residue = parity_cylinder_residue(word)
    full_low_entry = 1 <= full_residue < prefix_modulus

    rotated = word[suffix_start:] + word[:suffix_start]
    rotated_values = branch_values(suffix_residue, rotated)[:-1]
    values_by_index = [Fraction(0) for _ in range(length)]
    for offset, value in enumerate(rotated_values):
        values_by_index[(suffix_start + offset) % length] = value
    pinned_values = tuple(values_by_index)
    pinned_q_min = min(pinned_values)
    pinned_active_index = pinned_values.index(pinned_q_min)
    pinned_defects = tuple(
        (ab_value - ab_floor) - (value - pinned_q_min)
        for value, ab_value in zip(pinned_values, ab_values, strict=True)
    )
    pinned_centered = max(Fraction(0), *pinned_defects)
    pinned_q_min_over = ratio_to_float(pinned_q_min, ab_floor)
    pinned_centered_scaled = length * ratio_to_float(pinned_centered, ab_floor)
    pinned_width = 1 + fraction_to_float(epsilon) - pinned_q_min_over
    pinned_centered_margin = centered_scaled_gate - pinned_centered_scaled
    pinned_hard_width_margin = hard_band_width_factor * epsilon_float - pinned_width
    pinned_floor_window_margin = min(pinned_q_min_over - floor_gate, 1 - pinned_q_min_over)
    pinned_centered_pass = (
        floor_gate <= pinned_q_min_over <= 1
        and pinned_centered_scaled <= centered_scaled_gate
    )
    pinned_hard_band_pass = (
        pinned_centered_pass
        and 0 <= pinned_width <= hard_band_width_factor * fraction_to_float(epsilon)
    )
    active_intervals = (
        active_cell_intervals(
            word,
            entrance=suffix_start,
            ab_values=ab_values,
            ab_floor=ab_floor,
            floor_gate=Fraction(str(floor_gate)),
            epsilon=epsilon,
        )
        if compute_active_intervals
        else ()
    )
    active_progression_hits = 0
    nearest_interval_index: int | None = None
    nearest_interval_first: int | None = None
    nearest_interval_last: int | None = None
    nearest_interval_width: int | None = None
    nearest_interval_progression_value: int | None = None
    nearest_interval_side: str | None = None
    nearest_interval_endpoint: int | None = None
    nearest_interval_bound_source: str | None = None
    nearest_progression_distance: int | None = None
    nearest_singleton_distance: int | None = None
    return_gate: ReturnGateScore | None = None
    for interval in active_intervals:
        progression_miss = nearest_progression_miss(
            residue=prefix_base_q,
            modulus=suffix_modulus,
            first=interval.first,
            last=interval.last,
        )
        active_progression_hits += progression_miss.hits
        singleton_distance = singleton_distance_to_interval(
            prefix_base_q,
            first=interval.first,
            last=interval.last,
        )
        if nearest_progression_distance is None or (
            progression_miss.distance,
            singleton_distance,
            interval.index,
        ) < (
            nearest_progression_distance,
            nearest_singleton_distance if nearest_singleton_distance is not None else 0,
            nearest_interval_index if nearest_interval_index is not None else 0,
        ):
            nearest_interval_index = interval.index
            nearest_interval_first = interval.first
            nearest_interval_last = interval.last
            nearest_interval_width = interval.last - interval.first + 1
            nearest_interval_progression_value = progression_miss.value
            nearest_interval_side = progression_miss.side
            nearest_interval_endpoint = progression_miss.endpoint
            nearest_interval_bound_source = (
                interval.lower_source
                if progression_miss.side == "below"
                else interval.upper_source
                if progression_miss.side == "above"
                else "inside"
            )
            nearest_progression_distance = progression_miss.distance
            nearest_singleton_distance = singleton_distance
            return_gate = score_return_gate(
                word,
                ab_word=ab_word,
                ab_values=ab_values,
                ab_floor=ab_floor,
                denominator=denominator,
                entrance=suffix_start,
                minimizer=interval.index,
                x=progression_miss.endpoint,
                epsilon=epsilon,
            )

    return CorridorRecord(
        row=row,
        source=source.source,
        word=word,
        formal_active_index=formal_active_index,
        floor_ratio=floor_ratio,
        centered_scaled_n=centered_scaled_n,
        formal_centered_margin=formal_centered_margin,
        formal_width_over_ab_floor=formal_width,
        formal_hard_width_margin=formal_hard_width_margin,
        formal_centered_pass=formal_centered_pass,
        formal_hard_band_pass=formal_hard_band_pass,
        suffix_start=suffix_start,
        suffix_stop=suffix_stop,
        suffix_length=suffix_length,
        suffix_residue=suffix_residue,
        prefix_low_residue=prefix_low_residue,
        prefix_base_q=prefix_base_q,
        prefix_base_q_minus_suffix_residue=prefix_base_q - suffix_residue,
        full_residue=full_residue,
        full_low_entry=full_low_entry,
        r2_prefix_lift=r2_prefix_lift,
        r2_prefix_lift_low=r2_prefix_lift_low,
        low_window_distance=low_distance,
        low_window_distance_bits=log2_int_or_zero(low_distance),
        low_window_distance_fraction=low_distance / prefix_modulus,
        r2_prefix_lift_q_b=r2_prefix_lift_q_b,
        singleton_q_gap=singleton_q_gap,
        singleton_q_gap_bits=log2_int_or_zero(singleton_q_gap),
        singleton_low_prefix=singleton_low_prefix,
        pinned_active_index=pinned_active_index,
        pinned_q_min_over_ab_floor=pinned_q_min_over,
        pinned_centered_scaled_n=pinned_centered_scaled,
        pinned_centered_margin=pinned_centered_margin,
        pinned_width_over_ab_floor=pinned_width,
        pinned_hard_width_margin=pinned_hard_width_margin,
        pinned_floor_window_margin=pinned_floor_window_margin,
        pinned_centered_cell_pass=pinned_centered_pass,
        pinned_hard_band_pass=pinned_hard_band_pass,
        active_interval_count=len(active_intervals),
        active_interval_progression_hits=active_progression_hits,
        nearest_interval_index=nearest_interval_index,
        nearest_interval_first=nearest_interval_first,
        nearest_interval_last=nearest_interval_last,
        nearest_interval_width=nearest_interval_width,
        nearest_interval_progression_value=nearest_interval_progression_value,
        nearest_interval_side=nearest_interval_side,
        nearest_interval_endpoint=nearest_interval_endpoint,
        nearest_interval_bound_source=nearest_interval_bound_source,
        nearest_interval_progression_distance=nearest_progression_distance,
        nearest_interval_progression_distance_bits=(
            None if nearest_progression_distance is None else log2_int_or_zero(nearest_progression_distance)
        ),
        nearest_interval_singleton_distance=nearest_singleton_distance,
        nearest_interval_singleton_distance_bits=(
            None if nearest_singleton_distance is None else log2_int_or_zero(nearest_singleton_distance)
        ),
        return_gate_probe_x=None if return_gate is None else return_gate.probe_x,
        return_gate_width_over_ab_floor=None if return_gate is None else return_gate.width_over_ab_floor,
        return_gate_contact_index=None if return_gate is None else return_gate.contact_index,
        return_gate_first_mismatch_index=None if return_gate is None else return_gate.first_mismatch_index,
        return_gate_first_mismatch_distance=None if return_gate is None else return_gate.first_mismatch_distance,
        return_gate_first_mismatch_event=None if return_gate is None else return_gate.first_mismatch_event,
        return_gate_first_negative_index=None if return_gate is None else return_gate.first_negative_index,
        return_gate_first_negative_distance=None if return_gate is None else return_gate.first_negative_distance,
        return_gate_class=None if return_gate is None else return_gate.return_class,
        return_gate_second_contact_index=None if return_gate is None else return_gate.second_contact_index,
        return_gate_second_contact_gap=None if return_gate is None else return_gate.second_contact_gap,
        return_gate_lower_margin_over_ab_floor=(
            None if return_gate is None else return_gate.lower_margin_over_ab_floor
        ),
        return_gate_upper_margin_over_ab_floor=(
            None if return_gate is None else return_gate.upper_margin_over_ab_floor
        ),
        return_gate_max_credit_over_ab_floor=None if return_gate is None else return_gate.max_credit_over_ab_floor,
        return_gate_gamma_over_width=None if return_gate is None else return_gate.gamma_over_width,
        return_gate_gamma_over_3o_rho_min=None if return_gate is None else return_gate.gamma_over_3o_rho_min,
        return_gate_xi_abs_norm=None if return_gate is None else return_gate.xi_abs_norm,
        return_gate_xi_over_width=None if return_gate is None else return_gate.xi_over_width,
        return_gate_xi_is_zero=None if return_gate is None else return_gate.xi_is_zero,
    )


def scan_row(  # noqa: C901
    row: tuple[int, int],
    *,
    cap_bits: int,
    deficit_cap: int,
    include_h2: bool,
    random_depth: int,
    random_samples: int,
    random_seed: int,
    max_candidates: int | None,
    rotation_stride: int,
    structured_depth: int,
    structured_samples_per_seed: int,
    structured_seed_limit: int,
    floor_gate: float,
    centered_scaled_gate: float,
    hard_band_width_factor: float,
    compute_active_intervals: bool,
    progress_every: int,
) -> tuple[RowSummary, tuple[CorridorRecord, ...]]:
    """Scan generated words for one row."""
    length, odd_steps = row
    if cap_bits <= 0 or cap_bits >= length:
        raise ValueError("cap_bits must be in [1,n)")
    if deficit_cap < 0 or cap_bits >= length - deficit_cap:
        raise ValueError("deficit_cap leaves an empty suffix window")
    ab_word = uniform_ab_parity_vector(length, odd_steps)
    if cycle_denominator(ab_word) <= 0:
        raise ValueError("row must have positive AB denominator")
    ab_profile = cyclic_cocycle_profile(ab_word)
    ab_values = ab_profile.fixed_points
    ab_floor = ab_profile.floor_coordinate
    rng = random.Random(random_seed)
    started = time.monotonic()
    generated = 0
    records: list[CorridorRecord] = []
    seen_words: set[tuple[int, ...]] = set()

    def emit_progress() -> None:
        elapsed = max(time.monotonic() - started, 1e-9)
        best_formal = min(
            (record.formal_width_over_ab_floor for record in records if record.formal_centered_pass),
            default=float("inf"),
        )
        best_low_gap = min((record.low_window_distance_bits for record in records), default=float("inf"))
        print(
            f"[progress row=({length},{odd_steps})] generated={generated} "
            f"unique={len(seen_words)} formal={sum(r.formal_centered_pass for r in records)} "
            f"hard={sum(r.formal_hard_band_pass for r in records)} "
            f"singleton={sum(r.singleton_low_prefix for r in records)} "
            f"best_width={best_formal:.6g} best_low_gap_bits={best_low_gap:.3f} "
            f"rate={generated / elapsed:.1f}/s",
            file=sys.stderr,
            flush=True,
        )

    def score_source(source: WordSource) -> bool:
        nonlocal generated
        generated += 1
        if max_candidates is not None and generated > max_candidates:
            return False
        if source.word in seen_words:
            return True
        seen_words.add(source.word)
        records.append(
            score_word(
                source,
                row=row,
                ab_word=ab_word,
                ab_values=ab_values,
                ab_floor=ab_floor,
                denominator=ab_profile.denominator,
                cap_bits=cap_bits,
                deficit_cap=deficit_cap,
                floor_gate=floor_gate,
                centered_scaled_gate=centered_scaled_gate,
                hard_band_width_factor=hard_band_width_factor,
                compute_active_intervals=compute_active_intervals,
            )
        )
        if progress_every and generated % progress_every == 0:
            emit_progress()
        return True

    for source in generated_words(
        row=row,
        random_depth=random_depth,
        random_samples=random_samples,
        rng=rng,
        include_h2=include_h2,
    ):
        for variant in source_variants(source, rotation_stride=rotation_stride):
            if not score_source(variant):
                break
        if max_candidates is not None and generated > max_candidates:
            break

    structured_seeds = 0
    if structured_samples_per_seed:
        seeds = sorted(
            (record for record in records if record.formal_centered_pass),
            key=record_sort_key,
        )[:structured_seed_limit]
        structured_seeds = len(seeds)
        for seed_rank, seed in enumerate(seeds):
            for sample_index, word in enumerate(
                random_neighbor_swaps(
                    seed.word,
                    depth=structured_depth,
                    samples=structured_samples_per_seed,
                    rng=rng,
                )
            ):
                source = WordSource(
                    source=f"structured{structured_depth}:seed{seed_rank}:sample{sample_index}",
                    word=word,
                )
                if not score_source(source):
                    break
            if max_candidates is not None and generated > max_candidates:
                break

    elapsed = time.monotonic() - started
    record_tuple = tuple(records)
    prefix_modulus = 1 << cap_bits
    prefix_lift_modulus = 1 << (length - deficit_cap)
    low_window_probability = (prefix_modulus - 1) / prefix_lift_modulus
    summary = RowSummary(
        row=row,
        generated=generated if max_candidates is None else min(generated, max_candidates),
        unique=len(seen_words),
        scored=len(record_tuple),
        structured_seeds=structured_seeds,
        low_window_probability_log2=log2(low_window_probability),
        uniform_expected_low_window_hits=len(record_tuple) * low_window_probability,
        formal_centered=sum(record.formal_centered_pass for record in record_tuple),
        formal_hard_band=sum(record.formal_hard_band_pass for record in record_tuple),
        full_low_entry=sum(record.full_low_entry for record in record_tuple),
        r2_prefix_lift_low=sum(record.r2_prefix_lift_low for record in record_tuple),
        singleton_low_prefix=sum(record.singleton_low_prefix for record in record_tuple),
        pinned_centered_hits=sum(record.pinned_centered_cell_pass for record in record_tuple),
        pinned_hard_band_hits=sum(record.pinned_hard_band_pass for record in record_tuple),
        counterexample_shape_hits=sum(record.counterexample_shape for record in record_tuple),
        active_interval_records=sum(record.active_interval_count > 0 for record in record_tuple),
        active_interval_progression_hits=sum(record.active_interval_progression_hits for record in record_tuple),
        best_interval_progression_distance_bits=min(
            (
                record.nearest_interval_progression_distance_bits
                for record in record_tuple
                if record.nearest_interval_progression_distance_bits is not None
            ),
            default=None,
        ),
        best_low_window_distance_bits=min(
            (record.low_window_distance_bits for record in record_tuple),
            default=float("inf"),
        ),
        best_singleton_q_gap_bits=min(
            (record.singleton_q_gap_bits for record in record_tuple),
            default=float("inf"),
        ),
        elapsed_seconds=elapsed,
    )
    return summary, record_tuple


def fmt(value: float) -> str:
    """Format finite floats compactly."""
    if not isfinite(value):
        return "-"
    if abs(value) >= 1_000_000:
        return f"{value:.6g}"
    if abs(value) >= 100:
        return f"{value:.2f}"
    if abs(value) >= 10:
        return f"{value:.3f}"
    return f"{value:.6f}"


def fmt_optional(value: float | None) -> str:
    """Format optional floats compactly."""
    if value is None:
        return "-"
    return fmt(value)


def short_word(word: tuple[int, ...], *, limit: int = 80) -> str:
    """Return a compact word display."""
    text = word_to_text(word)
    if len(text) <= limit:
        return text
    return text[:limit] + "..."


def record_sort_key(record: CorridorRecord) -> tuple[int, int, int, float, float, int]:
    """Return ordering for theorem-facing candidates."""
    return (
        int(not record.counterexample_shape),
        int(not record.singleton_low_prefix),
        int(not record.formal_hard_band_pass),
        abs(record.formal_width_over_ab_floor),
        record.centered_scaled_n,
        abs(record.prefix_base_q_minus_suffix_residue),
    )


def write_records_csv(path: Path, records: tuple[CorridorRecord, ...]) -> None:
    """Write scored candidate records."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "length",
        "odd_steps",
        "source",
        "word_int",
        "formal_active_index",
        "floor_ratio",
        "centered_scaled_n",
        "formal_centered_margin",
        "formal_width_over_ab_floor",
        "formal_hard_width_margin",
        "formal_centered_pass",
        "formal_hard_band_pass",
        "suffix_start",
        "suffix_stop",
        "suffix_length",
        "suffix_residue",
        "prefix_low_residue",
        "prefix_base_q",
        "prefix_base_q_minus_suffix_residue",
        "full_residue",
        "full_low_entry",
        "r2_prefix_lift",
        "r2_prefix_lift_low",
        "low_window_distance",
        "low_window_distance_bits",
        "low_window_distance_fraction",
        "r2_prefix_lift_q_b",
        "singleton_q_gap",
        "singleton_q_gap_bits",
        "singleton_low_prefix",
        "pinned_active_index",
        "pinned_q_min_over_ab_floor",
        "pinned_centered_scaled_n",
        "pinned_centered_margin",
        "pinned_width_over_ab_floor",
        "pinned_hard_width_margin",
        "pinned_floor_window_margin",
        "pinned_centered_cell_pass",
        "pinned_hard_band_pass",
        "active_interval_count",
        "active_interval_progression_hits",
        "nearest_interval_index",
        "nearest_interval_first",
        "nearest_interval_last",
        "nearest_interval_width",
        "nearest_interval_progression_value",
        "nearest_interval_side",
        "nearest_interval_endpoint",
        "nearest_interval_bound_source",
        "nearest_interval_progression_distance",
        "nearest_interval_progression_distance_bits",
        "nearest_interval_singleton_distance",
        "nearest_interval_singleton_distance_bits",
        "return_gate_probe_x",
        "return_gate_width_over_ab_floor",
        "return_gate_contact_index",
        "return_gate_first_mismatch_index",
        "return_gate_first_mismatch_distance",
        "return_gate_first_mismatch_event",
        "return_gate_first_negative_index",
        "return_gate_first_negative_distance",
        "return_gate_class",
        "return_gate_second_contact_index",
        "return_gate_second_contact_gap",
        "return_gate_lower_margin_over_ab_floor",
        "return_gate_upper_margin_over_ab_floor",
        "return_gate_max_credit_over_ab_floor",
        "return_gate_gamma_over_width",
        "return_gate_gamma_over_3o_rho_min",
        "return_gate_xi_abs_norm",
        "return_gate_xi_over_width",
        "return_gate_xi_is_zero",
        "counterexample_shape",
        "word",
    ]
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for record in records:
            writer.writerow(
                (
                    record.row[0],
                    record.row[1],
                    record.source,
                    record.word_int,
                    record.formal_active_index,
                    f"{record.floor_ratio:.17g}",
                    f"{record.centered_scaled_n:.17g}",
                    f"{record.formal_centered_margin:.17g}",
                    f"{record.formal_width_over_ab_floor:.17g}",
                    f"{record.formal_hard_width_margin:.17g}",
                    int(record.formal_centered_pass),
                    int(record.formal_hard_band_pass),
                    record.suffix_start,
                    record.suffix_stop,
                    record.suffix_length,
                    record.suffix_residue,
                    record.prefix_low_residue,
                    record.prefix_base_q,
                    record.prefix_base_q_minus_suffix_residue,
                    record.full_residue,
                    int(record.full_low_entry),
                    record.r2_prefix_lift,
                    int(record.r2_prefix_lift_low),
                    record.low_window_distance,
                    f"{record.low_window_distance_bits:.17g}",
                    f"{record.low_window_distance_fraction:.17g}",
                    record.r2_prefix_lift_q_b,
                    record.singleton_q_gap,
                    f"{record.singleton_q_gap_bits:.17g}",
                    int(record.singleton_low_prefix),
                    record.pinned_active_index,
                    f"{record.pinned_q_min_over_ab_floor:.17g}",
                    f"{record.pinned_centered_scaled_n:.17g}",
                    f"{record.pinned_centered_margin:.17g}",
                    f"{record.pinned_width_over_ab_floor:.17g}",
                    f"{record.pinned_hard_width_margin:.17g}",
                    f"{record.pinned_floor_window_margin:.17g}",
                    int(record.pinned_centered_cell_pass),
                    int(record.pinned_hard_band_pass),
                    record.active_interval_count,
                    record.active_interval_progression_hits,
                    "" if record.nearest_interval_index is None else record.nearest_interval_index,
                    "" if record.nearest_interval_first is None else record.nearest_interval_first,
                    "" if record.nearest_interval_last is None else record.nearest_interval_last,
                    "" if record.nearest_interval_width is None else record.nearest_interval_width,
                    ""
                    if record.nearest_interval_progression_value is None
                    else record.nearest_interval_progression_value,
                    "" if record.nearest_interval_side is None else record.nearest_interval_side,
                    "" if record.nearest_interval_endpoint is None else record.nearest_interval_endpoint,
                    "" if record.nearest_interval_bound_source is None else record.nearest_interval_bound_source,
                    ""
                    if record.nearest_interval_progression_distance is None
                    else record.nearest_interval_progression_distance,
                    ""
                    if record.nearest_interval_progression_distance_bits is None
                    else f"{record.nearest_interval_progression_distance_bits:.17g}",
                    ""
                    if record.nearest_interval_singleton_distance is None
                    else record.nearest_interval_singleton_distance,
                    ""
                    if record.nearest_interval_singleton_distance_bits is None
                    else f"{record.nearest_interval_singleton_distance_bits:.17g}",
                    "" if record.return_gate_probe_x is None else record.return_gate_probe_x,
                    ""
                    if record.return_gate_width_over_ab_floor is None
                    else f"{record.return_gate_width_over_ab_floor:.17g}",
                    "" if record.return_gate_contact_index is None else record.return_gate_contact_index,
                    ""
                    if record.return_gate_first_mismatch_index is None
                    else record.return_gate_first_mismatch_index,
                    ""
                    if record.return_gate_first_mismatch_distance is None
                    else record.return_gate_first_mismatch_distance,
                    ""
                    if record.return_gate_first_mismatch_event is None
                    else record.return_gate_first_mismatch_event,
                    ""
                    if record.return_gate_first_negative_index is None
                    else record.return_gate_first_negative_index,
                    ""
                    if record.return_gate_first_negative_distance is None
                    else record.return_gate_first_negative_distance,
                    "" if record.return_gate_class is None else record.return_gate_class,
                    "" if record.return_gate_second_contact_index is None else record.return_gate_second_contact_index,
                    "" if record.return_gate_second_contact_gap is None else record.return_gate_second_contact_gap,
                    ""
                    if record.return_gate_lower_margin_over_ab_floor is None
                    else f"{record.return_gate_lower_margin_over_ab_floor:.17g}",
                    ""
                    if record.return_gate_upper_margin_over_ab_floor is None
                    else f"{record.return_gate_upper_margin_over_ab_floor:.17g}",
                    ""
                    if record.return_gate_max_credit_over_ab_floor is None
                    else f"{record.return_gate_max_credit_over_ab_floor:.17g}",
                    ""
                    if record.return_gate_gamma_over_width is None
                    else f"{record.return_gate_gamma_over_width:.17g}",
                    ""
                    if record.return_gate_gamma_over_3o_rho_min is None
                    else f"{record.return_gate_gamma_over_3o_rho_min:.17g}",
                    ""
                    if record.return_gate_xi_abs_norm is None
                    else f"{record.return_gate_xi_abs_norm:.17g}",
                    ""
                    if record.return_gate_xi_over_width is None
                    else f"{record.return_gate_xi_over_width:.17g}",
                    "" if record.return_gate_xi_is_zero is None else int(record.return_gate_xi_is_zero),
                    int(record.counterexample_shape),
                    word_to_text(record.word),
                )
            )


def print_report(  # noqa: C901
    summaries: tuple[RowSummary, ...],
    records: tuple[CorridorRecord, ...],
    *,
    top: int,
    records_csv: Path | None,
) -> None:
    """Print a compact Markdown report."""
    print("# L5 Centered-Corridor Word-First Probe")
    print()
    print(
        "| row | generated | unique | struct seeds | formal centered | formal hard | full low-entry | "
        "low suffix lift | singleton low-prefix | pinned centered | pinned hard | "
        "counter shape | active cells | active hits | best I-gap bits | null low hits | "
        "null log2 p | best low-gap bits | best q-gap bits | seconds |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for summary in summaries:
        print(
            f"| ({summary.row[0]},{summary.row[1]}) | {summary.generated} | "
            f"{summary.unique} | {summary.structured_seeds} | "
            f"{summary.formal_centered} | {summary.formal_hard_band} | "
            f"{summary.full_low_entry} | {summary.r2_prefix_lift_low} | "
            f"{summary.singleton_low_prefix} | {summary.pinned_centered_hits} | "
            f"{summary.pinned_hard_band_hits} | {summary.counterexample_shape_hits} | "
            f"{summary.active_interval_records} | {summary.active_interval_progression_hits} | "
            f"{fmt_optional(summary.best_interval_progression_distance_bits)} | "
            f"{fmt(summary.uniform_expected_low_window_hits)} | "
            f"{fmt(summary.low_window_probability_log2)} | "
            f"{fmt(summary.best_low_window_distance_bits)} | "
            f"{fmt(summary.best_singleton_q_gap_bits)} | "
            f"{summary.elapsed_seconds:.2f} |"
        )

    print()
    print("## Top Candidates")
    print()
    print(
        "| rank | row | source | floor | nG | width | low-gap bits | q-gap bits | "
        "singleton | active I | I-gap bits | pinned min | pinned nG | pinned width | counter | word |"
    )
    print("|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|")
    ordered = sorted(records, key=record_sort_key)[:top]
    for rank, record in enumerate(ordered, start=1):
        print(
            f"| {rank} | ({record.row[0]},{record.row[1]}) | `{record.source}` | "
            f"{fmt(record.floor_ratio)} | {fmt(record.centered_scaled_n)} | "
            f"{fmt(record.formal_width_over_ab_floor)} | "
            f"{fmt(record.low_window_distance_bits)} | {fmt(record.singleton_q_gap_bits)} | "
            f"{int(record.singleton_low_prefix)} | "
            f"{record.active_interval_count} | "
            f"{fmt_optional(record.nearest_interval_progression_distance_bits)} | "
            f"{fmt(record.pinned_q_min_over_ab_floor)} | {fmt(record.pinned_centered_scaled_n)} | "
            f"{fmt(record.pinned_width_over_ab_floor)} | {int(record.counterexample_shape)} | "
            f"`{short_word(record.word)}` |"
        )

    legal = [record for record in records if record.singleton_low_prefix]
    if legal:
        print()
        print("## Legal Singleton Candidates")
        print()
        print("| rank | row | source | pinned min | pinned nG | pinned hard | counter | q_B-r2 |")
        print("|---:|---:|---|---:|---:|---:|---:|---:|")
        for rank, record in enumerate(
            sorted(
                legal,
                key=lambda item: (
                    int(not item.pinned_centered_cell_pass),
                    item.pinned_centered_scaled_n,
                    abs(item.pinned_width_over_ab_floor),
                ),
            )[:top],
            start=1,
        ):
            print(
                f"| {rank} | ({record.row[0]},{record.row[1]}) | `{record.source}` | "
                f"{fmt(record.pinned_q_min_over_ab_floor)} | "
                f"{fmt(record.pinned_centered_scaled_n)} | "
                f"{int(record.pinned_hard_band_pass)} | {int(record.counterexample_shape)} | "
                f"{record.prefix_base_q_minus_suffix_residue} |"
            )

    interval_records = [record for record in records if record.active_interval_count]
    if interval_records:
        print()
        print("## Nearest Active-Interval Misses")
        print()
        print(
            "| rank | row | source | cells | hits | I | side | source | width | "
            "I-gap bits | singleton I-gap bits | floor | nG |"
        )
        print("|---:|---:|---|---:|---:|---:|---|---|---:|---:|---:|---:|---:|")
        for rank, record in enumerate(
            sorted(
                interval_records,
                key=lambda item: (
                    item.nearest_interval_progression_distance_bits
                    if item.nearest_interval_progression_distance_bits is not None
                    else float("inf"),
                    int(not item.formal_hard_band_pass),
                    item.centered_scaled_n,
                ),
            )[:top],
            start=1,
        ):
            print(
                f"| {rank} | ({record.row[0]},{record.row[1]}) | `{record.source}` | "
                f"{record.active_interval_count} | {record.active_interval_progression_hits} | "
                f"{record.nearest_interval_index} | {record.nearest_interval_side} | "
                f"`{record.nearest_interval_bound_source}` | {record.nearest_interval_width} | "
                f"{fmt_optional(record.nearest_interval_progression_distance_bits)} | "
                f"{fmt_optional(record.nearest_interval_singleton_distance_bits)} | "
                f"{fmt(record.floor_ratio)} | {fmt(record.centered_scaled_n)} |"
            )

        gate_records = [record for record in interval_records if record.return_gate_class is not None]
        if gate_records:
            print()
            print("## Return-Gate Trichotomy At Nearest Active Endpoint")
            print()
            classes = Counter(record.return_gate_class for record in gate_records)
            class_summary = ", ".join(f"`{key}`={value}" for key, value in classes.most_common())
            print(f"classes: {class_summary}")
            print()
            print(
                "| rank | row | source | class | first | neg | B/m_A | Gamma/B | "
                "Xi/B | lower | upper | max G | 2nd gap | side | I-gap bits |"
            )
            print("|---:|---:|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---:|")
            for rank, record in enumerate(
                sorted(
                    gate_records,
                    key=lambda item: (
                        item.nearest_interval_progression_distance_bits
                        if item.nearest_interval_progression_distance_bits is not None
                        else float("inf"),
                        item.return_gate_class or "",
                    ),
                )[:top],
                start=1,
            ):
                first = (
                    "-"
                    if (
                        record.return_gate_first_mismatch_event is None
                        or record.return_gate_first_mismatch_distance is None
                    )
                    else f"{record.return_gate_first_mismatch_event}@{record.return_gate_first_mismatch_distance}"
                )
                negative = (
                    "-"
                    if record.return_gate_first_negative_distance is None
                    else f"01@{record.return_gate_first_negative_distance}"
                )
                second_gap = (
                    ""
                    if record.return_gate_second_contact_gap is None
                    else str(record.return_gate_second_contact_gap)
                )
                print(
                    f"| {rank} | ({record.row[0]},{record.row[1]}) | `{record.source}` | "
                    f"`{record.return_gate_class}` | {first} | {negative} | "
                    f"{fmt_optional(record.return_gate_width_over_ab_floor)} | "
                    f"{fmt_optional(record.return_gate_gamma_over_width)} | "
                    f"{fmt_optional(record.return_gate_xi_over_width)} | "
                    f"{fmt_optional(record.return_gate_lower_margin_over_ab_floor)} | "
                    f"{fmt_optional(record.return_gate_upper_margin_over_ab_floor)} | "
                    f"{fmt_optional(record.return_gate_max_credit_over_ab_floor)} | "
                    f"{second_gap} | "
                    f"{record.nearest_interval_side} | "
                    f"{fmt_optional(record.nearest_interval_progression_distance_bits)} |"
                )

    near_low = [record for record in records if not record.r2_prefix_lift_low]
    if near_low:
        print()
        print("## Nearest Low-Window Misses")
        print()
        print("| rank | row | source | formal hard | low-gap bits | low-gap/window | q-gap bits | floor | nG |")
        print("|---:|---:|---|---:|---:|---:|---:|---:|---:|")
        for rank, record in enumerate(
            sorted(
                near_low,
                key=lambda item: (
                    item.low_window_distance_bits,
                    int(not item.formal_hard_band_pass),
                    item.singleton_q_gap_bits,
                ),
            )[:top],
            start=1,
        ):
            print(
                f"| {rank} | ({record.row[0]},{record.row[1]}) | `{record.source}` | "
                f"{int(record.formal_hard_band_pass)} | {fmt(record.low_window_distance_bits)} | "
                f"{fmt(record.low_window_distance_fraction)} | "
                f"{fmt(record.singleton_q_gap_bits)} | {fmt(record.floor_ratio)} | "
                f"{fmt(record.centered_scaled_n)} |"
            )

    if records_csv is not None:
        print()
        print(f"records csv: `{records_csv}`")


def main() -> None:  # noqa: C901
    """Run the centered-corridor probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", action="append", type=parse_row)
    parser.add_argument("--cap-bits", type=int, default=16)
    parser.add_argument("--deficit-cap", type=int, default=8)
    parser.add_argument("--no-h2", action="store_true")
    parser.add_argument("--random-depth", type=int, default=2)
    parser.add_argument("--random-samples", type=int, default=0)
    parser.add_argument("--random-seed", type=int, default=20260619)
    parser.add_argument("--max-candidates", type=int)
    parser.add_argument(
        "--rotation-stride",
        type=int,
        default=0,
        help="Also score cyclic root rotations every STRIDE positions; 0 disables.",
    )
    parser.add_argument("--structured-depth", type=int, default=1)
    parser.add_argument("--structured-samples-per-seed", type=int, default=0)
    parser.add_argument("--structured-seed-limit", type=int, default=24)
    parser.add_argument("--floor-gate", type=float, default=0.15)
    parser.add_argument("--centered-scaled-gate", type=float, default=10.0)
    parser.add_argument("--hard-band-width-factor", type=float, default=3.0)
    parser.add_argument(
        "--active-intervals",
        action="store_true",
        help="Compute exact active-cell intervals and progression distances.",
    )
    parser.add_argument("--progress-every", type=int, default=0)
    parser.add_argument("--top", type=int, default=12)
    parser.add_argument("--records-csv", type=Path)
    args = parser.parse_args()

    if args.cap_bits <= 0:
        raise SystemExit("--cap-bits must be positive")
    if args.deficit_cap < 0:
        raise SystemExit("--deficit-cap must be nonnegative")
    if args.random_depth < 0:
        raise SystemExit("--random-depth must be nonnegative")
    if args.random_samples < 0:
        raise SystemExit("--random-samples must be nonnegative")
    if args.max_candidates is not None and args.max_candidates <= 0:
        raise SystemExit("--max-candidates must be positive")
    if args.rotation_stride < 0:
        raise SystemExit("--rotation-stride must be nonnegative")
    if args.structured_depth < 0:
        raise SystemExit("--structured-depth must be nonnegative")
    if args.structured_samples_per_seed < 0:
        raise SystemExit("--structured-samples-per-seed must be nonnegative")
    if args.structured_seed_limit <= 0:
        raise SystemExit("--structured-seed-limit must be positive")
    if args.progress_every < 0:
        raise SystemExit("--progress-every must be nonnegative")
    if args.top <= 0:
        raise SystemExit("--top must be positive")
    if args.centered_scaled_gate <= 0:
        raise SystemExit("--centered-scaled-gate must be positive")
    if args.hard_band_width_factor <= 0:
        raise SystemExit("--hard-band-width-factor must be positive")

    rows = tuple(args.row or [(89, 56)])
    summaries: list[RowSummary] = []
    records: list[CorridorRecord] = []
    for row in rows:
        summary, row_records = scan_row(
            row,
            cap_bits=args.cap_bits,
            deficit_cap=args.deficit_cap,
            include_h2=not args.no_h2,
            random_depth=args.random_depth,
            random_samples=args.random_samples,
            random_seed=args.random_seed,
            max_candidates=args.max_candidates,
            rotation_stride=args.rotation_stride,
            structured_depth=args.structured_depth,
            structured_samples_per_seed=args.structured_samples_per_seed,
            structured_seed_limit=args.structured_seed_limit,
            floor_gate=args.floor_gate,
            centered_scaled_gate=args.centered_scaled_gate,
            hard_band_width_factor=args.hard_band_width_factor,
            compute_active_intervals=args.active_intervals,
            progress_every=args.progress_every,
        )
        summaries.append(summary)
        records.extend(row_records)

    record_tuple = tuple(records)
    if args.records_csv is not None:
        write_records_csv(args.records_csv, record_tuple)
    print_report(
        tuple(summaries),
        record_tuple,
        top=args.top,
        records_csv=args.records_csv,
    )


if __name__ == "__main__":
    main()
