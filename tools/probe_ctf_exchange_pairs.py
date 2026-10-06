#!/usr/bin/env python3
"""Enumerate and audit every exact CTF same-class exchange pair."""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
import math
import os
import sqlite3
import sys
import time
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_adversarial_admissibility_deficit import mechanical_increments  # noqa: E402
from tools.probe_constrained_rho_floor_loss import mechanical_weights  # noqa: E402
from tools.probe_ctf_cap_towers import cap_residues  # noqa: E402
from tools.probe_ctf_digit_excursions import interval_phases, top_entrances  # noqa: E402
from tools.probe_ctf_exchange_incidence import (  # noqa: E402
    cyclic_support_span,
    exchange_response,
)
from tools.probe_ctf_global_scale_wall import (  # noqa: E402
    response_numerators,
    strict_dyadic_depth,
)

PAIR_FIELDS = (
    "pair_id",
    "domain",
    "n",
    "u",
    "residue",
    "class_size",
    "endpoint1_ordinal",
    "endpoint2_ordinal",
    "endpoint1_height",
    "endpoint2_height",
    "delta_height",
    "height_direction",
    "endpoint1_bridge",
    "endpoint2_bridge",
    "endpoint1_source",
    "endpoint2_source",
    "delta_l",
    "delta_v",
    "delta_y",
    "source_support",
    "source_support_size",
    "source_support_span",
    "profile_l1",
    "response_sign_pattern",
    "response_positive",
    "response_negative",
    "response_zero",
    "response_l1",
    "response_linf",
    "endpoint1_response_numerators",
    "endpoint2_response_numerators",
    "endpoint1_cap_residues",
    "endpoint2_cap_residues",
    "delta_cap_residues",
    "endpoint1_cap_tree",
    "endpoint2_cap_tree",
    "cap_tree_removed",
    "cap_tree_added",
    "cap_tree_symmetric_difference",
    "endpoint1_cap_components",
    "endpoint2_cap_components",
    "cap_component_count_delta",
    "endpoint1_modular_certificate",
    "endpoint2_modular_certificate",
    "signed_digit_debt_history",
    "endpoint1_archimedean_sync_history",
    "endpoint2_archimedean_sync_history",
    "archimedean_sync_difference",
    "endpoint1_return_boundaries",
    "endpoint2_return_boundaries",
    "return_boundaries_removed",
    "return_boundaries_added",
    "return_boundary_edit_count",
    "return_arc_count_delta",
    "endpoint1_return_signs",
    "endpoint2_return_signs",
    "common_refinement_intervals",
    "nonzero_interval_changes",
    "rational_contraction_valid",
    "full_lap_holonomy_lhs",
    "full_lap_holonomy_rhs",
    "full_lap_holonomy_valid",
    "one_interval_divisibility",
    "endpoint1_rational_first_return",
    "endpoint2_rational_first_return",
    "endpoint1_rational_divided_closure_valid",
    "endpoint2_rational_divided_closure_valid",
    "integral_pin_status",
    "integral_crt_status",
)

CLASS_FIELDS = (
    "n",
    "u",
    "residue",
    "positive_members",
    "expected_positive_pairs",
    "written_positive_pairs",
    "control_incidences",
    "minimum_height",
    "maximum_height",
)

ROW_FIELDS = (
    "n",
    "u",
    "positive_members",
    "obstruction_classes",
    "singleton_classes",
    "repeated_classes",
    "expected_positive_pairs",
    "written_positive_pairs",
    "controls_checked",
    "control_incidences",
)


@dataclass(frozen=True)
class Member:
    """One raw CTF-E1 profile, or one explicitly marked height-zero control."""

    ordinal: int
    n: int
    u: int
    height: int
    bridge: tuple[int, ...]
    cap_residues: tuple[int, ...]
    proper_zero_depths: tuple[int, ...] = ()
    cap_primitive: bool = False
    full_zero: bool = False
    is_control: bool = False

    @property
    def source(self) -> tuple[int, ...]:
        """Return the dense dyadic source of this profile."""
        return tuple(1 << (self.height - level) for level in self.bridge[:-1])

    @property
    def residue(self) -> int:
        """Return the full obstruction residue."""
        return self.cap_residues[-1]

    @property
    def numeric_key(self) -> tuple[int, tuple[int, ...], int]:
        """Return the deterministic numeric endpoint-ordering key."""
        return self.height, self.bridge, self.ordinal


@dataclass(frozen=True)
class EndpointAnalysis:
    """Reusable exact annotations for one pair endpoint."""

    increments: tuple[int, ...]
    denominator: int
    response_numerators: tuple[int, ...]
    cap_tree: tuple[tuple[int, int, int], ...]
    cap_components: tuple[dict[str, object], ...]
    modular: dict[str, object]
    archimedean: dict[str, object]
    return_boundaries: tuple[int, ...]
    return_signs: tuple[int, ...]
    rational_first_return: dict[str, object]


def parse_rows(value: str) -> tuple[tuple[int, int], ...]:
    """Parse a comma-separated set of complete ``n:u`` row filters."""
    rows: list[tuple[int, int]] = []
    for item in value.split(","):
        n_text, separator, u_text = item.partition(":")
        if not separator:
            raise argparse.ArgumentTypeError(f"invalid row {item!r}; expected n:u")
        try:
            row = int(n_text), int(u_text)
        except ValueError as error:
            raise argparse.ArgumentTypeError(f"invalid row {item!r}; expected integer n:u") from error
        if row[0] <= row[1] or row[1] < 1:
            raise argparse.ArgumentTypeError(f"invalid CTF row {item!r}")
        rows.append(row)
    if not rows:
        raise argparse.ArgumentTypeError("at least one row is required")
    if len(set(rows)) != len(rows):
        raise argparse.ArgumentTypeError("row filters must be unique")
    return tuple(rows)


