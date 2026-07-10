#!/usr/bin/env python3
"""Collect near-failures for aperiodic geometric dominance.

The target inequality is

    G(theta) = sum_{Delta_t>=2} theta^t
             - 2 sum_{Delta_t=0, 0<t<u} theta^t > 0.

This probe records aperiodic mixed cases with full path diagnostics.  It is
designed for early stopping: accepted records stream to CSV and best-so-far
updates stream to JSONL during the run.
"""

from __future__ import annotations

import argparse
import csv
import heapq
import json
import random
import time
from dataclasses import asdict, dataclass
from datetime import date
from math import comb, gcd
from pathlib import Path
from typing import Iterable, TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_local_ladder_adversarial_sampling import (  # noqa: E402
    GENERATORS,
    canonical_rotation,
    choose_mode,
)
from tools.probe_local_ladder_barrier_coords import audit_necklace, iter_rows  # noqa: E402
from tools.probe_local_ladder_chain_charging import (  # noqa: E402
    all_necklaces,
    balanced_canonical,
    compute_profile,
)


@dataclass(frozen=True)
class NearFailureRecord:
    source: str
    mode: str
    ordinal: int
    attempts: int
    u: int
    z: int
    theta: float
    g: tuple[int, ...]
    q: int
    r: int
    geo_margin: float
    crude_active_margin: float
    exact_margin: float
    g_at_1: int
    g_derivative_at_1: int
    delta_path: tuple[int, ...]
    d_path: tuple[int, ...]
    c_skeleton: tuple[int, ...]
    e_defect: tuple[int, ...]
    e_cumulative: tuple[int, ...]
    e_positive_set: tuple[int, ...]
    e_max: int
    is_binary_e: bool
    active_intervals: tuple[tuple[int, int], ...]
    active_interval_lengths: tuple[int, ...]
    active_start_offsets: tuple[int, ...]
    active_end_offsets: tuple[int, ...]
    n_active_intervals: int
    n_isolated_spikes: int
    n_terminal_intervals: int
    n_initial_intervals: int
    endpoint_jump_lhs: float
    endpoint_debt_rhs: float
    corridor_lengths: tuple[int, ...]
    corridor_occupancies: tuple[tuple[int, ...], ...]
    corridor_b_coeffs: tuple[float, ...]
    corridor_weighted_b_terms: tuple[float, ...]
    rooted_suffix_values: tuple[float, ...]
    rooted_suffix_min: float
    rooted_suffix_argmin: int
    rooted_suffix_negative_count: int
    rooted_suffix_all_positive: bool
    active_corridor_lengths: tuple[int, ...]
    n_active_corridors: int
    n_terminal_full_active_corridors: int
    all_active_corridors_terminal_full: bool
    n_nonempty_corridors: int
    terminal_full_all_active: bool
    short_corridor_deficit: float
    long_corridor_surplus: float
    tau: int
    tau_gcd: int
    orbit_base_constants: tuple[int, ...]
    orbit_constant_sum: int
    orbit_constant_min: int
    orbit_constant_max: int
    orbit_constant_spread: int
    orbit_constant_nearest_period: int | None
    orbit_constant_nearest_period_distance: int | None
    orbit_c_sums: tuple[int, ...]
    orbit_walk_mins: tuple[int, ...]
    orbit_walk_maxs: tuple[int, ...]
    orbit_walks: tuple[tuple[int, ...], ...]
    orbit_constants_all_equal: bool
    cohomology_residual_max: int
    c_nearest_period: int | None
    c_nearest_period_distance: int | None
    orbit_minimal_k: tuple[int, ...]
    orbit_minimal_sum_k: int
    orbit_minimal_z0: int
    orbit_minimal_theta0: float
    orbit_minimal_theta_from_k: float
    min_primitive_sum_k: int | None
    min_primitive_theta: float | None
    min_primitive_g_theta: float | None
    smaller_k_total: int
    smaller_k_primitive_count: int
    smaller_k_positive_multiplier_count: int
    smaller_k_primitive_positive_count: int
    smaller_k_examples: tuple[dict[str, object], ...]
    k_simplex_enumeration_skipped: bool
    zero_set: tuple[int, ...]
    active_set: tuple[int, ...]
    neutral_set: tuple[int, ...]
    zero_returns: tuple[int, ...]
    n_negative_blocks: int
    min_block_c: float
    nearest_period: int | None
    nearest_period_distance: int | None


def _lambda_value(u: int, z: int) -> float:
    return (2 ** (u + z)) / (3**u)


def _period_distance(g: tuple[int, ...], period: int) -> int:
    return sum(1 for index, value in enumerate(g) if value != g[index % period])


def nearest_period_signature(g: tuple[int, ...]) -> tuple[int | None, int | None]:
    u = len(g)
    candidates = [period for period in range(1, u) if u % period == 0]
    if not candidates:
        return None, None
    period = min(candidates, key=lambda item: (_period_distance(g, item), item))
    return period, _period_distance(g, period)


def is_aperiodic_word(g: tuple[int, ...]) -> bool:
    period, distance = nearest_period_signature(g)
    return period is None or distance != 0


def compositions(total: int, parts: int) -> Iterable[tuple[int, ...]]:
    if parts == 0:
        if total == 0:
            yield ()
        return
    if parts == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for rest in compositions(total - first, parts - 1):
            yield (first, *rest)


def corridor_defect_paths(delta: list[int], zero_returns: tuple[int, ...]) -> tuple[
    tuple[int, ...],
    tuple[int, ...],
    tuple[int, ...],
    tuple[int, ...],
    tuple[int, ...],
]:
    """Return d, corridor skeleton c, defect e, cumulative E, and E-positive sites.

    The step arrays are indexed by ``t=0..u-1``.  The cumulative array is
    indexed by sites ``t=0..u-1`` and equals ``sum_{s<t} e_s``.
    """
    u = len(delta) + 1
    delta_bridge = [0] + delta + [0]
    d_path = tuple(delta_bridge[t + 1] - delta_bridge[t] for t in range(u))
    c_values = [0] * u
    for start, end in zip(zero_returns[:-1], zero_returns[1:], strict=True):
        c_values[start] += 1
        c_values[end - 1] -= 1
    c_skeleton = tuple(c_values)
    e_defect = tuple(d_value - c_value for d_value, c_value in zip(d_path, c_skeleton, strict=True))
    running = 0
    e_cumulative: list[int] = []
    for t in range(u):
        e_cumulative.append(running)
        running += e_defect[t]
    e_cumulative_tuple = tuple(e_cumulative)
    e_positive_set = tuple(t for t in range(1, u) if e_cumulative_tuple[t] >= 1)
    return d_path, c_skeleton, e_defect, e_cumulative_tuple, e_positive_set


