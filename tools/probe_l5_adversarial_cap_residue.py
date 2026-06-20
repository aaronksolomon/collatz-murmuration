"""Adversarial L5 cap-residue and new-fiber probe.

This is a high-row companion to ``probe_l5_centered_corridor.py``.  It avoids
full H2 enumeration and all-cell interval construction.  Instead it samples
AB-local words, scores only the lowest few candidate active roots exactly, and
keeps a bounded frontier of the most dangerous cap-residue records.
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
from statistics import median

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile
from collatz.cycles import cycle_denominator, parity_vector_to_int, uniform_ab_parity_vector
from tools.probe_l5_centered_corridor import (
    ActiveInterval,
    WordSource,
    apply_affine_bound_with_source,
    ceil_div,
    exact_int,
    first_mismatch,
    first_negative_mismatch_after,
    fraction_to_float,
    log2_int_or_zero,
    nearest_progression_miss,
    prefix_affine_data,
    ratio_to_float,
    residue_hits_interval,
    rotate_word,
    singleton_distance_to_interval,
)
from tools.profile_parity_cylinders import parity_cylinder_residue
from tools.survey_integer_near_cycles import parse_row
from tools.tailored_trace_reverse_probe import word_to_text


@dataclass(frozen=True)
class TransportDatum:
    """Affine transport data from a start index to one entrance index."""

    ell: int
    odd: int
    offset: int


@dataclass(frozen=True)
class CapResidueScore:
    """One exact adversarial score."""

    row: tuple[int, int]
    source: str
    word: tuple[int, ...]
    formal_active_index: int
    floor_ratio: float
    centered_scaled_n: float
    formal_width_over_ab_floor: float
    formal_centered_pass: bool
    formal_hard_band_pass: bool
    suffix_start: int
    suffix_stop: int
    suffix_length: int
    prefix_base_q: int
    suffix_residue: int
    active_root_count: int
    active_interval_index: int | None = None
    active_interval_first: int | None = None
    active_interval_last: int | None = None
    active_interval_width: int | None = None
    active_interval_lower_source: str | None = None
    active_interval_upper_source: str | None = None
    active_interval_hits: int = 0
    active_interval_first_hit: int | None = None
    nearest_progression_value: int | None = None
    nearest_progression_side: str | None = None
    nearest_progression_distance: int | None = None
    nearest_progression_distance_bits: float | None = None
    singleton_distance: int | None = None
    singleton_distance_bits: float | None = None
    cap_residue_gap: int | None = None
    cap_residue_room: int | None = None
    cap_residue_margin: int | None = None
    cap_residue_margin_over_width: float | None = None
    cap_residue_pass: bool | None = None
    prefix_q_above_beta: bool | None = None
    delta_over_width_log2: float | None = None
    cap_endpoint_numerator: int | None = None
    cap_endpoint_denominator: int | None = None
    cap_endpoint_floor: int | None = None
    cap_endpoint_floor_delta: int | None = None
    cap_phase_numerator: int | None = None
    cap_phase_numerator_positive: bool | None = None
    cap_contact_height_gap_over_ab_floor: float | None = None
    cap_singleton_range_pass: bool | None = None
    cap_phase_ceiling: int | None = None
    cap_phase_ceiling_matches_gap: bool | None = None
    cap_phase_floor_quotient: int | None = None
    cap_phase_remainder: int | None = None
    cap_phase_remainder_nonzero: bool | None = None
    cap_phase_below_modulus: bool | None = None
    cap_phase_below_room: bool | None = None
    cap_phase_zero_residue: bool | None = None
    cap_phase_top_residue: bool | None = None
    cap_phase_forbidden_residue: bool | None = None
    cap_phase_room_slack_bits: float | None = None
    cap_phase_p_residue: int | None = None
    cap_phase_p_interval_pass: bool | None = None
    cap_phase_p_top_bucket: bool | None = None
    cap_phase_p_zero_bucket: bool | None = None
    cap_phase_p_lower_margin_bits: float | None = None
    cap_phase_p_upper_margin_bits: float | None = None
    beta_high_block: int | None = None
    beta_mod_residue: int | None = None
    beta_high_block_mismatch: int | None = None
    beta_carry_nu: int | None = None
    beta_carry_delta: int | None = None
    beta_carry_delta_mod: int | None = None
    beta_high_block_formula_pass: bool | None = None
    prefix_q_mod_residue: int | None = None
    prefix_q_residue_matches_gap_beta: bool | None = None
    return_class: str | None = None
    first_mismatch_event: str | None = None
    first_mismatch_distance: int | None = None
    first_negative_distance: int | None = None
    cell_forced_contact_count: int | None = None
    cell_forced_new_fiber_count: int | None = None
    best_forced_new_fiber_index: int | None = None
    best_forced_new_fiber_separation: float | None = None
    best_forced_new_fiber_same_fiber: bool | None = None

    @property
    def word_int(self) -> int:
        """Return fixed-width integer encoding of the word."""
        return parity_vector_to_int(self.word)

    @property
    def has_active_interval(self) -> bool:
        """Return whether an exact selected active interval was nonempty."""
        return self.active_interval_index is not None

    @property
    def cap_endpoint_source(self) -> bool:
        """Return whether the selected upper endpoint is a cap source."""
        return bool(self.active_interval_upper_source and self.active_interval_upper_source.startswith("cap:"))


@dataclass(frozen=True)
class ProbeSummary:
    """Aggregate row summary."""

    row: tuple[int, int]
    generated: int
    unique: int
    scored: int
    formal_centered: int
    formal_hard: int
    active_intervals: int
    active_hits: int
    cap_sources: int
    cap_residue_pass: int
    cap_residue_fail: int
    best_delta_over_width_log2: float | None
    best_gap_bits: float | None
    elapsed_seconds: float


def fmt(value: float) -> str:
    """Format finite floats compactly."""
    if not isfinite(value):
        return "-"
    if abs(value) >= 100:
        return f"{value:.3f}"
    if abs(value) >= 10:
        return f"{value:.4f}"
    return f"{value:.6f}"


def fmt_optional(value: float | None) -> str:
    """Format optional floats compactly."""
    if value is None:
        return "-"
    return fmt(value)


def finite_profile(values: list[float]) -> str:
    """Return min/q50/q90/max for finite floats."""
    finite = sorted(value for value in values if isfinite(value))
    if not finite:
        return "-"
    q90 = finite[round(0.9 * (len(finite) - 1))]
    return f"{fmt(finite[0])}/{fmt(median(finite))}/{fmt(q90)}/{fmt(finite[-1])}"


def short_word(word: tuple[int, ...], *, limit: int = 96) -> str:
    """Return a compact word display."""
    text = word_to_text(word)
    if len(text) <= limit:
        return text
    return text[:limit] + "..."


def transport_data_to_entrance_fast(word: tuple[int, ...], *, entrance: int) -> tuple[TransportDatum, ...]:
    """Return all transport triples to ``entrance`` in one backward pass."""
    length = len(word)
    entrance %= length
    data: list[TransportDatum | None] = [None] * length
    ell = 0
    odd = 0
    offset = 0
    pow3 = 1
    index = entrance
    data[index] = TransportDatum(ell=ell, odd=odd, offset=offset)
    for _ in range(1, length):
        previous = (index - 1) % length
        bit = word[previous]
        if bit:
            offset = 2 * offset + pow3
            odd += 1
            pow3 *= 3
        else:
            offset *= 2
        ell += 1
        index = previous
        data[index] = TransportDatum(ell=ell, odd=odd, offset=offset)
    return tuple(item for item in data if item is not None)


def affine_data(transports: tuple[TransportDatum, ...]) -> tuple[tuple[Fraction, Fraction], ...]:
    """Return ``q_i(x)=slope*x+intercept`` for all transported coordinates."""
    values: list[tuple[Fraction, Fraction]] = []
    for item in transports:
        denominator = 3**item.odd
        values.append((Fraction(1 << item.ell, denominator), Fraction(-item.offset, denominator)))
    return tuple(values)


def active_cell_interval_for_root(
    *,
    minimizer: int,
    affine: tuple[tuple[Fraction, Fraction], ...],
    ab_values: tuple[Fraction, ...],
    ab_floor: Fraction,
    floor_gate: Fraction,
    epsilon: Fraction,
) -> ActiveInterval | None:
    """Return the exact active interval for one proposed minimizer."""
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
            return None

    for index, (slope, intercept) in enumerate(affine):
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
            return None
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
            return None
    if lower is None or upper is None or lower > upper:
        return None
    return ActiveInterval(
        index=minimizer,
        first=lower,
        last=upper,
        lower_source=lower_source,
        upper_source=upper_source,
    )


def interval_rank(
    interval: ActiveInterval,
    *,
    prefix_base_q: int,
    suffix_modulus: int,
) -> tuple[int, float, int, int]:
    """Return a danger rank for one interval."""
    miss = nearest_progression_miss(
        residue=prefix_base_q,
        modulus=suffix_modulus,
        first=interval.first,
        last=interval.last,
    )
    width = interval.last - interval.first + 1
    delta = (prefix_base_q - interval.last) % suffix_modulus
    delta_over_width = float("inf") if width <= 0 or delta <= 0 else log2(delta / width)
    return (int(miss.hits == 0), delta_over_width, miss.distance, interval.index)


def contact_fiber_key(
    *,
    denominator: int,
    rho: int,
    transport: TransportDatum,
) -> Fraction:
    """Return reduced endpoint key for ``U_i`` using AB coordinate ``rho/D``."""
    numerator = 3**transport.odd * rho + denominator * transport.offset
    denominator_key = denominator * (1 << transport.ell)
    return Fraction(numerator, denominator_key)


def cap_endpoint_key(
    *,
    denominator: int,
    rho_min: int,
    transport: TransportDatum,
) -> Fraction:
    """Return reduced endpoint key for the cap endpoint using ``rho_min``."""
    numerator = 3**transport.odd * rho_min + denominator * transport.offset
    denominator_key = denominator * (1 << transport.ell)
    return Fraction(numerator, denominator_key)


def endpoint_value(
    slope: Fraction,
    intercept: Fraction,
    *,
    x: int,
) -> Fraction:
    """Evaluate one affine endpoint."""
    return slope * x + intercept


def forced_contact_scan(
    *,
    minimizer: int,
    interval: ActiveInterval,
    affine: tuple[tuple[Fraction, Fraction], ...],
    transports: tuple[TransportDatum, ...],
    ab_values: tuple[Fraction, ...],
    ab_floor: Fraction,
    denominator: int,
    epsilon: Fraction,
) -> tuple[int, int, int | None, float | None, bool | None]:
    """Scan contacts forced hard over the selected active interval."""
    p_slope, p_intercept = affine[minimizer]
    rho_values = tuple(exact_int(value * denominator, label=f"rho_{index}") for index, value in enumerate(ab_values))
    rho_min = exact_int(ab_floor * denominator, label="rho_min")
    p_key = contact_fiber_key(
        denominator=denominator,
        rho=rho_values[minimizer],
        transport=transports[minimizer],
    )
    max_b = max(
        ab_floor * (1 + epsilon) - endpoint_value(p_slope, p_intercept, x=interval.first),
        ab_floor * (1 + epsilon) - endpoint_value(p_slope, p_intercept, x=interval.last),
    )
    forced_count = 0
    new_fiber_count = 0
    best_index: int | None = None
    best_separation: float | None = None
    best_same_fiber: bool | None = None

    for index, (slope, intercept) in enumerate(affine):
        if index == minimizer:
            continue
        deviations = (
            endpoint_value(slope, intercept, x=interval.first) - ab_values[index],
            endpoint_value(slope, intercept, x=interval.last) - ab_values[index],
        )
        if not all(value < 0 for value in deviations):
            continue
        lower_slacks = (
            deviations[0] + ab_floor * (1 + epsilon) - endpoint_value(p_slope, p_intercept, x=interval.first),
            deviations[1] + ab_floor * (1 + epsilon) - endpoint_value(p_slope, p_intercept, x=interval.last),
        )
        if not all(value >= 0 for value in lower_slacks):
            continue

        forced_count += 1
        key = contact_fiber_key(
            denominator=denominator,
            rho=rho_values[index],
            transport=transports[index],
        )
        same_fiber = key == p_key
        if same_fiber:
            continue
        new_fiber_count += 1
        p_transport = transports[minimizer]
        j_transport = transports[index]
        u_p = cap_endpoint_key(
            denominator=denominator,
            rho_min=rho_min,
            transport=p_transport,
        )
        u_j = contact_fiber_key(
            denominator=denominator,
            rho=rho_values[index],
            transport=j_transport,
        )
        radius = max_b * (
            Fraction(3**p_transport.odd, 1 << p_transport.ell)
            + Fraction(3**j_transport.odd, 1 << j_transport.ell)
        )
        separation = float("inf") if radius == 0 else fraction_to_float(abs(u_p - u_j) / radius)
        if best_separation is None or separation > best_separation:
            best_index = index
            best_separation = separation
            best_same_fiber = same_fiber

    return forced_count, new_fiber_count, best_index, best_separation, best_same_fiber


def return_gate_label(
    word: tuple[int, ...],
    *,
    ab_word: tuple[int, ...],
    minimizer: int,
) -> tuple[str, str | None, int | None, int | None]:
    """Return a cheap mismatch-based return-gate label."""
    first_distance, first_event, _first_index = first_mismatch(word, ab_word, start=minimizer)
    if first_distance is None:
        return "no_mismatch", None, None, None
    if first_event != "10":
        return f"first_{first_event}", first_event, first_distance, None
    negative_distance, _negative_index = first_negative_mismatch_after(
        word,
        ab_word,
        start=minimizer,
        after_distance=first_distance,
    )
    if negative_distance is None:
        return "no_negative_after_positive", first_event, first_distance, None
    return "has_negative_after_positive", first_event, first_distance, negative_distance


def score_word(  # noqa: C901, PLR0913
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
    active_roots: int,
    exact_centered_slack: float,
    contact_scan: bool,
) -> CapResidueScore:
    """Score one word with exact single-cell cap-residue diagnostics."""
    length, _odd_steps = row
    word = source.word
    suffix_start = cap_bits
    suffix_stop = length - deficit_cap
    suffix = word[suffix_start:suffix_stop]
    suffix_length = len(suffix)
    suffix_modulus = 1 << suffix_length
    prefix = word[:suffix_start]
    prefix_modulus = 1 << suffix_start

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
    formal_width = 1 + fraction_to_float(epsilon) - floor_ratio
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
    prefix_base_q = (
        pow(3, prefix_odd_steps) * (
            (-pow(pow(3, prefix_odd_steps, prefix_modulus), -1, prefix_modulus) * prefix_offset)
            % prefix_modulus
        )
        + prefix_offset
    ) // prefix_modulus

    exact_screen_pass = (
        floor_ratio >= floor_gate
        and centered_scaled_n <= centered_scaled_gate * exact_centered_slack
    )
    if not exact_screen_pass:
        return CapResidueScore(
            row=row,
            source=source.source,
            word=word,
            formal_active_index=formal_active_index,
            floor_ratio=floor_ratio,
            centered_scaled_n=centered_scaled_n,
            formal_width_over_ab_floor=formal_width,
            formal_centered_pass=formal_centered_pass,
            formal_hard_band_pass=formal_hard_band_pass,
            suffix_start=suffix_start,
            suffix_stop=suffix_stop,
            suffix_length=suffix_length,
            prefix_base_q=prefix_base_q,
            suffix_residue=suffix_residue,
            active_root_count=0,
        )

    transports = transport_data_to_entrance_fast(word, entrance=suffix_start)
    affine = affine_data(transports)
    root_candidates = sorted(range(length), key=lambda index: (formal_values[index], index))[:active_roots]
    intervals = tuple(
        interval
        for root in root_candidates
        if (
            interval := active_cell_interval_for_root(
                minimizer=root,
                affine=affine,
                ab_values=ab_values,
                ab_floor=ab_floor,
                floor_gate=Fraction(str(floor_gate)),
                epsilon=epsilon,
            )
        )
        is not None
    )
    if not intervals:
        return CapResidueScore(
            row=row,
            source=source.source,
            word=word,
            formal_active_index=formal_active_index,
            floor_ratio=floor_ratio,
            centered_scaled_n=centered_scaled_n,
            formal_width_over_ab_floor=formal_width,
            formal_centered_pass=formal_centered_pass,
            formal_hard_band_pass=formal_hard_band_pass,
            suffix_start=suffix_start,
            suffix_stop=suffix_stop,
            suffix_length=suffix_length,
            prefix_base_q=prefix_base_q,
            suffix_residue=suffix_residue,
            active_root_count=len(root_candidates),
        )

    interval = sorted(
        intervals,
        key=lambda item: interval_rank(
            item,
            prefix_base_q=prefix_base_q,
            suffix_modulus=suffix_modulus,
        ),
    )[0]
    progression = nearest_progression_miss(
        residue=prefix_base_q,
        modulus=suffix_modulus,
        first=interval.first,
        last=interval.last,
    )
    hits, first_hit = residue_hits_interval(
        residue=prefix_base_q,
        modulus=suffix_modulus,
        first=interval.first,
        last=interval.last,
    )
    width = interval.last - interval.first + 1
    singleton_distance = singleton_distance_to_interval(prefix_base_q, first=interval.first, last=interval.last)
    delta = (prefix_base_q - interval.last) % suffix_modulus
    room = suffix_modulus - width
    margin = min(delta, room - delta + 1) if width < suffix_modulus else -1
    margin_over_width = None if width <= 0 or margin < 0 else margin / width
    residue_pass = width < suffix_modulus and 1 <= delta <= room
    delta_over_width_log2 = None if width <= 0 or delta <= 0 else log2(delta / width)
    rho_min = exact_int(ab_floor * denominator, label="rho_min")
    cap_transport = transports[interval.index]
    cap_endpoint_numerator = 3**cap_transport.odd * rho_min + denominator * cap_transport.offset
    cap_endpoint_denominator = denominator * (1 << cap_transport.ell)
    cap_endpoint_floor = cap_endpoint_numerator // cap_endpoint_denominator
    cap_endpoint_floor_delta = interval.last - cap_endpoint_floor
    cap_phase_numerator = (
        denominator * ((1 << cap_transport.ell) * prefix_base_q - cap_transport.offset)
        - 3**cap_transport.odd * rho_min
    )
    cap_phase_numerator_positive = cap_phase_numerator > 0
    cap_contact_height_gap_over_ab_floor = fraction_to_float(
        Fraction(cap_phase_numerator, 3**cap_transport.odd * rho_min)
    )
    cap_singleton_range_pass = (
        0 <= prefix_base_q < suffix_modulus
        and 0 <= interval.first <= interval.last < suffix_modulus
    )
    cap_phase_ceiling = ceil_div(cap_phase_numerator, cap_endpoint_denominator)
    cap_phase_floor_quotient, cap_phase_remainder = divmod(
        cap_phase_numerator,
        cap_endpoint_denominator,
    )
    cap_phase_mod = cap_phase_ceiling % suffix_modulus
    cap_phase_ceiling_matches_gap = (cap_phase_ceiling % suffix_modulus) == delta
    cap_phase_below_modulus = 0 < cap_phase_ceiling < suffix_modulus
    cap_phase_below_room = 1 <= cap_phase_ceiling <= room
    cap_phase_zero_residue = cap_phase_mod == 0
    cap_phase_top_residue = width < suffix_modulus and cap_phase_mod > room
    cap_phase_forbidden_residue = (
        width >= suffix_modulus
        or cap_phase_zero_residue
        or cap_phase_top_residue
    )
    cap_phase_room_slack_bits = (
        None
        if not cap_phase_below_room
        else log2_int_or_zero(room - cap_phase_ceiling)
    )
    cap_phase_p_modulus = cap_endpoint_denominator * suffix_modulus
    cap_phase_p_residue = cap_phase_numerator % cap_phase_p_modulus
    cap_phase_p_upper = room * cap_endpoint_denominator
    cap_phase_p_top_ceiling = (suffix_modulus - 1) * cap_endpoint_denominator
    cap_phase_p_interval_pass = 1 <= cap_phase_p_residue <= cap_phase_p_upper
    cap_phase_p_top_bucket = cap_phase_p_upper < cap_phase_p_residue <= cap_phase_p_top_ceiling
    cap_phase_p_zero_bucket = (
        cap_phase_p_residue == 0
        or cap_phase_p_residue > cap_phase_p_top_ceiling
    )
    cap_phase_p_lower_margin_bits = (
        log2_int_or_zero(cap_phase_p_residue)
        if cap_phase_p_interval_pass
        else None
    )
    cap_phase_p_upper_margin_bits = (
        log2_int_or_zero(cap_phase_p_upper - cap_phase_p_residue)
        if cap_phase_p_interval_pass
        else None
    )
    beta_y_modulus = 1 << (cap_transport.ell + suffix_length)
    beta_y = (
        cap_transport.offset
        + pow(3, cap_transport.odd, beta_y_modulus)
        * pow(denominator, -1, beta_y_modulus)
        * rho_min
    ) % beta_y_modulus
    beta_high_block = beta_y >> cap_transport.ell
    beta_low_block = beta_y - (beta_high_block << cap_transport.ell)
    beta_mod_residue = cap_endpoint_floor % suffix_modulus
    beta_high_block_mismatch = (beta_mod_residue - beta_high_block) % suffix_modulus
    beta_m_mod_d = pow(2, cap_transport.ell + suffix_length, denominator)
    beta_carry_nu = (
        -pow(beta_m_mod_d, -1, denominator)
        * pow(3, cap_transport.odd, denominator)
        * (rho_min % denominator)
    ) % denominator
    beta_carry_delta = (
        denominator * beta_low_block
        - (1 << (cap_transport.ell + suffix_length)) * beta_carry_nu
    ) // (denominator * (1 << cap_transport.ell))
    beta_carry_delta_mod = beta_carry_delta % suffix_modulus
    beta_high_block_formula_pass = beta_high_block_mismatch == 0
    prefix_q_mod_residue = prefix_base_q % suffix_modulus
    prefix_q_residue_matches_gap_beta = (
        (delta + beta_mod_residue) % suffix_modulus
    ) == prefix_q_mod_residue
    return_class, first_event, first_distance, negative_distance = return_gate_label(
        word,
        ab_word=ab_word,
        minimizer=interval.index,
    )
    contact_fields: tuple[int | None, int | None, int | None, float | None, bool | None]
    if contact_scan:
        contact_fields = forced_contact_scan(
            minimizer=interval.index,
            interval=interval,
            affine=affine,
            transports=transports,
            ab_values=ab_values,
            ab_floor=ab_floor,
            denominator=denominator,
            epsilon=epsilon,
        )
    else:
        contact_fields = (None, None, None, None, None)

    return CapResidueScore(
        row=row,
        source=source.source,
        word=word,
        formal_active_index=formal_active_index,
        floor_ratio=floor_ratio,
        centered_scaled_n=centered_scaled_n,
        formal_width_over_ab_floor=formal_width,
        formal_centered_pass=formal_centered_pass,
        formal_hard_band_pass=formal_hard_band_pass,
        suffix_start=suffix_start,
        suffix_stop=suffix_stop,
        suffix_length=suffix_length,
        prefix_base_q=prefix_base_q,
        suffix_residue=suffix_residue,
        active_root_count=len(root_candidates),
        active_interval_index=interval.index,
        active_interval_first=interval.first,
        active_interval_last=interval.last,
        active_interval_width=width,
        active_interval_lower_source=interval.lower_source,
        active_interval_upper_source=interval.upper_source,
        active_interval_hits=hits,
        active_interval_first_hit=first_hit,
        nearest_progression_value=progression.value,
        nearest_progression_side=progression.side,
        nearest_progression_distance=progression.distance,
        nearest_progression_distance_bits=log2_int_or_zero(progression.distance),
        singleton_distance=singleton_distance,
        singleton_distance_bits=log2_int_or_zero(singleton_distance),
        cap_residue_gap=delta,
        cap_residue_room=room,
        cap_residue_margin=margin,
        cap_residue_margin_over_width=margin_over_width,
        cap_residue_pass=residue_pass,
        prefix_q_above_beta=prefix_base_q > interval.last,
        delta_over_width_log2=delta_over_width_log2,
        cap_endpoint_numerator=cap_endpoint_numerator,
        cap_endpoint_denominator=cap_endpoint_denominator,
        cap_endpoint_floor=cap_endpoint_floor,
        cap_endpoint_floor_delta=cap_endpoint_floor_delta,
        cap_phase_numerator=cap_phase_numerator,
        cap_phase_numerator_positive=cap_phase_numerator_positive,
        cap_contact_height_gap_over_ab_floor=cap_contact_height_gap_over_ab_floor,
        cap_singleton_range_pass=cap_singleton_range_pass,
        cap_phase_ceiling=cap_phase_ceiling,
        cap_phase_ceiling_matches_gap=cap_phase_ceiling_matches_gap,
        cap_phase_floor_quotient=cap_phase_floor_quotient,
        cap_phase_remainder=cap_phase_remainder,
        cap_phase_remainder_nonzero=cap_phase_remainder != 0,
        cap_phase_below_modulus=cap_phase_below_modulus,
        cap_phase_below_room=cap_phase_below_room,
        cap_phase_zero_residue=cap_phase_zero_residue,
        cap_phase_top_residue=cap_phase_top_residue,
        cap_phase_forbidden_residue=cap_phase_forbidden_residue,
        cap_phase_room_slack_bits=cap_phase_room_slack_bits,
        cap_phase_p_residue=cap_phase_p_residue,
        cap_phase_p_interval_pass=cap_phase_p_interval_pass,
        cap_phase_p_top_bucket=cap_phase_p_top_bucket,
        cap_phase_p_zero_bucket=cap_phase_p_zero_bucket,
        cap_phase_p_lower_margin_bits=cap_phase_p_lower_margin_bits,
        cap_phase_p_upper_margin_bits=cap_phase_p_upper_margin_bits,
        beta_high_block=beta_high_block,
        beta_mod_residue=beta_mod_residue,
        beta_high_block_mismatch=beta_high_block_mismatch,
        beta_carry_nu=beta_carry_nu,
        beta_carry_delta=beta_carry_delta,
        beta_carry_delta_mod=beta_carry_delta_mod,
        beta_high_block_formula_pass=beta_high_block_formula_pass,
        prefix_q_mod_residue=prefix_q_mod_residue,
        prefix_q_residue_matches_gap_beta=prefix_q_residue_matches_gap_beta,
        return_class=return_class,
        first_mismatch_event=first_event,
        first_mismatch_distance=first_distance,
        first_negative_distance=negative_distance,
        cell_forced_contact_count=contact_fields[0],
        cell_forced_new_fiber_count=contact_fields[1],
        best_forced_new_fiber_index=contact_fields[2],
        best_forced_new_fiber_separation=contact_fields[3],
        best_forced_new_fiber_same_fiber=contact_fields[4],
    )


def swap_bits(word: tuple[int, ...], first: int, second: int) -> tuple[int, ...]:
    """Return ``word`` after swapping two unequal bits."""
    bits = list(word)
    bits[first], bits[second] = bits[second], bits[first]
    return tuple(bits)


def biased_index_pool(
    indices: tuple[int, ...],
    *,
    anchors: tuple[int, ...],
    radius: int,
    length: int,
) -> tuple[int, ...]:
    """Return indices inside a cyclic radius of an anchor, falling back to all."""
    if radius <= 0 or not anchors:
        return indices
    selected = []
    for index in indices:
        if any(min((index - anchor) % length, (anchor - index) % length) <= radius for anchor in anchors):
            selected.append(index)
    return tuple(selected) or indices


def mutate_word(
    word: tuple[int, ...],
    *,
    depth: int,
    rng: random.Random,
    anchors: tuple[int, ...],
    radius: int,
) -> tuple[int, ...]:
    """Return a fixed-row mutation using biased one-zero swaps."""
    candidate = word
    for _ in range(depth):
        ones = tuple(index for index, bit in enumerate(candidate) if bit)
        zeros = tuple(index for index, bit in enumerate(candidate) if not bit)
        one_pool = biased_index_pool(ones, anchors=anchors, radius=radius, length=len(candidate))
        zero_pool = biased_index_pool(zeros, anchors=anchors, radius=radius, length=len(candidate))
        candidate = swap_bits(candidate, rng.choice(one_pool), rng.choice(zero_pool))
    return candidate


def initial_sources(  # noqa: PLR0913
    *,
    ab_word: tuple[int, ...],
    rng: random.Random,
    h2_samples: int,
    random_samples: int,
    random_depth: int,
    anchors: tuple[int, ...],
    radius: int,
    rotation_stride: int,
) -> tuple[WordSource, ...]:
    """Return initial AB-local sources without full H2 enumeration."""
    sources = [WordSource(source="ab", word=ab_word)]
    for sample in range(h2_samples):
        word = mutate_word(ab_word, depth=1, rng=rng, anchors=anchors, radius=radius)
        sources.append(WordSource(source=f"h2sample:{sample}", word=word))
    for sample in range(random_samples):
        word = mutate_word(ab_word, depth=random_depth, rng=rng, anchors=anchors, radius=radius)
        sources.append(WordSource(source=f"random{random_depth}:{sample}", word=word))
    if rotation_stride <= 0:
        return tuple(sources)
    variants = []
    for source in sources:
        variants.append(source)
        for root in range(rotation_stride, len(source.word), rotation_stride):
            variants.append(WordSource(source=f"{source.source}:rot{root}", word=rotate_word(source.word, root)))
    return tuple(variants)


def score_sort_key(record: CapResidueScore) -> tuple[int, int, int, int, float, float, float]:
    """Return danger ordering for cap-residue frontier records."""
    delta_score = record.delta_over_width_log2 if record.delta_over_width_log2 is not None else float("inf")
    gap_bits = (
        log2_int_or_zero(record.cap_residue_gap)
        if record.cap_residue_gap is not None
        else float("inf")
    )
    return (
        int(record.active_interval_hits == 0),
        int(not record.formal_hard_band_pass),
        int(not record.formal_centered_pass),
        int(not record.cap_endpoint_source),
        delta_score,
        gap_bits,
        record.centered_scaled_n,
    )


def beam_sort_key(record: CapResidueScore) -> tuple[int, int, int, int, float, float, float]:
    """Return beam ordering for subsequent mutations."""
    delta_score = record.delta_over_width_log2 if record.delta_over_width_log2 is not None else float("inf")
    return (
        int(not record.formal_hard_band_pass),
        int(not record.formal_centered_pass),
        int(not record.has_active_interval),
        int(not record.cap_endpoint_source),
        delta_score,
        record.centered_scaled_n,
        abs(record.formal_width_over_ab_floor),
    )


def trim_frontier(records: list[CapResidueScore], *, limit: int) -> list[CapResidueScore]:
    """Return bounded unique frontier."""
    ordered = sorted(records, key=score_sort_key)
    seen: set[tuple[int, ...]] = set()
    trimmed = []
    for record in ordered:
        if record.word in seen:
            continue
        seen.add(record.word)
        trimmed.append(record)
        if len(trimmed) >= limit:
            break
    return trimmed


def scan_row(  # noqa: C901, PLR0913
    row: tuple[int, int],
    *,
    cap_bits: int,
    deficit_cap: int,
    active_roots: int,
    h2_samples: int,
    random_samples: int,
    random_depth: int,
    beam_size: int,
    beam_iterations: int,
    mutations_per_seed: int,
    mutation_depth: int,
    local_radius: int,
    rotation_stride: int,
    random_seed: int,
    floor_gate: float,
    centered_scaled_gate: float,
    hard_band_width_factor: float,
    exact_centered_slack: float,
    contact_scan: bool,
    progress_every: int,
    frontier_size: int,
) -> tuple[ProbeSummary, tuple[CapResidueScore, ...]]:
    """Run one adversarial beam scan for a row."""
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
    anchors = tuple(sorted(set((*ab_profile.active_wells, cap_bits, length - deficit_cap))))
    rng = random.Random(random_seed)
    started = time.monotonic()
    generated = 0
    scored = 0
    seen: set[tuple[int, ...]] = set()
    all_kept: list[CapResidueScore] = []
    current_beam: list[CapResidueScore] = []
    counters: Counter[str] = Counter()

    def emit_progress() -> None:
        elapsed = max(time.monotonic() - started, 1e-9)
        best = min(
            (
                record.delta_over_width_log2
                for record in all_kept
                if record.delta_over_width_log2 is not None
            ),
            default=float("inf"),
        )
        print(
            f"[progress row=({length},{odd_steps})] generated={generated} unique={len(seen)} "
            f"scored={scored} hard={counters['hard']} active={counters['active']} "
            f"hits={counters['hits']} cap={counters['cap']} best_log2_deltaW={fmt(best)} "
            f"rate={scored / elapsed:.2f}/s",
            file=sys.stderr,
            flush=True,
        )

    def maybe_score(source: WordSource) -> CapResidueScore | None:
        nonlocal generated, scored, all_kept
        generated += 1
        if source.word in seen:
            return None
        seen.add(source.word)
        record = score_word(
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
            active_roots=active_roots,
            exact_centered_slack=exact_centered_slack,
            contact_scan=contact_scan,
        )
        scored += 1
        counters["centered"] += int(record.formal_centered_pass)
        counters["hard"] += int(record.formal_hard_band_pass)
        counters["active"] += int(record.has_active_interval)
        counters["hits"] += record.active_interval_hits
        counters["cap"] += int(record.cap_endpoint_source)
        counters["residue_pass"] += int(record.cap_residue_pass is True)
        counters["residue_fail"] += int(record.cap_residue_pass is False)
        all_kept.append(record)
        all_kept = trim_frontier(all_kept, limit=frontier_size)
        if progress_every and scored % progress_every == 0:
            emit_progress()
        return record

    initial = []
    for source in initial_sources(
        ab_word=ab_word,
        rng=rng,
        h2_samples=h2_samples,
        random_samples=random_samples,
        random_depth=random_depth,
        anchors=anchors,
        radius=local_radius,
        rotation_stride=rotation_stride,
    ):
        if record := maybe_score(source):
            initial.append(record)
    current_beam = sorted(initial, key=beam_sort_key)[:beam_size]

    for iteration in range(beam_iterations):
        candidates = []
        for seed_rank, seed in enumerate(current_beam):
            for sample in range(mutations_per_seed):
                word = mutate_word(
                    seed.word,
                    depth=mutation_depth,
                    rng=rng,
                    anchors=anchors,
                    radius=local_radius,
                )
                source = WordSource(source=f"beam{iteration}:seed{seed_rank}:sample{sample}", word=word)
                if record := maybe_score(source):
                    candidates.append(record)
        current_beam = sorted((*current_beam, *candidates), key=beam_sort_key)[:beam_size]

    elapsed = time.monotonic() - started
    frontier = tuple(trim_frontier(all_kept, limit=frontier_size))
    summary = ProbeSummary(
        row=row,
        generated=generated,
        unique=len(seen),
        scored=scored,
        formal_centered=counters["centered"],
        formal_hard=counters["hard"],
        active_intervals=counters["active"],
        active_hits=counters["hits"],
        cap_sources=counters["cap"],
        cap_residue_pass=counters["residue_pass"],
        cap_residue_fail=counters["residue_fail"],
        best_delta_over_width_log2=min(
            (record.delta_over_width_log2 for record in frontier if record.delta_over_width_log2 is not None),
            default=None,
        ),
        best_gap_bits=min(
            (
                log2_int_or_zero(record.cap_residue_gap)
                for record in frontier
                if record.cap_residue_gap is not None
            ),
            default=None,
        ),
        elapsed_seconds=elapsed,
    )
    return summary, frontier


def write_records_csv(path: Path, records: tuple[CapResidueScore, ...]) -> None:
    """Write frontier records to CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "length",
        "odd_steps",
        "source",
        "word_int",
        "formal_active_index",
        "floor_ratio",
        "centered_scaled_n",
        "formal_width_over_ab_floor",
        "formal_centered_pass",
        "formal_hard_band_pass",
        "suffix_start",
        "suffix_stop",
        "suffix_length",
        "prefix_base_q",
        "suffix_residue",
        "active_root_count",
        "active_interval_index",
        "active_interval_first",
        "active_interval_last",
        "active_interval_width",
        "active_interval_lower_source",
        "active_interval_upper_source",
        "active_interval_hits",
        "active_interval_first_hit",
        "nearest_progression_value",
        "nearest_progression_side",
        "nearest_progression_distance",
        "nearest_progression_distance_bits",
        "singleton_distance",
        "singleton_distance_bits",
        "cap_residue_gap",
        "cap_residue_room",
        "cap_residue_margin",
        "cap_residue_margin_over_width",
        "cap_residue_pass",
        "prefix_q_above_beta",
        "delta_over_width_log2",
        "cap_endpoint_numerator",
        "cap_endpoint_denominator",
        "cap_endpoint_floor",
        "cap_endpoint_floor_delta",
        "cap_phase_numerator",
        "cap_phase_numerator_positive",
        "cap_contact_height_gap_over_ab_floor",
        "cap_singleton_range_pass",
        "cap_phase_ceiling",
        "cap_phase_ceiling_matches_gap",
        "cap_phase_floor_quotient",
        "cap_phase_remainder",
        "cap_phase_remainder_nonzero",
        "cap_phase_below_modulus",
        "cap_phase_below_room",
        "cap_phase_zero_residue",
        "cap_phase_top_residue",
        "cap_phase_forbidden_residue",
        "cap_phase_room_slack_bits",
        "cap_phase_p_residue",
        "cap_phase_p_interval_pass",
        "cap_phase_p_top_bucket",
        "cap_phase_p_zero_bucket",
        "cap_phase_p_lower_margin_bits",
        "cap_phase_p_upper_margin_bits",
        "beta_high_block",
        "beta_mod_residue",
        "beta_high_block_mismatch",
        "beta_carry_nu",
        "beta_carry_delta",
        "beta_carry_delta_mod",
        "beta_high_block_formula_pass",
        "prefix_q_mod_residue",
        "prefix_q_residue_matches_gap_beta",
        "return_class",
        "first_mismatch_event",
        "first_mismatch_distance",
        "first_negative_distance",
        "cell_forced_contact_count",
        "cell_forced_new_fiber_count",
        "best_forced_new_fiber_index",
        "best_forced_new_fiber_separation",
        "best_forced_new_fiber_same_fiber",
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
                    f"{record.formal_width_over_ab_floor:.17g}",
                    int(record.formal_centered_pass),
                    int(record.formal_hard_band_pass),
                    record.suffix_start,
                    record.suffix_stop,
                    record.suffix_length,
                    record.prefix_base_q,
                    record.suffix_residue,
                    record.active_root_count,
                    "" if record.active_interval_index is None else record.active_interval_index,
                    "" if record.active_interval_first is None else record.active_interval_first,
                    "" if record.active_interval_last is None else record.active_interval_last,
                    "" if record.active_interval_width is None else record.active_interval_width,
                    "" if record.active_interval_lower_source is None else record.active_interval_lower_source,
                    "" if record.active_interval_upper_source is None else record.active_interval_upper_source,
                    record.active_interval_hits,
                    "" if record.active_interval_first_hit is None else record.active_interval_first_hit,
                    "" if record.nearest_progression_value is None else record.nearest_progression_value,
                    "" if record.nearest_progression_side is None else record.nearest_progression_side,
                    "" if record.nearest_progression_distance is None else record.nearest_progression_distance,
                    ""
                    if record.nearest_progression_distance_bits is None
                    else f"{record.nearest_progression_distance_bits:.17g}",
                    "" if record.singleton_distance is None else record.singleton_distance,
                    "" if record.singleton_distance_bits is None else f"{record.singleton_distance_bits:.17g}",
                    "" if record.cap_residue_gap is None else record.cap_residue_gap,
                    "" if record.cap_residue_room is None else record.cap_residue_room,
                    "" if record.cap_residue_margin is None else record.cap_residue_margin,
                    ""
                    if record.cap_residue_margin_over_width is None
                    else f"{record.cap_residue_margin_over_width:.17g}",
                    "" if record.cap_residue_pass is None else int(record.cap_residue_pass),
                    "" if record.prefix_q_above_beta is None else int(record.prefix_q_above_beta),
                    "" if record.delta_over_width_log2 is None else f"{record.delta_over_width_log2:.17g}",
                    "" if record.cap_endpoint_numerator is None else record.cap_endpoint_numerator,
                    "" if record.cap_endpoint_denominator is None else record.cap_endpoint_denominator,
                    "" if record.cap_endpoint_floor is None else record.cap_endpoint_floor,
                    "" if record.cap_endpoint_floor_delta is None else record.cap_endpoint_floor_delta,
                    "" if record.cap_phase_numerator is None else record.cap_phase_numerator,
                    ""
                    if record.cap_phase_numerator_positive is None
                    else int(record.cap_phase_numerator_positive),
                    ""
                    if record.cap_contact_height_gap_over_ab_floor is None
                    else f"{record.cap_contact_height_gap_over_ab_floor:.17g}",
                    ""
                    if record.cap_singleton_range_pass is None
                    else int(record.cap_singleton_range_pass),
                    "" if record.cap_phase_ceiling is None else record.cap_phase_ceiling,
                    ""
                    if record.cap_phase_ceiling_matches_gap is None
                    else int(record.cap_phase_ceiling_matches_gap),
                    "" if record.cap_phase_floor_quotient is None else record.cap_phase_floor_quotient,
                    "" if record.cap_phase_remainder is None else record.cap_phase_remainder,
                    ""
                    if record.cap_phase_remainder_nonzero is None
                    else int(record.cap_phase_remainder_nonzero),
                    "" if record.cap_phase_below_modulus is None else int(record.cap_phase_below_modulus),
                    "" if record.cap_phase_below_room is None else int(record.cap_phase_below_room),
                    "" if record.cap_phase_zero_residue is None else int(record.cap_phase_zero_residue),
                    "" if record.cap_phase_top_residue is None else int(record.cap_phase_top_residue),
                    ""
                    if record.cap_phase_forbidden_residue is None
                    else int(record.cap_phase_forbidden_residue),
                    ""
                    if record.cap_phase_room_slack_bits is None
                    else f"{record.cap_phase_room_slack_bits:.17g}",
                    "" if record.cap_phase_p_residue is None else record.cap_phase_p_residue,
                    ""
                    if record.cap_phase_p_interval_pass is None
                    else int(record.cap_phase_p_interval_pass),
                    "" if record.cap_phase_p_top_bucket is None else int(record.cap_phase_p_top_bucket),
                    "" if record.cap_phase_p_zero_bucket is None else int(record.cap_phase_p_zero_bucket),
                    ""
                    if record.cap_phase_p_lower_margin_bits is None
                    else f"{record.cap_phase_p_lower_margin_bits:.17g}",
                    ""
                    if record.cap_phase_p_upper_margin_bits is None
                    else f"{record.cap_phase_p_upper_margin_bits:.17g}",
                    "" if record.beta_high_block is None else record.beta_high_block,
                    "" if record.beta_mod_residue is None else record.beta_mod_residue,
                    "" if record.beta_high_block_mismatch is None else record.beta_high_block_mismatch,
                    "" if record.beta_carry_nu is None else record.beta_carry_nu,
                    "" if record.beta_carry_delta is None else record.beta_carry_delta,
                    "" if record.beta_carry_delta_mod is None else record.beta_carry_delta_mod,
                    ""
                    if record.beta_high_block_formula_pass is None
                    else int(record.beta_high_block_formula_pass),
                    "" if record.prefix_q_mod_residue is None else record.prefix_q_mod_residue,
                    ""
                    if record.prefix_q_residue_matches_gap_beta is None
                    else int(record.prefix_q_residue_matches_gap_beta),
                    "" if record.return_class is None else record.return_class,
                    "" if record.first_mismatch_event is None else record.first_mismatch_event,
                    "" if record.first_mismatch_distance is None else record.first_mismatch_distance,
                    "" if record.first_negative_distance is None else record.first_negative_distance,
                    "" if record.cell_forced_contact_count is None else record.cell_forced_contact_count,
                    "" if record.cell_forced_new_fiber_count is None else record.cell_forced_new_fiber_count,
                    "" if record.best_forced_new_fiber_index is None else record.best_forced_new_fiber_index,
                    ""
                    if record.best_forced_new_fiber_separation is None
                    else f"{record.best_forced_new_fiber_separation:.17g}",
                    ""
                    if record.best_forced_new_fiber_same_fiber is None
                    else int(record.best_forced_new_fiber_same_fiber),
                    word_to_text(record.word),
                )
            )


