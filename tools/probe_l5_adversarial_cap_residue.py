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
from functools import cache
from math import isfinite, log2
from pathlib import Path
from statistics import median

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile
from collatz.cycles import cycle_denominator, parity_vector_to_int, rho_vector, uniform_ab_parity_vector
from tools.probe_integer_itinerary_diagnostics import quotient_values
from tools.probe_integer_itinerary_shadow_phase import suffix_multiplier_prefixes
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
    transported_values_at_entrance,
)
from tools.probe_step4_low_residual_shield import adjacent_certificate_for_endpoint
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
class FiniteBadBranchAudit:
    """Finite integer-height branch for ``q_p(Q_b) <= rho_min / D``."""

    contact_height_numerator: int
    contact_height_denominator: int
    contact_height_divisible: bool
    contact_height: int | None
    contact_height_gap_numerator: int | None
    contact_height_gap_positive: bool | None
    bad_t_modulus: int
    bad_t_residue: int
    bad_t_window_min: int
    bad_t_window_max: int
    bad_t_min: int
    bad_t_max: int
    bad_t_count: int
    bad_t_largest: int | None
    contact_above_bad_t_max: bool | None
    contact_bad_t_gap: int | None
    contact_bad_residue_match: bool | None
    contact_bad_rank: int | None
    contact_bad_rank_above_count: bool | None


@dataclass(frozen=True)
class HarmfulMiddleAudit:
    """Exact harmful middle set ``[alpha, beta]`` intersected with transport."""

    q_modulus: int
    q_residue: int
    q_count: int
    q_first: int | None
    q_last: int | None
    t_modulus: int
    t_residue: int
    t_min: int
    t_max: int
    t_count: int
    t_first: int | None
    t_last: int | None
    counts_match: bool
    prefix_in_harmful_middle: bool
    uncertified_bad_h_count: int


@dataclass(frozen=True)
class UpperEndpointAudit:
    """One upper endpoint in a selected active-cell inequality system."""

    source: str
    numerator: int
    denominator: int
    floor: int
    floor_residual: int
    floor_safe: bool
    cap_comparison_numerator: int
    cap_comparison_sign: int
    selected_upper_source: bool
    true_min_source: bool


@dataclass(frozen=True)
class ConstraintMarginAudit:
    """One active-cell inequality evaluated at the cap floor."""

    source: str
    family: str
    slope_numerator: int
    slope_denominator: int
    intercept_numerator: int
    intercept_denominator: int
    slope_sign: int
    bound_type: str
    margin_numerator: int
    margin_denominator: int
    margin_nonnegative: bool
    endpoint_numerator: int | None
    endpoint_denominator: int | None
    endpoint_floor: int | None
    endpoint_floor_residual: int | None


@dataclass(frozen=True)
class L5BGateCertificate:
    """Exact local L5B upper-gate certificate over the selected suffix window."""

    certified: bool
    missing: str
    branch: str | None
    j_start: int
    j_stop: int
    j_len: int
    i_star: int | None
    r_i: Fraction | None
    s_m: Fraction | None
    gamma: Fraction | None
    sigma: Fraction | None
    lower_pullback: Fraction | None
    upper_pullback: Fraction | None
    lower_endpoint_margin: Fraction | None
    upper_endpoint_margin: Fraction | None
    lower_cleared_margin: Fraction | None
    upper_cleared_margin: Fraction | None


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
    prefix_q_minus_alpha: int | None = None
    prefix_q_minus_beta: int | None = None
    prefix_q_below_alpha: bool | None = None
    prefix_q_above_beta: bool | None = None
    prefix_q_outside_interval: bool | None = None
    delta_over_width_log2: float | None = None
    cap_endpoint_numerator: int | None = None
    cap_endpoint_denominator: int | None = None
    cap_endpoint_floor: int | None = None
    cap_endpoint_floor_delta: int | None = None
    cap_phase_numerator: int | None = None
    cap_phase_numerator_positive: bool | None = None
    cap_contact_height_gap_over_ab_floor: float | None = None
    cap_singleton_range_pass: bool | None = None
    cap_contact_height_numerator: int | None = None
    cap_contact_height_denominator: int | None = None
    cap_contact_height_divisible: bool | None = None
    cap_contact_height: int | None = None
    cap_contact_height_gap_numerator: int | None = None
    cap_contact_height_gap_positive: bool | None = None
    cap_bad_t_modulus: int | None = None
    cap_bad_t_residue: int | None = None
    cap_bad_t_window_min: int | None = None
    cap_bad_t_window_max: int | None = None
    cap_bad_t_min: int | None = None
    cap_bad_t_max: int | None = None
    cap_bad_t_count: int | None = None
    cap_bad_t_largest: int | None = None
    cap_contact_above_bad_t_max: bool | None = None
    cap_contact_bad_t_gap: int | None = None
    cap_contact_bad_residue_match: bool | None = None
    cap_contact_bad_rank: int | None = None
    cap_contact_bad_rank_above_count: bool | None = None
    cap_harmful_q_modulus: int | None = None
    cap_harmful_q_residue: int | None = None
    cap_harmful_q_count: int | None = None
    cap_harmful_q_first: int | None = None
    cap_harmful_q_last: int | None = None
    cap_harmful_t_modulus: int | None = None
    cap_harmful_t_residue: int | None = None
    cap_harmful_t_min: int | None = None
    cap_harmful_t_max: int | None = None
    cap_harmful_t_count: int | None = None
    cap_harmful_t_first: int | None = None
    cap_harmful_t_last: int | None = None
    cap_harmful_counts_match: bool | None = None
    prefix_q_in_harmful_middle: bool | None = None
    uncertified_bad_h_count: int | None = None
    harmful_middle_status: str | None = None
    harmful_middle_route: str | None = None
    harmful_middle_route_basis: str | None = None
    harmful_l5b_upper_gate_candidate: bool | None = None
    harmful_centered_damage_candidate: bool | None = None
    harmful_finite_exception_candidate: bool | None = None
    harmful_endpoint_tie_hazard: bool | None = None
    upper_endpoint_has_noncap_tie: bool | None = None
    upper_endpoint_tie_floor_certified: bool | None = None
    upper_endpoint_tie_policy: str | None = None
    upper_endpoint_true_min_source: str | None = None
    upper_endpoint_true_min_floor: int | None = None
    upper_endpoint_min_floor_residual: int | None = None
    upper_endpoint_floor_safe_all: bool | None = None
    alpha_le_cap_floor: bool | None = None
    cap_endpoint_remainder: int | None = None
    upper_endpoint_audits: tuple[UpperEndpointAudit, ...] = ()
    constraint_margin_audits: tuple[ConstraintMarginAudit, ...] = ()
    selector_scope_status: str | None = None
    selector_theorem_scope_candidate: bool | None = None
    selector_hit: bool | None = None
    selector_strict_route: str | None = None
    selector_certificate_status: str | None = None
    selector_certificate_missing: str | None = None
    selector_exact_route_certified: bool | None = None
    finite_exception_id: str | None = None
    centered_damage_margin_numerator: int | None = None
    centered_damage_margin_denominator: int | None = None
    l5b_j_start: int | None = None
    l5b_j_stop: int | None = None
    l5b_j_len: int | None = None
    l5b_branch: str | None = None
    l5b_i_star: int | None = None
    l5b_r_i_numerator: int | None = None
    l5b_r_i_denominator: int | None = None
    l5b_s_m_numerator: int | None = None
    l5b_s_m_denominator: int | None = None
    l5b_gamma_numerator: int | None = None
    l5b_gamma_denominator: int | None = None
    l5b_sigma_numerator: int | None = None
    l5b_sigma_denominator: int | None = None
    l5b_lower_pullback_numerator: int | None = None
    l5b_lower_pullback_denominator: int | None = None
    l5b_upper_pullback_numerator: int | None = None
    l5b_upper_pullback_denominator: int | None = None
    l5b_lower_endpoint_margin_numerator: int | None = None
    l5b_lower_endpoint_margin_denominator: int | None = None
    l5b_upper_endpoint_margin_numerator: int | None = None
    l5b_upper_endpoint_margin_denominator: int | None = None
    l5b_lower_cleared_margin_numerator: int | None = None
    l5b_lower_cleared_margin_denominator: int | None = None
    l5b_upper_cleared_margin_numerator: int | None = None
    l5b_upper_cleared_margin_denominator: int | None = None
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
    beta_corrected_high_block: int | None = None
    beta_corrected_high_block_formula_pass: bool | None = None
    beta_corrected_below_prefix_q: bool | None = None
    prefix_q_mod_residue: int | None = None
    prefix_q_residue_matches_gap_beta: bool | None = None
    tc_q_shadow_gap_numerator: int | None = None
    tc_q_shadow_gap_denominator: int | None = None
    tc_delta: int | None = None
    tc_tau: int | None = None
    tc_g_plus: int | None = None
    tc_exact: bool | None = None
    tc_loose: bool | None = None
    tc_class: str | None = None
    return_class: str | None = None
    first_mismatch_event: str | None = None
    first_mismatch_distance: int | None = None
    first_negative_distance: int | None = None
    cap_endpoint_in_suffix_window: bool | None = None
    cap_endpoint_suffix_offset: int | None = None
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

    @property
    def upper_source_has_noncap_tie(self) -> bool:
        """Return whether a cap upper source ties with another endpoint family."""
        if not self.active_interval_upper_source or ";" not in self.active_interval_upper_source:
            return False
        return any(not source.startswith("cap:") for source in self.active_interval_upper_source.split(";"))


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
    active_cap_h_positive: int
    active_cap_prefix_in_h: int
    active_cap_h_count_match_fail: int
    active_cap_upper_noncap_ties: int
    active_cap_h_positive_not_prefix: int
    active_cap_h_max_count: int
    active_cap_qb_in_h: int
    active_cap_l5b_gate_candidates: int
    active_cap_centered_damage_candidates: int
    active_cap_finite_exception_candidates: int
    active_cap_selector_scope: int
    active_cap_selector_hits: int
    active_cap_selector_missing_certificates: int
    active_cap_selector_unclassified: int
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


def source_has_family(source: str | None, family: str) -> bool:
    """Return whether a semicolon source list contains ``family:``."""
    if not source:
        return False
    return any(item.startswith(f"{family}:") for item in source.split(";"))


def source_has_noncap_tie_with_cap(source: str | None) -> bool:
    """Return whether an integer upper endpoint has cap and non-cap witnesses."""
    if not source or not source.startswith("cap:") or ";" not in source:
        return False
    return any(not item.startswith("cap:") for item in source.split(";"))


def endpoint_tie_policy_status(
    *,
    endpoint_tie: bool,
    floor_certified: bool,
    accept_floor_certified_ties: bool,
) -> str:
    """Return the current D1 policy status for cap/non-cap upper ties."""
    if not endpoint_tie:
        return "no_tie"
    if floor_certified and accept_floor_certified_ties:
        return "accepted_floor_tie"
    if floor_certified:
        return "certified_floor_tie_blocked_by_policy"
    return "blocked_uncertified_tie"


def harmful_middle_status(
    *,
    h_count: int,
    prefix_in_h: bool,
    counts_match: bool,
) -> str:
    """Return the exact harmful-middle status for the selected interval."""
    if not counts_match:
        return "h_audit_inconsistent"
    if h_count == 0:
        return "empty_h"
    if prefix_in_h:
        return "prefix_in_h"
    return "prefix_misses_h"


def harmful_middle_route(
    *,
    status: str,
    endpoint_tie_hazard: bool,
    finite_exception_candidate: bool,
    l5b_upper_gate_candidate: bool,
    centered_damage_candidate: bool,
    upper_source: str | None,
    bad_rank: int | None,
    bad_count: int | None,
    return_class: str | None,
) -> tuple[str, str]:
    """Return a conservative route label and audit basis for harmful hits."""
    if status != "prefix_in_h":
        return "not_applicable", f"status={status}"
    if finite_exception_candidate:
        return "finite_exception", f"bad_rank={bad_rank}/count={bad_count}"
    if centered_damage_candidate:
        return "centered_damage_candidate", "outside theorem centered/hard screen"
    if l5b_upper_gate_candidate:
        return "l5b_upper_gate_candidate", f"return_class={return_class}"
    if endpoint_tie_hazard:
        return "tie_hazard", f"upper_source={upper_source}"
    return "unclassified", "prefix_in_h_without_route"


def selector_scope_status(
    *,
    cap_endpoint_source: bool,
    singleton_range_pass: bool,
    counts_match: bool,
    endpoint_tie_blocked: bool,
) -> str:
    """Return whether the selected record is in current theorem-scope proxy form."""
    if not cap_endpoint_source:
        return "not_cap_endpoint"
    if endpoint_tie_blocked:
        return "blocked_endpoint_tie"
    if not singleton_range_pass:
        return "blocked_no_wrap"
    if not counts_match:
        return "blocked_h_audit"
    return "theorem_scope_candidate"


def selector_certificate(
    *,
    scope_status: str,
    h_status: str,
    finite_exception_candidate: bool,
    centered_damage_candidate: bool,
    l5b_upper_gate_candidate: bool,
    l5b_route_certified: bool = False,
) -> tuple[str, str, str, bool]:
    """Return strict selector route status without upgrading proxy labels."""
    if scope_status != "theorem_scope_candidate":
        return "not_applicable", "not_theorem_scope", scope_status, False
    if h_status != "prefix_in_h":
        return "not_applicable", "no_selector_hit", "", False
    if finite_exception_candidate:
        return (
            "finite_exception",
            "certified_finite_exception",
            "",
            True,
        )
    if centered_damage_candidate:
        return (
            "fixed_centered_damage",
            "certified_centered_damage",
            "",
            True,
        )
    if l5b_upper_gate_candidate:
        if l5b_route_certified:
            return (
                "l5b_upper_gate",
                "certified_l5b_upper_gate",
                "",
                True,
            )
        return (
            "l5b_upper_gate",
            "missing_l5b_certificate",
            "J, K, r_i, S_M, and high/low endpoint certificate",
            False,
        )
    return "unclassified_hit", "unclassified_hit", "no finite/centered/L5B route", False


