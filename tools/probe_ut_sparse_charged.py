#!/usr/bin/env python3
"""Exhaust the singleton/adjacent frontier of UT-R21 on top rows.

The falsification question is exact and deliberately narrow:

    Does a legal one-bottom bridge ``L=e_p`` or
    ``L=e_p+e_{p+1}`` on a coprime positive top row have a canonical parity
    cylinder whose word has its first positive denominator at the endpoint
    and whose endpoint rises?  If so, what is the first exact witness/class?

Every positive top row in the declared ``u`` interval is scanned.  The
UT-R19--UT-R21 theorem-domain flag is restricted to coprime rows, but
all-row observations are retained separately.  Arithmetic is integer-only.

Candidate, witness, row, and event records are append-only JSONL.  Atomic
metadata, checkpoint, and live-status files bind resume to this source hash
and preserve an auditable partial run.  The command-line interface records
the detached ``screen`` launch metadata expected by this repository.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import shlex
import signal
import sys
import time
from collections.abc import Callable, Iterator, Sequence
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

SCHEMA_VERSION = "ut-sparse-charged-v1"
FALSIFICATION_QUESTION = (
    "Does any legal one-bottom singleton or adjacent-pair profile on a "
    "coprime positive top row realize a rising first crossing, and if so "
    "what is the first exact witness/class?"
)

Shape = str
Pulse = Callable[[str, int, int | None], None]


@dataclass(frozen=True)
class RowGeometry:
    """Integer geometry shared by all sparse profiles on one top row."""

    u: int
    n: int
    z: int
    denominator: int
    power_three: int
    modulus: int
    coprime: bool
    increments: tuple[int, ...]
    weights: tuple[int, ...]
    mechanical_numerator: int
    ballot_barrier: tuple[int, ...]


@dataclass(frozen=True)
class SparseSpec:
    """One height-one singleton or adjacent-pair bridge."""

    shape: Shape
    position: int
    support: tuple[int, ...]


@dataclass(frozen=True)
class CarryEdge:
    """Exact UT-R20 diagnostics for one lower charged child."""

    child_kind: str
    child_support: tuple[int, ...]
    child_loss: int
    child_charged_level: int
    skip: int
    first_contact: int
    last_contact: int
    nu2_skip: int
    nu3_skip: int
    dyadic_valuation_pass: bool
    ternary_valuation_pass: bool
    ternary_equality_pass: bool
    odd_skip_gate_pass: bool
    prime_to_three_gate_pass: bool
    skip_barrier_pass: bool
    adjacent_threshold_applicable: bool
    adjacent_threshold_pass: bool | None
    carry_divisibility_pass: bool
    one_bottom_carry_refinement_pass: bool | None
    physical_skip_bound_pass: bool | None
    physical_seam_window_pass: bool | None
    child_ballot_safe: bool
    translated_cylinder_pass: bool | None
    translated_endpoint_rise_pass: bool | None


@dataclass(frozen=True)
class SparseAnalysis:
    """Exact facts and theorem-interface tests for one sparse bridge."""

    record: dict[str, Any]
    word: tuple[int, ...]
    carry_edges: tuple[CarryEdge, ...]


@dataclass(frozen=True)
class RowAnalysis:
    """A complete in-memory sparse scan of one top row."""

    geometry: RowGeometry
    candidates: tuple[SparseAnalysis, ...]
    row_record: dict[str, Any]


@dataclass(frozen=True)
class OutputPaths:
    """Durable output paths associated with one prefix."""

    candidates: Path
    witnesses: Path
    rows: Path
    events: Path
    checkpoint: Path
    metadata: Path
    status: Path

    def all_paths(self) -> tuple[Path, ...]:
        return (
            self.candidates,
            self.witnesses,
            self.rows,
            self.events,
            self.checkpoint,
            self.metadata,
            self.status,
        )


@dataclass
class ProbeState:
    """Counters reconstructed from durable candidate and row records."""

    rows_completed: int = 0
    candidates_accepted: int = 0
    singleton_candidates: int = 0
    adjacent_candidates: int = 0
    coprime_candidates: int = 0
    one_bottom_candidates: int = 0
    strict_ballot_candidates: int = 0
    positive_rise_candidates: int = 0
    all_row_target_hits: int = 0
    theorem_domain_target_hits: int = 0
    no_wrap_target_hits: int = 0
    wrap_target_hits: int = 0
    theorem_violations: int = 0
    carry_edges: int = 0
    current_u: int = 0
    current_candidate: int = 0
    current_total: int | None = None
    current_stage: str = "not_started"
    stopped_by_signal: str | None = None
    stop_reason: str | None = None
    failure: str | None = None
    complete: bool = False


@dataclass
class DeferredSignal:
    """Turn SIGINT/SIGTERM into a cooperative candidate-boundary stop."""

    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


class ProbeInterrupted(InterruptedError):
    """Raised after a heartbeat has persisted the last accepted candidate."""


def _valuation(value: int, prime: int) -> int:
    if value <= 0:
        raise ValueError("valuation requires a positive integer")
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def _source_sha256() -> str:
    return hashlib.sha256(Path(__file__).read_bytes()).hexdigest()


def _json_hash(payload: object) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(encoded).hexdigest()


def top_row(u: int) -> RowGeometry:
    """Return exact data for the least ``n`` with ``2^n>3^u``."""
    if u < 3:
        raise ValueError("the sparse bridge domain requires u >= 3")
    power_three = 3**u
    n = power_three.bit_length()
    z = n - u
    if not 1 < z < u:
        raise ArithmeticError("top row is outside the positive bridge strip")
    denominator = (1 << n) - power_three
    if denominator <= 1:
        raise ArithmeticError("top row does not have a positive denominator")
    increments = tuple(((t + 1) * z) // u - (t * z) // u for t in range(u))
    if any(item not in (0, 1) for item in increments) or sum(increments) != z:
        raise ArithmeticError("mechanical increments failed the binary row geometry")
    weights = tuple((1 << (t + (t * z) // u)) * 3 ** (u - 1 - t) for t in range(u))
    barrier = tuple(t for t in range(1, u) if (1 << (t + (t * z) // u)) > 3**t)
    return RowGeometry(
        u=u,
        n=n,
        z=z,
        denominator=denominator,
        power_three=power_three,
        modulus=1 << n,
        coprime=math.gcd(u, z) == 1,
        increments=increments,
        weights=weights,
        mechanical_numerator=sum(weights),
        ballot_barrier=barrier,
    )


def sparse_specs(geometry: RowGeometry) -> tuple[SparseSpec, ...]:
    """Enumerate every legal singleton and legal adjacent height-one bridge."""
    singleton = tuple(SparseSpec("singleton", p, (p,)) for p in range(1, geometry.u) if geometry.increments[p - 1] == 1)
    adjacent = tuple(
        SparseSpec("adjacent_pair", p, (p, p + 1)) for p in range(1, geometry.u - 1) if geometry.increments[p - 1] == 1
    )
    if len(singleton) != geometry.z - 1:
        raise ArithmeticError("singleton count disagrees with the top-row geometry")
    return singleton + adjacent


def bridge_from_spec(geometry: RowGeometry, spec: SparseSpec) -> tuple[int, ...]:
    """Materialize and validate a sparse bridge."""
    expected = (spec.position,) if spec.shape == "singleton" else (spec.position, spec.position + 1)
    if spec.shape not in {"singleton", "adjacent_pair"} or spec.support != expected:
        raise ValueError("invalid sparse specification")
    bridge = tuple(1 if t in spec.support else 0 for t in range(geometry.u + 1))
    if bridge[0] or bridge[-1]:
        raise ValueError("sparse bridge touches a forbidden endpoint")
    if any(bridge[t + 1] > bridge[t] + geometry.increments[t] for t in range(geometry.u)):
        raise ValueError("sparse bridge is not legal")
    return bridge


def word_from_bridge(geometry: RowGeometry, bridge: Sequence[int]) -> tuple[int, ...]:
    """Invert a legal maximum-rooted bridge into its binary word."""
    if len(bridge) != geometry.u + 1:
        raise ValueError("bridge has the wrong length")
    bits: list[int] = []
    gap_sum = 0
    for t in range(geometry.u):
        gap = geometry.increments[t] + bridge[t] - bridge[t + 1]
        if gap < 0:
            raise ValueError("bridge violates local legality")
        gap_sum += gap
        bits.append(1)
        bits.extend((0,) * gap)
    word = tuple(bits)
    if len(word) != geometry.n or sum(word) != geometry.u or gap_sum != geometry.z:
        raise ArithmeticError("bridge word has inconsistent row totals")
    return word


def _strict_first_positive_denominator(word: Sequence[int], pulse: Pulse | None = None) -> bool:
    odd_steps = 0
    for length, bit in enumerate(word, start=1):
        odd_steps += bit
        if length < len(word) and (1 << length) - 3**odd_steps >= 0:
            return False
        if pulse is not None and length % 256 == 0:
            pulse("checking_ballot", length, len(word))
    return (1 << len(word)) - 3**odd_steps > 0


def _translation_numerator(word: Sequence[int], pulse: Pulse | None = None) -> int:
    numerator = 0
    for t, bit in enumerate(word):
        numerator = (3 if bit else 1) * numerator + ((1 << t) if bit else 0)
        if pulse is not None and (t + 1) % 256 == 0:
            pulse("checking_translation", t + 1, len(word))
    return numerator


def _simulate_parity_cylinder(
    start: int,
    word: Sequence[int],
    pulse: Pulse | None = None,
) -> tuple[int, bool]:
    current = start
    parity_ok = True
    for ordinal, bit in enumerate(word, start=1):
        if current & 1 != bit:
            parity_ok = False
            break
        current = (3 * current + 1) // 2 if bit else current // 2
        if pulse is not None and ordinal % 256 == 0:
            pulse("checking_cylinder", ordinal, len(word))
    return current, parity_ok


def _bottom_phases(geometry: RowGeometry, support: Sequence[int]) -> tuple[int, ...]:
    support_set = set(support)
    return tuple(phase for phase in support if phase - 1 not in support_set or geometry.increments[phase - 1] == 1)


def _general_charged_level(loss: int, denominator: int) -> tuple[int, int]:
    if loss <= 0 or loss % 4:
        raise ValueError("charged loss must be a positive multiple of four")
    period = 4 * denominator
    ground_loss = ((loss - 1) % period) + 1
    level, remainder = divmod(loss - ground_loss, period)
    if remainder or ground_loss % 4 or not 0 < ground_loss <= period:
        raise ArithmeticError("charged loss decomposition failed")
    return ground_loss, level


def _fixed_e_ground(
    geometry: RowGeometry,
    *,
    endpoint_rise: int,
    cylinder_start: int,
    loss: int,
) -> tuple[int, int, int, int]:
    limit = geometry.mechanical_numerator - geometry.modulus * endpoint_rise
    maximum_quotient = (limit - 1) // geometry.denominator
    if maximum_quotient < 3:
        raise ArithmeticError("physical start did not leave a positive fixed-e ground")
    ground_start = maximum_quotient - ((maximum_quotient - 3) % 4)
    ground_loss = limit - geometry.denominator * ground_start
    start_difference = ground_start - cylinder_start
    if start_difference < 0 or start_difference % 4:
        raise ArithmeticError("physical start is outside its strict fixed-e ladder")
    level = start_difference // 4
    if loss != ground_loss + 4 * geometry.denominator * level:
        raise ArithmeticError("strict fixed-e ladder identity failed")
    if not 0 < ground_loss <= 4 * geometry.denominator or ground_loss % 4:
        raise ArithmeticError("strict fixed-e ground is outside its interval")
    return ground_start, ground_loss, ground_loss // 4, level


def _legal_singleton(geometry: RowGeometry, phase: int) -> bool:
    return 1 <= phase < geometry.u and geometry.increments[phase - 1] == 1


def _child_profiles(
    geometry: RowGeometry,
    spec: SparseSpec,
    *,
    parent_loss: int,
) -> Iterator[tuple[str, tuple[int, ...], int]]:
    if spec.shape != "adjacent_pair":
        return
    for phase in spec.support:
        child_support = (phase,)
        if not _legal_singleton(geometry, phase):
            continue
        child_loss = geometry.weights[phase] // 2
        difference = parent_loss - child_loss
        if difference > 0 and difference % (4 * geometry.denominator) == 0:
            yield "nonzero", child_support, child_loss


def _carry_edge(
    geometry: RowGeometry,
    *,
    parent_support: tuple[int, ...],
    parent_loss: int,
    parent_level: int,
    parent_s: int,
    one_bottom: bool,
    endpoint_rise: int,
    cylinder_start: int,
    child_kind: str,
    child_support: tuple[int, ...],
    child_loss: int,
) -> CarryEdge:
    parent_ground, checked_parent_level = _general_charged_level(parent_loss, geometry.denominator)
    if child_kind == "virtual_empty":
        if child_loss != 0 or parent_ground != 4 * geometry.denominator or checked_parent_level != 0:
            raise ArithmeticError("virtual empty child is outside the exceptional ground")
        child_level = -1
    else:
        child_ground, child_level = _general_charged_level(child_loss, geometry.denominator)
        if parent_ground != child_ground or checked_parent_level != parent_level:
            raise ArithmeticError("same-charge child acquired a different ladder")
    skip = parent_level - child_level
    if skip <= 0 or parent_loss - child_loss != 4 * geometry.denominator * skip:
        raise ArithmeticError("charged child skip is inconsistent")

    child_set = set(child_support)
    contacts = tuple(phase for phase in parent_support if phase not in child_set)
    first_contact, last_contact = min(contacts), max(contacts)
    nu2_skip = _valuation(skip, 2)
    nu3_skip = _valuation(skip, 3)
    alpha_first = first_contact + (first_contact * geometry.z) // geometry.u - 1
    dyadic_pass = nu2_skip == alpha_first - 2
    ternary_floor = geometry.u - last_contact - 1
    ternary_pass = nu3_skip >= ternary_floor
    ternary_equality = nu3_skip == ternary_floor
    odd_gate = skip % 2 == 0 or (first_contact == 2 and 2 not in child_set and 2 in set(parent_support))
    three_gate = skip % 3 == 0 or last_contact == geometry.u - 1
    odd_part = skip >> nu2_skip
    skip_barrier = odd_part * geometry.denominator * 3 ** (nu2_skip + 3) >= geometry.power_three
    adjacent_applicable = skip == 1
    adjacent_pass = 27 * geometry.denominator >= geometry.power_three if adjacent_applicable else None
    r_star = _valuation(parent_s, 2)
    carry_divisibility = skip % (1 << r_star) == 0
    one_bottom_refinement = skip % (1 << (r_star + 1)) == 0 if one_bottom and child_support else None
    slack = geometry.u - 3 * endpoint_rise
    physical_skip = (
        12 * geometry.denominator * skip < slack * geometry.modulus if endpoint_rise > 0 and slack > 0 else None
    )
    physical_seam = (
        (skip >= (1 << max(0, first_contact - 2))) and (skip >= 3 ** max(0, geometry.u - 1 - last_contact))
        if endpoint_rise > 0 and slack > 0
        else None
    )
    child_ballot = set(geometry.ballot_barrier).issubset(child_set)

    translated_cylinder: bool | None = None
    translated_rise: bool | None = None
    if endpoint_rise > 0:
        translated_start = cylinder_start + 4 * skip
        child_rho = geometry.mechanical_numerator - child_loss
        translated_endpoint, remainder = divmod(
            geometry.power_three * translated_start + child_rho,
            geometry.modulus,
        )
        translated_cylinder = remainder == 0
        translated_rise = translated_cylinder and translated_endpoint - translated_start == endpoint_rise

    return CarryEdge(
        child_kind=child_kind,
        child_support=child_support,
        child_loss=child_loss,
        child_charged_level=child_level,
        skip=skip,
        first_contact=first_contact,
        last_contact=last_contact,
        nu2_skip=nu2_skip,
        nu3_skip=nu3_skip,
        dyadic_valuation_pass=dyadic_pass,
        ternary_valuation_pass=ternary_pass,
        ternary_equality_pass=ternary_equality,
        odd_skip_gate_pass=odd_gate,
        prime_to_three_gate_pass=three_gate,
        skip_barrier_pass=skip_barrier,
        adjacent_threshold_applicable=adjacent_applicable,
        adjacent_threshold_pass=adjacent_pass,
        carry_divisibility_pass=carry_divisibility,
        one_bottom_carry_refinement_pass=one_bottom_refinement,
        physical_skip_bound_pass=physical_skip,
        physical_seam_window_pass=physical_seam,
        child_ballot_safe=child_ballot,
        translated_cylinder_pass=translated_cylinder,
        translated_endpoint_rise_pass=translated_rise,
    )


def analyze_spec(  # noqa: C901, PLR0915
    geometry: RowGeometry,
    spec: SparseSpec,
    *,
    ordinal: int = 1,
    pulse: Pulse | None = None,
) -> SparseAnalysis:
    """Evaluate one sparse bridge with exact UT-R13/19/20/21 diagnostics."""
    bridge = bridge_from_spec(geometry, spec)
    word = word_from_bridge(geometry, bridge)
    loss = sum(geometry.weights[phase] // 2 for phase in spec.support)
    numerator = geometry.mechanical_numerator - loss
    if loss <= 0 or loss % 4 or 6 * loss != sum(3 * geometry.weights[p] for p in spec.support):
        raise ArithmeticError("positive mass/loss identity failed")
    if _translation_numerator(word, pulse) != numerator:
        raise ArithmeticError("rooted and affine translation numerators disagree")

    inverse_three = pow(geometry.power_three, -1, geometry.modulus)
    cylinder_residue = (-numerator * inverse_three) % geometry.modulus
    cylinder_start = cylinder_residue if cylinder_residue else geometry.modulus
    endpoint, parity_ok = _simulate_parity_cylinder(cylinder_start, word, pulse)
    if not parity_ok:
        raise ArithmeticError("canonical residue did not realize the declared parity cylinder")
    affine_endpoint, affine_remainder = divmod(
        geometry.power_three * cylinder_start + numerator,
        geometry.modulus,
    )
    if affine_remainder or affine_endpoint != endpoint:
        raise ArithmeticError("affine endpoint and cylinder simulation disagree")
    endpoint_rise = endpoint - cylinder_start
    rise_numerator = numerator - geometry.denominator * cylinder_start
    if rise_numerator != geometry.modulus * endpoint_rise:
        raise ArithmeticError("endpoint-charge identity failed")

    strict_ballot = _strict_first_positive_denominator(word, pulse)
    barrier_pass = set(geometry.ballot_barrier).issubset(spec.support)
    if strict_ballot != barrier_pass:
        raise ArithmeticError("strict ballot and exact barrier tests disagree")
    positive_rise = endpoint_rise > 0
    slack = geometry.u - 3 * endpoint_rise if positive_rise else None
    slack_pass = slack is not None and slack > 0

    bottom_phases = _bottom_phases(geometry, spec.support)
    bottom_weights = tuple(3 * geometry.weights[phase] for phase in bottom_phases)
    if not bottom_weights:
        raise ArithmeticError("nonzero sparse bridge has no bottom cell")
    row_weight = 6 * loss
    minimum_bottom_weight = min(bottom_weights)
    no_wrap = row_weight - minimum_bottom_weight < 24 * geometry.denominator
    one_bottom = len(bottom_phases) == 1

    ground_start, fixed_ground_loss, ground_e, fixed_level = _fixed_e_ground(
        geometry,
        endpoint_rise=endpoint_rise,
        cylinder_start=cylinder_start,
        loss=loss,
    )
    general_ground_loss, general_level = _general_charged_level(loss, geometry.denominator)
    if (fixed_ground_loss, fixed_level) != (general_ground_loss, general_level):
        raise ArithmeticError("fixed-e and residue charged ladders disagree")
    normalized_mass = loss // 4
    if loss % 4 or fixed_ground_loss // 4 != ground_e:
        raise ArithmeticError("normalized charged mass is not integral")

    gcd_ground = math.gcd(ground_e, geometry.denominator)
    gcd_mechanical_target = math.gcd(
        geometry.mechanical_numerator - geometry.modulus * endpoint_rise,
        geometry.denominator,
    )
    gcd_identity_pass = gcd_ground == gcd_mechanical_target
    gcd_disjoint_pass = math.gcd(gcd_ground, abs(endpoint_rise)) == 1
    endpoint_torsion_gcd_pass = math.gcd(geometry.denominator, numerator) == math.gcd(
        geometry.denominator,
        abs(endpoint_rise),
    )
    endpoint_order = geometry.denominator // math.gcd(geometry.denominator, abs(endpoint_rise))
    endpoint_order_bound_pass = (
        endpoint_order * geometry.u > 3 * geometry.denominator if positive_rise and slack_pass else None
    )
    exceptional_ground = ground_e == geometry.denominator
    exceptional_residue_pass = exceptional_ground == (
        (geometry.modulus * endpoint_rise - geometry.mechanical_numerator) % geometry.denominator == 0
    )
    phase_pin_applicable = general_level == 0
    p0 = min(spec.support)
    phase_pin_pass = (
        (p0 * geometry.n) // geometry.u == _valuation(ground_e, 2) + 3 and geometry.increments[p0 - 1] == 1
        if phase_pin_applicable
        else None
    )

    carry_edges: list[CarryEdge] = []
    for child_kind, child_support, child_loss in _child_profiles(
        geometry,
        spec,
        parent_loss=loss,
    ):
        carry_edges.append(
            _carry_edge(
                geometry,
                parent_support=spec.support,
                parent_loss=loss,
                parent_level=general_level,
                parent_s=normalized_mass,
                one_bottom=one_bottom,
                endpoint_rise=endpoint_rise,
                cylinder_start=cylinder_start,
                child_kind=child_kind,
                child_support=child_support,
                child_loss=child_loss,
            )
        )

    virtual_empty = loss % (4 * geometry.denominator) == 0
    virtual_ground_edge_applicable = exceptional_ground and general_level == 0 and virtual_empty
    if virtual_ground_edge_applicable:
        carry_edges.append(
            _carry_edge(
                geometry,
                parent_support=spec.support,
                parent_loss=loss,
                parent_level=general_level,
                parent_s=normalized_mass,
                one_bottom=one_bottom,
                endpoint_rise=endpoint_rise,
                cylinder_start=cylinder_start,
                child_kind="virtual_empty",
                child_support=(),
                child_loss=0,
            )
        )

    # A height-one sparse profile has no proper nonzero subprofiles beyond
    # the legal singleton subsets tested above.
    charged_atom = not any(edge.child_kind == "nonzero" for edge in carry_edges)
    atom_threshold_pass = normalized_mass <= geometry.denominator
    carry_exponent = _valuation(normalized_mass, 2)
    carry_lock_excludes_lower = general_level < (1 << carry_exponent)
    one_bottom_carry_lock_excludes_lower = general_level < (1 << (carry_exponent + 1)) if one_bottom else None
    adjacent_rung_threshold_pass = 27 * geometry.denominator >= geometry.power_three
    adjacent_rung_seam_shape_pass = min(spec.support) == 2 and max(spec.support) == geometry.u - 1
    physical_skip_upper = (
        (slack * geometry.modulus - 1) // (12 * geometry.denominator) if positive_rise and slack_pass else None
    )

    target_all_rows = one_bottom and strict_ballot and positive_rise
    target_theorem_domain = geometry.coprime and target_all_rows
    ut_r19_applicable = geometry.coprime and strict_ballot and positive_rise
    violations: list[str] = []
    if strict_ballot and positive_rise and not slack_pass:
        violations.append("UT-R13.8 endpoint slack")
    if ut_r19_applicable:
        if not gcd_identity_pass:
            violations.append("UT-R19.2 charged-ground gcd identity")
        if not gcd_disjoint_pass:
            violations.append("UT-R19.2 ground/endpoint gcd disjointness")
        if not endpoint_torsion_gcd_pass or not endpoint_order_bound_pass:
            violations.append("UT-R18 endpoint torsion")
        if phase_pin_applicable and not phase_pin_pass:
            violations.append("UT-R19.3 charged-ground phase pin")
        if not exceptional_residue_pass:
            violations.append("UT-R19.5 exceptional-ground residue")
        for edge in carry_edges:
            required = (
                edge.dyadic_valuation_pass,
                edge.ternary_valuation_pass,
                edge.ternary_equality_pass,
                edge.odd_skip_gate_pass,
                edge.prime_to_three_gate_pass,
                edge.skip_barrier_pass,
                edge.carry_divisibility_pass,
            )
            if not all(required):
                violations.append("UT-R20 charged carry corridor")
            if edge.adjacent_threshold_applicable and not edge.adjacent_threshold_pass:
                violations.append("UT-R20.4 adjacent-rung threshold")
            if edge.one_bottom_carry_refinement_pass is False:
                violations.append("UT-R20.7 one-bottom carry lock")
            if edge.physical_skip_bound_pass is False or edge.physical_seam_window_pass is False:
                violations.append("UT-R20.6 physical carry bound")
            if edge.translated_cylinder_pass is False or edge.translated_endpoint_rise_pass is False:
                violations.append("UT-R15 charged translation")

    word_bytes = "".join(str(bit) for bit in word).encode()
    record: dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "record_type": "sparse_candidate",
        "candidate_key": f"{geometry.u}:{spec.shape}:{spec.position}",
        "ordinal": ordinal,
        "u": geometry.u,
        "n": geometry.n,
        "z": geometry.z,
        "denominator": geometry.denominator,
        "coprime_row": geometry.coprime,
        "shape": spec.shape,
        "position": spec.position,
        "support": list(spec.support),
        "word_sha256": hashlib.sha256(word_bytes).hexdigest(),
        "word_length": len(word),
        "rooted_numerator": numerator,
        "rooted_loss": loss,
        "normalized_positive_mass": normalized_mass,
        "positive_row_weight": row_weight,
        "charge": numerator % geometry.denominator,
        "strict_first_positive_denominator": strict_ballot,
        "ballot_barrier": list(geometry.ballot_barrier),
        "ballot_barrier_contained": barrier_pass,
        "parity_cylinder_realizable": parity_ok,
        "cylinder_residue": cylinder_residue,
        "least_positive_cylinder_start": cylinder_start,
        "endpoint": endpoint,
        "endpoint_rise": endpoint_rise,
        "positive_endpoint_rise": positive_rise,
        "u_minus_3e": slack,
        "ut_r13_slack_pass": slack_pass if positive_rise else None,
        "bottom_phases": list(bottom_phases),
        "bottom_count": len(bottom_phases),
        "one_bottom": one_bottom,
        "minimum_bottom_weight": minimum_bottom_weight,
        "no_wrap": no_wrap,
        "no_wrap_ut_r14_scope": geometry.coprime,
        "wrap_margin": row_weight - minimum_bottom_weight - 24 * geometry.denominator,
        "fixed_e_ground_start": ground_start,
        "fixed_e_ground_loss": fixed_ground_loss,
        "G_e": ground_e,
        "strict_fixed_e_charged_level": fixed_level,
        "fixed_e_ladder_identity_pass": True,
        "ut_r19_applicable": ut_r19_applicable,
        "ut_r19_gcd_identity_pass": gcd_identity_pass,
        "ut_r19_gcd_disjoint_pass": gcd_disjoint_pass,
        "ut_r18_endpoint_torsion_gcd_pass": endpoint_torsion_gcd_pass,
        "endpoint_charge_order": endpoint_order,
        "ut_r18_order_bound_pass": endpoint_order_bound_pass,
        "ut_r19_phase_pin_applicable": phase_pin_applicable,
        "ut_r19_phase_pin_pass": phase_pin_pass,
        "ut_r19_exceptional_ground": exceptional_ground,
        "ut_r19_exceptional_residue_pass": exceptional_residue_pass,
        "strict_nonzero_charged_child_count": sum(edge.child_kind == "nonzero" for edge in carry_edges),
        "virtual_empty_ground_child": virtual_ground_edge_applicable,
        "charged_atom": charged_atom,
        "charged_atom_mass_threshold_pass": atom_threshold_pass,
        "ut_r20_parent_scope": ut_r19_applicable,
        "ut_r20_carry_exponent": carry_exponent,
        "ut_r20_carry_lock_excludes_lower_nonzero": carry_lock_excludes_lower,
        "ut_r20_one_bottom_carry_lock_excludes_lower_nonzero": (one_bottom_carry_lock_excludes_lower),
        "ut_r20_adjacent_rung_threshold_pass": adjacent_rung_threshold_pass,
        "ut_r20_adjacent_rung_seam_shape_pass": adjacent_rung_seam_shape_pass,
        "ut_r20_physical_skip_upper": physical_skip_upper,
        "ut_r20_edges": [asdict(edge) for edge in carry_edges],
        "target_all_rows": target_all_rows,
        "target_ut_r21_coprime_domain": target_theorem_domain,
        "target_class": (
            f"{spec.shape}:{'no_wrap' if no_wrap else 'wrap'}:level_{fixed_level}" if target_all_rows else None
        ),
        "theorem_violations": violations,
    }
    return SparseAnalysis(record=record, word=word, carry_edges=tuple(carry_edges))


def analyze_profile(u: int, shape: str, position: int) -> SparseAnalysis:
    """Convenience entry point for one declared sparse profile."""
    geometry = top_row(u)
    support = (position,) if shape == "singleton" else (position, position + 1)
    return analyze_spec(geometry, SparseSpec(shape, position, support))


def _row_record(geometry: RowGeometry, records: Sequence[dict[str, Any]]) -> dict[str, Any]:
    if not records:
        raise ArithmeticError("a top row unexpectedly has no sparse candidates")
    return {
        "schema_version": SCHEMA_VERSION,
        "record_type": "row_aggregate",
        "u": geometry.u,
        "n": geometry.n,
        "z": geometry.z,
        "denominator": geometry.denominator,
        "coprime_row": geometry.coprime,
        "candidate_count": len(records),
        "singleton_count": sum(item["shape"] == "singleton" for item in records),
        "adjacent_pair_count": sum(item["shape"] == "adjacent_pair" for item in records),
        "one_bottom_count": sum(bool(item["one_bottom"]) for item in records),
        "strict_ballot_count": sum(bool(item["strict_first_positive_denominator"]) for item in records),
        "positive_rise_count": sum(bool(item["positive_endpoint_rise"]) for item in records),
        "all_row_target_hits": sum(bool(item["target_all_rows"]) for item in records),
        "theorem_domain_target_hits": sum(bool(item["target_ut_r21_coprime_domain"]) for item in records),
        "no_wrap_target_hits": sum(
            bool(item["target_ut_r21_coprime_domain"]) and bool(item["no_wrap"]) for item in records
        ),
        "wrap_target_hits": sum(
            bool(item["target_ut_r21_coprime_domain"]) and not bool(item["no_wrap"]) for item in records
        ),
        "carry_edge_count": sum(len(item["ut_r20_edges"]) for item in records),
        "theorem_violation_count": sum(len(item["theorem_violations"]) for item in records),
        "candidate_digest": _json_hash(
            [
                {
                    "candidate_key": item["candidate_key"],
                    "word_sha256": item["word_sha256"],
                    "rooted_numerator": item["rooted_numerator"],
                    "endpoint_rise": item["endpoint_rise"],
                }
                for item in records
            ]
        ),
    }


def analyze_row(u: int, pulse: Pulse | None = None) -> RowAnalysis:
    """Analyze every sparse candidate on one top row in stable order."""
    geometry = top_row(u)
    candidates = tuple(
        analyze_spec(geometry, spec, ordinal=ordinal, pulse=pulse)
        for ordinal, spec in enumerate(sparse_specs(geometry), start=1)
    )
    row = _row_record(geometry, [candidate.record for candidate in candidates])
    return RowAnalysis(geometry=geometry, candidates=candidates, row_record=row)


def output_paths(prefix: Path) -> OutputPaths:
    """Return all append-only and atomic paths for ``prefix``."""
    prefix = Path(prefix)
    parent = prefix.parent
    stem = prefix.name
    return OutputPaths(
        candidates=parent / f"{stem}_candidates.jsonl",
        witnesses=parent / f"{stem}_witnesses.jsonl",
        rows=parent / f"{stem}_rows.jsonl",
        events=parent / f"{stem}_events.jsonl",
        checkpoint=parent / f"{stem}_checkpoint.json",
        metadata=parent / f"{stem}_metadata.json",
        status=parent / f"{stem}_status.md",
    )


def _atomic_write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(f".{path.name}.tmp-{os.getpid()}")
    with temporary.open("w", encoding="utf-8") as handle:
        handle.write(content)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(temporary, path)


def _atomic_json(path: Path, payload: object) -> None:
    _atomic_write(path, json.dumps(payload, indent=2, sort_keys=True) + "\n")


def _append_jsonl(path: Path, payload: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(payload, sort_keys=True, separators=(",", ":")) + "\n")
        handle.flush()
        os.fsync(handle.fileno())


def _read_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    records: list[dict[str, Any]] = []
    with path.open(encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            try:
                value = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"truncated JSONL record at {path}:{line_number}") from exc
            if not isinstance(value, dict):
                raise ValueError(f"non-object JSONL record at {path}:{line_number}")
            records.append(value)
    return records


def _candidate_key(record: dict[str, Any]) -> str:
    key = record.get("candidate_key")
    if not isinstance(key, str):
        raise ValueError("candidate record lacks a string key")
    return key


def _state_from_records(
    candidates: Sequence[dict[str, Any]],
    rows: Sequence[dict[str, Any]],
) -> ProbeState:
    state = ProbeState(rows_completed=len(rows), candidates_accepted=len(candidates))
    state.singleton_candidates = sum(item["shape"] == "singleton" for item in candidates)
    state.adjacent_candidates = sum(item["shape"] == "adjacent_pair" for item in candidates)
    state.coprime_candidates = sum(bool(item["coprime_row"]) for item in candidates)
    state.one_bottom_candidates = sum(bool(item["one_bottom"]) for item in candidates)
    state.strict_ballot_candidates = sum(bool(item["strict_first_positive_denominator"]) for item in candidates)
    state.positive_rise_candidates = sum(bool(item["positive_endpoint_rise"]) for item in candidates)
    state.all_row_target_hits = sum(bool(item["target_all_rows"]) for item in candidates)
    state.theorem_domain_target_hits = sum(bool(item["target_ut_r21_coprime_domain"]) for item in candidates)
    state.no_wrap_target_hits = sum(
        bool(item["target_ut_r21_coprime_domain"]) and bool(item["no_wrap"]) for item in candidates
    )
    state.wrap_target_hits = sum(
        bool(item["target_ut_r21_coprime_domain"]) and not bool(item["no_wrap"]) for item in candidates
    )
    state.theorem_violations = sum(len(item["theorem_violations"]) for item in candidates)
    state.carry_edges = sum(len(item["ut_r20_edges"]) for item in candidates)
    return state


def _add_candidate_to_state(state: ProbeState, record: dict[str, Any]) -> None:
    state.candidates_accepted += 1
    state.singleton_candidates += record["shape"] == "singleton"
    state.adjacent_candidates += record["shape"] == "adjacent_pair"
    state.coprime_candidates += bool(record["coprime_row"])
    state.one_bottom_candidates += bool(record["one_bottom"])
    state.strict_ballot_candidates += bool(record["strict_first_positive_denominator"])
    state.positive_rise_candidates += bool(record["positive_endpoint_rise"])
    state.all_row_target_hits += bool(record["target_all_rows"])
    state.theorem_domain_target_hits += bool(record["target_ut_r21_coprime_domain"])
    state.no_wrap_target_hits += bool(record["target_ut_r21_coprime_domain"]) and bool(record["no_wrap"])
    state.wrap_target_hits += bool(record["target_ut_r21_coprime_domain"]) and not bool(record["no_wrap"])
    state.theorem_violations += len(record["theorem_violations"])
    state.carry_edges += len(record["ut_r20_edges"])


def _witness_payload(record: dict[str, Any], *, witness_kind: str) -> dict[str, Any]:
    geometry = top_row(int(record["u"]))
    support = tuple(int(item) for item in record["support"])
    spec = SparseSpec(str(record["shape"]), int(record["position"]), support)
    exact_word = "".join(str(bit) for bit in word_from_bridge(geometry, bridge_from_spec(geometry, spec)))
    return {
        "schema_version": SCHEMA_VERSION,
        "record_type": "sparse_witness",
        "witness_key": f"{witness_kind}:{record['candidate_key']}",
        "witness_kind": witness_kind,
        "minimality_order": "(u, singleton-before-adjacent, position)",
        "falsification_question": FALSIFICATION_QUESTION,
        "exact_binary_word": exact_word,
        "candidate": record,
    }


def _required_witnesses(record: dict[str, Any]) -> tuple[dict[str, Any], ...]:
    witnesses: list[dict[str, Any]] = []
    if record["target_all_rows"]:
        kind = "ut_r21_domain_target" if record["target_ut_r21_coprime_domain"] else "noncoprime_all_row_target"
        witnesses.append(_witness_payload(record, witness_kind=kind))
    if record["theorem_violations"]:
        witnesses.append(_witness_payload(record, witness_kind="proved_interface_violation"))
    return tuple(witnesses)


def _status_text(
    *,
    state: ProbeState,
    paths: OutputPaths,
    min_u: int,
    max_u: int,
    source_hash: str,
    session_name: str,
    log_path: Path,
) -> str:
    outcome = "exact witness found" if state.theorem_domain_target_hits else "no witness on completed domain"
    if not state.complete:
        outcome = "partial; no claim beyond accepted candidate records"
    return f"""# UT Sparse Charged Probe — Live Status