def _positive_intervals(values: tuple[int, ...]) -> tuple[tuple[int, int], ...]:
    intervals: list[tuple[int, int]] = []
    start: int | None = None
    for index in range(1, len(values)):
        if values[index] >= 1 and start is None:
            start = index
        elif values[index] < 1 and start is not None:
            intervals.append((start, index))
            start = None
    if start is not None:
        intervals.append((start, len(values)))
    return tuple(intervals)


def _containing_zero_interval(interval: tuple[int, int], zero_returns: tuple[int, ...]) -> tuple[int, int]:
    start, end = interval
    for left, right in zip(zero_returns[:-1], zero_returns[1:], strict=True):
        if left < start and end <= right:
            return left, right
    raise ValueError(f"positive E interval {interval} is not inside a zero-return interval")


def interval_features(
    *,
    e_cumulative: tuple[int, ...],
    zero_returns: tuple[int, ...],
    theta: float,
) -> tuple[
    int,
    bool,
    tuple[tuple[int, int], ...],
    tuple[int, ...],
    tuple[int, ...],
    tuple[int, ...],
    int,
    int,
    int,
    int,
    float,
    float,
]:
    e_max = max(e_cumulative, default=0)
    is_binary_e = e_max <= 1
    intervals = _positive_intervals(e_cumulative)
    lengths = tuple(end - start for start, end in intervals)
    containing = [_containing_zero_interval(interval, zero_returns) for interval in intervals]
    start_offsets = tuple(start - left for (start, _end), (left, _right) in zip(intervals, containing, strict=True))
    end_offsets = tuple(right - end for (_start, end), (_left, right) in zip(intervals, containing, strict=True))
    n_isolated = sum(1 for length in lengths if length == 1)
    n_terminal = sum(1 for offset in end_offsets if offset == 0)
    n_initial = sum(1 for offset in start_offsets if offset == 1)
    endpoint_jump_lhs = sum(theta**end - theta**start for start, end in intervals)
    endpoint_debt_rhs = 2.0 * (theta - 1.0) * sum(theta**zero for zero in zero_returns[1:-1])
    return (
        e_max,
        is_binary_e,
        intervals,
        lengths,
        start_offsets,
        end_offsets,
        len(intervals),
        n_isolated,
        n_terminal,
        n_initial,
        endpoint_jump_lhs,
        endpoint_debt_rhs,
    )


def corridor_block_features(
    *,
    e_cumulative: tuple[int, ...],
    zero_returns: tuple[int, ...],
    theta: float,
) -> tuple[
    tuple[int, ...],
    tuple[tuple[int, ...], ...],
    tuple[float, ...],
    tuple[float, ...],
    tuple[int, ...],
    int,
    int,
    bool,
    int,
    bool,
    float,
    float,
]:
    lengths: list[int] = []
    occupancies: list[tuple[int, ...]] = []
    b_coeffs: list[float] = []
    weighted_terms: list[float] = []
    active_lengths: list[int] = []
    n_terminal_full = 0
    short_deficit = 0.0
    long_surplus = 0.0
    n_nonempty = 0
    terminal_full_all_active = True
    for index, (left, right) in enumerate(zip(zero_returns[:-1], zero_returns[1:], strict=True)):
        length = right - left
        occupancy = tuple(offset for offset in range(1, length) if e_cumulative[left + offset] >= 1)
        full_occupancy = tuple(range(1, length))
        active_sum = sum(theta**offset for offset in occupancy)
        b_coeff = active_sum - (2.0 if index >= 1 else 0.0)
        weighted = (theta**left) * b_coeff
        lengths.append(length)
        occupancies.append(occupancy)
        b_coeffs.append(b_coeff)
        weighted_terms.append(weighted)
        if length >= 2:
            n_nonempty += 1
            terminal_full_all_active = terminal_full_all_active and occupancy == full_occupancy
        if occupancy:
            active_lengths.append(length)
            if occupancy == full_occupancy:
                n_terminal_full += 1
        if weighted < 0.0:
            short_deficit += -weighted
        elif weighted > 0.0:
            long_surplus += weighted
    n_active = len(active_lengths)
    return (
        tuple(lengths),
        tuple(occupancies),
        tuple(b_coeffs),
        tuple(weighted_terms),
        tuple(active_lengths),
        n_active,
        n_terminal_full,
        n_active == n_terminal_full,
        n_nonempty,
        terminal_full_all_active,
        short_deficit,
        long_surplus,
    )


def rooted_suffix_features(weighted_terms: tuple[float, ...]) -> tuple[tuple[float, ...], float, int, int, bool]:
    if not weighted_terms:
        return (), 0.0, 0, 0, True
    root = weighted_terms[0]
    suffix_values: list[float] = []
    for cut in range(1, len(weighted_terms) + 1):
        suffix_values.append(root + sum(weighted_terms[cut:]))
    if not suffix_values:
        suffix_values.append(root)
    min_value = min(suffix_values)
    argmin = min(index + 1 for index, value in enumerate(suffix_values) if value == min_value)
    negative_count = sum(1 for value in suffix_values if value <= 1e-10)
    return tuple(suffix_values), min_value, argmin, negative_count, negative_count == 0