def _json(value: object) -> str:
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def _open_csv(path: Path):
    if path.suffix == ".gz":
        return gzip.open(path, "rt", newline="", encoding="utf-8")
    return path.open("r", newline="", encoding="utf-8")


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _write_text_atomic(path: Path, text: str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(text, encoding="utf-8")
    temporary.replace(path)


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    _write_text_atomic(path, json.dumps(payload, indent=2, sort_keys=True) + "\n")


def _write_csv_atomic(path: Path, fields: Sequence[str], rows: Iterable[dict[str, object]]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
        handle.flush()
        os.fsync(handle.fileno())
    temporary.replace(path)


def _flush_durable(*handles) -> None:
    for handle in handles:
        handle.flush()
        os.fsync(handle.fileno())


def bridge_apply(increments: Sequence[int], vector: Sequence[int]) -> tuple[int, ...]:
    """Apply the indexed cyclic bridge operator to an integral vector."""
    if not increments or len(increments) != len(vector):
        raise ValueError("bridge operator data have incompatible dimensions")
    period = len(increments)
    return tuple(
        (1 << (increments[phase] + 1)) * vector[(phase + 1) % period] - 3 * vector[phase]
        for phase in range(period)
    )


def _debt_step(increments: Sequence[int], debt: Sequence[int]) -> tuple[tuple[int, ...], tuple[int, ...]]:
    bits = tuple(value & 1 for value in debt)
    applied = bridge_apply(increments, bits)
    numerators = tuple(value - image for value, image in zip(debt, applied, strict=True))
    if any(value & 1 for value in numerators):
        raise ArithmeticError("digit-debt update lost integrality")
    return bits, tuple(value // 2 for value in numerators)


def _valuation_two(value: int) -> int:
    if value <= 0:
        raise ValueError("2-adic valuation requires a positive integer")
    return (value & -value).bit_length() - 1


@lru_cache(maxsize=None)
def _factorization(value: int) -> tuple[tuple[int, int], ...]:
    if value < 1:
        raise ValueError("factorization requires a positive integer")
    factors: list[tuple[int, int]] = []
    divisor = 2
    remaining = value
    while divisor * divisor <= remaining:
        exponent = 0
        while remaining % divisor == 0:
            remaining //= divisor
            exponent += 1
        if exponent:
            factors.append((divisor, exponent))
        divisor = 3 if divisor == 2 else divisor + 2
    if remaining > 1:
        factors.append((remaining, 1))
    return tuple(factors)


@lru_cache(maxsize=None)
def multiplicative_order_two(modulus: int) -> int:
    """Return the multiplicative order of two modulo one odd modulus."""
    if modulus == 1:
        return 1
    if modulus < 1 or modulus % 2 == 0:
        raise ValueError("the modulus must be positive and odd")
    phi = modulus
    for prime, _ in _factorization(modulus):
        phi = phi // prime * (prime - 1)
    order = phi
    for prime, _ in _factorization(phi):
        while order % prime == 0 and pow(2, order // prime, modulus) == 1:
            order //= prime
    if pow(2, order, modulus) != 1:
        raise ArithmeticError("failed to certify the multiplicative order")
    return order


def _cycle_entry_scale(numerators: Sequence[int], denominator: int) -> int:
    if denominator <= 0 or not numerators or any(numerator <= 0 for numerator in numerators):
        raise ValueError("cycle entry requires positive response numerators and denominator")
    # At 2^B > max N_t, the least 2-adic response residue selects either
    # k_t=0 or the unique representative in (-D,0) of N_t*2^(-B) mod D.
    # This makes the residue formula periodic without materializing its orbit.
    return max(numerator.bit_length() for numerator in numerators)


def modular_certificate(
    *,
    increments: Sequence[int],
    source: Sequence[int],
    numerators: Sequence[int],
    denominator: int,
) -> tuple[dict[str, object], tuple[tuple[int, ...], ...]]:
    """Return a lossless short prefix and algebraic certificate for the full debt tail."""
    entry = _cycle_entry_scale(numerators, denominator)
    debts = [tuple(source)]
    bits: list[tuple[int, ...]] = []
    for _ in range(entry):
        emitted, next_debt = _debt_step(increments, debts[-1])
        bits.append(emitted)
        debts.append(next_debt)

    response_residues = tuple(numerator % denominator for numerator in numerators)
    coordinate_moduli = tuple(
        denominator // math.gcd(denominator, numerator) for numerator in numerators
    )
    coordinate_periods = tuple(multiplicative_order_two(modulus) for modulus in coordinate_moduli)
    period = math.lcm(*coordinate_periods)
    inverse = pow(pow(2, entry, denominator), -1, denominator)
    residue_state = tuple((residue * inverse) % denominator for residue in response_residues)
    signed_state = tuple(0 if residue == 0 else residue - denominator for residue in residue_state)
    image = bridge_apply(increments, signed_state)
    if any(value % denominator for value in image):
        raise ArithmeticError("algebraic cycle state did not map integrally through the bridge")
    formula_debt = tuple(value // denominator for value in image)
    if formula_debt != debts[-1]:
        raise ArithmeticError("algebraic cycle entry disagrees with the digit recurrence")
    closure_valid = all(pow(2, period, modulus) == 1 for modulus in coordinate_moduli if modulus > 1)
    if not closure_valid:
        raise ArithmeticError("algebraic modular-cycle certificate failed closure")

    certificate: dict[str, object] = {
        "method": "exact_2_adic_response_residue_cycle",
        "prefix_debts": debts[:-1],
        "prefix_bits": bits,
        "cycle_entry_scale": entry,
        "cycle_entry_debt": debts[-1],
        "cycle_response_residues": response_residues,
        "cycle_signed_residue_state": signed_state,
        "coordinate_moduli": coordinate_moduli,
        "coordinate_periods": coordinate_periods,
        "cycle_period": period,
        "cycle_closure_scale": entry + period,
        "closure_valid": closure_valid,
        "reconstruction": (
            "At scale B>=entry, k_t is 0 for zero response residue and otherwise "
            "the unique representative in (-D,0) of N_t*2^(-B) mod D; "
            "Q_B=A(k/D) and b_B=Q_B mod 2."
        ),
    }
    return certificate, tuple(debts)


def _cyclic_components(support: Sequence[int], period: int) -> tuple[tuple[int, ...], ...]:
    points = {int(point) for point in support}
    if any(point < 0 or point >= period for point in points):
        raise ValueError("support lies outside its cyclic period")
    if not points:
        return ()
    if len(points) == period:
        return (tuple(range(period)),)
    start = next(phase for phase in range(period) if phase not in points)
    components: list[tuple[int, ...]] = []
    current: list[int] = []
    for offset in range(1, period + 1):
        phase = (start + offset) % period
        if phase in points:
            current.append(phase)
        elif current:
            components.append(tuple(current))
            current = []
    if current:
        components.append(tuple(current))
    return tuple(components)


def archimedean_sync_history(
    *,
    increments: Sequence[int],
    numerators: Sequence[int],
    denominator: int,
    debts: Sequence[Sequence[int]],
    modular_certificate_data: dict[str, object],
) -> dict[str, object]:
    """Return the complete Archimedean and synchronization prefix through extinction."""
    extinction = max(strict_dyadic_depth(numerator, denominator) for numerator in numerators)
    if len(debts) <= extinction:
        raise ArithmeticError("modular prefix does not reach Archimedean extinction")
    high_states: list[tuple[int, ...]] = []
    carries: list[tuple[int, ...]] = []
    beta_bits: list[tuple[int, ...]] = []
    sync_states: list[tuple[int, ...]] = []
    positive_components: list[tuple[tuple[int, ...], ...]] = []
    sync_components: list[tuple[tuple[int, ...], ...]] = []
    for scale in range(extinction + 1):
        divisor = denominator << scale
        high = tuple(numerator // divisor for numerator in numerators)
        carry = bridge_apply(increments, high)
        sync = tuple(
            debt - carry_value
            for debt, carry_value in zip(debts[scale], carry, strict=True)
        )
        high_states.append(high)
        carries.append(carry)
        sync_states.append(sync)
        positive_components.append(
            _cyclic_components(tuple(index for index, value in enumerate(high) if value > 0), len(high))
        )
        sync_components.append(
            _cyclic_components(tuple(index for index, value in enumerate(sync) if value), len(sync))
        )
        if scale < extinction:
            next_divisor = divisor << 1
            next_high = tuple(numerator // next_divisor for numerator in numerators)
            beta = tuple(value - 2 * next_value for value, next_value in zip(high, next_high, strict=True))
            if any(value not in (0, 1) for value in beta):
                raise ArithmeticError("Archimedean quotient emitted a nonbinary bit")
            beta_bits.append(beta)
    if any(high_states[-1]) or any(carries[-1]):
        raise ArithmeticError("Archimedean history failed to reach extinction")
    return {
        "extinction_scale": extinction,
        "high_states": high_states,
        "carries": carries,
        "beta_bits": beta_bits,
        "sync_states": sync_states,
        "positive_support_components": positive_components,
        "sync_support_components": sync_components,
        "tail_certificate": {
            "from_scale": extinction,
            "carry": "zero",
            "sync_equals_modular_debt": True,
            "modular_cycle_entry_scale": modular_certificate_data["cycle_entry_scale"],
            "modular_cycle_period": modular_certificate_data["cycle_period"],
        },
    }


def _ordinary_intervals(levels: Sequence[int], height: int) -> tuple[tuple[int, int], ...]:
    intervals: list[tuple[int, int]] = []
    start: int | None = None
    for phase, level in enumerate((*levels, 0)):
        if level >= height and start is None:
            start = phase
        elif level < height and start is not None:
            intervals.append((start, phase))
            start = None
    return tuple(intervals)


def cap_tree(member: Member) -> tuple[tuple[int, int, int], ...]:
    """Return the lossless laminar interval-token tree as ``(height,start,stop)`` tokens."""
    return tuple(
        (height, start, stop)
        for height in range(1, member.height + 1)
        for start, stop in _ordinary_intervals(member.bridge[:-1], height)
    )


def cap_component_signature(member: Member) -> tuple[dict[str, object], ...]:
    """Return exact interval components and lengths at every positive level."""
    signature: list[dict[str, object]] = []
    for height in range(1, member.height + 1):
        intervals = _ordinary_intervals(member.bridge[:-1], height)
        signature.append(
            {
                "height": height,
                "count": len(intervals),
                "intervals": intervals,
                "sizes": tuple(stop - start for start, stop in intervals),
            }
        )
    return tuple(signature)


def _interval_coefficients(
    phases: Sequence[int],
    increments: Sequence[int],
    source: Sequence[int],
) -> tuple[int, int, int]:
    dyadic = 1
    ternary = 1
    theta = 0
    for phase in phases:
        theta = 3 * theta + dyadic * source[phase]
        dyadic *= 1 << (increments[phase] + 1)
        ternary *= 3
    return dyadic, ternary, theta


def _return_signs(boundaries: Sequence[int], increments: Sequence[int]) -> tuple[int, ...]:
    if not boundaries:
        return ()
    signs: list[int] = []
    for index, start in enumerate(boundaries):
        stop = boundaries[(index + 1) % len(boundaries)]
        phases = interval_phases(start=start, stop=stop, period=len(increments))
        dyadic, ternary, _ = _interval_coefficients(phases, increments, (0,) * len(increments))
        signs.append((dyadic > ternary) - (dyadic < ternary))
    return tuple(signs)


def rational_first_return_certificate(
    member: Member,
    *,
    increments: Sequence[int],
    denominator: int,
    numerators: Sequence[int],
) -> dict[str, object]:
    """Verify CTF-R7c rational endpoint positivity and divided closure."""
    if member.height == 0:
        return {
            "status": "not_applicable_height_zero_control",
            "divided_closure_valid": "not_applicable",
        }
    source = member.source
    top = tuple(int(level == member.height) for level in member.bridge[:-1])
    top_image = bridge_apply(increments, top)
    peel_numerators = tuple(
        value - image for value, image in zip(source, top_image, strict=True)
    )
    if any(value & 1 for value in peel_numerators):
        raise ArithmeticError("top peel lost source-side integrality")
    peeled_source = tuple(value // 2 for value in peel_numerators)
    boundaries = top_entrances(member.bridge)
    if not boundaries:
        raise ArithmeticError("positive-height profile has no top entrance")
    entrance_response_numerators = tuple(
        numerator - denominator * bit
        for numerator, bit in zip(numerators, top, strict=True)
    )
    intervals: list[dict[str, object]] = []
    factor_numerators: list[int] = []
    factor_denominators: list[int] = []
    for index, start in enumerate(boundaries):
        stop = boundaries[(index + 1) % len(boundaries)]
        phases = interval_phases(start=start, stop=stop, period=member.u)
        dyadic, ternary, residual = _interval_coefficients(
            phases,
            increments,
            peeled_source,
        )
        start_numerator = entrance_response_numerators[start]
        stop_numerator = entrance_response_numerators[stop]
        contraction_lhs = dyadic * stop_numerator - ternary * start_numerator
        contraction_valid = contraction_lhs == 2 * denominator * residual
        positivity_valid = start_numerator > 0 and stop_numerator > 0 and residual > 0
        lower_bound_valid = 9 * residual >= ternary
        if not contraction_valid or not positivity_valid or not lower_bound_valid:
            raise ArithmeticError("CTF-R7c rational first-return contraction failed")
        factor_numerator = ternary * start_numerator + 2 * denominator * residual
        factor_denominator = ternary * start_numerator
        factor_numerators.append(factor_numerator)
        factor_denominators.append(factor_denominator)
        intervals.append(
            {
                "start": start,
                "stop": stop,
                "phases": phases,
                "dyadic": dyadic,
                "ternary": ternary,
                "peeled_residual": residual,
                "entrance_x_numerator_over_2D": start_numerator,
                "exit_x_numerator_over_2D": stop_numerator,
                "contraction_lhs_over_2D": contraction_lhs,
                "contraction_valid": True,
                "endpoint_positive": True,
                "residual_over_ternary_at_least_one_ninth": True,
                "divided_factor_numerator": factor_numerator,
                "divided_factor_denominator": factor_denominator,
            }
        )
    product_numerator = math.prod(factor_numerators)
    product_denominator = math.prod(factor_denominators)
    closure_valid = product_numerator * 3**member.u == product_denominator * (1 << member.n)
    if not closure_valid:
        raise ArithmeticError("CTF-R7c rational divided closure failed")
    return {
        "status": "verified_positive_rational_profile",
        "top_indicator": top,
        "peeled_source": peeled_source,
        "entrance_boundaries": boundaries,
        "intervals": intervals,
        "divided_product_numerator": product_numerator,
        "divided_product_denominator": product_denominator,
        "target_numerator": 1 << member.n,
        "target_denominator": 3**member.u,
        "divided_closure_valid": True,
        "full_peeled_vector_nonnegative": "not_asserted_without_integral_synchronization",
    }


def analyze_endpoint(member: Member) -> EndpointAnalysis:
    """Compute all reusable exact endpoint fields used by M3."""
    increments = mechanical_increments(member.u, member.n - member.u)
    denominator = (1 << member.n) - 3**member.u
    source = member.source
    numerators = response_numerators(increments, source)
    if any(numerator <= 0 for numerator in numerators):
        raise ArithmeticError("positive profile source produced a nonpositive response")
    modular, debts = modular_certificate(
        increments=increments,
        source=source,
        numerators=numerators,
        denominator=denominator,
    )
    archimedean = archimedean_sync_history(
        increments=increments,
        numerators=numerators,
        denominator=denominator,
        debts=debts,
        modular_certificate_data=modular,
    )
    boundaries = top_entrances(member.bridge)
    rational_first_return = rational_first_return_certificate(
        member,
        increments=increments,
        denominator=denominator,
        numerators=numerators,
    )
    return EndpointAnalysis(
        increments=increments,
        denominator=denominator,
        response_numerators=numerators,
        cap_tree=cap_tree(member),
        cap_components=cap_component_signature(member),
        modular=modular,
        archimedean=archimedean,
        return_boundaries=boundaries,
        return_signs=_return_signs(boundaries, increments),
        rational_first_return=rational_first_return,
    )


def _cap_residue_difference(first: Member, second: Member) -> tuple[int, ...]:
    maximum_depth = max(first.height, second.height)
    return tuple(
        second.cap_residues[min(depth, second.height)] - first.cap_residues[min(depth, first.height)]
        for depth in range(maximum_depth + 1)
    )


def _signed_digit_history(  # noqa: C901
    first: EndpointAnalysis,
    second: EndpointAnalysis,
    delta_y: Sequence[int],
) -> dict[str, object]:
    first_debts = first.modular["prefix_debts"]
    second_debts = second.modular["prefix_debts"]
    first_bits = first.modular["prefix_bits"]
    second_bits = second.modular["prefix_bits"]
    certified_tail_scale = max(
        int(first.modular["cycle_entry_scale"]),
        int(second.modular["cycle_entry_scale"]),
    )
    maximum_delta = max((abs(value) for value in delta_y), default=0)
    safety_bound = (
        certified_tail_scale
        + first.denominator.bit_length()
        + maximum_delta.bit_length()
        + 2
    )
    first_state = tuple(first_debts[0])
    second_state = tuple(second_debts[0])
    response_state = tuple(delta_y)
    records: list[dict[str, object]] = []
    common_tail_scale: int | None = None
    for scale in range(safety_bound):
        if not any(response_state) and first_state == second_state:
            common_tail_scale = scale
            break
        if scale < len(first_debts):
            first_state = tuple(first_debts[scale])
        if scale < len(second_debts):
            second_state = tuple(second_debts[scale])
        first_bit = (
            tuple(first_bits[scale])
            if scale < len(first_bits)
            else tuple(value & 1 for value in first_state)
        )
        second_bit = (
            tuple(second_bits[scale])
            if scale < len(second_bits)
            else tuple(value & 1 for value in second_state)
        )
        delta_debt = tuple(right - left for left, right in zip(first_state, second_state, strict=True))
        delta_bits = tuple(right - left for left, right in zip(first_bit, second_bit, strict=True))
        if bridge_apply(first.increments, response_state) != delta_debt:
            raise ArithmeticError("signed response state does not reconstruct the debt difference")
        records.append(
            {
                "scale": scale,
                "delta_debt": delta_debt,
                "delta_bits": delta_bits,
                "delta_response": response_state,
            }
        )
        next_numerators = tuple(
            value - bit for value, bit in zip(response_state, delta_bits, strict=True)
        )
        if any(value & 1 for value in next_numerators):
            raise ArithmeticError("signed-digit response update lost integrality")
        response_state = tuple(value // 2 for value in next_numerators)
        _, first_state = _debt_step(first.increments, first_state)
        _, second_state = _debt_step(second.increments, second_state)
    if common_tail_scale is None and not any(response_state) and first_state == second_state:
        common_tail_scale = safety_bound
    if common_tail_scale is None:
        raise ArithmeticError("same-class signed-digit difference exceeded its certified coalescence bound")
    terminal_difference = tuple(
        right - left for left, right in zip(first_state, second_state, strict=True)
    )
    if any(terminal_difference) or any(response_state):
        raise ArithmeticError("same-class signed-digit difference did not reach the common modular tail")
    if (
        first.modular["cycle_response_residues"]
        != second.modular["cycle_response_residues"]
    ):
        raise ArithmeticError("same-class endpoints have different modular response residues")
    return {
        "records": records,
        "common_tail_scale": common_tail_scale,
        "certified_tail_scale": certified_tail_scale,
        "safety_bound": safety_bound,
        "terminal_delta_debt": terminal_difference,
        "terminal_delta_response": response_state,
        "common_cycle_period": first.modular["cycle_period"],
        "tail_shared_exactly": True,
    }


def _archimedean_difference(first: EndpointAnalysis, second: EndpointAnalysis) -> dict[str, object]:
    first_history = first.archimedean
    second_history = second.archimedean
    terminal = max(
        int(first_history["extinction_scale"]),
        int(second_history["extinction_scale"]),
    )
    records: list[dict[str, object]] = []
    zero = (0,) * len(first.increments)
    for scale in range(terminal + 1):
        first_high = (
            tuple(first_history["high_states"][scale])
            if scale < len(first_history["high_states"])
            else zero
        )
        second_high = (
            tuple(second_history["high_states"][scale])
            if scale < len(second_history["high_states"])
            else zero
        )
        first_carry = (
            tuple(first_history["carries"][scale])
            if scale < len(first_history["carries"])
            else zero
        )
        second_carry = (
            tuple(second_history["carries"][scale])
            if scale < len(second_history["carries"])
            else zero
        )
        first_sync = (
            tuple(first_history["sync_states"][scale])
            if scale < len(first_history["sync_states"])
            else zero
        )
        second_sync = (
            tuple(second_history["sync_states"][scale])
            if scale < len(second_history["sync_states"])
            else zero
        )
        first_support = {index for index, value in enumerate(first_high) if value > 0}
        second_support = {index for index, value in enumerate(second_high) if value > 0}
        records.append(
            {
                "scale": scale,
                "delta_high": tuple(
                    right - left for left, right in zip(first_high, second_high, strict=True)
                ),
                "delta_carry": tuple(
                    right - left for left, right in zip(first_carry, second_carry, strict=True)
                ),
                "delta_sync": tuple(
                    right - left for left, right in zip(first_sync, second_sync, strict=True)
                ),
                "positive_support_destroyed": tuple(sorted(first_support - second_support)),
                "positive_support_created": tuple(sorted(second_support - first_support)),
                "positive_support_common": tuple(sorted(first_support & second_support)),
            }
        )
    return {
        "records": records,
        "joint_extinction_scale": terminal,
        "tail": "both carries are zero; synchronization differences follow signed modular debt history",
    }


def _common_refinement(
    first_member: Member,
    second_member: Member,
    first: EndpointAnalysis,
    second: EndpointAnalysis,
    delta_y: Sequence[int],
) -> tuple[list[dict[str, object]], int, int, int, bool, int | str]:
    boundaries = tuple(sorted(set(first.return_boundaries) | set(second.return_boundaries)))
    if not boundaries:
        raise ArithmeticError("a positive-to-positive exchange has no return boundary")
    intervals: list[dict[str, object]] = []
    delta_sources: list[int] = []
    all_valid = True
    for index, start in enumerate(boundaries):
        stop = boundaries[(index + 1) % len(boundaries)]
        phases = interval_phases(start=start, stop=stop, period=first_member.u)
        dyadic, ternary, first_theta = _interval_coefficients(
            phases,
            first.increments,
            first_member.source,
        )
        _, _, second_theta = _interval_coefficients(
            phases,
            second.increments,
            second_member.source,
        )
        delta_theta = second_theta - first_theta
        next_delta = delta_y[stop]
        current_delta = delta_y[start]
        exchange_lhs = dyadic * next_delta - ternary * current_delta
        first_lhs = (
            dyadic * first.response_numerators[stop]
            - ternary * first.response_numerators[start]
        )
        second_lhs = (
            dyadic * second.response_numerators[stop]
            - ternary * second.response_numerators[start]
        )
        valid = (
            exchange_lhs == delta_theta
            and first_lhs == first.denominator * first_theta
            and second_lhs == second.denominator * second_theta
        )
        all_valid &= valid
        delta_sources.append(delta_theta)
        intervals.append(
            {
                "start": start,
                "stop": stop,
                "phases": phases,
                "length": len(phases),
                "dyadic": dyadic,
                "ternary": ternary,
                "endpoint1_theta": first_theta,
                "endpoint2_theta": second_theta,
                "delta_theta": delta_theta,
                "delta_response_start": current_delta,
                "delta_response_stop": next_delta,
                "exchange_lhs": exchange_lhs,
                "endpoint1_rational_lhs_numerator": first_lhs,
                "endpoint2_rational_lhs_numerator": second_lhs,
                "contraction_valid": valid,
            }
        )
    if not all_valid:
        raise ArithmeticError("common-refinement rational contraction failed")

    holonomy_rhs = 0
    for index, delta_theta in enumerate(delta_sources):
        left_dyadic = math.prod(int(interval["dyadic"]) for interval in intervals[:index])
        right_ternary = math.prod(int(interval["ternary"]) for interval in intervals[index + 1 :])
        holonomy_rhs += left_dyadic * right_ternary * delta_theta
    holonomy_lhs = first.denominator * delta_y[boundaries[0]]
    holonomy_valid = holonomy_lhs == holonomy_rhs
    if not holonomy_valid:
        raise ArithmeticError("full-lap exchange holonomy failed")
    nonzero = sum(value != 0 for value in delta_sources)
    one_interval: int | str
    if nonzero == 1:
        changed = next(value for value in delta_sources if value)
        one_interval = int(changed % first.denominator == 0)
        if not one_interval:
            raise ArithmeticError("one-interval neutral exchange violated determinant divisibility")
    else:
        one_interval = "not_applicable"
    return intervals, nonzero, holonomy_lhs, holonomy_rhs, holonomy_valid, one_interval


def analyze_pair(  # noqa: C901
    first_member: Member,
    second_member: Member,
    *,
    pair_id: int,
    domain: str,
    class_size: int,
) -> dict[str, object]:
    """Return one complete exact M3 pair record in deterministic orientation."""
    if second_member.numeric_key < first_member.numeric_key:
        first_member, second_member = second_member, first_member
    if (first_member.n, first_member.u, first_member.residue) != (
        second_member.n,
        second_member.u,
        second_member.residue,
    ):
        raise ValueError("pair endpoints do not belong to the same indexed obstruction class")
    if first_member.numeric_key == second_member.numeric_key:
        raise ValueError("self-pairs are not valid M3 exchanges")

    first = analyze_endpoint(first_member)
    second = analyze_endpoint(second_member)
    delta_l = tuple(
        right - left
        for left, right in zip(first_member.bridge[:-1], second_member.bridge[:-1], strict=True)
    )
    delta_v = tuple(
        right - left
        for left, right in zip(first_member.source, second_member.source, strict=True)
    )
    delta_y = exchange_response(
        increments=first.increments,
        source_difference=delta_v,
        weights=mechanical_weights(first_member.u, first_member.n - first_member.u),
        denominator=first.denominator,
    )
    numerator_difference = tuple(
        right - left
        for left, right in zip(
            first.response_numerators,
            second.response_numerators,
            strict=True,
        )
    )
    if numerator_difference != tuple(first.denominator * value for value in delta_y):
        raise ArithmeticError("integral exchange response disagrees with rational endpoint responses")

    support = tuple(index for index, value in enumerate(delta_v) if value)
    first_tree = set(first.cap_tree)
    second_tree = set(second.cap_tree)
    removed_tree = tuple(sorted(first_tree - second_tree))
    added_tree = tuple(sorted(second_tree - first_tree))
    first_component_count = sum(int(level["count"]) for level in first.cap_components)
    second_component_count = sum(int(level["count"]) for level in second.cap_components)
    first_boundaries = set(first.return_boundaries)
    second_boundaries = set(second.return_boundaries)
    removed_boundaries = tuple(sorted(first_boundaries - second_boundaries))
    added_boundaries = tuple(sorted(second_boundaries - first_boundaries))
    intervals, nonzero, holonomy_lhs, holonomy_rhs, holonomy_valid, one_interval = _common_refinement(
        first_member,
        second_member,
        first,
        second,
        delta_y,
    )
    delta_height = second_member.height - first_member.height
    status = "not_applicable_nonintegral_m3_exchange"
    return {
        "pair_id": pair_id,
        "domain": domain,
        "n": first_member.n,
        "u": first_member.u,
        "residue": first_member.residue,
        "class_size": class_size,
        "endpoint1_ordinal": first_member.ordinal,
        "endpoint2_ordinal": second_member.ordinal,
        "endpoint1_height": first_member.height,
        "endpoint2_height": second_member.height,
        "delta_height": delta_height,
        "height_direction": "up" if delta_height > 0 else "down" if delta_height < 0 else "level",
        "endpoint1_bridge": _json(first_member.bridge),
        "endpoint2_bridge": _json(second_member.bridge),
        "endpoint1_source": _json(first_member.source),
        "endpoint2_source": _json(second_member.source),
        "delta_l": _json(delta_l),
        "delta_v": _json(delta_v),
        "delta_y": _json(delta_y),
        "source_support": _json(support),
        "source_support_size": len(support),
        "source_support_span": cyclic_support_span(support, period=first_member.u),
        "profile_l1": sum(abs(value) for value in delta_l),
        "response_sign_pattern": "".join("+" if value > 0 else "-" if value < 0 else "0" for value in delta_y),
        "response_positive": sum(value > 0 for value in delta_y),
        "response_negative": sum(value < 0 for value in delta_y),
        "response_zero": sum(value == 0 for value in delta_y),
        "response_l1": sum(abs(value) for value in delta_y),
        "response_linf": max(abs(value) for value in delta_y),
        "endpoint1_response_numerators": _json(first.response_numerators),
        "endpoint2_response_numerators": _json(second.response_numerators),
        "endpoint1_cap_residues": _json(first_member.cap_residues),
        "endpoint2_cap_residues": _json(second_member.cap_residues),
        "delta_cap_residues": _json(_cap_residue_difference(first_member, second_member)),
        "endpoint1_cap_tree": _json(first.cap_tree),
        "endpoint2_cap_tree": _json(second.cap_tree),
        "cap_tree_removed": _json(removed_tree),
        "cap_tree_added": _json(added_tree),
        "cap_tree_symmetric_difference": len(removed_tree) + len(added_tree),
        "endpoint1_cap_components": _json(first.cap_components),
        "endpoint2_cap_components": _json(second.cap_components),
        "cap_component_count_delta": second_component_count - first_component_count,
        "endpoint1_modular_certificate": _json(first.modular),
        "endpoint2_modular_certificate": _json(second.modular),
        "signed_digit_debt_history": _json(_signed_digit_history(first, second, delta_y)),
        "endpoint1_archimedean_sync_history": _json(first.archimedean),
        "endpoint2_archimedean_sync_history": _json(second.archimedean),
        "archimedean_sync_difference": _json(_archimedean_difference(first, second)),
        "endpoint1_return_boundaries": _json(first.return_boundaries),
        "endpoint2_return_boundaries": _json(second.return_boundaries),
        "return_boundaries_removed": _json(removed_boundaries),
        "return_boundaries_added": _json(added_boundaries),
        "return_boundary_edit_count": len(removed_boundaries) + len(added_boundaries),
        "return_arc_count_delta": len(second.return_boundaries) - len(first.return_boundaries),
        "endpoint1_return_signs": _json(first.return_signs),
        "endpoint2_return_signs": _json(second.return_signs),
        "common_refinement_intervals": _json(intervals),
        "nonzero_interval_changes": nonzero,
        "rational_contraction_valid": 1,
        "full_lap_holonomy_lhs": holonomy_lhs,
        "full_lap_holonomy_rhs": holonomy_rhs,
        "full_lap_holonomy_valid": int(holonomy_valid),
        "one_interval_divisibility": one_interval,
        "endpoint1_rational_first_return": _json(first.rational_first_return),
        "endpoint2_rational_first_return": _json(second.rational_first_return),
        "endpoint1_rational_divided_closure_valid": first.rational_first_return[
            "divided_closure_valid"
        ],
        "endpoint2_rational_divided_closure_valid": second.rational_first_return[
            "divided_closure_valid"
        ],
        "integral_pin_status": status,
        "integral_crt_status": status,
    }


def _initialize_database(connection: sqlite3.Connection) -> None:
    connection.executescript(
        """
        CREATE TABLE members (
            ordinal INTEGER PRIMARY KEY,
            n INTEGER NOT NULL,
            u INTEGER NOT NULL,
            residue INTEGER NOT NULL,
            height INTEGER NOT NULL,
            bridge TEXT NOT NULL,
            cap_residues TEXT NOT NULL,
            proper_zero_depths TEXT NOT NULL,
            cap_primitive INTEGER NOT NULL,
            full_zero INTEGER NOT NULL
        );
        CREATE INDEX members_class_idx ON members (n, u, residue);
        CREATE TABLE emitted (
            domain TEXT NOT NULL,
            n INTEGER NOT NULL,
            u INTEGER NOT NULL,
            residue INTEGER NOT NULL,
            endpoint1_ordinal INTEGER NOT NULL,
            endpoint2_ordinal INTEGER NOT NULL,
            pair_id INTEGER NOT NULL,
            PRIMARY KEY (
                domain, n, u, residue, endpoint1_ordinal, endpoint2_ordinal
            )
        );
        CREATE TABLE run_state (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL
        );
        """
    )


def _member_from_row(row: sqlite3.Row) -> Member:
    return Member(
        ordinal=int(row["ordinal"]),
        n=int(row["n"]),
        u=int(row["u"]),
        height=int(row["height"]),
        bridge=tuple(int(value) for value in json.loads(row["bridge"])),
        cap_residues=tuple(int(value) for value in json.loads(row["cap_residues"])),
        proper_zero_depths=tuple(int(value) for value in json.loads(row["proper_zero_depths"])),
        cap_primitive=bool(row["cap_primitive"]),
        full_zero=bool(row["full_zero"]),
    )


def _summary(metadata: dict[str, object]) -> str:
    database_name = Path(str(metadata["database_path"])).name
    return f"""# CTF-M3 Complete Exchange-Pair Anatomy

Date: 2026-07-28
Status: {metadata["status"]}

- input records: `{metadata["input_path"]}`
- input SHA-256: `{metadata["input_sha256"]}`
- complete row filters: `{metadata["rows"]}`
- raw records scanned: `{metadata["input_records_scanned"]}`
- positive members indexed: `{metadata["vertices_indexed"]}`
- repeated positive classes: `{metadata["repeated_classes"]}`
- expected positive pairs: `{metadata["expected_positive_pairs"]}`
- written positive pairs: `{metadata["written_positive_pairs"]}`
- height-zero controls checked: `{metadata["controls_checked"]}`
- materialized control incidences: `{metadata["control_incidences"]}`
- exchange-integrality failures: `{metadata["exchange_integrality_failures"]}`
- rational-contraction failures: `{metadata["rational_contraction_failures"]}`
- holonomy failures: `{metadata["holonomy_failures"]}`
- optional E6 check: `{metadata["e6_check_status"]}`
- member/checkpoint database: [`{database_name}`]({database_name})
- positive pairs: [`{Path(str(metadata["pair_path"])).name}`]({Path(str(metadata["pair_path"])).name})
- matching controls: [`{Path(str(metadata["control_path"])).name}`]({Path(str(metadata["control_path"])).name})
- class aggregates: [`{Path(str(metadata["class_path"])).name}`]({Path(str(metadata["class_path"])).name})
- row aggregates: [`{Path(str(metadata["row_path"])).name}`]({Path(str(metadata["row_path"])).name})
- metadata: [`{Path(str(metadata["metadata_path"])).name}`]({Path(str(metadata["metadata_path"])).name})
- log: [`{Path(str(metadata["log_path"])).name}`]({Path(str(metadata["log_path"])).name})
- command: `{metadata["command"]}`
- detached session: `{metadata["session_name"]}`

The positive domain contains every unordered pair in each exact
`(n,u,residue)` fiber reconstructed from the selected complete raw CTF-E1
rows. The ten-row run must reproduce 11,667 positive pairs. Height-zero
profiles are checked once per selected row and only their matching
control-to-positive incidences are written to the separate control file.

Endpoint order is numeric and deterministic: `(height, bridge tuple,
input ordinal)`. Every pair verifies the integral response difference,
each rational interval contraction on the union of the two top-return
boundaries, and the full-lap holonomy identity. Modular tails are not
expanded for millions of scales: the short exact debt prefix is followed by
a lossless 2-adic response-residue cycle certificate containing the exact
entry state, coordinate periods, full cycle period, closure scale, and
reconstruction rule.

Rational top-entrance positivity, interval contraction, and multiplicative
divided closure are verified independently at both positive-height endpoints
under CTF-R7c. Pin and proper-window CRT fields are explicitly marked not
applicable because those conclusions retain their synchronized integral
hypotheses. Height-zero controls are outside CTF-R7c's positive-height scope.
"""


def _class_totals(connection: sqlite3.Connection) -> tuple[int, int, int]:
    row = connection.execute(
        """
        SELECT COUNT(*), COALESCE(SUM(member_count > 1), 0),
               COALESCE(SUM(member_count * (member_count - 1) / 2), 0)
        FROM (
            SELECT COUNT(*) AS member_count
            FROM members
            GROUP BY n, u, residue
        )
        """
    ).fetchone()
    if row is None:
        return 0, 0, 0
    return int(row[0]), int(row[1]), int(row[2])


def _e6_expected(
    path: Path,
    rows: tuple[tuple[int, int], ...],
) -> tuple[int, int, int, int]:
    if not path.exists():
        raise FileNotFoundError(path)
    connection = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    predicates = " OR ".join("(n = ? AND u = ?)" for _ in rows)
    parameters = tuple(value for row in rows for value in row)
    where = f"WHERE {predicates}" if predicates else ""
    result = connection.execute(
        f"""
        SELECT COUNT(*), COALESCE(SUM(count), 0),
               COALESCE(SUM(count > 1), 0),
               COALESCE(SUM(count * (count - 1) / 2), 0)
        FROM classes
        {where}
        """,
        parameters,
    ).fetchone()
    connection.close()
    if result is None:
        return 0, 0, 0, 0
    return tuple(int(value) for value in result)  # type: ignore[return-value]


def _build_aggregates(
    connection: sqlite3.Connection,
) -> tuple[
    dict[tuple[int, int, int], dict[str, int]],
    dict[tuple[int, int], dict[str, int]],
]:
    classes: dict[tuple[int, int, int], dict[str, int]] = {}
    for row in connection.execute(
        """
        SELECT n, u, residue, COUNT(*) AS member_count,
               MIN(height), MAX(height)
        FROM members
        GROUP BY n, u, residue
        HAVING COUNT(*) > 1
        ORDER BY n, u, residue
        """
    ):
        key = int(row[0]), int(row[1]), int(row[2])
        count = int(row[3])
        classes[key] = {
            "positive_members": count,
            "expected_positive_pairs": count * (count - 1) // 2,
            "written_positive_pairs": 0,
            "control_incidences": 0,
            "minimum_height": int(row[4]),
            "maximum_height": int(row[5]),
        }

    rows: dict[tuple[int, int], dict[str, int]] = {}
    for row in connection.execute(
        """
        SELECT n, u, SUM(member_count), COUNT(*),
               SUM(member_count = 1), SUM(member_count > 1),
               SUM(member_count * (member_count - 1) / 2)
        FROM (
            SELECT n, u, residue, COUNT(*) AS member_count
            FROM members
            GROUP BY n, u, residue
        )
        GROUP BY n, u
        ORDER BY n, u
        """
    ):
        rows[(int(row[0]), int(row[1]))] = {
            "positive_members": int(row[2]),
            "obstruction_classes": int(row[3]),
            "singleton_classes": int(row[4]),
            "repeated_classes": int(row[5]),
            "expected_positive_pairs": int(row[6]),
            "written_positive_pairs": 0,
            "controls_checked": 0,
            "control_incidences": 0,
        }
    return classes, rows


def _aggregate_rows(
    class_stats: dict[tuple[int, int, int], dict[str, int]],
    row_stats: dict[tuple[int, int], dict[str, int]],
) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    classes = [
        {"n": key[0], "u": key[1], "residue": key[2], **values}
        for key, values in sorted(class_stats.items())
    ]
    rows = [
        {"n": key[0], "u": key[1], **values}
        for key, values in sorted(row_stats.items())
    ]
    return classes, rows


def run_probe(  # noqa: C901
    *,
    input_path: Path,
    output_prefix: Path,
    rows: tuple[tuple[int, int], ...],
    e6_database_path: Path | None,
    checkpoint_every: int,
    progress_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
) -> dict[str, object]:
    """Build the durable member index and emit the complete selected M3 pair space."""
    if checkpoint_every < 1 or not 0 < progress_seconds <= 3:
        raise ValueError("checkpoint_every must be positive and progress_seconds must lie in (0,3]")
    if len(set(rows)) != len(rows):
        raise ValueError("complete row filters must be unique")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    database_path = output_prefix.with_name(output_prefix.name + "_members.sqlite")
    pair_path = output_prefix.with_name(output_prefix.name + "_pairs.csv")
    control_path = output_prefix.with_name(output_prefix.name + "_controls.csv")
    class_path = output_prefix.with_name(output_prefix.name + "_classes.csv")
    row_path = output_prefix.with_name(output_prefix.name + "_rows.csv")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    output_paths = (
        database_path,
        pair_path,
        control_path,
        class_path,
        row_path,
        metadata_path,
        summary_path,
    )
    for path in output_paths:
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")

    started = time.time()
    metadata: dict[str, object] = {
        "status": "running / partial",
        "stage": "member index",
        "input_path": str(input_path),
        "input_sha256": _sha256(input_path),
        "rows": [list(row) for row in rows] if rows else "all complete rows in input",
        "e6_database_path": str(e6_database_path) if e6_database_path else None,
        "e6_check_status": "not_requested",
        "input_records_scanned": 0,
        "vertices_indexed": 0,
        "obstruction_classes": 0,
        "repeated_classes": 0,
        "expected_positive_pairs": 0,
        "written_positive_pairs": 0,
        "controls_checked": 0,
        "control_incidences": 0,
        "exchange_integrality_failures": 0,
        "rational_contraction_failures": 0,
        "holonomy_failures": 0,
        "database_path": str(database_path),
        "pair_path": str(pair_path),
        "control_path": str(control_path),
        "class_path": str(class_path),
        "row_path": str(row_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "log_path": str(log_path),
        "command": command,
        "session_name": session_name,
        "checkpoint_every": checkpoint_every,
        "progress_seconds": progress_seconds,
        "started_unix": started,
    }

    class_stats: dict[tuple[int, int, int], dict[str, int]] = {}
    row_stats: dict[tuple[int, int], dict[str, int]] = {}

    def checkpoint(pair_handle=None, control_handle=None) -> None:
        metadata["elapsed_seconds"] = time.time() - started
        if pair_handle is not None and control_handle is not None:
            _flush_durable(pair_handle, control_handle)
        class_rows, aggregate_rows = _aggregate_rows(class_stats, row_stats)
        _write_csv_atomic(class_path, CLASS_FIELDS, class_rows)
        _write_csv_atomic(row_path, ROW_FIELDS, aggregate_rows)
        _write_json_atomic(metadata_path, metadata)
        _write_text_atomic(summary_path, _summary(metadata))

    connection = sqlite3.connect(database_path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA journal_mode=WAL")
    connection.execute("PRAGMA synchronous=FULL")
    _initialize_database(connection)
    with (
        pair_path.open("x", newline="", encoding="utf-8") as pair_handle,
        control_path.open("x", newline="", encoding="utf-8") as control_handle,
    ):
        pair_writer = csv.DictWriter(pair_handle, fieldnames=PAIR_FIELDS)
        control_writer = csv.DictWriter(control_handle, fieldnames=PAIR_FIELDS)
        pair_writer.writeheader()
        control_writer.writeheader()
        checkpoint(pair_handle, control_handle)

        selected = set(rows)
        observed_rows: set[tuple[int, int]] = set()
        last_progress = time.time()
        with _open_csv(input_path) as input_handle:
            reader = csv.DictReader(input_handle)
            required = {
                "ordinal",
                "n",
                "u",
                "height",
                "bridge",
                "cap_residues",
                "proper_zero_depths",
                "cap_primitive",
                "full_zero",
            }
            if not required.issubset(reader.fieldnames or ()):
                raise ValueError("input does not contain the complete raw CTF-E1 fields")
            for scanned, raw in enumerate(reader, start=1):
                metadata["input_records_scanned"] = scanned
                n, u = int(raw["n"]), int(raw["u"])
                row_key = n, u
                if selected and row_key not in selected:
                    now = time.time()
                    if now - last_progress >= progress_seconds:
                        connection.commit()
                        checkpoint(pair_handle, control_handle)
                        print(
                            f"[m3-index] scanned={scanned} selected={metadata['vertices_indexed']} "
                            f"elapsed={now - started:.1f}s",
                            flush=True,
                        )
                        last_progress = now
                    continue
                observed_rows.add(row_key)
                bridge = tuple(int(value) for value in json.loads(raw["bridge"]))
                height = int(raw["height"])
                residues = tuple(int(value) for value in json.loads(raw["cap_residues"]))
                if len(bridge) != u + 1 or bridge[0] != bridge[-1] or max(bridge) != height:
                    raise ValueError("raw CTF-E1 bridge has inconsistent dimensions, endpoints, or height")
                increments = mechanical_increments(u, n - u)
                weights = mechanical_weights(u, n - u)
                denominator = (1 << n) - 3**u
                source = tuple(1 << (height - level) for level in bridge[:-1])
                residue = sum(value * weight for value, weight in zip(source, weights, strict=True)) % denominator
                if not increments or not residues or residue != residues[-1]:
                    raise ArithmeticError("raw CTF-E1 obstruction residue failed exact reconstruction")
                connection.execute(
                    """
                    INSERT INTO members (
                        ordinal, n, u, residue, height, bridge, cap_residues,
                        proper_zero_depths, cap_primitive, full_zero
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        int(raw["ordinal"]),
                        n,
                        u,
                        residue,
                        height,
                        _json(bridge),
                        _json(residues),
                        _json(tuple(int(value) for value in json.loads(raw["proper_zero_depths"]))),
                        int(raw["cap_primitive"]),
                        int(raw["full_zero"]),
                    ),
                )
                metadata["vertices_indexed"] = int(metadata["vertices_indexed"]) + 1
                now = time.time()
                if (
                    int(metadata["vertices_indexed"]) % checkpoint_every == 0
                    or now - last_progress >= progress_seconds
                ):
                    connection.commit()
                    connection.execute(
                        "INSERT OR REPLACE INTO run_state VALUES ('vertices_indexed', ?)",
                        (str(metadata["vertices_indexed"]),),
                    )
                    connection.commit()
                    checkpoint(pair_handle, control_handle)
                    print(
                        f"[m3-index] scanned={scanned} selected={metadata['vertices_indexed']} "
                        f"elapsed={now - started:.1f}s",
                        flush=True,
                    )
                    last_progress = now
        connection.commit()
        if selected - observed_rows:
            raise ValueError(f"requested complete rows are absent from input: {sorted(selected - observed_rows)}")

        obstruction_classes, repeated_classes, expected_pairs = _class_totals(connection)
        metadata.update(
            {
                "obstruction_classes": obstruction_classes,
                "repeated_classes": repeated_classes,
                "expected_positive_pairs": expected_pairs,
            }
        )
        class_stats, row_stats = _build_aggregates(connection)
        effective_rows = tuple(sorted(observed_rows))
        if e6_database_path is not None:
            expected = _e6_expected(e6_database_path, effective_rows)
            actual = obstruction_classes, int(metadata["vertices_indexed"]), repeated_classes, expected_pairs
            metadata["e6_expected"] = {
                "obstruction_classes": expected[0],
                "vertices": expected[1],
                "repeated_classes": expected[2],
                "positive_pairs": expected[3],
            }
            metadata["e6_actual"] = {
                "obstruction_classes": actual[0],
                "vertices": actual[1],
                "repeated_classes": actual[2],
                "positive_pairs": actual[3],
            }
            if expected != actual:
                metadata["e6_check_status"] = "failed"
                checkpoint(pair_handle, control_handle)
                raise ArithmeticError("raw CTF-E1 regrouping disagrees with the optional E6 class database")
            metadata["e6_check_status"] = "passed"
        metadata["stage"] = "positive pair anatomy"
        checkpoint(pair_handle, control_handle)
        print(
            f"[m3-index-complete] selected={metadata['vertices_indexed']} "
            f"classes={obstruction_classes} pairs={expected_pairs} "
            f"elapsed={time.time() - started:.1f}s",
            flush=True,
        )

        pair_id = 0
        last_progress = time.time()
        groups = connection.execute(
            """
            SELECT n, u, residue, COUNT(*) AS member_count
            FROM members
            GROUP BY n, u, residue
            HAVING COUNT(*) > 1
            ORDER BY n, u, residue
            """
        ).fetchall()
        for group in groups:
            n, u, residue, class_size = map(int, group)
            members = [
                _member_from_row(row)
                for row in connection.execute(
                    """
                    SELECT * FROM members
                    WHERE n = ? AND u = ? AND residue = ?
                    """,
                    (n, u, residue),
                )
            ]
            members.sort(key=lambda member: member.numeric_key)
            for first_member, second_member in combinations(members, 2):
                pair_id += 1
                try:
                    record = analyze_pair(
                        first_member,
                        second_member,
                        pair_id=pair_id,
                        domain="positive",
                        class_size=class_size,
                    )
                except ValueError:
                    metadata["exchange_integrality_failures"] = (
                        int(metadata["exchange_integrality_failures"]) + 1
                    )
                    raise
                pair_writer.writerow(record)
                connection.execute(
                    """
                    INSERT INTO emitted VALUES (?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        "positive",
                        n,
                        u,
                        residue,
                        int(record["endpoint1_ordinal"]),
                        int(record["endpoint2_ordinal"]),
                        pair_id,
                    ),
                )
                metadata["written_positive_pairs"] = pair_id
                class_stats[(n, u, residue)]["written_positive_pairs"] += 1
                row_stats[(n, u)]["written_positive_pairs"] += 1
                now = time.time()
                if pair_id % checkpoint_every == 0 or now - last_progress >= progress_seconds:
                    connection.execute(
                        "INSERT OR REPLACE INTO run_state VALUES ('written_positive_pairs', ?)",
                        (str(pair_id),),
                    )
                    connection.commit()
                    checkpoint(pair_handle, control_handle)
                    print(
                        f"[m3-pairs] written={pair_id}/{expected_pairs} "
                        f"classes_done_through={n}:{u}:{residue} elapsed={now - started:.1f}s",
                        flush=True,
                    )
                    last_progress = now
        if pair_id != expected_pairs:
            raise ArithmeticError("unordered positive-pair enumeration is incomplete")

        metadata["stage"] = "height-zero controls"
        control_pair_id = 0
        for n, u in effective_rows:
            denominator = (1 << n) - 3**u
            weights = mechanical_weights(u, n - u)
            bridge = (0,) * (u + 1)
            residues = cap_residues(bridge, weights=weights, denominator=denominator)
            control = Member(
                ordinal=0,
                n=n,
                u=u,
                height=0,
                bridge=bridge,
                cap_residues=residues,
                is_control=True,
            )
            row_stats[(n, u)]["controls_checked"] += 1
            metadata["controls_checked"] = int(metadata["controls_checked"]) + 1
            matches = [
                _member_from_row(row)
                for row in connection.execute(
                    """
                    SELECT * FROM members
                    WHERE n = ? AND u = ? AND residue = ?
                    """,
                    (n, u, control.residue),
                )
            ]
            for member in sorted(matches, key=lambda item: item.numeric_key):
                control_pair_id += 1
                record = analyze_pair(
                    control,
                    member,
                    pair_id=control_pair_id,
                    domain="height_zero_control",
                    class_size=len(matches) + 1,
                )
                control_writer.writerow(record)
                connection.execute(
                    "INSERT INTO emitted VALUES (?, ?, ?, ?, ?, ?, ?)",
                    (
                        "height_zero_control",
                        n,
                        u,
                        control.residue,
                        int(record["endpoint1_ordinal"]),
                        int(record["endpoint2_ordinal"]),
                        control_pair_id,
                    ),
                )
                row_stats[(n, u)]["control_incidences"] += 1
                key = n, u, control.residue
                if key not in class_stats:
                    class_stats[key] = {
                        "positive_members": len(matches),
                        "expected_positive_pairs": len(matches) * (len(matches) - 1) // 2,
                        "written_positive_pairs": len(matches) * (len(matches) - 1) // 2,
                        "control_incidences": 0,
                        "minimum_height": min(item.height for item in matches),
                        "maximum_height": max(item.height for item in matches),
                    }
                class_stats[key]["control_incidences"] += 1
                metadata["control_incidences"] = control_pair_id
            connection.commit()
            checkpoint(pair_handle, control_handle)
            print(
                f"[m3-control] row={n}:{u} matches={len(matches)} "
                f"checked={metadata['controls_checked']} elapsed={time.time() - started:.1f}s",
                flush=True,
            )

        duplicate_count = int(
            connection.execute(
                """
                SELECT COUNT(*) - COUNT(DISTINCT
                    domain || ':' || n || ':' || u || ':' || residue || ':'
                    || endpoint1_ordinal || ':' || endpoint2_ordinal
                )
                FROM emitted
                """
            ).fetchone()[0]
        )
        self_pairs = int(
            connection.execute(
                "SELECT COUNT(*) FROM emitted WHERE endpoint1_ordinal = endpoint2_ordinal AND endpoint1_ordinal != 0"
            ).fetchone()[0]
        )
        if duplicate_count or self_pairs:
            raise ArithmeticError("pair database contains duplicates or positive self-pairs")
        metadata["duplicate_pairs"] = duplicate_count
        metadata["positive_self_pairs"] = self_pairs
        metadata["status"] = "complete"
        metadata["stage"] = "complete"
        connection.execute("INSERT OR REPLACE INTO run_state VALUES ('status', 'complete')")
        connection.commit()
        checkpoint(pair_handle, control_handle)
        print(
            f"[complete] positive_pairs={pair_id} controls={control_pair_id} "
            f"rows={len(effective_rows)} elapsed={time.time() - started:.1f}s",
            flush=True,
        )
    connection.close()
    return metadata


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-path", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument(
        "--rows",
        type=parse_rows,
        default=(),
        help="comma-separated complete n:u row filters; omit for all input rows",
    )
    parser.add_argument("--e6-database", type=Path)
    parser.add_argument("--checkpoint-every", type=int, default=1_000)
    parser.add_argument("--progress-seconds", type=float, default=3.0)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    return parser


def main(argv: Iterable[str] | None = None) -> int:
    """CLI entry point."""
    args = _parser().parse_args(argv)
    run_probe(
        input_path=args.input_path,
        output_prefix=args.output_prefix,
        rows=args.rows,
        e6_database_path=args.e6_database,
        checkpoint_every=args.checkpoint_every,
        progress_seconds=args.progress_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=" ".join(sys.argv),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