def l5b_gate_certificate(
    *,
    prefix_base_q: int,
    word: tuple[int, ...],
    ab_word: tuple[int, ...],
    ab_values: tuple[Fraction, ...],
    ab_floor: Fraction,
    suffix_start: int,
    suffix_stop: int,
    selected_endpoint: int,
    floor_gate: Fraction,
    band_upper: Fraction,
    c0: Fraction,
    alpha_p: int | None = None,
    beta_p: int | None = None,
) -> L5BGateCertificate:
    """Return an exact L5B route certificate for the selected cap endpoint."""
    if alpha_p is None:
        alpha_p = prefix_base_q
    if beta_p is None:
        beta_p = prefix_base_q
    suffix_length = suffix_stop - suffix_start
    if suffix_length < 2:
        return L5BGateCertificate(
            certified=False,
            missing="L5B suffix window has length < 2",
            branch=None,
            j_start=suffix_start,
            j_stop=suffix_stop,
            j_len=suffix_length,
            i_star=None,
            r_i=None,
            s_m=None,
            gamma=None,
            sigma=None,
            lower_pullback=None,
            upper_pullback=None,
            lower_endpoint_margin=None,
            upper_endpoint_margin=None,
            lower_cleared_margin=None,
            upper_cleared_margin=None,
        )

    suffix = word[suffix_start:suffix_stop]
    q_values = quotient_values(
        prefix_base_q,
        suffix,
        suffix_start=0,
        suffix_stop=suffix_length,
    )[:suffix_length]
    multipliers = suffix_multiplier_prefixes(suffix)[:suffix_length]
    lower_values = tuple(
        (floor_gate * ab_floor - q_value) / multiplier
        for q_value, multiplier in zip(q_values, multipliers, strict=True)
    )
    omega_values = tuple(
        (band_upper * ab_floor - q_value) / multiplier
        for q_value, multiplier in zip(q_values, multipliers, strict=True)
    )
    lower_pullback = max(lower_values)
    endpoint_local = max(range(suffix_length), key=lambda index: omega_values[index])
    endpoint = suffix_start + endpoint_local
    threshold = c0 + band_upper - floor_gate

    endpoint_pullback = omega_values[endpoint_local]
    lower_endpoint_margin = Fraction(alpha_p) - lower_pullback
    upper_endpoint_margin = endpoint_pullback - beta_p
    lower_cleared_margin = min(
        q_value + multiplier * alpha_p - floor_gate * ab_floor
        for q_value, multiplier in zip(q_values, multipliers, strict=True)
    )
    upper_cleared_margin = max(
        band_upper * ab_floor - q_value - multiplier * beta_p
        for q_value, multiplier in zip(q_values, multipliers, strict=True)
    )
    ridges: list[Fraction] = []
    shielded_values: list[Fraction] = []
    for local_index, (q_value, multiplier) in enumerate(zip(q_values, multipliers, strict=True)):
        index = suffix_start + local_index
        ceiling = Fraction(q_value, ab_floor) + multiplier * endpoint_pullback / ab_floor
        excursion = ceiling - band_upper
        ridge = Fraction(ab_values[index] - ab_floor, ab_floor)
        ridges.append(ridge)
        shielded_values.append(ridge - excursion)

    endpoint_ridge = ridges[endpoint_local]
    shielded_max = max(shielded_values)
    gamma = endpoint_ridge - threshold
    sigma = shielded_max - threshold
    branch = "high_endpoint" if gamma >= 0 else "low_no_shield"
    base = {
        "branch": branch,
        "j_start": suffix_start,
        "j_stop": suffix_stop,
        "j_len": suffix_length,
        "i_star": endpoint,
        "r_i": endpoint_ridge,
        "s_m": shielded_max,
        "gamma": gamma,
        "sigma": sigma,
        "lower_pullback": lower_pullback,
        "upper_pullback": endpoint_pullback,
        "lower_endpoint_margin": lower_endpoint_margin,
        "upper_endpoint_margin": upper_endpoint_margin,
        "lower_cleared_margin": lower_cleared_margin,
        "upper_cleared_margin": upper_cleared_margin,
    }
    if endpoint != selected_endpoint:
        return L5BGateCertificate(
            certified=False,
            missing="L5B pullback endpoint differs from selected cap endpoint",
            **base,
        )
    if gamma >= 0:
        return L5BGateCertificate(certified=True, missing="", **base)

    adjacent = adjacent_certificate_for_endpoint(
        endpoint_local=endpoint_local,
        suffix_length=suffix_length,
        endpoint_ridge=endpoint_ridge,
        threshold=threshold,
        word=word,
        ab_word=ab_word,
        cap_bits=suffix_start,
        band_upper=band_upper,
    )
    if not adjacent.passed:
        return L5BGateCertificate(
            certified=False,
            missing=f"L5B adjacent certificate failed: {adjacent.label}",
            **base,
        )
    if sigma <= 0:
        return L5BGateCertificate(
            certified=False,
            missing="L5B low endpoint has no positive no-shield margin",
            **base,
        )
    return L5BGateCertificate(certified=True, missing="", **base)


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


def active_cell_inequalities(
    *,
    minimizer: int,
    affine: tuple[tuple[Fraction, Fraction], ...],
    ab_values: tuple[Fraction, ...],
    ab_floor: Fraction,
    floor_gate: Fraction,
    epsilon: Fraction,
) -> tuple[tuple[str, Fraction, Fraction], ...]:
    """Return active-cell inequalities as ``source, slope, intercept`` rows."""
    p_slope, p_intercept = affine[minimizer]
    checks: list[tuple[str, Fraction, Fraction]] = [
        (f"floor:p{minimizer}", p_slope, p_intercept - floor_gate * ab_floor),
        (f"cap:p{minimizer}", -p_slope, ab_floor - p_intercept),
    ]
    for index, (slope, intercept) in enumerate(affine):
        checks.append(
            (
                f"order:p{minimizer}:t{index}",
                slope - p_slope,
                intercept - p_intercept,
            )
        )
        threshold = (ab_values[index] - ab_floor) - epsilon * ab_floor
        checks.append(
            (
                f"center:p{minimizer}:t{index}",
                slope - p_slope,
                intercept - p_intercept - threshold,
            )
        )
    return tuple(checks)


def sign_int(value: int) -> int:
    """Return the sign of an integer."""
    if value > 0:
        return 1
    if value < 0:
        return -1
    return 0


def upper_endpoint_audits(
    *,
    minimizer: int,
    affine: tuple[tuple[Fraction, Fraction], ...],
    ab_values: tuple[Fraction, ...],
    ab_floor: Fraction,
    floor_gate: Fraction,
    epsilon: Fraction,
    cap_endpoint_numerator: int,
    cap_endpoint_denominator: int,
    cap_floor: int,
    upper_source: str | None,
) -> tuple[UpperEndpointAudit, ...]:
    """Return exact D1 residual audits for every upper-producing endpoint."""
    selected_sources = set(upper_source.split(";")) if upper_source else set()
    rows = []
    endpoints: list[Fraction] = []
    for source, slope, intercept in active_cell_inequalities(
        minimizer=minimizer,
        affine=affine,
        ab_values=ab_values,
        ab_floor=ab_floor,
        floor_gate=floor_gate,
        epsilon=epsilon,
    ):
        if slope >= 0:
            continue
        endpoint = -intercept / slope
        endpoints.append(endpoint)
        numerator = endpoint.numerator
        denominator = endpoint.denominator
        cap_comparison = numerator * cap_endpoint_denominator - cap_endpoint_numerator * denominator
        rows.append(
            (
                source,
                numerator,
                denominator,
                numerator // denominator,
                numerator - cap_floor * denominator,
                cap_comparison,
                source in selected_sources,
                endpoint,
            )
        )
    if not rows:
        return ()
    true_min = min(endpoints)
    return tuple(
        UpperEndpointAudit(
            source=source,
            numerator=numerator,
            denominator=denominator,
            floor=floor_value,
            floor_residual=floor_residual,
            floor_safe=floor_residual >= 0,
            cap_comparison_numerator=cap_comparison,
            cap_comparison_sign=sign_int(cap_comparison),
            selected_upper_source=selected,
            true_min_source=endpoint == true_min,
        )
        for (
            source,
            numerator,
            denominator,
            floor_value,
            floor_residual,
            cap_comparison,
            selected,
            endpoint,
        ) in rows
    )


def constraint_margin_audits(
    *,
    minimizer: int,
    affine: tuple[tuple[Fraction, Fraction], ...],
    ab_values: tuple[Fraction, ...],
    ab_floor: Fraction,
    floor_gate: Fraction,
    epsilon: Fraction,
    cap_floor: int,
) -> tuple[ConstraintMarginAudit, ...]:
    """Return all active-cell inequalities evaluated at the cap floor."""
    rows = []
    for source, slope, intercept in active_cell_inequalities(
        minimizer=minimizer,
        affine=affine,
        ab_values=ab_values,
        ab_floor=ab_floor,
        floor_gate=floor_gate,
        epsilon=epsilon,
    ):
        margin = slope * cap_floor + intercept
        endpoint: Fraction | None = None
        endpoint_floor: int | None = None
        endpoint_floor_residual: int | None = None
        if slope < 0:
            endpoint = -intercept / slope
            endpoint_floor = endpoint.numerator // endpoint.denominator
            endpoint_floor_residual = endpoint.numerator - cap_floor * endpoint.denominator
        rows.append(
            ConstraintMarginAudit(
                source=source,
                family=source.split(":", maxsplit=1)[0],
                slope_numerator=slope.numerator,
                slope_denominator=slope.denominator,
                intercept_numerator=intercept.numerator,
                intercept_denominator=intercept.denominator,
                slope_sign=sign_int(slope.numerator),
                bound_type="upper" if slope < 0 else "lower" if slope > 0 else "feasibility",
                margin_numerator=margin.numerator,
                margin_denominator=margin.denominator,
                margin_nonnegative=margin >= 0,
                endpoint_numerator=None if endpoint is None else endpoint.numerator,
                endpoint_denominator=None if endpoint is None else endpoint.denominator,
                endpoint_floor=endpoint_floor,
                endpoint_floor_residual=endpoint_floor_residual,
            )
        )
    return tuple(rows)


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
    valid = True
    for source, slope, intercept in active_cell_inequalities(
        minimizer=minimizer,
        affine=affine,
        ab_values=ab_values,
        ab_floor=ab_floor,
        floor_gate=floor_gate,
        epsilon=epsilon,
    ):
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
    delta_over_width = float("inf") if width <= 0 or delta <= 0 else log2(delta) - log2(width)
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


def residue_interval_count(
    *,
    first: int,
    last: int,
    residue: int,
    modulus: int,
) -> tuple[int, int | None, int | None]:
    """Return count/first/last values in ``[first,last]`` congruent to residue."""
    if modulus <= 0:
        raise ValueError("modulus must be positive")
    residue %= modulus
    if first > last:
        return 0, None, None
    first_value = residue if residue >= first else residue + ceil_div(first - residue, modulus) * modulus
    if first_value > last:
        return 0, None, None
    count = 1 + (last - first_value) // modulus
    return count, first_value, first_value + (count - 1) * modulus


def harmful_middle_audit(
    *,
    interval: ActiveInterval,
    q_value: int,
    transport: TransportDatum,
) -> HarmfulMiddleAudit:
    """Return the exact harmful middle residue set for a cap interval."""
    q_modulus = 3**transport.odd
    if q_modulus == 1:
        q_residue = 0
    else:
        q_residue = (transport.offset * pow(1 << transport.ell, -1, q_modulus)) % q_modulus
    q_count, q_first, q_last = residue_interval_count(
        first=interval.first,
        last=interval.last,
        residue=q_residue,
        modulus=q_modulus,
    )

    t_modulus = 1 << transport.ell
    if t_modulus == 1:
        t_residue = 0
    else:
        t_residue = (-transport.offset * pow(pow(3, transport.odd, t_modulus), -1, t_modulus)) % t_modulus
    odd_scale = 3**transport.odd
    t_min = ceil_div((1 << transport.ell) * interval.first - transport.offset, odd_scale)
    t_max = ((1 << transport.ell) * interval.last - transport.offset) // odd_scale
    t_count, t_first, t_last = residue_interval_count(
        first=t_min,
        last=t_max,
        residue=t_residue,
        modulus=t_modulus,
    )
    return HarmfulMiddleAudit(
        q_modulus=q_modulus,
        q_residue=q_residue,
        q_count=q_count,
        q_first=q_first,
        q_last=q_last,
        t_modulus=t_modulus,
        t_residue=t_residue,
        t_min=t_min,
        t_max=t_max,
        t_count=t_count,
        t_first=t_first,
        t_last=t_last,
        counts_match=q_count == t_count,
        prefix_in_harmful_middle=interval.first <= q_value <= interval.last and q_value % q_modulus == q_residue,
        uncertified_bad_h_count=q_count,
    )