def cohomology_orbit_features(
    *,
    g: tuple[int, ...],
    q: int,
    r: int,
    c_skeleton: tuple[int, ...],
) -> tuple[
    int,
    int,
    tuple[int, ...],
    tuple[int, ...],
    tuple[int, ...],
    tuple[int, ...],
    tuple[tuple[int, ...], ...],
    bool,
    int,
]:
    u = len(g)
    tau = (r - q) % u
    tau_gcd = gcd(tau, u)
    base_constants: list[int] = []
    c_sums: list[int] = []
    walk_mins: list[int] = []
    walk_maxs: list[int] = []
    walks: list[tuple[int, ...]] = []
    residuals: list[int] = []
    for rho in range(tau_gcd):
        index = rho
        seen: set[int] = set()
        running = 0
        walk = [0]
        c_sum = 0
        base_constants.append(g[rho])
        while index not in seen:
            seen.add(index)
            c_value = c_skeleton[(index - q) % u]
            c_sum += c_value
            running += 2 * c_value
            walk.append(running)
            residuals.append(abs(g[index] - g[(index + tau) % u] - 2 * c_value))
            index = (index + tau) % u
        c_sums.append(c_sum)
        walk_mins.append(min(walk))
        walk_maxs.append(max(walk))
        walks.append(tuple(walk))
    return (
        tau,
        tau_gcd,
        tuple(base_constants),
        tuple(c_sums),
        tuple(walk_mins),
        tuple(walk_maxs),
        tuple(walks),
        len(set(base_constants)) <= 1,
        max(residuals, default=0),
    )


def _orbit_indices(u: int, tau: int, tau_gcd: int) -> tuple[tuple[int, ...], ...]:
    orbits: list[tuple[int, ...]] = []
    for rho in range(tau_gcd):
        index = rho
        seen: set[int] = set()
        orbit: list[int] = []
        while index not in seen:
            seen.add(index)
            orbit.append(index)
            index = (index + tau) % u
        orbits.append(tuple(orbit))
    return tuple(orbits)


def _geo_value(theta: float, active_set: tuple[int, ...], zero_set: tuple[int, ...]) -> float:
    return sum(theta**t for t in active_set) - 2.0 * sum(theta**t for t in zero_set)


def orbit_minimal_lift_features(  # noqa: C901
    *,
    g: tuple[int, ...],
    active_set: tuple[int, ...],
    zero_set: tuple[int, ...],
    theta: float,
    tau: int,
    tau_gcd: int,
    terminal_full_all_active: bool,
) -> tuple[
    tuple[int, ...],
    int,
    int,
    float,
    float,
    int | None,
    float | None,
    float | None,
    int,
    int,
    int,
    int,
    tuple[dict[str, object], ...],
    bool,
]:
    u = len(g)
    z = sum(g)
    orbits = _orbit_indices(u, tau, tau_gcd)
    orbit_minimal_k = tuple(min(g[index] for index in orbit) for orbit in orbits)
    sum_k = sum(orbit_minimal_k)
    orbit_length = u // tau_gcd
    z0 = z - orbit_length * sum_k
    theta0 = _lambda_value(u, z0) ** (1.0 / u)
    theta_from_k = theta0 * (2.0 ** (sum_k / tau_gcd))
    if not terminal_full_all_active:
        return (
            orbit_minimal_k,
            sum_k,
            z0,
            theta0,
            theta_from_k,
            None,
            None,
            None,
            0,
            0,
            0,
            0,
            (),
            False,
        )

    minimal_profile = [0] * u
    for orbit_index, orbit in enumerate(orbits):
        k_value = orbit_minimal_k[orbit_index]
        for index in orbit:
            minimal_profile[index] = g[index] - k_value

    min_primitive_sum: int | None = None
    min_primitive_theta: float | None = None
    min_primitive_g_theta: float | None = None
    smaller_total = 0
    smaller_primitive = 0
    smaller_positive = 0
    smaller_primitive_positive = 0
    examples: list[dict[str, object]] = []
    simplex_size = comb(sum_k + tau_gcd, tau_gcd)
    max_simplex_size = 200_000
    if simplex_size > max_simplex_size:
        return (
            orbit_minimal_k,
            sum_k,
            z0,
            theta0,
            theta_from_k,
            None,
            None,
            None,
            0,
            0,
            0,
            0,
            (),
            True,
        )
    for candidate_sum in range(sum_k + 1):
        for candidate_k in compositions(candidate_sum, tau_gcd):
            candidate = list(minimal_profile)
            for orbit_index, orbit in enumerate(orbits):
                k_value = candidate_k[orbit_index]
                for index in orbit:
                    candidate[index] += k_value
            candidate_tuple = tuple(candidate)
            candidate_z = sum(candidate_tuple)
            candidate_theta = _lambda_value(u, candidate_z) ** (1.0 / u)
            candidate_g_theta = _geo_value(candidate_theta, active_set, zero_set)
            primitive = is_aperiodic_word(candidate_tuple)
            positive = _lambda_value(u, candidate_z) > 1.0
            if primitive and min_primitive_sum is None:
                min_primitive_sum = candidate_sum
                min_primitive_theta = candidate_theta
                min_primitive_g_theta = candidate_g_theta
            if candidate_sum < sum_k:
                smaller_total += 1
                smaller_primitive += primitive
                smaller_positive += positive
                smaller_primitive_positive += primitive and positive
                if len(examples) < 8:
                    examples.append(
                        {
                            "K": list(candidate_k),
                            "g": list(candidate_tuple),
                            "primitive": primitive,
                            "positive_multiplier": positive,
                            "theta": candidate_theta,
                            "G_theta": candidate_g_theta,
                        }
                    )
    return (
        orbit_minimal_k,
        sum_k,
        z0,
        theta0,
        theta_from_k,
        min_primitive_sum,
        min_primitive_theta,
        min_primitive_g_theta,
        smaller_total,
        smaller_primitive,
        smaller_positive,
        smaller_primitive_positive,
        tuple(examples),
        False,
    )


