#!/usr/bin/env python3
"""Locate the first full-D comparable endpoint collision after n=23."""

from __future__ import annotations

import argparse
import csv
import json
import shlex
import signal
import sys
import time
from collections import defaultdict
from collections.abc import Iterable, Sequence
from dataclasses import asdict, dataclass
from functools import cache
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_ia11_endpoint_audit import (
    gap_components,
    ideal_from_bridge,
    inverse_knight_unit,
)
from tools.probe_ia142_ar0a import RowSpec, parse_rows
from tools.probe_ia142_ar0b import _durable_flush, _write_atomic, _write_jsonl
from tools.probe_ia142_nd0 import positive_cell_mass
from tools.probe_ut_charged_bridge import (
    legal_bridges,
    mechanical_increments,
    mechanical_weights,
    translation_numerator,
)

SCHEMA_VERSION = "ia14.2-ed1-v2"
DEFAULT_ROWS = "24:13,25:13,25:14,26:15"
PINNED_PROFILE_TOTAL = 787_474
PRE_ONSET_ROWS = {(24, 13), (25, 13), (25, 14), (26, 15)}

PROFILE_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "denominator",
    "profile_index",
    "bridge_json",
    "word",
    "rho",
    "flat_endpoint",
    "ideal_area",
    "height",
    "support_size",
    "zero_hit",
)
COLLISION_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "denominator",
    "pair_index",
    "target_residue",
    "left_profile_index",
    "right_profile_index",
    "left_bridge_json",
    "right_bridge_json",
    "left_word",
    "right_word",
    "left_area",
    "right_area",
    "nested",
    "orientation",
    "child_nonempty",
    "meet_area",
    "join_area",
    "component_count",
    "component_cells_json",
    "component_sizes_json",
    "component_signs_json",
    "component_masses_json",
    "signed_mass",
    "signed_wrap_multiplier",
    "coherent_signs",
)
COMPARABLE_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "denominator",
    "comparable_index",
    "target_residue",
    "parent_profile_index",
    "child_profile_index",
    "parent_bridge_json",
    "child_bridge_json",
    "parent_word",
    "child_word",
    "parent_area",
    "child_area",
    "child_nonempty",
    "filter_cells_json",
    "filter_cardinality",
    "filter_generator_cells_json",
    "filter_generator_coords_json",
    "filter_generators",
    "filter_components",
    "filter_mass",
    "multiplier_m",
    "edge_2",
    "edge_3",
    "binary_seam_transition",
    "numerator_difference",
)
ROW_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "denominator",
    "expected_profiles",
    "profiles",
    "distinct_targets",
    "zero_hits",
    "collision_fibers",
    "collision_pairs",
    "maximum_fiber_size",
    "comparable_pairs",
    "nonempty_child_comparables",
    "disposition",
    "status",
)


@dataclass(frozen=True, slots=True)
class CompactProfile:
    """Row-local profile data retained until its endpoint bucket is complete."""

    index: int
    bridge_bytes: bytes
    numerator: int
    endpoint: int
    area: int
    height: int

    @property
    def bridge(self) -> tuple[int, ...]:
        return tuple(self.bridge_bytes)


@dataclass(frozen=True)
class PairAudit:
    """Exact signed geometry for one equal-endpoint pair."""

    record: dict[str, object]
    comparable_record: dict[str, object] | None


@dataclass(frozen=True)
class OutputPaths:
    profiles: Path
    collisions: Path
    comparables: Path
    rows: Path
    failures: Path
    events: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return (
            self.profiles,
            self.collisions,
            self.comparables,
            self.rows,
            self.failures,
            self.events,
        )

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


@dataclass
class DeferredSignal:
    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


class ProbeStopped(RuntimeError):
    """Cooperative partial-run stop."""


