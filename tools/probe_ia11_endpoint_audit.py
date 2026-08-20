#!/usr/bin/env python3
"""Audit IA-11 collision normalization and CRT coverage on the SSR-E1 panel.

The probe consumes the reviewed streamed bridge ledger rather than rerunning
the underlying SSR tower reconstruction.  It converts every legal bridge to
its gap ideal, evaluates the promoted flat-core endpoint, separates legacy
height-scaled endpoint collisions from genuine flat collisions, and computes
the exact CRT coverage complex of every input row.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import os
import sys
import time
from collections import Counter, defaultdict
from collections.abc import Iterable, Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import TextIO

CANONICAL_INPUT_SHA256 = "92241e32ee56ce88b2bdff05c37e6af19413124406a22107253d0ae62ccc1dae"

PROFILE_FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "ordinal",
    "bridge",
    "height",
    "raw_endpoint",
    "height_normalized_raw_endpoint",
    "flat_endpoint",
    "flat_endpoint_is_unit",
    "terminal_hit",
    "ideal",
    "ideal_size",
    "coverage_mask",
)

COLLISION_FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "pair_kind",
    "left_ordinal",
    "right_ordinal",
    "left_bridge",
    "right_bridge",
    "left_height",
    "right_height",
    "raw_endpoint",
    "left_flat_endpoint",
    "right_flat_endpoint",
    "is_flat_collision",
    "nested",
    "component_count",
    "support_size",
    "exponent_span",
    "component_cells",
    "component_sizes",
    "component_signs",
    "component_weights",
    "component_spans",
    "component_min_counts",
    "component_max_counts",
    "signed_weight_sum_mod_d",
    "minimal_signed_circuit",
)

DIVISOR_FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "divisor",
    "hit_count",
    "within_linear_range",
    "theorem_check",
)

NONFACE_FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "mask",
    "vertex_count",
    "prime_powers",
    "product",
    "failure_type",
)

ROW_FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "prime_powers",
    "legal_profiles_including_zero",
    "positive_profiles",
    "row_normalization_unit",
    "normalization_failures",
    "terminal_hits",
    "legacy_collision_pairs",
    "legacy_same_height_pairs",
    "legacy_pairs_surviving_flat_normalization",
    "flat_collision_pairs",
    "flat_collision_fibers",
    "maximum_flat_fiber_size",
    "coverage_face_count",
    "minimal_nonface_count",
    "marginal_minimal_nonfaces",
    "correlational_minimal_nonfaces",
    "smallest_missed_divisor",
    "linear_range_failures",
)


@dataclass(frozen=True)
class OutputPaths:
    """Durable artifacts for one run prefix."""

    profiles: Path
    legacy_collisions: Path
    flat_collisions: Path
    divisors: Path
    nonfaces: Path
    rows: Path
    events: Path
    checkpoint: Path
    summary: Path

    def all_paths(self) -> tuple[Path, ...]:
        return (
            self.profiles,
            self.legacy_collisions,
            self.flat_collisions,
            self.divisors,
            self.nonfaces,
            self.rows,
            self.events,
            self.checkpoint,
            self.summary,
        )


@dataclass(frozen=True)
class Profile:
    """One input bridge in both endpoint coordinates."""

    ordinal: int
    bridge: tuple[int, ...]
    height: int
    raw_endpoint: int
    flat_endpoint: int
    terminal_hit: bool
    ideal: frozenset[int]
    coverage_mask: int


@dataclass
class RowState:
    """Streaming state for one exact row."""

    u: int
    z: int
    denominator: int
    alpha: int
    prime_powers: tuple[int, ...]
    divisors: tuple[int, ...]
    profiles: list[Profile] = field(default_factory=list)
    raw_fibers: dict[int, list[Profile]] = field(default_factory=lambda: defaultdict(list))
    flat_fibers: dict[int, list[Profile]] = field(default_factory=lambda: defaultdict(list))
    hit_counts: Counter[int] = field(default_factory=Counter)
    observed_coverage_masks: set[int] = field(default_factory=lambda: {0})
    normalization_candidates: set[int] = field(default_factory=set)
    legacy_collision_pairs: int = 0
    legacy_same_height_pairs: int = 0
    legacy_pairs_surviving_flat: int = 0
    flat_collision_pairs: int = 0

    @property
    def n(self) -> int:
        return self.u + self.z


def output_paths(prefix: Path) -> OutputPaths:
    """Return compact artifact paths for ``prefix``."""
    return OutputPaths(
        profiles=prefix.with_name(prefix.name + "-profiles.csv"),
        legacy_collisions=prefix.with_name(prefix.name + "-legacy-collisions.csv"),
        flat_collisions=prefix.with_name(prefix.name + "-flat-collisions.csv"),
        divisors=prefix.with_name(prefix.name + "-divisors.csv"),
        nonfaces=prefix.with_name(prefix.name + "-nonfaces.csv"),
        rows=prefix.with_name(prefix.name + "-rows.csv"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def _extended_gcd(left: int, right: int) -> tuple[int, int, int]:
    if right == 0:
        return left, 1, 0
    common, x_value, y_value = _extended_gcd(right, left % right)
    return common, y_value, x_value - (left // right) * y_value


def inverse_knight_unit(u: int, z: int, modulus: int) -> int:
    """Return the inverse canonical Knight unit modulo ``modulus``."""
    common, r_value, s_value = _extended_gcd(u, z)
    if common != 1 or math.gcd(modulus, 6) != 1:
        raise ValueError("inverse Knight unit requires coprime exponents and modulus coprime to six")
    inverse_two = pow(2, -1, modulus)
    two_thirds = 2 * pow(3, -1, modulus) % modulus
    alpha = pow(inverse_two, r_value, modulus) * pow(two_thirds, s_value, modulus) % modulus
    if 2 * pow(alpha, u, modulus) % modulus != 1:
        raise ArithmeticError("inverse Knight unit failed its u-power identity")
    if 3 * pow(alpha, z, modulus) % modulus != 2 % modulus:
        raise ArithmeticError("inverse Knight unit failed its z-power identity")
    return alpha


def ideal_from_bridge(u: int, z: int, bridge: Sequence[int]) -> frozenset[int]:
    """Return the SDP-R18 gap ideal of a rooted legal bridge."""
    values = tuple(int(value) for value in bridge)
    if len(values) != u + 1 or values[0] != 0 or values[-1] != 0:
        raise ValueError("bridge must have zero endpoints and length u + 1")
    if any(value < 0 for value in values):
        raise ValueError("bridge heights must be nonnegative")
    apery = [0] * u
    for phase, height in enumerate(values[:-1]):
        residue = phase * z % u
        apery[residue] = residue + u * height
    ideal = frozenset(
        residue + u * level for residue, exponent in enumerate(apery) for level in range((exponent - residue) // u)
    )
    return ideal


def flat_endpoint(ideal: Iterable[int], *, alpha: int, modulus: int) -> int:
    """Evaluate the promoted flat-core endpoint on one gap ideal."""
    return (1 + (alpha - 1) * sum(pow(alpha, gap, modulus) for gap in ideal)) % modulus


def factor_prime_powers(value: int) -> tuple[tuple[int, int, int], ...]:
    """Return ``(prime, exponent, prime_power)`` factors of ``value``."""
    if value <= 1:
        raise ValueError("factorization requires an integer greater than one")
    remaining = value
    factors: list[tuple[int, int, int]] = []
    prime = 2
    while prime * prime <= remaining:
        if remaining % prime:
            prime = 3 if prime == 2 else prime + 2
            continue
        exponent = 0
        prime_power = 1
        while remaining % prime == 0:
            remaining //= prime
            exponent += 1
            prime_power *= prime
        factors.append((prime, exponent, prime_power))
        prime = 3 if prime == 2 else prime + 2
    if remaining > 1:
        factors.append((remaining, 1, remaining))
    if math.prod(prime_power for _, _, prime_power in factors) != value:
        raise ArithmeticError("factorization did not reconstruct the denominator")
    return tuple(factors)


def divisors_from_factors(factors: Sequence[tuple[int, int, int]]) -> tuple[int, ...]:
    """Enumerate all divisors greater than one from a prime-power factorization."""
    divisors = [1]
    for prime, exponent, _ in factors:
        divisors = [base * prime**power for base in divisors for power in range(exponent + 1)]
    return tuple(sorted(divisor for divisor in divisors if divisor > 1))


def coverage_mask(endpoint: int, prime_powers: Sequence[int]) -> int:
    """Return the mask of full prime powers dividing ``endpoint``."""
    mask = 0
    for index, prime_power in enumerate(prime_powers):
        if endpoint % prime_power == 0:
            mask |= 1 << index
    return mask


def _semigroup_contains(value: int, u: int, z: int) -> bool:
    if value < 0:
        return False
    return any((value - u_count * u) % z == 0 for u_count in range(value // u + 1))


def gap_components(cells: Iterable[int], *, u: int, z: int) -> tuple[tuple[int, ...], ...]:
    """Return connected components of the induced undirected gap Hasse graph."""
    remaining = set(cells)
    components: list[tuple[int, ...]] = []
    while remaining:
        seed = min(remaining)
        remaining.remove(seed)
        stack = [seed]
        component = {seed}
        while stack:
            current = stack.pop()
            for neighbor in (current - u, current + u, current - z, current + z):
                if neighbor in remaining:
                    remaining.remove(neighbor)
                    component.add(neighbor)
                    stack.append(neighbor)
        components.append(tuple(sorted(component)))
    return tuple(sorted(components, key=lambda component: (component[0], len(component), component)))


def _extremal_counts(component: Sequence[int], *, u: int, z: int) -> tuple[int, int]:
    minima = sum(
        not any(other != value and _semigroup_contains(value - other, u, z) for other in component)
        for value in component
    )
    maxima = sum(
        not any(other != value and _semigroup_contains(other - value, u, z) for other in component)
        for value in component
    )
    return minima, maxima


def _is_minimal_zero_relation(signed_weights: Sequence[int], modulus: int) -> bool:
    if sum(signed_weights) % modulus != 0:
        return False
    count = len(signed_weights)
    reachable = {(0, 0)}
    for weight in signed_weights:
        reachable |= {((residue + weight) % modulus, size + 1) for residue, size in tuple(reachable)}
    return not any(residue == 0 and 0 < size < count for residue, size in reachable)


def collision_record(
    left: Profile,
    right: Profile,
    *,
    state: RowState,
    pair_kind: str,
) -> dict[str, object]:
    """Return the exact meet/join component record for one profile pair."""
    intersection = left.ideal & right.ideal
    union = left.ideal | right.ideal
    skew = union - intersection
    components = gap_components(skew, u=state.u, z=state.z)
    left_only = left.ideal - right.ideal
    signs: list[int] = []
    weights: list[int] = []
    spans: list[int] = []
    minimum_counts: list[int] = []
    maximum_counts: list[int] = []
    for component in components:
        component_set = set(component)
        if component_set <= left_only:
            sign = 1
        elif component_set <= right.ideal - left.ideal:
            sign = -1
        else:
            raise ArithmeticError("one skew component crosses both sides of the ideal pair")
        signs.append(sign)
        weight = (
            (state.alpha - 1) * sum(pow(state.alpha, gap, state.denominator) for gap in component) % state.denominator
        )
        weights.append(weight)
        spans.append(component[-1] - component[0])
        minimum_count, maximum_count = _extremal_counts(component, u=state.u, z=state.z)
        minimum_counts.append(minimum_count)
        maximum_counts.append(maximum_count)
    signed_weights = [sign * weight for sign, weight in zip(signs, weights, strict=True)]
    signed_sum = sum(signed_weights) % state.denominator
    is_flat_collision = left.flat_endpoint == right.flat_endpoint
    if is_flat_collision != (signed_sum == 0):
        raise ArithmeticError("flat endpoint difference and component relation disagree")
    return {
        "n": state.n,
        "u": state.u,
        "z": state.z,
        "denominator": state.denominator,
        "pair_kind": pair_kind,
        "left_ordinal": left.ordinal,
        "right_ordinal": right.ordinal,
        "left_bridge": json.dumps(left.bridge, separators=(",", ":")),
        "right_bridge": json.dumps(right.bridge, separators=(",", ":")),
        "left_height": left.height,
        "right_height": right.height,
        "raw_endpoint": left.raw_endpoint if left.raw_endpoint == right.raw_endpoint else "",
        "left_flat_endpoint": left.flat_endpoint,
        "right_flat_endpoint": right.flat_endpoint,
        "is_flat_collision": int(is_flat_collision),
        "nested": int(left.ideal <= right.ideal or right.ideal <= left.ideal),
        "component_count": len(components),
        "support_size": len(skew),
        "exponent_span": max(skew) - min(skew) if skew else 0,
        "component_cells": json.dumps(components, separators=(",", ":")),
        "component_sizes": json.dumps([len(component) for component in components], separators=(",", ":")),
        "component_signs": json.dumps(signs, separators=(",", ":")),
        "component_weights": json.dumps(weights, separators=(",", ":")),
        "component_spans": json.dumps(spans, separators=(",", ":")),
        "component_min_counts": json.dumps(minimum_counts, separators=(",", ":")),
        "component_max_counts": json.dumps(maximum_counts, separators=(",", ":")),
        "signed_weight_sum_mod_d": signed_sum,
        "minimal_signed_circuit": int(_is_minimal_zero_relation(signed_weights, state.denominator)),
    }


def _all_faces(observed_masks: Iterable[int]) -> set[int]:
    faces = {0}
    for mask in observed_masks:
        submask = mask
        while True:
            faces.add(submask)
            if submask == 0:
                break
            submask = (submask - 1) & mask
    return faces


def minimal_nonfaces(faces: set[int], vertex_count: int) -> tuple[int, ...]:
    """Return every inclusion-minimal missing nonempty face."""
    missing = []
    for mask in range(1, 1 << vertex_count):
        if mask in faces:
            continue
        if all((mask & ~(1 << index)) in faces for index in range(vertex_count) if mask & (1 << index)):
            missing.append(mask)
    return tuple(missing)


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _write_json_atomic(path: Path, value: object) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(temporary, path)


def _write_event(handle: TextIO, event: dict[str, object]) -> None:
    handle.write(json.dumps(event, sort_keys=True) + "\n")
    handle.flush()


def _summary_text(metadata: dict[str, object]) -> str:
    return "\n".join(
        [
            "# IA-11 Small-Panel Synchronization Audit",
            "",
            f"Status: {metadata['status']}",
            "",
            f"- input: `{metadata['input_path']}`",
            f"- input SHA-256: `{metadata['input_sha256']}`",
            f"- profiles processed: `{metadata['profiles_processed']}`",
            f"- rows completed: `{metadata['rows_completed']}`",
            f"- legacy collision pairs: `{metadata['legacy_collision_pairs']}`",
            f"- legacy pairs surviving flat normalization: `{metadata['legacy_pairs_surviving_flat']}`",
            f"- flat collision pairs: `{metadata['flat_collision_pairs']}`",
            f"- minimal nonfaces: `{metadata['minimal_nonfaces']}`",
            f"- linear-range theorem failures: `{metadata['linear_range_failures']}`",
            f"- profiles: `{metadata['profiles_path']}`",
            f"- legacy collisions: `{metadata['legacy_collisions_path']}`",
            f"- flat collisions: `{metadata['flat_collisions_path']}`",
            f"- divisors: `{metadata['divisors_path']}`",
            f"- nonfaces: `{metadata['nonfaces_path']}`",
            f"- rows: `{metadata['rows_path']}`",
            f"- events: `{metadata['events_path']}`",
            f"- checkpoint: `{metadata['checkpoint_path']}`",
            f"- log: `{metadata['log_path']}`",
            f"- session: `{metadata['session_name']}`",
            f"- command: `{metadata['command']}`",
            "",
            "This is an exact finite probe outcome on the fixed SSR-E1 panel; "
            "it does not extrapolate beyond that domain.",
            "",
        ]
    )


def _checkpoint(metadata: dict[str, object], paths: OutputPaths) -> None:
    _write_json_atomic(paths.checkpoint, metadata)
    paths.summary.write_text(_summary_text(metadata), encoding="utf-8")


def _new_row_state(source: dict[str, str]) -> RowState:
    u = int(source["u"])
    z = int(source["z"])
    denominator = int(source["denominator"])
    if int(source["n"]) != u + z or denominator != (1 << (u + z)) - 3**u:
        raise ArithmeticError("input row coordinates and denominator disagree")
    factors = factor_prime_powers(denominator)
    prime_powers = tuple(prime_power for _, _, prime_power in factors)
    return RowState(
        u=u,
        z=z,
        denominator=denominator,
        alpha=inverse_knight_unit(u, z, denominator),
        prime_powers=prime_powers,
        divisors=divisors_from_factors(factors),
    )


def _profile_from_source(source: dict[str, str], state: RowState) -> Profile:
    bridge = tuple(int(value) for value in json.loads(source["bridge"]))
    height = int(source["height"])
    if height != max(bridge) or height < 1:
        raise ArithmeticError("input height and positive bridge disagree")
    ideal = ideal_from_bridge(state.u, state.z, bridge)
    endpoint = flat_endpoint(ideal, alpha=state.alpha, modulus=state.denominator)
    terminal_hit = bool(int(source["terminal_hit"]))
    if terminal_hit != (endpoint == 0):
        raise ArithmeticError("SSR terminal hit and flat endpoint zero disagree")
    return Profile(
        ordinal=int(source["ordinal"]),
        bridge=bridge,
        height=height,
        raw_endpoint=int(source["endpoint_class"]),
        flat_endpoint=endpoint,
        terminal_hit=terminal_hit,
        ideal=ideal,
        coverage_mask=coverage_mask(endpoint, state.prime_powers),
    )


def _profile_record(profile: Profile, state: RowState) -> dict[str, object]:
    normalized = profile.raw_endpoint * pow(2, 1 - profile.height, state.denominator) % state.denominator
    return {
        "n": state.n,
        "u": state.u,
        "z": state.z,
        "denominator": state.denominator,
        "ordinal": profile.ordinal,
        "bridge": json.dumps(profile.bridge, separators=(",", ":")),
        "height": profile.height,
        "raw_endpoint": profile.raw_endpoint,
        "height_normalized_raw_endpoint": normalized,
        "flat_endpoint": profile.flat_endpoint,
        "flat_endpoint_is_unit": int(math.gcd(profile.flat_endpoint, state.denominator) == 1),
        "terminal_hit": int(profile.terminal_hit),
        "ideal": json.dumps(sorted(profile.ideal), separators=(",", ":")),
        "ideal_size": len(profile.ideal),
        "coverage_mask": profile.coverage_mask,
    }


def _accept_profile(
    profile: Profile,
    state: RowState,
    *,
    legacy_writer: csv.DictWriter,
    flat_writer: csv.DictWriter,
    legacy_handle: TextIO,
    flat_handle: TextIO,
) -> None:
    normalized = profile.raw_endpoint * pow(2, 1 - profile.height, state.denominator) % state.denominator
    if math.gcd(profile.flat_endpoint, state.denominator) == 1:
        state.normalization_candidates.add(
            normalized * pow(profile.flat_endpoint, -1, state.denominator) % state.denominator
        )

    for prior in state.raw_fibers[profile.raw_endpoint]:
        record = collision_record(prior, profile, state=state, pair_kind="legacy_ssr")
        legacy_writer.writerow(record)
        legacy_handle.flush()
        state.legacy_collision_pairs += 1
        state.legacy_same_height_pairs += int(prior.height == profile.height)
        state.legacy_pairs_surviving_flat += int(prior.flat_endpoint == profile.flat_endpoint)
    state.raw_fibers[profile.raw_endpoint].append(profile)

    for prior in state.flat_fibers[profile.flat_endpoint]:
        record = collision_record(prior, profile, state=state, pair_kind="flat_core")
        flat_writer.writerow(record)
        flat_handle.flush()
        state.flat_collision_pairs += 1
    state.flat_fibers[profile.flat_endpoint].append(profile)

    for divisor in state.divisors:
        if profile.flat_endpoint % divisor == 0:
            state.hit_counts[divisor] += 1
    state.observed_coverage_masks.add(profile.coverage_mask)
    state.profiles.append(profile)


def _finalize_row(  # noqa: C901
    state: RowState,
    *,
    divisor_writer: csv.DictWriter,
    nonface_writer: csv.DictWriter,
    row_writer: csv.DictWriter,
    divisor_handle: TextIO,
    nonface_handle: TextIO,
    row_handle: TextIO,
) -> dict[str, object]:
    if len(state.normalization_candidates) != 1:
        raise ArithmeticError("row did not determine one endpoint normalization unit")
    normalization_unit = next(iter(state.normalization_candidates))
    if math.gcd(normalization_unit, state.denominator) != 1:
        raise ArithmeticError("row endpoint normalization is not a unit")
    normalization_failures = 0
    for profile in state.profiles:
        expected = (
            normalization_unit * pow(2, profile.height - 1, state.denominator) * profile.flat_endpoint
        ) % state.denominator
        normalization_failures += int(expected != profile.raw_endpoint)
    if normalization_failures:
        raise ArithmeticError("height-scaled flat endpoint failed to reconstruct the SSR endpoint")

    expected_profiles = math.comb(state.n, state.u) // state.n - 1
    if len(state.profiles) != expected_profiles:
        raise ArithmeticError("input row population disagrees with the rational-Catalan count")

    linear_failures = 0
    for divisor in state.divisors:
        hit_count = state.hit_counts[divisor]
        within_linear = divisor <= state.z
        theorem_check = "pass" if not within_linear or hit_count > 0 else "fail"
        linear_failures += int(theorem_check == "fail")
        divisor_writer.writerow(
            {
                "n": state.n,
                "u": state.u,
                "z": state.z,
                "denominator": state.denominator,
                "divisor": divisor,
                "hit_count": hit_count,
                "within_linear_range": int(within_linear),
                "theorem_check": theorem_check,
            }
        )
    divisor_handle.flush()
    if linear_failures:
        raise ArithmeticError("small-divisor saturation theorem check failed")

    faces = _all_faces(state.observed_coverage_masks)
    nonfaces = minimal_nonfaces(faces, len(state.prime_powers))
    marginal = correlational = 0
    for mask in nonfaces:
        selected = [prime_power for index, prime_power in enumerate(state.prime_powers) if mask & (1 << index)]
        failure_type = "marginal" if len(selected) == 1 else "correlational"
        marginal += int(failure_type == "marginal")
        correlational += int(failure_type == "correlational")
        nonface_writer.writerow(
            {
                "n": state.n,
                "u": state.u,
                "z": state.z,
                "denominator": state.denominator,
                "mask": mask,
                "vertex_count": len(selected),
                "prime_powers": json.dumps(selected, separators=(",", ":")),
                "product": math.prod(selected),
                "failure_type": failure_type,
            }
        )
    nonface_handle.flush()

    missed_divisors = [divisor for divisor in state.divisors if state.hit_counts[divisor] == 0]
    flat_fiber_sizes = [len(fiber) for fiber in state.flat_fibers.values()]
    row_record: dict[str, object] = {
        "n": state.n,
        "u": state.u,
        "z": state.z,
        "denominator": state.denominator,
        "prime_powers": json.dumps(state.prime_powers, separators=(",", ":")),
        "legal_profiles_including_zero": len(state.profiles) + 1,
        "positive_profiles": len(state.profiles),
        "row_normalization_unit": normalization_unit,
        "normalization_failures": normalization_failures,
        "terminal_hits": sum(profile.terminal_hit for profile in state.profiles),
        "legacy_collision_pairs": state.legacy_collision_pairs,
        "legacy_same_height_pairs": state.legacy_same_height_pairs,
        "legacy_pairs_surviving_flat_normalization": state.legacy_pairs_surviving_flat,
        "flat_collision_pairs": state.flat_collision_pairs,
        "flat_collision_fibers": sum(size > 1 for size in flat_fiber_sizes),
        "maximum_flat_fiber_size": max(flat_fiber_sizes, default=0),
        "coverage_face_count": len(faces),
        "minimal_nonface_count": len(nonfaces),
        "marginal_minimal_nonfaces": marginal,
        "correlational_minimal_nonfaces": correlational,
        "smallest_missed_divisor": min(missed_divisors) if missed_divisors else "",
        "linear_range_failures": linear_failures,
    }
    row_writer.writerow(row_record)
    row_handle.flush()
    return row_record


def run_probe(  # noqa: C901, PLR0913
    *,
    input_path: Path,
    output_prefix: Path,
    heartbeat_seconds: float,
    checkpoint_every: int,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO | None,
) -> dict[str, object]:
    """Run the fixed-panel audit with streaming, checkpointed outputs."""
    if heartbeat_seconds <= 0 or checkpoint_every < 1:
        raise ValueError("heartbeat and checkpoint intervals must be positive")
    if not input_path.is_file():
        raise FileNotFoundError(input_path)
    paths = output_paths(output_prefix)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    for path in paths.all_paths():
        if path.exists():
            raise FileExistsError(f"refusing to overwrite existing output: {path}")

    input_sha256 = _sha256(input_path)
    metadata: dict[str, object] = {
        "status": "running",
        "input_path": str(input_path),
        "input_sha256": input_sha256,
        "profiles_processed": 0,
        "rows_completed": 0,
        "legacy_collision_pairs": 0,
        "legacy_pairs_surviving_flat": 0,
        "flat_collision_pairs": 0,
        "minimal_nonfaces": 0,
        "linear_range_failures": 0,
        "current": None,
        "profiles_path": str(paths.profiles),
        "legacy_collisions_path": str(paths.legacy_collisions),
        "flat_collisions_path": str(paths.flat_collisions),
        "divisors_path": str(paths.divisors),
        "nonfaces_path": str(paths.nonfaces),
        "rows_path": str(paths.rows),
        "events_path": str(paths.events),
        "checkpoint_path": str(paths.checkpoint),
        "summary_path": str(paths.summary),
        "log_path": str(log_path),
        "session_name": session_name,
        "command": command,
        "started_unix": time.time(),
    }
    _checkpoint(metadata, paths)

    with (
        input_path.open(newline="", encoding="utf-8") as input_handle,
        paths.profiles.open("w", newline="", encoding="utf-8") as profile_handle,
        paths.legacy_collisions.open("w", newline="", encoding="utf-8") as legacy_handle,
        paths.flat_collisions.open("w", newline="", encoding="utf-8") as flat_handle,
        paths.divisors.open("w", newline="", encoding="utf-8") as divisor_handle,
        paths.nonfaces.open("w", newline="", encoding="utf-8") as nonface_handle,
        paths.rows.open("w", newline="", encoding="utf-8") as row_handle,
        paths.events.open("w", encoding="utf-8") as event_handle,
    ):
        reader = csv.DictReader(input_handle)
        required = {"n", "u", "z", "denominator", "ordinal", "bridge", "height", "endpoint_class", "terminal_hit"}
        if reader.fieldnames is None or not required <= set(reader.fieldnames):
            raise ValueError("input bridge ledger is missing required columns")
        profile_writer = csv.DictWriter(profile_handle, fieldnames=PROFILE_FIELDS)
        legacy_writer = csv.DictWriter(legacy_handle, fieldnames=COLLISION_FIELDS)
        flat_writer = csv.DictWriter(flat_handle, fieldnames=COLLISION_FIELDS)
        divisor_writer = csv.DictWriter(divisor_handle, fieldnames=DIVISOR_FIELDS)
        nonface_writer = csv.DictWriter(nonface_handle, fieldnames=NONFACE_FIELDS)
        row_writer = csv.DictWriter(row_handle, fieldnames=ROW_FIELDS)
        for writer in (profile_writer, legacy_writer, flat_writer, divisor_writer, nonface_writer, row_writer):
            writer.writeheader()
        for handle in (profile_handle, legacy_handle, flat_handle, divisor_handle, nonface_handle, row_handle):
            handle.flush()

        state: RowState | None = None
        last_heartbeat = time.monotonic()

        def finalize_current() -> None:
            nonlocal state
            if state is None:
                return
            row_record = _finalize_row(
                state,
                divisor_writer=divisor_writer,
                nonface_writer=nonface_writer,
                row_writer=row_writer,
                divisor_handle=divisor_handle,
                nonface_handle=nonface_handle,
                row_handle=row_handle,
            )
            metadata["rows_completed"] = int(metadata["rows_completed"]) + 1
            metadata["legacy_collision_pairs"] = int(metadata["legacy_collision_pairs"]) + state.legacy_collision_pairs
            metadata["legacy_pairs_surviving_flat"] = (
                int(metadata["legacy_pairs_surviving_flat"]) + state.legacy_pairs_surviving_flat
            )
            metadata["flat_collision_pairs"] = int(metadata["flat_collision_pairs"]) + state.flat_collision_pairs
            metadata["minimal_nonfaces"] = int(metadata["minimal_nonfaces"]) + int(row_record["minimal_nonface_count"])
            metadata["linear_range_failures"] = int(metadata["linear_range_failures"]) + int(
                row_record["linear_range_failures"]
            )
            metadata["current"] = {"row": [state.n, state.u], "stage": "complete"}
            _write_event(event_handle, {"event": "row_complete", **row_record})
            _checkpoint(metadata, paths)
            if out is not None:
                print(
                    f"[row-complete] row=({state.n},{state.u}) profiles={len(state.profiles)} "
                    f"legacy={state.legacy_collision_pairs} flat={state.flat_collision_pairs} "
                    f"nonfaces={row_record['minimal_nonface_count']}",
                    file=out,
                    flush=True,
                )
            state = None

        for source in reader:
            key = (int(source["u"]), int(source["z"]), int(source["denominator"]))
            if state is None or key != (state.u, state.z, state.denominator):
                finalize_current()
                state = _new_row_state(source)
                _write_event(event_handle, {"event": "row_start", "n": state.n, "u": state.u, "z": state.z})
                if out is not None:
                    print(
                        f"[progress] row=({state.n},{state.u}) z={state.z} D={state.denominator} start",
                        file=out,
                        flush=True,
                    )
            profile = _profile_from_source(source, state)
            profile_writer.writerow(_profile_record(profile, state))
            _accept_profile(
                profile,
                state,
                legacy_writer=legacy_writer,
                flat_writer=flat_writer,
                legacy_handle=legacy_handle,
                flat_handle=flat_handle,
            )
            metadata["profiles_processed"] = int(metadata["profiles_processed"]) + 1

            if len(state.profiles) % checkpoint_every == 0:
                profile_handle.flush()
                metadata["current"] = {
                    "row": [state.n, state.u],
                    "profiles": len(state.profiles),
                    "legacy_collision_pairs": state.legacy_collision_pairs,
                    "flat_collision_pairs": state.flat_collision_pairs,
                    "hit_counts": dict(sorted(state.hit_counts.items())),
                    "coverage_masks": sorted(state.observed_coverage_masks),
                }
                _checkpoint(metadata, paths)
            now = time.monotonic()
            if now - last_heartbeat >= heartbeat_seconds:
                profile_handle.flush()
                if out is not None:
                    print(
                        f"[heartbeat] row=({state.n},{state.u}) profiles={len(state.profiles)} "
                        f"legacy={state.legacy_collision_pairs} flat={state.flat_collision_pairs}",
                        file=out,
                        flush=True,
                    )
                last_heartbeat = now

        finalize_current()

    if input_sha256 == CANONICAL_INPUT_SHA256:
        expected = {
            "profiles_processed": 5840,
            "rows_completed": 13,
            "legacy_collision_pairs": 51,
        }
        for key, value in expected.items():
            if int(metadata[key]) != value:
                raise ArithmeticError(f"canonical SSR-E1 cross-check failed for {key}")
    if int(metadata["linear_range_failures"]):
        raise ArithmeticError("completed probe retained a linear-range theorem failure")

    metadata["status"] = "complete"
    metadata["current"] = None
    metadata["completed_unix"] = time.time()
    _checkpoint(metadata, paths)
    if out is not None:
        print(
            f"[complete] rows={metadata['rows_completed']} profiles={metadata['profiles_processed']} "
            f"legacy={metadata['legacy_collision_pairs']} flat={metadata['flat_collision_pairs']} "
            f"nonfaces={metadata['minimal_nonfaces']}",
            file=out,
            flush=True,
        )
    return metadata


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--checkpoint-every", type=int, default=25)
    parser.add_argument("--session-name", default="ia11_sync_01")
    parser.add_argument("--log-path", type=Path, required=True)
    args = parser.parse_args()
    run_probe(
        input_path=args.input,
        output_prefix=args.output_prefix,
        heartbeat_seconds=args.heartbeat_seconds,
        checkpoint_every=args.checkpoint_every,
        session_name=args.session_name,
        log_path=args.log_path,
        command=" ".join(sys.argv),
        out=sys.stdout,
    )


if __name__ == "__main__":
    main()