def build_record(
    *,
    source: str,
    mode: str,
    ordinal: int,
    attempts: int,
    g: tuple[int, ...],
) -> NearFailureRecord | None:
    audit = audit_necklace(g)
    if not audit.is_aperiodic:
        return None
    if audit.g == balanced_canonical(len(g), sum(g)):
        return None
    if len(audit.zero_returns) <= 2:
        return None
    delta, _weights, _pq, _pr = compute_profile(g, audit.q, audit.r)
    if not any(value >= 2 for value in delta):
        return None
    u = len(g)
    z = sum(g)
    period, distance = nearest_period_signature(g)
    delta_path = tuple([0] + delta)
    d_path, c_skeleton, e_defect, e_cumulative, e_positive_set = corridor_defect_paths(delta, audit.zero_returns)
    theta_value = _lambda_value(u, z) ** (1.0 / u)
    interval_data = interval_features(
        e_cumulative=e_cumulative,
        zero_returns=audit.zero_returns,
        theta=theta_value,
    )
    (
        e_max,
        is_binary_e,
        active_intervals,
        active_interval_lengths,
        active_start_offsets,
        active_end_offsets,
        n_active_intervals,
        n_isolated_spikes,
        n_terminal_intervals,
        n_initial_intervals,
        endpoint_jump_lhs,
        endpoint_debt_rhs,
    ) = interval_data
    corridor_data = corridor_block_features(
        e_cumulative=e_cumulative,
        zero_returns=audit.zero_returns,
        theta=theta_value,
    )
    (
        corridor_lengths,
        corridor_occupancies,
        corridor_b_coeffs,
        corridor_weighted_b_terms,
        active_corridor_lengths,
        n_active_corridors,
        n_terminal_full_active_corridors,
        all_active_corridors_terminal_full,
        n_nonempty_corridors,
        terminal_full_all_active,
        short_corridor_deficit,
        long_corridor_surplus,
    ) = corridor_data
    terminal_full_all_active = terminal_full_all_active and is_binary_e
    suffix_values, suffix_min, suffix_argmin, suffix_negative_count, suffix_all_positive = rooted_suffix_features(
        corridor_weighted_b_terms
    )
    orbit_data = cohomology_orbit_features(
        g=g,
        q=audit.q,
        r=audit.r,
        c_skeleton=c_skeleton,
    )
    (
        tau,
        tau_gcd,
        orbit_base_constants,
        orbit_c_sums,
        orbit_walk_mins,
        orbit_walk_maxs,
        orbit_walks,
        orbit_constants_all_equal,
        cohomology_residual_max,
    ) = orbit_data
    orbit_constant_period, orbit_constant_period_distance = nearest_period_signature(orbit_base_constants)
    c_period, c_period_distance = nearest_period_signature(c_skeleton)
    zero_set = tuple(t for t in range(1, u) if delta[t - 1] == 0)
    active_set = tuple(t for t in range(1, u) if delta[t - 1] >= 2)
    lift_data = orbit_minimal_lift_features(
        g=g,
        active_set=active_set,
        zero_set=zero_set,
        theta=theta_value,
        tau=tau,
        tau_gcd=tau_gcd,
        terminal_full_all_active=terminal_full_all_active,
    )
    (
        orbit_minimal_k,
        orbit_minimal_sum_k,
        orbit_minimal_z0,
        orbit_minimal_theta0,
        orbit_minimal_theta_from_k,
        min_primitive_sum_k,
        min_primitive_theta,
        min_primitive_g_theta,
        smaller_k_total,
        smaller_k_primitive_count,
        smaller_k_positive_multiplier_count,
        smaller_k_primitive_positive_count,
        smaller_k_examples,
        k_simplex_enumeration_skipped,
    ) = lift_data
    return NearFailureRecord(
        source=source,
        mode=mode,
        ordinal=ordinal,
        attempts=attempts,
        u=u,
        z=z,
        theta=theta_value,
        g=g,
        q=audit.q,
        r=audit.r,
        geo_margin=audit.geo_margin,
        crude_active_margin=audit.crude_active_margin,
        exact_margin=audit.margin,
        g_at_1=audit.geo_poly_at_1,
        g_derivative_at_1=audit.geo_poly_derivative_at_1,
        delta_path=delta_path,
        d_path=d_path,
        c_skeleton=c_skeleton,
        e_defect=e_defect,
        e_cumulative=e_cumulative,
        e_positive_set=e_positive_set,
        e_max=e_max,
        is_binary_e=is_binary_e,
        active_intervals=active_intervals,
        active_interval_lengths=active_interval_lengths,
        active_start_offsets=active_start_offsets,
        active_end_offsets=active_end_offsets,
        n_active_intervals=n_active_intervals,
        n_isolated_spikes=n_isolated_spikes,
        n_terminal_intervals=n_terminal_intervals,
        n_initial_intervals=n_initial_intervals,
        endpoint_jump_lhs=endpoint_jump_lhs,
        endpoint_debt_rhs=endpoint_debt_rhs,
        corridor_lengths=corridor_lengths,
        corridor_occupancies=corridor_occupancies,
        corridor_b_coeffs=corridor_b_coeffs,
        corridor_weighted_b_terms=corridor_weighted_b_terms,
        rooted_suffix_values=suffix_values,
        rooted_suffix_min=suffix_min,
        rooted_suffix_argmin=suffix_argmin,
        rooted_suffix_negative_count=suffix_negative_count,
        rooted_suffix_all_positive=suffix_all_positive,
        active_corridor_lengths=active_corridor_lengths,
        n_active_corridors=n_active_corridors,
        n_terminal_full_active_corridors=n_terminal_full_active_corridors,
        all_active_corridors_terminal_full=all_active_corridors_terminal_full,
        n_nonempty_corridors=n_nonempty_corridors,
        terminal_full_all_active=terminal_full_all_active,
        short_corridor_deficit=short_corridor_deficit,
        long_corridor_surplus=long_corridor_surplus,
        tau=tau,
        tau_gcd=tau_gcd,
        orbit_base_constants=orbit_base_constants,
        orbit_constant_sum=sum(orbit_base_constants),
        orbit_constant_min=min(orbit_base_constants),
        orbit_constant_max=max(orbit_base_constants),
        orbit_constant_spread=max(orbit_base_constants) - min(orbit_base_constants),
        orbit_constant_nearest_period=orbit_constant_period,
        orbit_constant_nearest_period_distance=orbit_constant_period_distance,
        orbit_c_sums=orbit_c_sums,
        orbit_walk_mins=orbit_walk_mins,
        orbit_walk_maxs=orbit_walk_maxs,
        orbit_walks=orbit_walks,
        orbit_constants_all_equal=orbit_constants_all_equal,
        cohomology_residual_max=cohomology_residual_max,
        c_nearest_period=c_period,
        c_nearest_period_distance=c_period_distance,
        orbit_minimal_k=orbit_minimal_k,
        orbit_minimal_sum_k=orbit_minimal_sum_k,
        orbit_minimal_z0=orbit_minimal_z0,
        orbit_minimal_theta0=orbit_minimal_theta0,
        orbit_minimal_theta_from_k=orbit_minimal_theta_from_k,
        min_primitive_sum_k=min_primitive_sum_k,
        min_primitive_theta=min_primitive_theta,
        min_primitive_g_theta=min_primitive_g_theta,
        smaller_k_total=smaller_k_total,
        smaller_k_primitive_count=smaller_k_primitive_count,
        smaller_k_positive_multiplier_count=smaller_k_positive_multiplier_count,
        smaller_k_primitive_positive_count=smaller_k_primitive_positive_count,
        smaller_k_examples=smaller_k_examples,
        k_simplex_enumeration_skipped=k_simplex_enumeration_skipped,
        zero_set=zero_set,
        active_set=active_set,
        neutral_set=tuple(t for t in range(1, u) if delta[t - 1] == 1),
        zero_returns=audit.zero_returns,
        n_negative_blocks=audit.n_negative_blocks,
        min_block_c=audit.min_block_c,
        nearest_period=period,
        nearest_period_distance=distance,
    )