def finite_bad_branch_audit(
    *,
    q_value: int,
    q_modulus: int,
    transport: TransportDatum,
    denominator: int,
    rho_min: int,
) -> FiniteBadBranchAudit:
    """Return the finite integer-height audit for the bad sign branch."""
    contact_height_numerator = (1 << transport.ell) * q_value - transport.offset
    contact_height_denominator = 3**transport.odd
    contact_height, remainder = divmod(contact_height_numerator, contact_height_denominator)
    contact_height_divisible = remainder == 0

    bad_t_modulus = 1 << transport.ell
    if bad_t_modulus == 1:
        bad_t_residue = 0
    else:
        odd_multiplier = pow(3, transport.odd, bad_t_modulus)
        bad_t_residue = (-transport.offset * pow(odd_multiplier, -1, bad_t_modulus)) % bad_t_modulus
    odd_scale = 3**transport.odd
    bad_t_window_min = ceil_div(-transport.offset, odd_scale)
    bad_t_window_max = ((1 << transport.ell) * (q_modulus - 1) - transport.offset) // odd_scale
    bad_t_min = bad_t_window_min
    bad_t_max = min(rho_min // denominator, bad_t_window_max)
    first_bad_t = (
        bad_t_residue
        if bad_t_residue >= bad_t_min
        else bad_t_residue + ceil_div(bad_t_min - bad_t_residue, bad_t_modulus) * bad_t_modulus
    )
    bad_t_count = 0 if first_bad_t > bad_t_max else 1 + (bad_t_max - first_bad_t) // bad_t_modulus
    bad_t_largest = None if bad_t_count == 0 else first_bad_t + (bad_t_count - 1) * bad_t_modulus
    if not contact_height_divisible:
        return FiniteBadBranchAudit(
            contact_height_numerator=contact_height_numerator,
            contact_height_denominator=contact_height_denominator,
            contact_height_divisible=False,
            contact_height=None,
            contact_height_gap_numerator=None,
            contact_height_gap_positive=None,
            bad_t_modulus=bad_t_modulus,
            bad_t_residue=bad_t_residue,
            bad_t_window_min=bad_t_window_min,
            bad_t_window_max=bad_t_window_max,
            bad_t_min=bad_t_min,
            bad_t_max=bad_t_max,
            bad_t_count=bad_t_count,
            bad_t_largest=bad_t_largest,
            contact_above_bad_t_max=None,
            contact_bad_t_gap=None,
            contact_bad_residue_match=None,
            contact_bad_rank=None,
            contact_bad_rank_above_count=None,
        )

    contact_height_gap_numerator = denominator * contact_height - rho_min
    residue_match = (contact_height - bad_t_residue) % bad_t_modulus == 0
    rank = (
        (contact_height - bad_t_residue) // bad_t_modulus if residue_match and contact_height >= bad_t_residue else None
    )
    return FiniteBadBranchAudit(
        contact_height_numerator=contact_height_numerator,
        contact_height_denominator=contact_height_denominator,
        contact_height_divisible=True,
        contact_height=contact_height,
        contact_height_gap_numerator=contact_height_gap_numerator,
        contact_height_gap_positive=contact_height_gap_numerator > 0,
        bad_t_modulus=bad_t_modulus,
        bad_t_residue=bad_t_residue,
        bad_t_window_min=bad_t_window_min,
        bad_t_window_max=bad_t_window_max,
        bad_t_min=bad_t_min,
        bad_t_max=bad_t_max,
        bad_t_count=bad_t_count,
        bad_t_largest=bad_t_largest,
        contact_above_bad_t_max=contact_height > bad_t_max,
        contact_bad_t_gap=(None if bad_t_largest is None else contact_height - bad_t_largest),
        contact_bad_residue_match=residue_match,
        contact_bad_rank=rank,
        contact_bad_rank_above_count=None if rank is None else rank >= bad_t_count,
    )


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
            Fraction(3**p_transport.odd, 1 << p_transport.ell) + Fraction(3**j_transport.odd, 1 << j_transport.ell)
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
    accept_floor_certified_ties: bool,
    l5b_band_upper: float,
    l5b_c0: float,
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
        (ab_value - ab_floor) - (value - word_floor) for value, ab_value in zip(formal_values, ab_values, strict=True)
    )
    centered = max(Fraction(0), *defects)
    formal_active_index = formal_values.index(word_floor)
    floor_ratio = ratio_to_float(word_floor, ab_floor)
    centered_scaled_n = length * ratio_to_float(centered, ab_floor)
    epsilon = Fraction(str(centered_scaled_gate)) / length
    floor_gate_fraction = Fraction(str(floor_gate))
    formal_width = 1 + fraction_to_float(epsilon) - floor_ratio
    formal_centered_pass = floor_gate <= floor_ratio <= 1 and centered_scaled_n <= centered_scaled_gate
    formal_hard_band_pass = formal_centered_pass and 0 <= formal_width <= hard_band_width_factor * fraction_to_float(
        epsilon
    )

    suffix_residue = parity_cylinder_residue(suffix)
    prefix_odd_steps, prefix_offset = prefix_affine_data(prefix)
    prefix_base_q = (
        pow(3, prefix_odd_steps)
        * ((-pow(pow(3, prefix_odd_steps, prefix_modulus), -1, prefix_modulus) * prefix_offset) % prefix_modulus)
        + prefix_offset
    ) // prefix_modulus

    exact_screen_pass = floor_ratio >= floor_gate and centered_scaled_n <= centered_scaled_gate * exact_centered_slack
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
                floor_gate=floor_gate_fraction,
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
    delta_over_width_log2 = None if width <= 0 or delta <= 0 else log2(delta) - log2(width)
    rho_min = exact_int(ab_floor * denominator, label="rho_min")
    cap_transport = transports[interval.index]
    cap_endpoint_numerator = 3**cap_transport.odd * rho_min + denominator * cap_transport.offset
    cap_endpoint_denominator = denominator * (1 << cap_transport.ell)
    cap_endpoint_floor = cap_endpoint_numerator // cap_endpoint_denominator
    cap_endpoint_floor_delta = interval.last - cap_endpoint_floor
    cap_endpoint_remainder = cap_endpoint_numerator - cap_endpoint_floor * cap_endpoint_denominator
    endpoint_audits = upper_endpoint_audits(
        minimizer=interval.index,
        affine=affine,
        ab_values=ab_values,
        ab_floor=ab_floor,
        floor_gate=floor_gate_fraction,
        epsilon=epsilon,
        cap_endpoint_numerator=cap_endpoint_numerator,
        cap_endpoint_denominator=cap_endpoint_denominator,
        cap_floor=cap_endpoint_floor,
        upper_source=interval.upper_source,
    )
    constraint_audits = constraint_margin_audits(
        minimizer=interval.index,
        affine=affine,
        ab_values=ab_values,
        ab_floor=ab_floor,
        floor_gate=floor_gate_fraction,
        epsilon=epsilon,
        cap_floor=cap_endpoint_floor,
    )
    true_min_audits = tuple(audit for audit in endpoint_audits if audit.true_min_source)
    endpoint_true_min_source = ";".join(audit.source for audit in true_min_audits) or None
    endpoint_true_min_floor = min((audit.floor for audit in true_min_audits), default=None)
    endpoint_min_floor_residual = min(
        (audit.floor_residual for audit in endpoint_audits),
        default=None,
    )
    endpoint_floor_safe_all = all(audit.floor_safe for audit in endpoint_audits) if endpoint_audits else None
    alpha_le_cap_floor = interval.first <= cap_endpoint_floor
    cap_phase_numerator = (
        denominator * ((1 << cap_transport.ell) * prefix_base_q - cap_transport.offset) - 3**cap_transport.odd * rho_min
    )
    cap_phase_numerator_positive = cap_phase_numerator > 0
    cap_contact_height_gap_over_ab_floor = fraction_to_float(
        Fraction(cap_phase_numerator, 3**cap_transport.odd * rho_min)
    )
    bad_branch_audit = finite_bad_branch_audit(
        q_value=prefix_base_q,
        q_modulus=suffix_modulus,
        transport=cap_transport,
        denominator=denominator,
        rho_min=rho_min,
    )
    harmful_middle = harmful_middle_audit(
        interval=interval,
        q_value=prefix_base_q,
        transport=cap_transport,
    )
    cap_singleton_range_pass = (
        0 <= prefix_base_q < suffix_modulus and 0 <= interval.first <= interval.last < suffix_modulus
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
    cap_phase_forbidden_residue = width >= suffix_modulus or cap_phase_zero_residue or cap_phase_top_residue
    cap_phase_room_slack_bits = None if not cap_phase_below_room else log2_int_or_zero(room - cap_phase_ceiling)
    cap_phase_p_modulus = cap_endpoint_denominator * suffix_modulus
    cap_phase_p_residue = cap_phase_numerator % cap_phase_p_modulus
    cap_phase_p_upper = room * cap_endpoint_denominator
    cap_phase_p_top_ceiling = (suffix_modulus - 1) * cap_endpoint_denominator
    cap_phase_p_interval_pass = 1 <= cap_phase_p_residue <= cap_phase_p_upper
    cap_phase_p_top_bucket = cap_phase_p_upper < cap_phase_p_residue <= cap_phase_p_top_ceiling
    cap_phase_p_zero_bucket = cap_phase_p_residue == 0 or cap_phase_p_residue > cap_phase_p_top_ceiling
    cap_phase_p_lower_margin_bits = log2_int_or_zero(cap_phase_p_residue) if cap_phase_p_interval_pass else None
    cap_phase_p_upper_margin_bits = (
        log2_int_or_zero(cap_phase_p_upper - cap_phase_p_residue) if cap_phase_p_interval_pass else None
    )
    beta_y_modulus = 1 << (cap_transport.ell + suffix_length)
    beta_y = (
        cap_transport.offset
        + pow(3, cap_transport.odd, beta_y_modulus) * pow(denominator, -1, beta_y_modulus) * rho_min
    ) % beta_y_modulus
    beta_high_block = beta_y >> cap_transport.ell
    beta_low_block = beta_y - (beta_high_block << cap_transport.ell)
    beta_mod_residue = cap_endpoint_floor % suffix_modulus
    beta_high_block_mismatch = (beta_mod_residue - beta_high_block) % suffix_modulus
    beta_m_mod_d = pow(2, cap_transport.ell + suffix_length, denominator)
    beta_carry_nu = (
        -pow(beta_m_mod_d, -1, denominator) * pow(3, cap_transport.odd, denominator) * (rho_min % denominator)
    ) % denominator
    beta_carry_delta = (denominator * beta_low_block - (1 << (cap_transport.ell + suffix_length)) * beta_carry_nu) // (
        denominator * (1 << cap_transport.ell)
    )
    beta_carry_delta_mod = beta_carry_delta % suffix_modulus
    beta_high_block_formula_pass = beta_high_block_mismatch == 0
    prefix_q_mod_residue = prefix_base_q % suffix_modulus
    beta_corrected_high_block = (beta_high_block + beta_carry_delta_mod) % suffix_modulus
    beta_corrected_high_block_formula_pass = beta_corrected_high_block == beta_mod_residue
    beta_corrected_below_prefix_q = beta_corrected_high_block < prefix_q_mod_residue
    prefix_q_residue_matches_gap_beta = ((delta + beta_mod_residue) % suffix_modulus) == prefix_q_mod_residue
    q_shadow_gap_denominator = denominator * (3**cap_transport.odd)
    tc_q_shadow_gap_numerator = cap_phase_numerator
    tc_delta = ceil_div(tc_q_shadow_gap_numerator, q_shadow_gap_denominator * (1 << cap_transport.ell))
    tc_tau = (3**cap_transport.odd) * tc_delta - (prefix_base_q - interval.last)
    tc_g_plus = (3**cap_transport.odd) - tc_tau
    tc_exact = (
        prefix_base_q > interval.last
        and tc_q_shadow_gap_numerator > 0
        and tc_q_shadow_gap_numerator <= (width - 1) * denominator * (1 << cap_transport.ell)
    )
    tc_loose = (
        prefix_base_q > interval.last
        and tc_q_shadow_gap_numerator > 0
        and tc_q_shadow_gap_numerator < width * denominator * (1 << cap_transport.ell)
    )
    if prefix_base_q <= interval.last:
        tc_class = "not_right"
    elif tc_delta >= 2:
        tc_class = "skipped_right"
    elif tc_delta == 1 and tc_g_plus > width:
        tc_class = "adjacent_safe"
    elif tc_delta == 1 and tc_g_plus == width:
        tc_class = "adjacent_boundary"
    elif tc_delta == 1 and 0 < tc_g_plus < width:
        tc_class = "terminal_carry"
    elif tc_delta == 1 and tc_g_plus <= 0:
        tc_class = "inconsistent_nonpositive_g_plus"
    else:
        tc_class = "unclassified_right"
    cap_endpoint_in_suffix_window = suffix_start <= interval.index < suffix_stop
    cap_endpoint_suffix_offset = interval.index - suffix_start if cap_endpoint_in_suffix_window else None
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
    upper_endpoint_has_noncap_tie = source_has_noncap_tie_with_cap(interval.upper_source)
    upper_endpoint_tie_floor_certified = upper_endpoint_has_noncap_tie and cap_endpoint_floor_delta == 0
    upper_endpoint_tie_policy = endpoint_tie_policy_status(
        endpoint_tie=upper_endpoint_has_noncap_tie,
        floor_certified=upper_endpoint_tie_floor_certified,
        accept_floor_certified_ties=accept_floor_certified_ties,
    )
    endpoint_tie_blocked = upper_endpoint_tie_policy in {
        "blocked_uncertified_tie",
        "certified_floor_tie_blocked_by_policy",
    }
    finite_exception_candidate_raw = (
        bad_branch_audit.contact_height_divisible
        and bad_branch_audit.contact_bad_rank is not None
        and bad_branch_audit.contact_bad_rank_above_count is False
    )
    h_status = harmful_middle_status(
        h_count=harmful_middle.uncertified_bad_h_count,
        prefix_in_h=harmful_middle.prefix_in_harmful_middle,
        counts_match=harmful_middle.counts_match,
    )
    harmful_hit = h_status == "prefix_in_h"
    finite_exception_candidate = harmful_hit and finite_exception_candidate_raw
    finite_exception_id = (
        f"bad_t_rank_{bad_branch_audit.contact_bad_rank}_of_{bad_branch_audit.bad_t_count}"
        if finite_exception_candidate
        else None
    )
    l5b_upper_gate_candidate = harmful_hit and return_class == "has_negative_after_positive"
    centered_damage_margin = centered - epsilon * ab_floor
    centered_damage_candidate = harmful_hit and centered_damage_margin > 0
    harmful_endpoint_tie_hazard = harmful_hit and endpoint_tie_blocked
    l5b_certificate = (
        l5b_gate_certificate(
            prefix_base_q=prefix_base_q,
            alpha_p=interval.first,
            beta_p=interval.last,
            word=word,
            ab_word=ab_word,
            ab_values=ab_values,
            ab_floor=ab_floor,
            suffix_start=suffix_start,
            suffix_stop=suffix_stop,
            selected_endpoint=interval.index,
            floor_gate=floor_gate_fraction,
            band_upper=Fraction(str(l5b_band_upper)),
            c0=Fraction(str(l5b_c0)),
        )
        if l5b_upper_gate_candidate
        else None
    )
    h_route, h_route_basis = harmful_middle_route(
        status=h_status,
        endpoint_tie_hazard=harmful_endpoint_tie_hazard,
        finite_exception_candidate=finite_exception_candidate,
        l5b_upper_gate_candidate=l5b_upper_gate_candidate,
        centered_damage_candidate=centered_damage_candidate,
        upper_source=interval.upper_source,
        bad_rank=bad_branch_audit.contact_bad_rank,
        bad_count=bad_branch_audit.bad_t_count,
        return_class=return_class,
    )
    selector_scope = selector_scope_status(
        cap_endpoint_source=bool(interval.upper_source and interval.upper_source.startswith("cap:")),
        singleton_range_pass=cap_singleton_range_pass,
        counts_match=harmful_middle.counts_match,
        endpoint_tie_blocked=endpoint_tie_blocked,
    )
    selector_route, selector_status, selector_missing, selector_certified = selector_certificate(
        scope_status=selector_scope,
        h_status=h_status,
        finite_exception_candidate=finite_exception_candidate,
        centered_damage_candidate=centered_damage_candidate,
        l5b_upper_gate_candidate=l5b_upper_gate_candidate,
        l5b_route_certified=bool(l5b_certificate and l5b_certificate.certified),
    )
    selector_scope_candidate = selector_scope == "theorem_scope_candidate"
    selector_hit = selector_scope_candidate and h_status == "prefix_in_h"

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
        prefix_q_minus_alpha=prefix_base_q - interval.first,
        prefix_q_minus_beta=prefix_base_q - interval.last,
        prefix_q_below_alpha=prefix_base_q < interval.first,
        prefix_q_above_beta=prefix_base_q > interval.last,
        prefix_q_outside_interval=prefix_base_q < interval.first or prefix_base_q > interval.last,
        delta_over_width_log2=delta_over_width_log2,
        cap_endpoint_numerator=cap_endpoint_numerator,
        cap_endpoint_denominator=cap_endpoint_denominator,
        cap_endpoint_floor=cap_endpoint_floor,
        cap_endpoint_floor_delta=cap_endpoint_floor_delta,
        cap_phase_numerator=cap_phase_numerator,
        cap_phase_numerator_positive=cap_phase_numerator_positive,
        cap_contact_height_gap_over_ab_floor=cap_contact_height_gap_over_ab_floor,
        cap_singleton_range_pass=cap_singleton_range_pass,
        cap_contact_height_numerator=bad_branch_audit.contact_height_numerator,
        cap_contact_height_denominator=bad_branch_audit.contact_height_denominator,
        cap_contact_height_divisible=bad_branch_audit.contact_height_divisible,
        cap_contact_height=bad_branch_audit.contact_height,
        cap_contact_height_gap_numerator=bad_branch_audit.contact_height_gap_numerator,
        cap_contact_height_gap_positive=bad_branch_audit.contact_height_gap_positive,
        cap_bad_t_modulus=bad_branch_audit.bad_t_modulus,
        cap_bad_t_residue=bad_branch_audit.bad_t_residue,
        cap_bad_t_window_min=bad_branch_audit.bad_t_window_min,
        cap_bad_t_window_max=bad_branch_audit.bad_t_window_max,
        cap_bad_t_min=bad_branch_audit.bad_t_min,
        cap_bad_t_max=bad_branch_audit.bad_t_max,
        cap_bad_t_count=bad_branch_audit.bad_t_count,
        cap_bad_t_largest=bad_branch_audit.bad_t_largest,
        cap_contact_above_bad_t_max=bad_branch_audit.contact_above_bad_t_max,
        cap_contact_bad_t_gap=bad_branch_audit.contact_bad_t_gap,
        cap_contact_bad_residue_match=bad_branch_audit.contact_bad_residue_match,
        cap_contact_bad_rank=bad_branch_audit.contact_bad_rank,
        cap_contact_bad_rank_above_count=bad_branch_audit.contact_bad_rank_above_count,
        cap_harmful_q_modulus=harmful_middle.q_modulus,
        cap_harmful_q_residue=harmful_middle.q_residue,
        cap_harmful_q_count=harmful_middle.q_count,
        cap_harmful_q_first=harmful_middle.q_first,
        cap_harmful_q_last=harmful_middle.q_last,
        cap_harmful_t_modulus=harmful_middle.t_modulus,
        cap_harmful_t_residue=harmful_middle.t_residue,
        cap_harmful_t_min=harmful_middle.t_min,
        cap_harmful_t_max=harmful_middle.t_max,
        cap_harmful_t_count=harmful_middle.t_count,
        cap_harmful_t_first=harmful_middle.t_first,
        cap_harmful_t_last=harmful_middle.t_last,
        cap_harmful_counts_match=harmful_middle.counts_match,
        prefix_q_in_harmful_middle=harmful_middle.prefix_in_harmful_middle,
        uncertified_bad_h_count=harmful_middle.uncertified_bad_h_count,
        harmful_middle_status=h_status,
        harmful_middle_route=h_route,
        harmful_middle_route_basis=h_route_basis,
        harmful_l5b_upper_gate_candidate=l5b_upper_gate_candidate,
        harmful_centered_damage_candidate=centered_damage_candidate,
        harmful_finite_exception_candidate=finite_exception_candidate,
        harmful_endpoint_tie_hazard=harmful_endpoint_tie_hazard,
        upper_endpoint_has_noncap_tie=upper_endpoint_has_noncap_tie,
        upper_endpoint_tie_floor_certified=upper_endpoint_tie_floor_certified,
        upper_endpoint_tie_policy=upper_endpoint_tie_policy,
        upper_endpoint_true_min_source=endpoint_true_min_source,
        upper_endpoint_true_min_floor=endpoint_true_min_floor,
        upper_endpoint_min_floor_residual=endpoint_min_floor_residual,
        upper_endpoint_floor_safe_all=endpoint_floor_safe_all,
        alpha_le_cap_floor=alpha_le_cap_floor,
        cap_endpoint_remainder=cap_endpoint_remainder,
        upper_endpoint_audits=endpoint_audits,
        constraint_margin_audits=constraint_audits,
        selector_scope_status=selector_scope,
        selector_theorem_scope_candidate=selector_scope_candidate,
        selector_hit=selector_hit,
        selector_strict_route=selector_route,
        selector_certificate_status=selector_status,
        selector_certificate_missing=selector_missing,
        selector_exact_route_certified=selector_certified,
        finite_exception_id=finite_exception_id,
        centered_damage_margin_numerator=(centered_damage_margin.numerator if centered_damage_candidate else None),
        centered_damage_margin_denominator=(centered_damage_margin.denominator if centered_damage_candidate else None),
        l5b_j_start=None if l5b_certificate is None else l5b_certificate.j_start,
        l5b_j_stop=None if l5b_certificate is None else l5b_certificate.j_stop,
        l5b_j_len=None if l5b_certificate is None else l5b_certificate.j_len,
        l5b_branch=None if l5b_certificate is None else l5b_certificate.branch,
        l5b_i_star=None if l5b_certificate is None else l5b_certificate.i_star,
        l5b_r_i_numerator=(
            None if l5b_certificate is None or l5b_certificate.r_i is None else l5b_certificate.r_i.numerator
        ),
        l5b_r_i_denominator=(
            None if l5b_certificate is None or l5b_certificate.r_i is None else l5b_certificate.r_i.denominator
        ),
        l5b_s_m_numerator=(
            None if l5b_certificate is None or l5b_certificate.s_m is None else l5b_certificate.s_m.numerator
        ),
        l5b_s_m_denominator=(
            None if l5b_certificate is None or l5b_certificate.s_m is None else l5b_certificate.s_m.denominator
        ),
        l5b_gamma_numerator=(
            None if l5b_certificate is None or l5b_certificate.gamma is None else l5b_certificate.gamma.numerator
        ),
        l5b_gamma_denominator=(
            None if l5b_certificate is None or l5b_certificate.gamma is None else l5b_certificate.gamma.denominator
        ),
        l5b_sigma_numerator=(
            None if l5b_certificate is None or l5b_certificate.sigma is None else l5b_certificate.sigma.numerator
        ),
        l5b_sigma_denominator=(
            None if l5b_certificate is None or l5b_certificate.sigma is None else l5b_certificate.sigma.denominator
        ),
        l5b_lower_pullback_numerator=(
            None
            if l5b_certificate is None or l5b_certificate.lower_pullback is None
            else l5b_certificate.lower_pullback.numerator
        ),
        l5b_lower_pullback_denominator=(
            None
            if l5b_certificate is None or l5b_certificate.lower_pullback is None
            else l5b_certificate.lower_pullback.denominator
        ),
        l5b_upper_pullback_numerator=(
            None
            if l5b_certificate is None or l5b_certificate.upper_pullback is None
            else l5b_certificate.upper_pullback.numerator
        ),
        l5b_upper_pullback_denominator=(
            None
            if l5b_certificate is None or l5b_certificate.upper_pullback is None
            else l5b_certificate.upper_pullback.denominator
        ),
        l5b_lower_endpoint_margin_numerator=(
            None
            if l5b_certificate is None or l5b_certificate.lower_endpoint_margin is None
            else l5b_certificate.lower_endpoint_margin.numerator
        ),
        l5b_lower_endpoint_margin_denominator=(
            None
            if l5b_certificate is None or l5b_certificate.lower_endpoint_margin is None
            else l5b_certificate.lower_endpoint_margin.denominator
        ),
        l5b_upper_endpoint_margin_numerator=(
            None
            if l5b_certificate is None or l5b_certificate.upper_endpoint_margin is None
            else l5b_certificate.upper_endpoint_margin.numerator
        ),
        l5b_upper_endpoint_margin_denominator=(
            None
            if l5b_certificate is None or l5b_certificate.upper_endpoint_margin is None
            else l5b_certificate.upper_endpoint_margin.denominator
        ),
        l5b_lower_cleared_margin_numerator=(
            None
            if l5b_certificate is None or l5b_certificate.lower_cleared_margin is None
            else l5b_certificate.lower_cleared_margin.numerator
        ),
        l5b_lower_cleared_margin_denominator=(
            None
            if l5b_certificate is None or l5b_certificate.lower_cleared_margin is None
            else l5b_certificate.lower_cleared_margin.denominator
        ),
        l5b_upper_cleared_margin_numerator=(
            None
            if l5b_certificate is None or l5b_certificate.upper_cleared_margin is None
            else l5b_certificate.upper_cleared_margin.numerator
        ),
        l5b_upper_cleared_margin_denominator=(
            None
            if l5b_certificate is None or l5b_certificate.upper_cleared_margin is None
            else l5b_certificate.upper_cleared_margin.denominator
        ),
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
        beta_corrected_high_block=beta_corrected_high_block,
        beta_corrected_high_block_formula_pass=beta_corrected_high_block_formula_pass,
        beta_corrected_below_prefix_q=beta_corrected_below_prefix_q,
        prefix_q_mod_residue=prefix_q_mod_residue,
        prefix_q_residue_matches_gap_beta=prefix_q_residue_matches_gap_beta,
        tc_q_shadow_gap_numerator=tc_q_shadow_gap_numerator,
        tc_q_shadow_gap_denominator=q_shadow_gap_denominator,
        tc_delta=tc_delta,
        tc_tau=tc_tau,
        tc_g_plus=tc_g_plus,
        tc_exact=tc_exact,
        tc_loose=tc_loose,
        tc_class=tc_class,
        return_class=return_class,
        first_mismatch_event=first_event,
        first_mismatch_distance=first_distance,
        first_negative_distance=negative_distance,
        cap_endpoint_in_suffix_window=cap_endpoint_in_suffix_window,
        cap_endpoint_suffix_offset=cap_endpoint_suffix_offset,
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
    allowed_indices: frozenset[int] | None,
) -> tuple[int, ...]:
    """Return indices inside a cyclic radius of an anchor, falling back to all."""
    if allowed_indices is not None:
        indices = tuple(index for index in indices if index in allowed_indices)
        if not indices:
            return ()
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
    allowed_indices: frozenset[int] | None,
) -> tuple[int, ...]:
    """Return a fixed-row mutation using biased one-zero swaps."""
    candidate = word
    for _ in range(depth):
        ones = tuple(index for index, bit in enumerate(candidate) if bit)
        zeros = tuple(index for index, bit in enumerate(candidate) if not bit)
        one_pool = biased_index_pool(
            ones,
            anchors=anchors,
            radius=radius,
            length=len(candidate),
            allowed_indices=allowed_indices,
        )
        zero_pool = biased_index_pool(
            zeros,
            anchors=anchors,
            radius=radius,
            length=len(candidate),
            allowed_indices=allowed_indices,
        )
        if not one_pool or not zero_pool:
            return candidate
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
    allowed_indices: frozenset[int] | None,
) -> tuple[WordSource, ...]:
    """Return initial AB-local sources without full H2 enumeration."""
    sources = [WordSource(source="ab", word=ab_word)]
    for sample in range(h2_samples):
        word = mutate_word(
            ab_word,
            depth=1,
            rng=rng,
            anchors=anchors,
            radius=radius,
            allowed_indices=allowed_indices,
        )
        sources.append(WordSource(source=f"h2sample:{sample}", word=word))
    for sample in range(random_samples):
        word = mutate_word(
            ab_word,
            depth=random_depth,
            rng=rng,
            anchors=anchors,
            radius=radius,
            allowed_indices=allowed_indices,
        )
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
    gap_bits = log2_int_or_zero(record.cap_residue_gap) if record.cap_residue_gap is not None else float("inf")
    return (
        int(record.active_interval_hits == 0),
        int(not record.formal_hard_band_pass),
        int(not record.formal_centered_pass),
        int(not record.cap_endpoint_source),
        delta_score,
        gap_bits,
        record.centered_scaled_n,
    )


