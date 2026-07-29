#!/usr/bin/env python3
"""Build the bounded CTF M4c normalized and rooted cell-charge graphs.

The probe consumes completed M1 and M4a pilot databases.  It enumerates the
complete U4 height-box language on the frozen three-row panel, persists every
directed unit-edit attempt, builds the induced normalized graph, and then
maps each accepted edge through the already-audited M4a root maps.  The
rooted object is a multigraph image: self-loops and parallel edges are
retained, and rooted endpoints are never treated as a second cell adjacency.

No M1 orbit is materialized and no motif grammar is inferred.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import shlex
import sqlite3
import sys
import time
from collections import Counter, defaultdict, deque
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_ctf_cap_towers import parse_rows  # noqa: E402
from tools.probe_ctf_global_scale_wall import response_numerators  # noqa: E402
from tools.probe_ctf_root_phase_transport import character  # noqa: E402
from tools.probe_ctf_scale_orbits import apply_bridge, class_order  # noqa: E402

Vector = tuple[int, ...]

SCHEMA_VERSION = "ctf-m4c-cell-edit-charge-v2"
M1_SCHEMA = "ctf-m1-vector-profile-v1"
M4A_SCHEMA = "ctf-m4a-root-phase-v1"
DEFAULT_ROWS = ((5, 3), (7, 4), (8, 5))
ALLOWED_ROWS = frozenset(DEFAULT_ROWS)
EXPECTED_NORMALIZED_VERTICES = {(5, 3): 6, (7, 4): 19, (8, 5): 33}
EXPECTED_ROOTED_VERTICES = {(5, 3): 2, (7, 4): 5, (8, 5): 7}
RUNTIME_WARNING_SECONDS = 120.0
OUTPUT_WARNING_BYTES = 50 * 1024 * 1024
OUTPUT_BYTES_DEFINITION = (
    "sum of the final graph database, row, residue, charge, component, "
    "neutral-path, and failure-artifact byte sizes; excludes metadata, "
    "summary, log, and transient SQLite WAL/SHM files"
)

ROW_FIELDS = (
    "n",
    "u",
    "normalized_vertices",
    "directed_attempts",
    "accepted_attempts",
    "rejected_attempts",
    "normalized_edges",
    "normalized_components",
    "normalized_neutral_pairs",
    "normalized_disconnected_neutral_pairs",
    "normalized_residue_count",
    "normalized_charge_gcd",
    "rooted_vertices",
    "rooted_origin_mass",
    "rooted_edges",
    "rooted_self_loops",
    "rooted_parallel_classes",
    "rooted_components",
    "rooted_neutral_pairs",
    "rooted_disconnected_neutral_pairs",
    "rooted_residue_count",
    "rooted_charge_gcd",
)

RESIDUE_FIELDS = (
    "graph_kind",
    "n",
    "u",
    "residue",
    "vertex_count",
    "origin_mass",
    "is_present",
)

CHARGE_FIELDS = (
    "graph_kind",
    "n",
    "u",
    "charge",
    "oriented_edge_count",
    "signed_occurrences",
)

COMPONENT_FIELDS = (
    "graph_kind",
    "n",
    "u",
    "component_id",
    "canonical_vertex_id",
    "vertex_count",
    "origin_mass",
    "edge_count",
    "self_loop_count",
    "residue_count",
)

NEUTRAL_FIELDS = (
    "graph_kind",
    "n",
    "u",
    "left_vertex_id",
    "right_vertex_id",
    "residue",
    "connected",
    "left_component_id",
    "right_component_id",
    "distance",
    "path_kind",
    "path_edge_ids",
    "path_directions",
    "charge_valid",
    "endpoint_valid",
)


@dataclass(frozen=True)
class RowData:
    """One fixed indexed row."""

    row_id: int
    n: int
    u: int
    z: int
    denominator: int
    increments: Vector
    weights: Vector


@dataclass(frozen=True)
class Vertex:
    """One normalized U4 vertex."""

    vertex_id: int
    row_id: int
    levels: Vector
    height: int
    source: Vector
    response: Vector
    residue: int
    class_order: int
    m1_profile_id: int
    modular_start_state_id: int | None
    carry_start_state_id: int | None
    pair_start_id: int | None
    root_id: int
    root_shift: int
    inverse_phase: int


@dataclass(frozen=True)
class RootVertex:
    """One distinct M4a physical root."""

    root_id: int
    row_id: int
    root_key: str
    levels: Vector
    height: int
    source: Vector
    response: Vector
    residue: int
    class_order: int
    canonical_object_id: int
    origin_count: int


@dataclass(frozen=True)
class GraphEdge:
    """An oriented stored edge used by graph diagnostics."""

    edge_id: int
    row_id: int
    source: int
    target: int
    delta_source: Vector
    delta_response: Vector
    charge: int


def _encoded(values: Sequence[int]) -> str:
    return json.dumps(tuple(int(value) for value in values), separators=(",", ":"))


def _decoded(value: str | None) -> Vector | None:
    if value is None:
        return None
    payload = json.loads(value)
    if not isinstance(payload, list):
        raise ValueError("encoded vector is not a JSON list")
    return tuple(int(item) for item in payload)


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _write_csv_atomic(
    path: Path,
    fields: Sequence[str],
    rows: Iterable[dict[str, object]],
) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    temporary.replace(path)


def profile_source(levels: Sequence[int]) -> Vector:
    """Return the shift-invariant normalized dyadic source of a height array."""
    if not levels:
        raise ValueError("height array must be nonempty")
    height = max(int(value) for value in levels)
    return tuple(1 << (height - int(value)) for value in levels)


def cyclic_support_span(support: Sequence[int], *, period: int) -> int:
    """Return the shortest cyclic interval containing one support."""
    points = tuple(sorted(set(int(value) for value in support)))
    if period < 1 or any(value < 0 or value >= period for value in points):
        raise ValueError("support lies outside the cyclic row")
    if not points:
        return 0
    empty_gaps = tuple(
        (points[(index + 1) % len(points)] - point - 1) % period
        for index, point in enumerate(points)
    )
    return period - max(empty_gaps)


def _height_tag(left_height: int, right_height: int) -> str:
    difference = right_height - left_height
    if difference == 0:
        return "fixed_height"
    if difference > 0:
        return "height_up"
    if difference < 0:
        return "height_down"
    raise AssertionError("unreachable height comparison")


def _lift_failure_label(predicates: Iterable[str]) -> tuple[str, tuple[str, ...]]:
    """Return an unambiguous lift-failure label and its full candidate set."""
    candidates = tuple(sorted(set(predicates)))
    if not candidates:
        return "no_local_cell_candidate_with_required_charge", ()
    if len(candidates) == 1:
        return candidates[0], candidates
    return "multiple_candidate_failures", candidates


def classify_edit(
    levels: Sequence[int],
    increments: Sequence[int],
    phase: int,
    sign: int,
    *,
    upper_bound: int = 2,
) -> dict[str, object]:
    """Classify one directed unit edit and retain every failure flag."""
    if (
        not levels
        or len(levels) != len(increments)
        or phase < 0
        or phase >= len(levels)
        or sign not in (-1, 1)
    ):
        raise ValueError("invalid cell-edit input")
    target = list(int(value) for value in levels)
    target[phase] += sign
    target_vector = tuple(target)
    size = len(target_vector)
    outside_lower = target_vector[phase] < 0
    outside_upper = target_vector[phase] > upper_bound
    normalization_lost = min(target_vector) != 0
    incoming_failed = (
        target_vector[phase]
        > target_vector[(phase - 1) % size] + int(increments[(phase - 1) % size])
    )
    outgoing_failed = (
        target_vector[(phase + 1) % size]
        > target_vector[phase] + int(increments[phase])
    )
    flags = (
        ("outside_box_lower", outside_lower),
        ("outside_box_upper", outside_upper),
        ("normalization_lost", normalization_lost),
        ("incoming_legality", incoming_failed),
        ("outgoing_legality", outgoing_failed),
    )
    first_failure = next((name for name, failed in flags if failed), None)
    return {
        "target": target_vector,
        "outside_box_lower": int(outside_lower),
        "outside_box_upper": int(outside_upper),
        "normalization_lost": int(normalization_lost),
        "incoming_legality_failed": int(incoming_failed),
        "outgoing_legality_failed": int(outgoing_failed),
        "first_failure": first_failure,
        "mathematically_accepted": int(first_failure is None),
    }


def _source_formula_valid(
    left_levels: Vector,
    right_levels: Vector,
    left_source: Vector,
    right_source: Vector,
) -> bool:
    difference = tuple(right - left for left, right in zip(left_levels, right_levels, strict=True))
    support = tuple(index for index, value in enumerate(difference) if value)
    if len(support) != 1 or abs(difference[support[0]]) != 1:
        return False
    phase = support[0]
    sign = difference[phase]
    left_height = max(left_levels)
    right_height = max(right_levels)
    if right_height == left_height:
        expected = list(left_source)
        expected[phase] = left_source[phase] // 2 if sign == 1 else 2 * left_source[phase]
        return tuple(expected) == right_source
    if right_height == left_height + 1 and sign == 1:
        expected = tuple(value if index == phase else 2 * value for index, value in enumerate(left_source))
        return expected == right_source and left_source[phase] == right_source[phase] == 1
    if right_height == left_height - 1 and sign == -1:
        expected = tuple(value if index == phase else value // 2 for index, value in enumerate(left_source))
        return expected == right_source and left_source[phase] == right_source[phase] == 1
    return False


def _edge_values(
    row: RowData,
    left_levels: Vector,
    right_levels: Vector,
    left_source: Vector,
    right_source: Vector,
    left_response: Vector,
    right_response: Vector,
    left_residue: int,
    right_residue: int,
    *,
    require_cell_source_formula: bool,
) -> dict[str, object]:
    delta_levels = tuple(right - left for left, right in zip(left_levels, right_levels, strict=True))
    delta_source = tuple(right - left for left, right in zip(left_source, right_source, strict=True))
    delta_response = tuple(right - left for left, right in zip(left_response, right_response, strict=True))
    charge = (right_residue - left_residue) % row.denominator
    response_valid = (
        delta_response == response_numerators(row.increments, delta_source)
        and apply_bridge(row.increments, delta_response)
        == tuple(row.denominator * value for value in delta_source)
    )
    character_value = sum(
        weight * value for weight, value in zip(row.weights, delta_source, strict=True)
    )
    charge_valid = (
        charge == character_value % row.denominator == delta_response[0] % row.denominator
    )
    neutral = charge == 0
    divisible = all(value % row.denominator == 0 for value in delta_response)
    integral_equivalence_valid = neutral == divisible
    integral_response = (
        tuple(value // row.denominator for value in delta_response) if neutral else None
    )
    source_formula_valid = (
        _source_formula_valid(left_levels, right_levels, left_source, right_source)
        if require_cell_source_formula
        else True
    )
    support = tuple(index for index, value in enumerate(delta_source) if value)
    return {
        "delta_levels": delta_levels,
        "delta_source": delta_source,
        "delta_response": delta_response,
        "charge": charge,
        "charge_order": class_order(row.denominator, charge),
        "neutral": int(neutral),
        "integral_response": integral_response,
        "support_mask": sum(1 << index for index in support),
        "support_cardinality": len(support),
        "support_span": cyclic_support_span(support, period=row.u),
        "response_valid": int(response_valid),
        "charge_valid": int(charge_valid),
        "integral_equivalence_valid": int(integral_equivalence_valid),
        "source_formula_valid": int(source_formula_valid),
        "all_valid": int(
            response_valid
            and charge_valid
            and integral_equivalence_valid
            and source_formula_valid
        ),
    }


def _initialize_database(connection: sqlite3.Connection) -> None:
    connection.executescript(
        """
        CREATE TABLE rows (
            row_id INTEGER PRIMARY KEY,
            m1_row_id INTEGER NOT NULL,
            m4a_row_id INTEGER NOT NULL,
            n INTEGER NOT NULL,
            u INTEGER NOT NULL,
            z INTEGER NOT NULL,
            denominator INTEGER NOT NULL,
            increments TEXT NOT NULL,
            weights TEXT NOT NULL,
            expected_normalized_vertices INTEGER NOT NULL,
            expected_rooted_vertices INTEGER NOT NULL,
            expected_directed_attempts INTEGER NOT NULL,
            UNIQUE(n, u)
        );
        CREATE TABLE normalized_vertices (
            vertex_id INTEGER PRIMARY KEY,
            row_id INTEGER NOT NULL,
            m1_profile_id INTEGER NOT NULL UNIQUE,
            m4a_object_id INTEGER NOT NULL UNIQUE,
            levels TEXT NOT NULL,
            height INTEGER NOT NULL,
            source TEXT NOT NULL,
            response_numerators TEXT NOT NULL,
            residue INTEGER NOT NULL,
            class_order INTEGER NOT NULL,
            modular_start_state_id INTEGER,
            carry_start_state_id INTEGER,
            pair_start_id INTEGER,
            root_vertex_id INTEGER NOT NULL
        );
        CREATE TABLE edit_attempts (
            attempt_id INTEGER PRIMARY KEY,
            row_id INTEGER NOT NULL,
            source_vertex_id INTEGER NOT NULL,
            phase INTEGER NOT NULL,
            sign INTEGER NOT NULL,
            target_levels TEXT NOT NULL,
            formal_target_source TEXT NOT NULL,
            formal_target_residue INTEGER NOT NULL,
            formal_charge INTEGER NOT NULL,
            outside_box_lower INTEGER NOT NULL,
            outside_box_upper INTEGER NOT NULL,
            normalization_lost INTEGER NOT NULL,
            incoming_legality_failed INTEGER NOT NULL,
            outgoing_legality_failed INTEGER NOT NULL,
            target_membership_missing INTEGER NOT NULL,
            first_failure TEXT,
            accepted INTEGER NOT NULL,
            target_vertex_id INTEGER,
            normalized_edge_id INTEGER,
            UNIQUE(source_vertex_id, phase, sign)
        );
        CREATE TABLE normalized_edges (
            edge_id INTEGER PRIMARY KEY,
            row_id INTEGER NOT NULL,
            left_vertex_id INTEGER NOT NULL,
            right_vertex_id INTEGER NOT NULL,
            edited_phase INTEGER NOT NULL,
            sign_left_to_right INTEGER NOT NULL,
            left_height INTEGER NOT NULL,
            right_height INTEGER NOT NULL,
            height_delta INTEGER NOT NULL,
            height_tag TEXT NOT NULL,
            delta_levels TEXT NOT NULL,
            delta_source TEXT NOT NULL,
            delta_response_numerators TEXT NOT NULL,
            charge INTEGER NOT NULL,
            charge_order INTEGER NOT NULL,
            neutral INTEGER NOT NULL,
            integral_response TEXT,
            support_mask INTEGER NOT NULL,
            support_cardinality INTEGER NOT NULL,
            support_span INTEGER NOT NULL,
            source_formula_valid INTEGER NOT NULL,
            response_valid INTEGER NOT NULL,
            charge_valid INTEGER NOT NULL,
            integral_equivalence_valid INTEGER NOT NULL,
            all_valid INTEGER NOT NULL,
            UNIQUE(left_vertex_id, right_vertex_id)
        );
        CREATE TABLE rooted_vertices (
            root_vertex_id INTEGER PRIMARY KEY,
            row_id INTEGER NOT NULL,
            root_key TEXT NOT NULL UNIQUE,
            canonical_object_id INTEGER NOT NULL,
            levels TEXT NOT NULL,
            height INTEGER NOT NULL,
            source TEXT NOT NULL,
            response_numerators TEXT NOT NULL,
            residue INTEGER NOT NULL,
            class_order INTEGER NOT NULL,
            origin_count INTEGER NOT NULL
        );
        CREATE TABLE root_origin_maps (
            normalized_vertex_id INTEGER PRIMARY KEY,
            root_vertex_id INTEGER NOT NULL,
            root_shift INTEGER NOT NULL,
            inverse_phase INTEGER NOT NULL,
            physical_reroot_unit INTEGER NOT NULL,
            inverse_reconstruction_valid INTEGER NOT NULL,
            physical_transport_valid INTEGER NOT NULL
        );
        CREATE TABLE rooted_edges (
            rooted_edge_id INTEGER PRIMARY KEY,
            row_id INTEGER NOT NULL,
            normalized_edge_id INTEGER NOT NULL UNIQUE,
            source_root_id INTEGER NOT NULL,
            target_root_id INTEGER NOT NULL,
            source_normalized_vertex_id INTEGER NOT NULL,
            target_normalized_vertex_id INTEGER NOT NULL,
            source_root_shift INTEGER NOT NULL,
            target_root_shift INTEGER NOT NULL,
            source_inverse_phase INTEGER NOT NULL,
            target_inverse_phase INTEGER NOT NULL,
            edge_semantics TEXT NOT NULL,
            self_loop INTEGER NOT NULL,
            parallel_key TEXT NOT NULL,
            parallel_multiplicity INTEGER NOT NULL DEFAULT 1,
            source_height INTEGER NOT NULL,
            target_height INTEGER NOT NULL,
            height_delta INTEGER NOT NULL,
            height_tag TEXT NOT NULL,
            delta_source TEXT NOT NULL,
            delta_response_numerators TEXT NOT NULL,
            charge INTEGER NOT NULL,
            charge_order INTEGER NOT NULL,
            neutral INTEGER NOT NULL,
            integral_response TEXT,
            support_mask INTEGER NOT NULL,
            support_cardinality INTEGER NOT NULL,
            support_span INTEGER NOT NULL,
            response_valid INTEGER NOT NULL,
            charge_valid INTEGER NOT NULL,
            integral_equivalence_valid INTEGER NOT NULL,
            all_valid INTEGER NOT NULL
        );
        CREATE TABLE graph_summaries (
            graph_kind TEXT NOT NULL,
            row_id INTEGER NOT NULL,
            vertex_count INTEGER NOT NULL,
            origin_mass INTEGER NOT NULL,
            edge_count INTEGER NOT NULL,
            self_loop_count INTEGER NOT NULL,
            parallel_class_count INTEGER NOT NULL,
            component_count INTEGER NOT NULL,
            residue_count INTEGER NOT NULL,
            zero_fiber_vertices INTEGER NOT NULL,
            charge_gcd INTEGER NOT NULL,
            generated_subgroup_size INTEGER NOT NULL,
            PRIMARY KEY(graph_kind, row_id)
        );
        CREATE TABLE residue_fibers (
            graph_kind TEXT NOT NULL,
            row_id INTEGER NOT NULL,
            residue INTEGER NOT NULL,
            vertex_count INTEGER NOT NULL,
            origin_mass INTEGER NOT NULL,
            is_present INTEGER NOT NULL,
            PRIMARY KEY(graph_kind, row_id, residue)
        );
        CREATE TABLE charge_spectra (
            graph_kind TEXT NOT NULL,
            row_id INTEGER NOT NULL,
            charge INTEGER NOT NULL,
            oriented_edge_count INTEGER NOT NULL,
            signed_occurrences INTEGER NOT NULL,
            PRIMARY KEY(graph_kind, row_id, charge)
        );
        CREATE TABLE components (
            graph_kind TEXT NOT NULL,
            row_id INTEGER NOT NULL,
            component_id INTEGER NOT NULL,
            canonical_vertex_id INTEGER NOT NULL,
            vertex_count INTEGER NOT NULL,
            origin_mass INTEGER NOT NULL,
            edge_count INTEGER NOT NULL,
            self_loop_count INTEGER NOT NULL,
            residue_count INTEGER NOT NULL,
            PRIMARY KEY(graph_kind, row_id, component_id)
        );
        CREATE TABLE component_members (
            graph_kind TEXT NOT NULL,
            row_id INTEGER NOT NULL,
            component_id INTEGER NOT NULL,
            vertex_id INTEGER NOT NULL,
            PRIMARY KEY(graph_kind, row_id, vertex_id)
        );
        CREATE TABLE spanning_forest_edges (
            graph_kind TEXT NOT NULL,
            row_id INTEGER NOT NULL,
            component_id INTEGER NOT NULL,
            edge_id INTEGER NOT NULL,
            parent_vertex_id INTEGER NOT NULL,
            child_vertex_id INTEGER NOT NULL,
            direction INTEGER NOT NULL,
            PRIMARY KEY(graph_kind, row_id, edge_id)
        );
        CREATE TABLE fundamental_cycles (
            cycle_id INTEGER PRIMARY KEY,
            graph_kind TEXT NOT NULL,
            row_id INTEGER NOT NULL,
            component_id INTEGER NOT NULL,
            chord_edge_id INTEGER NOT NULL,
            length INTEGER NOT NULL,
            edge_ids TEXT NOT NULL,
            directions TEXT NOT NULL,
            delta_source_sum TEXT NOT NULL,
            delta_response_sum TEXT NOT NULL,
            charge_sum INTEGER NOT NULL,
            telescoping_valid INTEGER NOT NULL
        );
        CREATE TABLE neutral_pairs (
            neutral_pair_id INTEGER PRIMARY KEY,
            graph_kind TEXT NOT NULL,
            row_id INTEGER NOT NULL,
            left_vertex_id INTEGER NOT NULL,
            right_vertex_id INTEGER NOT NULL,
            residue INTEGER NOT NULL,
            connected INTEGER NOT NULL,
            left_component_id INTEGER NOT NULL,
            right_component_id INTEGER NOT NULL,
            distance INTEGER,
            path_kind TEXT NOT NULL,
            path_edge_ids TEXT,
            path_directions TEXT,
            cumulative_charges TEXT,
            charge_valid INTEGER,
            endpoint_valid INTEGER,
            UNIQUE(graph_kind, row_id, left_vertex_id, right_vertex_id)
        );
        CREATE TABLE cayley_residues (
            graph_kind TEXT NOT NULL,
            row_id INTEGER NOT NULL,
            residue INTEGER NOT NULL,
            is_legal INTEGER NOT NULL,
            reachable INTEGER NOT NULL,
            algebraic_distance INTEGER,
            start_residue INTEGER,
            predecessor_residue INTEGER,
            predecessor_charge INTEGER,
            charge_word TEXT,
            lift_prefix_length INTEGER,
            lift_failure_kind TEXT,
            PRIMARY KEY(graph_kind, row_id, residue)
        );
        CREATE TABLE lift_failures (
            lift_failure_id INTEGER PRIMARY KEY,
            graph_kind TEXT NOT NULL,
            row_id INTEGER NOT NULL,
            target_residue INTEGER NOT NULL,
            start_residue INTEGER,
            failure_step INTEGER,
            required_charge INTEGER,
            frontier_vertices TEXT,
            failure_kind TEXT NOT NULL,
            candidate_failure_predicates TEXT NOT NULL
        );
        CREATE TABLE validation_checks (
            check_id INTEGER PRIMARY KEY,
            stage TEXT NOT NULL,
            graph_kind TEXT,
            row_id INTEGER,
            object_type TEXT,
            object_id INTEGER,
            check_name TEXT NOT NULL,
            valid INTEGER NOT NULL,
            detail TEXT NOT NULL
        );
        """
    )


def _required_schema(
    connection: sqlite3.Connection,
    required: dict[str, set[str]],
    *,
    label: str,
) -> None:
    tables = {
        str(row[0])
        for row in connection.execute("SELECT name FROM sqlite_master WHERE type='table'")
    }
    for table, columns in required.items():
        if table not in tables:
            raise ValueError(f"{label} database is missing table {table!r}")
        actual = {
            str(row[1])
            for row in connection.execute(f"PRAGMA table_info({table})")
        }
        missing = columns - actual
        if missing:
            raise ValueError(
                f"{label} table {table!r} is missing columns {sorted(missing)}"
            )


def _validate_metadata(  # noqa: C901
    *,
    m1_database_path: Path,
    m1_metadata_path: Path,
    m4a_database_path: Path,
    m4a_metadata_path: Path,
    rows: Sequence[tuple[int, int]],
) -> tuple[dict[str, object], dict[str, object]]:
    if set(rows) - ALLOWED_ROWS:
        raise ValueError("M4c is frozen to rows 5:3, 7:4, and 8:5")
    if len(set(rows)) != len(rows) or not rows:
        raise ValueError("rows must be a nonempty unique subset of the frozen panel")
    for path in (
        m1_database_path,
        m1_metadata_path,
        m4a_database_path,
        m4a_metadata_path,
    ):
        if not path.exists():
            raise FileNotFoundError(path)
    m1 = json.loads(m1_metadata_path.read_text(encoding="utf-8"))
    m4a = json.loads(m4a_metadata_path.read_text(encoding="utf-8"))
    if m1.get("status") != "complete":
        raise ValueError("M4c requires completed M1 metadata")
    if m1.get("profile_certificate_schema") != M1_SCHEMA:
        raise ValueError("M4c received an unsupported M1 profile schema")
    if m4a.get("status") != "complete":
        raise ValueError("M4c requires completed M4a metadata")
    if m4a.get("schema_version") != M4A_SCHEMA:
        raise ValueError("M4c received an unsupported M4a schema")
    if int(m4a.get("transport_failures", -1)) != 0:
        raise ValueError("M4c refuses an M4a artifact with transport failures")
    selected = {tuple(int(value) for value in row) for row in rows}
    m1_rows = {tuple(int(value) for value in row) for row in m1.get("rows", [])}
    m4a_rows = {tuple(int(value) for value in row) for row in m4a.get("rows", [])}
    if not selected <= m1_rows or not selected <= m4a_rows:
        raise ValueError("requested rows are absent from completed input metadata")
    m1_hash = _sha256(m1_database_path)
    if m4a.get("input_database_sha256") != m1_hash:
        raise ValueError("M4a metadata was produced from a different M1 database")
    recorded_m4a = Path(str(m4a.get("database_path", "")))
    if recorded_m4a.exists() and recorded_m4a.resolve() != m4a_database_path.resolve():
        raise ValueError("M4a metadata points to a different transport database")
    return m1, m4a


def _input_connections(
    m1_database_path: Path,
    m4a_database_path: Path,
) -> tuple[sqlite3.Connection, sqlite3.Connection]:
    m1 = sqlite3.connect(f"file:{m1_database_path.resolve()}?mode=ro", uri=True)
    m4a = sqlite3.connect(f"file:{m4a_database_path.resolve()}?mode=ro", uri=True)
    for connection in (m1, m4a):
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA query_only=ON")
    _required_schema(
        m1,
        {
            "rows": {"row_id", "n", "u", "denominator", "increments", "weights"},
            "profiles": {
                "profile_id",
                "row_id",
                "source",
                "levels",
                "height",
                "response_numerators",
                "residue",
                "class_order",
                "status",
                "modular_start_state_id",
                "carry_start_state_id",
                "pair_start_id",
            },
            "profile_memberships": {
                "profile_id",
                "universe",
                "stratum",
                "construction_key",
            },
        },
        label="M1",
    )
    _required_schema(
        m4a,
        {
            "rows": {
                "row_id",
                "input_row_id",
                "n",
                "u",
                "z",
                "denominator",
                "reference_increments",
                "reference_weights",
            },
            "indexed_objects": {
                "object_id",
                "input_profile_id",
                "row_id",
                "object_type",
                "source",
                "levels",
                "m1_status",
                "m1_residue",
                "m1_class_order",
            },
            "memberships": {"object_id", "universe", "stratum", "construction_key"},
            "phase_maps": {"object_id", "all_shifts_valid"},
            "root_maps": {
                "object_id",
                "root_status",
                "root_id",
                "root_shift",
                "inverse_phase",
                "physical_reroot_unit",
                "inverse_reconstruction_valid",
                "physical_transport_valid",
            },
            "rooted_profiles": {
                "root_id",
                "row_id",
                "root_key",
                "rooted_levels",
                "height",
                "source",
                "response_numerators",
                "residue",
                "class_order",
            },
        },
        label="M4a",
    )
    return m1, m4a


def _insert_validation(
    connection: sqlite3.Connection,
    *,
    stage: str,
    check_name: str,
    valid: bool,
    detail: str,
    graph_kind: str | None = None,
    row_id: int | None = None,
    object_type: str | None = None,
    object_id: int | None = None,
) -> None:
    connection.execute(
        """
        INSERT INTO validation_checks (
            stage, graph_kind, row_id, object_type, object_id,
            check_name, valid, detail
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            stage,
            graph_kind,
            row_id,
            object_type,
            object_id,
            check_name,
            int(valid),
            detail,
        ),
    )
    if not valid:
        raise ArithmeticError(f"{check_name}: {detail}")