CSV_FIELDS = [
    "source",
    "mode",
    "ordinal",
    "attempts",
    "u",
    "z",
    "theta",
    "g",
    "q",
    "r",
    "G_theta",
    "crude_active_margin",
    "exact_margin",
    "G_at_1",
    "G_derivative_at_1",
    "delta_path",
    "d_path",
    "c_skeleton",
    "e_defect",
    "E_cumulative",
    "E_positive_set",
    "E_max",
    "is_binary_E",
    "active_intervals",
    "active_interval_lengths",
    "active_start_offsets",
    "active_end_offsets",
    "n_active_intervals",
    "n_isolated_spikes",
    "n_terminal_intervals",
    "n_initial_intervals",
    "endpoint_jump_lhs",
    "endpoint_debt_rhs",
    "corridor_lengths",
    "corridor_occupancies",
    "corridor_B_coeffs",
    "corridor_weighted_B_terms",
    "rooted_suffix_values",
    "rooted_suffix_min",
    "rooted_suffix_argmin",
    "rooted_suffix_negative_count",
    "rooted_suffix_all_positive",
    "active_corridor_lengths",
    "n_active_corridors",
    "n_terminal_full_active_corridors",
    "all_active_corridors_terminal_full",
    "n_nonempty_corridors",
    "terminal_full_all_active",
    "short_corridor_deficit",
    "long_corridor_surplus",
    "tau",
    "tau_gcd",
    "orbit_base_constants",
    "orbit_constant_sum",
    "orbit_constant_min",
    "orbit_constant_max",
    "orbit_constant_spread",
    "orbit_constant_nearest_period",
    "orbit_constant_nearest_period_distance",
    "orbit_c_sums",
    "orbit_walk_mins",
    "orbit_walk_maxs",
    "orbit_walks",
    "orbit_constants_all_equal",
    "cohomology_residual_max",
    "c_nearest_period",
    "c_nearest_period_distance",
    "orbit_minimal_K",
    "orbit_minimal_sum_K",
    "orbit_minimal_z0",
    "orbit_minimal_theta0",
    "orbit_minimal_theta_from_K",
    "min_primitive_sum_K",
    "min_primitive_theta",
    "min_primitive_G_theta",
    "smaller_K_total",
    "smaller_K_primitive_count",
    "smaller_K_positive_multiplier_count",
    "smaller_K_primitive_positive_count",
    "smaller_K_examples",
    "K_simplex_enumeration_skipped",
    "zero_set",
    "active_set",
    "neutral_set",
    "zero_returns",
    "n_negative_blocks",
    "min_block_C_norm",
    "nearest_period",
    "nearest_period_distance",
]