def cap_window_sort_key(
    record: CapResidueScore,
    *,
    target_kappa: float,
) -> tuple[int, int, int, int, float, float, float, float]:
    """Return ordering for cap-membership / positive-kappa frontier records."""
    height_gap = (
        record.cap_contact_height_gap_over_ab_floor
        if record.cap_contact_height_gap_over_ab_floor is not None
        else float("inf")
    )
    kappa_floor = -record.row[0] * height_gap if isfinite(height_gap) else float("inf")
    in_target = 0 < kappa_floor <= target_kappa
    cap_member = kappa_floor >= 0
    target_distance = 0.0 if in_target else min(abs(kappa_floor), abs(kappa_floor - target_kappa))
    if not cap_member:
        target_distance = abs(kappa_floor)
    return (
        int(not record.has_active_interval),
        int(not record.cap_endpoint_source),
        int(not in_target),
        int(not cap_member),
        target_distance,
        abs(kappa_floor),
        record.delta_over_width_log2 if record.delta_over_width_log2 is not None else float("inf"),
        record.centered_scaled_n,
    )


@cache
def ab_fraction_context(row: tuple[int, int]) -> tuple[tuple[int, ...], tuple[Fraction, ...], Fraction]:
    """Return AB word, AB values, and AB floor for one row."""
    ab_word = uniform_ab_parity_vector(*row)
    denominator = cycle_denominator(ab_word)
    if denominator <= 0:
        raise ValueError(f"nonpositive denominator for row {row}")
    ab_values = tuple(Fraction(rho, denominator) for rho in rho_vector(ab_word))
    return ab_word, ab_values, min(ab_values)


