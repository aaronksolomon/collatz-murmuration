#!/usr/bin/env python3
"""Exact worst-first audit of full-D target-preserving legal descent."""

from __future__ import annotations

import argparse
import csv
import json
import shlex
import signal
import sys
import time
from collections import defaultdict
from dataclasses import asdict, dataclass
from functools import cache
from pathlib import Path
from typing import Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_ia11_endpoint_audit import ideal_from_bridge
from tools.probe_ia142_ar0a import RowSpec, parse_rows
from tools.probe_ia142_ar0b import (
    EXPECTED_HASHES,
    CanonicalProfile,
    _durable_flush,
    _write_atomic,
    _write_jsonl,
    input_paths,
    load_profiles,
)

SCHEMA_VERSION = "ia14.2-nd0-v1"
DEFAULT_ROWS = "5:3,7:4,8:5,9:5,11:6,12:7,13:7,13:8,15:8,16:9,17:9,17:10,18:11,19:10,19:11,20:11"
PINNED_PROFILE_TOTAL = 23_091

PROFILE_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "denominator",
    "profile_index",
    "target_residue",
    "target_multiplicity",
    "bridge",
    "word",
    "ideal_area",
    "height",
    "support_size",
    "descendants",
    "ancestors",
    "descent_sink",
    "eligible",
)
TARGET_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "target_index",
    "target_residue",
    "multiplicity",
    "containment_pairs",
    "parents_with_descent",
    "children_with_ancestor",
    "maximum_area",
    "maximum_height",
    "maximum_support",
    "member_indexes_json",
    "disposition",
)
PAIR_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "pair_index",
    "target_residue",
    "parent_profile_index",
    "child_profile_index",
    "parent_bridge_json",
    "child_bridge_json",
    "parent_word",
    "child_word",
    "parent_area",
    "child_area",
    "parent_height",
    "child_height",
    "parent_support",
    "child_support",
    "filter_labels_json",
    "filter_cardinality",
    "filter_generators",
    "filter_components",
    "mass",
    "multiplier_m",
    "numerator_difference",
    "saturated_b",
    "saturated_c",
    "saturated_modulus",
    "parent_carrier",
    "child_carrier",
    "carrier_changed",
    "common_prefix_length",
    "first_difference",
    "analogue_m_ge_2",
    "analogue_m_mod8_not1",
    "analogue_generators_ge_4",
    "analogue_generators_ge_23",
    "analogue_lcp_match",
)
ROW_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "denominator",
    "profiles",
    "eligible_profiles",
    "distinct_targets",
    "zero_hits",
    "collision_targets",
    "colliding_profiles",
    "maximum_target_multiplicity",
    "containment_pairs",
    "profiles_with_descent",
    "descent_sinks",
    "universal_target_neutral_descent",
    "saturated_b",
    "saturated_c",
    "saturated_modulus",
    "rho_mech",
    "x_mech",
    "worst_target_residue",
    "worst_target_multiplicity",
    "worst_sink_profile_index",
    "disposition",
    "status",
)


@dataclass(frozen=True)
class OutputPaths:
    profiles: Path
    targets: Path
    pairs: Path
    rows: Path
    failures: Path
    events: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return (
            self.profiles,
            self.targets,
            self.pairs,
            self.rows,
            self.failures,
            self.events,
        )

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


@dataclass(frozen=True)
class ProfileAudit:
    profile: CanonicalProfile
    ideal: frozenset[int]
    residue: int
    area: int
    height: int
    support_size: int


@dataclass
class DeferredSignal:
    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


