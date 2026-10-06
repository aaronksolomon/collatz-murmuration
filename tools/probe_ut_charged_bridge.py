#!/usr/bin/env python3
"""Exhaust exact charged bridge fibers on positive first-crossing top rows.

For each ``u`` the probe takes the least ``n`` with ``2**n > 3**u``, puts
``z = n - u`` and ``D = 2**n - 3**u``, and enumerates every maximum-rooted
legal bridge

``L_0 = L_u = 0`` and ``0 <= L_{t+1} <= L_t + a_t``.

Two definitions that could otherwise be ambiguous are fixed here.

* The primary *charged ground* is UT-R14's strict nonzero ground: the greatest
  integer strictly below the mechanical numerator that has both the profile's
  residue modulo ``D`` and the row's common residue modulo four.  It need not
  decode.  If the zero bridge shares the charge, UT-R19.5's mechanical virtual
  rung is exposed separately and is never counted as a proper nonzero child.
* H2 is tested on every strict-first-crossing-ballot profile that has a
  comparable lower charged child, whether or not the source cylinder rises.
  This separates preservation of the ballot language from the additional
  cylinder-realizability condition in H1.

All arithmetic is arbitrary-precision integer arithmetic.  Completed rows,
minimal witnesses, and attempt-tagged partial stage chunks stream to JSONL.
The current row is retained in memory, with an optional exact profile guard.
Atomic checkpoint, metadata, and live-status files make a detached run
auditable; ``--resume`` restarts only an interrupted row and requires an exact
source/mechanics fingerprint match.
"""

from __future__ import annotations

import argparse
import hashlib
import inspect
import json
import math
import os
import shlex
import signal
import sys
import time
from collections import defaultdict
from collections.abc import Callable, Iterator, Sequence
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

SCHEMA_VERSION = "ut-charged-bridge-v2"
MECHANICS_VERSION = "ut-r13-r15-strict-nonzero-ladder-v1"
Bridge = tuple[int, ...]
Word = tuple[int, ...]
ProgressCallback = Callable[[str, int, int | None], None]
PartialSink = Callable[[dict[str, object]], None]
StopCallback = Callable[[], bool]


@dataclass(frozen=True)
class RowGeometry:
    """Exact positive top-row geometry for one odd-step count."""

    u: int
    n: int
    z: int
    denominator: int
    increments: tuple[int, ...]


@dataclass(frozen=True)
class ProfileFacts:
    """Exact rooted-word and cylinder facts for one legal bridge."""

    bridge: Bridge
    gaps: tuple[int, ...]
    word: Word
    numerator: int
    loss: int
    charge: int
    strict_first_crossing_ballot: bool
    cylinder_residue: int
    cylinder_start: int
    endpoint: int
    endpoint_rise: int
    admits_rising_cylinder: bool
    rising_cylinder_start_count: int
    ut_r13_slack_u_minus_3e: int | None
    realizable_rising_first_crossing: bool


@dataclass(frozen=True)
class ChargedProfile:
    """One nonzero profile placed on UT-R14's strict nonzero ladder."""

    facts: ProfileFacts
    charged_ground_numerator: int
    charged_level: int
    comparable_children: tuple[Bridge, ...]
    ballot_safe_children: tuple[Bridge, ...]
    has_mechanical_virtual_child: bool
    mechanical_virtual_child_ballot_safe: bool


@dataclass(frozen=True)
class ChildTranslation:
    """Exact cylinder and endpoint translation along one charged child edge."""

    root_jump: int
    cylinder_wraps: int
    child_residue: int
    endpoint_rise_increment: int
    endpoint_shift: int
    translated_physical_start: int
    translated_physical_endpoint: int
    translated_physical_endpoint_rise: int


@dataclass(frozen=True)
class RowAnalysis:
    """Complete exact analysis of one top row."""

    geometry: RowGeometry
    mechanical_numerator: int
    mechanical_profile: ProfileFacts
    profiles: tuple[ChargedProfile, ...]
    row_record: dict[str, object]
    witness_records: tuple[dict[str, object], ...]


@dataclass(frozen=True)
class HypothesisPanel:
    """Exact H1/H2 eligible, passing, and failing profile sets."""

    h1_eligible: tuple[ChargedProfile, ...]
    h1_passes: tuple[ChargedProfile, ...]
    h1_failures: tuple[ChargedProfile, ...]
    h2_eligible: tuple[ChargedProfile, ...]
    h2_passes: tuple[ChargedProfile, ...]
    h2_failures: tuple[ChargedProfile, ...]


@dataclass(frozen=True)
class OutputPaths:
    """Durable artifacts belonging to one output prefix."""

    rows: Path
    witnesses: Path
    partials: Path
    events: Path
    checkpoint: Path
    metadata: Path
    status: Path

    def all_paths(self) -> tuple[Path, ...]:
        """Return all artifact paths in deterministic order."""
        return (
            self.rows,
            self.witnesses,
            self.partials,
            self.events,
            self.checkpoint,
            self.metadata,
            self.status,
        )


@dataclass
class ProbeState:
    """Counters persisted throughout a finite charged-bridge run."""

    rows_completed: int = 0
    coprime_rows_completed: int = 0
    noncoprime_rows_completed: int = 0
    profiles_enumerated: int = 0
    nonzero_profiles_scored: int = 0
    charge_fibers: int = 0
    comparable_child_edges: int = 0
    mechanical_virtual_child_edges: int = 0
    child_translation_checks: int = 0
    virtual_child_translation_checks: int = 0
    h1_eligible: int = 0
    h1_passes: int = 0
    h1_counterexamples: int = 0
    h2_eligible: int = 0
    h2_passes: int = 0
    h2_counterexamples: int = 0
    current_u: int = 3
    current_stage: str = "not_started"
    current_progress: int = 0
    current_total: int | None = None
    stopped_by_signal: str | None = None
    failure: str | None = None
    complete: bool = False


@dataclass
class DeferredSignal:
    """Cooperatively record the first requested termination signal."""

    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        """Remember the first signal and let exact inner work yield safely."""
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


class ProbeInterrupted(RuntimeError):
    """Internal cooperative-stop marker; an interrupted row is not committed."""