def segment_log2_lambda(word: tuple[int, ...], *, start: int, stop: int) -> float:
    """Return log2 product of same-branch multipliers over [start, stop)."""
    total = 0.0
    length = len(word)
    for offset in range((stop - start) % length):
        bit = word[(start + offset) % length]
        total += log2(3 / 2) if bit else -1.0
    return total


def last_positive_recharge_before(record: CapResidueScore, *, target: int) -> int | None:
    """Return last (AB=0,w=1) mismatch before target."""
    ab_word, _ab_values, _ab_floor = ab_fraction_context(record.row)
    length = len(record.word)
    for distance in range(1, length + 1):
        phase = (target - distance) % length
        if ab_word[phase] == 0 and record.word[phase] == 1:
            return phase
    return None


def collapse_window_sort_key(
    record: CapResidueScore,
    *,
    target_kappa: float,
) -> tuple[int, int, int, float, float, float, float]:
    """Return ordering toward multiplier-collapse boundary nLambda/K ~= 1..8."""
    if record.active_interval_index is None:
        return (1, 1, 1, float("inf"), float("inf"), float("inf"), record.centered_scaled_n)
    reset = last_positive_recharge_before(record, target=record.active_interval_index)
    if reset is None:
        return (0, 1, 1, float("inf"), float("inf"), float("inf"), record.centered_scaled_n)
    log_nlambda_over_k = log2(record.row[0] / target_kappa) + segment_log2_lambda(
        record.word,
        start=(reset + 1) % record.row[0],
        stop=record.active_interval_index,
    )
    nlambda_over_k = 2**log_nlambda_over_k
    in_band = 1.0 <= nlambda_over_k <= 8.0
    band_distance = 0.0 if in_band else min(abs(nlambda_over_k - 1.0), abs(nlambda_over_k - 8.0))
    height_gap = (
        record.cap_contact_height_gap_over_ab_floor
        if record.cap_contact_height_gap_over_ab_floor is not None
        else float("inf")
    )
    kappa_floor = -record.row[0] * height_gap if isfinite(height_gap) else float("inf")
    return (
        int(not record.has_active_interval),
        int(not record.formal_hard_band_pass),
        int(not in_band),
        band_distance,
        abs(kappa_floor),
        record.delta_over_width_log2 if record.delta_over_width_log2 is not None else float("inf"),
        record.centered_scaled_n,
    )


def first_absorber_window_score(record: CapResidueScore) -> tuple[int, float, float, float, int]:
    """Return best first-crossing absorber-window score for one record."""
    ab_word, ab_values, ab_floor = ab_fraction_context(record.row)
    q_values = transported_values_at_entrance(record.word, entrance=record.suffix_start, x=record.prefix_base_q)
    sigma = tuple(q - ab for q, ab in zip(q_values, ab_values, strict=True))
    length = len(record.word)
    f = Fraction(3, 20)
    c = Fraction(10, 1)
    best: tuple[int, float, float, float, int] | None = None
    for start, (ab_bit, word_bit) in enumerate(zip(ab_word, record.word, strict=True)):
        if not (ab_bit == 0 and word_bit == 1 and sigma[start] >= ab_floor):
            continue
        child = None
        distance = 0
        for distance in range(1, length + 1):
            candidate = (start + distance) % length
            if sigma[candidate] <= 0:
                child = candidate
                break
        if child is None:
            continue
        parent = (child - 1) % length
        if not (ab_word[parent] == 1 and record.word[parent] == 0):
            continue
        r_i = (ab_values[parent] - ab_floor) / ab_floor
        lower = -(Fraction(1, 1) - f + c / length)
        child_over_m = sigma[child] / ab_floor
        upper_miss = max(0.0, float(child_over_m))
        lower_miss = max(0.0, float(lower - child_over_m))
        absorber_miss = upper_miss + lower_miss
        parent_over_m = sigma[parent] / ab_floor
        parent_upper = 2 * (1 + r_i) + Fraction(1, ab_floor)
        parent_lower = 2 * (f + r_i - c / length) + Fraction(1, ab_floor)
        parent_window_miss = max(0.0, float(parent_lower - parent_over_m)) + max(
            0.0,
            float(parent_over_m - parent_upper),
        )
        score = (0, absorber_miss + parent_window_miss, absorber_miss, -float(sigma[start] / ab_floor), distance)
        if best is None or score < best:
            best = score
    if best is None:
        return (1, float("inf"), float("inf"), float("inf"), length + 1)
    return best