def _require_complete_induced_target_membership(
    connection: sqlite3.Connection,
    *,
    row_id: int,
) -> None:
    """Abort if a mathematically legal edit target is absent from frozen U4."""
    missing_targets = int(
        connection.execute(
            """
            SELECT COUNT(*) FROM edit_attempts
            WHERE row_id = ? AND target_membership_missing = 1
            """,
            (row_id,),
        ).fetchone()[0]
    )
    _insert_validation(
        connection,
        stage="cardinality",
        row_id=row_id,
        check_name="complete_induced_target_membership",
        valid=missing_targets == 0,
        detail=f"missing_targets={missing_targets}",
    )


def _require_no_failed_validations(connection: sqlite3.Connection) -> None:
    """Provide a final completion barrier for every persisted exact check."""
    failed = connection.execute(
        """
        SELECT check_id, check_name, detail
        FROM validation_checks
        WHERE valid != 1
        ORDER BY check_id
        LIMIT 1
        """
    ).fetchone()
    if failed is not None:
        raise ArithmeticError(
            "failed exact validation before completion: "
            f"{failed['check_name']}: {failed['detail']}"
        )


def _load_inputs(  # noqa: C901
    *,
    m1: sqlite3.Connection,
    m4a: sqlite3.Connection,
    output: sqlite3.Connection,
    rows: Sequence[tuple[int, int]],
) -> tuple[
    dict[int, RowData],
    dict[int, Vertex],
    dict[int, RootVertex],
]:
    row_data: dict[int, RowData] = {}
    vertices: dict[int, Vertex] = {}
    roots: dict[int, RootVertex] = {}
    for output_row_id, (n, u) in enumerate(rows, start=1):
        m1_row = m1.execute(
            "SELECT * FROM rows WHERE n = ? AND u = ?",
            (n, u),
        ).fetchone()
        m4a_row = m4a.execute(
            "SELECT * FROM rows WHERE n = ? AND u = ?",
            (n, u),
        ).fetchone()
        if m1_row is None or m4a_row is None:
            raise ValueError(f"row {(n, u)} is missing from an input database")
        increments = _decoded(m1_row["increments"])
        weights = _decoded(m1_row["weights"])
        m4a_increments = _decoded(m4a_row["reference_increments"])
        m4a_weights = _decoded(m4a_row["reference_weights"])
        if increments is None or weights is None:
            raise ValueError(f"row {(n, u)} has null operator data")
        denominator = int(m1_row["denominator"])
        _insert_validation(
            output,
            stage="input",
            row_id=output_row_id,
            check_name="row_alignment",
            valid=(
                denominator == int(m4a_row["denominator"])
                and increments == m4a_increments
                and weights == m4a_weights
                and int(m4a_row["z"]) == n - u
            ),
            detail=f"row={(n, u)}",
        )
        expected_vertices = EXPECTED_NORMALIZED_VERTICES[(n, u)]
        expected_roots = EXPECTED_ROOTED_VERTICES[(n, u)]
        output.execute(
            """
            INSERT INTO rows (
                row_id, m1_row_id, m4a_row_id, n, u, z, denominator,
                increments, weights, expected_normalized_vertices,
                expected_rooted_vertices, expected_directed_attempts
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                output_row_id,
                int(m1_row["row_id"]),
                int(m4a_row["row_id"]),
                n,
                u,
                n - u,
                denominator,
                _encoded(increments),
                _encoded(weights),
                expected_vertices,
                expected_roots,
                2 * u * expected_vertices,
            ),
        )
        row = RowData(
            row_id=output_row_id,
            n=n,
            u=u,
            z=n - u,
            denominator=denominator,
            increments=increments,
            weights=weights,
        )
        row_data[output_row_id] = row

        object_rows = list(
            m4a.execute(
                """
                SELECT DISTINCT
                    io.*, pm.all_shifts_valid,
                    rm.root_status, rm.root_id, rm.root_shift,
                    rm.inverse_phase, rm.physical_reroot_unit,
                    rm.inverse_reconstruction_valid,
                    rm.physical_transport_valid
                FROM indexed_objects io
                JOIN memberships mem ON mem.object_id = io.object_id
                JOIN phase_maps pm ON pm.object_id = io.object_id
                JOIN root_maps rm ON rm.object_id = io.object_id
                WHERE io.row_id = ?
                  AND mem.universe = 'U4'
                  AND mem.stratum = 'mechanical_height_box_0_2'
                ORDER BY io.object_id
                """,
                (int(m4a_row["row_id"]),),
            )
        )
        _insert_validation(
            output,
            stage="input",
            row_id=output_row_id,
            check_name="normalized_vertex_count",
            valid=len(object_rows) == expected_vertices,
            detail=f"expected={expected_vertices} actual={len(object_rows)}",
        )
        row_vertices: list[Vertex] = []
        for object_row in object_rows:
            object_id = int(object_row["object_id"])
            profile_id = int(object_row["input_profile_id"])
            profile = m1.execute(
                "SELECT * FROM profiles WHERE profile_id = ?",
                (profile_id,),
            ).fetchone()
            if profile is None:
                raise ValueError(f"M1 profile {profile_id} is absent")
            levels = _decoded(object_row["levels"])
            source = _decoded(object_row["source"])
            response = _decoded(profile["response_numerators"])
            if levels is None or source is None or response is None:
                raise ValueError(f"object {object_id} has null profile data")
            root_id = int(object_row["root_id"])
            valid_root = (
                object_row["object_type"] == "profile"
                and object_row["m1_status"] == "complete"
                and profile["status"] == "complete"
                and int(object_row["all_shifts_valid"]) == 1
                and object_row["root_status"] == "rooted"
                and int(object_row["inverse_reconstruction_valid"]) == 1
                and int(object_row["physical_transport_valid"]) == 1
                and object_row["physical_reroot_unit"] is not None
            )
            _insert_validation(
                output,
                stage="input",
                row_id=output_row_id,
                object_type="normalized_vertex",
                object_id=object_id,
                check_name="m4a_root_interface",
                valid=valid_root,
                detail=f"object_id={object_id}",
            )
            vertex_valid = (
                len(levels) == u
                and min(levels) == 0
                and max(levels) <= 2
                and all(
                    levels[(phase + 1) % u] <= levels[phase] + increments[phase]
                    for phase in range(u)
                )
                and source == profile_source(levels)
                and source == _decoded(profile["source"])
                and int(profile["height"]) == max(levels)
                and int(profile["residue"])
                == character(increments, source) % denominator
                and int(profile["class_order"])
                == class_order(denominator, int(profile["residue"]))
                and apply_bridge(increments, response)
                == tuple(denominator * value for value in source)
                and response == response_numerators(increments, source)
                and response[0] == character(increments, source)
                and all(value > 0 for value in response)
            )
            _insert_validation(
                output,
                stage="input",
                row_id=output_row_id,
                object_type="normalized_vertex",
                object_id=object_id,
                check_name="normalized_vertex_reconstruction",
                valid=vertex_valid,
                detail=f"object_id={object_id}",
            )
            vertex = Vertex(
                vertex_id=object_id,
                row_id=output_row_id,
                levels=levels,
                height=max(levels),
                source=source,
                response=response,
                residue=int(profile["residue"]),
                class_order=int(profile["class_order"]),
                m1_profile_id=profile_id,
                modular_start_state_id=(
                    int(profile["modular_start_state_id"])
                    if profile["modular_start_state_id"] is not None
                    else None
                ),
                carry_start_state_id=(
                    int(profile["carry_start_state_id"])
                    if profile["carry_start_state_id"] is not None
                    else None
                ),
                pair_start_id=(
                    int(profile["pair_start_id"])
                    if profile["pair_start_id"] is not None
                    else None
                ),
                root_id=root_id,
                root_shift=int(object_row["root_shift"]),
                inverse_phase=int(object_row["inverse_phase"]),
            )
            row_vertices.append(vertex)
            vertices[object_id] = vertex
            output.execute(
                """
                INSERT INTO normalized_vertices (
                    vertex_id, row_id, m1_profile_id, m4a_object_id,
                    levels, height, source, response_numerators, residue,
                    class_order, modular_start_state_id,
                    carry_start_state_id, pair_start_id, root_vertex_id
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    object_id,
                    output_row_id,
                    profile_id,
                    object_id,
                    _encoded(levels),
                    max(levels),
                    _encoded(source),
                    _encoded(response),
                    vertex.residue,
                    vertex.class_order,
                    vertex.modular_start_state_id,
                    vertex.carry_start_state_id,
                    vertex.pair_start_id,
                    root_id,
                ),
            )
            output.execute(
                """
                INSERT INTO root_origin_maps (
                    normalized_vertex_id, root_vertex_id, root_shift,
                    inverse_phase, physical_reroot_unit,
                    inverse_reconstruction_valid, physical_transport_valid
                ) VALUES (?, ?, ?, ?, ?, 1, 1)
                """,
                (
                    object_id,
                    root_id,
                    vertex.root_shift,
                    vertex.inverse_phase,
                    int(object_row["physical_reroot_unit"]),
                ),
            )

        origins_by_root: dict[int, list[Vertex]] = defaultdict(list)
        for vertex in row_vertices:
            origins_by_root[vertex.root_id].append(vertex)
        _insert_validation(
            output,
            stage="input",
            row_id=output_row_id,
            check_name="rooted_vertex_count",
            valid=len(origins_by_root) == expected_roots,
            detail=f"expected={expected_roots} actual={len(origins_by_root)}",
        )
        level_to_object = {vertex.levels: vertex.vertex_id for vertex in row_vertices}
        for root_id, origins in sorted(origins_by_root.items()):
            root_record = m4a.execute(
                "SELECT * FROM rooted_profiles WHERE root_id = ?",
                (root_id,),
            ).fetchone()
            if root_record is None:
                raise ValueError(f"M4a root {root_id} is absent")
            levels = _decoded(root_record["rooted_levels"])
            source = _decoded(root_record["source"])
            response = _decoded(root_record["response_numerators"])
            if levels is None or source is None or response is None:
                raise ValueError(f"root {root_id} has null rooted data")
            canonical_object_id = level_to_object.get(levels)
            root_valid = (
                canonical_object_id is not None
                and source == profile_source(levels)
                and int(root_record["height"]) == max(levels)
                and int(root_record["residue"])
                == character(increments, source) % denominator
                and int(root_record["class_order"])
                == class_order(denominator, int(root_record["residue"]))
                and apply_bridge(increments, response)
                == tuple(denominator * value for value in source)
                and response == response_numerators(increments, source)
                and response[0] == character(increments, source)
                and all(value > 0 for value in response)
            )
            _insert_validation(
                output,
                stage="input",
                row_id=output_row_id,
                object_type="rooted_vertex",
                object_id=root_id,
                check_name="rooted_vertex_reconstruction",
                valid=root_valid,
                detail=f"root_id={root_id}",
            )
            if canonical_object_id is None:
                raise ArithmeticError(f"root {root_id} lacks a normalized origin")
            root = RootVertex(
                root_id=root_id,
                row_id=output_row_id,
                root_key=str(root_record["root_key"]),
                levels=levels,
                height=max(levels),
                source=source,
                response=response,
                residue=int(root_record["residue"]),
                class_order=int(root_record["class_order"]),
                canonical_object_id=canonical_object_id,
                origin_count=len(origins),
            )
            roots[root_id] = root
            output.execute(
                """
                INSERT INTO rooted_vertices (
                    root_vertex_id, row_id, root_key, canonical_object_id,
                    levels, height, source, response_numerators, residue,
                    class_order, origin_count
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    root_id,
                    output_row_id,
                    root.root_key,
                    canonical_object_id,
                    _encoded(levels),
                    root.height,
                    _encoded(source),
                    _encoded(response),
                    root.residue,
                    root.class_order,
                    root.origin_count,
                ),
            )
    return row_data, vertices, roots


def _record_edge_validation(
    output: sqlite3.Connection,
    *,
    graph_kind: str,
    row_id: int,
    edge_id: int,
    values: dict[str, object],
) -> None:
    _insert_validation(
        output,
        stage="edge",
        graph_kind=graph_kind,
        row_id=row_id,
        object_type="edge",
        object_id=edge_id,
        check_name="edge_exact_reconstruction",
        valid=bool(values["all_valid"]),
        detail=json.dumps(
            {
                "response_valid": values["response_valid"],
                "charge_valid": values["charge_valid"],
                "integral_equivalence_valid": values["integral_equivalence_valid"],
                "source_formula_valid": values["source_formula_valid"],
            },
            separators=(",", ":"),
        ),
    )


def _enumerate_normalized_graph(  # noqa: C901
    *,
    output: sqlite3.Connection,
    rows: dict[int, RowData],
    vertices: dict[int, Vertex],
    checkpoint_every: int,
    on_checkpoint,
    progress,
) -> list[GraphEdge]:
    graph_edges: list[GraphEdge] = []
    edge_by_pair: dict[tuple[int, int], int] = {}
    attempt_count = 0
    for row_id, row in sorted(rows.items()):
        row_vertices = sorted(
            (vertex for vertex in vertices.values() if vertex.row_id == row_id),
            key=lambda vertex: vertex.vertex_id,
        )
        lookup = {vertex.levels: vertex for vertex in row_vertices}
        for vertex in row_vertices:
            for phase in range(row.u):
                for sign in (-1, 1):
                    result = classify_edit(
                        vertex.levels,
                        row.increments,
                        phase,
                        sign,
                    )
                    target_levels = result["target"]
                    if not isinstance(target_levels, tuple):
                        raise TypeError("cell-edit classifier returned a non-vector target")
                    formal_source = profile_source(target_levels)
                    formal_residue = (
                        character(row.increments, formal_source) % row.denominator
                    )
                    formal_charge = (formal_residue - vertex.residue) % row.denominator
                    target = lookup.get(target_levels)
                    target_missing = int(
                        bool(result["mathematically_accepted"]) and target is None
                    )
                    first_failure = result["first_failure"]
                    if target_missing:
                        first_failure = "target_membership_missing"
                    accepted = target is not None and first_failure is None
                    cursor = output.execute(
                        """
                        INSERT INTO edit_attempts (
                            row_id, source_vertex_id, phase, sign,
                            target_levels, formal_target_source,
                            formal_target_residue, formal_charge,
                            outside_box_lower, outside_box_upper,
                            normalization_lost, incoming_legality_failed,
                            outgoing_legality_failed,
                            target_membership_missing, first_failure,
                            accepted, target_vertex_id
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                        """,
                        (
                            row_id,
                            vertex.vertex_id,
                            phase,
                            sign,
                            _encoded(target_levels),
                            _encoded(formal_source),
                            formal_residue,
                            formal_charge,
                            result["outside_box_lower"],
                            result["outside_box_upper"],
                            result["normalization_lost"],
                            result["incoming_legality_failed"],
                            result["outgoing_legality_failed"],
                            target_missing,
                            first_failure,
                            int(accepted),
                            target.vertex_id if target is not None else None,
                        ),
                    )
                    attempt_id = int(cursor.lastrowid)
                    attempt_count += 1
                    if accepted:
                        if target is None:
                            raise ArithmeticError("accepted edit has no target vertex")
                        pair = tuple(sorted((vertex.vertex_id, target.vertex_id)))
                        edge_id = edge_by_pair.get(pair)
                        if edge_id is None:
                            left = vertices[pair[0]]
                            right = vertices[pair[1]]
                            delta_levels = tuple(
                                right_value - left_value
                                for left_value, right_value in zip(
                                    left.levels,
                                    right.levels,
                                    strict=True,
                                )
                            )
                            changed = tuple(
                                index
                                for index, value in enumerate(delta_levels)
                                if value
                            )
                            if len(changed) != 1 or abs(delta_levels[changed[0]]) != 1:
                                raise ArithmeticError(
                                    "accepted edge is not one unit edit"
                                )
                            values = _edge_values(
                                row,
                                left.levels,
                                right.levels,
                                left.source,
                                right.source,
                                left.response,
                                right.response,
                                left.residue,
                                right.residue,
                                require_cell_source_formula=True,
                            )
                            edge_cursor = output.execute(
                                """
                                INSERT INTO normalized_edges (
                                    row_id, left_vertex_id, right_vertex_id,
                                    edited_phase, sign_left_to_right,
                                    left_height, right_height, height_delta,
                                    height_tag, delta_levels, delta_source,
                                    delta_response_numerators, charge,
                                    charge_order, neutral, integral_response,
                                    support_mask, support_cardinality,
                                    support_span, source_formula_valid,
                                    response_valid, charge_valid,
                                    integral_equivalence_valid, all_valid
                                ) VALUES (
                                    ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?,
                                    ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
                                )
                                """,
                                (
                                    row_id,
                                    left.vertex_id,
                                    right.vertex_id,
                                    changed[0],
                                    delta_levels[changed[0]],
                                    left.height,
                                    right.height,
                                    right.height - left.height,
                                    _height_tag(left.height, right.height),
                                    _encoded(values["delta_levels"]),
                                    _encoded(values["delta_source"]),
                                    _encoded(values["delta_response"]),
                                    values["charge"],
                                    values["charge_order"],
                                    values["neutral"],
                                    (
                                        _encoded(values["integral_response"])
                                        if values["integral_response"] is not None
                                        else None
                                    ),
                                    values["support_mask"],
                                    values["support_cardinality"],
                                    values["support_span"],
                                    values["source_formula_valid"],
                                    values["response_valid"],
                                    values["charge_valid"],
                                    values["integral_equivalence_valid"],
                                    values["all_valid"],
                                ),
                            )
                            edge_id = int(edge_cursor.lastrowid)
                            edge_by_pair[pair] = edge_id
                            _record_edge_validation(
                                output,
                                graph_kind="normalized",
                                row_id=row_id,
                                edge_id=edge_id,
                                values=values,
                            )
                            graph_edges.append(
                                GraphEdge(
                                    edge_id=edge_id,
                                    row_id=row_id,
                                    source=left.vertex_id,
                                    target=right.vertex_id,
                                    delta_source=values["delta_source"],
                                    delta_response=values["delta_response"],
                                    charge=int(values["charge"]),
                                )
                            )
                        output.execute(
                            "UPDATE edit_attempts SET normalized_edge_id = ? WHERE attempt_id = ?",
                            (edge_id, attempt_id),
                        )
                    if attempt_count % checkpoint_every == 0:
                        on_checkpoint()
                        progress("attempt-checkpoint", force=True)
                    else:
                        progress("attempt")
        expected = 2 * row.u * EXPECTED_NORMALIZED_VERTICES[(row.n, row.u)]
        actual = int(
            output.execute(
                "SELECT COUNT(*) FROM edit_attempts WHERE row_id = ?",
                (row_id,),
            ).fetchone()[0]
        )
        _insert_validation(
            output,
            stage="cardinality",
            row_id=row_id,
            check_name="directed_attempt_count",
            valid=actual == expected,
            detail=f"expected={expected} actual={actual}",
        )
        _require_complete_induced_target_membership(
            output,
            row_id=row_id,
        )
        output.execute(
            """
            UPDATE edit_attempts
            SET normalized_edge_id = (
                SELECT ne.edge_id
                FROM normalized_edges ne
                WHERE ne.row_id = edit_attempts.row_id
                  AND ne.left_vertex_id = MIN(
                      edit_attempts.source_vertex_id,
                      edit_attempts.target_vertex_id
                  )
                  AND ne.right_vertex_id = MAX(
                      edit_attempts.source_vertex_id,
                      edit_attempts.target_vertex_id
                  )
            )
            WHERE row_id = ? AND accepted = 1
            """,
            (row_id,),
        )
        accepted_without_edge = int(
            output.execute(
                """
                SELECT COUNT(*) FROM edit_attempts
                WHERE row_id = ? AND accepted = 1
                  AND normalized_edge_id IS NULL
                """,
                (row_id,),
            ).fetchone()[0]
        )
        _insert_validation(
            output,
            stage="cardinality",
            row_id=row_id,
            check_name="accepted_attempt_edge_link",
            valid=accepted_without_edge == 0,
            detail=f"unlinked={accepted_without_edge}",
        )
        edge_count = int(
            output.execute(
                "SELECT COUNT(*) FROM normalized_edges WHERE row_id = ?",
                (row_id,),
            ).fetchone()[0]
        )
        accepted_count = int(
            output.execute(
                """
                SELECT COUNT(*) FROM edit_attempts
                WHERE row_id = ? AND accepted = 1
                """,
                (row_id,),
            ).fetchone()[0]
        )
        _insert_validation(
            output,
            stage="cardinality",
            row_id=row_id,
            check_name="accepted_attempt_symmetry",
            valid=accepted_count == 2 * edge_count,
            detail=f"accepted={accepted_count} edges={edge_count}",
        )
        _insert_validation(
            output,
            stage="cardinality",
            row_id=row_id,
            check_name="normalized_edge_ceiling",
            valid=edge_count <= expected // 2,
            detail=f"edges={edge_count} ceiling={expected // 2}",
        )
    return graph_edges


def _build_rooted_graph(
    *,
    output: sqlite3.Connection,
    rows: dict[int, RowData],
    vertices: dict[int, Vertex],
    roots: dict[int, RootVertex],
    normalized_edges: Sequence[GraphEdge],
) -> list[GraphEdge]:
    rooted_edges: list[GraphEdge] = []
    for edge in sorted(normalized_edges, key=lambda item: item.edge_id):
        row = rows[edge.row_id]
        left = vertices[edge.source]
        right = vertices[edge.target]
        source_root = roots[left.root_id]
        target_root = roots[right.root_id]
        values = _edge_values(
            row,
            source_root.levels,
            target_root.levels,
            source_root.source,
            target_root.source,
            source_root.response,
            target_root.response,
            source_root.residue,
            target_root.residue,
            require_cell_source_formula=False,
        )
        root_pair = tuple(sorted((source_root.root_id, target_root.root_id)))
        parallel_key = f"{row.n}:{row.u}:{root_pair[0]}:{root_pair[1]}"
        output.execute(
            """
            INSERT INTO rooted_edges (
                rooted_edge_id, row_id, normalized_edge_id,
                source_root_id, target_root_id,
                source_normalized_vertex_id,
                target_normalized_vertex_id, source_root_shift,
                target_root_shift, source_inverse_phase,
                target_inverse_phase, edge_semantics, self_loop,
                parallel_key, source_height, target_height,
                height_delta, height_tag, delta_source,
                delta_response_numerators, charge, charge_order,
                neutral, integral_response, support_mask,
                support_cardinality, support_span, response_valid,
                charge_valid, integral_equivalence_valid, all_valid
            ) VALUES (
                ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?,
                ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
            )
            """,
            (
                edge.edge_id,
                edge.row_id,
                edge.edge_id,
                source_root.root_id,
                target_root.root_id,
                left.vertex_id,
                right.vertex_id,
                left.root_shift,
                right.root_shift,
                left.inverse_phase,
                right.inverse_phase,
                "image_of_normalized_cell_edge",
                int(source_root.root_id == target_root.root_id),
                parallel_key,
                source_root.height,
                target_root.height,
                target_root.height - source_root.height,
                _height_tag(source_root.height, target_root.height),
                _encoded(values["delta_source"]),
                _encoded(values["delta_response"]),
                values["charge"],
                values["charge_order"],
                values["neutral"],
                (
                    _encoded(values["integral_response"])
                    if values["integral_response"] is not None
                    else None
                ),
                values["support_mask"],
                values["support_cardinality"],
                values["support_span"],
                values["response_valid"],
                values["charge_valid"],
                values["integral_equivalence_valid"],
                values["all_valid"],
            ),
        )
        _record_edge_validation(
            output,
            graph_kind="rooted",
            row_id=edge.row_id,
            edge_id=edge.edge_id,
            values=values,
        )
        rooted_edges.append(
            GraphEdge(
                edge_id=edge.edge_id,
                row_id=edge.row_id,
                source=source_root.root_id,
                target=target_root.root_id,
                delta_source=values["delta_source"],
                delta_response=values["delta_response"],
                charge=int(values["charge"]),
            )
        )
    multiplicities = {
        str(row["parallel_key"]): int(row["count"])
        for row in output.execute(
            """
            SELECT parallel_key, COUNT(*) AS count
            FROM rooted_edges GROUP BY parallel_key
            """
        )
    }
    for key, multiplicity in multiplicities.items():
        output.execute(
            "UPDATE rooted_edges SET parallel_multiplicity = ? WHERE parallel_key = ?",
            (multiplicity, key),
        )
    _insert_validation(
        output,
        stage="cardinality",
        check_name="rooted_multiedge_count",
        valid=len(rooted_edges) == len(normalized_edges),
        detail=f"normalized={len(normalized_edges)} rooted={len(rooted_edges)}",
    )
    return rooted_edges


def _final_cardinality_checks(
    *,
    output: sqlite3.Connection,
    rows: dict[int, RowData],
) -> None:
    """Enforce the frozen finite-domain output ceilings."""
    for row_id, row in sorted(rows.items()):
        normalized_vertices = EXPECTED_NORMALIZED_VERTICES[(row.n, row.u)]
        rooted_vertices = EXPECTED_ROOTED_VERTICES[(row.n, row.u)]
        normalized_pairs = int(
            output.execute(
                """
                SELECT COUNT(*) FROM neutral_pairs
                WHERE graph_kind = 'normalized' AND row_id = ?
                """,
                (row_id,),
            ).fetchone()[0]
        )
        rooted_pairs = int(
            output.execute(
                """
                SELECT COUNT(*) FROM neutral_pairs
                WHERE graph_kind = 'rooted' AND row_id = ?
                """,
                (row_id,),
            ).fetchone()[0]
        )
        _insert_validation(
            output,
            stage="cardinality",
            row_id=row_id,
            check_name="normalized_neutral_pair_ceiling",
            valid=normalized_pairs <= math.comb(normalized_vertices, 2),
            detail=(
                f"pairs={normalized_pairs} "
                f"ceiling={math.comb(normalized_vertices, 2)}"
            ),
        )
        _insert_validation(
            output,
            stage="cardinality",
            row_id=row_id,
            check_name="rooted_neutral_pair_ceiling",
            valid=rooted_pairs <= math.comb(rooted_vertices, 2),
            detail=(
                f"pairs={rooted_pairs} "
                f"ceiling={math.comb(rooted_vertices, 2)}"
            ),
        )
        for graph_kind in ("normalized", "rooted"):
            cayley_count = int(
                output.execute(
                    """
                    SELECT COUNT(*) FROM cayley_residues
                    WHERE graph_kind = ? AND row_id = ?
                    """,
                    (graph_kind, row_id),
                ).fetchone()[0]
            )
            _insert_validation(
                output,
                stage="cardinality",
                graph_kind=graph_kind,
                row_id=row_id,
                check_name="complete_cayley_residue_table",
                valid=cayley_count == row.denominator,
                detail=f"expected={row.denominator} actual={cayley_count}",
            )
        origin_mass = int(
            output.execute(
                """
                SELECT COALESCE(SUM(origin_count), 0)
                FROM rooted_vertices WHERE row_id = ?
                """,
                (row_id,),
            ).fetchone()[0]
        )
        _insert_validation(
            output,
            stage="cardinality",
            row_id=row_id,
            check_name="rooted_origin_mass",
            valid=origin_mass == normalized_vertices,
            detail=f"expected={normalized_vertices} actual={origin_mass}",
        )


def _adjacency(
    vertices: Sequence[int],
    edges: Sequence[GraphEdge],
) -> dict[int, list[tuple[int, int, int]]]:
    adjacency: dict[int, list[tuple[int, int, int]]] = {
        int(vertex): [] for vertex in vertices
    }
    for edge in edges:
        adjacency[edge.source].append((edge.target, edge.edge_id, 1))
        if edge.source != edge.target:
            adjacency[edge.target].append((edge.source, edge.edge_id, -1))
        else:
            adjacency[edge.source].append((edge.target, edge.edge_id, -1))
    for value in adjacency.values():
        value.sort(key=lambda item: (item[0], item[1], -item[2]))
    return adjacency


def _components(
    vertices: Sequence[int],
    adjacency: dict[int, list[tuple[int, int, int]]],
) -> tuple[dict[int, int], dict[int, list[int]]]:
    component_of: dict[int, int] = {}
    members: dict[int, list[int]] = {}
    component_id = 0
    for start in sorted(vertices):
        if start in component_of:
            continue
        component_id += 1
        queue = deque((start,))
        component_of[start] = component_id
        members[component_id] = []
        while queue:
            vertex = queue.popleft()
            members[component_id].append(vertex)
            for neighbor, _, _ in adjacency[vertex]:
                if neighbor not in component_of:
                    component_of[neighbor] = component_id
                    queue.append(neighbor)
        members[component_id].sort()
    return component_of, members


def _forest(
    members: dict[int, list[int]],
    adjacency: dict[int, list[tuple[int, int, int]]],
) -> tuple[
    set[int],
    dict[int, tuple[int, int, int] | None],
]:
    tree_edges: set[int] = set()
    parent: dict[int, tuple[int, int, int] | None] = {}
    for component_vertices in members.values():
        root = min(component_vertices)
        parent[root] = None
        queue = deque((root,))
        while queue:
            vertex = queue.popleft()
            for neighbor, edge_id, direction in adjacency[vertex]:
                if neighbor == vertex or neighbor in parent:
                    continue
                parent[neighbor] = (vertex, edge_id, direction)
                tree_edges.add(edge_id)
                queue.append(neighbor)
    return tree_edges, parent


def _tree_path(
    start: int,
    target: int,
    tree_adjacency: dict[int, list[tuple[int, int, int]]],
) -> list[tuple[int, int]]:
    if start == target:
        return []
    queue = deque((start,))
    previous: dict[int, tuple[int, int, int] | None] = {start: None}
    while queue and target not in previous:
        vertex = queue.popleft()
        for neighbor, edge_id, direction in tree_adjacency[vertex]:
            if neighbor in previous:
                continue
            previous[neighbor] = (vertex, edge_id, direction)
            queue.append(neighbor)
    if target not in previous:
        raise ArithmeticError("spanning-tree path is absent")
    reverse_path: list[tuple[int, int]] = []
    cursor = target
    while cursor != start:
        step = previous[cursor]
        if step is None:
            raise ArithmeticError("tree path terminated before its start")
        prior, edge_id, direction_prior_to_cursor = step
        reverse_path.append((edge_id, direction_prior_to_cursor))
        cursor = prior
    reverse_path.reverse()
    return reverse_path


def _shortest_path(
    start: int,
    target: int,
    adjacency: dict[int, list[tuple[int, int, int]]],
) -> list[tuple[int, int]] | None:
    if start == target:
        return []
    queue = deque((start,))
    previous: dict[int, tuple[int, int, int] | None] = {start: None}
    while queue and target not in previous:
        vertex = queue.popleft()
        for neighbor, edge_id, direction in adjacency[vertex]:
            if neighbor == vertex or neighbor in previous:
                continue
            previous[neighbor] = (vertex, edge_id, direction)
            queue.append(neighbor)
    if target not in previous:
        return None
    reverse_path: list[tuple[int, int]] = []
    cursor = target
    while cursor != start:
        step = previous[cursor]
        if step is None:
            raise ArithmeticError("shortest path terminated before its start")
        prior, edge_id, direction = step
        reverse_path.append((edge_id, direction))
        cursor = prior
    reverse_path.reverse()
    return reverse_path


def _sum_path(
    path: Sequence[tuple[int, int]],
    edge_by_id: dict[int, GraphEdge],
    *,
    period: int,
    denominator: int,
) -> tuple[Vector, Vector, int, list[int]]:
    source_sum = [0] * period
    response_sum = [0] * period
    charge_sum = 0
    cumulative: list[int] = []
    for edge_id, direction in path:
        edge = edge_by_id[edge_id]
        for phase in range(period):
            source_sum[phase] += direction * edge.delta_source[phase]
            response_sum[phase] += direction * edge.delta_response[phase]
        charge_sum = (charge_sum + direction * edge.charge) % denominator
        cumulative.append(charge_sum)
    return tuple(source_sum), tuple(response_sum), charge_sum, cumulative


def _graph_analysis(  # noqa: C901
    *,
    output: sqlite3.Connection,
    graph_kind: str,
    row: RowData,
    vertex_ids: Sequence[int],
    origin_mass: dict[int, int],
    residues: dict[int, int],
    sources: dict[int, Vector],
    responses: dict[int, Vector],
    edges: Sequence[GraphEdge],
) -> None:
    edge_by_id = {edge.edge_id: edge for edge in edges}
    adjacency = _adjacency(vertex_ids, edges)
    component_of, members = _components(vertex_ids, adjacency)
    tree_edges, parent = _forest(members, adjacency)
    tree_adjacency = {vertex: [] for vertex in vertex_ids}
    for vertex, parent_step in parent.items():
        if parent_step is None:
            continue
        parent_vertex, edge_id, direction = parent_step
        tree_adjacency[parent_vertex].append((vertex, edge_id, direction))
        tree_adjacency[vertex].append((parent_vertex, edge_id, -direction))
        output.execute(
            """
            INSERT INTO spanning_forest_edges (
                graph_kind, row_id, component_id, edge_id,
                parent_vertex_id, child_vertex_id, direction
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                graph_kind,
                row.row_id,
                component_of[vertex],
                edge_id,
                parent_vertex,
                vertex,
                direction,
            ),
        )
    for value in tree_adjacency.values():
        value.sort(key=lambda item: (item[0], item[1], -item[2]))

    for component_id, component_vertices in sorted(members.items()):
        component_edges = [
            edge
            for edge in edges
            if component_of[edge.source] == component_id
            and component_of[edge.target] == component_id
        ]
        output.execute(
            """
            INSERT INTO components (
                graph_kind, row_id, component_id, canonical_vertex_id,
                vertex_count, origin_mass, edge_count, self_loop_count,
                residue_count
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                graph_kind,
                row.row_id,
                component_id,
                min(component_vertices),
                len(component_vertices),
                sum(origin_mass[vertex] for vertex in component_vertices),
                len(component_edges),
                sum(edge.source == edge.target for edge in component_edges),
                len({residues[vertex] for vertex in component_vertices}),
            ),
        )
        output.executemany(
            """
            INSERT INTO component_members (
                graph_kind, row_id, component_id, vertex_id
            ) VALUES (?, ?, ?, ?)
            """,
            (
                (graph_kind, row.row_id, component_id, vertex)
                for vertex in component_vertices
            ),
        )

    non_tree_edges = [edge for edge in edges if edge.edge_id not in tree_edges]
    expected_cycle_rank = len(edges) - len(vertex_ids) + len(members)
    _insert_validation(
        output,
        stage="graph",
        graph_kind=graph_kind,
        row_id=row.row_id,
        check_name="fundamental_cycle_rank",
        valid=len(non_tree_edges) == expected_cycle_rank,
        detail=(
            f"non_tree={len(non_tree_edges)} "
            f"E-V+C={expected_cycle_rank}"
        ),
    )
    for chord in sorted(non_tree_edges, key=lambda edge: edge.edge_id):
        if chord.source == chord.target:
            path = [(chord.edge_id, 1)]
        else:
            path = [(chord.edge_id, 1), *_tree_path(
                chord.target,
                chord.source,
                tree_adjacency,
            )]
        source_sum, response_sum, charge_sum, _ = _sum_path(
            path,
            edge_by_id,
            period=row.u,
            denominator=row.denominator,
        )
        valid = (
            source_sum == (0,) * row.u
            and response_sum == (0,) * row.u
            and charge_sum == 0
        )
        output.execute(
            """
            INSERT INTO fundamental_cycles (
                graph_kind, row_id, component_id, chord_edge_id,
                length, edge_ids, directions, delta_source_sum,
                delta_response_sum, charge_sum, telescoping_valid
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                graph_kind,
                row.row_id,
                component_of[chord.source],
                chord.edge_id,
                len(path),
                _encoded(tuple(edge_id for edge_id, _ in path)),
                _encoded(tuple(direction for _, direction in path)),
                _encoded(source_sum),
                _encoded(response_sum),
                charge_sum,
                int(valid),
            ),
        )
        _insert_validation(
            output,
            stage="graph",
            graph_kind=graph_kind,
            row_id=row.row_id,
            object_type="fundamental_cycle",
            object_id=chord.edge_id,
            check_name="cycle_telescoping",
            valid=valid,
            detail=f"chord={chord.edge_id}",
        )

    by_residue: dict[int, list[int]] = defaultdict(list)
    for vertex in vertex_ids:
        by_residue[residues[vertex]].append(vertex)
    for residue, fiber in sorted(by_residue.items()):
        for left_index, left in enumerate(sorted(fiber)):
            for right in sorted(fiber)[left_index + 1 :]:
                connected = component_of[left] == component_of[right]
                path = _shortest_path(left, right, adjacency) if connected else None
                if connected and path is None:
                    raise ArithmeticError("component membership lacks a path")
                if path is None:
                    distance = None
                    path_kind = "disconnected_in_bounded_graph"
                    edge_ids = None
                    directions = None
                    cumulative = None
                    charge_valid = None
                    endpoint_valid = None
                else:
                    source_sum, response_sum, charge_sum, cumulative_values = _sum_path(
                        path,
                        edge_by_id,
                        period=row.u,
                        denominator=row.denominator,
                    )
                    expected_source = tuple(
                        right_value - left_value
                        for left_value, right_value in zip(
                            sources[left],
                            sources[right],
                            strict=True,
                        )
                    )
                    expected_response = tuple(
                        right_value - left_value
                        for left_value, right_value in zip(
                            responses[left],
                            responses[right],
                            strict=True,
                        )
                    )
                    distance = len(path)
                    path_kind = (
                        "neutral_edge" if distance == 1 else "neutral_composite"
                    )
                    edge_ids = _encoded(tuple(edge_id for edge_id, _ in path))
                    directions = _encoded(tuple(direction for _, direction in path))
                    cumulative = _encoded(cumulative_values)
                    charge_valid = int(charge_sum == 0)
                    endpoint_valid = int(
                        source_sum == expected_source
                        and response_sum == expected_response
                    )
                    _insert_validation(
                        output,
                        stage="graph",
                        graph_kind=graph_kind,
                        row_id=row.row_id,
                        check_name="neutral_path_reconstruction",
                        valid=bool(charge_valid and endpoint_valid),
                        detail=f"left={left} right={right}",
                    )
                output.execute(
                    """
                    INSERT INTO neutral_pairs (
                        graph_kind, row_id, left_vertex_id,
                        right_vertex_id, residue, connected,
                        left_component_id, right_component_id, distance,
                        path_kind, path_edge_ids, path_directions,
                        cumulative_charges, charge_valid, endpoint_valid
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        graph_kind,
                        row.row_id,
                        left,
                        right,
                        residue,
                        int(connected),
                        component_of[left],
                        component_of[right],
                        distance,
                        path_kind,
                        edge_ids,
                        directions,
                        cumulative,
                        charge_valid,
                        endpoint_valid,
                    ),
                )

    for residue in range(row.denominator):
        fiber = by_residue.get(residue, [])
        output.execute(
            """
            INSERT INTO residue_fibers (
                graph_kind, row_id, residue, vertex_count,
                origin_mass, is_present
            ) VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                graph_kind,
                row.row_id,
                residue,
                len(fiber),
                sum(origin_mass[vertex] for vertex in fiber),
                int(bool(fiber)),
            ),
        )

    oriented = Counter(edge.charge for edge in edges)
    signed = Counter()
    for edge in edges:
        signed[edge.charge] += 1
        signed[(-edge.charge) % row.denominator] += 1
    for charge in sorted(signed):
        output.execute(
            """
            INSERT INTO charge_spectra (
                graph_kind, row_id, charge, oriented_edge_count,
                signed_occurrences
            ) VALUES (?, ?, ?, ?, ?)
            """,
            (
                graph_kind,
                row.row_id,
                charge,
                oriented[charge],
                signed[charge],
            ),
        )
    charge_gcd = row.denominator
    for edge in edges:
        charge_gcd = math.gcd(charge_gcd, edge.charge)
    parallel_counter = Counter(
        tuple(sorted((edge.source, edge.target))) for edge in edges
    )
    output.execute(
        """
        INSERT INTO graph_summaries (
            graph_kind, row_id, vertex_count, origin_mass, edge_count,
            self_loop_count, parallel_class_count, component_count,
            residue_count, zero_fiber_vertices, charge_gcd,
            generated_subgroup_size
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            graph_kind,
            row.row_id,
            len(vertex_ids),
            sum(origin_mass.values()),
            len(edges),
            sum(edge.source == edge.target for edge in edges),
            sum(count > 1 for count in parallel_counter.values()),
            len(members),
            len(by_residue),
            len(by_residue.get(0, [])),
            charge_gcd,
            row.denominator // charge_gcd,
        ),
    )
    _cayley_analysis(
        output=output,
        graph_kind=graph_kind,
        row=row,
        vertex_ids=vertex_ids,
        residues=residues,
        adjacency=adjacency,
        edges=edges,
    )


def _cayley_analysis(  # noqa: C901
    *,
    output: sqlite3.Connection,
    graph_kind: str,
    row: RowData,
    vertex_ids: Sequence[int],
    residues: dict[int, int],
    adjacency: dict[int, list[tuple[int, int, int]]],
    edges: Sequence[GraphEdge],
) -> None:
    edge_by_id = {edge.edge_id: edge for edge in edges}
    legal_residues = sorted({residues[vertex] for vertex in vertex_ids})
    generators = sorted(
        {
            charge
            for edge in edges
            for charge in (
                edge.charge,
                (-edge.charge) % row.denominator,
            )
            if charge != 0
        }
    )
    distance: dict[int, int] = {}
    start_of: dict[int, int] = {}
    predecessor: dict[int, tuple[int, int] | None] = {}
    queue: deque[int] = deque()
    for residue in legal_residues:
        distance[residue] = 0
        start_of[residue] = residue
        predecessor[residue] = None
        queue.append(residue)
    while queue:
        residue = queue.popleft()
        for charge in generators:
            target = (residue + charge) % row.denominator
            if target in distance:
                continue
            distance[target] = distance[residue] + 1
            start_of[target] = start_of[residue]
            predecessor[target] = (residue, charge)
            queue.append(target)

    for target in range(row.denominator):
        word: list[int] = []
        cursor = target
        while cursor in predecessor and predecessor[cursor] is not None:
            prior, charge = predecessor[cursor]  # type: ignore[misc]
            word.append(charge)
            cursor = prior
        word.reverse()
        lift_prefix: int | None = None
        failure_kind: str | None = None
        if target not in legal_residues:
            if target not in distance:
                lift_prefix = 0
                failure_kind = "outside_generated_cosets"
            else:
                start_residue = start_of[target]
                frontier = {
                    vertex for vertex in vertex_ids if residues[vertex] == start_residue
                }
                for step, required_charge in enumerate(word):
                    next_frontier: set[int] = set()
                    for vertex in frontier:
                        for neighbor, edge_id, direction in adjacency[vertex]:
                            edge = edge_by_id[edge_id]
                            directed_charge = (
                                direction * edge.charge
                            ) % row.denominator
                            if directed_charge == required_charge:
                                next_frontier.add(neighbor)
                    if not next_frontier:
                        lift_prefix = step
                        if graph_kind == "normalized":
                            failure_kind, predicate_tuple = _lift_failure_label(
                                str(record["first_failure"])
                                for vertex in frontier
                                for record in output.execute(
                                    """
                                    SELECT first_failure
                                    FROM edit_attempts
                                    WHERE source_vertex_id = ?
                                      AND formal_charge = ?
                                      AND accepted = 0
                                    """,
                                    (vertex, required_charge),
                                )
                                if record["first_failure"] is not None
                            )
                            predicates = list(predicate_tuple)
                        else:
                            predicates = []
                            failure_kind = (
                                "no_rooted_image_edge_with_required_charge"
                            )
                        output.execute(
                            """
                            INSERT INTO lift_failures (
                                graph_kind, row_id, target_residue,
                                start_residue, failure_step,
                                required_charge, frontier_vertices,
                                failure_kind, candidate_failure_predicates
                            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                            """,
                            (
                                graph_kind,
                                row.row_id,
                                target,
                                start_residue,
                                step,
                                required_charge,
                                _encoded(sorted(frontier)),
                                failure_kind,
                                json.dumps(predicates, separators=(",", ":")),
                            ),
                        )
                        break
                    frontier = next_frontier
                if lift_prefix is None:
                    lift_prefix = len(word)
                    failure_kind = "missing_residue_reached_without_vertex"
                    _insert_validation(
                        output,
                        stage="cayley",
                        graph_kind=graph_kind,
                        row_id=row.row_id,
                        check_name="missing_residue_not_legally_lifted",
                        valid=False,
                        detail=f"target={target}",
                    )
        prior = predecessor.get(target)
        output.execute(
            """
            INSERT INTO cayley_residues (
                graph_kind, row_id, residue, is_legal, reachable,
                algebraic_distance, start_residue,
                predecessor_residue, predecessor_charge, charge_word,
                lift_prefix_length, lift_failure_kind
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                graph_kind,
                row.row_id,
                target,
                int(target in legal_residues),
                int(target in distance),
                distance.get(target),
                start_of.get(target),
                prior[0] if prior is not None else None,
                prior[1] if prior is not None else None,
                _encoded(word),
                lift_prefix,
                failure_kind,
            ),
        )


def _row_csv_rows(connection: sqlite3.Connection) -> list[dict[str, object]]:
    result: list[dict[str, object]] = []
    for row in connection.execute("SELECT * FROM rows ORDER BY n, u"):
        row_id = int(row["row_id"])
        normalized_summary = connection.execute(
            """
            SELECT * FROM graph_summaries
            WHERE graph_kind = 'normalized' AND row_id = ?
            """,
            (row_id,),
        ).fetchone()
        rooted_summary = connection.execute(
            """
            SELECT * FROM graph_summaries
            WHERE graph_kind = 'rooted' AND row_id = ?
            """,
            (row_id,),
        ).fetchone()
        normalized_neutral = connection.execute(
            """
            SELECT COUNT(*) AS count,
                   COALESCE(SUM(connected = 0), 0) AS disconnected
            FROM neutral_pairs
            WHERE graph_kind = 'normalized' AND row_id = ?
            """,
            (row_id,),
        ).fetchone()
        rooted_neutral = connection.execute(
            """
            SELECT COUNT(*) AS count,
                   COALESCE(SUM(connected = 0), 0) AS disconnected
            FROM neutral_pairs
            WHERE graph_kind = 'rooted' AND row_id = ?
            """,
            (row_id,),
        ).fetchone()
        attempts = connection.execute(
            """
            SELECT COUNT(*) AS count,
                   COALESCE(SUM(accepted), 0) AS accepted
            FROM edit_attempts WHERE row_id = ?
            """,
            (row_id,),
        ).fetchone()
        if normalized_summary is None or rooted_summary is None:
            continue
        result.append(
            {
                "n": row["n"],
                "u": row["u"],
                "normalized_vertices": normalized_summary["vertex_count"],
                "directed_attempts": attempts["count"],
                "accepted_attempts": attempts["accepted"],
                "rejected_attempts": int(attempts["count"])
                - int(attempts["accepted"]),
                "normalized_edges": normalized_summary["edge_count"],
                "normalized_components": normalized_summary["component_count"],
                "normalized_neutral_pairs": normalized_neutral["count"],
                "normalized_disconnected_neutral_pairs": normalized_neutral[
                    "disconnected"
                ],
                "normalized_residue_count": normalized_summary["residue_count"],
                "normalized_charge_gcd": normalized_summary["charge_gcd"],
                "rooted_vertices": rooted_summary["vertex_count"],
                "rooted_origin_mass": rooted_summary["origin_mass"],
                "rooted_edges": rooted_summary["edge_count"],
                "rooted_self_loops": rooted_summary["self_loop_count"],
                "rooted_parallel_classes": rooted_summary[
                    "parallel_class_count"
                ],
                "rooted_components": rooted_summary["component_count"],
                "rooted_neutral_pairs": rooted_neutral["count"],
                "rooted_disconnected_neutral_pairs": rooted_neutral[
                    "disconnected"
                ],
                "rooted_residue_count": rooted_summary["residue_count"],
                "rooted_charge_gcd": rooted_summary["charge_gcd"],
            }
        )
    return result


def _residue_csv_rows(
    connection: sqlite3.Connection,
) -> list[dict[str, object]]:
    return [
        {
            "graph_kind": row["graph_kind"],
            "n": row["n"],
            "u": row["u"],
            "residue": row["residue"],
            "vertex_count": row["vertex_count"],
            "origin_mass": row["origin_mass"],
            "is_present": row["is_present"],
        }
        for row in connection.execute(
            """
            SELECT rf.*, r.n, r.u
            FROM residue_fibers rf JOIN rows r ON r.row_id = rf.row_id
            ORDER BY rf.graph_kind, r.n, r.u, rf.residue
            """
        )
    ]


def _charge_csv_rows(
    connection: sqlite3.Connection,
) -> list[dict[str, object]]:
    return [
        {
            "graph_kind": row["graph_kind"],
            "n": row["n"],
            "u": row["u"],
            "charge": row["charge"],
            "oriented_edge_count": row["oriented_edge_count"],
            "signed_occurrences": row["signed_occurrences"],
        }
        for row in connection.execute(
            """
            SELECT cs.*, r.n, r.u
            FROM charge_spectra cs JOIN rows r ON r.row_id = cs.row_id
            ORDER BY cs.graph_kind, r.n, r.u, cs.charge
            """
        )
    ]


def _component_csv_rows(
    connection: sqlite3.Connection,
) -> list[dict[str, object]]:
    return [
        {
            "graph_kind": row["graph_kind"],
            "n": row["n"],
            "u": row["u"],
            "component_id": row["component_id"],
            "canonical_vertex_id": row["canonical_vertex_id"],
            "vertex_count": row["vertex_count"],
            "origin_mass": row["origin_mass"],
            "edge_count": row["edge_count"],
            "self_loop_count": row["self_loop_count"],
            "residue_count": row["residue_count"],
        }
        for row in connection.execute(
            """
            SELECT c.*, r.n, r.u
            FROM components c JOIN rows r ON r.row_id = c.row_id
            ORDER BY c.graph_kind, r.n, r.u, c.component_id
            """
        )
    ]


def _neutral_csv_rows(
    connection: sqlite3.Connection,
) -> list[dict[str, object]]:
    return [
        {
            "graph_kind": row["graph_kind"],
            "n": row["n"],
            "u": row["u"],
            "left_vertex_id": row["left_vertex_id"],
            "right_vertex_id": row["right_vertex_id"],
            "residue": row["residue"],
            "connected": row["connected"],
            "left_component_id": row["left_component_id"],
            "right_component_id": row["right_component_id"],
            "distance": row["distance"],
            "path_kind": row["path_kind"],
            "path_edge_ids": row["path_edge_ids"],
            "path_directions": row["path_directions"],
            "charge_valid": row["charge_valid"],
            "endpoint_valid": row["endpoint_valid"],
        }
        for row in connection.execute(
            """
            SELECT np.*, r.n, r.u
            FROM neutral_pairs np JOIN rows r ON r.row_id = np.row_id
            ORDER BY np.graph_kind, r.n, r.u,
                     np.left_vertex_id, np.right_vertex_id
            """
        )
    ]


def _grouped_count_map(
    connection: sqlite3.Connection,
    query: str,
    parameters: Sequence[object],
) -> dict[str, int]:
    """Return a stable string-keyed count map from a two-column query."""
    return {
        str(row["label"]): int(row["count"])
        for row in connection.execute(query, parameters)
    }


def _factual_summary_rows(
    connection: sqlite3.Connection,
) -> list[dict[str, object]]:
    """Return self-contained row facts for metadata and the Markdown summary."""
    result: list[dict[str, object]] = []
    for row in connection.execute("SELECT * FROM rows ORDER BY n, u"):
        row_id = int(row["row_id"])
        normalized_vertices = int(
            connection.execute(
                "SELECT COUNT(*) FROM normalized_vertices WHERE row_id = ?",
                (row_id,),
            ).fetchone()[0]
        )
        rooted_vertices = int(
            connection.execute(
                "SELECT COUNT(*) FROM rooted_vertices WHERE row_id = ?",
                (row_id,),
            ).fetchone()[0]
        )
        attempts = connection.execute(
            """
            SELECT COUNT(*) AS count,
                   COALESCE(SUM(accepted), 0) AS accepted,
                   COALESCE(SUM(target_membership_missing), 0) AS target_missing
            FROM edit_attempts WHERE row_id = ?
            """,
            (row_id,),
        ).fetchone()
        rejection_counts = _grouped_count_map(
            connection,
            """
            SELECT first_failure AS label, COUNT(*) AS count
            FROM edit_attempts
            WHERE row_id = ? AND accepted = 0
            GROUP BY first_failure ORDER BY first_failure
            """,
            (row_id,),
        )
        row_fact: dict[str, object] = {
            "n": int(row["n"]),
            "u": int(row["u"]),
            "denominator": int(row["denominator"]),
            "normalized_vertices": normalized_vertices,
            "rooted_vertices": rooted_vertices,
            "directed_attempts": int(attempts["count"]),
            "accepted_attempts": int(attempts["accepted"]),
            "rejected_attempts": int(attempts["count"]) - int(attempts["accepted"]),
            "target_membership_missing": int(attempts["target_missing"]),
            "rejection_first_failures": rejection_counts,
            "graphs": {},
        }
        graph_facts: dict[str, object] = {}
        for graph_kind in ("normalized", "rooted"):
            graph_summary = connection.execute(
                """
                SELECT * FROM graph_summaries
                WHERE graph_kind = ? AND row_id = ?
                """,
                (graph_kind, row_id),
            ).fetchone()
            if graph_summary is None:
                continue
            neutral = connection.execute(
                """
                SELECT COUNT(*) AS count,
                       COALESCE(SUM(connected), 0) AS connected,
                       COALESCE(SUM(connected = 0), 0) AS disconnected,
                       MIN(CASE WHEN connected = 1 THEN distance END) AS min_distance,
                       MAX(CASE WHEN connected = 1 THEN distance END) AS max_distance
                FROM neutral_pairs
                WHERE graph_kind = ? AND row_id = ?
                """,
                (graph_kind, row_id),
            ).fetchone()
            neutral_kinds = _grouped_count_map(
                connection,
                """
                SELECT path_kind AS label, COUNT(*) AS count
                FROM neutral_pairs
                WHERE graph_kind = ? AND row_id = ?
                GROUP BY path_kind ORDER BY path_kind
                """,
                (graph_kind, row_id),
            )
            cycles = connection.execute(
                """
                SELECT COUNT(*) AS count,
                       COALESCE(SUM(telescoping_valid), 0) AS valid
                FROM fundamental_cycles
                WHERE graph_kind = ? AND row_id = ?
                """,
                (graph_kind, row_id),
            ).fetchone()
            cayley = connection.execute(
                """
                SELECT COALESCE(SUM(is_legal = 0), 0) AS missing,
                       COALESCE(SUM(is_legal = 0 AND reachable = 1), 0)
                           AS reachable_missing,
                       COALESCE(SUM(is_legal = 0 AND reachable = 0), 0)
                           AS unreachable_missing,
                       MAX(
                           CASE WHEN is_legal = 0
                                THEN algebraic_distance END
                       ) AS max_algebraic_distance,
                       MAX(
                           CASE WHEN is_legal = 0
                                THEN lift_prefix_length END
                       ) AS max_lift_prefix
                FROM cayley_residues
                WHERE graph_kind = ? AND row_id = ?
                """,
                (graph_kind, row_id),
            ).fetchone()
            lift_failure_counts = _grouped_count_map(
                connection,
                """
                SELECT COALESCE(lift_failure_kind, 'unclassified') AS label,
                       COUNT(*) AS count
                FROM cayley_residues
                WHERE graph_kind = ? AND row_id = ? AND is_legal = 0
                GROUP BY lift_failure_kind ORDER BY lift_failure_kind
                """,
                (graph_kind, row_id),
            )
            graph_facts[graph_kind] = {
                "vertices": int(graph_summary["vertex_count"]),
                "origin_mass": int(graph_summary["origin_mass"]),
                "edges": int(graph_summary["edge_count"]),
                "self_loops": int(graph_summary["self_loop_count"]),
                "parallel_classes": int(graph_summary["parallel_class_count"]),
                "components": int(graph_summary["component_count"]),
                "residues": int(graph_summary["residue_count"]),
                "zero_fiber_vertices": int(graph_summary["zero_fiber_vertices"]),
                "charge_gcd": int(graph_summary["charge_gcd"]),
                "generated_subgroup_size": int(
                    graph_summary["generated_subgroup_size"]
                ),
                "neutral_pairs": int(neutral["count"]),
                "connected_neutral_pairs": int(neutral["connected"]),
                "disconnected_neutral_pairs": int(neutral["disconnected"]),
                "minimum_neutral_distance": (
                    int(neutral["min_distance"])
                    if neutral["min_distance"] is not None
                    else None
                ),
                "maximum_neutral_distance": (
                    int(neutral["max_distance"])
                    if neutral["max_distance"] is not None
                    else None
                ),
                "neutral_path_kinds": neutral_kinds,
                "fundamental_cycles": int(cycles["count"]),
                "valid_fundamental_cycles": int(cycles["valid"]),
                "missing_cayley_residues": int(cayley["missing"]),
                "reachable_missing_cayley_residues": int(
                    cayley["reachable_missing"]
                ),
                "unreachable_missing_cayley_residues": int(
                    cayley["unreachable_missing"]
                ),
                "maximum_missing_algebraic_distance": (
                    int(cayley["max_algebraic_distance"])
                    if cayley["max_algebraic_distance"] is not None
                    else None
                ),
                "maximum_lift_prefix": (
                    int(cayley["max_lift_prefix"])
                    if cayley["max_lift_prefix"] is not None
                    else None
                ),
                "lift_failure_kinds": lift_failure_counts,
            }
        row_fact["graphs"] = graph_facts
        result.append(row_fact)
    return result


def _compact_counts(values: object) -> str:
    if not isinstance(values, dict) or not values:
        return "none"
    return ", ".join(
        f"{key}={int(value)}"
        for key, value in sorted(values.items())
    )


def _summary_tables(
    metadata: dict[str, object],
) -> tuple[str, str, str]:
    facts = metadata.get("row_facts")
    if not isinstance(facts, list) or not facts:
        return (
            "_Attempt census pending._",
            "_Graph analysis pending._",
            "Graph connectivity and same-residue path classification are pending.",
        )
    attempt_lines = [
        "| row | vertices | directed attempts | accepted attempts / edges | rejected | first-failure counts |",
        "|---|---:|---:|---:|---:|---|",
    ]
    graph_lines = [
        "| row | graph | vertices / origin mass | "
        "edges (loops; parallel classes) | components | residues | "
        "neutral pairs and paths | cycles | charge subgroup | "
        "Cayley/lift boundary |",
        "|---|---|---:|---:|---:|---:|---|---|---|---|",
    ]
    disconnected_total = 0
    completed_graph_rows = 0
    for fact in facts:
        if not isinstance(fact, dict):
            continue
        row_label = f"$({int(fact['n'])},{int(fact['u'])})$"
        graphs = fact.get("graphs")
        normalized = (
            graphs.get("normalized")
            if isinstance(graphs, dict)
            and isinstance(graphs.get("normalized"), dict)
            else {}
        )
        attempt_lines.append(
            "| "
            + " | ".join(
                (
                    row_label,
                    str(int(fact["normalized_vertices"])),
                    str(int(fact["directed_attempts"])),
                    (
                        f"{int(fact['accepted_attempts'])} / "
                        f"{int(normalized.get('edges', 0))}"
                    ),
                    str(int(fact["rejected_attempts"])),
                    _compact_counts(fact.get("rejection_first_failures")),
                )
            )
            + " |"
        )
        if not isinstance(graphs, dict):
            continue
        for graph_kind in ("normalized", "rooted"):
            graph = graphs.get(graph_kind)
            if not isinstance(graph, dict):
                continue
            completed_graph_rows += 1
            neutral_pairs = int(graph["neutral_pairs"])
            disconnected = int(graph["disconnected_neutral_pairs"])
            disconnected_total += disconnected
            if neutral_pairs:
                neutral_text = (
                    f"{neutral_pairs}: {int(graph['connected_neutral_pairs'])} "
                    f"connected, {disconnected} disconnected; "
                    f"distance {graph['minimum_neutral_distance']}"
                    f"--{graph['maximum_neutral_distance']}; "
                    f"{_compact_counts(graph.get('neutral_path_kinds'))}"
                )
            else:
                neutral_text = "0"
            cayley_text = (
                f"missing={int(graph['missing_cayley_residues'])}; "
                f"reachable={int(graph['reachable_missing_cayley_residues'])}; "
                f"outside={int(graph['unreachable_missing_cayley_residues'])}; "
                f"max distance={graph['maximum_missing_algebraic_distance']}; "
                f"max lifted prefix={graph['maximum_lift_prefix']}; "
                f"{_compact_counts(graph.get('lift_failure_kinds'))}"
            )
            graph_lines.append(
                "| "
                + " | ".join(
                    (
                        row_label,
                        graph_kind,
                        f"{int(graph['vertices'])} / {int(graph['origin_mass'])}",
                        (
                            f"{int(graph['edges'])} "
                            f"({int(graph['self_loops'])}; "
                            f"{int(graph['parallel_classes'])})"
                        ),
                        str(int(graph["components"])),
                        (
                            f"{int(graph['residues'])}/"
                            f"{int(fact['denominator'])}; "
                            f"zero fiber={int(graph['zero_fiber_vertices'])}"
                        ),
                        neutral_text,
                        (
                            f"{int(graph['valid_fundamental_cycles'])}/"
                            f"{int(graph['fundamental_cycles'])} telescope"
                        ),
                        (
                            f"gcd={int(graph['charge_gcd'])}; "
                            f"size={int(graph['generated_subgroup_size'])}/"
                            f"{int(fact['denominator'])}"
                        ),
                        cayley_text,
                    )
                )
                + " |"
            )
    if completed_graph_rows == 0:
        connectivity = (
            "Graph connectivity and same-residue path classification are pending."
        )
    elif disconnected_total == 0:
        connectivity = (
            "No disconnected same-residue vertex pair occurs in the completed "
            "bounded normalized or rooted graphs."
        )
    else:
        connectivity = (
            f"The tables contain {disconnected_total} disconnected same-residue "
            "pairs. Those certificates apply only to this bounded language."
        )
    return "\n".join(attempt_lines), "\n".join(graph_lines), connectivity


def _summary(metadata: dict[str, object]) -> str:
    rows = ", ".join(
        f"`({int(row[0])},{int(row[1])})`"
        for row in metadata["rows"]  # type: ignore[index]
    )
    attempt_table, graph_table, connectivity = _summary_tables(metadata)
    return f"""# CTF M4c Cell-Edit Charge Pilot

Date: 2026-07-28
Status: {metadata["status"]}

- rows: {rows}
- normalized vertices: `{metadata["normalized_vertices"]}`
- directed edit attempts: `{metadata["directed_attempts"]}`
- accepted normalized edges: `{metadata["normalized_edges"]}`
- rooted vertices: `{metadata["rooted_vertices"]}`
- rooted multiedges: `{metadata["rooted_edges"]}`
- rooted self-loops: `{metadata["rooted_self_loops"]}`
- rooted parallel classes: `{metadata["rooted_parallel_classes"]}`
- exact validation failures: `{metadata["validation_failures"]}`
- runtime warning crossed: `{metadata.get("runtime_warning", False)}`
- runtime warning threshold: `{metadata["runtime_warning_threshold_seconds"]}` seconds
- output-size warning crossed: `{metadata.get("output_warning", False)}`
- output-size warning threshold: `{metadata["output_warning_threshold_bytes"]}` bytes
- output-byte accounting: `{metadata["output_bytes_scope"]["definition"]}`
- graph database: [`{Path(str(metadata["database_path"])).name}`]({Path(str(metadata["database_path"])).name})
- row aggregates: [`{Path(str(metadata["row_path"])).name}`]({Path(str(metadata["row_path"])).name})
- residue fibers: [`{Path(str(metadata["residue_path"])).name}`]({Path(str(metadata["residue_path"])).name})
- charge spectra: [`{Path(str(metadata["charge_path"])).name}`]({Path(str(metadata["charge_path"])).name})
- components: [`{Path(str(metadata["component_path"])).name}`]({Path(str(metadata["component_path"])).name})
- neutral paths: [`{Path(str(metadata["neutral_path"])).name}`]({Path(str(metadata["neutral_path"])).name})
- failure witnesses: [`{Path(str(metadata["failure_path"])).name}`]({Path(str(metadata["failure_path"])).name})
- metadata: [`{Path(str(metadata["metadata_path"])).name}`]({Path(str(metadata["metadata_path"])).name})
- log: [`{Path(str(metadata["log_path"])).name}`]({Path(str(metadata["log_path"])).name})
- launcher: [`{Path(str(metadata["launcher_path"])).name}`]({Path(str(metadata["launcher_path"])).name})
- executable command: `{metadata["command"]}`
- detached session: `{metadata["session_name"]}`
- detached launch: `{metadata["screen_launch_command"]}`
- status check: `{metadata["screen_status_command"]}`
- log tail: `{metadata["log_tail_command"]}`

## Directed attempt census

{attempt_table}

`accepted attempts / edges` distinguishes the two directed realizations of
each undirected normalized edge. Rejection counts use the classifier's fixed
first-failure order. A mathematically valid target missing from U4 is a hard
validation failure, not an ordinary rejection.

## Graph, charge, and lift facts

{graph_table}

The normalized graph is the exact induced unit-edit graph on the frozen U4
height box.  The rooted graph is its M4a multigraph image; self-loops and
parallel edges are retained and are not reinterpreted as rooted cell
adjacencies. {connectivity}

The Cayley columns measure one deterministic shortest ambient charge word
from the legal residue image. A unique rejected-edit predicate is reported
directly; competing predicates are labelled `multiple_candidate_failures`,
with the full set retained in `lift_failures.candidate_failure_predicates`.
`outside` counts residues outside every generated coset meeting the legal
image. These are finite-language lift classifications, not global
impossibility claims.

This artifact does not materialize M1 scale cycles, define a motif dictionary,
or assert a finite grammar.
"""


def run_probe(  # noqa: C901, PLR0915
    *,
    input_m1_database_path: Path,
    input_m1_metadata_path: Path,
    input_m4a_database_path: Path,
    input_m4a_metadata_path: Path,
    rows: tuple[tuple[int, int], ...],
    output_prefix: Path,
    checkpoint_every: int,
    progress_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
) -> dict[str, object]:
    """Run the bounded M4c pilot and return its metadata."""
    if checkpoint_every < 1 or progress_seconds <= 0:
        raise ValueError("checkpoint and progress intervals must be positive")
    m1_metadata, m4a_metadata = _validate_metadata(
        m1_database_path=input_m1_database_path,
        m1_metadata_path=input_m1_metadata_path,
        m4a_database_path=input_m4a_database_path,
        m4a_metadata_path=input_m4a_metadata_path,
        rows=rows,
    )
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    database_path = output_prefix.with_name(output_prefix.name + "_graphs.sqlite")
    row_path = output_prefix.with_name(output_prefix.name + "_rows.csv")
    residue_path = output_prefix.with_name(output_prefix.name + "_residues.csv")
    charge_path = output_prefix.with_name(output_prefix.name + "_charges.csv")
    component_path = output_prefix.with_name(output_prefix.name + "_components.csv")
    neutral_path = output_prefix.with_name(output_prefix.name + "_neutral_paths.csv")
    failure_path = output_prefix.with_name(output_prefix.name + "_failures.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    launcher_path = output_prefix.with_name("run_" + output_prefix.name + ".zsh")
    screen_launch_command = shlex.join(
        ("screen", "-dmS", session_name, "/bin/zsh", str(launcher_path))
    )
    screen_status_command = shlex.join(("screen", "-ls", session_name))
    log_tail_command = shlex.join(("tail", "-n", "40", str(log_path)))
    artifacts = (
        database_path,
        database_path.with_name(database_path.name + "-wal"),
        database_path.with_name(database_path.name + "-shm"),
        row_path,
        residue_path,
        charge_path,
        component_path,
        neutral_path,
        failure_path,
        metadata_path,
        summary_path,
    )
    for path in artifacts:
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")

    started = time.time()
    metadata: dict[str, object] = {
        "status": "running / partial",
        "schema_version": SCHEMA_VERSION,
        "rows": [list(row) for row in rows],
        "input_m1_database_path": str(input_m1_database_path),
        "input_m1_database_sha256": _sha256(input_m1_database_path),
        "input_m1_metadata_path": str(input_m1_metadata_path),
        "input_m1_metadata_sha256": _sha256(input_m1_metadata_path),
        "input_m1_schema": m1_metadata.get("profile_certificate_schema"),
        "input_m4a_database_path": str(input_m4a_database_path),
        "input_m4a_database_sha256": _sha256(input_m4a_database_path),
        "input_m4a_metadata_path": str(input_m4a_metadata_path),
        "input_m4a_metadata_sha256": _sha256(input_m4a_metadata_path),
        "input_m4a_schema": m4a_metadata.get("schema_version"),
        "checkpoint_every": checkpoint_every,
        "progress_seconds": progress_seconds,
        "runtime_warning_threshold_seconds": RUNTIME_WARNING_SECONDS,
        "output_warning_threshold_bytes": OUTPUT_WARNING_BYTES,
        "output_bytes_scope": {
            "definition": OUTPUT_BYTES_DEFINITION,
            "included_paths": [
                str(database_path),
                str(row_path),
                str(residue_path),
                str(charge_path),
                str(component_path),
                str(neutral_path),
                str(failure_path),
            ],
            "excluded": [
                "metadata",
                "summary",
                "log",
                "sqlite_wal",
                "sqlite_shm",
            ],
        },
        "normalized_vertices": 0,
        "directed_attempts": 0,
        "normalized_edges": 0,
        "rooted_vertices": 0,
        "rooted_edges": 0,
        "rooted_self_loops": 0,
        "rooted_parallel_classes": 0,
        "validation_failures": 0,
        "row_facts": [],
        "database_path": str(database_path),
        "row_path": str(row_path),
        "residue_path": str(residue_path),
        "charge_path": str(charge_path),
        "component_path": str(component_path),
        "neutral_path": str(neutral_path),
        "failure_path": str(failure_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "log_path": str(log_path),
        "launcher_path": str(launcher_path),
        "session_name": session_name,
        "command": command,
        "screen_launch_command": screen_launch_command,
        "screen_status_command": screen_status_command,
        "log_tail_command": log_tail_command,
        "started_unix": started,
    }
    m1, m4a = _input_connections(
        input_m1_database_path,
        input_m4a_database_path,
    )
    output = sqlite3.connect(database_path)
    output.row_factory = sqlite3.Row
    output.execute("PRAGMA journal_mode=WAL")
    output.execute("PRAGMA synchronous=FULL")
    _initialize_database(output)
    output.commit()
    last_progress = started

    def progress(stage: str, *, force: bool = False) -> None:
        nonlocal last_progress
        now = time.time()
        if force or now - last_progress >= progress_seconds:
            attempts = output.execute(
                "SELECT COUNT(*) FROM edit_attempts"
            ).fetchone()[0]
            edges = output.execute(
                "SELECT COUNT(*) FROM normalized_edges"
            ).fetchone()[0]
            print(
                f"[heartbeat] stage={stage} attempts={attempts} "
                f"normalized_edges={edges} elapsed={now - started:.2f}s",
                flush=True,
            )
            last_progress = now

    def refresh_metadata() -> None:
        metadata["elapsed_seconds"] = time.time() - started
        metadata["normalized_vertices"] = int(
            output.execute("SELECT COUNT(*) FROM normalized_vertices").fetchone()[0]
        )
        metadata["directed_attempts"] = int(
            output.execute("SELECT COUNT(*) FROM edit_attempts").fetchone()[0]
        )
        metadata["normalized_edges"] = int(
            output.execute("SELECT COUNT(*) FROM normalized_edges").fetchone()[0]
        )
        metadata["rooted_vertices"] = int(
            output.execute("SELECT COUNT(*) FROM rooted_vertices").fetchone()[0]
        )
        metadata["rooted_edges"] = int(
            output.execute("SELECT COUNT(*) FROM rooted_edges").fetchone()[0]
        )
        metadata["rooted_self_loops"] = int(
            output.execute(
                "SELECT COUNT(*) FROM rooted_edges WHERE self_loop = 1"
            ).fetchone()[0]
        )
        metadata["rooted_parallel_classes"] = int(
            output.execute(
                """
                SELECT COUNT(*) FROM (
                    SELECT parallel_key FROM rooted_edges
                    GROUP BY parallel_key HAVING COUNT(*) > 1
                )
                """
            ).fetchone()[0]
        )
        metadata["validation_failures"] = int(
            output.execute(
                "SELECT COUNT(*) FROM validation_checks WHERE valid != 1"
            ).fetchone()[0]
        )
        metadata["row_facts"] = _factual_summary_rows(output)

    def checkpoint() -> None:
        output.commit()
        refresh_metadata()
        _write_json_atomic(metadata_path, metadata)
        _write_csv_atomic(row_path, ROW_FIELDS, _row_csv_rows(output))
        _write_csv_atomic(
            residue_path,
            RESIDUE_FIELDS,
            _residue_csv_rows(output),
        )
        _write_csv_atomic(
            charge_path,
            CHARGE_FIELDS,
            _charge_csv_rows(output),
        )
        _write_csv_atomic(
            component_path,
            COMPONENT_FIELDS,
            _component_csv_rows(output),
        )
        _write_csv_atomic(
            neutral_path,
            NEUTRAL_FIELDS,
            _neutral_csv_rows(output),
        )
        summary_path.write_text(_summary(metadata), encoding="utf-8")

    try:
        with failure_path.open("w", encoding="utf-8"):
            row_data, vertices, roots = _load_inputs(
                m1=m1,
                m4a=m4a,
                output=output,
                rows=rows,
            )
            output.commit()
            checkpoint()
            normalized_edges = _enumerate_normalized_graph(
                output=output,
                rows=row_data,
                vertices=vertices,
                checkpoint_every=checkpoint_every,
                on_checkpoint=checkpoint,
                progress=progress,
            )
            rooted_edges = _build_rooted_graph(
                output=output,
                rows=row_data,
                vertices=vertices,
                roots=roots,
                normalized_edges=normalized_edges,
            )
            for row_id, row in sorted(row_data.items()):
                normalized_vertex_ids = sorted(
                    vertex.vertex_id
                    for vertex in vertices.values()
                    if vertex.row_id == row_id
                )
                normalized_row_edges = [
                    edge for edge in normalized_edges if edge.row_id == row_id
                ]
                _graph_analysis(
                    output=output,
                    graph_kind="normalized",
                    row=row,
                    vertex_ids=normalized_vertex_ids,
                    origin_mass={vertex_id: 1 for vertex_id in normalized_vertex_ids},
                    residues={
                        vertex_id: vertices[vertex_id].residue
                        for vertex_id in normalized_vertex_ids
                    },
                    sources={
                        vertex_id: vertices[vertex_id].source
                        for vertex_id in normalized_vertex_ids
                    },
                    responses={
                        vertex_id: vertices[vertex_id].response
                        for vertex_id in normalized_vertex_ids
                    },
                    edges=normalized_row_edges,
                )
                rooted_vertex_ids = sorted(
                    root.root_id
                    for root in roots.values()
                    if root.row_id == row_id
                )
                rooted_row_edges = [
                    edge for edge in rooted_edges if edge.row_id == row_id
                ]
                _graph_analysis(
                    output=output,
                    graph_kind="rooted",
                    row=row,
                    vertex_ids=rooted_vertex_ids,
                    origin_mass={
                        root_id: roots[root_id].origin_count
                        for root_id in rooted_vertex_ids
                    },
                    residues={
                        root_id: roots[root_id].residue
                        for root_id in rooted_vertex_ids
                    },
                    sources={
                        root_id: roots[root_id].source
                        for root_id in rooted_vertex_ids
                    },
                    responses={
                        root_id: roots[root_id].response
                        for root_id in rooted_vertex_ids
                    },
                    edges=rooted_row_edges,
                )
                progress(f"graph-row-{row.n}-{row.u}", force=True)
            _final_cardinality_checks(output=output, rows=row_data)
            _require_no_failed_validations(output)
            output.commit()
            refresh_metadata()
            metadata["status"] = "complete"
            metadata["elapsed_seconds"] = time.time() - started
            checkpoint_result = output.execute(
                "PRAGMA wal_checkpoint(TRUNCATE)"
            ).fetchone()
            metadata["sqlite_wal_checkpoint"] = {
                "busy": int(checkpoint_result[0]),
                "log_frames": int(checkpoint_result[1]),
                "checkpointed_frames": int(checkpoint_result[2]),
            }
            checkpoint()
            own_artifacts = (
                database_path,
                row_path,
                residue_path,
                charge_path,
                component_path,
                neutral_path,
                failure_path,
            )
            output_bytes = sum(
                path.stat().st_size for path in own_artifacts if path.exists()
            )
            metadata["output_bytes"] = output_bytes
            metadata["runtime_warning"] = (
                float(metadata["elapsed_seconds"]) > RUNTIME_WARNING_SECONDS
            )
            metadata["output_warning"] = output_bytes > OUTPUT_WARNING_BYTES
            _write_json_atomic(metadata_path, metadata)
            summary_path.write_text(_summary(metadata), encoding="utf-8")
            progress("complete", force=True)
    except Exception as error:
        metadata["status"] = "failed / partial"
        metadata["failure"] = f"{type(error).__name__}: {error}"
        metadata["elapsed_seconds"] = time.time() - started
        try:
            with failure_path.open("a", encoding="utf-8") as failure_handle:
                failure_handle.write(
                    json.dumps(
                        {
                            "kind": "fatal",
                            "error_type": type(error).__name__,
                            "detail": str(error),
                        },
                        separators=(",", ":"),
                    )
                    + "\n"
                )
                failure_handle.flush()
            checkpoint()
        finally:
            m1.close()
            m4a.close()
            output.close()
        raise
    m1.close()
    m4a.close()
    output.close()
    return metadata


def build_parser() -> argparse.ArgumentParser:
    """Return the command-line parser."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-m1-database", type=Path, required=True)
    parser.add_argument("--input-m1-metadata", type=Path, required=True)
    parser.add_argument("--input-m4a-database", type=Path, required=True)
    parser.add_argument("--input-m4a-metadata", type=Path, required=True)
    parser.add_argument(
        "--rows",
        type=parse_rows,
        default=DEFAULT_ROWS,
        help="comma-separated subset of the frozen rows 5:3,7:4,8:5",
    )
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=25)
    parser.add_argument("--progress-seconds", type=float, default=3.0)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the command-line probe."""
    parser = build_parser()
    args = parser.parse_args(argv)
    tool_argv = sys.argv if argv is None else (str(Path(__file__)), *argv)
    command = shlex.join(("uv", "run", "python", *tool_argv))
    metadata = run_probe(
        input_m1_database_path=args.input_m1_database,
        input_m1_metadata_path=args.input_m1_metadata,
        input_m4a_database_path=args.input_m4a_database,
        input_m4a_metadata_path=args.input_m4a_metadata,
        rows=args.rows,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        progress_seconds=args.progress_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=command,
    )
    return int(metadata["status"] != "complete")


if __name__ == "__main__":
    raise SystemExit(main())