def top_row(u: int) -> RowGeometry:
    """Return the least positive-denominator row for ``u`` odd steps."""
    if u < 1:
        raise ValueError("u must be positive")
    power_three = 3**u
    n = power_three.bit_length()
    z = n - u
    if not 0 < z < u:
        raise ArithmeticError("top row is outside the maximum-rooted bridge domain")
    increments = tuple(((t + 1) * z) // u - (t * z) // u for t in range(u))
    denominator = (1 << n) - power_three
    if denominator <= 0 or sum(increments) != z:
        raise ArithmeticError("invalid positive top-row geometry")
    return RowGeometry(
        u=u,
        n=n,
        z=z,
        denominator=denominator,
        increments=increments,
    )


def mechanical_increments(u: int, z: int) -> tuple[int, ...]:
    """Return the lower-mechanical increments for a valid bridge row."""
    if u < 1 or not 0 < z < u:
        raise ValueError("mechanical increments require u >= 1 and 0 < z < u")
    return tuple(((t + 1) * z) // u - (t * z) // u for t in range(u))


def legal_bridges(u: int, z: int) -> Iterator[Bridge]:
    """Yield every endpoint-zero legal maximum-rooted bridge exactly once."""
    increments = mechanical_increments(u, z)
    partial = [0]

    def visit(t: int) -> Iterator[Bridge]:
        if t == u:
            yield tuple(partial)
            return
        next_heights: Sequence[int]
        if t == u - 1:
            next_heights = (0,)
        else:
            next_heights = range(partial[-1] + increments[t] + 1)
        for height in next_heights:
            partial.append(height)
            yield from visit(t + 1)
            partial.pop()

    yield from visit(0)


def bridge_gaps(bridge: Sequence[int], *, u: int, z: int) -> tuple[int, ...]:
    """Invert a legal bridge into its rooted zero-gap composition."""
    if len(bridge) != u + 1 or bridge[0] != 0 or bridge[-1] != 0:
        raise ValueError("bridge must have length u + 1 and zero endpoints")
    if any(height < 0 for height in bridge):
        raise ValueError("bridge heights must be nonnegative")
    increments = mechanical_increments(u, z)
    gaps = tuple(increments[t] + bridge[t] - bridge[t + 1] for t in range(u))
    if any(gap < 0 for gap in gaps) or sum(gaps) != z:
        raise ValueError("bridge violates maximum-rooted local legality")
    return gaps


def word_from_bridge(bridge: Sequence[int], *, u: int, z: int) -> Word:
    """Return the rooted binary word encoded by one legal bridge."""
    bits: list[int] = []
    for gap in bridge_gaps(bridge, u=u, z=z):
        bits.append(1)
        bits.extend((0,) * gap)
    word = tuple(bits)
    if len(word) != u + z or sum(word) != u:
        raise ArithmeticError("bridge word has inconsistent row counts")
    return word


def mechanical_weights(u: int, z: int) -> tuple[int, ...]:
    """Return exact rooted mechanical numerator weights."""
    mechanical_increments(u, z)
    return tuple((1 << (t + (t * z) // u)) * 3 ** (u - 1 - t) for t in range(u))


def rooted_numerator(bridge: Sequence[int], *, u: int, z: int) -> int:
    """Evaluate the exact rooted translation numerator of a legal bridge."""
    bridge_gaps(bridge, u=u, z=z)
    numerator = 0
    for t, weight in enumerate(mechanical_weights(u, z)):
        divisor = 1 << bridge[t]
        quotient, remainder = divmod(weight, divisor)
        if remainder:
            raise ArithmeticError("legal bridge height did not divide its rooted weight")
        numerator += quotient
    return numerator


def translation_numerator(word: Sequence[int]) -> int:
    """Return ``rho`` from the exact affine word recurrence."""
    numerator = 0
    for t, bit in enumerate(word):
        if bit not in (0, 1):
            raise ValueError("word bits must be zero or one")
        numerator = (3 if bit else 1) * numerator + ((1 << t) if bit else 0)
    return numerator


def strict_first_crossing_ballot(word: Sequence[int]) -> bool:
    """Return whether every proper denominator is negative and the last positive."""
    if not word:
        raise ValueError("word must be nonempty")
    odd_steps = 0
    for length, bit in enumerate(word, start=1):
        if bit not in (0, 1):
            raise ValueError("word bits must be zero or one")
        odd_steps += bit
        denominator = (1 << length) - 3**odd_steps
        if length < len(word) and denominator >= 0:
            return False
    return (1 << len(word)) - 3**odd_steps > 0


def cylinder_residue(word: Sequence[int]) -> int:
    """Return the unique start residue modulo ``2**len(word)`` for ``word``."""
    residue = 0
    numerator = 0
    coefficient = 1
    for t, bit in enumerate(word):
        if bit not in (0, 1):
            raise ValueError("word bits must be zero or one")
        state_numerator = coefficient * residue + numerator
        if state_numerator % (1 << t):
            raise ArithmeticError("partial cylinder residue lost integrality")
        if ((state_numerator >> t) & 1) != bit:
            residue += 1 << t
        numerator = (3 if bit else 1) * numerator + ((1 << t) if bit else 0)
        if bit:
            coefficient *= 3
    return residue


def simulate_word(start: int, word: Sequence[int]) -> tuple[int, ...]:
    """Apply an exact binary Collatz word, rejecting any parity mismatch."""
    if start <= 0:
        raise ValueError("start must be positive")
    states = [start]
    current = start
    for bit in word:
        if current & 1 != bit:
            raise ValueError("start does not realize the declared word")
        current = (3 * current + 1) // 2 if bit else current // 2
        states.append(current)
    return tuple(states)


def _profile_facts(
    geometry: RowGeometry,
    bridge: Bridge,
    *,
    weights: Sequence[int],
    mechanical_numerator: int,
) -> ProfileFacts:
    gaps = bridge_gaps(bridge, u=geometry.u, z=geometry.z)
    word = word_from_bridge(bridge, u=geometry.u, z=geometry.z)
    numerator = sum(weight // (1 << bridge[t]) for t, weight in enumerate(weights))
    if numerator != translation_numerator(word):
        raise ArithmeticError("rooted and affine numerator formulas disagree")
    loss = mechanical_numerator - numerator
    if loss < 0 or loss % 4:
        raise ArithmeticError("rooted loss is outside the exact four-lattice")

    residue = cylinder_residue(word)
    modulus = 1 << geometry.n
    if not 0 <= residue < modulus:
        raise ArithmeticError("cylinder residue is outside its canonical interval")
    cylinder_start = residue if residue else modulus
    states = simulate_word(cylinder_start, word)
    endpoint = states[-1]
    affine_total = 3**geometry.u * cylinder_start + numerator
    affine_endpoint, affine_remainder = divmod(affine_total, modulus)
    if affine_remainder or affine_endpoint != endpoint:
        raise ArithmeticError("cylinder simulation and affine endpoint disagree")
    rise_numerator = numerator - geometry.denominator * cylinder_start
    endpoint_rise, rise_remainder = divmod(rise_numerator, modulus)
    if rise_remainder or endpoint_rise != endpoint - cylinder_start:
        raise ArithmeticError("endpoint-charge identity failed on the cylinder start")

    ballot = strict_first_crossing_ballot(word)
    rising = endpoint_rise > 0
    rising_start_count = (endpoint_rise - 1) // geometry.denominator + 1 if rising else 0
    realizable_rising_first_crossing = ballot and rising
    ut_r13_slack = geometry.u - 3 * endpoint_rise if realizable_rising_first_crossing else None
    return ProfileFacts(
        bridge=bridge,
        gaps=gaps,
        word=word,
        numerator=numerator,
        loss=loss,
        charge=numerator % geometry.denominator,
        strict_first_crossing_ballot=ballot,
        cylinder_residue=residue,
        cylinder_start=cylinder_start,
        endpoint=endpoint,
        endpoint_rise=endpoint_rise,
        admits_rising_cylinder=rising,
        rising_cylinder_start_count=rising_start_count,
        ut_r13_slack_u_minus_3e=ut_r13_slack,
        realizable_rising_first_crossing=realizable_rising_first_crossing,
    )


def profile_facts(u: int, bridge: Sequence[int]) -> ProfileFacts:
    """Return exact profile facts on the positive top row for ``u``."""
    geometry = top_row(u)
    exact_bridge = tuple(bridge)
    weights = mechanical_weights(geometry.u, geometry.z)
    mechanical_numerator = sum(weights)
    return _profile_facts(
        geometry,
        exact_bridge,
        weights=weights,
        mechanical_numerator=mechanical_numerator,
    )


def _componentwise_lower(child: Bridge, parent: Bridge) -> bool:
    return child != parent and all(left <= right for left, right in zip(child, parent, strict=True))


def charged_child_cylinder_wrap(
    parent_residue: int,
    root_jump: int,
    modulus: int,
) -> tuple[int, int]:
    """Return canonical wrap count and residue for a charged child edge."""
    if not 0 < parent_residue < modulus:
        raise ValueError("parent residue must be canonical and nonzero")
    if root_jump <= 0 or root_jump % 4:
        raise ValueError("root jump must be a positive multiple of four")
    return divmod(parent_residue + root_jump, modulus)


def _verify_physical_child_translation(
    parent: ChargedProfile,
    child: ChargedProfile,
    root_jump: int,
) -> tuple[int, int, int]:
    """Directly verify UT-R15.5 at the translated physical start."""
    translated_start = parent.facts.cylinder_start + root_jump
    translated_states = simulate_word(translated_start, child.facts.word)
    translated_endpoint = translated_states[-1]
    if translated_endpoint != parent.facts.endpoint + root_jump:
        raise ArithmeticError("UT-R15 physical endpoint translation failed")
    translated_rise = translated_endpoint - translated_start
    if translated_rise != parent.facts.endpoint_rise:
        raise ArithmeticError("UT-R15 did not preserve the physical endpoint rise")
    return translated_start, translated_endpoint, translated_rise


def verify_child_translation(
    parent: ChargedProfile,
    child: ChargedProfile,
    geometry: RowGeometry,
) -> ChildTranslation:
    """Verify the exact cylinder/endpoint translation along a charged edge."""
    if child.facts.charge != parent.facts.charge:
        raise ValueError("child does not lie in the parent's charge fiber")
    if child.charged_level >= parent.charged_level:
        raise ValueError("child is not on a lower charged level")
    if not _componentwise_lower(child.facts.bridge, parent.facts.bridge):
        raise ValueError("child is not componentwise lower")

    numerator_jump = child.facts.numerator - parent.facts.numerator
    root_jump, jump_remainder = divmod(numerator_jump, geometry.denominator)
    if jump_remainder or root_jump <= 0 or root_jump % 4:
        raise ArithmeticError("charged child jump is not a positive four-step")
    expected_jump = 4 * (parent.charged_level - child.charged_level)
    if root_jump != expected_jump:
        raise ArithmeticError("charged level and numerator jump disagree")

    modulus = 1 << geometry.n
    cylinder_wraps, expected_residue = charged_child_cylinder_wrap(
        parent.facts.cylinder_residue,
        root_jump,
        modulus,
    )
    if expected_residue != child.facts.cylinder_residue:
        raise ArithmeticError("charged child cylinder translation failed")
    if expected_residue == 0:
        raise ArithmeticError("top-row rooted word unexpectedly has zero cylinder residue")

    rise_increment = cylinder_wraps * geometry.denominator
    if child.facts.endpoint_rise != parent.facts.endpoint_rise + rise_increment:
        raise ArithmeticError("charged child endpoint-rise translation failed")
    endpoint_shift = root_jump - cylinder_wraps * 3**geometry.u
    if child.facts.endpoint != parent.facts.endpoint + endpoint_shift:
        raise ArithmeticError("charged child endpoint-state translation failed")

    translated_start, translated_endpoint, translated_rise = _verify_physical_child_translation(
        parent, child, root_jump
    )
    return ChildTranslation(
        root_jump=root_jump,
        cylinder_wraps=cylinder_wraps,
        child_residue=expected_residue,
        endpoint_rise_increment=rise_increment,
        endpoint_shift=endpoint_shift,
        translated_physical_start=translated_start,
        translated_physical_endpoint=translated_endpoint,
        translated_physical_endpoint_rise=translated_rise,
    )


def _mechanical_virtual_profile(
    source: ChargedProfile,
    mechanical: ProfileFacts,
) -> ChargedProfile:
    """Place the zero bridge on virtual rung ``-1`` of its strict fiber."""
    if not source.has_mechanical_virtual_child:
        raise ValueError("source does not have the exceptional mechanical virtual child")
    return ChargedProfile(
        facts=mechanical,
        charged_ground_numerator=source.charged_ground_numerator,
        charged_level=-1,
        comparable_children=(),
        ballot_safe_children=(),
        has_mechanical_virtual_child=False,
        mechanical_virtual_child_ballot_safe=False,
    )


def verify_mechanical_virtual_translation(
    source: ChargedProfile,
    mechanical: ProfileFacts,
    geometry: RowGeometry,
) -> ChildTranslation:
    """Verify UT-R15 translation to UT-R19's separately typed virtual rung."""
    return verify_child_translation(
        source,
        _mechanical_virtual_profile(source, mechanical),
        geometry,
    )


def _profile_order(profile: ChargedProfile) -> tuple[int, Bridge]:
    return profile.charged_level, profile.facts.bridge


def _closest_child(
    source: ChargedProfile,
    children: Sequence[Bridge],
    by_bridge: dict[Bridge, ChargedProfile],
) -> ChargedProfile:
    if not children:
        raise ValueError("cannot select from an empty child set")
    return min(
        (by_bridge[bridge] for bridge in children),
        key=lambda child: (source.charged_level - child.charged_level, child.facts.bridge),
    )


def _profile_payload(profile: ChargedProfile) -> dict[str, object]:
    facts = profile.facts
    return {
        "bridge": list(facts.bridge),
        "gaps": list(facts.gaps),
        "word": "".join(str(bit) for bit in facts.word),
        "rooted_numerator": facts.numerator,
        "rooted_loss": facts.loss,
        "charge": facts.charge,
        "charged_ground_numerator": profile.charged_ground_numerator,
        "charged_level": profile.charged_level,
        "strict_first_crossing_ballot": facts.strict_first_crossing_ballot,
        "cylinder_residue": facts.cylinder_residue,
        "least_positive_cylinder_start": facts.cylinder_start,
        "endpoint": facts.endpoint,
        "endpoint_rise": facts.endpoint_rise,
        "admits_rising_cylinder": facts.admits_rising_cylinder,
        "rising_cylinder_start_count": facts.rising_cylinder_start_count,
        "ut_r13_slack_u_minus_3e": facts.ut_r13_slack_u_minus_3e,
        "realizable_rising_first_crossing": facts.realizable_rising_first_crossing,
        "strict_nonzero_comparable_lower_charged_children": len(profile.comparable_children),
        "strict_nonzero_ballot_safe_children": len(profile.ballot_safe_children),
        "has_mechanical_virtual_child": profile.has_mechanical_virtual_child,
        "mechanical_virtual_child_ballot_safe": profile.mechanical_virtual_child_ballot_safe,
    }


def _witness_record(
    *,
    hypothesis: str,
    outcome: str,
    source: ChargedProfile,
    child: ChargedProfile | None,
    geometry: RowGeometry,
) -> dict[str, object]:
    record: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "record_type": "minimal_hypothesis_witness",
        "hypothesis": hypothesis,
        "outcome": outcome,
        "minimality_order": "(u, charged_level, bridge_lexicographic)",
        "u": geometry.u,
        "n": geometry.n,
        "z": geometry.z,
        "denominator": geometry.denominator,
        "source": _profile_payload(source),
        "child": _profile_payload(child) if child is not None else None,
        "child_translation": None,
    }
    if child is not None:
        record["child_translation"] = asdict(verify_child_translation(source, child, geometry))
    return record


def _partial_record(
    *,
    geometry: RowGeometry,
    stage: str,
    start_ordinal: int,
    end_ordinal: int,
    payload: dict[str, object],
) -> dict[str, object]:
    """Build one exact append-only partial-stage record."""
    return {
        "schema_version": SCHEMA_VERSION,
        "record_type": "partial_stage_chunk",
        "u": geometry.u,
        "n": geometry.n,
        "z": geometry.z,
        "denominator": geometry.denominator,
        "gcd_n_u": math.gcd(geometry.n, geometry.u),
        "row_stratum": "coprime" if math.gcd(geometry.n, geometry.u) == 1 else "noncoprime",
        "stage": stage,
        "start_ordinal": start_ordinal,
        "end_ordinal": end_ordinal,
        "count": end_ordinal - start_ordinal + 1,
        **payload,
    }


def _facts_chunk_payload(profiles: Sequence[ProfileFacts]) -> dict[str, object]:
    """Return reproducible aggregate evidence for an enumerated profile chunk."""
    digest = hashlib.sha256()
    for facts in profiles:
        encoded = json.dumps(
            {
                "bridge": facts.bridge,
                "numerator": facts.numerator,
                "loss": facts.loss,
                "charge": facts.charge,
                "ballot": facts.strict_first_crossing_ballot,
                "cylinder_start": facts.cylinder_start,
                "endpoint_rise": facts.endpoint_rise,
                "ut_r13_slack": facts.ut_r13_slack_u_minus_3e,
            },
            sort_keys=True,
            separators=(",", ":"),
        ).encode()
        digest.update(encoded)
        digest.update(b"\n")
    slacks = [facts.ut_r13_slack_u_minus_3e for facts in profiles if facts.ut_r13_slack_u_minus_3e is not None]
    return {
        "chunk_sha256": digest.hexdigest(),
        "first_bridge": list(profiles[0].bridge),
        "last_bridge": list(profiles[-1].bridge),
        "strict_first_crossing_ballot_profiles": sum(facts.strict_first_crossing_ballot for facts in profiles),
        "realizable_rising_first_crossing_profiles": sum(facts.realizable_rising_first_crossing for facts in profiles),
        "minimum_ut_r13_slack_u_minus_3e": min(slacks) if slacks else None,
        "nonpositive_ut_r13_slack_profiles": sum(slack <= 0 for slack in slacks),
    }


def _profile_digest(
    profiles: Sequence[ChargedProfile],
    *,
    geometry: RowGeometry,
    progress: ProgressCallback | None,
    should_stop: StopCallback | None,
    partial_sink: PartialSink | None,
    partial_chunk_size: int,
) -> str:
    digest = hashlib.sha256()
    ordered = sorted(profiles, key=lambda item: item.facts.bridge)
    chunk_start = 1
    last_completed = 0
    try:
        for ordinal, profile in enumerate(ordered, start=1):
            _check_stop(should_stop)
            payload = _profile_payload(profile)
            encoded = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
            digest.update(encoded)
            digest.update(b"\n")
            last_completed = ordinal
            _report_progress(progress, "digesting_profiles", ordinal, len(ordered))
            if ordinal - chunk_start + 1 >= partial_chunk_size and partial_sink is not None:
                partial_sink(
                    _partial_record(
                        geometry=geometry,
                        stage="digesting_profiles",
                        start_ordinal=chunk_start,
                        end_ordinal=ordinal,
                        payload={"rolling_profile_sha256": digest.copy().hexdigest()},
                    )
                )
                chunk_start = ordinal + 1
    except ProbeInterrupted:
        if partial_sink is not None and last_completed >= chunk_start:
            end = last_completed
            if end >= chunk_start:
                partial_sink(
                    _partial_record(
                        geometry=geometry,
                        stage="digesting_profiles",
                        start_ordinal=chunk_start,
                        end_ordinal=end,
                        payload={"rolling_profile_sha256": digest.copy().hexdigest()},
                    )
                )
        raise
    if partial_sink is not None and chunk_start <= len(ordered):
        partial_sink(
            _partial_record(
                geometry=geometry,
                stage="digesting_profiles",
                start_ordinal=chunk_start,
                end_ordinal=len(ordered),
                payload={"rolling_profile_sha256": digest.copy().hexdigest()},
            )
        )
    return digest.hexdigest()


def _status_from_counts(eligible: int, counterexamples: int) -> str:
    if counterexamples:
        return "counterexample_found"
    if eligible:
        return "supported_on_completed_domain"
    return "vacuous_on_completed_domain"


def _check_stop(should_stop: StopCallback | None) -> None:
    if should_stop is not None and should_stop():
        raise ProbeInterrupted


def _report_progress(
    progress: ProgressCallback | None,
    stage: str,
    completed: int,
    total: int | None,
) -> None:
    if progress is not None:
        progress(stage, completed, total)


def _enumerate_profile_facts(
    geometry: RowGeometry,
    *,
    weights: Sequence[int],
    mechanical_numerator: int,
    progress: ProgressCallback | None,
    should_stop: StopCallback | None,
    partial_sink: PartialSink | None,
    partial_chunk_size: int,
    max_profiles: int | None,
) -> tuple[ProfileFacts, ...]:
    profiles: list[ProfileFacts] = []
    bridges = legal_bridges(geometry.u, geometry.z)
    chunk: list[ProfileFacts] = []
    chunk_start = 1

    def flush_chunk() -> None:
        nonlocal chunk_start
        if not chunk or partial_sink is None:
            return
        partial_sink(
            _partial_record(
                geometry=geometry,
                stage="enumerating_profiles",
                start_ordinal=chunk_start,
                end_ordinal=chunk_start + len(chunk) - 1,
                payload=_facts_chunk_payload(chunk),
            )
        )
        chunk_start += len(chunk)
        chunk.clear()

    try:
        for ordinal, bridge in enumerate(bridges, start=1):
            _check_stop(should_stop)
            if max_profiles is not None and ordinal > max_profiles:
                flush_chunk()
                raise RuntimeError(
                    f"u={geometry.u} exceeds --max-profiles-per-row={max_profiles}; "
                    "the row is intentionally uncommitted"
                )
            facts = _profile_facts(
                geometry,
                bridge,
                weights=weights,
                mechanical_numerator=mechanical_numerator,
            )
            profiles.append(facts)
            chunk.append(facts)
            if len(chunk) >= partial_chunk_size:
                flush_chunk()
            _report_progress(progress, "enumerating_profiles", ordinal, None)
    except (ProbeInterrupted, RuntimeError):
        flush_chunk()
        raise
    flush_chunk()
    if not profiles or profiles[0].bridge != (0,) * (geometry.u + 1):
        raise ArithmeticError("legal enumeration did not begin with the mechanical bridge")
    if len({profile.numerator for profile in profiles}) != len(profiles):
        raise ArithmeticError("rooted numerator decoding was not injective")
    return tuple(profiles)


def _charged_core(
    profile: ProfileFacts,
    *,
    mechanical_numerator: int,
    denominator: int,
) -> ChargedProfile:
    loss = mechanical_numerator - profile.numerator
    if loss <= 0:
        raise ValueError("UT-R14's primary charged ladder contains only nonzero profiles")
    charged_level = (loss - 1) // (4 * denominator)
    ground_numerator = profile.numerator + 4 * denominator * charged_level
    ground_loss = mechanical_numerator - ground_numerator
    if not 0 < ground_loss <= 4 * denominator:
        raise ArithmeticError("strict charged ground is outside (0, 4D]")
    return ChargedProfile(
        facts=profile,
        charged_ground_numerator=ground_numerator,
        charged_level=charged_level,
        comparable_children=(),
        ballot_safe_children=(),
        has_mechanical_virtual_child=False,
        mechanical_virtual_child_ballot_safe=False,
    )


def _group_cores(
    raw_profiles: Sequence[ProfileFacts],
    *,
    mechanical_numerator: int,
    denominator: int,
    geometry: RowGeometry,
    progress: ProgressCallback | None,
    should_stop: StopCallback | None,
    partial_sink: PartialSink | None,
    partial_chunk_size: int,
) -> tuple[tuple[ChargedProfile, ...], dict[int, list[ChargedProfile]]]:
    cores_list: list[ChargedProfile] = []
    chunk: list[ChargedProfile] = []
    chunk_start = 1

    def flush_chunk() -> None:
        nonlocal chunk_start
        if not chunk or partial_sink is None:
            return
        partial_sink(
            _partial_record(
                geometry=geometry,
                stage="grouping_charge_fibers",
                start_ordinal=chunk_start,
                end_ordinal=chunk_start + len(chunk) - 1,
                payload={
                    "distinct_charges_in_chunk": len({item.facts.charge for item in chunk}),
                    "minimum_charged_level": min(item.charged_level for item in chunk),
                    "maximum_charged_level": max(item.charged_level for item in chunk),
                    "first_bridge": list(chunk[0].facts.bridge),
                    "last_bridge": list(chunk[-1].facts.bridge),
                },
            )
        )
        chunk_start += len(chunk)
        chunk.clear()

    try:
        for ordinal, profile in enumerate(raw_profiles, start=1):
            _check_stop(should_stop)
            core = _charged_core(
                profile,
                mechanical_numerator=mechanical_numerator,
                denominator=denominator,
            )
            cores_list.append(core)
            chunk.append(core)
            if len(chunk) >= partial_chunk_size:
                flush_chunk()
            _report_progress(progress, "grouping_charge_fibers", ordinal, len(raw_profiles))
    except ProbeInterrupted:
        flush_chunk()
        raise
    flush_chunk()
    cores = tuple(cores_list)
    by_charge: dict[int, list[ChargedProfile]] = defaultdict(list)
    for ordinal, profile in enumerate(cores, start=1):
        _check_stop(should_stop)
        by_charge[profile.facts.charge].append(profile)
        _report_progress(progress, "indexing_charge_fibers", ordinal, len(cores))
    for fiber in by_charge.values():
        if len({profile.charged_ground_numerator for profile in fiber}) != 1:
            raise ArithmeticError("one charge fiber acquired multiple arithmetic grounds")
    return cores, by_charge


def _score_one_profile(
    profile: ChargedProfile,
    *,
    fiber: Sequence[ChargedProfile],
    geometry: RowGeometry,
    mechanical: ProfileFacts,
    progress: ProgressCallback | None,
    should_stop: StopCallback | None,
) -> tuple[ChargedProfile, int, int]:
    candidate_list: list[ChargedProfile] = []
    for ordinal, candidate in enumerate(fiber, start=1):
        _check_stop(should_stop)
        if candidate.charged_level < profile.charged_level and _componentwise_lower(
            candidate.facts.bridge,
            profile.facts.bridge,
        ):
            candidate_list.append(candidate)
        _report_progress(progress, "scanning_one_charge_fiber", ordinal, len(fiber))
    candidates = tuple(candidate_list)
    candidates = tuple(sorted(candidates, key=_profile_order))
    ballot_safe = tuple(candidate for candidate in candidates if candidate.facts.strict_first_crossing_ballot)
    has_virtual = profile.facts.charge == mechanical.charge
    if has_virtual and mechanical.loss != 0:
        raise ArithmeticError("mechanical virtual child does not have zero rooted loss")
    scored = ChargedProfile(
        facts=profile.facts,
        charged_ground_numerator=profile.charged_ground_numerator,
        charged_level=profile.charged_level,
        comparable_children=tuple(candidate.facts.bridge for candidate in candidates),
        ballot_safe_children=tuple(candidate.facts.bridge for candidate in ballot_safe),
        has_mechanical_virtual_child=has_virtual,
        mechanical_virtual_child_ballot_safe=(has_virtual and mechanical.strict_first_crossing_ballot),
    )
    for candidate in candidates:
        verify_child_translation(scored, candidate, geometry)
    virtual_checks = 0
    if has_virtual:
        if mechanical.numerator - scored.charged_ground_numerator != 4 * geometry.denominator:
            raise ArithmeticError("mechanical profile is not virtual rung -1 of the strict ladder")
        verify_mechanical_virtual_translation(scored, mechanical, geometry)
        virtual_checks = 1
    return scored, len(candidates), virtual_checks


def _score_profiles(
    cores: Sequence[ChargedProfile],
    *,
    by_charge: dict[int, list[ChargedProfile]],
    geometry: RowGeometry,
    mechanical: ProfileFacts,
    progress: ProgressCallback | None,
    should_stop: StopCallback | None,
    partial_sink: PartialSink | None,
    partial_chunk_size: int,
) -> tuple[tuple[ChargedProfile, ...], int, int]:
    scored: list[ChargedProfile] = []
    translation_checks = 0
    virtual_translation_checks = 0
    total = len(cores)
    chunk: list[ChargedProfile] = []
    chunk_start = 1

    def flush_chunk() -> None:
        nonlocal chunk_start
        if not chunk or partial_sink is None:
            return
        h1_eligible = [item for item in chunk if _h1_eligible(item)]
        h2_eligible = [item for item in chunk if _h2_eligible(item)]
        partial_sink(
            _partial_record(
                geometry=geometry,
                stage="scoring_charged_children",
                start_ordinal=chunk_start,
                end_ordinal=chunk_start + len(chunk) - 1,
                payload={
                    "strict_nonzero_comparable_child_edges": sum(len(item.comparable_children) for item in chunk),
                    "mechanical_virtual_child_edges": sum(item.has_mechanical_virtual_child for item in chunk),
                    "h1_eligible": len(h1_eligible),
                    "h1_counterexamples": sum(not item.comparable_children for item in h1_eligible),
                    "h2_eligible": len(h2_eligible),
                    "h2_counterexamples": sum(not item.ballot_safe_children for item in h2_eligible),
                    "first_bridge": list(chunk[0].facts.bridge),
                    "last_bridge": list(chunk[-1].facts.bridge),
                },
            )
        )
        chunk_start += len(chunk)
        chunk.clear()

    try:
        for ordinal, profile in enumerate(cores, start=1):
            _check_stop(should_stop)
            item, checks, virtual_checks = _score_one_profile(
                profile,
                fiber=by_charge[profile.facts.charge],
                geometry=geometry,
                mechanical=mechanical,
                progress=progress,
                should_stop=should_stop,
            )
            scored.append(item)
            chunk.append(item)
            translation_checks += checks
            virtual_translation_checks += virtual_checks
            if len(chunk) >= partial_chunk_size:
                flush_chunk()
            _report_progress(progress, "scoring_charged_children", ordinal, total)
    except ProbeInterrupted:
        flush_chunk()
        raise
    flush_chunk()
    return tuple(scored), translation_checks, virtual_translation_checks


def _h1_eligible(profile: ChargedProfile) -> bool:
    """Return whether UT-R14's strict nonzero H1 applies to one profile."""
    return profile.charged_level > 0 and profile.facts.realizable_rising_first_crossing


def _h2_eligible(profile: ChargedProfile) -> bool:
    """Return whether strict-nonzero ballot preservation is nonvacuous."""
    return profile.facts.strict_first_crossing_ballot and bool(profile.comparable_children)


def _hypothesis_panel(profiles: Sequence[ChargedProfile]) -> HypothesisPanel:
    h1_eligible = tuple(profile for profile in profiles if _h1_eligible(profile))
    h2_eligible = tuple(profile for profile in profiles if _h2_eligible(profile))
    return HypothesisPanel(
        h1_eligible=h1_eligible,
        h1_passes=tuple(profile for profile in h1_eligible if profile.comparable_children),
        h1_failures=tuple(profile for profile in h1_eligible if not profile.comparable_children),
        h2_eligible=h2_eligible,
        h2_passes=tuple(profile for profile in h2_eligible if profile.ballot_safe_children),
        h2_failures=tuple(profile for profile in h2_eligible if not profile.ballot_safe_children),
    )


def _minimal_witnesses(
    panel: HypothesisPanel,
    *,
    profiles: Sequence[ChargedProfile],
    geometry: RowGeometry,
    mechanical: ProfileFacts,
) -> tuple[dict[str, object], ...]:
    by_bridge = {profile.facts.bridge: profile for profile in profiles}
    witnesses: list[dict[str, object]] = []
    cases = (
        ("H1", "witness", panel.h1_passes, False),
        ("H1", "counterexample", panel.h1_failures, False),
        ("H2", "witness", panel.h2_passes, True),
        ("H2", "counterexample", panel.h2_failures, False),
    )
    for hypothesis, outcome, candidates, safe_child in cases:
        if not candidates:
            continue
        source = min(candidates, key=_profile_order)
        child_bridges = source.ballot_safe_children if safe_child else source.comparable_children
        child = _closest_child(source, child_bridges, by_bridge) if child_bridges else None
        witnesses.append(
            _witness_record(
                hypothesis=hypothesis,
                outcome=outcome,
                source=source,
                child=child,
                geometry=geometry,
            )
        )
    virtual_sources = tuple(profile for profile in profiles if profile.has_mechanical_virtual_child)
    if virtual_sources:
        source = min(virtual_sources, key=_profile_order)
        witnesses.append(
            _witness_record(
                hypothesis="UT-R19.5-virtual-mechanical-rung",
                outcome="typed_exception_witness",
                source=source,
                child=_mechanical_virtual_profile(source, mechanical),
                geometry=geometry,
            )
        )
    return tuple(witnesses)


def _row_record(
    *,
    geometry: RowGeometry,
    mechanical_numerator: int,
    profiles: Sequence[ChargedProfile],
    by_charge: dict[int, list[ChargedProfile]],
    child_translation_checks: int,
    virtual_child_translation_checks: int,
    panel: HypothesisPanel,
    progress: ProgressCallback | None,
    should_stop: StopCallback | None,
    partial_sink: PartialSink | None,
    partial_chunk_size: int,
) -> dict[str, object]:
    fiber_sizes = tuple(len(fiber) for fiber in by_charge.values())
    decoded_ground_fibers = len({p.facts.charge for p in profiles if p.charged_level == 0})
    rising_slacks = tuple(
        p.facts.ut_r13_slack_u_minus_3e for p in profiles if p.facts.ut_r13_slack_u_minus_3e is not None
    )
    gcd_n_u = math.gcd(geometry.n, geometry.u)
    return {
        "schema_version": SCHEMA_VERSION,
        "record_type": "row_aggregate",
        "u": geometry.u,
        "n": geometry.n,
        "z": geometry.z,
        "denominator": geometry.denominator,
        "gcd_n_u": gcd_n_u,
        "row_stratum": "coprime" if gcd_n_u == 1 else "noncoprime",
        "mechanical_increments": "".join(str(value) for value in geometry.increments),
        "mechanical_numerator": mechanical_numerator,
        "profiles_enumerated": len(profiles) + 1,
        "nonzero_profiles_scored": len(profiles),
        "mechanical_zero_profile_separately_typed": True,
        "profile_sha256": _profile_digest(
            profiles,
            geometry=geometry,
            progress=progress,
            should_stop=should_stop,
            partial_sink=partial_sink,
            partial_chunk_size=partial_chunk_size,
        ),
        "charge_fibers": len(by_charge),
        "nontrivial_charge_fibers": sum(size > 1 for size in fiber_sizes),
        "maximum_charge_fiber_size": max(fiber_sizes),
        "decoded_charged_ground_fibers": decoded_ground_fibers,
        "missing_charged_ground_fibers": len(by_charge) - decoded_ground_fibers,
        "above_charged_ground_profiles": sum(p.charged_level > 0 for p in profiles),
        "maximum_charged_level": max(p.charged_level for p in profiles),
        "strict_first_crossing_ballot_profiles": sum(p.facts.strict_first_crossing_ballot for p in profiles),
        "rising_cylinder_profiles": sum(p.facts.admits_rising_cylinder for p in profiles),
        "rising_cylinder_starts": sum(p.facts.rising_cylinder_start_count for p in profiles),
        "minimum_ut_r13_slack_u_minus_3e": min(rising_slacks) if rising_slacks else None,
        "nonpositive_ut_r13_slack_profiles": sum(slack <= 0 for slack in rising_slacks),
        "realizable_rising_first_crossing_profiles": sum(p.facts.realizable_rising_first_crossing for p in profiles),
        "profiles_with_strict_nonzero_comparable_child": sum(bool(p.comparable_children) for p in profiles),
        "profiles_with_strict_nonzero_ballot_safe_child": sum(bool(p.ballot_safe_children) for p in profiles),
        "strict_nonzero_comparable_child_edges": sum(len(p.comparable_children) for p in profiles),
        "profiles_with_mechanical_virtual_child": sum(p.has_mechanical_virtual_child for p in profiles),
        "profiles_with_only_mechanical_virtual_child": sum(
            p.has_mechanical_virtual_child and not p.comparable_children for p in profiles
        ),
        "mechanical_virtual_child_edges": sum(p.has_mechanical_virtual_child for p in profiles),
        "profile_endpoint_translation_checks": len(profiles) + 1,
        "child_translation_checks": child_translation_checks,
        "virtual_child_translation_checks": virtual_child_translation_checks,
        "h1_eligible": len(panel.h1_eligible),
        "h1_passes": len(panel.h1_passes),
        "h1_counterexamples": len(panel.h1_failures),
        "h1_status": _status_from_counts(len(panel.h1_eligible), len(panel.h1_failures)),
        "h2_eligible": len(panel.h2_eligible),
        "h2_passes": len(panel.h2_passes),
        "h2_counterexamples": len(panel.h2_failures),
        "h2_status": _status_from_counts(len(panel.h2_eligible), len(panel.h2_failures)),
    }


def analyze_row(
    u: int,
    *,
    progress: ProgressCallback | None = None,
    should_stop: StopCallback | None = None,
    partial_sink: PartialSink | None = None,
    partial_chunk_size: int = 1_000,
    max_profiles: int | None = None,
) -> RowAnalysis:
    """Exhaust and score every legal maximum-rooted bridge on one top row."""
    if partial_chunk_size <= 0:
        raise ValueError("partial_chunk_size must be positive")
    if max_profiles is not None and max_profiles <= 0:
        raise ValueError("max_profiles must be positive when supplied")
    geometry = top_row(u)
    weights = mechanical_weights(geometry.u, geometry.z)
    mechanical_numerator = sum(weights)
    raw_profiles = _enumerate_profile_facts(
        geometry,
        weights=weights,
        mechanical_numerator=mechanical_numerator,
        progress=progress,
        should_stop=should_stop,
        partial_sink=partial_sink,
        partial_chunk_size=partial_chunk_size,
        max_profiles=max_profiles,
    )
    mechanical = raw_profiles[0]
    if mechanical.loss != 0 or mechanical.bridge != (0,) * (geometry.u + 1):
        raise ArithmeticError("first enumerated profile is not the mechanical zero bridge")
    nonzero_raw_profiles = raw_profiles[1:]
    if not nonzero_raw_profiles:
        raise ArithmeticError("top row has no nonzero legal profiles")
    cores, by_charge = _group_cores(
        nonzero_raw_profiles,
        mechanical_numerator=mechanical_numerator,
        denominator=geometry.denominator,
        geometry=geometry,
        progress=progress,
        should_stop=should_stop,
        partial_sink=partial_sink,
        partial_chunk_size=partial_chunk_size,
    )
    profiles, translation_checks, virtual_translation_checks = _score_profiles(
        cores,
        by_charge=by_charge,
        geometry=geometry,
        mechanical=mechanical,
        progress=progress,
        should_stop=should_stop,
        partial_sink=partial_sink,
        partial_chunk_size=partial_chunk_size,
    )
    panel = _hypothesis_panel(profiles)
    return RowAnalysis(
        geometry=geometry,
        mechanical_numerator=mechanical_numerator,
        mechanical_profile=mechanical,
        profiles=profiles,
        row_record=_row_record(
            geometry=geometry,
            mechanical_numerator=mechanical_numerator,
            profiles=profiles,
            by_charge=by_charge,
            child_translation_checks=translation_checks,
            virtual_child_translation_checks=virtual_translation_checks,
            panel=panel,
            progress=progress,
            should_stop=should_stop,
            partial_sink=partial_sink,
            partial_chunk_size=partial_chunk_size,
        ),
        witness_records=_minimal_witnesses(
            panel,
            profiles=profiles,
            geometry=geometry,
            mechanical=mechanical,
        ),
    )


def output_paths(prefix: Path) -> OutputPaths:
    """Construct durable artifact paths from one output prefix."""
    return OutputPaths(
        rows=prefix.with_name(prefix.name + "_rows.jsonl"),
        witnesses=prefix.with_name(prefix.name + "_witnesses.jsonl"),
        partials=prefix.with_name(prefix.name + "_partials.jsonl"),
        events=prefix.with_name(prefix.name + "_events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "_checkpoint.json"),
        metadata=prefix.with_name(prefix.name + "_metadata.json"),
        status=prefix.with_name(prefix.name + "_status.md"),
    )


def _atomic_text(path: Path, text: str) -> None:
    temporary = path.with_name(path.name + ".tmp")
    with temporary.open("w", encoding="utf-8") as handle:
        handle.write(text)
        handle.flush()
        os.fsync(handle.fileno())
    temporary.replace(path)


def _atomic_json(path: Path, value: object) -> None:
    _atomic_text(path, json.dumps(value, indent=2, sort_keys=True) + "\n")


def _append_jsonl(path: Path, records: Sequence[dict[str, object]]) -> None:
    if not records:
        return
    with path.open("a", encoding="utf-8") as handle:
        for record in records:
            handle.write(json.dumps(record, sort_keys=True, separators=(",", ":")) + "\n")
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
            value = json.loads(line)
            if not isinstance(value, dict):
                raise ValueError(f"{path}:{line_number}: JSONL record is not an object")
            records.append(value)
    return records


def _apply_row_record(state: ProbeState, record: dict[str, Any]) -> None:
    state.rows_completed += 1
    if record["row_stratum"] == "coprime":
        state.coprime_rows_completed += 1
    elif record["row_stratum"] == "noncoprime":
        state.noncoprime_rows_completed += 1
    else:
        raise ValueError("row stream has an unknown arithmetic stratum")
    state.profiles_enumerated += int(record["profiles_enumerated"])
    state.nonzero_profiles_scored += int(record["nonzero_profiles_scored"])
    state.charge_fibers += int(record["charge_fibers"])
    state.comparable_child_edges += int(record["strict_nonzero_comparable_child_edges"])
    state.mechanical_virtual_child_edges += int(record["mechanical_virtual_child_edges"])
    state.child_translation_checks += int(record["child_translation_checks"])
    state.virtual_child_translation_checks += int(record["virtual_child_translation_checks"])
    state.h1_eligible += int(record["h1_eligible"])
    state.h1_passes += int(record["h1_passes"])
    state.h1_counterexamples += int(record["h1_counterexamples"])
    state.h2_eligible += int(record["h2_eligible"])
    state.h2_passes += int(record["h2_passes"])
    state.h2_counterexamples += int(record["h2_counterexamples"])


def _load_completed_rows(paths: OutputPaths, *, max_u: int) -> tuple[ProbeState, set[int]]:
    state = ProbeState()
    completed: set[int] = set()
    for record in _read_jsonl(paths.rows):
        if record.get("schema_version") != SCHEMA_VERSION or record.get("record_type") != "row_aggregate":
            raise ValueError("row stream has an incompatible schema")
        u = int(record["u"])
        if not 3 <= u <= max_u or u in completed:
            raise ValueError("row stream has a duplicate or out-of-domain row")
        completed.add(u)
        _apply_row_record(state, record)
    expected_prefix = set(range(3, 3 + len(completed)))
    if completed != expected_prefix:
        raise ValueError("completed row stream is not a contiguous prefix")
    state.current_u = 3 + len(completed)
    return state, completed


def _write_status(
    path: Path,
    *,
    state: ProbeState,
    max_u: int,
    paths: OutputPaths,
    command: str,
) -> None:
    if state.complete:
        status = "complete"
    elif state.failure:
        status = "failed"
    elif state.stopped_by_signal:
        status = "stopped"
    else:
        status = "running"
    h1_status = _status_from_counts(state.h1_eligible, state.h1_counterexamples)
    h2_status = _status_from_counts(state.h2_eligible, state.h2_counterexamples)
    lines = [
        "# Unbounded-Trajectory Charged-Bridge Probe — Live Status",
        "",
        f"Status: **{status}**",
        "",
        "This exact finite probe exhausts every maximum-rooted legal bridge on",
        f"the top rows `3 <= u <= {max_u}`. The primary charged ground is",
        "UT-R14's strict nonzero arithmetic ground below the mechanical numerator;",
        "it need not decode. A same-charge mechanical zero bridge is recorded",
        "separately as UT-R19.5's virtual rung `-1` and never counted as a strict",
        "nonzero child.",
        "",
        "H1 asks whether every nonmechanical, realizable rising strict-first-crossing",
        "profile above charged ground has a componentwise lower nonzero profile in",
        "the same charge fiber. H2 asks, independently of endpoint rise, whether",
        "every strict-ballot profile with such strict children has a ballot-safe one.",
        "",
        f"- rows completed: `{state.rows_completed}` / `{max_u - 2}`",
        f"- coprime/noncoprime rows: `{state.coprime_rows_completed}` / `{state.noncoprime_rows_completed}`",
        f"- profiles enumerated: `{state.profiles_enumerated}`",
        f"- nonzero profiles scored: `{state.nonzero_profiles_scored}`",
        f"- charge fibers: `{state.charge_fibers}`",
        f"- strict nonzero comparable child edges: `{state.comparable_child_edges}`",
        f"- separately typed mechanical virtual edges: `{state.mechanical_virtual_child_edges}`",
        f"- exact child translations checked: `{state.child_translation_checks}`",
        f"- exact virtual translations checked: `{state.virtual_child_translation_checks}`",
        f"- H1: `{h1_status}` ({state.h1_passes} passes, {state.h1_counterexamples} counterexamples)",
        f"- H2: `{h2_status}` ({state.h2_passes} passes, {state.h2_counterexamples} counterexamples)",
        f"- current row/stage: `u={state.current_u}`, `{state.current_stage}`",
        f"- current stage progress: `{state.current_progress}` / `{state.current_total}`",
        f"- row aggregates: [{paths.rows.name}]({paths.rows.name})",
        f"- minimal witnesses: [{paths.witnesses.name}]({paths.witnesses.name})",
        f"- append-only partial stage chunks: [{paths.partials.name}]({paths.partials.name})",
        f"- event stream: [{paths.events.name}]({paths.events.name})",
        f"- checkpoint: [{paths.checkpoint.name}]({paths.checkpoint.name})",
        f"- metadata: [{paths.metadata.name}]({paths.metadata.name})",
        f"- reproducibility command: `{command}`",
        "",
        "## Interruption And Boundary",
        "",
        "Signals are handled cooperatively through enumeration, grouping, fiber",
        "indexing, child scoring, and digesting. A completed row is committed once;",
        "an interrupted row is recomputed by `--resume`, while its attempt-tagged",
        "partial chunks remain interpretable provenance. The current implementation",
        "retains one full row in memory. Use `--max-profiles-per-row` to impose an",
        "exact protective guard. Claims are exhaustive only on completed rows and",
        "imply no row-uniform theorem.",
    ]
    _atomic_text(path, "\n".join(lines) + "\n")


def _runtime_fingerprint() -> dict[str, str]:
    """Hash the exact source and the proof-facing mechanics used for resume."""
    source_path = Path(__file__).resolve()
    source_sha256 = hashlib.sha256(source_path.read_bytes()).hexdigest()
    mechanics_digest = hashlib.sha256()
    mechanics_digest.update(MECHANICS_VERSION.encode())
    mechanics_digest.update(b"\n")
    for function in (
        top_row,
        legal_bridges,
        bridge_gaps,
        rooted_numerator,
        _profile_facts,
        _charged_core,
        charged_child_cylinder_wrap,
        _verify_physical_child_translation,
        verify_child_translation,
        verify_mechanical_virtual_translation,
        _score_one_profile,
        _hypothesis_panel,
    ):
        mechanics_digest.update(inspect.getsource(function).encode())
        mechanics_digest.update(b"\n")
    mechanics_sha256 = mechanics_digest.hexdigest()
    combined = hashlib.sha256(f"{SCHEMA_VERSION}\n{source_sha256}\n{mechanics_sha256}\n".encode()).hexdigest()
    return {
        "source_path": str(source_path),
        "source_sha256": source_sha256,
        "mechanics_version": MECHANICS_VERSION,
        "mechanics_sha256": mechanics_sha256,
        "resume_compatibility_sha256": combined,
    }


def _metadata_payload(
    *,
    max_u: int,
    output_prefix: Path,
    command: str,
    max_profiles_per_row: int | None,
) -> dict[str, object]:
    return {
        "schema_version": SCHEMA_VERSION,
        **_runtime_fingerprint(),
        "arithmetic_model": "Python arbitrary-precision integers only",
        "domain": f"every legal maximum-rooted bridge for 3 <= u <= {max_u}",
        "max_u": max_u,
        "output_prefix": str(output_prefix),
        "original_launch_command": command,
        "last_command": command,
        "max_profiles_per_row": max_profiles_per_row,
        "random_seed": None,
        "started_unix": time.time(),
        "charged_ground_definition": (
            "greatest integer strictly below rho_mech in the simultaneous class of "
            "rho modulo D and rho_mech modulo 4, among nonzero profiles; decoding "
            "is not required"
        ),
        "charged_level_definition": "(rho_ground - rho) / (4D)",
        "child_definition": (
            "proper nonzero legal profile in the same charge fiber, on a strictly "
            "lower charged level, and componentwise <= the source bridge; the "
            "mechanical zero bridge is separately typed as virtual"
        ),
        "h1_domain": (
            "nonmechanical strict-first-crossing profiles above charged ground whose "
            "least positive parity-cylinder start has endpoint rise > 0"
        ),
        "h2_domain": (
            "strict-first-crossing profiles with at least one comparable lower charged "
            "child, independently of endpoint rise"
        ),
        "resume_granularity": "completed rows; an interrupted current row is recomputed",
        "partial_stream": (
            "append-only attempt-tagged exact chunk aggregates for enumeration, grouping, scoring, and digesting"
        ),
        "memory_boundary": (
            "one complete current row is retained in memory; max_profiles_per_row is an exact optional guard"
        ),
        "detached_launch_pattern": "screen -dmS NAME /bin/zsh SCRIPT",
    }


def run_probe(  # noqa: C901 - orchestration keeps one explicit signal/finalization boundary
    *,
    max_u: int,
    output_prefix: Path,
    progress_every: int = 1_000,
    heartbeat_seconds: float = 5.0,
    resume: bool = False,
    max_profiles_per_row: int | None = None,
) -> ProbeState:
    """Run the streaming, row-resumable exact charged-bridge census."""
    if max_u < 3:
        raise ValueError("max_u must be at least three")
    if progress_every <= 0:
        raise ValueError("progress_every must be positive")
    if heartbeat_seconds <= 0:
        raise ValueError("heartbeat_seconds must be positive")
    if max_profiles_per_row is not None and max_profiles_per_row <= 0:
        raise ValueError("max_profiles_per_row must be positive when supplied")

    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    paths = output_paths(output_prefix)
    command = shlex.join(("uv", "run", "python", *sys.argv))
    fingerprint = _runtime_fingerprint()
    if resume:
        if not paths.metadata.exists():
            raise FileNotFoundError("--resume requires an existing metadata file")
        metadata = json.loads(paths.metadata.read_text(encoding="utf-8"))
        resume_matches = (
            metadata.get("schema_version") == SCHEMA_VERSION
            and int(metadata.get("max_u", -1)) == max_u
            and metadata.get("max_profiles_per_row") == max_profiles_per_row
            and metadata.get("source_sha256") == fingerprint["source_sha256"]
            and metadata.get("mechanics_sha256") == fingerprint["mechanics_sha256"]
            and metadata.get("resume_compatibility_sha256") == fingerprint["resume_compatibility_sha256"]
        )
        if not resume_matches:
            raise ValueError("resume metadata does not match the schema, domain guard, or source/mechanics fingerprint")
        for stream in (paths.rows, paths.witnesses, paths.partials, paths.events):
            stream.touch(exist_ok=True)
        metadata["resume_count"] = int(metadata.get("resume_count", 0)) + 1
        metadata["last_resume_unix"] = time.time()
        metadata["last_command"] = command
        _atomic_json(paths.metadata, metadata)
    else:
        existing = tuple(path for path in paths.all_paths() if path.exists())
        if existing:
            names = ", ".join(str(path) for path in existing)
            raise FileExistsError(f"refusing to overwrite existing probe artifacts: {names}")
        for stream in (paths.rows, paths.witnesses, paths.partials, paths.events):
            stream.touch(exist_ok=False)
        metadata = _metadata_payload(
            max_u=max_u,
            output_prefix=output_prefix,
            command=command,
            max_profiles_per_row=max_profiles_per_row,
        )
        _atomic_json(paths.metadata, metadata)

    state, completed_us = _load_completed_rows(paths, max_u=max_u)
    witness_keys = {
        (int(record["u"]), str(record["hypothesis"]), str(record["outcome"])) for record in _read_jsonl(paths.witnesses)
    }
    deferred = DeferredSignal()
    previous_handlers = {signum: signal.signal(signum, deferred.request) for signum in (signal.SIGINT, signal.SIGTERM)}
    last_durable_time = time.monotonic()
    last_durable_progress_by_stage: dict[str, int] = {}

    def durable_update(event: str) -> None:
        checkpoint = {
            "schema_version": SCHEMA_VERSION,
            "max_u": max_u,
            "updated_unix": time.time(),
            **asdict(state),
        }
        _atomic_json(paths.checkpoint, checkpoint)
        _append_jsonl(paths.events, ({"event": event, **checkpoint},))
        _write_status(
            paths.status,
            state=state,
            max_u=max_u,
            paths=paths,
            command=str(metadata["original_launch_command"]),
        )

    def progress(stage: str, completed: int, total: int | None) -> None:
        nonlocal last_durable_time
        state.current_stage = stage
        state.current_progress = completed
        state.current_total = total
        if deferred.signal_name is not None:
            raise ProbeInterrupted
        now = time.monotonic()
        previous_progress = last_durable_progress_by_stage.get(stage, 0)
        if completed - previous_progress >= progress_every or now - last_durable_time >= heartbeat_seconds:
            durable_update("row_progress")
            print(
                f"[ut-charged] u={state.current_u} stage={stage} "
                f"progress={completed}/{total if total is not None else '?'} "
                f"total_profiles={state.profiles_enumerated}",
                flush=True,
            )
            last_durable_progress_by_stage[stage] = completed
            last_durable_time = now

    durable_update("resume" if resume else "start")
    try:
        for u in range(3, max_u + 1):
            if u in completed_us:
                continue
            state.current_u = u
            state.current_stage = "starting_row"
            state.current_progress = 0
            state.current_total = None
            last_durable_progress_by_stage.clear()
            last_durable_time = time.monotonic()
            if deferred.signal_name is not None:
                raise ProbeInterrupted
            attempt_id = f"u{u}-{time.time_ns()}"

            def partial_sink(record: dict[str, object]) -> None:
                _append_jsonl(
                    paths.partials,
                    (
                        {
                            **record,
                            "attempt_id": attempt_id,
                            "written_unix": time.time(),
                        },
                    ),
                )

            partial_sink(
                {
                    "schema_version": SCHEMA_VERSION,
                    "record_type": "row_attempt_start",
                    "u": u,
                    "n": top_row(u).n,
                    "gcd_n_u": math.gcd(top_row(u).n, u),
                    "row_stratum": ("coprime" if math.gcd(top_row(u).n, u) == 1 else "noncoprime"),
                }
            )
            analysis = analyze_row(
                u,
                progress=progress,
                should_stop=lambda: deferred.signal_name is not None,
                partial_sink=partial_sink,
                partial_chunk_size=progress_every,
                max_profiles=max_profiles_per_row,
            )

            new_witnesses = []
            for record in analysis.witness_records:
                key = (int(record["u"]), str(record["hypothesis"]), str(record["outcome"]))
                if key not in witness_keys:
                    new_witnesses.append(record)
                    witness_keys.add(key)
            _append_jsonl(paths.witnesses, tuple(new_witnesses))
            _append_jsonl(paths.rows, (analysis.row_record,))
            partial_sink(
                {
                    "schema_version": SCHEMA_VERSION,
                    "record_type": "row_attempt_complete",
                    "u": u,
                    "profiles_enumerated": analysis.row_record["profiles_enumerated"],
                    "profile_sha256": analysis.row_record["profile_sha256"],
                }
            )
            completed_us.add(u)
            _apply_row_record(state, analysis.row_record)
            state.current_stage = "row_complete"
            state.current_progress = len(analysis.profiles)
            state.current_total = len(analysis.profiles)
            durable_update("row_complete")
            print(
                f"[ut-charged] row_complete u={u} n={analysis.geometry.n} "
                f"profiles={len(analysis.profiles)} fibers={analysis.row_record['charge_fibers']} "
                f"H1={analysis.row_record['h1_status']} H2={analysis.row_record['h2_status']}",
                flush=True,
            )
            if deferred.signal_name is not None:
                raise ProbeInterrupted

        state.complete = completed_us == set(range(3, max_u + 1))
        state.current_stage = "complete" if state.complete else "incomplete"
    except ProbeInterrupted:
        state.stopped_by_signal = deferred.signal_name or "cooperative_stop"
        state.current_stage = "interrupted_row_not_committed"
    except Exception as error:
        state.failure = f"{type(error).__name__}: {error}"
        state.current_stage = "failed"
        durable_update("failed")
        raise
    finally:
        if state.failure is None:
            durable_update("complete" if state.complete else "stopped")
        metadata = json.loads(paths.metadata.read_text(encoding="utf-8"))
        metadata["last_state"] = asdict(state)
        metadata["updated_unix"] = time.time()
        if state.complete:
            metadata["finished_unix"] = time.time()
        _atomic_json(paths.metadata, metadata)
        for signum, handler in previous_handlers.items():
            signal.signal(signum, handler)
    return state


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-u", type=int, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--progress-every", type=int, default=1_000)
    parser.add_argument("--heartbeat-seconds", type=float, default=5.0)
    parser.add_argument("--max-profiles-per-row", type=int)
    parser.add_argument("--resume", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    run_probe(
        max_u=args.max_u,
        output_prefix=args.output_prefix,
        progress_every=args.progress_every,
        heartbeat_seconds=args.heartbeat_seconds,
        resume=args.resume,
        max_profiles_per_row=args.max_profiles_per_row,
    )


if __name__ == "__main__":
    main()