def absorber_window_sort_key(record: CapResidueScore) -> tuple[int, int, int, int, float, float, float]:
    """Return cheap ordering toward possible first-crossing hidden absorbers."""
    has_negative_after_positive = record.return_class == "has_negative_after_positive"
    first_negative = record.first_negative_distance if record.first_negative_distance is not None else 10**9
    return (
        int(not has_negative_after_positive),
        int(not record.formal_hard_band_pass),
        int(not record.has_active_interval),
        first_negative,
        record.cap_contact_height_gap_over_ab_floor
        if record.cap_contact_height_gap_over_ab_floor is not None
        else float("inf"),
        record.delta_over_width_log2 if record.delta_over_width_log2 is not None else float("inf"),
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


def trim_frontier(
    records: list[CapResidueScore],
    *,
    limit: int,
    mode: str = "residue",
    target_kappa: float = 10.0,
) -> list[CapResidueScore]:
    """Return bounded unique frontier."""
    if mode == "residue":
        ordered = sorted(records, key=score_sort_key)
    elif mode == "cap-window":
        ordered = sorted(records, key=lambda record: cap_window_sort_key(record, target_kappa=target_kappa))
    elif mode == "collapse-window":
        ordered = sorted(records, key=lambda record: collapse_window_sort_key(record, target_kappa=target_kappa))
    elif mode == "absorber-window":
        ordered = sorted(records, key=absorber_window_sort_key)
    else:
        raise ValueError(f"unknown frontier mode: {mode}")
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
    mutation_region: str,
    rotation_stride: int,
    random_seed: int,
    floor_gate: float,
    centered_scaled_gate: float,
    hard_band_width_factor: float,
    exact_centered_slack: float,
    contact_scan: bool,
    accept_floor_certified_ties: bool,
    l5b_band_upper: float,
    l5b_c0: float,
    progress_every: int,
    frontier_size: int,
    frontier_mode: str,
    target_kappa: float,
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
    suffix_stop = length - deficit_cap
    if mutation_region == "local":
        anchors = tuple(sorted(set((*ab_profile.active_wells, cap_bits, suffix_stop))))
        radius = local_radius
        allowed_indices = None
    elif mutation_region == "prefix":
        anchors = ()
        radius = 0
        allowed_indices = frozenset(range(cap_bits))
    elif mutation_region == "suffix":
        anchors = ()
        radius = 0
        allowed_indices = frozenset(range(cap_bits, suffix_stop))
    elif mutation_region == "all":
        anchors = ()
        radius = 0
        allowed_indices = None
    else:
        raise ValueError(f"unknown mutation region: {mutation_region}")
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
            (record.delta_over_width_log2 for record in all_kept if record.delta_over_width_log2 is not None),
            default=float("inf"),
        )
        print(
            f"[progress row=({length},{odd_steps})] generated={generated} unique={len(seen)} "
            f"scored={scored} hard={counters['hard']} active={counters['active']} "
            f"hits={counters['hits']} cap={counters['cap']} H+={counters['cap_h_positive']} "
            f"best_log2_deltaW={fmt(best)} "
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
            accept_floor_certified_ties=accept_floor_certified_ties,
            l5b_band_upper=l5b_band_upper,
            l5b_c0=l5b_c0,
        )
        scored += 1
        counters["centered"] += int(record.formal_centered_pass)
        counters["hard"] += int(record.formal_hard_band_pass)
        counters["active"] += int(record.has_active_interval)
        counters["hits"] += record.active_interval_hits
        counters["cap"] += int(record.cap_endpoint_source)
        counters["residue_pass"] += int(record.cap_residue_pass is True)
        counters["residue_fail"] += int(record.cap_residue_pass is False)
        if record.cap_endpoint_source:
            h_count = record.uncertified_bad_h_count or 0
            counters["cap_h_positive"] += int(h_count > 0)
            counters["cap_h_max"] = max(counters["cap_h_max"], h_count)
            counters["cap_prefix_in_h"] += int(record.prefix_q_in_harmful_middle is True)
            counters["cap_h_count_match_fail"] += int(record.cap_harmful_counts_match is False)
            counters["cap_upper_noncap_ties"] += int(record.upper_source_has_noncap_tie)
            counters["cap_h_positive_not_prefix"] += int(
                h_count > 0
                and record.prefix_q_in_harmful_middle is not True
                and record.cap_residue_pass is True
                and record.cap_phase_p_interval_pass is True
            )
            counters["cap_qb_in_h"] += int(record.harmful_middle_status == "prefix_in_h")
            if record.harmful_middle_status == "prefix_in_h":
                counters["cap_l5b_gate_candidate"] += int(record.harmful_l5b_upper_gate_candidate is True)
                counters["cap_centered_damage_candidate"] += int(record.harmful_centered_damage_candidate is True)
                counters["cap_finite_exception_candidate"] += int(record.harmful_finite_exception_candidate is True)
            counters["cap_selector_scope"] += int(record.selector_theorem_scope_candidate is True)
            counters["cap_selector_hit"] += int(record.selector_hit is True)
            counters["cap_selector_missing_certificate"] += int(
                record.selector_hit is True and record.selector_exact_route_certified is not True
            )
            counters["cap_selector_unclassified"] += int(record.selector_certificate_status == "unclassified_hit")
        all_kept.append(record)
        all_kept = trim_frontier(
            all_kept,
            limit=frontier_size,
            mode=frontier_mode,
            target_kappa=target_kappa,
        )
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
        radius=radius,
        rotation_stride=rotation_stride,
        allowed_indices=allowed_indices,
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
                    radius=radius,
                    allowed_indices=allowed_indices,
                )
                source = WordSource(source=f"beam{iteration}:seed{seed_rank}:sample{sample}", word=word)
                if record := maybe_score(source):
                    candidates.append(record)
        current_beam = sorted((*current_beam, *candidates), key=beam_sort_key)[:beam_size]

    elapsed = time.monotonic() - started
    frontier = tuple(
        trim_frontier(
            all_kept,
            limit=frontier_size,
            mode=frontier_mode,
            target_kappa=target_kappa,
        )
    )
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
        active_cap_h_positive=counters["cap_h_positive"],
        active_cap_prefix_in_h=counters["cap_prefix_in_h"],
        active_cap_h_count_match_fail=counters["cap_h_count_match_fail"],
        active_cap_upper_noncap_ties=counters["cap_upper_noncap_ties"],
        active_cap_h_positive_not_prefix=counters["cap_h_positive_not_prefix"],
        active_cap_h_max_count=counters["cap_h_max"],
        active_cap_qb_in_h=counters["cap_qb_in_h"],
        active_cap_l5b_gate_candidates=counters["cap_l5b_gate_candidate"],
        active_cap_centered_damage_candidates=counters["cap_centered_damage_candidate"],
        active_cap_finite_exception_candidates=counters["cap_finite_exception_candidate"],
        active_cap_selector_scope=counters["cap_selector_scope"],
        active_cap_selector_hits=counters["cap_selector_hit"],
        active_cap_selector_missing_certificates=counters["cap_selector_missing_certificate"],
        active_cap_selector_unclassified=counters["cap_selector_unclassified"],
        cap_residue_pass=counters["residue_pass"],
        cap_residue_fail=counters["residue_fail"],
        best_delta_over_width_log2=min(
            (record.delta_over_width_log2 for record in frontier if record.delta_over_width_log2 is not None),
            default=None,
        ),
        best_gap_bits=min(
            (log2_int_or_zero(record.cap_residue_gap) for record in frontier if record.cap_residue_gap is not None),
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
        "prefix_q_minus_alpha",
        "prefix_q_minus_beta",
        "prefix_q_below_alpha",
        "prefix_q_above_beta",
        "prefix_q_outside_interval",
        "delta_over_width_log2",
        "cap_endpoint_numerator",
        "cap_endpoint_denominator",
        "cap_endpoint_floor",
        "cap_endpoint_floor_delta",
        "cap_phase_numerator",
        "cap_phase_numerator_positive",
        "cap_contact_height_gap_over_ab_floor",
        "cap_singleton_range_pass",
        "cap_contact_height_numerator",
        "cap_contact_height_denominator",
        "cap_contact_height_divisible",
        "cap_contact_height",
        "cap_contact_height_gap_numerator",
        "cap_contact_height_gap_positive",
        "cap_bad_t_modulus",
        "cap_bad_t_residue",
        "cap_bad_t_window_min",
        "cap_bad_t_window_max",
        "cap_bad_t_min",
        "cap_bad_t_max",
        "cap_bad_t_count",
        "cap_bad_t_largest",
        "cap_contact_above_bad_t_max",
        "cap_contact_bad_t_gap",
        "cap_contact_bad_residue_match",
        "cap_contact_bad_rank",
        "cap_contact_bad_rank_above_count",
        "cap_harmful_q_modulus",
        "cap_harmful_q_residue",
        "cap_harmful_q_count",
        "cap_harmful_q_first",
        "cap_harmful_q_last",
        "cap_harmful_t_modulus",
        "cap_harmful_t_residue",
        "cap_harmful_t_min",
        "cap_harmful_t_max",
        "cap_harmful_t_count",
        "cap_harmful_t_first",
        "cap_harmful_t_last",
        "cap_harmful_counts_match",
        "prefix_q_in_harmful_middle",
        "uncertified_bad_h_count",
        "harmful_middle_status",
        "harmful_middle_route",
        "harmful_middle_route_basis",
        "harmful_l5b_upper_gate_candidate",
        "harmful_centered_damage_candidate",
        "harmful_finite_exception_candidate",
        "harmful_endpoint_tie_hazard",
        "upper_endpoint_has_noncap_tie",
        "upper_endpoint_tie_floor_certified",
        "upper_endpoint_tie_policy",
        "upper_endpoint_true_min_source",
        "upper_endpoint_true_min_floor",
        "upper_endpoint_min_floor_residual",
        "upper_endpoint_floor_safe_all",
        "alpha_le_cap_floor",
        "cap_endpoint_remainder",
        "selector_scope_status",
        "selector_theorem_scope_candidate",
        "selector_hit",
        "selector_strict_route",
        "selector_certificate_status",
        "selector_certificate_missing",
        "selector_exact_route_certified",
        "finite_exception_id",
        "centered_damage_margin_numerator",
        "centered_damage_margin_denominator",
        "l5b_lower_pullback_num",
        "l5b_lower_pullback_den",
        "l5b_upper_pullback_num",
        "l5b_upper_pullback_den",
        "l5b_lower_endpoint_margin_num",
        "l5b_lower_endpoint_margin_den",
        "l5b_upper_endpoint_margin_num",
        "l5b_upper_endpoint_margin_den",
        "l5b_lower_cleared_margin_num",
        "l5b_lower_cleared_margin_den",
        "l5b_upper_cleared_margin_num",
        "l5b_upper_cleared_margin_den",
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
        "beta_corrected_high_block",
        "beta_corrected_high_block_formula_pass",
        "beta_corrected_below_prefix_q",
        "prefix_q_mod_residue",
        "prefix_q_residue_matches_gap_beta",
        "tc_q_shadow_gap_numerator",
        "tc_q_shadow_gap_denominator",
        "tc_delta",
        "tc_tau",
        "tc_g_plus",
        "tc_exact",
        "tc_loose",
        "tc_class",
        "return_class",
        "first_mismatch_event",
        "first_mismatch_distance",
        "first_negative_distance",
        "cap_endpoint_in_suffix_window",
        "cap_endpoint_suffix_offset",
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
                    "" if record.prefix_q_minus_alpha is None else record.prefix_q_minus_alpha,
                    "" if record.prefix_q_minus_beta is None else record.prefix_q_minus_beta,
                    "" if record.prefix_q_below_alpha is None else int(record.prefix_q_below_alpha),
                    "" if record.prefix_q_above_beta is None else int(record.prefix_q_above_beta),
                    "" if record.prefix_q_outside_interval is None else int(record.prefix_q_outside_interval),
                    "" if record.delta_over_width_log2 is None else f"{record.delta_over_width_log2:.17g}",
                    "" if record.cap_endpoint_numerator is None else record.cap_endpoint_numerator,
                    "" if record.cap_endpoint_denominator is None else record.cap_endpoint_denominator,
                    "" if record.cap_endpoint_floor is None else record.cap_endpoint_floor,
                    "" if record.cap_endpoint_floor_delta is None else record.cap_endpoint_floor_delta,
                    "" if record.cap_phase_numerator is None else record.cap_phase_numerator,
                    "" if record.cap_phase_numerator_positive is None else int(record.cap_phase_numerator_positive),
                    ""
                    if record.cap_contact_height_gap_over_ab_floor is None
                    else f"{record.cap_contact_height_gap_over_ab_floor:.17g}",
                    "" if record.cap_singleton_range_pass is None else int(record.cap_singleton_range_pass),
                    "" if record.cap_contact_height_numerator is None else record.cap_contact_height_numerator,
                    "" if record.cap_contact_height_denominator is None else record.cap_contact_height_denominator,
                    "" if record.cap_contact_height_divisible is None else int(record.cap_contact_height_divisible),
                    "" if record.cap_contact_height is None else record.cap_contact_height,
                    "" if record.cap_contact_height_gap_numerator is None else record.cap_contact_height_gap_numerator,
                    ""
                    if record.cap_contact_height_gap_positive is None
                    else int(record.cap_contact_height_gap_positive),
                    "" if record.cap_bad_t_modulus is None else record.cap_bad_t_modulus,
                    "" if record.cap_bad_t_residue is None else record.cap_bad_t_residue,
                    "" if record.cap_bad_t_window_min is None else record.cap_bad_t_window_min,
                    "" if record.cap_bad_t_window_max is None else record.cap_bad_t_window_max,
                    "" if record.cap_bad_t_min is None else record.cap_bad_t_min,
                    "" if record.cap_bad_t_max is None else record.cap_bad_t_max,
                    "" if record.cap_bad_t_count is None else record.cap_bad_t_count,
                    "" if record.cap_bad_t_largest is None else record.cap_bad_t_largest,
                    "" if record.cap_contact_above_bad_t_max is None else int(record.cap_contact_above_bad_t_max),
                    "" if record.cap_contact_bad_t_gap is None else record.cap_contact_bad_t_gap,
                    "" if record.cap_contact_bad_residue_match is None else int(record.cap_contact_bad_residue_match),
                    "" if record.cap_contact_bad_rank is None else record.cap_contact_bad_rank,
                    ""
                    if record.cap_contact_bad_rank_above_count is None
                    else int(record.cap_contact_bad_rank_above_count),
                    "" if record.cap_harmful_q_modulus is None else record.cap_harmful_q_modulus,
                    "" if record.cap_harmful_q_residue is None else record.cap_harmful_q_residue,
                    "" if record.cap_harmful_q_count is None else record.cap_harmful_q_count,
                    "" if record.cap_harmful_q_first is None else record.cap_harmful_q_first,
                    "" if record.cap_harmful_q_last is None else record.cap_harmful_q_last,
                    "" if record.cap_harmful_t_modulus is None else record.cap_harmful_t_modulus,
                    "" if record.cap_harmful_t_residue is None else record.cap_harmful_t_residue,
                    "" if record.cap_harmful_t_min is None else record.cap_harmful_t_min,
                    "" if record.cap_harmful_t_max is None else record.cap_harmful_t_max,
                    "" if record.cap_harmful_t_count is None else record.cap_harmful_t_count,
                    "" if record.cap_harmful_t_first is None else record.cap_harmful_t_first,
                    "" if record.cap_harmful_t_last is None else record.cap_harmful_t_last,
                    "" if record.cap_harmful_counts_match is None else int(record.cap_harmful_counts_match),
                    "" if record.prefix_q_in_harmful_middle is None else int(record.prefix_q_in_harmful_middle),
                    "" if record.uncertified_bad_h_count is None else record.uncertified_bad_h_count,
                    "" if record.harmful_middle_status is None else record.harmful_middle_status,
                    "" if record.harmful_middle_route is None else record.harmful_middle_route,
                    "" if record.harmful_middle_route_basis is None else record.harmful_middle_route_basis,
                    ""
                    if record.harmful_l5b_upper_gate_candidate is None
                    else int(record.harmful_l5b_upper_gate_candidate),
                    ""
                    if record.harmful_centered_damage_candidate is None
                    else int(record.harmful_centered_damage_candidate),
                    ""
                    if record.harmful_finite_exception_candidate is None
                    else int(record.harmful_finite_exception_candidate),
                    "" if record.harmful_endpoint_tie_hazard is None else int(record.harmful_endpoint_tie_hazard),
                    "" if record.upper_endpoint_has_noncap_tie is None else int(record.upper_endpoint_has_noncap_tie),
                    ""
                    if record.upper_endpoint_tie_floor_certified is None
                    else int(record.upper_endpoint_tie_floor_certified),
                    "" if record.upper_endpoint_tie_policy is None else record.upper_endpoint_tie_policy,
                    "" if record.upper_endpoint_true_min_source is None else record.upper_endpoint_true_min_source,
                    "" if record.upper_endpoint_true_min_floor is None else record.upper_endpoint_true_min_floor,
                    ""
                    if record.upper_endpoint_min_floor_residual is None
                    else record.upper_endpoint_min_floor_residual,
                    "" if record.upper_endpoint_floor_safe_all is None else int(record.upper_endpoint_floor_safe_all),
                    "" if record.alpha_le_cap_floor is None else int(record.alpha_le_cap_floor),
                    "" if record.cap_endpoint_remainder is None else record.cap_endpoint_remainder,
                    "" if record.selector_scope_status is None else record.selector_scope_status,
                    ""
                    if record.selector_theorem_scope_candidate is None
                    else int(record.selector_theorem_scope_candidate),
                    "" if record.selector_hit is None else int(record.selector_hit),
                    "" if record.selector_strict_route is None else record.selector_strict_route,
                    "" if record.selector_certificate_status is None else record.selector_certificate_status,
                    "" if record.selector_certificate_missing is None else record.selector_certificate_missing,
                    "" if record.selector_exact_route_certified is None else int(record.selector_exact_route_certified),
                    "" if record.finite_exception_id is None else record.finite_exception_id,
                    "" if record.centered_damage_margin_numerator is None else record.centered_damage_margin_numerator,
                    ""
                    if record.centered_damage_margin_denominator is None
                    else record.centered_damage_margin_denominator,
                    "" if record.l5b_lower_pullback_numerator is None else record.l5b_lower_pullback_numerator,
                    "" if record.l5b_lower_pullback_denominator is None else record.l5b_lower_pullback_denominator,
                    "" if record.l5b_upper_pullback_numerator is None else record.l5b_upper_pullback_numerator,
                    "" if record.l5b_upper_pullback_denominator is None else record.l5b_upper_pullback_denominator,
                    ""
                    if record.l5b_lower_endpoint_margin_numerator is None
                    else record.l5b_lower_endpoint_margin_numerator,
                    ""
                    if record.l5b_lower_endpoint_margin_denominator is None
                    else record.l5b_lower_endpoint_margin_denominator,
                    ""
                    if record.l5b_upper_endpoint_margin_numerator is None
                    else record.l5b_upper_endpoint_margin_numerator,
                    ""
                    if record.l5b_upper_endpoint_margin_denominator is None
                    else record.l5b_upper_endpoint_margin_denominator,
                    ""
                    if record.l5b_lower_cleared_margin_numerator is None
                    else record.l5b_lower_cleared_margin_numerator,
                    ""
                    if record.l5b_lower_cleared_margin_denominator is None
                    else record.l5b_lower_cleared_margin_denominator,
                    ""
                    if record.l5b_upper_cleared_margin_numerator is None
                    else record.l5b_upper_cleared_margin_numerator,
                    ""
                    if record.l5b_upper_cleared_margin_denominator is None
                    else record.l5b_upper_cleared_margin_denominator,
                    "" if record.cap_phase_ceiling is None else record.cap_phase_ceiling,
                    "" if record.cap_phase_ceiling_matches_gap is None else int(record.cap_phase_ceiling_matches_gap),
                    "" if record.cap_phase_floor_quotient is None else record.cap_phase_floor_quotient,
                    "" if record.cap_phase_remainder is None else record.cap_phase_remainder,
                    "" if record.cap_phase_remainder_nonzero is None else int(record.cap_phase_remainder_nonzero),
                    "" if record.cap_phase_below_modulus is None else int(record.cap_phase_below_modulus),
                    "" if record.cap_phase_below_room is None else int(record.cap_phase_below_room),
                    "" if record.cap_phase_zero_residue is None else int(record.cap_phase_zero_residue),
                    "" if record.cap_phase_top_residue is None else int(record.cap_phase_top_residue),
                    "" if record.cap_phase_forbidden_residue is None else int(record.cap_phase_forbidden_residue),
                    "" if record.cap_phase_room_slack_bits is None else f"{record.cap_phase_room_slack_bits:.17g}",
                    "" if record.cap_phase_p_residue is None else record.cap_phase_p_residue,
                    "" if record.cap_phase_p_interval_pass is None else int(record.cap_phase_p_interval_pass),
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
                    "" if record.beta_high_block_formula_pass is None else int(record.beta_high_block_formula_pass),
                    "" if record.beta_corrected_high_block is None else record.beta_corrected_high_block,
                    ""
                    if record.beta_corrected_high_block_formula_pass is None
                    else int(record.beta_corrected_high_block_formula_pass),
                    "" if record.beta_corrected_below_prefix_q is None else int(record.beta_corrected_below_prefix_q),
                    "" if record.prefix_q_mod_residue is None else record.prefix_q_mod_residue,
                    ""
                    if record.prefix_q_residue_matches_gap_beta is None
                    else int(record.prefix_q_residue_matches_gap_beta),
                    "" if record.tc_q_shadow_gap_numerator is None else record.tc_q_shadow_gap_numerator,
                    "" if record.tc_q_shadow_gap_denominator is None else record.tc_q_shadow_gap_denominator,
                    "" if record.tc_delta is None else record.tc_delta,
                    "" if record.tc_tau is None else record.tc_tau,
                    "" if record.tc_g_plus is None else record.tc_g_plus,
                    "" if record.tc_exact is None else int(record.tc_exact),
                    "" if record.tc_loose is None else int(record.tc_loose),
                    "" if record.tc_class is None else record.tc_class,
                    "" if record.return_class is None else record.return_class,
                    "" if record.first_mismatch_event is None else record.first_mismatch_event,
                    "" if record.first_mismatch_distance is None else record.first_mismatch_distance,
                    "" if record.first_negative_distance is None else record.first_negative_distance,
                    "" if record.cap_endpoint_in_suffix_window is None else int(record.cap_endpoint_in_suffix_window),
                    "" if record.cap_endpoint_suffix_offset is None else record.cap_endpoint_suffix_offset,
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


def csv_bool(value: bool | None) -> str:
    """Return a stable CSV representation for optional bools."""
    return "" if value is None else str(int(value))


def csv_optional(value: object | None) -> object:
    """Return an empty string for missing CSV cells."""
    return "" if value is None else value


def write_selector_certificates_csv(path: Path, records: tuple[CapResidueScore, ...]) -> None:
    """Write selector certificate and theorem-scope-blocker rows to CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "record_id",
        "length",
        "odd_steps",
        "source",
        "word_int",
        "p_index",
        "Q_b",
        "alpha_p",
        "beta_p",
        "W_p",
        "cap_modulus",
        "endpoint_source",
        "endpoint_tie_hazard",
        "endpoint_tie_floor_certified",
        "endpoint_tie_policy",
        "true_upper_floor",
        "cap_endpoint_numerator",
        "cap_endpoint_denominator",
        "cap_endpoint_floor",
        "cap_endpoint_floor_delta",
        "cap_endpoint_remainder",
        "alpha_le_cap_floor",
        "true_min_source",
        "true_min_floor",
        "endpoint_min_floor_residual",
        "endpoint_floor_safe_all",
        "no_wrap_pass",
        "h_q_count",
        "h_t_count",
        "h_counts_match",
        "Q_b_in_H",
        "selector_scope_status",
        "selector_hit",
        "selector_strict_route",
        "selector_certificate_status",
        "selector_certificate_missing",
        "selector_exact_route_certified",
        "finite_exception_id",
        "finite_bad_t_count",
        "finite_bad_t_min",
        "finite_bad_t_max",
        "finite_bad_rank",
        "finite_bad_rank_above_count",
        "centered_damage_margin_num",
        "centered_damage_margin_den",
        "l5b_J_start",
        "l5b_J_stop",
        "l5b_J_len",
        "l5b_branch",
        "l5b_i_star",
        "l5b_r_i_num",
        "l5b_r_i_den",
        "l5b_S_M_num",
        "l5b_S_M_den",
        "l5b_gamma_num",
        "l5b_gamma_den",
        "l5b_sigma_num",
        "l5b_sigma_den",
        "l5b_L_f_num",
        "l5b_L_f_den",
        "l5b_Omega_M_num",
        "l5b_Omega_M_den",
        "l5b_alpha_minus_L_f_num",
        "l5b_alpha_minus_L_f_den",
        "l5b_Omega_M_minus_beta_num",
        "l5b_Omega_M_minus_beta_den",
        "l5b_lower_cleared_margin_num",
        "l5b_lower_cleared_margin_den",
        "l5b_upper_cleared_margin_num",
        "l5b_upper_cleared_margin_den",
        "unclassified_reason",
        "word",
    ]
    scoped_records = [record for record in records if record.selector_scope_status is not None]
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for record_id, record in enumerate(scoped_records, start=1):
            unclassified_reason = (
                record.selector_certificate_missing if record.selector_certificate_status == "unclassified_hit" else ""
            )
            writer.writerow(
                (
                    record_id,
                    record.row[0],
                    record.row[1],
                    record.source,
                    record.word_int,
                    csv_optional(record.active_interval_index),
                    record.prefix_base_q,
                    csv_optional(record.active_interval_first),
                    csv_optional(record.active_interval_last),
                    csv_optional(record.active_interval_width),
                    1 << record.suffix_length,
                    csv_optional(record.active_interval_upper_source),
                    csv_bool(record.upper_endpoint_has_noncap_tie),
                    csv_bool(record.upper_endpoint_tie_floor_certified),
                    csv_optional(record.upper_endpoint_tie_policy),
                    csv_optional(record.active_interval_last),
                    csv_optional(record.cap_endpoint_numerator),
                    csv_optional(record.cap_endpoint_denominator),
                    csv_optional(record.cap_endpoint_floor),
                    csv_optional(record.cap_endpoint_floor_delta),
                    csv_optional(record.cap_endpoint_remainder),
                    csv_bool(record.alpha_le_cap_floor),
                    csv_optional(record.upper_endpoint_true_min_source),
                    csv_optional(record.upper_endpoint_true_min_floor),
                    csv_optional(record.upper_endpoint_min_floor_residual),
                    csv_bool(record.upper_endpoint_floor_safe_all),
                    csv_bool(record.cap_singleton_range_pass),
                    csv_optional(record.cap_harmful_q_count),
                    csv_optional(record.cap_harmful_t_count),
                    csv_bool(record.cap_harmful_counts_match),
                    csv_bool(record.prefix_q_in_harmful_middle),
                    csv_optional(record.selector_scope_status),
                    csv_bool(record.selector_hit),
                    csv_optional(record.selector_strict_route),
                    csv_optional(record.selector_certificate_status),
                    csv_optional(record.selector_certificate_missing),
                    csv_bool(record.selector_exact_route_certified),
                    csv_optional(record.finite_exception_id),
                    csv_optional(record.cap_bad_t_count),
                    csv_optional(record.cap_bad_t_min),
                    csv_optional(record.cap_bad_t_max),
                    csv_optional(record.cap_contact_bad_rank),
                    csv_bool(record.cap_contact_bad_rank_above_count),
                    csv_optional(record.centered_damage_margin_numerator),
                    csv_optional(record.centered_damage_margin_denominator),
                    csv_optional(record.l5b_j_start),
                    csv_optional(record.l5b_j_stop),
                    csv_optional(record.l5b_j_len),
                    csv_optional(record.l5b_branch),
                    csv_optional(record.l5b_i_star),
                    csv_optional(record.l5b_r_i_numerator),
                    csv_optional(record.l5b_r_i_denominator),
                    csv_optional(record.l5b_s_m_numerator),
                    csv_optional(record.l5b_s_m_denominator),
                    csv_optional(record.l5b_gamma_numerator),
                    csv_optional(record.l5b_gamma_denominator),
                    csv_optional(record.l5b_sigma_numerator),
                    csv_optional(record.l5b_sigma_denominator),
                    csv_optional(record.l5b_lower_pullback_numerator),
                    csv_optional(record.l5b_lower_pullback_denominator),
                    csv_optional(record.l5b_upper_pullback_numerator),
                    csv_optional(record.l5b_upper_pullback_denominator),
                    csv_optional(record.l5b_lower_endpoint_margin_numerator),
                    csv_optional(record.l5b_lower_endpoint_margin_denominator),
                    csv_optional(record.l5b_upper_endpoint_margin_numerator),
                    csv_optional(record.l5b_upper_endpoint_margin_denominator),
                    csv_optional(record.l5b_lower_cleared_margin_numerator),
                    csv_optional(record.l5b_lower_cleared_margin_denominator),
                    csv_optional(record.l5b_upper_cleared_margin_numerator),
                    csv_optional(record.l5b_upper_cleared_margin_denominator),
                    unclassified_reason,
                    word_to_text(record.word),
                )
            )


def write_endpoint_audits_csv(path: Path, records: tuple[CapResidueScore, ...]) -> None:
    """Write exact upper-endpoint D1 residual audits to CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "record_id",
        "endpoint_rank",
        "length",
        "odd_steps",
        "source",
        "word_int",
        "p_index",
        "alpha_p",
        "beta_p",
        "cap_endpoint_floor",
        "cap_endpoint_remainder",
        "alpha_le_cap_floor",
        "selector_scope_status",
        "endpoint_tie_policy",
        "record_true_min_source",
        "record_true_min_floor",
        "record_min_floor_residual",
        "record_floor_safe_all",
        "endpoint_source",
        "endpoint_numerator",
        "endpoint_denominator",
        "endpoint_floor",
        "floor_residual",
        "floor_safe",
        "cap_comparison_numerator",
        "cap_comparison_sign",
        "selected_upper_source",
        "true_min_source",
        "word",
    ]
    scoped_records = [
        record for record in records if record.active_interval_index is not None and record.upper_endpoint_audits
    ]
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for record_id, record in enumerate(scoped_records, start=1):
            for endpoint_rank, audit in enumerate(record.upper_endpoint_audits, start=1):
                writer.writerow(
                    (
                        record_id,
                        endpoint_rank,
                        record.row[0],
                        record.row[1],
                        record.source,
                        record.word_int,
                        csv_optional(record.active_interval_index),
                        csv_optional(record.active_interval_first),
                        csv_optional(record.active_interval_last),
                        csv_optional(record.cap_endpoint_floor),
                        csv_optional(record.cap_endpoint_remainder),
                        csv_bool(record.alpha_le_cap_floor),
                        csv_optional(record.selector_scope_status),
                        csv_optional(record.upper_endpoint_tie_policy),
                        csv_optional(record.upper_endpoint_true_min_source),
                        csv_optional(record.upper_endpoint_true_min_floor),
                        csv_optional(record.upper_endpoint_min_floor_residual),
                        csv_bool(record.upper_endpoint_floor_safe_all),
                        audit.source,
                        audit.numerator,
                        audit.denominator,
                        audit.floor,
                        audit.floor_residual,
                        csv_bool(audit.floor_safe),
                        audit.cap_comparison_numerator,
                        audit.cap_comparison_sign,
                        csv_bool(audit.selected_upper_source),
                        csv_bool(audit.true_min_source),
                        word_to_text(record.word),
                    )
                )