- schema: `{SCHEMA_VERSION}`
- source SHA-256: `{source_hash}`
- declared domain: `{min_u} <= u <= {max_u}`; every positive top row
- current stage: `{state.current_stage}`
- current row/candidate: `u={state.current_u}`, `{state.current_candidate}/{state.current_total}`
- rows completed: `{state.rows_completed}`
- candidates durably accepted: `{state.candidates_accepted}`
- UT-R21 coprime-domain rising first-crossing hits: `{state.theorem_domain_target_hits}`
- all-row hits (including noncoprime controls): `{state.all_row_target_hits}`
- proved-interface violations: `{state.theorem_violations}`
- outcome: **{outcome}**
- detached session: `{session_name}`
- detached log: `{log_path}`
- status check: `screen -ls | rg {shlex.quote(session_name)}`
- candidates: `{paths.candidates}`
- witnesses: `{paths.witnesses}`
- row aggregates: `{paths.rows}`
- events: `{paths.events}`
- checkpoint: `{paths.checkpoint}`

Falsification question: {FALSIFICATION_QUESTION}
"""


def run_probe(  # noqa: C901, PLR0915
    *,
    min_u: int,
    max_u: int,
    output_prefix: Path,
    resume: bool = False,
    heartbeat_seconds: float = 2.0,
    stop_after_candidates: int | None = None,
    session_name: str | None = None,
    log_path: Path | None = None,
    command: str | None = None,
) -> ProbeState:
    """Run or resume the streaming sparse charged census."""
    if min_u < 3 or max_u < min_u:
        raise ValueError("require 3 <= min_u <= max_u")
    if heartbeat_seconds <= 0:
        raise ValueError("heartbeat_seconds must be positive")
    if stop_after_candidates is not None and stop_after_candidates < 1:
        raise ValueError("stop_after_candidates must be positive")

    prefix = Path(output_prefix)
    paths = output_paths(prefix)
    paths.candidates.parent.mkdir(parents=True, exist_ok=True)
    source_hash = _source_sha256()
    session = session_name or f"ut_sparse_{prefix.name}"
    exact_log_path = Path(log_path) if log_path is not None else prefix.with_suffix(".log")
    exact_command = command or " ".join(shlex.quote(item) for item in sys.argv)
    config = {"min_u": min_u, "max_u": max_u, "source_sha256": source_hash}

    if not resume:
        existing = [path for path in paths.all_paths() if path.exists()]
        if existing:
            raise FileExistsError(f"refusing to overwrite existing outputs: {existing}")
        for stream_path in (paths.candidates, paths.witnesses, paths.rows, paths.events):
            _atomic_write(stream_path, "")
        _atomic_json(
            paths.checkpoint,
            {
                "schema_version": SCHEMA_VERSION,
                "config": config,
                "state": asdict(ProbeState(current_u=min_u)),
            },
        )
    else:
        if not paths.checkpoint.exists():
            raise FileNotFoundError("resume requires an existing checkpoint")
        checkpoint = json.loads(paths.checkpoint.read_text(encoding="utf-8"))
        if checkpoint.get("schema_version") != SCHEMA_VERSION or checkpoint.get("config") != config:
            raise ValueError("resume checkpoint schema, domain, or source hash does not match")

    candidate_records = _read_jsonl(paths.candidates)
    candidates_by_key: dict[str, dict[str, Any]] = {}
    for record in candidate_records:
        key = _candidate_key(record)
        previous = candidates_by_key.setdefault(key, record)
        if previous != record:
            raise ValueError(f"conflicting durable candidate records for {key}")
    if len(candidates_by_key) != len(candidate_records):
        raise ValueError("duplicate durable candidate keys require manual audit")
    row_records = _read_jsonl(paths.rows)
    rows_by_u: dict[int, dict[str, Any]] = {}
    for record in row_records:
        u = int(record["u"])
        previous = rows_by_u.setdefault(u, record)
        if previous != record:
            raise ValueError(f"conflicting row aggregates for u={u}")
    if len(rows_by_u) != len(row_records):
        raise ValueError("duplicate row aggregates require manual audit")
    state = _state_from_records(candidate_records, row_records)
    witness_records = _read_jsonl(paths.witnesses)
    witness_keys = {str(record["witness_key"]) for record in witness_records}
    for record in candidate_records:
        for witness in _required_witnesses(record):
            key = str(witness["witness_key"])
            if key not in witness_keys:
                _append_jsonl(paths.witnesses, witness)
                witness_keys.add(key)

    if resume and bool(json.loads(paths.checkpoint.read_text(encoding="utf-8"))["state"].get("complete")):
        state.complete = True
        state.current_stage = "complete"
        return state

    metadata: dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "source_sha256": source_hash,
        "source_path": str(Path(__file__).resolve()),
        "falsification_question": FALSIFICATION_QUESTION,
        "domain": {
            "min_u": min_u,
            "max_u": max_u,
            "rows": "least n with 2^n > 3^u for every declared u",
            "theorem_domain": "gcd(u,n-u)=1; noncoprime rows retained as controls",
            "profiles": "every legal L=e_p and L=e_p+e_{p+1}",
        },
        "arithmetic": "arbitrary-precision Python integers; no floating-point predicates",
        "resume_binding": config,
        "detached_launch": {
            "required_pattern": "screen -dmS NAME /bin/zsh SCRIPT",
            "session_name": session,
            "command": exact_command,
            "log_path": str(exact_log_path),
            "status_command": f"screen -ls | rg {shlex.quote(session)}",
        },
        "artifacts": {name: str(path) for name, path in asdict(paths).items()},
        "record_semantics": {
            "candidates": "one durable exact record per sparse bridge",
            "witnesses": "every rising first-crossing target and any proved-interface violation",
            "rows": "one aggregate after every candidate on the row is durable",
            "events": "start/resume, row boundaries, heartbeats, stop, failure, completion",
        },
        "started_unix": time.time(),
        "last_state": asdict(state),
    }

    deferred = DeferredSignal()
    old_handlers: dict[int, Any] = {}
    for signum in (signal.SIGINT, signal.SIGTERM):
        old_handlers[signum] = signal.getsignal(signum)
        signal.signal(signum, deferred.request)

    last_heartbeat = 0.0

    def persist(stage: str, completed: int, total: int | None, *, force: bool = False) -> None:
        nonlocal last_heartbeat
        state.current_stage = stage
        state.current_candidate = completed
        state.current_total = total
        now = time.monotonic()
        if not force and now - last_heartbeat < heartbeat_seconds:
            if deferred.signal_name is not None:
                raise ProbeInterrupted
            return
        last_heartbeat = now
        checkpoint_payload = {
            "schema_version": SCHEMA_VERSION,
            "config": config,
            "updated_unix": time.time(),
            "state": asdict(state),
        }
        _atomic_json(paths.checkpoint, checkpoint_payload)
        metadata["last_state"] = asdict(state)
        metadata["updated_unix"] = time.time()
        _atomic_json(paths.metadata, metadata)
        _atomic_write(
            paths.status,
            _status_text(
                state=state,
                paths=paths,
                min_u=min_u,
                max_u=max_u,
                source_hash=source_hash,
                session_name=session,
                log_path=exact_log_path,
            ),
        )
        print(
            f"[ut-sparse] stage={stage} u={state.current_u} "
            f"candidate={completed}/{total} accepted={state.candidates_accepted} "
            f"targets={state.theorem_domain_target_hits}",
            flush=True,
        )
        if deferred.signal_name is not None:
            raise ProbeInterrupted

    try:
        event_name = "resume" if resume else "start"
        _append_jsonl(
            paths.events,
            {
                "schema_version": SCHEMA_VERSION,
                "event": event_name,
                "unix_time": time.time(),
                "config": config,
                "accepted_candidates": state.candidates_accepted,
            },
        )
        persist(event_name, 0, None, force=True)

        for u in range(min_u, max_u + 1):
            state.current_u = u
            geometry = top_row(u)
            specs = sparse_specs(geometry)
            expected_keys = {f"{u}:{spec.shape}:{spec.position}" for spec in specs}
            if u in rows_by_u:
                if not expected_keys.issubset(candidates_by_key):
                    raise ValueError(f"completed row u={u} lacks durable candidate records")
                continue
            _append_jsonl(
                paths.events,
                {
                    "schema_version": SCHEMA_VERSION,
                    "event": "row_start",
                    "unix_time": time.time(),
                    "u": u,
                    "n": geometry.n,
                    "z": geometry.z,
                    "candidate_total": len(specs),
                },
            )
            persist("row_start", 0, len(specs), force=True)
            row_candidates: list[dict[str, Any]] = []
            for ordinal, spec in enumerate(specs, start=1):
                key = f"{u}:{spec.shape}:{spec.position}"
                if key in candidates_by_key:
                    row_candidates.append(candidates_by_key[key])
                    continue
                if deferred.signal_name is not None:
                    raise ProbeInterrupted
                analysis = analyze_spec(
                    geometry,
                    spec,
                    ordinal=ordinal,
                    pulse=lambda stage, done, total: persist(stage, done, total),
                )
                record = analysis.record
                _append_jsonl(paths.candidates, record)
                candidates_by_key[key] = record
                row_candidates.append(record)
                _add_candidate_to_state(state, record)
                for witness in _required_witnesses(record):
                    witness_key = str(witness["witness_key"])
                    if witness_key not in witness_keys:
                        _append_jsonl(paths.witnesses, witness)
                        witness_keys.add(witness_key)
                        _append_jsonl(
                            paths.events,
                            {
                                "schema_version": SCHEMA_VERSION,
                                "event": "witness",
                                "unix_time": time.time(),
                                "witness_key": witness_key,
                            },
                        )
                persist("candidate_accepted", ordinal, len(specs), force=True)
                if stop_after_candidates is not None and state.candidates_accepted >= stop_after_candidates:
                    state.stop_reason = "candidate cap reached"
                    raise ProbeInterrupted

            row_candidates.sort(key=lambda item: int(item["ordinal"]))
            if {str(item["candidate_key"]) for item in row_candidates} != expected_keys:
                raise ArithmeticError(f"row u={u} candidate ledger is incomplete")
            row_record = _row_record(geometry, row_candidates)
            _append_jsonl(paths.rows, row_record)
            rows_by_u[u] = row_record
            state.rows_completed += 1
            _append_jsonl(
                paths.events,
                {
                    "schema_version": SCHEMA_VERSION,
                    "event": "row_complete",
                    "unix_time": time.time(),
                    **row_record,
                },
            )
            persist("row_complete", len(specs), len(specs), force=True)

        state.complete = True
        state.current_stage = "complete"
        state.current_u = max_u
        _append_jsonl(
            paths.events,
            {
                "schema_version": SCHEMA_VERSION,
                "event": "complete",
                "unix_time": time.time(),
                "state": asdict(state),
            },
        )
        persist("complete", state.current_candidate, state.current_total, force=True)
        return state
    except ProbeInterrupted:
        state.stopped_by_signal = deferred.signal_name
        if state.stop_reason is None:
            state.stop_reason = f"signal {deferred.signal_name}"
        deferred.signal_name = None
        state.current_stage = "stopped_partial"
        _append_jsonl(
            paths.events,
            {
                "schema_version": SCHEMA_VERSION,
                "event": "stopped_partial",
                "unix_time": time.time(),
                "reason": state.stop_reason,
                "state": asdict(state),
            },
        )
        persist("stopped_partial", state.current_candidate, state.current_total, force=True)
        return state
    except Exception as exc:
        state.failure = f"{type(exc).__name__}: {exc}"
        state.current_stage = "failed"
        _append_jsonl(
            paths.events,
            {
                "schema_version": SCHEMA_VERSION,
                "event": "failure",
                "unix_time": time.time(),
                "failure": state.failure,
                "state": asdict(state),
            },
        )
        persist("failed", state.current_candidate, state.current_total, force=True)
        raise
    finally:
        for signum, handler in old_handlers.items():
            signal.signal(signum, handler)


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-u", type=int, default=3)
    parser.add_argument("--max-u", type=int, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--stop-after-candidates", type=int)
    parser.add_argument("--session-name")
    parser.add_argument("--log-path", type=Path)
    parser.add_argument("--command")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point."""
    args = _parser().parse_args(argv)
    state = run_probe(
        min_u=args.min_u,
        max_u=args.max_u,
        output_prefix=args.output_prefix,
        resume=args.resume,
        heartbeat_seconds=args.heartbeat_seconds,
        stop_after_candidates=args.stop_after_candidates,
        session_name=args.session_name,
        log_path=args.log_path,
        command=args.command,
    )
    return 0 if state.complete or state.stop_reason is not None else 1


if __name__ == "__main__":
    raise SystemExit(main())