def record_to_row(record: NearFailureRecord) -> dict[str, object]:
    return {
        "source": record.source,
        "mode": record.mode,
        "ordinal": record.ordinal,
        "attempts": record.attempts,
        "u": record.u,
        "z": record.z,
        "theta": f"{record.theta:.17g}",
        "g": json.dumps(record.g),
        "q": record.q,
        "r": record.r,
        "G_theta": f"{record.geo_margin:.17g}",
        "crude_active_margin": f"{record.crude_active_margin:.17g}",
        "exact_margin": f"{record.exact_margin:.17g}",
        "G_at_1": record.g_at_1,
        "G_derivative_at_1": record.g_derivative_at_1,
        "delta_path": json.dumps(record.delta_path),
        "d_path": json.dumps(record.d_path),
        "c_skeleton": json.dumps(record.c_skeleton),
        "e_defect": json.dumps(record.e_defect),
        "E_cumulative": json.dumps(record.e_cumulative),
        "E_positive_set": json.dumps(record.e_positive_set),
        "E_max": record.e_max,
        "is_binary_E": record.is_binary_e,
        "active_intervals": json.dumps(record.active_intervals),
        "active_interval_lengths": json.dumps(record.active_interval_lengths),
        "active_start_offsets": json.dumps(record.active_start_offsets),
        "active_end_offsets": json.dumps(record.active_end_offsets),
        "n_active_intervals": record.n_active_intervals,
        "n_isolated_spikes": record.n_isolated_spikes,
        "n_terminal_intervals": record.n_terminal_intervals,
        "n_initial_intervals": record.n_initial_intervals,
        "endpoint_jump_lhs": f"{record.endpoint_jump_lhs:.17g}",
        "endpoint_debt_rhs": f"{record.endpoint_debt_rhs:.17g}",
        "corridor_lengths": json.dumps(record.corridor_lengths),
        "corridor_occupancies": json.dumps(record.corridor_occupancies),
        "corridor_B_coeffs": json.dumps(record.corridor_b_coeffs),
        "corridor_weighted_B_terms": json.dumps(record.corridor_weighted_b_terms),
        "rooted_suffix_values": json.dumps(record.rooted_suffix_values),
        "rooted_suffix_min": f"{record.rooted_suffix_min:.17g}",
        "rooted_suffix_argmin": record.rooted_suffix_argmin,
        "rooted_suffix_negative_count": record.rooted_suffix_negative_count,
        "rooted_suffix_all_positive": record.rooted_suffix_all_positive,
        "active_corridor_lengths": json.dumps(record.active_corridor_lengths),
        "n_active_corridors": record.n_active_corridors,
        "n_terminal_full_active_corridors": record.n_terminal_full_active_corridors,
        "all_active_corridors_terminal_full": record.all_active_corridors_terminal_full,
        "n_nonempty_corridors": record.n_nonempty_corridors,
        "terminal_full_all_active": record.terminal_full_all_active,
        "short_corridor_deficit": f"{record.short_corridor_deficit:.17g}",
        "long_corridor_surplus": f"{record.long_corridor_surplus:.17g}",
        "tau": record.tau,
        "tau_gcd": record.tau_gcd,
        "orbit_base_constants": json.dumps(record.orbit_base_constants),
        "orbit_constant_sum": record.orbit_constant_sum,
        "orbit_constant_min": record.orbit_constant_min,
        "orbit_constant_max": record.orbit_constant_max,
        "orbit_constant_spread": record.orbit_constant_spread,
        "orbit_constant_nearest_period": (
            "" if record.orbit_constant_nearest_period is None else record.orbit_constant_nearest_period
        ),
        "orbit_constant_nearest_period_distance": (
            ""
            if record.orbit_constant_nearest_period_distance is None
            else record.orbit_constant_nearest_period_distance
        ),
        "orbit_c_sums": json.dumps(record.orbit_c_sums),
        "orbit_walk_mins": json.dumps(record.orbit_walk_mins),
        "orbit_walk_maxs": json.dumps(record.orbit_walk_maxs),
        "orbit_walks": json.dumps(record.orbit_walks),
        "orbit_constants_all_equal": record.orbit_constants_all_equal,
        "cohomology_residual_max": record.cohomology_residual_max,
        "c_nearest_period": "" if record.c_nearest_period is None else record.c_nearest_period,
        "c_nearest_period_distance": (
            "" if record.c_nearest_period_distance is None else record.c_nearest_period_distance
        ),
        "orbit_minimal_K": json.dumps(record.orbit_minimal_k),
        "orbit_minimal_sum_K": record.orbit_minimal_sum_k,
        "orbit_minimal_z0": record.orbit_minimal_z0,
        "orbit_minimal_theta0": f"{record.orbit_minimal_theta0:.17g}",
        "orbit_minimal_theta_from_K": f"{record.orbit_minimal_theta_from_k:.17g}",
        "min_primitive_sum_K": "" if record.min_primitive_sum_k is None else record.min_primitive_sum_k,
        "min_primitive_theta": (
            "" if record.min_primitive_theta is None else f"{record.min_primitive_theta:.17g}"
        ),
        "min_primitive_G_theta": (
            "" if record.min_primitive_g_theta is None else f"{record.min_primitive_g_theta:.17g}"
        ),
        "smaller_K_total": record.smaller_k_total,
        "smaller_K_primitive_count": record.smaller_k_primitive_count,
        "smaller_K_positive_multiplier_count": record.smaller_k_positive_multiplier_count,
        "smaller_K_primitive_positive_count": record.smaller_k_primitive_positive_count,
        "smaller_K_examples": json.dumps(record.smaller_k_examples),
        "K_simplex_enumeration_skipped": record.k_simplex_enumeration_skipped,
        "zero_set": json.dumps(record.zero_set),
        "active_set": json.dumps(record.active_set),
        "neutral_set": json.dumps(record.neutral_set),
        "zero_returns": json.dumps(record.zero_returns),
        "n_negative_blocks": record.n_negative_blocks,
        "min_block_C_norm": f"{record.min_block_c:.17g}",
        "nearest_period": "" if record.nearest_period is None else record.nearest_period,
        "nearest_period_distance": (
            "" if record.nearest_period_distance is None else record.nearest_period_distance
        ),
    }


def iter_exhaustive(max_uz: int) -> Iterable[tuple[str, tuple[int, ...], int]]:
    ordinal = 0
    for meta in iter_rows(max_uz):
        u, z, *_rest = meta
        balanced = balanced_canonical(u, z)
        for g in all_necklaces(u, z):
            if g == balanced:
                continue
            ordinal += 1
            yield "exhaustive", g, ordinal


def iter_sampled(
    *,
    samples: int,
    seed: int,
    min_u: int,
    max_u: int,
    max_z_ratio: float,
    max_attempts_factor: int,
) -> Iterable[tuple[str, str, tuple[int, ...], int, int]]:
    rng = random.Random(seed)
    seen: set[tuple[int, ...]] = set()
    accepted = 0
    attempts = 0
    max_attempts = samples * max_attempts_factor
    while accepted < samples and attempts < max_attempts:
        attempts += 1
        mode = choose_mode(rng)
        g = GENERATORS[mode](rng, min_u, max_u, max_z_ratio)
        canonical = canonical_rotation(g)
        if canonical in seen:
            continue
        seen.add(canonical)
        accepted += 1
        yield "sample", mode, g, accepted, attempts


def write_best_update(path: Path, record: NearFailureRecord) -> None:
    with path.open("a") as handle:
        handle.write(json.dumps(asdict(record), default=list) + "\n")
        handle.flush()