def write_constraint_audits_csv(path: Path, records: tuple[CapResidueScore, ...]) -> None:
    """Write exact D1 active-constraint margins at the cap floor."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "record_id",
        "constraint_rank",
        "length",
        "odd_steps",
        "source",
        "word_int",
        "p_index",
        "cap_endpoint_floor",
        "constraint_source",
        "constraint_family",
        "slope_num",
        "slope_den",
        "intercept_num",
        "intercept_den",
        "slope_sign",
        "bound_type",
        "margin_num",
        "margin_den",
        "margin_nonnegative",
        "endpoint_numerator",
        "endpoint_denominator",
        "endpoint_floor",
        "endpoint_floor_residual",
        "word",
    ]
    scoped_records = [
        record for record in records if record.active_interval_index is not None and record.constraint_margin_audits
    ]
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for record_id, record in enumerate(scoped_records, start=1):
            for constraint_rank, audit in enumerate(record.constraint_margin_audits, start=1):
                writer.writerow(
                    (
                        record_id,
                        constraint_rank,
                        record.row[0],
                        record.row[1],
                        record.source,
                        record.word_int,
                        csv_optional(record.active_interval_index),
                        csv_optional(record.cap_endpoint_floor),
                        audit.source,
                        audit.family,
                        audit.slope_numerator,
                        audit.slope_denominator,
                        audit.intercept_numerator,
                        audit.intercept_denominator,
                        audit.slope_sign,
                        audit.bound_type,
                        audit.margin_numerator,
                        audit.margin_denominator,
                        csv_bool(audit.margin_nonnegative),
                        csv_optional(audit.endpoint_numerator),
                        csv_optional(audit.endpoint_denominator),
                        csv_optional(audit.endpoint_floor),
                        csv_optional(audit.endpoint_floor_residual),
                        word_to_text(record.word),
                    )
                )


def print_report(  # noqa: C901
    summaries: tuple[ProbeSummary, ...],
    records: tuple[CapResidueScore, ...],
    *,
    top: int,
    records_csv: Path | None,
    selector_certificates_csv: Path | None,
    endpoint_audits_csv: Path | None,
    constraint_audits_csv: Path | None,
) -> None:
    """Print a Markdown report."""
    print("# L5 Adversarial Cap-Residue Probe")
    print()
    print(
        "| row | generated | unique | scored | centered | hard | active | hits | cap source | "
        "H+ cap | Qb in H | H max | H no-prefix | H q/t fail | tie | L5B? | finite? | "
        "center? | scope | strict H | miss cert | uncls | res pass | res fail | "
        "best log2(delta/W) | best gap bits | seconds |"
    )
    print(
        "|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"
        "---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"
    )
    for summary in summaries:
        print(
            f"| ({summary.row[0]},{summary.row[1]}) | {summary.generated} | {summary.unique} | "
            f"{summary.scored} | {summary.formal_centered} | {summary.formal_hard} | "
            f"{summary.active_intervals} | {summary.active_hits} | {summary.cap_sources} | "
            f"{summary.active_cap_h_positive} | {summary.active_cap_qb_in_h} | "
            f"{summary.active_cap_h_max_count} | {summary.active_cap_h_positive_not_prefix} | "
            f"{summary.active_cap_h_count_match_fail} | {summary.active_cap_upper_noncap_ties} | "
            f"{summary.active_cap_l5b_gate_candidates} | "
            f"{summary.active_cap_finite_exception_candidates} | "
            f"{summary.active_cap_centered_damage_candidates} | "
            f"{summary.active_cap_selector_scope} | "
            f"{summary.active_cap_selector_hits} | "
            f"{summary.active_cap_selector_missing_certificates} | "
            f"{summary.active_cap_selector_unclassified} | "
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
            ceil_ok = "" if record.cap_phase_ceiling_matches_gap is None else int(record.cap_phase_ceiling_matches_gap)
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
        tie_policy_counts = Counter(r.upper_endpoint_tie_policy or "-" for r in active)
        return_counts = Counter(r.return_class or "-" for r in active)
        endpoint_summary = ", ".join(f"`{key}`={value}" for key, value in endpoint_counts.most_common()) or "-"
        tie_policy_summary = ", ".join(f"`{key}`={value}" for key, value in tie_policy_counts.most_common()) or "-"
        return_summary = ", ".join(f"`{key}`={value}" for key, value in return_counts.most_common()) or "-"
        print(f"- endpoint sources: {endpoint_summary}")
        print(f"- endpoint tie policy: {tie_policy_summary}")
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
        right_branch = sum(int(r.prefix_q_above_beta is True) for r in active)
        left_branch = sum(int(r.prefix_q_below_alpha is True) for r in active)
        outside_branch = sum(int(r.prefix_q_outside_interval is True) for r in active)
        print(
            "- singleton branch audit: "
            f"outside={outside_branch}/{len(active)}, right={right_branch}, left={left_branch}"
        )
        sign_pass = sum(int(r.cap_phase_numerator_positive is True) for r in active)
        singleton_range = sum(int(r.cap_singleton_range_pass is True) for r in active)
        height_gaps = [
            r.cap_contact_height_gap_over_ab_floor for r in active if r.cap_contact_height_gap_over_ab_floor is not None
        ]
        print(
            "- range/sign audit: "
            f"P>0={sign_pass}/{len(active)}, singleton_range={singleton_range}/{len(active)}, "
            f"height_gap={finite_profile(height_gaps)}"
        )
        height_divisible = sum(int(r.cap_contact_height_divisible is True) for r in active)
        height_gap_positive = sum(int(r.cap_contact_height_gap_positive is True) for r in active)
        above_bad_t_max = sum(int(r.cap_contact_above_bad_t_max is True) for r in active)
        bad_t_counts = [float(r.cap_bad_t_count) for r in active if r.cap_bad_t_count is not None]
        bad_t_gap_bits = [
            log2_int_or_zero(r.cap_contact_bad_t_gap)
            for r in active
            if r.cap_contact_bad_t_gap is not None and r.cap_contact_bad_t_gap > 0
        ]
        print(
            "- finite bad-branch audit: "
            f"height_integral={height_divisible}/{len(active)}, "
            f"Dq-rho>0={height_gap_positive}/{len(active)}, "
            f"q>bad_max={above_bad_t_max}/{len(active)}, "
            f"bad_t_count={finite_profile(bad_t_counts)}, "
            f"gap_bits={finite_profile(bad_t_gap_bits)}"
        )
        harmful_counts = [float(r.cap_harmful_q_count) for r in active if r.cap_harmful_q_count is not None]
        harmful_count_matches = sum(int(r.cap_harmful_counts_match is True) for r in active)
        prefix_in_harmful = sum(int(r.prefix_q_in_harmful_middle is True) for r in active)
        uncertified_bad = [float(r.uncertified_bad_h_count) for r in active if r.uncertified_bad_h_count is not None]
        print(
            "- harmful middle H audit: "
            f"count={finite_profile(harmful_counts)}, "
            f"q/t_match={harmful_count_matches}/{len(active)}, "
            f"prefix_in_H={prefix_in_harmful}/{len(active)}, "
            f"uncertified={finite_profile(uncertified_bad)}"
        )
        h_status_counts = Counter(r.harmful_middle_status or "-" for r in active)
        h_route_counts = Counter(r.harmful_middle_route or "-" for r in active)
        h_status_summary = ", ".join(f"`{key}`={value}" for key, value in h_status_counts.most_common()) or "-"
        h_route_summary = ", ".join(f"`{key}`={value}" for key, value in h_route_counts.most_common()) or "-"
        print(f"- harmful middle status: {h_status_summary}")
        print(f"- harmful route labels: {h_route_summary}")
        selector_scope_counts = Counter(r.selector_scope_status or "-" for r in active)
        selector_status_counts = Counter(r.selector_certificate_status or "-" for r in active)
        selector_route_counts = Counter(r.selector_strict_route or "-" for r in active)
        selector_scope_summary = (
            ", ".join(f"`{key}`={value}" for key, value in selector_scope_counts.most_common()) or "-"
        )
        selector_status_summary = (
            ", ".join(f"`{key}`={value}" for key, value in selector_status_counts.most_common()) or "-"
        )
        selector_route_summary = (
            ", ".join(f"`{key}`={value}" for key, value in selector_route_counts.most_common()) or "-"
        )
        print(f"- selector scope: {selector_scope_summary}")
        print(f"- selector certificate status: {selector_status_summary}")
        print(f"- selector strict routes: {selector_route_summary}")
        p_cert = sum(int(r.cap_phase_p_interval_pass is True) for r in active)
        p_zero = sum(int(r.cap_phase_p_zero_bucket is True) for r in active)
        p_top = sum(int(r.cap_phase_p_top_bucket is True) for r in active)
        print(f"- P-side interval certificates: pass={p_cert}/{len(active)}, zero_bucket={p_zero}, top_bucket={p_top}")
        beta_pass = sum(int(r.beta_high_block_formula_pass is True) for r in active)
        beta_mismatch = sum(
            int(r.beta_high_block_mismatch is not None and r.beta_high_block_mismatch != 0) for r in active
        )
        print(f"- beta high-block formula: pass={beta_pass}/{len(active)}, mismatch={beta_mismatch}")
        beta_corrected_pass = sum(int(r.beta_corrected_high_block_formula_pass is True) for r in active)
        beta_below_prefix = sum(int(r.beta_corrected_below_prefix_q is True) for r in active)
        print(
            "- corrected beta carry: "
            f"pass={beta_corrected_pass}/{len(active)}, beta<prefix_q={beta_below_prefix}/{len(active)}"
        )
        endpoint_floor_safe = sum(int(r.upper_endpoint_floor_safe_all is True) for r in active)
        alpha_cap_ok = sum(int(r.alpha_le_cap_floor is True) for r in active)
        floor_residual_bits = [
            log2_int_or_zero(r.upper_endpoint_min_floor_residual)
            for r in active
            if r.upper_endpoint_min_floor_residual is not None and r.upper_endpoint_min_floor_residual > 0
        ]
        cap_remainders = [
            log2_int_or_zero(r.cap_endpoint_remainder)
            for r in active
            if r.cap_endpoint_remainder is not None and r.cap_endpoint_remainder > 0
        ]
        true_min_counts = Counter(r.upper_endpoint_true_min_source or "-" for r in active)
        true_min_summary = ", ".join(f"`{key}`={value}" for key, value in true_min_counts.most_common(5)) or "-"
        print(
            "- D1 endpoint floor audit: "
            f"all_safe={endpoint_floor_safe}/{len(active)}, "
            f"alpha<=cap_floor={alpha_cap_ok}/{len(active)}, "
            f"min_residual_bits={finite_profile(floor_residual_bits)}, "
            f"cap_remainder_bits={finite_profile(cap_remainders)}, "
            f"true_min={true_min_summary}"
        )
        cap_in_suffix = sum(int(r.cap_endpoint_in_suffix_window is True) for r in active)
        suffix_offsets = [
            float(r.cap_endpoint_suffix_offset) for r in active if r.cap_endpoint_suffix_offset is not None
        ]
        print(
            "- cap endpoint suffix-window audit: "
            f"in_window={cap_in_suffix}/{len(active)}, offset={finite_profile(suffix_offsets)}"
        )
        q_residue_counts = Counter(r.prefix_q_mod_residue for r in active if r.prefix_q_mod_residue is not None)
        q_match = sum(int(r.prefix_q_residue_matches_gap_beta is True) for r in active)
        if q_residue_counts:
            q_summary = ", ".join(f"`{key}`={value}" for key, value in q_residue_counts.most_common(5))
            print(f"- prefix-q residues: {q_summary}; gap+beta matches={q_match}/{len(active)}")
        slack_bits = [r.cap_phase_room_slack_bits for r in active if r.cap_phase_room_slack_bits is not None]
        if slack_bits:
            print(f"- cap phase room slack bits profile: {finite_profile(slack_bits)}")
        separations = [
            r.best_forced_new_fiber_separation for r in active if r.best_forced_new_fiber_separation is not None
        ]
        if separations:
            print(f"- best forced new-fiber separation profile: {finite_profile(separations)}")

    if records_csv is not None:
        print()
        print(f"records csv: `{records_csv}`")
    if selector_certificates_csv is not None:
        print(f"selector certificates csv: `{selector_certificates_csv}`")
    if endpoint_audits_csv is not None:
        print(f"endpoint audits csv: `{endpoint_audits_csv}`")
    if constraint_audits_csv is not None:
        print(f"constraint audits csv: `{constraint_audits_csv}`")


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
    parser.add_argument(
        "--mutation-region",
        choices=("local", "prefix", "suffix", "all"),
        default="local",
        help="Restrict fixed-row swap mutations to a region.",
    )
    parser.add_argument("--rotation-stride", type=int, default=0)
    parser.add_argument("--random-seed", type=int, default=20260620)
    parser.add_argument("--floor-gate", type=float, default=0.15)
    parser.add_argument("--centered-scaled-gate", type=float, default=10.0)
    parser.add_argument("--hard-band-width-factor", type=float, default=3.0)
    parser.add_argument("--l5b-band-upper", type=float, default=0.25)
    parser.add_argument("--l5b-c0", type=float, default=0.01)
    parser.add_argument(
        "--exact-centered-slack",
        type=float,
        default=20.0,
        help="Only build exact active cells when nG is within this multiple of the centered gate.",
    )
    parser.add_argument("--no-contact-scan", action="store_true")
    parser.add_argument(
        "--accept-floor-certified-ties",
        action="store_true",
        help=(
            "Treat cap/non-cap upper-source ties as theorem-scope when the "
            "selected integer upper endpoint equals the cap endpoint floor."
        ),
    )
    parser.add_argument("--progress-every", type=int, default=25)
    parser.add_argument("--frontier-size", type=int, default=64)
    parser.add_argument(
        "--frontier-mode",
        choices=("residue", "cap-window", "collapse-window", "absorber-window"),
        default="residue",
    )
    parser.add_argument("--target-kappa", type=float, default=10.0)
    parser.add_argument("--top", type=int, default=16)
    parser.add_argument("--records-csv", type=Path)
    parser.add_argument("--selector-certificates-csv", type=Path)
    parser.add_argument("--endpoint-audits-csv", type=Path)
    parser.add_argument("--constraint-audits-csv", type=Path)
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
    if args.target_kappa <= 0:
        raise SystemExit("--target-kappa must be positive")
    if args.local_radius < 0 or args.rotation_stride < 0:
        raise SystemExit("radius and rotation stride must be nonnegative")
    if args.centered_scaled_gate <= 0 or args.hard_band_width_factor <= 0:
        raise SystemExit("gate constants must be positive")
    if args.l5b_band_upper <= 0 or args.l5b_c0 <= 0:
        raise SystemExit("L5B constants must be positive")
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
            mutation_region=args.mutation_region,
            rotation_stride=args.rotation_stride,
            random_seed=args.random_seed,
            floor_gate=args.floor_gate,
            centered_scaled_gate=args.centered_scaled_gate,
            hard_band_width_factor=args.hard_band_width_factor,
            exact_centered_slack=args.exact_centered_slack,
            contact_scan=not args.no_contact_scan,
            accept_floor_certified_ties=args.accept_floor_certified_ties,
            l5b_band_upper=args.l5b_band_upper,
            l5b_c0=args.l5b_c0,
            progress_every=args.progress_every,
            frontier_size=args.frontier_size,
            frontier_mode=args.frontier_mode,
            target_kappa=args.target_kappa,
        )
        summaries.append(summary)
        records.extend(row_records)
    record_tuple = tuple(
        trim_frontier(
            records,
            limit=args.frontier_size,
            mode=args.frontier_mode,
            target_kappa=args.target_kappa,
        )
    )
    if args.records_csv is not None:
        write_records_csv(args.records_csv, record_tuple)
    if args.selector_certificates_csv is not None:
        write_selector_certificates_csv(args.selector_certificates_csv, record_tuple)
    if args.endpoint_audits_csv is not None:
        write_endpoint_audits_csv(args.endpoint_audits_csv, record_tuple)
    if args.constraint_audits_csv is not None:
        write_constraint_audits_csv(args.constraint_audits_csv, record_tuple)
    print_report(
        tuple(summaries),
        record_tuple,
        top=args.top,
        records_csv=args.records_csv,
        selector_certificates_csv=args.selector_certificates_csv,
        endpoint_audits_csv=args.endpoint_audits_csv,
        constraint_audits_csv=args.constraint_audits_csv,
    )


if __name__ == "__main__":
    main()