def print_report(
    summaries: tuple[ProbeSummary, ...],
    records: tuple[CapResidueScore, ...],
    *,
    top: int,
    records_csv: Path | None,
) -> None:
    """Print a Markdown report."""
    print("# L5 Adversarial Cap-Residue Probe")
    print()
    print(
        "| row | generated | unique | scored | centered | hard | active | hits | cap source | "
        "res pass | res fail | best log2(delta/W) | best gap bits | seconds |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for summary in summaries:
        print(
            f"| ({summary.row[0]},{summary.row[1]}) | {summary.generated} | {summary.unique} | "
            f"{summary.scored} | {summary.formal_centered} | {summary.formal_hard} | "
            f"{summary.active_intervals} | {summary.active_hits} | {summary.cap_sources} | "
            f"{summary.cap_residue_pass} | {summary.cap_residue_fail} | "
            f"{fmt_optional(summary.best_delta_over_width_log2)} | "
            f"{fmt_optional(summary.best_gap_bits)} | {summary.elapsed_seconds:.2f} |"
        )

    if records:
        print()
        print("## Frontier")
        print()
        print(
            "| rank | row | source | hard | cap | hits | I | side | width | gap bits | "
            "log2(delta/W) | floor d | ceil ok | bad | <M | P-cert | slack bits | "
            "floor | nG | contact | new fiber | best S | word |"
        )
        print(
            "|---:|---:|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---|"
        )
        for rank, record in enumerate(sorted(records, key=score_sort_key)[:top], start=1):
            gap_bits = None if record.cap_residue_gap is None else log2_int_or_zero(record.cap_residue_gap)
            ceil_ok = (
                ""
                if record.cap_phase_ceiling_matches_gap is None
                else int(record.cap_phase_ceiling_matches_gap)
            )
            print(
                f"| {rank} | ({record.row[0]},{record.row[1]}) | `{record.source}` | "
                f"{int(record.formal_hard_band_pass)} | {int(record.cap_endpoint_source)} | "
                f"{record.active_interval_hits} | "
                f"{'' if record.active_interval_index is None else record.active_interval_index} | "
                f"{'' if record.nearest_progression_side is None else record.nearest_progression_side} | "
                f"{'' if record.active_interval_width is None else record.active_interval_width} | "
                f"{fmt_optional(gap_bits)} | {fmt_optional(record.delta_over_width_log2)} | "
                f"{'' if record.cap_endpoint_floor_delta is None else record.cap_endpoint_floor_delta} | "
                f"{ceil_ok} | "
                f"{'' if record.cap_phase_forbidden_residue is None else int(record.cap_phase_forbidden_residue)} | "
                f"{'' if record.cap_phase_below_modulus is None else int(record.cap_phase_below_modulus)} | "
                f"{'' if record.cap_phase_p_interval_pass is None else int(record.cap_phase_p_interval_pass)} | "
                f"{fmt_optional(record.cap_phase_room_slack_bits)} | "
                f"{fmt(record.floor_ratio)} | {fmt(record.centered_scaled_n)} | "
                f"`{'' if record.return_class is None else record.return_class}` | "
                f"{'' if record.cell_forced_new_fiber_count is None else record.cell_forced_new_fiber_count} | "
                f"{fmt_optional(record.best_forced_new_fiber_separation)} | "
                f"`{short_word(record.word)}` |"
            )

        active = [record for record in records if record.has_active_interval]
        print()
        print("## Frontier Profiles")
        print()
        endpoint_counts = Counter(r.active_interval_upper_source or "-" for r in active)
        return_counts = Counter(r.return_class or "-" for r in active)
        endpoint_summary = ", ".join(f"`{key}`={value}" for key, value in endpoint_counts.most_common()) or "-"
        return_summary = ", ".join(f"`{key}`={value}" for key, value in return_counts.most_common()) or "-"
        print(f"- endpoint sources: {endpoint_summary}")
        print(f"- return labels: {return_summary}")
        print(
            "- log2(delta/W) profile: "
            f"{finite_profile([r.delta_over_width_log2 for r in active if r.delta_over_width_log2 is not None])}"
        )
        forbidden = sum(int(r.cap_phase_forbidden_residue is True) for r in active)
        below_modulus = sum(int(r.cap_phase_below_modulus is True) for r in active)
        zero_residue = sum(int(r.cap_phase_zero_residue is True) for r in active)
        top_residue = sum(int(r.cap_phase_top_residue is True) for r in active)
        print(
            "- cap phase residues: "
            f"forbidden={forbidden}/{len(active)}, zero={zero_residue}, "
            f"top={top_residue}, x<M={below_modulus}/{len(active)}"
        )
        sign_pass = sum(int(r.cap_phase_numerator_positive is True) for r in active)
        singleton_range = sum(int(r.cap_singleton_range_pass is True) for r in active)
        height_gaps = [
            r.cap_contact_height_gap_over_ab_floor
            for r in active
            if r.cap_contact_height_gap_over_ab_floor is not None
        ]
        print(
            "- range/sign audit: "
            f"P>0={sign_pass}/{len(active)}, singleton_range={singleton_range}/{len(active)}, "
            f"height_gap={finite_profile(height_gaps)}"
        )
        p_cert = sum(int(r.cap_phase_p_interval_pass is True) for r in active)
        p_zero = sum(int(r.cap_phase_p_zero_bucket is True) for r in active)
        p_top = sum(int(r.cap_phase_p_top_bucket is True) for r in active)
        print(
            "- P-side interval certificates: "
            f"pass={p_cert}/{len(active)}, zero_bucket={p_zero}, top_bucket={p_top}"
        )
        beta_pass = sum(int(r.beta_high_block_formula_pass is True) for r in active)
        beta_mismatch = sum(
            int(
                r.beta_high_block_mismatch is not None
                and r.beta_high_block_mismatch != 0
            )
            for r in active
        )
        print(
            "- beta high-block formula: "
            f"pass={beta_pass}/{len(active)}, mismatch={beta_mismatch}"
        )
        q_residue_counts = Counter(
            r.prefix_q_mod_residue
            for r in active
            if r.prefix_q_mod_residue is not None
        )
        q_match = sum(int(r.prefix_q_residue_matches_gap_beta is True) for r in active)
        if q_residue_counts:
            q_summary = ", ".join(
                f"`{key}`={value}" for key, value in q_residue_counts.most_common(5)
            )
            print(
                "- prefix-q residues: "
                f"{q_summary}; gap+beta matches={q_match}/{len(active)}"
            )
        slack_bits = [
            r.cap_phase_room_slack_bits
            for r in active
            if r.cap_phase_room_slack_bits is not None
        ]
        if slack_bits:
            print(f"- cap phase room slack bits profile: {finite_profile(slack_bits)}")
        separations = [
            r.best_forced_new_fiber_separation
            for r in active
            if r.best_forced_new_fiber_separation is not None
        ]
        if separations:
            print(f"- best forced new-fiber separation profile: {finite_profile(separations)}")

    if records_csv is not None:
        print()
        print(f"records csv: `{records_csv}`")


def main() -> None:  # noqa: C901
    """Run adversarial cap-residue search."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", action="append", type=parse_row)
    parser.add_argument("--cap-bits", type=int, default=24)
    parser.add_argument("--deficit-cap", type=int, default=8)
    parser.add_argument("--active-roots", type=int, default=3)
    parser.add_argument("--h2-samples", type=int, default=256)
    parser.add_argument("--random-samples", type=int, default=256)
    parser.add_argument("--random-depth", type=int, default=2)
    parser.add_argument("--beam-size", type=int, default=32)
    parser.add_argument("--beam-iterations", type=int, default=2)
    parser.add_argument("--mutations-per-seed", type=int, default=8)
    parser.add_argument("--mutation-depth", type=int, default=1)
    parser.add_argument("--local-radius", type=int, default=128)
    parser.add_argument("--rotation-stride", type=int, default=0)
    parser.add_argument("--random-seed", type=int, default=20260620)
    parser.add_argument("--floor-gate", type=float, default=0.15)
    parser.add_argument("--centered-scaled-gate", type=float, default=10.0)
    parser.add_argument("--hard-band-width-factor", type=float, default=3.0)
    parser.add_argument(
        "--exact-centered-slack",
        type=float,
        default=20.0,
        help="Only build exact active cells when nG is within this multiple of the centered gate.",
    )
    parser.add_argument("--no-contact-scan", action="store_true")
    parser.add_argument("--progress-every", type=int, default=25)
    parser.add_argument("--frontier-size", type=int, default=64)
    parser.add_argument("--top", type=int, default=16)
    parser.add_argument("--records-csv", type=Path)
    args = parser.parse_args()

    if args.cap_bits <= 0:
        raise SystemExit("--cap-bits must be positive")
    if args.deficit_cap < 0:
        raise SystemExit("--deficit-cap must be nonnegative")
    if args.active_roots <= 0:
        raise SystemExit("--active-roots must be positive")
    if args.h2_samples < 0 or args.random_samples < 0:
        raise SystemExit("sample counts must be nonnegative")
    if args.random_depth < 0 or args.mutation_depth < 0:
        raise SystemExit("mutation depths must be nonnegative")
    if args.beam_size <= 0 or args.frontier_size <= 0 or args.top <= 0:
        raise SystemExit("beam/frontier/top sizes must be positive")
    if args.beam_iterations < 0 or args.mutations_per_seed < 0:
        raise SystemExit("beam iteration settings must be nonnegative")
    if args.local_radius < 0 or args.rotation_stride < 0:
        raise SystemExit("radius and rotation stride must be nonnegative")
    if args.centered_scaled_gate <= 0 or args.hard_band_width_factor <= 0:
        raise SystemExit("gate constants must be positive")
    if args.exact_centered_slack <= 0:
        raise SystemExit("--exact-centered-slack must be positive")
    rows = tuple(args.row or [(1024, 646)])

    summaries = []
    records = []
    for row in rows:
        summary, row_records = scan_row(
            row,
            cap_bits=args.cap_bits,
            deficit_cap=args.deficit_cap,
            active_roots=args.active_roots,
            h2_samples=args.h2_samples,
            random_samples=args.random_samples,
            random_depth=args.random_depth,
            beam_size=args.beam_size,
            beam_iterations=args.beam_iterations,
            mutations_per_seed=args.mutations_per_seed,
            mutation_depth=args.mutation_depth,
            local_radius=args.local_radius,
            rotation_stride=args.rotation_stride,
            random_seed=args.random_seed,
            floor_gate=args.floor_gate,
            centered_scaled_gate=args.centered_scaled_gate,
            hard_band_width_factor=args.hard_band_width_factor,
            exact_centered_slack=args.exact_centered_slack,
            contact_scan=not args.no_contact_scan,
            progress_every=args.progress_every,
            frontier_size=args.frontier_size,
        )
        summaries.append(summary)
        records.extend(row_records)
    record_tuple = tuple(trim_frontier(records, limit=args.frontier_size))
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