class ZeroHit(RuntimeError):
    """Independent-audit stop for a flat zero endpoint."""


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        profiles=prefix.with_name(prefix.name + "-profiles.csv"),
        collisions=prefix.with_name(prefix.name + "-collisions.csv"),
        comparables=prefix.with_name(prefix.name + "-comparables.csv"),
        rows=prefix.with_name(prefix.name + "-rows.csv"),
        failures=prefix.with_name(prefix.name + "-failures.jsonl"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def _semigroup_contains(value: int, *, u: int, z: int) -> bool:
    if value < 0:
        return False
    return any((value - coefficient * u) % z == 0 for coefficient in range(value // u + 1))


def _filter_generators(cells: frozenset[int], *, u: int, z: int) -> tuple[int, ...]:
    return tuple(
        sorted(
            candidate
            for candidate in cells
            if not any(lower != candidate and _semigroup_contains(candidate - lower, u=u, z=z) for lower in cells)
        )
    )


@cache
def _frobenius_coordinates(value: int, *, u: int, z: int) -> tuple[int, int]:
    matches: list[tuple[int, int]] = []
    for a in range(1, z):
        remainder = u * z - a * u - value
        b, residual = divmod(remainder, z)
        if residual == 0 and 1 <= b < u and a * u + b * z < u * z:
            matches.append((a, b))
    if len(matches) != 1:
        raise ArithmeticError(f"gap {value} does not have one Frobenius coordinate")
    return matches[0]


def _pre_onset_rank_multiplier(spec: RowSpec, *, generators: int, multiplier: int) -> None:
    if (spec.n, spec.u) not in PRE_ONSET_ROWS:
        return
    maximum_generators = min(spec.u - 1, spec.z - 1)
    if not 4 <= generators <= maximum_generators:
        raise ArithmeticError("comparable filter violates the RWZ-R34 rank window")
    if multiplier * spec.denominator >= generators * 2 ** (spec.n - 2):
        raise ArithmeticError("comparable filter violates the RWZ-R34 multiplier window")


def _binary_seam_state(ideal: frozenset[int], *, u: int, z: int) -> tuple[str, ...]:
    cells = {
        "c0": u * z - u - (u - 2) * z,
        "c1": u * z - u - (u - 3) * z,
        "c2": u * z - u - (u - 4) * z,
        "d2": u * z - 2 * u - (u - 3) * z,
    }
    return tuple(label for label in ("c0", "d2", "c1", "c2") if cells[label] in ideal)


def _binary_seam_transition(parent: frozenset[int], child: frozenset[int], *, u: int, z: int, multiplier: int) -> str:
    child_state = _binary_seam_state(child, u=u, z=z)
    parent_state = _binary_seam_state(parent, u=u, z=z)
    allowed = {
        1: {((), ("c0", "d2"))},
        2: {
            (("c0",), ("c0", "d2", "c1")),
            (("c0", "d2"), ("c0", "d2", "c1", "c2")),
        },
        3: {
            ((), ("c0", "d2", "c1", "c2")),
            (("d2",), ("c0", "d2", "c1")),
        },
    }
    if (child_state, parent_state) not in allowed.get(multiplier, set()):
        raise ArithmeticError("comparable filter violates the RWZ-R34 binary-seam window")
    child_label = "+".join(child_state) if child_state else "empty"
    parent_label = "+".join(parent_state) if parent_state else "empty"
    return f"{child_label}->{parent_label}"


def _pre_onset_geometry(
    *,
    spec: RowSpec,
    parent: frozenset[int],
    child: frozenset[int],
    filter_cells: frozenset[int],
    generators: tuple[int, ...],
    multiplier: int,
) -> tuple[int, int, str]:
    _pre_onset_rank_multiplier(spec, generators=len(generators), multiplier=multiplier)
    filter_coordinates = {gap: _frobenius_coordinates(gap, u=spec.u, z=spec.z) for gap in filter_cells}
    generator_coordinates = [filter_coordinates[gap] for gap in generators]
    b_top = max(b for _, b in generator_coordinates)
    b_bottom = min(b for _, b in filter_coordinates.values())
    parent_top_coordinates = [
        _frobenius_coordinates(gap, u=spec.u, z=spec.z)
        for gap in parent
        if _frobenius_coordinates(gap, u=spec.u, z=spec.z)[1] == b_top
    ]
    left_edge = min(a for a, _ in parent_top_coordinates)
    edge_2 = spec.u + left_edge - b_top - 1
    edge_3 = b_bottom - 1
    expected_edge_2 = 2 + (multiplier & -multiplier).bit_length() - 1
    if edge_2 != expected_edge_2 or multiplier % (3**edge_3):
        raise ArithmeticError("comparable filter violates the RWZ-R34 edge signature")
    transition = _binary_seam_transition(parent, child, u=spec.u, z=spec.z, multiplier=multiplier)
    return edge_2, edge_3, transition


def _verify_upper_filter(parent: frozenset[int], cells: frozenset[int], *, u: int, z: int) -> None:
    if not cells or not cells <= parent:
        raise ArithmeticError("comparable difference is not a nonempty parent subset")
    for lower in cells:
        for upper in parent:
            if _semigroup_contains(upper - lower, u=u, z=z) and upper not in cells:
                raise ArithmeticError("comparable difference is not an upper filter")


@cache
def _row_increments(u: int, z: int) -> tuple[int, ...]:
    return mechanical_increments(u, z)


@cache
def _row_weights(u: int, z: int) -> tuple[int, ...]:
    return mechanical_weights(u, z)


@cache
def _row_alpha(u: int, z: int, denominator: int) -> int:
    return inverse_knight_unit(u, z, denominator)


@cache
def _flat_cell_term(gap: int, *, u: int, z: int, denominator: int) -> int:
    return pow(_row_alpha(u, z, denominator), gap, denominator)


def _flat_endpoint_cached(ideal: Iterable[int], *, spec: RowSpec) -> int:
    alpha = _row_alpha(spec.u, spec.z, spec.denominator)
    return (
        1 + (alpha - 1) * sum(_flat_cell_term(gap, u=spec.u, z=spec.z, denominator=spec.denominator) for gap in ideal)
    ) % spec.denominator


def _word_from_bridge(bridge: Sequence[int], *, u: int, z: int) -> tuple[int, ...]:
    increments = _row_increments(u, z)
    bits: list[int] = []
    for t in range(u):
        gap = increments[t] + bridge[t] - bridge[t + 1]
        if gap < 0:
            raise ArithmeticError("generated bridge violates local legality")
        bits.append(1)
        bits.extend((0,) * gap)
    word = tuple(bits)
    if len(word) != u + z or sum(word) != u:
        raise ArithmeticError("bridge word has inconsistent row counts")
    return word


def _numerator_from_bridge(bridge: Sequence[int], *, u: int, z: int) -> int:
    numerator = 0
    for t, weight in enumerate(_row_weights(u, z)):
        divisor = 1 << bridge[t]
        quotient, remainder = divmod(weight, divisor)
        if remainder:
            raise ArithmeticError("legal bridge height does not divide its rooted weight")
        numerator += quotient
    return numerator


def _profile_from_bridge(spec: RowSpec, index: int, bridge: Sequence[int]) -> tuple[CompactProfile, dict[str, object]]:
    bridge_tuple = tuple(int(value) for value in bridge)
    if any(value > 255 for value in bridge_tuple):
        raise ArithmeticError("bridge height exceeds compact byte encoding")
    ideal = ideal_from_bridge(spec.u, spec.z, bridge_tuple)
    area = sum(bridge_tuple)
    if len(ideal) != area:
        raise ArithmeticError("bridge area and reconstructed ideal cardinality disagree")
    numerator = _numerator_from_bridge(bridge_tuple, u=spec.u, z=spec.z)
    word = _word_from_bridge(bridge_tuple, u=spec.u, z=spec.z)
    if translation_numerator(word) != numerator:
        raise ArithmeticError("bridge and word rooted numerators disagree")
    endpoint = _flat_endpoint_cached(ideal, spec=spec)
    if (numerator % spec.denominator == 0) != (endpoint == 0):
        raise ArithmeticError("rooted numerator and flat endpoint zero types disagree")
    profile = CompactProfile(
        index=index,
        bridge_bytes=bytes(bridge_tuple),
        numerator=numerator,
        endpoint=endpoint,
        area=area,
        height=max(bridge_tuple),
    )
    record = {
        "schema_version": SCHEMA_VERSION,
        "profile_index": index,
        "bridge_json": json.dumps(bridge_tuple, separators=(",", ":")),
        "word": "".join(map(str, word)),
        "rho": numerator,
        "flat_endpoint": endpoint,
        "ideal_area": area,
        "height": profile.height,
        "support_size": sum(value > 0 for value in bridge_tuple[:-1]),
        "zero_hit": int(endpoint == 0),
    }
    return profile, record


def _component_mass(component: Iterable[int], *, u: int, z: int) -> int:
    return sum(positive_cell_mass(cell, u=u, z=z) for cell in component)


def audit_equal_endpoint_pair(  # noqa: C901, PLR0913
    *,
    spec: RowSpec,
    row_index: int,
    pair_index: int,
    comparable_index: int,
    left: CompactProfile,
    right: CompactProfile,
) -> PairAudit:
    """Reconstruct signed components and any coherent upper-filter wrap."""
    if left.endpoint != right.endpoint:
        raise ArithmeticError("pair audit requires equal flat endpoints")
    left_bridge = left.bridge
    right_bridge = right.bridge
    left_ideal = ideal_from_bridge(spec.u, spec.z, left_bridge)
    right_ideal = ideal_from_bridge(spec.u, spec.z, right_bridge)
    meet = left_ideal & right_ideal
    join = left_ideal | right_ideal
    skew = join - meet
    components = gap_components(skew, u=spec.u, z=spec.z)
    left_only = left_ideal - right_ideal
    right_only = right_ideal - left_ideal
    signs: list[int] = []
    masses: list[int] = []
    for component in components:
        component_set = set(component)
        if component_set <= left_only:
            signs.append(1)
        elif component_set <= right_only:
            signs.append(-1)
        else:
            raise ArithmeticError("skew component crosses both pair sides")
        masses.append(_component_mass(component, u=spec.u, z=spec.z))
    signed_mass = sum(sign * mass for sign, mass in zip(signs, masses, strict=True))
    wrap_multiplier, remainder = divmod(signed_mass, spec.denominator)
    if remainder:
        raise ArithmeticError("equal endpoint pair has nonintegral signed wrap")
    numerator_quotient, numerator_remainder = divmod(right.numerator - left.numerator, 4)
    if numerator_remainder or signed_mass != numerator_quotient:
        raise ArithmeticError("signed component mass and numerator difference disagree")
    left_contains = right_ideal < left_ideal
    right_contains = left_ideal < right_ideal
    nested = left_contains or right_contains
    if left_contains:
        orientation = "left_parent"
    elif right_contains:
        orientation = "right_parent"
    else:
        orientation = "incomparable"
    coherent = bool(signs) and (all(sign == 1 for sign in signs) or all(sign == -1 for sign in signs))
    if nested != coherent:
        raise ArithmeticError("containment and coherent component signs disagree")

    left_word = "".join(map(str, _word_from_bridge(left_bridge, u=spec.u, z=spec.z)))
    right_word = "".join(map(str, _word_from_bridge(right_bridge, u=spec.u, z=spec.z)))
    collision = {
        "schema_version": SCHEMA_VERSION,
        "row_index": row_index,
        "n": spec.n,
        "u": spec.u,
        "z": spec.z,
        "denominator": spec.denominator,
        "pair_index": pair_index,
        "target_residue": left.endpoint,
        "left_profile_index": left.index,
        "right_profile_index": right.index,
        "left_bridge_json": json.dumps(left_bridge, separators=(",", ":")),
        "right_bridge_json": json.dumps(right_bridge, separators=(",", ":")),
        "left_word": left_word,
        "right_word": right_word,
        "left_area": left.area,
        "right_area": right.area,
        "nested": int(nested),
        "orientation": orientation,
        "child_nonempty": int(min(left.area, right.area) > 0) if nested else "",
        "meet_area": len(meet),
        "join_area": len(join),
        "component_count": len(components),
        "component_cells_json": json.dumps(components, separators=(",", ":")),
        "component_sizes_json": json.dumps([len(component) for component in components], separators=(",", ":")),
        "component_signs_json": json.dumps(signs, separators=(",", ":")),
        "component_masses_json": json.dumps(masses, separators=(",", ":")),
        "signed_mass": signed_mass,
        "signed_wrap_multiplier": wrap_multiplier,
        "coherent_signs": int(coherent),
    }
    if not nested:
        return PairAudit(record=collision, comparable_record=None)

    if left_contains:
        parent, child = left, right
        parent_ideal, child_ideal = left_ideal, right_ideal
        parent_word, child_word = left_word, right_word
    else:
        parent, child = right, left
        parent_ideal, child_ideal = right_ideal, left_ideal
        parent_word, child_word = right_word, left_word
    filter_cells = frozenset(parent_ideal - child_ideal)
    _verify_upper_filter(parent_ideal, filter_cells, u=spec.u, z=spec.z)
    filter_mass = _component_mass(filter_cells, u=spec.u, z=spec.z)
    multiplier, mass_remainder = divmod(filter_mass, spec.denominator)
    if mass_remainder or multiplier <= 0:
        raise ArithmeticError("comparable collision is not a positive full-D wrap")
    numerator_difference = child.numerator - parent.numerator
    if numerator_difference != 4 * filter_mass:
        raise ArithmeticError("comparable filter mass and numerator difference disagree")
    filter_components = gap_components(filter_cells, u=spec.u, z=spec.z)
    filter_generators = _filter_generators(filter_cells, u=spec.u, z=spec.z)
    filter_generator_coordinates = tuple(_frobenius_coordinates(gap, u=spec.u, z=spec.z) for gap in filter_generators)
    if (spec.n, spec.u) in PRE_ONSET_ROWS:
        edge_2, edge_3, seam_transition = _pre_onset_geometry(
            spec=spec,
            parent=parent_ideal,
            child=child_ideal,
            filter_cells=filter_cells,
            generators=filter_generators,
            multiplier=multiplier,
        )
    else:
        edge_2 = edge_3 = ""
        seam_transition = ""
    comparable = {
        "schema_version": SCHEMA_VERSION,
        "row_index": row_index,
        "n": spec.n,
        "u": spec.u,
        "z": spec.z,
        "denominator": spec.denominator,
        "comparable_index": comparable_index,
        "target_residue": parent.endpoint,
        "parent_profile_index": parent.index,
        "child_profile_index": child.index,
        "parent_bridge_json": json.dumps(parent.bridge, separators=(",", ":")),
        "child_bridge_json": json.dumps(child.bridge, separators=(",", ":")),
        "parent_word": parent_word,
        "child_word": child_word,
        "parent_area": parent.area,
        "child_area": child.area,
        "child_nonempty": int(child.area > 0),
        "filter_cells_json": json.dumps(sorted(filter_cells), separators=(",", ":")),
        "filter_cardinality": len(filter_cells),
        "filter_generator_cells_json": json.dumps(filter_generators, separators=(",", ":")),
        "filter_generator_coords_json": json.dumps(filter_generator_coordinates, separators=(",", ":")),
        "filter_generators": len(filter_generators),
        "filter_components": len(filter_components),
        "filter_mass": filter_mass,
        "multiplier_m": multiplier,
        "edge_2": edge_2,
        "edge_3": edge_3,
        "binary_seam_transition": seam_transition,
        "numerator_difference": numerator_difference,
    }
    return PairAudit(record=collision, comparable_record=comparable)


def verify_controls() -> dict[str, object]:
    """Reconstruct one balanced n=21 circuit and one coherent n=27 filter."""
    spec_21 = parse_rows("21:13")[0]
    left_21, _ = _profile_from_bridge(spec_21, 902, (0, 0, 0, 0, 1, 1, 1, 2, 2, 2, 3, 3, 4, 0))
    right_21, _ = _profile_from_bridge(spec_21, 5900, (0, 0, 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 1, 0))
    balanced = audit_equal_endpoint_pair(
        spec=spec_21,
        row_index=0,
        pair_index=1,
        comparable_index=0,
        left=left_21,
        right=right_21,
    )
    if balanced.comparable_record is not None or balanced.record["component_signs_json"] != "[1,-1]":
        raise ArithmeticError("n=21 balanced-circuit control failed")

    spec_27 = parse_rows("27:17")[0]
    child_27, _ = _profile_from_bridge(
        spec_27,
        7,
        (0, 0, 0, 0, 1, 1, 1, 1, 1, 2, 1, 2, 3, 3, 3, 0, 1, 0),
    )
    parent_27, _ = _profile_from_bridge(
        spec_27,
        1,
        (0, 0, 1, 1, 2, 2, 3, 3, 2, 3, 3, 4, 5, 5, 6, 5, 2, 0),
    )
    coherent = audit_equal_endpoint_pair(
        spec=spec_27,
        row_index=0,
        pair_index=1,
        comparable_index=1,
        left=child_27,
        right=parent_27,
    )
    if coherent.comparable_record is None:
        raise ArithmeticError("n=27 coherent-wrap control is not comparable")
    if coherent.comparable_record["multiplier_m"] != 7:
        raise ArithmeticError("n=27 coherent-wrap control has the wrong multiplier")
    if coherent.comparable_record["filter_generators"] != 6:
        raise ArithmeticError("n=27 coherent-wrap control has the wrong generator count")
    if coherent.comparable_record["target_residue"] == 0:
        raise ArithmeticError("n=27 coherent-wrap control unexpectedly has zero target")
    return {
        "balanced_n21_endpoint": balanced.record["target_residue"],
        "balanced_n21_signs": balanced.record["component_signs_json"],
        "coherent_n27_endpoint": coherent.comparable_record["target_residue"],
        "coherent_n27_multiplier": coherent.comparable_record["multiplier_m"],
        "coherent_n27_generators": coherent.comparable_record["filter_generators"],
    }


def _summary_text(
    state: dict[str, object],
    rows: Sequence[RowSpec],
    paths: OutputPaths,
    *,
    session_name: str,
    command: str,
    log_path: Path,
) -> str:
    domain = ", ".join(f"({row.n},{row.u},{row.z})" for row in rows)
    return f"""# IA14.2 ED-1 First-Comparability Audit — Operational Manifest

Status: {state["status"]}

Exact domain: {domain}

- schema: `{SCHEMA_VERSION}`
- session: `{session_name}`
- command: `{command}`
- status check: `screen -ls | rg {session_name}`
- log: `{log_path}`
- completed rows: {state["rows_completed"]}/{len(rows)}
- accepted canonical profiles: {state["profiles"]}
- distinct targets on completed rows: {state["targets"]}
- repeated-target fibers: {state["collision_fibers"]}
- collision pairs: {state["collision_pairs"]}
- comparable pairs: {state["comparable_pairs"]}
- nonempty-child comparables: {state["nonempty_child_comparables"]}
- zero hits: {state["zero_hits"]}
- panel disposition: {state["panel_disposition"]}
- first comparable: `{json.dumps(state["first_comparable"], sort_keys=True)}`
- current row: {state["current_row"]}
- current profile: {state["current_profile"]}
- current distinct targets: {state["current_distinct_targets"]}
- current collision fibers: {state["current_collision_fibers"]}
- current maximum fiber size: {state["current_maximum_fiber_size"]}
- stopped by: {state["stopped_by"]}
- failure: {state["failure"]}
- controls: `{json.dumps(state["controls"], sort_keys=True)}`

Artifacts: `{paths.profiles}`, `{paths.collisions}`, `{paths.comparables}`,
`{paths.rows}`, `{paths.failures}`, `{paths.events}`, `{paths.checkpoint}`.

This manifest records an exact finite full-$D$ endpoint comparability audit.
It does not extrapolate beyond the declared rows or transfer a nonzero
comparable fiber to the canonical zero target.
"""


def run_probe(  # noqa: C901, PLR0913, PLR0915
    *,
    rows: Sequence[RowSpec],
    output_prefix: Path,
    profile_checkpoint_every: int,
    heartbeat_seconds: float,
    wall_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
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
    expected_total = sum(row.expected_profiles for row in rows)
    if pinned_profile_total is not None and expected_total != pinned_profile_total:
        raise ArithmeticError("requested panel does not match the pinned profile total")

    controls = verify_controls()
    state: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running",
        "rows_completed": 0,
        "profiles": 0,
        "targets": 0,
        "collision_fibers": 0,
        "collision_pairs": 0,
        "comparable_pairs": 0,
        "nonempty_child_comparables": 0,
        "zero_hits": 0,
        "panel_disposition": None,
        "first_comparable": None,
        "current_row": None,
        "current_profile": None,
        "current_distinct_targets": 0,
        "current_collision_fibers": 0,
        "current_maximum_fiber_size": 0,
        "stopped_by": None,
        "failure": None,
        "controls": controls,
    }
    start = time.monotonic()
    last_heartbeat = start
    deferred = DeferredSignal()
    old_handlers = {signum: signal.getsignal(signum) for signum in (signal.SIGINT, signal.SIGTERM)}
    for signum in old_handlers:
        signal.signal(signum, deferred.request)

    stream_handles = [path.open("x", newline="", encoding="utf-8") for path in paths.streams()]
    profiles_handle, collisions_handle, comparables_handle, rows_handle, failures_handle, events_handle = stream_handles
    profile_writer = csv.DictWriter(profiles_handle, fieldnames=PROFILE_FIELDS)
    collision_writer = csv.DictWriter(collisions_handle, fieldnames=COLLISION_FIELDS)
    comparable_writer = csv.DictWriter(comparables_handle, fieldnames=COMPARABLE_FIELDS)
    row_writer = csv.DictWriter(rows_handle, fieldnames=ROW_FIELDS)
    for writer in (profile_writer, collision_writer, comparable_writer, row_writer):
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
                f"profiles={state['profiles']} collisions={state['collision_pairs']} "
                f"comparables={state['comparable_pairs']} row={state['current_row']} "
                f"profile={state['current_profile']}",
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
            "controls": controls,
        },
        durable=True,
    )
    persist()
    print(f"[start] rows={len(rows)} profiles={expected_total} controls=passed", file=out, flush=True)

    try:
        stop_after_row = False
        for row_index, spec in enumerate(rows, start=1):
            state["current_row"] = row_index
            state["current_distinct_targets"] = 0
            state["current_collision_fibers"] = 0
            state["current_maximum_fiber_size"] = 0
            buckets: dict[int, list[CompactProfile]] = defaultdict(list)
            row_profiles = 0
            row_collision_pairs = 0
            row_comparables = 0
            row_nonempty_comparables = 0
            row_zero_hits = 0
            collided_targets: set[int] = set()

            for profile_index, bridge in enumerate(legal_bridges(spec.u, spec.z), start=1):
                state["current_profile"] = profile_index
                profile, profile_record = _profile_from_bridge(spec, profile_index, bridge)
                profile_writer.writerow(
                    {
                        **profile_record,
                        "row_index": row_index,
                        "n": spec.n,
                        "u": spec.u,
                        "z": spec.z,
                        "denominator": spec.denominator,
                    }
                )
                row_profiles += 1
                state["profiles"] = int(state["profiles"]) + 1
                if profile.endpoint == 0:
                    row_zero_hits += 1
                    state["zero_hits"] = int(state["zero_hits"]) + 1
                    _write_jsonl(
                        events_handle,
                        {
                            "schema_version": SCHEMA_VERSION,
                            "event": "zero_hit",
                            "row_index": row_index,
                            "n": spec.n,
                            "u": spec.u,
                            "profile_index": profile_index,
                            "bridge": list(profile.bridge),
                            "rho": profile.numerator,
                        },
                        durable=True,
                    )
                    persist()
                    raise ZeroHit("flat zero endpoint requires independent audit")

                prior_members = buckets[profile.endpoint]
                if prior_members:
                    collided_targets.add(profile.endpoint)
                for prior in prior_members:
                    row_collision_pairs += 1
                    state["collision_pairs"] = int(state["collision_pairs"]) + 1
                    audit = audit_equal_endpoint_pair(
                        spec=spec,
                        row_index=row_index,
                        pair_index=int(state["collision_pairs"]),
                        comparable_index=int(state["comparable_pairs"]) + 1,
                        left=prior,
                        right=profile,
                    )
                    collision_writer.writerow(audit.record)
                    if audit.comparable_record is not None:
                        row_comparables += 1
                        state["comparable_pairs"] = int(state["comparable_pairs"]) + 1
                        if audit.comparable_record["child_nonempty"]:
                            row_nonempty_comparables += 1
                            state["nonempty_child_comparables"] = int(state["nonempty_child_comparables"]) + 1
                        comparable_writer.writerow(audit.comparable_record)
                        if state["first_comparable"] is None:
                            state["first_comparable"] = {
                                "row_index": row_index,
                                "n": spec.n,
                                "u": spec.u,
                                "target_residue": profile.endpoint,
                                "parent_profile_index": audit.comparable_record["parent_profile_index"],
                                "child_profile_index": audit.comparable_record["child_profile_index"],
                                "child_nonempty": audit.comparable_record["child_nonempty"],
                                "multiplier_m": audit.comparable_record["multiplier_m"],
                            }
                    progress()
                prior_members.append(profile)
                state["current_distinct_targets"] = len(buckets)
                state["current_collision_fibers"] = len(collided_targets)
                state["current_maximum_fiber_size"] = max(
                    int(state["current_maximum_fiber_size"]),
                    len(prior_members),
                )

                if int(state["profiles"]) % profile_checkpoint_every == 0:
                    progress(force=True)
                else:
                    progress()

            if row_profiles != spec.expected_profiles:
                raise ArithmeticError("generated row population does not match binomial/n")
            maximum_fiber = max(map(len, buckets.values()), default=0)
            if row_comparables:
                disposition = "earlier_comparability"
                stop_after_row = True
            elif collided_targets:
                disposition = "multiplicity_only"
            else:
                disposition = "target_isolation"
            row_writer.writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "row_index": row_index,
                    "n": spec.n,
                    "u": spec.u,
                    "z": spec.z,
                    "denominator": spec.denominator,
                    "expected_profiles": spec.expected_profiles,
                    "profiles": row_profiles,
                    "distinct_targets": len(buckets),
                    "zero_hits": row_zero_hits,
                    "collision_fibers": len(collided_targets),
                    "collision_pairs": row_collision_pairs,
                    "maximum_fiber_size": maximum_fiber,
                    "comparable_pairs": row_comparables,
                    "nonempty_child_comparables": row_nonempty_comparables,
                    "disposition": disposition,
                    "status": "complete",
                }
            )
            state["rows_completed"] = int(state["rows_completed"]) + 1
            state["targets"] = int(state["targets"]) + len(buckets)
            state["collision_fibers"] = int(state["collision_fibers"]) + len(collided_targets)
            state["current_profile"] = None
            state["current_distinct_targets"] = 0
            state["current_collision_fibers"] = 0
            state["current_maximum_fiber_size"] = 0
            _write_jsonl(
                events_handle,
                {
                    "schema_version": SCHEMA_VERSION,
                    "event": "row_complete",
                    "row_index": row_index,
                    "n": spec.n,
                    "u": spec.u,
                    "profiles": row_profiles,
                    "targets": len(buckets),
                    "collision_fibers": len(collided_targets),
                    "collision_pairs": row_collision_pairs,
                    "comparable_pairs": row_comparables,
                    "disposition": disposition,
                },
                durable=True,
            )
            persist()
            print(
                f"[row_complete] row={row_index}/{len(rows)} n={spec.n} u={spec.u} "
                f"profiles={row_profiles} targets={len(buckets)} collisions={row_collision_pairs} "
                f"comparables={row_comparables} disposition={disposition}",
                file=out,
                flush=True,
            )
            if stop_after_row:
                break

        state["status"] = "complete"
        state["current_row"] = None
        state["current_profile"] = None
        state["current_distinct_targets"] = 0
        state["current_collision_fibers"] = 0
        state["current_maximum_fiber_size"] = 0
        if state["first_comparable"] is None and int(state["profiles"]) != expected_total:
            raise ArithmeticError("terminal profile total does not match the pinned panel")
        state["panel_disposition"] = (
            "earlier_comparability" if state["first_comparable"] is not None else "exact_n27_onset"
        )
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
            f"collisions={state['collision_pairs']} comparables={state['comparable_pairs']} "
            f"disposition={state['panel_disposition']} elapsed={elapsed:.2f}s",
            file=out,
            flush=True,
        )
    except ZeroHit as exc:
        state["status"] = "zero_hit"
        state["panel_disposition"] = "zero_hit"
        state["stopped_by"] = "zero_hit"
        state["failure"] = str(exc)
        persist()
        print(f"[zero_hit] {exc}", file=out, flush=True)
    except ProbeStopped:
        state["status"] = "partial"
        persist()
        _write_jsonl(events_handle, {"event": "stopped", "state": state}, durable=True)
        print(f"[stopped] by={state['stopped_by']}", file=out, flush=True)
    except Exception as exc:
        state["status"] = "failed"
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
        "--output-prefix",
        type=Path,
        default=Path("working_data/root-word-zero-exclusion/IA14.2-ed1-01"),
    )
    parser.add_argument("--profile-checkpoint-every", type=int, default=1_000)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--wall-seconds", type=float, default=1_800.0)
    parser.add_argument("--session-name", default="ia142_ed1_01")
    parser.add_argument(
        "--log-path",
        type=Path,
        default=Path("working_data/root-word-zero-exclusion/IA14.2-ed1-01.log"),
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    command = shlex.join([str(Path(__file__)), *(sys.argv[1:] if argv is None else argv)])
    run_probe(
        rows=parse_rows(args.rows),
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