def write_summary(
    records: list[NearFailureRecord],
    path: Path,
    *,
    elapsed: float,
    csv_path: Path,
    best_path: Path,
    accepted: int,
    attempts: int,
    geo_failures: int,
    crude_failures: int,
    exact_failures: int,
    g1_negative: int,
    gp1_negative: int,
    binary_e_count: int,
    e_max_hist: dict[int, int],
    terminal_full_all_active_count: int,
    terminal_full_unequal_orbit_constants: int,
    terminal_full_tau_gcd_hist: dict[int, int],
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    sorted_records = sorted(records, key=lambda record: record.geo_margin)
    lines = [
        "# Aperiodic Geometric Near-Failure Probe",
        "",
        f"Generated: {date.today()}",
        "",
        f"- accepted records: `{accepted}`",
        f"- attempts: `{attempts}`",
        f"- elapsed seconds: `{elapsed:.3f}`",
        f"- streaming CSV: `{csv_path}`",
        f"- best-so-far JSONL: `{best_path}`",
        "",
        "## Summary",
        "",
        f"- geometric dominance failures: `{geo_failures}`",
        f"- crude active repayment failures: `{crude_failures}`",
        f"- exact margin failures: `{exact_failures}`",
        f"- cases with `G(1) < 0`: `{g1_negative}`",
        f"- cases with `G'(1) < 0`: `{gp1_negative}`",
        f"- binary `E` cases: `{binary_e_count}`",
        f"- terminal-full all-active cases: `{terminal_full_all_active_count}`",
        f"- terminal-full all-active unequal orbit constants: `{terminal_full_unequal_orbit_constants}`",
        f"- terminal-full all-active `gcd(tau,u)` histogram: `{dict(sorted(terminal_full_tau_gcd_hist.items()))}`",
        f"- `E_max` histogram: `{dict(sorted(e_max_hist.items()))}`",
        "",
        "## Smallest G(theta)",
        "",
        "| rank | row | source | mode | G(theta) | G(1) | G'(1) | E_max | "
        "intervals | spikes | terminal | initial | nearest period | distance | g |",
        "|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|",
    ]
    for rank, record in enumerate(sorted_records[:20], start=1):
        lines.append(
            f"| {rank} | ({record.u},{record.z}) | {record.source} | {record.mode} | "
            f"{record.geo_margin:.17g} | {record.g_at_1} | {record.g_derivative_at_1} | "
            f"{record.e_max} | {record.n_active_intervals} | {record.n_isolated_spikes} | "
            f"{record.n_terminal_intervals} | {record.n_initial_intervals} | "
            f"{record.nearest_period} | {record.nearest_period_distance} | `{list(record.g)}` |"
        )
    if sorted_records:
        best = sorted_records[0]
        lines.extend(
            [
                "",
                "## Best Record Details",
                "",
                f"- row: `({best.u},{best.z})`",
                f"- g: `{list(best.g)}`",
                f"- theta: `{best.theta:.17g}`",
                f"- G(theta): `{best.geo_margin:.17g}`",
                f"- G(1): `{best.g_at_1}`",
                f"- G'(1): `{best.g_derivative_at_1}`",
                f"- delta path: `{list(best.delta_path)}`",
                f"- d path: `{list(best.d_path)}`",
                f"- corridor skeleton c: `{list(best.c_skeleton)}`",
                f"- active defect e: `{list(best.e_defect)}`",
                f"- cumulative E: `{list(best.e_cumulative)}`",
                f"- E-positive set: `{list(best.e_positive_set)}`",
                f"- E max: `{best.e_max}`",
                f"- binary E: `{best.is_binary_e}`",
                f"- active intervals: `{[list(interval) for interval in best.active_intervals]}`",
                f"- active interval lengths: `{list(best.active_interval_lengths)}`",
                f"- active start offsets: `{list(best.active_start_offsets)}`",
                f"- active end offsets: `{list(best.active_end_offsets)}`",
                f"- isolated spikes: `{best.n_isolated_spikes}`",
                f"- terminal intervals: `{best.n_terminal_intervals}`",
                f"- initial intervals: `{best.n_initial_intervals}`",
                f"- endpoint jump lhs: `{best.endpoint_jump_lhs:.17g}`",
                f"- endpoint debt rhs: `{best.endpoint_debt_rhs:.17g}`",
                f"- corridor lengths: `{list(best.corridor_lengths)}`",
                f"- corridor occupancies: `{[list(item) for item in best.corridor_occupancies]}`",
                f"- corridor B coeffs: `{list(best.corridor_b_coeffs)}`",
                f"- corridor weighted B terms: `{list(best.corridor_weighted_b_terms)}`",
                f"- rooted suffix values: `{list(best.rooted_suffix_values)}`",
                f"- rooted suffix min: `{best.rooted_suffix_min:.17g}`",
                f"- rooted suffix argmin: `{best.rooted_suffix_argmin}`",
                f"- rooted suffix negative count: `{best.rooted_suffix_negative_count}`",
                f"- rooted suffix all positive: `{best.rooted_suffix_all_positive}`",
                f"- active corridor lengths: `{list(best.active_corridor_lengths)}`",
                f"- active corridors: `{best.n_active_corridors}`",
                f"- terminal-full active corridors: `{best.n_terminal_full_active_corridors}`",
                f"- all active corridors terminal-full: `{best.all_active_corridors_terminal_full}`",
                f"- nonempty corridors: `{best.n_nonempty_corridors}`",
                f"- terminal-full all-active: `{best.terminal_full_all_active}`",
                f"- short corridor deficit: `{best.short_corridor_deficit:.17g}`",
                f"- long corridor surplus: `{best.long_corridor_surplus:.17g}`",
                f"- tau: `{best.tau}`",
                f"- gcd(tau,u): `{best.tau_gcd}`",
                f"- orbit base constants: `{list(best.orbit_base_constants)}`",
                f"- orbit constant sum: `{best.orbit_constant_sum}`",
                f"- orbit constant min: `{best.orbit_constant_min}`",
                f"- orbit constant max: `{best.orbit_constant_max}`",
                f"- orbit constant spread: `{best.orbit_constant_spread}`",
                f"- orbit constant nearest period: `{best.orbit_constant_nearest_period}`",
                f"- orbit constant nearest period distance: `{best.orbit_constant_nearest_period_distance}`",
                f"- orbit c sums: `{list(best.orbit_c_sums)}`",
                f"- orbit walk mins: `{list(best.orbit_walk_mins)}`",
                f"- orbit walk maxs: `{list(best.orbit_walk_maxs)}`",
                f"- orbit constants all equal: `{best.orbit_constants_all_equal}`",
                f"- cohomology residual max: `{best.cohomology_residual_max}`",
                f"- c nearest period: `{best.c_nearest_period}`",
                f"- c nearest period distance: `{best.c_nearest_period_distance}`",
                f"- orbit-minimal K: `{list(best.orbit_minimal_k)}`",
                f"- orbit-minimal sum K: `{best.orbit_minimal_sum_k}`",
                f"- orbit-minimal z0: `{best.orbit_minimal_z0}`",
                f"- orbit-minimal theta0: `{best.orbit_minimal_theta0:.17g}`",
                f"- orbit-minimal theta from K: `{best.orbit_minimal_theta_from_k:.17g}`",
                f"- min primitive sum K: `{best.min_primitive_sum_k}`",
                f"- min primitive theta: `{best.min_primitive_theta}`",
                f"- min primitive G(theta): `{best.min_primitive_g_theta}`",
                f"- smaller K total: `{best.smaller_k_total}`",
                f"- smaller K primitive count: `{best.smaller_k_primitive_count}`",
                f"- smaller K positive multiplier count: `{best.smaller_k_positive_multiplier_count}`",
                f"- smaller K primitive positive count: `{best.smaller_k_primitive_positive_count}`",
                f"- smaller K examples: `{list(best.smaller_k_examples)}`",
                f"- K simplex enumeration skipped: `{best.k_simplex_enumeration_skipped}`",
                f"- zero set: `{list(best.zero_set)}`",
                f"- active set: `{list(best.active_set)}`",
                f"- neutral set: `{list(best.neutral_set)}`",
            ]
        )
    path.write_text("\n".join(lines) + "\n")


def run_probe(args: argparse.Namespace, output: TextIO | None) -> None:
    args.output_csv.parent.mkdir(parents=True, exist_ok=True)
    args.best_jsonl.parent.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    accepted = 0
    attempts = 0
    geo_failures = 0
    crude_failures = 0
    exact_failures = 0
    g1_negative = 0
    gp1_negative = 0
    binary_e_count = 0
    e_max_hist: dict[int, int] = {}
    terminal_full_all_active_count = 0
    terminal_full_unequal_orbit_constants = 0
    terminal_full_tau_gcd_hist: dict[int, int] = {}
    best_margin = float("inf")
    top_heap: list[tuple[float, int, NearFailureRecord]] = []
    records_for_summary: list[NearFailureRecord] = []
    last = start
    with args.output_csv.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        handle.flush()
        if args.mode == "exhaustive":
            iterator = (
                ("exhaustive", mode, g, ordinal, ordinal)
                for mode, g, ordinal in iter_exhaustive(args.max_uz)
            )
        else:
            iterator = iter_sampled(
                samples=args.samples,
                seed=args.seed,
                min_u=args.min_u,
                max_u=args.max_u,
                max_z_ratio=args.max_z_ratio,
                max_attempts_factor=args.max_attempts_factor,
            )
        for source, mode, g, ordinal, attempt in iterator:
            attempts = attempt
            record = build_record(source=source, mode=mode, ordinal=ordinal, attempts=attempt, g=g)
            if record is None:
                continue
            accepted += 1
            geo_failures += record.geo_margin <= 1e-10
            crude_failures += record.crude_active_margin <= 1e-10
            exact_failures += record.exact_margin <= 1e-10
            g1_negative += record.g_at_1 < 0
            gp1_negative += record.g_derivative_at_1 < 0
            binary_e_count += record.is_binary_e
            e_max_hist[record.e_max] = e_max_hist.get(record.e_max, 0) + 1
            if record.terminal_full_all_active:
                terminal_full_all_active_count += 1
                terminal_full_tau_gcd_hist[record.tau_gcd] = (
                    terminal_full_tau_gcd_hist.get(record.tau_gcd, 0) + 1
                )
                terminal_full_unequal_orbit_constants += not record.orbit_constants_all_equal
            writer.writerow(record_to_row(record))
            handle.flush()
            if record.geo_margin < best_margin:
                best_margin = record.geo_margin
                write_best_update(args.best_jsonl, record)
            heapq.heappush(top_heap, (-record.geo_margin, accepted, record))
            if len(top_heap) > args.keep_top:
                heapq.heappop(top_heap)
            now = time.monotonic()
            if accepted % args.progress_interval == 0 or now - last >= args.heartbeat_seconds:
                print(
                    f"PROGRESS mode={args.mode} accepted={accepted} attempts={attempts} "
                    f"elapsed={now - start:.2f}s best_Gtheta={best_margin:.6g} "
                    f"G1_neg={sum(1 for _score, _idx, rec in top_heap if rec.g_at_1 < 0)}",
                    file=output,
                    flush=True,
                )
                last = now
        records_for_summary = [record for _score, _idx, record in top_heap]
    elapsed = time.monotonic() - start
    write_summary(
        records_for_summary,
        args.output_md,
        elapsed=elapsed,
        csv_path=args.output_csv,
        best_path=args.best_jsonl,
        accepted=accepted,
        attempts=attempts,
        geo_failures=geo_failures,
        crude_failures=crude_failures,
        exact_failures=exact_failures,
        g1_negative=g1_negative,
        gp1_negative=gp1_negative,
        binary_e_count=binary_e_count,
        e_max_hist=e_max_hist,
        terminal_full_all_active_count=terminal_full_all_active_count,
        terminal_full_unequal_orbit_constants=terminal_full_unequal_orbit_constants,
        terminal_full_tau_gcd_hist=terminal_full_tau_gcd_hist,
    )
    print("=" * 72, file=output, flush=True)
    print(f"Accepted records: {accepted}", file=output, flush=True)
    print(f"Attempts:         {attempts}", file=output, flush=True)
    print(f"Elapsed seconds:  {elapsed:.3f}", file=output, flush=True)
    print(f"Wrote CSV:        {args.output_csv}", file=output, flush=True)
    print(f"Wrote best JSONL: {args.best_jsonl}", file=output, flush=True)
    print(f"Wrote markdown:   {args.output_md}", file=output, flush=True)


def main() -> None:
    today = date.today().strftime("%Y%m%d")
    parser = argparse.ArgumentParser(description="Collect aperiodic geometric near-failures")
    parser.add_argument("--mode", choices=["exhaustive", "sample"], default="sample")
    parser.add_argument("--max-uz", type=int, default=18)
    parser.add_argument("--samples", type=int, default=10000)
    parser.add_argument("--seed", type=int, default=20260710)
    parser.add_argument("--min-u", type=int, default=4)
    parser.add_argument("--max-u", type=int, default=160)
    parser.add_argument("--max-z-ratio", type=float, default=2.0)
    parser.add_argument("--max-attempts-factor", type=int, default=300)
    parser.add_argument("--keep-top", type=int, default=200)
    parser.add_argument("--progress-interval", type=int, default=500)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(f"working_data/aperiodic_geo_near_failures_{today}.csv"),
    )
    parser.add_argument(
        "--best-jsonl",
        type=Path,
        default=Path(f"working_data/aperiodic_geo_near_failures_best_{today}.jsonl"),
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path(f"working_data/aperiodic_geo_near_failures_{today}.md"),
    )
    args = parser.parse_args()
    print(
        f"Aperiodic near-failure probe: mode={args.mode} samples={args.samples} "
        f"max_uz={args.max_uz} u=[{args.min_u},{args.max_u}] seed={args.seed}",
        flush=True,
    )
    print(f"Outputs: {args.output_csv}, {args.best_jsonl}, {args.output_md}", flush=True)
    run_probe(args, None)


if __name__ == "__main__":
    main()