class ProbeStopped(RuntimeError):
    """Internal cooperative-stop marker."""


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        profiles=prefix.with_name(prefix.name + "-profiles.csv"),
        targets=prefix.with_name(prefix.name + "-targets.csv"),
        pairs=prefix.with_name(prefix.name + "-pairs.csv"),
        rows=prefix.with_name(prefix.name + "-rows.csv"),
        failures=prefix.with_name(prefix.name + "-failures.jsonl"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def bridge_contains(parent: Sequence[int], child: Sequence[int]) -> bool:
    """Return whether the parent ideal strictly contains the child ideal."""
    if len(parent) != len(child):
        raise ValueError("bridge lengths differ")
    return all(left >= right for left, right in zip(parent, child, strict=True)) and tuple(parent) != tuple(child)


@cache
def _in_semigroup(value: int, u: int, z: int) -> bool:
    if value < 0:
        return False
    return any((value - coefficient * z) % u == 0 for coefficient in range(value // z + 1))


def _frobenius_coordinate(label: int, *, u: int, z: int) -> tuple[int, int]:
    for b_value in range(1, u):
        shifted = label + b_value * z
        if shifted % u:
            continue
        a_value = z - shifted // u
        if 1 <= a_value < z and a_value * u + b_value * z < u * z:
            return a_value, b_value
    raise ArithmeticError(f"gap label {label} has no canonical Frobenius coordinate")


def positive_cell_mass(label: int, *, u: int, z: int) -> int:
    """Return the normalized EIS-R6 positive mass of one ideal cell."""
    a_value, b_value = _frobenius_coordinate(label, u=u, z=z)
    exponent = u + a_value - b_value - 3
    if exponent < 0:
        raise ArithmeticError("positive cell mass has a negative dyadic exponent")
    return (1 << exponent) * 3 ** (b_value - 1)


def _verify_upper_filter(parent: frozenset[int], selected: frozenset[int], *, u: int, z: int) -> None:
    if not selected or not selected < parent:
        raise ArithmeticError("neutral deletion is not a nonempty proper subset")
    for lower in selected:
        for upper in parent:
            if _in_semigroup(upper - lower, u, z) and upper not in selected:
                raise ArithmeticError("ideal difference is not an upper filter")


def _filter_generator_count(selected: frozenset[int], *, u: int, z: int) -> int:
    return sum(
        not any(lower != candidate and _in_semigroup(candidate - lower, u, z) for lower in selected)
        for candidate in selected
    )


def _filter_component_count(selected: frozenset[int], *, u: int, z: int) -> int:
    """Count components using the comparability graph, which has Hasse connectivity."""
    labels = tuple(sorted(selected))
    unseen = set(range(len(labels)))
    components = 0
    while unseen:
        components += 1
        stack = [unseen.pop()]
        while stack:
            left = stack.pop()
            neighbors = {right for right in unseen if _in_semigroup(abs(labels[right] - labels[left]), u, z)}
            unseen.difference_update(neighbors)
            stack.extend(neighbors)
    return components


def minimal_saturated_pair(spec: RowSpec, rho_mech: int) -> tuple[int, int, int]:
    candidates = (
        ((1 << b_value) * 3**c_value, b_value, c_value)
        for b_value in range(1, spec.n + 1)
        for c_value in range(1, spec.u + 1)
        if (1 << b_value) * 3**c_value * spec.denominator > rho_mech
    )
    modulus, b_value, c_value = min(candidates)
    return b_value, c_value, modulus


def _carrier_key(profile: CanonicalProfile, *, b_value: int, c_value: int) -> str:
    positions = tuple(index for index, bit in enumerate(profile.word) if bit)
    suffix_start = positions[len(positions) - c_value]
    return json.dumps(
        {
            "support": profile.support,
            "prefix": "".join(map(str, profile.word[:b_value])),
            "suffix": "".join(map(str, profile.word[suffix_start:])),
        },
        separators=(",", ":"),
    )


def _common_prefix(parent: Sequence[int], child: Sequence[int]) -> tuple[int, str]:
    length = 0
    while length < len(parent) and parent[length] == child[length]:
        length += 1
    difference = "" if length == len(parent) else f"{parent[length]}{child[length]}"
    return length, difference


def neutral_pair_record(
    *,
    spec: RowSpec,
    row_index: int,
    pair_index: int,
    target_residue: int,
    parent: ProfileAudit,
    child: ProfileAudit,
    saturated_pair: tuple[int, int, int],
) -> dict[str, object]:
    """Build and independently verify one exact comparable target collision."""
    if parent.residue != child.residue or parent.residue != target_residue:
        raise ArithmeticError("comparable pair does not share its target residue")
    if not bridge_contains(parent.profile.bridge, child.profile.bridge) or not child.ideal < parent.ideal:
        raise ArithmeticError("bridge and ideal containment disagree")
    selected = parent.ideal - child.ideal
    _verify_upper_filter(parent.ideal, selected, u=spec.u, z=spec.z)
    mass = sum(positive_cell_mass(label, u=spec.u, z=spec.z) for label in selected)
    numerator_difference = child.profile.numerator - parent.profile.numerator
    if numerator_difference != 4 * mass or mass % spec.denominator:
        raise ArithmeticError("positive-mass or full-D neutral identity failed")
    multiplier = mass // spec.denominator
    if multiplier <= 0:
        raise ArithmeticError("neutral multiplier is not positive")
    generators = _filter_generator_count(selected, u=spec.u, z=spec.z)
    components = _filter_component_count(selected, u=spec.u, z=spec.z)
    b_value, c_value, modulus = saturated_pair
    parent_key = _carrier_key(parent.profile, b_value=b_value, c_value=c_value)
    child_key = _carrier_key(child.profile, b_value=b_value, c_value=c_value)
    if parent_key == child_key:
        raise ArithmeticError("target-preserving descent remained in one saturated carrier")
    lcp, first_difference = _common_prefix(parent.profile.word, child.profile.word)
    predicted_lcp = 2 + (multiplier & -multiplier).bit_length() - 1
    return {
        "schema_version": SCHEMA_VERSION,
        "row_index": row_index,
        "n": spec.n,
        "u": spec.u,
        "z": spec.z,
        "pair_index": pair_index,
        "target_residue": target_residue,
        "parent_profile_index": parent.profile.index,
        "child_profile_index": child.profile.index,
        "parent_bridge_json": json.dumps(parent.profile.bridge, separators=(",", ":")),
        "child_bridge_json": json.dumps(child.profile.bridge, separators=(",", ":")),
        "parent_word": "".join(map(str, parent.profile.word)),
        "child_word": "".join(map(str, child.profile.word)),
        "parent_area": parent.area,
        "child_area": child.area,
        "parent_height": parent.height,
        "child_height": child.height,
        "parent_support": parent.support_size,
        "child_support": child.support_size,
        "filter_labels_json": json.dumps(sorted(selected), separators=(",", ":")),
        "filter_cardinality": len(selected),
        "filter_generators": generators,
        "filter_components": components,
        "mass": mass,
        "multiplier_m": multiplier,
        "numerator_difference": numerator_difference,
        "saturated_b": b_value,
        "saturated_c": c_value,
        "saturated_modulus": modulus,
        "parent_carrier": parent_key,
        "child_carrier": child_key,
        "carrier_changed": 1,
        "common_prefix_length": lcp,
        "first_difference": first_difference,
        "analogue_m_ge_2": int(multiplier >= 2),
        "analogue_m_mod8_not1": int(multiplier % 8 != 1),
        "analogue_generators_ge_4": int(generators >= 4),
        "analogue_generators_ge_23": int(generators >= 23),
        "analogue_lcp_match": int(lcp == predicted_lcp),
    }


def _summary_text(
    state: dict[str, object],
    rows: Sequence[RowSpec],
    paths: OutputPaths,
    *,
    input_prefix: Path,
    session_name: str,
    command: str,
    log_path: Path,
) -> str:
    domain = ", ".join(f"({row.n},{row.u},{row.z})" for row in rows)
    return f"""# IA14.2 ND-0 Comparable-Collision Spike — Operational Manifest

Status: {state["status"]}

Exact domain: {domain}

- schema: `{SCHEMA_VERSION}`
- input prefix: `{input_prefix}`
- session: `{session_name}`
- command: `{command}`
- status check: `screen -ls | rg {session_name}`
- log: `{log_path}`
- completed rows: {state["rows_completed"]}/{len(rows)}
- accepted canonical profiles: {state["profiles"]}
- exact target fibers: {state["targets"]}
- repeated-target fibers: {state["collision_targets"]}
- comparable target pairs: {state["pairs"]}
- profiles with descent: {state["profiles_with_descent"]}
- target-isolation rows: {state["target_isolation_rows"]}
- collision-antichain rows: {state["collision_antichain_rows"]}
- descent-realized rows: {state["descent_realized_rows"]}
- panel disposition: {state["panel_disposition"]}
- target-neutral fast fail: {state["target_neutral_fast_fail"]}
- first fast-fail witness: `{json.dumps(state["first_fast_fail"], sort_keys=True)}`
- current stage: {state["current_stage"]}
- current row: {state["current_row"]}
- current target: {state["current_target"]}
- stopped by: {state["stopped_by"]}
- failure: {state["failure"]}

Artifacts: `{paths.profiles}`, `{paths.targets}`, `{paths.pairs}`,
`{paths.rows}`, `{paths.failures}`, `{paths.events}`, `{paths.checkpoint}`.

This manifest records an exact finite full-$D$ target-preserving containment
audit. It does not prove or refute a zero-specific second-zero implication.
"""


def run_probe(  # noqa: C901, PLR0913, PLR0915
    *,
    rows: Sequence[RowSpec],
    input_prefix: Path,
    output_prefix: Path,
    profile_checkpoint_every: int,
    heartbeat_seconds: float,
    wall_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    expected_hashes: dict[str, str] | None = EXPECTED_HASHES,
    pinned_profile_total: int | None = PINNED_PROFILE_TOTAL,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    if profile_checkpoint_every <= 0 or heartbeat_seconds <= 0 or wall_seconds <= 0:
        raise ValueError("checkpoint, heartbeat, and wall parameters must be positive")
    paths = output_paths(output_prefix)
    existing = [path for path in paths.all_paths() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite output artifacts: {existing}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)

    loaded = load_profiles(
        inputs=input_paths(input_prefix),
        rows=rows,
        expected_hashes=expected_hashes,
    )
    expected_total = sum(row.expected_profiles for row in rows)
    if pinned_profile_total is not None and expected_total != pinned_profile_total:
        raise ArithmeticError("requested panel does not match the pinned profile total")

    state: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running",
        "current_stage": "initializing",
        "rows_completed": 0,
        "profiles": 0,
        "targets": 0,
        "collision_targets": 0,
        "pairs": 0,
        "profiles_with_descent": 0,
        "target_isolation_rows": 0,
        "collision_antichain_rows": 0,
        "descent_realized_rows": 0,
        "panel_disposition": None,
        "target_neutral_fast_fail": False,
        "first_fast_fail": None,
        "current_row": None,
        "current_target": None,
        "stopped_by": None,
        "failure": None,
    }
    start = time.monotonic()
    last_heartbeat = start
    deferred = DeferredSignal()
    old_handlers = {signum: signal.getsignal(signum) for signum in (signal.SIGINT, signal.SIGTERM)}
    for signum in old_handlers:
        signal.signal(signum, deferred.request)

    stream_handles = [path.open("x", newline="", encoding="utf-8") for path in paths.streams()]
    (
        profiles_handle,
        targets_handle,
        pairs_handle,
        rows_handle,
        failures_handle,
        events_handle,
    ) = stream_handles
    profile_writer = csv.DictWriter(profiles_handle, fieldnames=PROFILE_FIELDS)
    target_writer = csv.DictWriter(targets_handle, fieldnames=TARGET_FIELDS)
    pair_writer = csv.DictWriter(pairs_handle, fieldnames=PAIR_FIELDS)
    row_writer = csv.DictWriter(rows_handle, fieldnames=ROW_FIELDS)
    for writer in (profile_writer, target_writer, pair_writer, row_writer):
        writer.writeheader()

    def persist() -> None:
        for handle in stream_handles:
            _durable_flush(handle)
        _write_atomic(paths.checkpoint, json.dumps(state, indent=2, sort_keys=True) + "\n")
        _write_atomic(
            paths.summary,
            _summary_text(
                state,
                rows,
                paths,
                input_prefix=input_prefix,
                session_name=session_name,
                command=command,
                log_path=log_path,
            ),
        )

    def progress(*, force: bool = False) -> None:
        nonlocal last_heartbeat
        now = time.monotonic()
        if deferred.signal_name is not None:
            state["stopped_by"] = deferred.signal_name
            raise ProbeStopped
        if now - start >= wall_seconds:
            state["stopped_by"] = "wall_seconds"
            raise ProbeStopped
        if force or now - last_heartbeat >= heartbeat_seconds:
            persist()
            print(
                f"[heartbeat] elapsed={now - start:.2f}s rows={state['rows_completed']} "
                f"profiles={state['profiles']} targets={state['targets']} pairs={state['pairs']} "
                f"row={state['current_row']} target={state['current_target']}",
                file=out,
                flush=True,
            )
            last_heartbeat = now

    _write_jsonl(
        events_handle,
        {
            "schema_version": SCHEMA_VERSION,
            "event": "start",
            "command": command,
            "session": session_name,
            "rows": [asdict(row) for row in rows],
            "input_hashes": expected_hashes,
        },
        durable=True,
    )
    persist()
    print(f"[start] rows={len(rows)} profiles={expected_total}", file=out, flush=True)

    try:
        for row_index, spec in enumerate(rows, start=1):
            state["current_stage"] = "row"
            state["current_row"] = row_index
            profiles = loaded[(spec.n, spec.u)]
            rho_mech = max(profile.numerator for profile in profiles)
            saturated_pair = minimal_saturated_pair(spec, rho_mech)
            audits: list[ProfileAudit] = []
            groups: dict[int, list[ProfileAudit]] = defaultdict(list)
            for profile in profiles:
                ideal = ideal_from_bridge(spec.u, spec.z, profile.bridge)
                area = len(ideal)
                if area != sum(profile.bridge):
                    raise ArithmeticError("bridge area and ideal cardinality disagree")
                audit = ProfileAudit(
                    profile=profile,
                    ideal=ideal,
                    residue=profile.numerator % spec.denominator,
                    area=area,
                    height=max(profile.bridge),
                    support_size=len(profile.support),
                )
                audits.append(audit)
                groups[audit.residue].append(audit)

            zero_members = groups.get(0, [])
            if zero_members:
                failure = {
                    "schema_version": SCHEMA_VERSION,
                    "failure": "zero_hit",
                    "row_index": row_index,
                    "n": spec.n,
                    "u": spec.u,
                    "profile_indexes": [audit.profile.index for audit in zero_members],
                }
                _write_jsonl(failures_handle, failure, durable=True)
                raise ArithmeticError("certified zero-free input contains a zero target hit")

            descendants = {audit.profile.index: 0 for audit in audits}
            ancestors = {audit.profile.index: 0 for audit in audits}
            target_multiplicity = {
                audit.profile.index: len(members) for members in groups.values() for audit in members
            }
            row_pairs = 0
            row_collision_targets = 0
            colliding_profiles = 0
            worst_target: tuple[tuple[int, int, int, int, int], int, int] | None = None

            for target_index, residue in enumerate(sorted(groups), start=1):
                state["current_target"] = target_index
                members = sorted(groups[residue], key=lambda item: item.profile.index)
                multiplicity = len(members)
                if multiplicity > 1:
                    row_collision_targets += 1
                    colliding_profiles += multiplicity
                target_pair_count = 0
                target_parents: set[int] = set()
                target_children: set[int] = set()
                for left_index, left in enumerate(members):
                    for right in members[left_index + 1 :]:
                        if bridge_contains(left.profile.bridge, right.profile.bridge):
                            parent, child = left, right
                        elif bridge_contains(right.profile.bridge, left.profile.bridge):
                            parent, child = right, left
                        else:
                            continue
                        if child.area == 0:
                            continue
                        row_pairs += 1
                        target_pair_count += 1
                        descendants[parent.profile.index] += 1
                        ancestors[child.profile.index] += 1
                        target_parents.add(parent.profile.index)
                        target_children.add(child.profile.index)
                        pair_writer.writerow(
                            neutral_pair_record(
                                spec=spec,
                                row_index=row_index,
                                pair_index=row_pairs,
                                target_residue=residue,
                                parent=parent,
                                child=child,
                                saturated_pair=saturated_pair,
                            )
                        )
                        state["pairs"] = int(state["pairs"]) + 1
                        progress()

                maximum_area = max(member.area for member in members)
                maximum_height = max(member.height for member in members)
                maximum_support = max(member.support_size for member in members)
                score = (multiplicity, maximum_area, maximum_height, maximum_support, -residue)
                if worst_target is None or score > worst_target[0]:
                    worst_target = score, residue, multiplicity
                target_writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "row_index": row_index,
                        "n": spec.n,
                        "u": spec.u,
                        "z": spec.z,
                        "target_index": target_index,
                        "target_residue": residue,
                        "multiplicity": multiplicity,
                        "containment_pairs": target_pair_count,
                        "parents_with_descent": len(target_parents),
                        "children_with_ancestor": len(target_children),
                        "maximum_area": maximum_area,
                        "maximum_height": maximum_height,
                        "maximum_support": maximum_support,
                        "member_indexes_json": json.dumps(
                            [member.profile.index for member in members],
                            separators=(",", ":"),
                        ),
                        "disposition": (
                            "target_isolated"
                            if multiplicity == 1
                            else "descent_realized"
                            if target_pair_count
                            else "collision_antichain"
                        ),
                    }
                )
                state["targets"] = int(state["targets"]) + 1
                progress()

            eligible = [audit for audit in audits if audit.area > 1]
            row_profiles_with_descent = sum(descendants[audit.profile.index] > 0 for audit in eligible)
            sinks = [audit for audit in eligible if descendants[audit.profile.index] == 0]
            worst_sink = max(
                sinks,
                key=lambda audit: (
                    target_multiplicity[audit.profile.index],
                    audit.area,
                    audit.height,
                    audit.support_size,
                    -audit.profile.index,
                ),
                default=None,
            )
            for audit in audits:
                profile_writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "row_index": row_index,
                        "n": spec.n,
                        "u": spec.u,
                        "z": spec.z,
                        "denominator": spec.denominator,
                        "profile_index": audit.profile.index,
                        "target_residue": audit.residue,
                        "target_multiplicity": target_multiplicity[audit.profile.index],
                        "bridge": json.dumps(audit.profile.bridge, separators=(",", ":")),
                        "word": "".join(map(str, audit.profile.word)),
                        "ideal_area": audit.area,
                        "height": audit.height,
                        "support_size": audit.support_size,
                        "descendants": descendants[audit.profile.index],
                        "ancestors": ancestors[audit.profile.index],
                        "descent_sink": int(audit.area > 1 and descendants[audit.profile.index] == 0),
                        "eligible": int(audit.area > 1),
                    }
                )
                state["profiles"] = int(state["profiles"]) + 1
                if audit.area > 1 and descendants[audit.profile.index] == 0 and state["first_fast_fail"] is None:
                    state["target_neutral_fast_fail"] = True
                    state["first_fast_fail"] = {
                        "row_index": row_index,
                        "n": spec.n,
                        "u": spec.u,
                        "profile_index": audit.profile.index,
                        "target_residue": audit.residue,
                        "target_multiplicity": target_multiplicity[audit.profile.index],
                        "ideal_area": audit.area,
                    }
                if int(state["profiles"]) % profile_checkpoint_every == 0:
                    progress(force=True)

            maximum_multiplicity = max(len(members) for members in groups.values())
            if maximum_multiplicity == 1:
                disposition = "target_isolation"
                state["target_isolation_rows"] = int(state["target_isolation_rows"]) + 1
            elif row_pairs == 0:
                disposition = "collision_antichain"
                state["collision_antichain_rows"] = int(state["collision_antichain_rows"]) + 1
            else:
                disposition = "descent_realized"
                state["descent_realized_rows"] = int(state["descent_realized_rows"]) + 1
            state["collision_targets"] = int(state["collision_targets"]) + row_collision_targets
            state["profiles_with_descent"] = int(state["profiles_with_descent"]) + row_profiles_with_descent
            b_value, c_value, modulus = saturated_pair
            row_writer.writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "row_index": row_index,
                    "n": spec.n,
                    "u": spec.u,
                    "z": spec.z,
                    "denominator": spec.denominator,
                    "profiles": len(audits),
                    "eligible_profiles": len(eligible),
                    "distinct_targets": len(groups),
                    "zero_hits": 0,
                    "collision_targets": row_collision_targets,
                    "colliding_profiles": colliding_profiles,
                    "maximum_target_multiplicity": maximum_multiplicity,
                    "containment_pairs": row_pairs,
                    "profiles_with_descent": row_profiles_with_descent,
                    "descent_sinks": len(sinks),
                    "universal_target_neutral_descent": int(not sinks),
                    "saturated_b": b_value,
                    "saturated_c": c_value,
                    "saturated_modulus": modulus,
                    "rho_mech": rho_mech,
                    "x_mech": rho_mech / spec.denominator,
                    "worst_target_residue": worst_target[1] if worst_target else "",
                    "worst_target_multiplicity": worst_target[2] if worst_target else "",
                    "worst_sink_profile_index": worst_sink.profile.index if worst_sink else "",
                    "disposition": disposition,
                    "status": "complete",
                }
            )
            state["rows_completed"] = int(state["rows_completed"]) + 1
            state["current_target"] = None
            _write_jsonl(
                events_handle,
                {
                    "schema_version": SCHEMA_VERSION,
                    "event": "row_complete",
                    "row_index": row_index,
                    "n": spec.n,
                    "u": spec.u,
                    "profiles": len(audits),
                    "targets": len(groups),
                    "maximum_multiplicity": maximum_multiplicity,
                    "pairs": row_pairs,
                    "sinks": len(sinks),
                    "disposition": disposition,
                },
                durable=True,
            )
            persist()
            print(
                f"[row_complete] row={row_index}/{len(rows)} n={spec.n} u={spec.u} "
                f"profiles={len(audits)} targets={len(groups)} max_mult={maximum_multiplicity} "
                f"pairs={row_pairs} sinks={len(sinks)} disposition={disposition}",
                file=out,
                flush=True,
            )

        if int(state["profiles"]) != expected_total:
            raise ArithmeticError("terminal profile count does not match the pinned panel")
        state["panel_disposition"] = (
            "target_isolation"
            if int(state["target_isolation_rows"]) == len(rows)
            else "descent_realized"
            if int(state["descent_realized_rows"]) == len(rows)
            else "mixed"
        )
        state["status"] = "complete"
        state["current_stage"] = "complete"
        state["current_row"] = None
        state["current_target"] = None
        persist()
        elapsed = time.monotonic() - start
        _write_jsonl(
            events_handle,
            {
                "schema_version": SCHEMA_VERSION,
                "event": "complete",
                "elapsed_seconds": elapsed,
                "panel_disposition": state["panel_disposition"],
            },
            durable=True,
        )
        print(
            f"[complete] rows={state['rows_completed']} profiles={state['profiles']} "
            f"targets={state['targets']} pairs={state['pairs']} "
            f"disposition={state['panel_disposition']} elapsed={elapsed:.2f}s",
            file=out,
            flush=True,
        )
    except ProbeStopped:
        state["status"] = "partial"
        state["current_stage"] = "stopped"
        persist()
        _write_jsonl(events_handle, {"event": "stopped", "state": state}, durable=True)
        print(f"[stopped] by={state['stopped_by']}", file=out, flush=True)
    except Exception as exc:
        state["status"] = "failed"
        state["current_stage"] = "failed"
        state["failure"] = f"{type(exc).__name__}: {exc}"
        failure = {"schema_version": SCHEMA_VERSION, "failure": state["failure"], "state": state}
        _write_jsonl(failures_handle, failure, durable=True)
        _write_jsonl(events_handle, {"event": "failure", **failure}, durable=True)
        persist()
        print(f"[failure] {state['failure']}", file=out, flush=True)
        raise
    finally:
        for handle in stream_handles:
            handle.close()
        for signum, handler in old_handlers.items():
            signal.signal(signum, handler)
    return state


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", default=DEFAULT_ROWS)
    parser.add_argument(
        "--input-prefix",
        type=Path,
        default=Path("working_data/cross-row-structure/IA14-hc0-01"),
    )
    parser.add_argument(
        "--output-prefix",
        type=Path,
        default=Path("working_data/root-word-zero-exclusion/IA14.2-nd0-01"),
    )
    parser.add_argument("--profile-checkpoint-every", type=int, default=250)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--wall-seconds", type=float, default=600.0)
    parser.add_argument("--session-name", default="ia142_nd0_01")
    parser.add_argument(
        "--log-path",
        type=Path,
        default=Path("working_data/root-word-zero-exclusion/IA14.2-nd0-01.log"),
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    command = shlex.join([str(Path(__file__)), *(sys.argv[1:] if argv is None else argv)])
    run_probe(
        rows=parse_rows(args.rows),
        input_prefix=args.input_prefix,
        output_prefix=args.output_prefix,
        profile_checkpoint_every=args.profile_checkpoint_every,
        heartbeat_seconds=args.heartbeat_seconds,
        wall_seconds=args.wall_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=command,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
