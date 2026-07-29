#!/usr/bin/env python3
"""Build the bounded CTF M4d first-return common-refinement atlas.

The probe consumes completed M4b and M4c databases without depending on
their output prefixes.  It preserves cap-deletion, normalized-cell, and
rooted-cell transition namespaces; rejected normalized cell attempts remain
typed rejected records.  Positive-height endpoint return systems are
recomputed independently, and every accepted positive-to-positive transition
is compared on the weighted common refinement of its two native partitions.

The atlas is exact and finite.  It does not extract or propose motifs.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import os
import shlex
import signal
import sqlite3
import sys
import time
from collections import defaultdict
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_ctf_cap_towers import parse_rows  # noqa: E402
from tools.probe_ctf_cell_edit_charge import (  # noqa: E402
    classify_edit,
    profile_source,
)
from tools.probe_ctf_digit_excursions import (  # noqa: E402
    interval_phases,
    top_entrances,
)
from tools.probe_ctf_global_scale_wall import response_numerators  # noqa: E402
from tools.probe_ctf_scale_orbits import (  # noqa: E402
    apply_bridge,
    class_order,
)

Vector = tuple[int, ...]
Rows = tuple[tuple[int, int], ...]

SCHEMA_VERSION = "ctf-m4d-first-return-refinement-v1"
M4B_SCHEMA = "ctf-m4b-fixed-index-cap-deletion-v1"
M4C_SCHEMA = "ctf-m4c-cell-edit-charge-v2"
DEFAULT_ROWS: Rows = ((5, 3), (7, 4), (8, 5))
ALLOWED_ROWS = frozenset(DEFAULT_ROWS)

CAP_NAMESPACE = "m4b_cap_deletion"
NORMALIZED_NAMESPACE = "m4c_normalized_cell"
ROOTED_NAMESPACE = "m4c_rooted_cell"
NAMESPACES = (CAP_NAMESPACE, NORMALIZED_NAMESPACE, ROOTED_NAMESPACE)

RUNTIME_WARNING_SECONDS = 120.0
OUTPUT_WARNING_BYTES = 50 * 1024 * 1024
OUTPUT_BYTES_DEFINITION = (
    "sum of the final refinement database, transition stream, failure "
    "stream, and row-table byte sizes; excludes metadata, summary, log, "
    "launcher, and transient SQLite WAL/SHM files"
)

ROW_FIELDS = (
    "n",
    "u",
    "cap_endpoints",
    "normalized_endpoints",
    "rooted_endpoints",
    "native_return_arcs",
    "cap_transitions",
    "normalized_transitions",
    "rooted_transitions",
    "rejected_cell_attempts",
    "applicable_refinements",
    "not_applicable_transitions",
    "refinement_intervals",
    "validation_failures",
)


class ProbeInvariantError(ArithmeticError):
    """Raised after an exact M4d invariant has failed."""


class ProbeSignalInterruption(InterruptedError):
    """Raised at a durable operation boundary after a termination signal."""

    def __init__(self, signum: int) -> None:
        self.signum = signum
        self.signal_name = signal.Signals(signum).name
        super().__init__(f"received {self.signal_name}")


@dataclass(frozen=True)
class RowSpec:
    """One aligned fixed indexed row from M4b and M4c."""

    row_id: int
    n: int
    u: int
    denominator: int
    increments: Vector
    weights: Vector
    m4b_row_id: int
    m4c_row_id: int

    @property
    def key(self) -> tuple[int, int]:
        return self.n, self.u


@dataclass
class Endpoint:
    """One independently reconstructed endpoint in one input namespace."""

    endpoint_id: int
    namespace: str
    input_vertex_id: int
    row: RowSpec
    levels: Vector
    height: int
    source: Vector
    response: Vector
    character: int
    residue: int
    integral_response: bool
    return_scope: str
    top_indicator: Vector | None
    peeled_source: Vector | None
    peeled_response: Vector | None
    boundaries: Vector
    arcs: list[dict[str, object]]
    integral_scope: str


def _encoded(values: Sequence[int]) -> str:
    return json.dumps(tuple(int(value) for value in values), separators=(",", ":"))


def _json(value: object) -> str:
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def _decode_vector(value: object, *, field: str) -> Vector:
    if not isinstance(value, str):
        raise ValueError(f"{field} must be encoded JSON")
    decoded = json.loads(value)
    if (
        not isinstance(decoded, list)
        or any(isinstance(item, bool) or not isinstance(item, int) for item in decoded)
    ):
        raise ValueError(f"{field} must be a JSON integer vector")
    return tuple(decoded)


def _decode_optional_vector(
    value: object,
    *,
    field: str,
) -> Vector | None:
    if value is None:
        return None
    return _decode_vector(value, field=field)


def _decode_nested_vectors(value: object, *, field: str) -> tuple[Vector, ...]:
    if not isinstance(value, str):
        raise ValueError(f"{field} must be encoded JSON")
    decoded = json.loads(value)
    if not isinstance(decoded, list):
        raise ValueError(f"{field} must be a JSON vector list")
    result: list[Vector] = []
    for item in decoded:
        if (
            not isinstance(item, list)
            or any(
                isinstance(element, bool) or not isinstance(element, int)
                for element in item
            )
        ):
            raise ValueError(f"{field} must contain JSON integer vectors")
        result.append(tuple(item))
    return tuple(result)


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    temporary.replace(path)


def _write_text_atomic(path: Path, text: str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(text, encoding="utf-8")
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


def _flush_stream(handle) -> None:
    handle.flush()
    os.fsync(handle.fileno())


def _append_jsonl_record(handle, record: dict[str, object]) -> None:
    handle.write(_json(record) + "\n")
    _flush_stream(handle)


def _append_transition_record(handle, record: dict[str, object]) -> None:
    _append_jsonl_record(handle, record)


def _append_failure_record(handle, record: dict[str, object]) -> None:
    _append_jsonl_record(handle, record)


def _after_transition_commit() -> None:
    """Expose the committed operation boundary for signal regression tests."""


def _truncate_stream(handle, offset: int) -> None:
    handle.seek(offset)
    handle.truncate()
    _flush_stream(handle)


def _jsonl_record_count(path: Path) -> int:
    count = 0
    with path.open("rb") as handle:
        for line in handle:
            if not line.endswith(b"\n") or not line.strip():
                raise ProbeInvariantError(
                    f"JSONL stream {path} has an incomplete record"
                )
            try:
                payload = json.loads(line)
            except json.JSONDecodeError as error:
                raise ProbeInvariantError(
                    f"JSONL stream {path} has invalid JSON"
                ) from error
            if not isinstance(payload, dict):
                raise ProbeInvariantError(
                    f"JSONL stream {path} has a non-object record"
                )
            count += 1
    return count


def interval_coefficients(
    phases: Sequence[int],
    increments: Sequence[int],
    source: Sequence[int],
) -> tuple[int, int, int]:
    """Return ``(A_I,B_I,Theta_I(source))`` for one nonempty interval."""
    if (
        not phases
        or len(increments) != len(source)
        or any(phase < 0 or phase >= len(increments) for phase in phases)
    ):
        raise ValueError("invalid interval contraction data")
    dyadic = 1
    ternary = 1
    theta = 0
    for phase in phases:
        theta = 3 * theta + dyadic * int(source[phase])
        dyadic *= 1 << (int(increments[phase]) + 1)
        ternary *= 3
    return dyadic, ternary, theta


def _top_partition(levels: Vector) -> tuple[Vector | None, Vector, tuple[Vector, ...]]:
    if max(levels) == 0:
        return None, (), ()
    height = max(levels)
    indicator = tuple(int(level == height) for level in levels)
    boundaries = top_entrances((*levels, levels[0]))
    if not boundaries:
        raise ProbeInvariantError("positive-height endpoint has no top entrance")
    intervals = tuple(
        interval_phases(
            start=start,
            stop=boundaries[(index + 1) % len(boundaries)],
            period=len(levels),
        )
        for index, start in enumerate(boundaries)
    )
    return indicator, boundaries, intervals


def _mechanical_gaps(levels: Vector, increments: Vector) -> Vector:
    return tuple(
        increments[phase] + levels[phase] - levels[(phase + 1) % len(levels)]
        for phase in range(len(levels))
    )


def analyze_endpoint(  # noqa: C901
    row: RowSpec,
    levels: Sequence[int],
) -> dict[str, object]:
    """Independently reconstruct one endpoint and its native return arcs."""
    level_vector = tuple(int(value) for value in levels)
    if (
        len(level_vector) != row.u
        or min(level_vector) != 0
        or any(value < 0 for value in level_vector)
    ):
        raise ValueError("endpoint is not a normalized nonnegative row profile")
    gaps = _mechanical_gaps(level_vector, row.increments)
    if min(gaps) < 0:
        raise ValueError("endpoint is not mechanically legal on the indexed row")
    height = max(level_vector)
    source = profile_source(level_vector)
    response = response_numerators(row.increments, source)
    if apply_bridge(row.increments, response) != tuple(
        row.denominator * value for value in source
    ):
        raise ProbeInvariantError("endpoint response failed exact bridge reconstruction")
    character = sum(
        weight * value
        for weight, value in zip(row.weights, source, strict=True)
    )
    residue = character % row.denominator
    if response[0] != character:
        raise ProbeInvariantError("endpoint character is not its phase-zero numerator")
    integral_response = all(
        value % row.denominator == 0 for value in response
    )
    if integral_response != (residue == 0):
        raise ProbeInvariantError("endpoint residue and response integrality disagree")

    top_indicator, boundaries, native_intervals = _top_partition(level_vector)
    if height == 0:
        return {
            "levels": level_vector,
            "height": height,
            "source": source,
            "gaps": gaps,
            "response_numerators": response,
            "character": character,
            "residue": residue,
            "integral_response": integral_response,
            "return_scope": "N/A_height_zero_endpoint",
            "top_indicator": None,
            "top_support": (),
            "boundaries": (),
            "native_intervals": (),
            "peeled_source": None,
            "peeled_response_numerators": None,
            "peel_sign_valid": None,
            "arcs": [],
            "divided_product_numerator": None,
            "divided_product_denominator": None,
            "divided_closure_valid": None,
            "integral_scope": "N/A_height_zero_endpoint",
            "integral_peeled_state": None,
            "integral_peeled_nonnegative": None,
            "proper_crt_status": "N/A_height_zero_endpoint",
        }

    if top_indicator is None:
        raise ProbeInvariantError("positive endpoint lacks a top indicator")
    top_image = apply_bridge(row.increments, top_indicator)
    peel_twice = tuple(
        value - image
        for value, image in zip(source, top_image, strict=True)
    )
    if any(value % 2 for value in peel_twice):
        raise ProbeInvariantError("top peel source lost exact division by two")
    peeled_source = tuple(value // 2 for value in peel_twice)
    peeled_response = response_numerators(row.increments, peeled_source)
    expected_twice_peeled_response = tuple(
        numerator - row.denominator * bit
        for numerator, bit in zip(response, top_indicator, strict=True)
    )
    if tuple(2 * value for value in peeled_response) != (
        expected_twice_peeled_response
    ):
        raise ProbeInvariantError("top-indicator response correction failed")
    boundary_set = set(boundaries)
    peel_sign_valid = all(
        (peeled_source[phase] == -1)
        if phase in boundary_set
        else (peeled_source[phase] >= 0)
        for phase in range(row.u)
    )
    if not peel_sign_valid:
        raise ProbeInvariantError("top peel sign localization failed")

    if integral_response:
        integral_scope = "applicable_integral_response"
        if any(value % row.denominator for value in peeled_response):
            raise ProbeInvariantError("integral endpoint has nonintegral peeled state")
        integral_peeled_state: Vector | None = tuple(
            value // row.denominator for value in peeled_response
        )
        integral_peeled_nonnegative: bool | None = all(
            value >= 0 for value in integral_peeled_state
        )
        if not integral_peeled_nonnegative:
            raise ProbeInvariantError("integral peeled state is not nonnegative")
        proper_crt_status = "not_evaluated_without_a_proper_window_gate"
    else:
        integral_scope = "N/A_nonintegral_response"
        integral_peeled_state = None
        integral_peeled_nonnegative = None
        proper_crt_status = "N/A_nonintegral_response"

    arcs: list[dict[str, object]] = []
    factor_numerators: list[int] = []
    factor_denominators: list[int] = []
    for arc_index, phases in enumerate(native_intervals):
        start = phases[0]
        stop = boundaries[(arc_index + 1) % len(boundaries)]
        dyadic, ternary, dense_theta = interval_coefficients(
            phases,
            row.increments,
            source,
        )
        _, _, peeled_theta = interval_coefficients(
            phases,
            row.increments,
            peeled_source,
        )
        dense_lhs = dyadic * response[stop] - ternary * response[start]
        peeled_lhs = (
            dyadic * peeled_response[stop]
            - ternary * peeled_response[start]
        )
        dense_valid = dense_lhs == row.denominator * dense_theta
        peeled_valid = peeled_lhs == row.denominator * peeled_theta
        positivity_valid = (
            peeled_response[start] > 0
            and peeled_response[stop] > 0
            and peeled_theta > 0
        )
        lower_bound_valid = 9 * peeled_theta >= ternary
        if not (
            dense_valid
            and peeled_valid
            and positivity_valid
            and lower_bound_valid
        ):
            raise ProbeInvariantError("native first-return arc failed exact checks")
        factor_numerator = (
            ternary * peeled_response[start]
            + row.denominator * peeled_theta
        )
        factor_denominator = ternary * peeled_response[start]
        factor_numerators.append(factor_numerator)
        factor_denominators.append(factor_denominator)
        if integral_scope == "applicable_integral_response":
            if integral_peeled_state is None:
                raise ProbeInvariantError("applicable integral state is absent")
            start_state: int | None = integral_peeled_state[start]
            stop_state: int | None = integral_peeled_state[stop]
            adjacent_left_valid: bool | None = (
                (ternary * start_state + peeled_theta) % dyadic == 0
            )
            adjacent_right_valid: bool | None = (
                (dyadic * stop_state - peeled_theta) % ternary == 0
            )
            if not adjacent_left_valid or not adjacent_right_valid:
                raise ProbeInvariantError(
                    "integral adjacent congruence failed"
                )
            adjacent_scope = "applicable_integral_response"
        else:
            start_state = None
            stop_state = None
            adjacent_left_valid = None
            adjacent_right_valid = None
            adjacent_scope = "N/A_nonintegral_response"
        arcs.append(
            {
                "arc_index": arc_index,
                "start": start,
                "stop": stop,
                "phases": phases,
                "length": len(phases),
                "dyadic": dyadic,
                "ternary": ternary,
                "dense_theta": dense_theta,
                "dense_start_numerator": response[start],
                "dense_stop_numerator": response[stop],
                "dense_contraction_lhs": dense_lhs,
                "dense_contraction_valid": dense_valid,
                "peeled_theta": peeled_theta,
                "peeled_start_numerator": peeled_response[start],
                "peeled_stop_numerator": peeled_response[stop],
                "peeled_contraction_lhs": peeled_lhs,
                "peeled_contraction_valid": peeled_valid,
                "positive_rational_endpoints": positivity_valid,
                "one_ninth_lower_bound_valid": lower_bound_valid,
                "integral_adjacent_congruence_scope": adjacent_scope,
                "integral_adjacent_start_state": start_state,
                "integral_adjacent_stop_state": stop_state,
                "adjacent_congruence_left_valid": adjacent_left_valid,
                "adjacent_congruence_right_valid": adjacent_right_valid,
                "factor_numerator": factor_numerator,
                "factor_denominator": factor_denominator,
                "all_valid": True,
            }
        )
    product_numerator = math.prod(factor_numerators)
    product_denominator = math.prod(factor_denominators)
    divided_closure_valid = (
        product_numerator * 3**row.u
        == product_denominator * (1 << row.n)
    )
    if not divided_closure_valid:
        raise ProbeInvariantError("rational divided closure failed")
    return {
        "levels": level_vector,
        "height": height,
        "source": source,
        "gaps": gaps,
        "response_numerators": response,
        "character": character,
        "residue": residue,
        "integral_response": integral_response,
        "return_scope": "applicable_positive_height",
        "top_indicator": top_indicator,
        "top_support": tuple(
            phase for phase, bit in enumerate(top_indicator) if bit
        ),
        "boundaries": boundaries,
        "native_intervals": native_intervals,
        "peeled_source": peeled_source,
        "peeled_response_numerators": peeled_response,
        "peel_sign_valid": peel_sign_valid,
        "arcs": arcs,
        "divided_product_numerator": product_numerator,
        "divided_product_denominator": product_denominator,
        "divided_closure_valid": divided_closure_valid,
        "integral_scope": integral_scope,
        "integral_peeled_state": integral_peeled_state,
        "integral_peeled_nonnegative": integral_peeled_nonnegative,
        "proper_crt_status": proper_crt_status,
    }


def _validate_rows(rows: Rows) -> None:
    if not rows or len(set(rows)) != len(rows):
        raise ValueError("rows must be a nonempty unique sequence")
    if set(rows) - ALLOWED_ROWS:
        raise ValueError("M4d is frozen to rows 5:3, 7:4, and 8:5")


def _required_metadata_path(
    metadata: dict[str, object],
    field: str,
    *,
    label: str,
) -> Path:
    value = metadata.get(field)
    if not isinstance(value, str) or not value:
        raise ValueError(f"{label} metadata lacks path field {field!r}")
    return Path(value).resolve()


def _bind_database_metadata_pair(
    *,
    database_path: Path,
    metadata_path: Path,
    metadata: dict[str, object],
    label: str,
) -> None:
    supplied_database = database_path.resolve()
    recorded_database = _required_metadata_path(
        metadata,
        "database_path",
        label=label,
    )
    if supplied_database != recorded_database:
        recorded_digest = next(
            (
                metadata[field]
                for field in (
                    "database_sha256",
                    "output_database_sha256",
                )
                if isinstance(metadata.get(field), str)
            ),
            None,
        )
        if (
            not isinstance(recorded_digest, str)
            or _sha256(supplied_database) != recorded_digest
        ):
            raise ValueError(
                f"{label} database path does not match its metadata"
            )
    recorded_metadata = _required_metadata_path(
        metadata,
        "metadata_path",
        label=label,
    )
    if metadata_path.resolve() != recorded_metadata:
        raise ValueError(
            f"{label} metadata path does not match its self-provenance"
        )


def _load_metadata(
    *,
    database_path: Path,
    metadata_path: Path,
    schema: str,
    label: str,
    rows: Rows,
) -> dict[str, object]:
    for path in (database_path, metadata_path):
        if not path.exists():
            raise FileNotFoundError(path)
    metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    if metadata.get("status") != "complete":
        raise ValueError(f"M4d requires completed {label} metadata")
    if metadata.get("schema_version") != schema:
        raise ValueError(f"M4d received an unsupported {label} schema")
    _bind_database_metadata_pair(
        database_path=database_path,
        metadata_path=metadata_path,
        metadata=metadata,
        label=label,
    )
    if int(metadata.get("validation_failures", -1)) != 0:
        raise ValueError(f"M4d refuses {label} input with validation failures")
    selected = set(rows)
    available = {
        tuple(int(value) for value in row)
        for row in metadata.get("rows", [])
    }
    if not selected <= available:
        raise ValueError(f"requested rows are absent from {label} metadata")
    return metadata


def _validate_metadata_provenance(
    m4b_metadata: dict[str, object],
    m4c_metadata: dict[str, object],
) -> None:
    if (
        m4b_metadata.get("indexing_mode")
        != "fixed_index_no_rotation_or_reroot"
        or m4b_metadata.get("orbit_annotation_mode")
        != "geometry_only_with_m1_profile_references"
    ):
        raise ValueError("M4b metadata has an unsupported indexing contract")
    shared_fields = (
        (
            "input_database",
            "input_m1_database_path",
            "input_database_sha256",
            "input_m1_database_sha256",
        ),
        (
            "input_metadata",
            "input_m1_metadata_path",
            "input_metadata_sha256",
            "input_m1_metadata_sha256",
        ),
    )
    for m4b_path_field, m4c_path_field, m4b_hash_field, m4c_hash_field in (
        shared_fields
    ):
        m4b_path = _required_metadata_path(
            m4b_metadata,
            m4b_path_field,
            label="M4b",
        )
        m4c_path = _required_metadata_path(
            m4c_metadata,
            m4c_path_field,
            label="M4c",
        )
        m4b_digest = m4b_metadata.get(m4b_hash_field)
        m4c_digest = m4c_metadata.get(m4c_hash_field)
        if (
            m4b_path != m4c_path
            or not isinstance(m4b_digest, str)
            or m4b_digest != m4c_digest
        ):
            raise ValueError(
                "M4b and M4c do not share the same persisted M1 provenance"
            )
    if (
        m4b_metadata.get("input_m1_schema")
        != m4c_metadata.get("input_m1_schema")
    ):
        raise ValueError("M4b and M4c M1 schema provenance disagrees")


def _required_schema(
    connection: sqlite3.Connection,
    required: dict[str, set[str]],
    *,
    label: str,
) -> None:
    tables = {
        str(record[0])
        for record in connection.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table'"
        )
    }
    for table, columns in required.items():
        if table not in tables:
            raise ValueError(f"{label} database is missing table {table!r}")
        actual = {
            str(record[1])
            for record in connection.execute(f"PRAGMA table_info({table})")
        }
        missing = columns - actual
        if missing:
            raise ValueError(
                f"{label} table {table!r} is missing columns {sorted(missing)}"
            )


def _open_inputs(
    m4b_database_path: Path,
    m4c_database_path: Path,
) -> tuple[sqlite3.Connection, sqlite3.Connection]:
    m4b = sqlite3.connect(
        m4b_database_path.resolve().as_uri() + "?mode=ro&immutable=1",
        uri=True,
    )
    m4c = sqlite3.connect(
        m4c_database_path.resolve().as_uri() + "?mode=ro&immutable=1",
        uri=True,
    )
    for connection in (m4b, m4c):
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA query_only=ON")
    _required_schema(
        m4b,
        {
            "source_rows": {
                "row_id",
                "n",
                "u",
                "denominator",
                "increments",
                "weights",
            },
            "nodes": {
                "node_id",
                "row_id",
                "levels",
                "height",
                "source",
                "response_numerators",
                "class_residue",
                "input_integral",
                "top_support",
                "top_entrances",
                "top_return_intervals",
                "payload",
            },
            "edges": {
                "edge_id",
                "row_id",
                "source_node_id",
                "target_node_id",
                "height_threshold",
                "top_edit_type",
                "validation_ok",
                "payload",
            },
            "diamonds": {"diamond_id"},
            "failures": {"failure_id"},
        },
        label="M4b",
    )
    _required_schema(
        m4c,
        {
            "rows": {
                "row_id",
                "n",
                "u",
                "denominator",
                "increments",
                "weights",
            },
            "normalized_vertices": {
                "vertex_id",
                "row_id",
                "root_vertex_id",
                "levels",
                "height",
                "source",
                "response_numerators",
                "residue",
            },
            "rooted_vertices": {
                "root_vertex_id",
                "row_id",
                "origin_count",
                "levels",
                "height",
                "source",
                "response_numerators",
                "residue",
            },
            "normalized_edges": {
                "edge_id",
                "row_id",
                "left_vertex_id",
                "right_vertex_id",
                "edited_phase",
                "sign_left_to_right",
                "left_height",
                "right_height",
                "height_delta",
                "height_tag",
                "delta_levels",
                "delta_source",
                "delta_response_numerators",
                "charge",
                "charge_order",
                "neutral",
                "integral_response",
                "support_mask",
                "support_cardinality",
                "support_span",
                "source_formula_valid",
                "response_valid",
                "charge_valid",
                "integral_equivalence_valid",
                "all_valid",
            },
            "root_origin_maps": {
                "normalized_vertex_id",
                "root_vertex_id",
                "root_shift",
                "inverse_phase",
                "physical_reroot_unit",
                "inverse_reconstruction_valid",
                "physical_transport_valid",
            },
            "rooted_edges": {
                "rooted_edge_id",
                "row_id",
                "normalized_edge_id",
                "source_root_id",
                "target_root_id",
                "source_normalized_vertex_id",
                "target_normalized_vertex_id",
                "source_root_shift",
                "target_root_shift",
                "source_inverse_phase",
                "target_inverse_phase",
                "delta_source",
                "delta_response_numerators",
                "charge",
                "edge_semantics",
                "self_loop",
                "parallel_key",
                "parallel_multiplicity",
                "source_height",
                "target_height",
                "height_delta",
                "height_tag",
                "all_valid",
                "charge_order",
                "neutral",
                "integral_response",
                "support_mask",
                "support_cardinality",
                "support_span",
                "response_valid",
                "charge_valid",
                "integral_equivalence_valid",
            },
            "edit_attempts": {
                "attempt_id",
                "row_id",
                "source_vertex_id",
                "phase",
                "sign",
                "target_levels",
                "formal_target_source",
                "formal_target_residue",
                "formal_charge",
                "outside_box_lower",
                "outside_box_upper",
                "normalization_lost",
                "incoming_legality_failed",
                "outgoing_legality_failed",
                "target_membership_missing",
                "first_failure",
                "accepted",
                "target_vertex_id",
                "normalized_edge_id",
            },
            "validation_checks": {
                "check_id",
                "stage",
                "row_id",
                "check_name",
                "valid",
            },
        },
        label="M4c",
    )
    return m4b, m4c


def _load_rows(
    *,
    m4b: sqlite3.Connection,
    m4c: sqlite3.Connection,
    rows: Rows,
) -> dict[tuple[int, int], RowSpec]:
    result: dict[tuple[int, int], RowSpec] = {}
    for row_id, key in enumerate(rows, start=1):
        n, u = key
        left = m4b.execute(
            "SELECT * FROM source_rows WHERE n = ? AND u = ?",
            key,
        ).fetchone()
        right = m4c.execute(
            "SELECT * FROM rows WHERE n = ? AND u = ?",
            key,
        ).fetchone()
        if left is None or right is None:
            raise ValueError(f"row {key} is absent from an input database")
        left_increments = _decode_vector(
            left["increments"],
            field="M4b source_rows.increments",
        )
        right_increments = _decode_vector(
            right["increments"],
            field="M4c rows.increments",
        )
        left_weights = _decode_vector(
            left["weights"],
            field="M4b source_rows.weights",
        )
        right_weights = _decode_vector(
            right["weights"],
            field="M4c rows.weights",
        )
        denominator = int(left["denominator"])
        if (
            denominator != int(right["denominator"])
            or denominator != (1 << n) - 3**u
            or left_increments != right_increments
            or left_weights != right_weights
            or len(left_increments) != u
            or len(left_weights) != u
        ):
            raise ValueError(f"M4b/M4c row operator mismatch on {key}")
        result[key] = RowSpec(
            row_id=row_id,
            n=n,
            u=u,
            denominator=denominator,
            increments=left_increments,
            weights=left_weights,
            m4b_row_id=int(left["row_id"]),
            m4c_row_id=int(right["row_id"]),
        )
    return result


def _require_completed_input_databases(
    m4b: sqlite3.Connection,
    m4c: sqlite3.Connection,
    *,
    rows: dict[tuple[int, int], RowSpec],
) -> None:
    m4b_failure_records = int(
        m4b.execute("SELECT COUNT(*) FROM failures").fetchone()[0]
    )
    m4b_invalid_edges = int(
        m4b.execute(
            "SELECT COUNT(*) FROM edges WHERE validation_ok != 1"
        ).fetchone()[0]
    )
    m4b_failures = m4b_failure_records + m4b_invalid_edges
    m4c_failures = int(
        m4c.execute(
            "SELECT COUNT(*) FROM validation_checks WHERE valid != 1"
        ).fetchone()[0]
    )
    if m4b_failures or m4c_failures:
        raise ValueError(
            "M4d refuses upstream databases with stored failures: "
            f"M4b={m4b_failures}, M4c={m4c_failures}"
        )
    for row in rows.values():
        invalid_m4b_edges = int(
            m4b.execute(
                """
                SELECT COUNT(*) FROM edges
                WHERE row_id = ? AND validation_ok != 1
                """,
                (row.m4b_row_id,),
            ).fetchone()[0]
        )
        membership_checks = int(
            m4c.execute(
                """
                SELECT COUNT(*) FROM validation_checks
                WHERE row_id = ?
                  AND check_name = 'complete_induced_target_membership'
                  AND stage = 'cardinality' AND valid = 1
                """,
                (row.m4c_row_id,),
            ).fetchone()[0]
        )
        missing_targets = int(
            m4c.execute(
                """
                SELECT COUNT(*) FROM edit_attempts
                WHERE row_id = ? AND target_membership_missing != 0
                """,
                (row.m4c_row_id,),
            ).fetchone()[0]
        )
        if invalid_m4b_edges:
            raise ValueError(
                f"M4b row {row.key} has invalid completed edges"
            )
        if membership_checks != 1 or missing_targets:
            raise ValueError(
                "M4c complete induced-target membership contract failed "
                f"on row {row.key}: checks={membership_checks}, "
                f"missing_targets={missing_targets}"
            )


def _require_metadata_database_counts(
    *,
    m4b: sqlite3.Connection,
    m4c: sqlite3.Connection,
    m4b_metadata: dict[str, object],
    m4c_metadata: dict[str, object],
) -> None:
    expected_m4b = {
        "nodes": int(m4b.execute("SELECT COUNT(*) FROM nodes").fetchone()[0]),
        "edges": int(m4b.execute("SELECT COUNT(*) FROM edges").fetchone()[0]),
        "diamonds": int(
            m4b.execute("SELECT COUNT(*) FROM diamonds").fetchone()[0]
        ),
    }
    expected_m4c = {
        "normalized_vertices": int(
            m4c.execute(
                "SELECT COUNT(*) FROM normalized_vertices"
            ).fetchone()[0]
        ),
        "directed_attempts": int(
            m4c.execute("SELECT COUNT(*) FROM edit_attempts").fetchone()[0]
        ),
        "normalized_edges": int(
            m4c.execute("SELECT COUNT(*) FROM normalized_edges").fetchone()[0]
        ),
        "rooted_vertices": int(
            m4c.execute("SELECT COUNT(*) FROM rooted_vertices").fetchone()[0]
        ),
        "rooted_edges": int(
            m4c.execute("SELECT COUNT(*) FROM rooted_edges").fetchone()[0]
        ),
    }
    for field, actual in expected_m4b.items():
        if int(m4b_metadata.get(field, -1)) != actual:
            raise ValueError(f"M4b metadata count {field!r} is stale")
    for field, actual in expected_m4c.items():
        if int(m4c_metadata.get(field, -1)) != actual:
            raise ValueError(f"M4c metadata count {field!r} is stale")


def _initialize_output_database(connection: sqlite3.Connection) -> None:
    connection.executescript(
        """
        PRAGMA foreign_keys=ON;
        CREATE TABLE rows (
            row_id INTEGER PRIMARY KEY,
            n INTEGER NOT NULL,
            u INTEGER NOT NULL,
            denominator INTEGER NOT NULL,
            increments TEXT NOT NULL,
            weights TEXT NOT NULL,
            m4b_row_id INTEGER NOT NULL,
            m4c_row_id INTEGER NOT NULL,
            UNIQUE(n, u)
        );
        CREATE TABLE endpoints (
            endpoint_id INTEGER PRIMARY KEY,
            namespace TEXT NOT NULL,
            input_vertex_id INTEGER NOT NULL,
            row_id INTEGER NOT NULL REFERENCES rows(row_id),
            levels TEXT NOT NULL,
            height INTEGER NOT NULL,
            source TEXT NOT NULL,
            gaps TEXT NOT NULL,
            response_numerators TEXT NOT NULL,
            character TEXT NOT NULL,
            residue INTEGER NOT NULL,
            integral_response INTEGER NOT NULL,
            return_scope TEXT NOT NULL,
            top_indicator TEXT,
            top_support TEXT,
            top_entrances TEXT,
            peeled_source TEXT,
            peeled_response_numerators TEXT,
            peel_sign_valid INTEGER,
            native_arc_count INTEGER NOT NULL,
            divided_product_numerator TEXT,
            divided_product_denominator TEXT,
            divided_closure_valid INTEGER,
            integral_scope TEXT NOT NULL,
            integral_peeled_state TEXT,
            integral_peeled_nonnegative INTEGER,
            proper_crt_status TEXT NOT NULL,
            stored_endpoint_validation INTEGER NOT NULL,
            UNIQUE(namespace, input_vertex_id)
        );
        CREATE TABLE native_return_arcs (
            native_arc_id INTEGER PRIMARY KEY,
            endpoint_id INTEGER NOT NULL REFERENCES endpoints(endpoint_id),
            arc_index INTEGER NOT NULL,
            start_phase INTEGER NOT NULL,
            stop_phase INTEGER NOT NULL,
            length INTEGER NOT NULL,
            phases TEXT NOT NULL,
            dyadic INTEGER NOT NULL,
            ternary INTEGER NOT NULL,
            dense_theta TEXT NOT NULL,
            dense_start_numerator TEXT NOT NULL,
            dense_stop_numerator TEXT NOT NULL,
            dense_contraction_lhs TEXT NOT NULL,
            dense_contraction_valid INTEGER NOT NULL,
            peeled_theta TEXT NOT NULL,
            peeled_start_numerator TEXT NOT NULL,
            peeled_stop_numerator TEXT NOT NULL,
            peeled_contraction_lhs TEXT NOT NULL,
            peeled_contraction_valid INTEGER NOT NULL,
            positive_rational_endpoints INTEGER NOT NULL,
            one_ninth_lower_bound_valid INTEGER NOT NULL,
            factor_numerator TEXT NOT NULL,
            factor_denominator TEXT NOT NULL,
            integral_adjacent_congruence_scope TEXT NOT NULL,
            integral_adjacent_start_state TEXT,
            integral_adjacent_stop_state TEXT,
            adjacent_congruence_left_valid INTEGER,
            adjacent_congruence_right_valid INTEGER,
            all_valid INTEGER NOT NULL,
            UNIQUE(endpoint_id, arc_index)
        );
        CREATE TABLE transitions (
            transition_id INTEGER PRIMARY KEY,
            namespace TEXT NOT NULL,
            input_object_kind TEXT NOT NULL,
            input_transition_id INTEGER NOT NULL,
            row_id INTEGER NOT NULL REFERENCES rows(row_id),
            transition_status TEXT NOT NULL,
            source_endpoint_id INTEGER NOT NULL REFERENCES endpoints(endpoint_id),
            target_endpoint_id INTEGER REFERENCES endpoints(endpoint_id),
            source_input_vertex_id INTEGER NOT NULL,
            target_input_vertex_id INTEGER,
            return_scope TEXT NOT NULL,
            partition_edit_type TEXT NOT NULL,
            boundaries_removed TEXT,
            boundaries_added TEXT,
            common_boundaries TEXT,
            refinement_interval_count INTEGER,
            dense_holonomy_lhs TEXT,
            dense_holonomy_rhs TEXT,
            dense_holonomy_valid INTEGER,
            peeled_holonomy_lhs TEXT,
            peeled_holonomy_rhs TEXT,
            peeled_holonomy_valid INTEGER,
            top_indicator_correction_valid INTEGER,
            weighted_native_refinement_valid INTEGER,
            integral_annotation_scope TEXT NOT NULL,
            validation_ok INTEGER NOT NULL,
            payload TEXT NOT NULL,
            UNIQUE(namespace, input_object_kind, input_transition_id)
        );
        CREATE TABLE refinement_intervals (
            refinement_interval_id INTEGER PRIMARY KEY,
            transition_id INTEGER NOT NULL REFERENCES transitions(transition_id),
            interval_index INTEGER NOT NULL,
            start_phase INTEGER NOT NULL,
            stop_phase INTEGER NOT NULL,
            length INTEGER NOT NULL,
            phases TEXT NOT NULL,
            dyadic INTEGER NOT NULL,
            ternary INTEGER NOT NULL,
            source_native_arc_index INTEGER NOT NULL,
            target_native_arc_index INTEGER NOT NULL,
            source_prefix_dyadic TEXT NOT NULL,
            source_suffix_ternary TEXT NOT NULL,
            source_refinement_weight TEXT NOT NULL,
            target_prefix_dyadic TEXT NOT NULL,
            target_suffix_ternary TEXT NOT NULL,
            target_refinement_weight TEXT NOT NULL,
            source_dense_theta TEXT NOT NULL,
            target_dense_theta TEXT NOT NULL,
            delta_dense_theta TEXT NOT NULL,
            source_dense_lhs TEXT NOT NULL,
            target_dense_lhs TEXT NOT NULL,
            delta_response_start_numerator TEXT NOT NULL,
            delta_response_stop_numerator TEXT NOT NULL,
            dense_exchange_lhs TEXT NOT NULL,
            dense_exchange_rhs TEXT NOT NULL,
            dense_contraction_valid INTEGER NOT NULL,
            source_top_start INTEGER NOT NULL,
            source_top_stop INTEGER NOT NULL,
            target_top_start INTEGER NOT NULL,
            target_top_stop INTEGER NOT NULL,
            top_boundary_term TEXT NOT NULL,
            source_peeled_theta TEXT NOT NULL,
            target_peeled_theta TEXT NOT NULL,
            delta_peeled_theta TEXT NOT NULL,
            delta_peeled_start_numerator TEXT NOT NULL,
            delta_peeled_stop_numerator TEXT NOT NULL,
            peeled_exchange_lhs TEXT NOT NULL,
            peeled_exchange_rhs TEXT NOT NULL,
            peeled_contraction_valid INTEGER NOT NULL,
            top_indicator_correction_valid INTEGER NOT NULL,
            all_valid INTEGER NOT NULL,
            UNIQUE(transition_id, interval_index)
        );
        CREATE TABLE native_refinement_checks (
            native_refinement_check_id INTEGER PRIMARY KEY,
            transition_id INTEGER NOT NULL REFERENCES transitions(transition_id),
            endpoint_side TEXT NOT NULL,
            native_arc_index INTEGER NOT NULL,
            segment_count INTEGER NOT NULL,
            composed_dyadic TEXT NOT NULL,
            native_dyadic TEXT NOT NULL,
            composed_ternary TEXT NOT NULL,
            native_ternary TEXT NOT NULL,
            weighted_dense_theta TEXT NOT NULL,
            native_dense_theta TEXT NOT NULL,
            weighted_peeled_theta TEXT NOT NULL,
            native_peeled_theta TEXT NOT NULL,
            reconstruction_valid INTEGER NOT NULL,
            UNIQUE(transition_id, endpoint_side, native_arc_index)
        );
        CREATE TABLE failures (
            failure_id INTEGER PRIMARY KEY,
            kind TEXT NOT NULL,
            payload TEXT NOT NULL
        );
        CREATE TABLE checkpoints (
            checkpoint_id INTEGER PRIMARY KEY CHECK (checkpoint_id = 1),
            status TEXT NOT NULL,
            transitions_processed INTEGER NOT NULL,
            transition_stream_records INTEGER NOT NULL,
            failure_stream_records INTEGER NOT NULL,
            endpoints INTEGER NOT NULL,
            native_arcs INTEGER NOT NULL,
            transitions INTEGER NOT NULL,
            refinement_intervals INTEGER NOT NULL,
            failures INTEGER NOT NULL,
            elapsed_seconds REAL NOT NULL
        );
        """
    )


def _endpoint_from_analysis(
    *,
    connection: sqlite3.Connection,
    namespace: str,
    input_vertex_id: int,
    row: RowSpec,
    analysis: dict[str, object],
    stored_validation: bool,
) -> Endpoint:
    top_indicator = analysis["top_indicator"]
    peeled_source = analysis["peeled_source"]
    peeled_response = analysis["peeled_response_numerators"]
    integral_state = analysis["integral_peeled_state"]
    cursor = connection.execute(
        """
        INSERT INTO endpoints (
            namespace, input_vertex_id, row_id, levels, height, source,
            gaps, response_numerators, character, residue,
            integral_response, return_scope, top_indicator, top_support,
            top_entrances, peeled_source, peeled_response_numerators,
            peel_sign_valid, native_arc_count, divided_product_numerator,
            divided_product_denominator, divided_closure_valid,
            integral_scope, integral_peeled_state,
            integral_peeled_nonnegative, proper_crt_status,
            stored_endpoint_validation
        ) VALUES (
            ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?,
            ?, ?, ?, ?, ?, ?, ?, ?
        )
        """,
        (
            namespace,
            input_vertex_id,
            row.row_id,
            _encoded(analysis["levels"]),
            analysis["height"],
            _encoded(analysis["source"]),
            _encoded(analysis["gaps"]),
            _encoded(analysis["response_numerators"]),
            str(analysis["character"]),
            analysis["residue"],
            int(bool(analysis["integral_response"])),
            analysis["return_scope"],
            _encoded(top_indicator) if top_indicator is not None else None,
            _encoded(analysis["top_support"])
            if top_indicator is not None
            else None,
            _encoded(analysis["boundaries"])
            if top_indicator is not None
            else None,
            _encoded(peeled_source) if peeled_source is not None else None,
            _encoded(peeled_response)
            if peeled_response is not None
            else None,
            (
                int(bool(analysis["peel_sign_valid"]))
                if analysis["peel_sign_valid"] is not None
                else None
            ),
            len(analysis["arcs"]),
            (
                str(analysis["divided_product_numerator"])
                if analysis["divided_product_numerator"] is not None
                else None
            ),
            (
                str(analysis["divided_product_denominator"])
                if analysis["divided_product_denominator"] is not None
                else None
            ),
            (
                int(bool(analysis["divided_closure_valid"]))
                if analysis["divided_closure_valid"] is not None
                else None
            ),
            analysis["integral_scope"],
            _encoded(integral_state) if integral_state is not None else None,
            (
                int(bool(analysis["integral_peeled_nonnegative"]))
                if analysis["integral_peeled_nonnegative"] is not None
                else None
            ),
            analysis["proper_crt_status"],
            int(stored_validation),
        ),
    )
    endpoint_id = int(cursor.lastrowid)
    for arc in analysis["arcs"]:
        connection.execute(
            """
            INSERT INTO native_return_arcs (
                endpoint_id, arc_index, start_phase, stop_phase, length,
                phases, dyadic, ternary, dense_theta,
                dense_start_numerator, dense_stop_numerator,
                dense_contraction_lhs, dense_contraction_valid,
                peeled_theta, peeled_start_numerator,
                peeled_stop_numerator, peeled_contraction_lhs,
                peeled_contraction_valid, positive_rational_endpoints,
                one_ninth_lower_bound_valid, factor_numerator,
                factor_denominator, integral_adjacent_congruence_scope,
                integral_adjacent_start_state,
                integral_adjacent_stop_state,
                adjacent_congruence_left_valid,
                adjacent_congruence_right_valid, all_valid
            ) VALUES (
                ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?,
                ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
            )
            """,
            (
                endpoint_id,
                arc["arc_index"],
                arc["start"],
                arc["stop"],
                arc["length"],
                _encoded(arc["phases"]),
                arc["dyadic"],
                arc["ternary"],
                str(arc["dense_theta"]),
                str(arc["dense_start_numerator"]),
                str(arc["dense_stop_numerator"]),
                str(arc["dense_contraction_lhs"]),
                int(bool(arc["dense_contraction_valid"])),
                str(arc["peeled_theta"]),
                str(arc["peeled_start_numerator"]),
                str(arc["peeled_stop_numerator"]),
                str(arc["peeled_contraction_lhs"]),
                int(bool(arc["peeled_contraction_valid"])),
                int(bool(arc["positive_rational_endpoints"])),
                int(bool(arc["one_ninth_lower_bound_valid"])),
                str(arc["factor_numerator"]),
                str(arc["factor_denominator"]),
                arc["integral_adjacent_congruence_scope"],
                (
                    str(arc["integral_adjacent_start_state"])
                    if arc["integral_adjacent_start_state"] is not None
                    else None
                ),
                (
                    str(arc["integral_adjacent_stop_state"])
                    if arc["integral_adjacent_stop_state"] is not None
                    else None
                ),
                (
                    int(bool(arc["adjacent_congruence_left_valid"]))
                    if arc["adjacent_congruence_left_valid"] is not None
                    else None
                ),
                (
                    int(bool(arc["adjacent_congruence_right_valid"]))
                    if arc["adjacent_congruence_right_valid"] is not None
                    else None
                ),
                int(bool(arc["all_valid"])),
            ),
        )
    return Endpoint(
        endpoint_id=endpoint_id,
        namespace=namespace,
        input_vertex_id=input_vertex_id,
        row=row,
        levels=tuple(analysis["levels"]),
        height=int(analysis["height"]),
        source=tuple(analysis["source"]),
        response=tuple(analysis["response_numerators"]),
        character=int(analysis["character"]),
        residue=int(analysis["residue"]),
        integral_response=bool(analysis["integral_response"]),
        return_scope=str(analysis["return_scope"]),
        top_indicator=(
            tuple(top_indicator) if top_indicator is not None else None
        ),
        peeled_source=(
            tuple(peeled_source) if peeled_source is not None else None
        ),
        peeled_response=(
            tuple(peeled_response) if peeled_response is not None else None
        ),
        boundaries=tuple(analysis["boundaries"]),
        arcs=list(analysis["arcs"]),
        integral_scope=str(analysis["integral_scope"]),
    )


def _validate_stored_endpoint(
    *,
    record: sqlite3.Row,
    analysis: dict[str, object],
    source_field: str,
    response_field: str,
    residue_field: str,
    height_field: str = "height",
) -> bool:
    return (
        _decode_vector(record["levels"], field="endpoint.levels")
        == analysis["levels"]
        and int(record[height_field]) == analysis["height"]
        and _decode_vector(record[source_field], field=source_field)
        == analysis["source"]
        and _decode_vector(record[response_field], field=response_field)
        == analysis["response_numerators"]
        and int(record[residue_field]) == analysis["residue"]
    )


def _load_endpoints(
    *,
    output: sqlite3.Connection,
    m4b: sqlite3.Connection,
    m4c: sqlite3.Connection,
    rows: dict[tuple[int, int], RowSpec],
) -> dict[tuple[str, int], Endpoint]:
    endpoints: dict[tuple[str, int], Endpoint] = {}
    for row in rows.values():
        for record in m4b.execute(
            "SELECT * FROM nodes WHERE row_id = ? ORDER BY node_id",
            (row.m4b_row_id,),
        ):
            input_id = int(record["node_id"])
            levels = _decode_vector(record["levels"], field="M4b nodes.levels")
            analysis = analyze_endpoint(row, levels)
            stored_valid = _validate_stored_endpoint(
                record=record,
                analysis=analysis,
                source_field="source",
                response_field="response_numerators",
                residue_field="class_residue",
            )
            if bool(record["input_integral"]) != bool(
                analysis["integral_response"]
            ):
                stored_valid = False
            expected_support = (
                tuple(analysis["top_support"])
                if analysis["height"] != 0
                else ()
            )
            expected_boundaries = tuple(analysis["boundaries"])
            expected_intervals = tuple(analysis["native_intervals"])
            stored_valid &= (
                _decode_vector(
                    record["top_support"],
                    field="M4b nodes.top_support",
                )
                == expected_support
                and _decode_vector(
                    record["top_entrances"],
                    field="M4b nodes.top_entrances",
                )
                == expected_boundaries
                and _decode_nested_vectors(
                    record["top_return_intervals"],
                    field="M4b nodes.top_return_intervals",
                )
                == expected_intervals
            )
            if not stored_valid:
                raise ProbeInvariantError(
                    f"M4b node {input_id} failed independent endpoint reconstruction"
                )
            endpoints[(CAP_NAMESPACE, input_id)] = _endpoint_from_analysis(
                connection=output,
                namespace=CAP_NAMESPACE,
                input_vertex_id=input_id,
                row=row,
                analysis=analysis,
                stored_validation=stored_valid,
            )

        for record in m4c.execute(
            """
            SELECT * FROM normalized_vertices
            WHERE row_id = ? ORDER BY vertex_id
            """,
            (row.m4c_row_id,),
        ):
            input_id = int(record["vertex_id"])
            levels = _decode_vector(
                record["levels"],
                field="M4c normalized_vertices.levels",
            )
            analysis = analyze_endpoint(row, levels)
            stored_valid = _validate_stored_endpoint(
                record=record,
                analysis=analysis,
                source_field="source",
                response_field="response_numerators",
                residue_field="residue",
            )
            if not stored_valid:
                raise ProbeInvariantError(
                    f"M4c normalized vertex {input_id} failed reconstruction"
                )
            endpoints[(NORMALIZED_NAMESPACE, input_id)] = (
                _endpoint_from_analysis(
                    connection=output,
                    namespace=NORMALIZED_NAMESPACE,
                    input_vertex_id=input_id,
                    row=row,
                    analysis=analysis,
                    stored_validation=stored_valid,
                )
            )

        for record in m4c.execute(
            """
            SELECT * FROM rooted_vertices
            WHERE row_id = ? ORDER BY root_vertex_id
            """,
            (row.m4c_row_id,),
        ):
            input_id = int(record["root_vertex_id"])
            levels = _decode_vector(
                record["levels"],
                field="M4c rooted_vertices.levels",
            )
            analysis = analyze_endpoint(row, levels)
            stored_valid = _validate_stored_endpoint(
                record=record,
                analysis=analysis,
                source_field="source",
                response_field="response_numerators",
                residue_field="residue",
            )
            if not stored_valid:
                raise ProbeInvariantError(
                    f"M4c rooted vertex {input_id} failed reconstruction"
                )
            endpoints[(ROOTED_NAMESPACE, input_id)] = _endpoint_from_analysis(
                connection=output,
                namespace=ROOTED_NAMESPACE,
                input_vertex_id=input_id,
                row=row,
                analysis=analysis,
                stored_validation=stored_valid,
            )
    return endpoints


def _cross_validate_endpoint_languages(
    endpoints: dict[tuple[str, int], Endpoint],
) -> None:
    cap_by_row_levels = {
        (endpoint.row.key, endpoint.levels): endpoint
        for endpoint in endpoints.values()
        if endpoint.namespace == CAP_NAMESPACE
    }
    for endpoint in endpoints.values():
        if endpoint.namespace not in (NORMALIZED_NAMESPACE, ROOTED_NAMESPACE):
            continue
        cap = cap_by_row_levels.get((endpoint.row.key, endpoint.levels))
        if cap is None:
            raise ProbeInvariantError(
                f"{endpoint.namespace} endpoint {endpoint.input_vertex_id} "
                "is absent from the M4b endpoint language"
            )
        if (
            cap.source != endpoint.source
            or cap.response != endpoint.response
            or cap.residue != endpoint.residue
            or cap.boundaries != endpoint.boundaries
        ):
            raise ProbeInvariantError(
                "M4b/M4c endpoint languages disagree at fixed indexed levels"
            )


def _locate_native_arc(endpoint: Endpoint, phases: Vector) -> int:
    if not phases:
        raise ValueError("a refinement interval must be nonempty")
    matches = [
        int(arc["arc_index"])
        for arc in endpoint.arcs
        if phases[0] in set(arc["phases"])
        and set(phases) <= set(arc["phases"])
    ]
    if len(matches) != 1:
        raise ProbeInvariantError(
            "common-refinement segment lacks a unique native return arc"
        )
    return matches[0]


def _partition_edit_type(
    source_boundaries: Vector,
    target_boundaries: Vector,
) -> tuple[str, Vector, Vector]:
    source_set = set(source_boundaries)
    target_set = set(target_boundaries)
    removed = tuple(sorted(source_set - target_set))
    added = tuple(sorted(target_set - source_set))
    if not removed and not added:
        edit_type = "partition_unchanged"
    elif not removed:
        edit_type = "target_subdivides_source_arcs"
    elif not added:
        edit_type = "target_concatenates_source_arcs"
    else:
        edit_type = "mixed_split_merge"
    return edit_type, removed, added


def _annotate_native_weights(
    *,
    intervals: list[dict[str, object]],
    endpoint: Endpoint,
    side: str,
) -> list[dict[str, object]]:
    arc_field = f"{side}_native_arc_index"
    groups: dict[int, list[dict[str, object]]] = defaultdict(list)
    for interval in intervals:
        groups[int(interval[arc_field])].append(interval)
    checks: list[dict[str, object]] = []
    if set(groups) != set(range(len(endpoint.arcs))):
        raise ProbeInvariantError(
            f"{side} common refinement does not cover every native arc"
        )
    for arc_index, segments in sorted(groups.items()):
        native = endpoint.arcs[arc_index]
        native_start = int(native["start"])
        segments.sort(
            key=lambda item: (
                int(item["start"]) - native_start
            )
            % endpoint.row.u
        )
        composed_dyadic = math.prod(int(item["dyadic"]) for item in segments)
        composed_ternary = math.prod(int(item["ternary"]) for item in segments)
        weighted_dense = 0
        weighted_peeled = 0
        for index, segment in enumerate(segments):
            prefix_dyadic = math.prod(
                int(item["dyadic"]) for item in segments[:index]
            )
            suffix_ternary = math.prod(
                int(item["ternary"]) for item in segments[index + 1 :]
            )
            weight = prefix_dyadic * suffix_ternary
            segment[f"{side}_prefix_dyadic"] = prefix_dyadic
            segment[f"{side}_suffix_ternary"] = suffix_ternary
            segment[f"{side}_refinement_weight"] = weight
            weighted_dense += weight * int(segment[f"{side}_dense_theta"])
            weighted_peeled += weight * int(
                segment[f"{side}_peeled_theta"]
            )
        valid = (
            composed_dyadic == int(native["dyadic"])
            and composed_ternary == int(native["ternary"])
            and weighted_dense == int(native["dense_theta"])
            and weighted_peeled == int(native["peeled_theta"])
        )
        if not valid:
            raise ProbeInvariantError(
                f"{side} weighted native-arc reconstruction failed"
            )
        checks.append(
            {
                "endpoint_side": side,
                "native_arc_index": arc_index,
                "segment_count": len(segments),
                "composed_dyadic": composed_dyadic,
                "native_dyadic": int(native["dyadic"]),
                "composed_ternary": composed_ternary,
                "native_ternary": int(native["ternary"]),
                "weighted_dense_theta": weighted_dense,
                "native_dense_theta": int(native["dense_theta"]),
                "weighted_peeled_theta": weighted_peeled,
                "native_peeled_theta": int(native["peeled_theta"]),
                "reconstruction_valid": valid,
            }
        )
    return checks


def analyze_transition(
    source: Endpoint,
    target: Endpoint,
) -> dict[str, object]:
    """Compare one accepted transition on the exact common refinement."""
    if source.namespace != target.namespace or source.row.key != target.row.key:
        raise ValueError("transition endpoints do not share a namespace and row")
    row = source.row
    partition_type, removed, added = _partition_edit_type(
        source.boundaries,
        target.boundaries,
    )
    if source.height == 0 or target.height == 0:
        return {
            "return_scope": "N/A_height_zero_endpoint",
            "partition_edit_type": "N/A_height_zero_endpoint",
            "boundaries_removed": removed,
            "boundaries_added": added,
            "common_boundaries": None,
            "intervals": [],
            "native_refinement_checks": [],
            "dense_holonomy_lhs": None,
            "dense_holonomy_rhs": None,
            "dense_holonomy_valid": None,
            "peeled_holonomy_lhs": None,
            "peeled_holonomy_rhs": None,
            "peeled_holonomy_valid": None,
            "top_indicator_correction_valid": None,
            "weighted_native_refinement_valid": None,
            "integral_annotation_scope": "N/A_height_zero_endpoint",
            "validation_ok": True,
        }
    if (
        source.top_indicator is None
        or target.top_indicator is None
        or source.peeled_source is None
        or target.peeled_source is None
        or source.peeled_response is None
        or target.peeled_response is None
    ):
        raise ProbeInvariantError("positive transition lacks peeled endpoint data")

    common_boundaries = tuple(
        sorted(set(source.boundaries) | set(target.boundaries))
    )
    if not common_boundaries:
        raise ProbeInvariantError("positive endpoint pair has no common boundary")
    delta_response = tuple(
        right - left
        for left, right in zip(source.response, target.response, strict=True)
    )
    delta_top = tuple(
        right - left
        for left, right in zip(
            source.top_indicator,
            target.top_indicator,
            strict=True,
        )
    )
    delta_peeled_response = tuple(
        right - left
        for left, right in zip(
            source.peeled_response,
            target.peeled_response,
            strict=True,
        )
    )
    if tuple(
        dense - row.denominator * top
        for dense, top in zip(delta_response, delta_top, strict=True)
    ) != tuple(2 * value for value in delta_peeled_response):
        raise ProbeInvariantError(
            "endpoint top-indicator correction failed before contraction"
        )

    intervals: list[dict[str, object]] = []
    for interval_index, start in enumerate(common_boundaries):
        stop = common_boundaries[(interval_index + 1) % len(common_boundaries)]
        phases = interval_phases(start=start, stop=stop, period=row.u)
        dyadic, ternary, source_dense_theta = interval_coefficients(
            phases,
            row.increments,
            source.source,
        )
        _, _, target_dense_theta = interval_coefficients(
            phases,
            row.increments,
            target.source,
        )
        _, _, source_peeled_theta = interval_coefficients(
            phases,
            row.increments,
            source.peeled_source,
        )
        _, _, target_peeled_theta = interval_coefficients(
            phases,
            row.increments,
            target.peeled_source,
        )
        delta_dense_theta = target_dense_theta - source_dense_theta
        delta_peeled_theta = target_peeled_theta - source_peeled_theta
        source_dense_lhs = (
            dyadic * source.response[stop]
            - ternary * source.response[start]
        )
        target_dense_lhs = (
            dyadic * target.response[stop]
            - ternary * target.response[start]
        )
        dense_exchange_lhs = (
            dyadic * delta_response[stop]
            - ternary * delta_response[start]
        )
        dense_exchange_rhs = row.denominator * delta_dense_theta
        source_peeled_lhs = (
            dyadic * source.peeled_response[stop]
            - ternary * source.peeled_response[start]
        )
        target_peeled_lhs = (
            dyadic * target.peeled_response[stop]
            - ternary * target.peeled_response[start]
        )
        peeled_exchange_lhs = (
            dyadic * delta_peeled_response[stop]
            - ternary * delta_peeled_response[start]
        )
        peeled_exchange_rhs = row.denominator * delta_peeled_theta
        top_boundary_term = (
            dyadic * delta_top[stop] - ternary * delta_top[start]
        )
        dense_valid = (
            source_dense_lhs == row.denominator * source_dense_theta
            and target_dense_lhs == row.denominator * target_dense_theta
            and dense_exchange_lhs == dense_exchange_rhs
        )
        peeled_valid = (
            source_peeled_lhs
            == row.denominator * source_peeled_theta
            and target_peeled_lhs
            == row.denominator * target_peeled_theta
            and peeled_exchange_lhs == peeled_exchange_rhs
        )
        correction_valid = (
            dense_exchange_lhs
            - row.denominator * top_boundary_term
            == 2 * peeled_exchange_lhs
            and delta_dense_theta - top_boundary_term
            == 2 * delta_peeled_theta
        )
        all_valid = dense_valid and peeled_valid and correction_valid
        if not all_valid:
            raise ProbeInvariantError(
                "common-refinement interval failed exact contraction"
            )
        intervals.append(
            {
                "interval_index": interval_index,
                "start": start,
                "stop": stop,
                "phases": phases,
                "length": len(phases),
                "dyadic": dyadic,
                "ternary": ternary,
                "source_native_arc_index": _locate_native_arc(
                    source,
                    phases,
                ),
                "target_native_arc_index": _locate_native_arc(
                    target,
                    phases,
                ),
                "source_dense_theta": source_dense_theta,
                "target_dense_theta": target_dense_theta,
                "delta_dense_theta": delta_dense_theta,
                "source_dense_lhs": source_dense_lhs,
                "target_dense_lhs": target_dense_lhs,
                "delta_response_start_numerator": delta_response[start],
                "delta_response_stop_numerator": delta_response[stop],
                "dense_exchange_lhs": dense_exchange_lhs,
                "dense_exchange_rhs": dense_exchange_rhs,
                "dense_contraction_valid": dense_valid,
                "source_top_start": source.top_indicator[start],
                "source_top_stop": source.top_indicator[stop],
                "target_top_start": target.top_indicator[start],
                "target_top_stop": target.top_indicator[stop],
                "top_boundary_term": top_boundary_term,
                "source_peeled_theta": source_peeled_theta,
                "target_peeled_theta": target_peeled_theta,
                "delta_peeled_theta": delta_peeled_theta,
                "delta_peeled_start_numerator": delta_peeled_response[start],
                "delta_peeled_stop_numerator": delta_peeled_response[stop],
                "peeled_exchange_lhs": peeled_exchange_lhs,
                "peeled_exchange_rhs": peeled_exchange_rhs,
                "peeled_contraction_valid": peeled_valid,
                "top_indicator_correction_valid": correction_valid,
                "all_valid": all_valid,
            }
        )

    source_checks = _annotate_native_weights(
        intervals=intervals,
        endpoint=source,
        side="source",
    )
    target_checks = _annotate_native_weights(
        intervals=intervals,
        endpoint=target,
        side="target",
    )
    global_weights = [
        math.prod(int(item["dyadic"]) for item in intervals[:index])
        * math.prod(
            int(item["ternary"]) for item in intervals[index + 1 :]
        )
        for index in range(len(intervals))
    ]
    dense_holonomy_lhs = delta_response[common_boundaries[0]]
    dense_holonomy_rhs = sum(
        weight * int(interval["delta_dense_theta"])
        for weight, interval in zip(global_weights, intervals, strict=True)
    )
    peeled_holonomy_lhs = delta_peeled_response[common_boundaries[0]]
    peeled_holonomy_rhs = sum(
        weight * int(interval["delta_peeled_theta"])
        for weight, interval in zip(global_weights, intervals, strict=True)
    )
    dense_holonomy_valid = dense_holonomy_lhs == dense_holonomy_rhs
    peeled_holonomy_valid = peeled_holonomy_lhs == peeled_holonomy_rhs
    if not dense_holonomy_valid or not peeled_holonomy_valid:
        raise ProbeInvariantError("full-lap exchange holonomy failed")
    correction_valid = all(
        bool(interval["top_indicator_correction_valid"])
        for interval in intervals
    )
    weighted_valid = all(
        bool(check["reconstruction_valid"])
        for check in (*source_checks, *target_checks)
    )
    if source.integral_scope == target.integral_scope == (
        "applicable_integral_response"
    ):
        integral_scope = "applicable_integral_endpoints"
    else:
        integral_scope = "N/A_nonintegral_endpoint"
    return {
        "return_scope": "applicable_positive_endpoints",
        "partition_edit_type": partition_type,
        "boundaries_removed": removed,
        "boundaries_added": added,
        "common_boundaries": common_boundaries,
        "intervals": intervals,
        "native_refinement_checks": [*source_checks, *target_checks],
        "dense_holonomy_lhs": dense_holonomy_lhs,
        "dense_holonomy_rhs": dense_holonomy_rhs,
        "dense_holonomy_valid": dense_holonomy_valid,
        "peeled_holonomy_lhs": peeled_holonomy_lhs,
        "peeled_holonomy_rhs": peeled_holonomy_rhs,
        "peeled_holonomy_valid": peeled_holonomy_valid,
        "top_indicator_correction_valid": correction_valid,
        "weighted_native_refinement_valid": weighted_valid,
        "integral_annotation_scope": integral_scope,
        "validation_ok": (
            dense_holonomy_valid
            and peeled_holonomy_valid
            and correction_valid
            and weighted_valid
        ),
    }


def _height_tag(source_height: int, target_height: int) -> str:
    if target_height == source_height:
        return "fixed_height"
    if target_height > source_height:
        return "height_up"
    return "height_down"


def _cyclic_support_span(support: Sequence[int], *, period: int) -> int:
    points = tuple(sorted(set(int(value) for value in support)))
    if not points:
        return 0
    empty_gaps = tuple(
        (points[(index + 1) % len(points)] - point - 1) % period
        for index, point in enumerate(points)
    )
    return period - max(empty_gaps)


def _edge_facts(
    *,
    row: RowSpec,
    source: Endpoint,
    target: Endpoint,
) -> dict[str, object]:
    delta_levels = tuple(
        right - left
        for left, right in zip(source.levels, target.levels, strict=True)
    )
    delta_source = tuple(
        right - left
        for left, right in zip(source.source, target.source, strict=True)
    )
    delta_response = tuple(
        right - left
        for left, right in zip(source.response, target.response, strict=True)
    )
    charge = (target.residue - source.residue) % row.denominator
    if (
        response_numerators(row.increments, delta_source) != delta_response
        or apply_bridge(row.increments, delta_response)
        != tuple(row.denominator * value for value in delta_source)
    ):
        raise ProbeInvariantError("edge delta failed exact bridge response")
    neutral = charge == 0
    divisible = all(
        value % row.denominator == 0 for value in delta_response
    )
    if neutral != divisible:
        raise ProbeInvariantError("edge charge/integrality equivalence failed")
    integral_response = (
        tuple(value // row.denominator for value in delta_response)
        if neutral
        else None
    )
    support = tuple(
        phase for phase, value in enumerate(delta_source) if value
    )
    return {
        "delta_levels": delta_levels,
        "delta_source": delta_source,
        "delta_response": delta_response,
        "charge": charge,
        "charge_order": class_order(row.denominator, charge),
        "neutral": neutral,
        "integral_response": integral_response,
        "support_mask": sum(1 << phase for phase in support),
        "support_cardinality": len(support),
        "support_span": _cyclic_support_span(support, period=row.u),
        "source_height": source.height,
        "target_height": target.height,
        "height_delta": target.height - source.height,
        "height_tag": _height_tag(source.height, target.height),
    }


def _stored_edge_facts_valid(
    *,
    record: sqlite3.Row,
    facts: dict[str, object],
    rooted: bool,
) -> bool:
    source_height_field = "source_height" if rooted else "left_height"
    target_height_field = "target_height" if rooted else "right_height"
    valid = (
        _decode_vector(record["delta_source"], field="edge.delta_source")
        == facts["delta_source"]
        and _decode_vector(
            record["delta_response_numerators"],
            field="edge.delta_response_numerators",
        )
        == facts["delta_response"]
        and int(record["charge"]) == facts["charge"]
        and int(record["charge_order"]) == facts["charge_order"]
        and bool(record["neutral"]) == facts["neutral"]
        and _decode_optional_vector(
            record["integral_response"],
            field="edge.integral_response",
        )
        == facts["integral_response"]
        and int(record["support_mask"]) == facts["support_mask"]
        and int(record["support_cardinality"]) == facts["support_cardinality"]
        and int(record["support_span"]) == facts["support_span"]
        and int(record[source_height_field]) == facts["source_height"]
        and int(record[target_height_field]) == facts["target_height"]
        and int(record["height_delta"]) == facts["height_delta"]
        and str(record["height_tag"]) == facts["height_tag"]
        and int(record["response_valid"]) == 1
        and int(record["charge_valid"]) == 1
        and int(record["integral_equivalence_valid"]) == 1
        and int(record["all_valid"]) == 1
    )
    if rooted:
        return valid
    return (
        valid
        and _decode_vector(
            record["delta_levels"],
            field="normalized_edges.delta_levels",
        )
        == facts["delta_levels"]
        and int(record["source_formula_valid"]) == 1
    )


def _accepted_attempt_links_valid(
    *,
    m4c: sqlite3.Connection,
    record: sqlite3.Row,
    row: RowSpec,
    source: Endpoint,
    target: Endpoint,
) -> bool:
    attempts = tuple(
        m4c.execute(
            """
            SELECT * FROM edit_attempts
            WHERE normalized_edge_id = ? AND accepted = 1
            ORDER BY source_vertex_id
            """,
            (int(record["edge_id"]),),
        )
    )
    if len(attempts) != 2:
        return False
    endpoint_by_id = {
        source.input_vertex_id: source,
        target.input_vertex_id: target,
    }
    expected_targets = {
        source.input_vertex_id: target,
        target.input_vertex_id: source,
    }
    for attempt in attempts:
        start = endpoint_by_id.get(int(attempt["source_vertex_id"]))
        if start is None:
            return False
        stop = expected_targets[start.input_vertex_id]
        phase = int(attempt["phase"])
        sign = int(attempt["sign"])
        classification = classify_edit(
            start.levels,
            row.increments,
            phase,
            sign,
        )
        formal_charge = (
            stop.residue - start.residue
        ) % row.denominator
        if not (
            tuple(classification["target"]) == stop.levels
            and int(classification["mathematically_accepted"]) == 1
            and int(attempt["target_vertex_id"]) == stop.input_vertex_id
            and _decode_vector(
                attempt["target_levels"],
                field="accepted_attempt.target_levels",
            )
            == stop.levels
            and _decode_vector(
                attempt["formal_target_source"],
                field="accepted_attempt.formal_target_source",
            )
            == stop.source
            and int(attempt["formal_target_residue"]) == stop.residue
            and int(attempt["formal_charge"]) == formal_charge
            and int(attempt["outside_box_lower"])
            == int(classification["outside_box_lower"])
            and int(attempt["outside_box_upper"])
            == int(classification["outside_box_upper"])
            and int(attempt["normalization_lost"])
            == int(classification["normalization_lost"])
            and int(attempt["incoming_legality_failed"])
            == int(classification["incoming_legality_failed"])
            and int(attempt["outgoing_legality_failed"])
            == int(classification["outgoing_legality_failed"])
            and int(attempt["target_membership_missing"]) == 0
            and attempt["first_failure"] is None
            and int(attempt["normalized_edge_id"]) == int(record["edge_id"])
        ):
            return False
    return True


def _root_origin_link_valid(
    *,
    m4c: sqlite3.Connection,
    normalized_vertex_id: int,
    root_vertex_id: int,
    root_shift: int,
    inverse_phase: int,
) -> bool:
    origin = m4c.execute(
        """
        SELECT * FROM root_origin_maps
        WHERE normalized_vertex_id = ?
        """,
        (normalized_vertex_id,),
    ).fetchone()
    if origin is None:
        return False
    root = m4c.execute(
        """
        SELECT origin_count FROM rooted_vertices
        WHERE root_vertex_id = ?
        """,
        (root_vertex_id,),
    ).fetchone()
    if root is None:
        return False
    origin_count = int(
        m4c.execute(
            """
            SELECT COUNT(*) FROM root_origin_maps
            WHERE root_vertex_id = ?
            """,
            (root_vertex_id,),
        ).fetchone()[0]
    )
    return (
        int(origin["root_vertex_id"]) == root_vertex_id
        and int(origin["root_shift"]) == root_shift
        and int(origin["inverse_phase"]) == inverse_phase
        and int(origin["physical_reroot_unit"]) > 0
        and int(origin["inverse_reconstruction_valid"]) == 1
        and int(origin["physical_transport_valid"]) == 1
        and int(root["origin_count"]) == origin_count
    )


def _validate_m4b_edge(
    *,
    record: sqlite3.Row,
    row: RowSpec,
    source: Endpoint,
    target: Endpoint,
) -> dict[str, object]:
    payload = json.loads(str(record["payload"]))
    if not isinstance(payload, dict):
        raise ValueError("M4b edge payload is not an object")
    delta_source = tuple(
        right - left
        for left, right in zip(source.source, target.source, strict=True)
    )
    delta_response = tuple(
        right - left
        for left, right in zip(source.response, target.response, strict=True)
    )
    valid = (
        int(record["validation_ok"]) == 1
        and tuple(payload.get("source_levels", ())) == source.levels
        and tuple(payload.get("target_levels", ())) == target.levels
        and tuple(payload.get("source", ())) == source.source
        and tuple(payload.get("target_source", ())) == target.source
        and tuple(payload.get("normalized_source_delta", ())) == delta_source
        and tuple(payload.get("source_response_numerators", ()))
        == source.response
        and tuple(payload.get("target_response_numerators", ()))
        == target.response
        and tuple(payload.get("response_delta_numerators", ()))
        == delta_response
        and int(payload.get("source_class_residue", -1)) == source.residue
        and int(payload.get("target_class_residue", -1)) == target.residue
        and int(payload.get("edge_charge_residue", -1))
        == (target.residue - source.residue) % row.denominator
        and tuple(payload.get("source_top_entrances", ()))
        == source.boundaries
        and tuple(payload.get("target_top_entrances", ()))
        == target.boundaries
        and bool(payload.get("validation_ok"))
    )
    if not valid:
        raise ProbeInvariantError(
            f"M4b edge {record['edge_id']} failed independent reconstruction"
        )
    return {
        "height_threshold": int(record["height_threshold"]),
        "top_edit_type": str(record["top_edit_type"]),
        "m4b_payload": payload,
    }


def _validate_m4c_edge(
    *,
    m4c: sqlite3.Connection,
    record: sqlite3.Row,
    row: RowSpec,
    source: Endpoint,
    target: Endpoint,
    rooted: bool,
) -> dict[str, object]:
    facts = _edge_facts(
        row=row,
        source=source,
        target=target,
    )
    valid = _stored_edge_facts_valid(
        record=record,
        facts=facts,
        rooted=rooted,
    ) and int(record["row_id"]) == row.m4c_row_id
    if not rooted:
        changed = tuple(
            phase
            for phase, value in enumerate(facts["delta_levels"])
            if value
        )
        phase = int(record["edited_phase"])
        sign = int(record["sign_left_to_right"])
        classification = classify_edit(
            source.levels,
            row.increments,
            phase,
            sign,
        )
        valid = valid and (
            int(record["left_vertex_id"]) == source.input_vertex_id
            and int(record["right_vertex_id"]) == target.input_vertex_id
            and source.input_vertex_id < target.input_vertex_id
            and len(changed) == 1
            and phase == changed[0]
            and sign == facts["delta_levels"][phase]
            and abs(sign) == 1
            and tuple(classification["target"]) == target.levels
            and int(classification["mathematically_accepted"]) == 1
            and _accepted_attempt_links_valid(
                m4c=m4c,
                record=record,
                row=row,
                source=source,
                target=target,
            )
        )
        if not valid:
            raise ProbeInvariantError(
                f"M4c normalized edge {record['edge_id']} "
                "failed independent provenance reconstruction"
            )
        return {
            "edited_phase": phase,
            "sign_left_to_right": sign,
            "height_tag": facts["height_tag"],
            "neutral": facts["neutral"],
        }

    normalized_edge_id = int(record["normalized_edge_id"])
    normalized_edge = m4c.execute(
        "SELECT * FROM normalized_edges WHERE edge_id = ?",
        (normalized_edge_id,),
    ).fetchone()
    source_normalized_id = int(record["source_normalized_vertex_id"])
    target_normalized_id = int(record["target_normalized_vertex_id"])
    source_root_id = int(record["source_root_id"])
    target_root_id = int(record["target_root_id"])
    source_shift = int(record["source_root_shift"])
    target_shift = int(record["target_root_shift"])
    source_inverse = int(record["source_inverse_phase"])
    target_inverse = int(record["target_inverse_phase"])
    root_pair = tuple(sorted((source_root_id, target_root_id)))
    parallel_key = f"{row.n}:{row.u}:{root_pair[0]}:{root_pair[1]}"
    parallel_multiplicity = int(
        m4c.execute(
            """
            SELECT COUNT(*) FROM rooted_edges
            WHERE parallel_key = ?
            """,
            (parallel_key,),
        ).fetchone()[0]
    )
    valid = valid and normalized_edge is not None
    if normalized_edge is not None:
        valid = valid and (
            int(record["rooted_edge_id"]) == normalized_edge_id
            and int(normalized_edge["row_id"]) == row.m4c_row_id
            and int(normalized_edge["left_vertex_id"])
            == source_normalized_id
            and int(normalized_edge["right_vertex_id"])
            == target_normalized_id
        )
    valid = valid and (
        source_root_id == source.input_vertex_id
        and target_root_id == target.input_vertex_id
        and str(record["edge_semantics"])
        == "image_of_normalized_cell_edge"
        and bool(record["self_loop"]) == (source_root_id == target_root_id)
        and str(record["parallel_key"]) == parallel_key
        and int(record["parallel_multiplicity"])
        == parallel_multiplicity
        and _root_origin_link_valid(
            m4c=m4c,
            normalized_vertex_id=source_normalized_id,
            root_vertex_id=source_root_id,
            root_shift=source_shift,
            inverse_phase=source_inverse,
        )
        and _root_origin_link_valid(
            m4c=m4c,
            normalized_vertex_id=target_normalized_id,
            root_vertex_id=target_root_id,
            root_shift=target_shift,
            inverse_phase=target_inverse,
        )
    )
    if not valid:
        raise ProbeInvariantError(
            f"M4c rooted edge {record['rooted_edge_id']} "
            "failed independent provenance reconstruction"
        )
    return {
        "normalized_edge_id": normalized_edge_id,
        "source_normalized_vertex_id": source_normalized_id,
        "target_normalized_vertex_id": target_normalized_id,
        "source_root_shift": source_shift,
        "target_root_shift": target_shift,
        "source_inverse_phase": source_inverse,
        "target_inverse_phase": target_inverse,
        "edge_semantics": "image_of_normalized_cell_edge",
        "self_loop": source_root_id == target_root_id,
        "parallel_key": parallel_key,
        "parallel_multiplicity": parallel_multiplicity,
    }


def _insert_accepted_transition(
    *,
    output: sqlite3.Connection,
    namespace: str,
    input_transition_id: int,
    row: RowSpec,
    source: Endpoint,
    target: Endpoint,
    provenance: dict[str, object],
) -> dict[str, object]:
    analysis = analyze_transition(source, target)
    cursor = output.execute(
        """
        INSERT INTO transitions (
            namespace, input_object_kind, input_transition_id, row_id,
            transition_status, source_endpoint_id, target_endpoint_id,
            source_input_vertex_id, target_input_vertex_id, return_scope,
            partition_edit_type, boundaries_removed, boundaries_added,
            common_boundaries, refinement_interval_count,
            dense_holonomy_lhs, dense_holonomy_rhs,
            dense_holonomy_valid, peeled_holonomy_lhs,
            peeled_holonomy_rhs, peeled_holonomy_valid,
            top_indicator_correction_valid,
            weighted_native_refinement_valid, integral_annotation_scope,
            validation_ok, payload
        ) VALUES (
            ?, 'accepted_edge', ?, ?, 'accepted', ?, ?, ?, ?, ?, ?, ?, ?,
            ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, '{}'
        )
        """,
        (
            namespace,
            input_transition_id,
            row.row_id,
            source.endpoint_id,
            target.endpoint_id,
            source.input_vertex_id,
            target.input_vertex_id,
            analysis["return_scope"],
            analysis["partition_edit_type"],
            _encoded(analysis["boundaries_removed"]),
            _encoded(analysis["boundaries_added"]),
            (
                _encoded(analysis["common_boundaries"])
                if analysis["common_boundaries"] is not None
                else None
            ),
            len(analysis["intervals"])
            if analysis["return_scope"] == "applicable_positive_endpoints"
            else None,
            (
                str(analysis["dense_holonomy_lhs"])
                if analysis["dense_holonomy_lhs"] is not None
                else None
            ),
            (
                str(analysis["dense_holonomy_rhs"])
                if analysis["dense_holonomy_rhs"] is not None
                else None
            ),
            (
                int(bool(analysis["dense_holonomy_valid"]))
                if analysis["dense_holonomy_valid"] is not None
                else None
            ),
            (
                str(analysis["peeled_holonomy_lhs"])
                if analysis["peeled_holonomy_lhs"] is not None
                else None
            ),
            (
                str(analysis["peeled_holonomy_rhs"])
                if analysis["peeled_holonomy_rhs"] is not None
                else None
            ),
            (
                int(bool(analysis["peeled_holonomy_valid"]))
                if analysis["peeled_holonomy_valid"] is not None
                else None
            ),
            (
                int(bool(analysis["top_indicator_correction_valid"]))
                if analysis["top_indicator_correction_valid"] is not None
                else None
            ),
            (
                int(bool(analysis["weighted_native_refinement_valid"]))
                if analysis["weighted_native_refinement_valid"] is not None
                else None
            ),
            analysis["integral_annotation_scope"],
            int(bool(analysis["validation_ok"])),
        ),
    )
    transition_id = int(cursor.lastrowid)
    for interval in analysis["intervals"]:
        output.execute(
            """
            INSERT INTO refinement_intervals (
                transition_id, interval_index, start_phase, stop_phase,
                length, phases, dyadic, ternary,
                source_native_arc_index, target_native_arc_index,
                source_prefix_dyadic, source_suffix_ternary,
                source_refinement_weight, target_prefix_dyadic,
                target_suffix_ternary, target_refinement_weight,
                source_dense_theta, target_dense_theta,
                delta_dense_theta, source_dense_lhs, target_dense_lhs,
                delta_response_start_numerator,
                delta_response_stop_numerator, dense_exchange_lhs,
                dense_exchange_rhs, dense_contraction_valid,
                source_top_start, source_top_stop, target_top_start,
                target_top_stop, top_boundary_term,
                source_peeled_theta, target_peeled_theta,
                delta_peeled_theta, delta_peeled_start_numerator,
                delta_peeled_stop_numerator, peeled_exchange_lhs,
                peeled_exchange_rhs, peeled_contraction_valid,
                top_indicator_correction_valid, all_valid
            ) VALUES (
                ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?,
                ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?,
                ?, ?, ?
            )
            """,
            (
                transition_id,
                interval["interval_index"],
                interval["start"],
                interval["stop"],
                interval["length"],
                _encoded(interval["phases"]),
                interval["dyadic"],
                interval["ternary"],
                interval["source_native_arc_index"],
                interval["target_native_arc_index"],
                str(interval["source_prefix_dyadic"]),
                str(interval["source_suffix_ternary"]),
                str(interval["source_refinement_weight"]),
                str(interval["target_prefix_dyadic"]),
                str(interval["target_suffix_ternary"]),
                str(interval["target_refinement_weight"]),
                str(interval["source_dense_theta"]),
                str(interval["target_dense_theta"]),
                str(interval["delta_dense_theta"]),
                str(interval["source_dense_lhs"]),
                str(interval["target_dense_lhs"]),
                str(interval["delta_response_start_numerator"]),
                str(interval["delta_response_stop_numerator"]),
                str(interval["dense_exchange_lhs"]),
                str(interval["dense_exchange_rhs"]),
                int(bool(interval["dense_contraction_valid"])),
                interval["source_top_start"],
                interval["source_top_stop"],
                interval["target_top_start"],
                interval["target_top_stop"],
                str(interval["top_boundary_term"]),
                str(interval["source_peeled_theta"]),
                str(interval["target_peeled_theta"]),
                str(interval["delta_peeled_theta"]),
                str(interval["delta_peeled_start_numerator"]),
                str(interval["delta_peeled_stop_numerator"]),
                str(interval["peeled_exchange_lhs"]),
                str(interval["peeled_exchange_rhs"]),
                int(bool(interval["peeled_contraction_valid"])),
                int(bool(interval["top_indicator_correction_valid"])),
                int(bool(interval["all_valid"])),
            ),
        )
    for check in analysis["native_refinement_checks"]:
        output.execute(
            """
            INSERT INTO native_refinement_checks (
                transition_id, endpoint_side, native_arc_index,
                segment_count, composed_dyadic, native_dyadic,
                composed_ternary, native_ternary, weighted_dense_theta,
                native_dense_theta, weighted_peeled_theta,
                native_peeled_theta, reconstruction_valid
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                transition_id,
                check["endpoint_side"],
                check["native_arc_index"],
                check["segment_count"],
                str(check["composed_dyadic"]),
                str(check["native_dyadic"]),
                str(check["composed_ternary"]),
                str(check["native_ternary"]),
                str(check["weighted_dense_theta"]),
                str(check["native_dense_theta"]),
                str(check["weighted_peeled_theta"]),
                str(check["native_peeled_theta"]),
                int(bool(check["reconstruction_valid"])),
            ),
        )
    record = {
        "transition_id": transition_id,
        "namespace": namespace,
        "input_object_kind": "accepted_edge",
        "input_transition_id": input_transition_id,
        "n": row.n,
        "u": row.u,
        "transition_status": "accepted",
        "source_endpoint_id": source.endpoint_id,
        "target_endpoint_id": target.endpoint_id,
        "source_input_vertex_id": source.input_vertex_id,
        "target_input_vertex_id": target.input_vertex_id,
        "provenance": provenance,
        **analysis,
    }
    output.execute(
        "UPDATE transitions SET payload = ? WHERE transition_id = ?",
        (_json(record), transition_id),
    )
    if not analysis["validation_ok"]:
        raise ProbeInvariantError(
            f"accepted transition {transition_id} failed validation"
        )
    return record


def _insert_rejected_attempt(
    *,
    output: sqlite3.Connection,
    record: sqlite3.Row,
    row: RowSpec,
    source: Endpoint,
    normalized_lookup: dict[Vector, Endpoint],
) -> dict[str, object]:
    phase = int(record["phase"])
    sign = int(record["sign"])
    classification = classify_edit(
        source.levels,
        row.increments,
        phase,
        sign,
    )
    target_levels = tuple(classification["target"])
    formal_source = profile_source(target_levels)
    formal_residue = (
        sum(
            weight * value
            for weight, value in zip(row.weights, formal_source, strict=True)
        )
        % row.denominator
    )
    formal_charge = (formal_residue - source.residue) % row.denominator
    target_missing = int(
        bool(classification["mathematically_accepted"])
        and target_levels not in normalized_lookup
    )
    first_failure = classification["first_failure"]
    if target_missing:
        first_failure = "target_membership_missing"
    valid = (
        int(record["accepted"]) == 0
        and _decode_vector(
            record["target_levels"],
            field="edit_attempts.target_levels",
        )
        == target_levels
        and _decode_vector(
            record["formal_target_source"],
            field="edit_attempts.formal_target_source",
        )
        == formal_source
        and int(record["formal_target_residue"]) == formal_residue
        and int(record["formal_charge"]) == formal_charge
        and int(record["outside_box_lower"])
        == int(classification["outside_box_lower"])
        and int(record["outside_box_upper"])
        == int(classification["outside_box_upper"])
        and int(record["normalization_lost"])
        == int(classification["normalization_lost"])
        and int(record["incoming_legality_failed"])
        == int(classification["incoming_legality_failed"])
        and int(record["outgoing_legality_failed"])
        == int(classification["outgoing_legality_failed"])
        and int(record["target_membership_missing"]) == target_missing
        and record["first_failure"] == first_failure
        and record["target_vertex_id"] is None
        and record["normalized_edge_id"] is None
    )
    if not valid:
        raise ProbeInvariantError(
            f"M4c rejected attempt {record['attempt_id']} failed reconstruction"
        )
    cursor = output.execute(
        """
        INSERT INTO transitions (
            namespace, input_object_kind, input_transition_id, row_id,
            transition_status, source_endpoint_id, target_endpoint_id,
            source_input_vertex_id, target_input_vertex_id, return_scope,
            partition_edit_type, boundaries_removed, boundaries_added,
            common_boundaries, refinement_interval_count,
            dense_holonomy_lhs, dense_holonomy_rhs,
            dense_holonomy_valid, peeled_holonomy_lhs,
            peeled_holonomy_rhs, peeled_holonomy_valid,
            top_indicator_correction_valid,
            weighted_native_refinement_valid, integral_annotation_scope,
            validation_ok, payload
        ) VALUES (
            ?, 'rejected_edit_attempt', ?, ?, 'rejected', ?, NULL, ?,
            NULL, 'rejected_before_endpoint_pair',
            'rejected_before_endpoint_pair', NULL, NULL, NULL, NULL,
            NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL,
            'N/A_rejected_transition', 1, '{}'
        )
        """,
        (
            NORMALIZED_NAMESPACE,
            int(record["attempt_id"]),
            row.row_id,
            source.endpoint_id,
            source.input_vertex_id,
        ),
    )
    transition_id = int(cursor.lastrowid)
    payload = {
        "transition_id": transition_id,
        "namespace": NORMALIZED_NAMESPACE,
        "input_object_kind": "rejected_edit_attempt",
        "input_transition_id": int(record["attempt_id"]),
        "n": row.n,
        "u": row.u,
        "transition_status": "rejected",
        "source_endpoint_id": source.endpoint_id,
        "source_input_vertex_id": source.input_vertex_id,
        "phase": phase,
        "sign": sign,
        "formal_target_levels": target_levels,
        "formal_target_source": formal_source,
        "formal_target_residue": formal_residue,
        "formal_charge": formal_charge,
        "outside_box_lower": classification["outside_box_lower"],
        "outside_box_upper": classification["outside_box_upper"],
        "normalization_lost": classification["normalization_lost"],
        "incoming_legality_failed": classification[
            "incoming_legality_failed"
        ],
        "outgoing_legality_failed": classification[
            "outgoing_legality_failed"
        ],
        "target_membership_missing": target_missing,
        "first_failure": first_failure,
        "return_scope": "rejected_before_endpoint_pair",
        "rooted_analysis_scope": "N/A_unaccepted_normalized_edit",
        "integral_annotation_scope": "N/A_rejected_transition",
        "validation_ok": True,
    }
    output.execute(
        "UPDATE transitions SET payload = ? WHERE transition_id = ?",
        (_json(payload), transition_id),
    )
    return payload


def _row_csv_rows(connection: sqlite3.Connection) -> list[dict[str, object]]:
    result: list[dict[str, object]] = []
    for row in connection.execute("SELECT * FROM rows ORDER BY n, u"):
        row_id = int(row["row_id"])

        def scalar(query: str, parameters: tuple[object, ...]) -> int:
            return int(connection.execute(query, parameters).fetchone()[0])

        result.append(
            {
                "n": row["n"],
                "u": row["u"],
                "cap_endpoints": scalar(
                    """
                    SELECT COUNT(*) FROM endpoints
                    WHERE row_id = ? AND namespace = ?
                    """,
                    (row_id, CAP_NAMESPACE),
                ),
                "normalized_endpoints": scalar(
                    """
                    SELECT COUNT(*) FROM endpoints
                    WHERE row_id = ? AND namespace = ?
                    """,
                    (row_id, NORMALIZED_NAMESPACE),
                ),
                "rooted_endpoints": scalar(
                    """
                    SELECT COUNT(*) FROM endpoints
                    WHERE row_id = ? AND namespace = ?
                    """,
                    (row_id, ROOTED_NAMESPACE),
                ),
                "native_return_arcs": scalar(
                    """
                    SELECT COUNT(*) FROM native_return_arcs a
                    JOIN endpoints e ON e.endpoint_id = a.endpoint_id
                    WHERE e.row_id = ?
                    """,
                    (row_id,),
                ),
                "cap_transitions": scalar(
                    """
                    SELECT COUNT(*) FROM transitions
                    WHERE row_id = ? AND namespace = ?
                      AND transition_status = 'accepted'
                    """,
                    (row_id, CAP_NAMESPACE),
                ),
                "normalized_transitions": scalar(
                    """
                    SELECT COUNT(*) FROM transitions
                    WHERE row_id = ? AND namespace = ?
                      AND transition_status = 'accepted'
                    """,
                    (row_id, NORMALIZED_NAMESPACE),
                ),
                "rooted_transitions": scalar(
                    """
                    SELECT COUNT(*) FROM transitions
                    WHERE row_id = ? AND namespace = ?
                      AND transition_status = 'accepted'
                    """,
                    (row_id, ROOTED_NAMESPACE),
                ),
                "rejected_cell_attempts": scalar(
                    """
                    SELECT COUNT(*) FROM transitions
                    WHERE row_id = ?
                      AND input_object_kind = 'rejected_edit_attempt'
                    """,
                    (row_id,),
                ),
                "applicable_refinements": scalar(
                    """
                    SELECT COUNT(*) FROM transitions
                    WHERE row_id = ?
                      AND return_scope = 'applicable_positive_endpoints'
                    """,
                    (row_id,),
                ),
                "not_applicable_transitions": scalar(
                    """
                    SELECT COUNT(*) FROM transitions
                    WHERE row_id = ? AND return_scope LIKE 'N/A_%'
                    """,
                    (row_id,),
                ),
                "refinement_intervals": scalar(
                    """
                    SELECT COUNT(*) FROM refinement_intervals i
                    JOIN transitions t ON t.transition_id = i.transition_id
                    WHERE t.row_id = ?
                    """,
                    (row_id,),
                ),
                "validation_failures": scalar(
                    "SELECT COUNT(*) FROM failures",
                    (),
                ),
            }
        )
    return result


def _grouped_counts(
    connection: sqlite3.Connection,
    query: str,
    parameters: tuple[object, ...],
) -> dict[str, int]:
    return {
        str(record["kind"]): int(record["count"])
        for record in connection.execute(query, parameters)
    }


def _factual_summary_rows(
    connection: sqlite3.Connection,
) -> list[dict[str, object]]:
    facts: list[dict[str, object]] = []
    for row in connection.execute("SELECT * FROM rows ORDER BY n, u"):
        row_id = int(row["row_id"])
        endpoint_counts = _grouped_counts(
            connection,
            """
            SELECT namespace AS kind, COUNT(*) AS count
            FROM endpoints WHERE row_id = ? GROUP BY namespace
            ORDER BY namespace
            """,
            (row_id,),
        )
        endpoint_integral_scopes = _grouped_counts(
            connection,
            """
            SELECT integral_scope AS kind, COUNT(*) AS count
            FROM endpoints WHERE row_id = ? GROUP BY integral_scope
            ORDER BY integral_scope
            """,
            (row_id,),
        )
        native_arcs = int(
            connection.execute(
                """
                SELECT COUNT(*) FROM native_return_arcs a
                JOIN endpoints e ON e.endpoint_id = a.endpoint_id
                WHERE e.row_id = ?
                """,
                (row_id,),
            ).fetchone()[0]
        )
        rejected_attempts = int(
            connection.execute(
                """
                SELECT COUNT(*) FROM transitions
                WHERE row_id = ?
                  AND input_object_kind = 'rejected_edit_attempt'
                """,
                (row_id,),
            ).fetchone()[0]
        )
        namespace_facts: dict[str, object] = {}
        for namespace in NAMESPACES:
            accepted = int(
                connection.execute(
                    """
                    SELECT COUNT(*) FROM transitions
                    WHERE row_id = ? AND namespace = ?
                      AND transition_status = 'accepted'
                    """,
                    (row_id, namespace),
                ).fetchone()[0]
            )
            applicable = int(
                connection.execute(
                    """
                    SELECT COUNT(*) FROM transitions
                    WHERE row_id = ? AND namespace = ?
                      AND transition_status = 'accepted'
                      AND return_scope = 'applicable_positive_endpoints'
                    """,
                    (row_id, namespace),
                ).fetchone()[0]
            )
            not_applicable = int(
                connection.execute(
                    """
                    SELECT COUNT(*) FROM transitions
                    WHERE row_id = ? AND namespace = ?
                      AND transition_status = 'accepted'
                      AND return_scope LIKE 'N/A_%'
                    """,
                    (row_id, namespace),
                ).fetchone()[0]
            )
            intervals = int(
                connection.execute(
                    """
                    SELECT COUNT(*) FROM refinement_intervals i
                    JOIN transitions t
                      ON t.transition_id = i.transition_id
                    WHERE t.row_id = ? AND t.namespace = ?
                      AND t.transition_status = 'accepted'
                    """,
                    (row_id, namespace),
                ).fetchone()[0]
            )
            edit_types = _grouped_counts(
                connection,
                """
                SELECT partition_edit_type AS kind, COUNT(*) AS count
                FROM transitions
                WHERE row_id = ? AND namespace = ?
                  AND transition_status = 'accepted'
                GROUP BY partition_edit_type
                ORDER BY partition_edit_type
                """,
                (row_id, namespace),
            )
            return_scopes = _grouped_counts(
                connection,
                """
                SELECT return_scope AS kind, COUNT(*) AS count
                FROM transitions
                WHERE row_id = ? AND namespace = ?
                  AND transition_status = 'accepted'
                GROUP BY return_scope
                ORDER BY return_scope
                """,
                (row_id, namespace),
            )
            integral_scopes = _grouped_counts(
                connection,
                """
                SELECT integral_annotation_scope AS kind, COUNT(*) AS count
                FROM transitions
                WHERE row_id = ? AND namespace = ?
                  AND transition_status = 'accepted'
                GROUP BY integral_annotation_scope
                ORDER BY integral_annotation_scope
                """,
                (row_id, namespace),
            )
            namespace_facts[namespace] = {
                "accepted_transitions": accepted,
                "applicable_positive_refinements": applicable,
                "not_applicable_transitions": not_applicable,
                "refinement_intervals": intervals,
                "partition_edit_types": edit_types,
                "return_scopes": return_scopes,
                "integral_annotation_scopes": integral_scopes,
            }
        facts.append(
            {
                "n": int(row["n"]),
                "u": int(row["u"]),
                "endpoints": endpoint_counts,
                "endpoint_integral_scopes": endpoint_integral_scopes,
                "native_return_arcs": native_arcs,
                "rejected_cell_attempts": rejected_attempts,
                "namespaces": namespace_facts,
            }
        )
    return facts


def _compact_counts(value: object) -> str:
    if not isinstance(value, dict) or not value:
        return "none"
    return ", ".join(
        f"`{key}`={int(count)}"
        for key, count in sorted(value.items())
    )


def _summary_tables(metadata: dict[str, object]) -> tuple[str, str]:
    endpoint_lines = [
        "| row | endpoints cap / normalized / rooted | native arcs | "
        "endpoint integral scopes | rejected cell attempts |",
        "|---|---:|---:|---|---:|",
    ]
    transition_lines = [
        "| row | namespace | accepted | positive refinements | accepted N/A "
        "| intervals | partition edit types | integral scopes |",
        "|---|---|---:|---:|---:|---:|---|---|",
    ]
    facts = metadata.get("row_facts")
    if not isinstance(facts, list):
        facts = []
    for fact in facts:
        if not isinstance(fact, dict):
            continue
        row_label = f"$({int(fact['n'])},{int(fact['u'])})$"
        endpoints = (
            fact["endpoints"]
            if isinstance(fact.get("endpoints"), dict)
            else {}
        )
        endpoint_lines.append(
            "| "
            + " | ".join(
                (
                    row_label,
                    (
                        f"{int(endpoints.get(CAP_NAMESPACE, 0))} / "
                        f"{int(endpoints.get(NORMALIZED_NAMESPACE, 0))} / "
                        f"{int(endpoints.get(ROOTED_NAMESPACE, 0))}"
                    ),
                    str(int(fact["native_return_arcs"])),
                    _compact_counts(fact.get("endpoint_integral_scopes")),
                    str(int(fact["rejected_cell_attempts"])),
                )
            )
            + " |"
        )
        namespace_facts = fact.get("namespaces")
        if not isinstance(namespace_facts, dict):
            continue
        for namespace in NAMESPACES:
            namespace_fact = namespace_facts.get(namespace)
            if not isinstance(namespace_fact, dict):
                continue
            transition_lines.append(
                "| "
                + " | ".join(
                    (
                        row_label,
                        f"`{namespace}`",
                        str(int(namespace_fact["accepted_transitions"])),
                        str(
                            int(
                                namespace_fact[
                                    "applicable_positive_refinements"
                                ]
                            )
                        ),
                        str(
                            int(
                                namespace_fact[
                                    "not_applicable_transitions"
                                ]
                            )
                        ),
                        str(int(namespace_fact["refinement_intervals"])),
                        _compact_counts(
                            namespace_fact.get("partition_edit_types")
                        ),
                        _compact_counts(
                            namespace_fact.get(
                                "integral_annotation_scopes"
                            )
                        ),
                    )
                )
                + " |"
            )
    return "\n".join(endpoint_lines), "\n".join(transition_lines)


def _summary(metadata: dict[str, object]) -> str:
    rows = ", ".join(
        f"`({int(row[0])},{int(row[1])})`"
        for row in metadata["rows"]  # type: ignore[index]
    )
    endpoint_table, transition_table = _summary_tables(metadata)
    return f"""# CTF M4d First-Return Refinement Pilot

Date: {metadata["date"]}
Status: {metadata["status"]}

- rows: {rows}
- endpoint records: `{metadata["endpoints"]}`
- native positive-height return arcs: `{metadata["native_return_arcs"]}`
- accepted cap-deletion transitions: `{metadata["cap_transitions"]}`
- accepted normalized-cell transitions: `{metadata["normalized_transitions"]}`
- accepted rooted-cell transitions: `{metadata["rooted_transitions"]}`
- rejected normalized-cell attempts: `{metadata["rejected_cell_attempts"]}`
- applicable positive-to-positive refinements: `{metadata["applicable_refinements"]}`
- typed N/A accepted transitions: `{metadata["not_applicable_transitions"]}`
- common-refinement intervals: `{metadata["refinement_intervals"]}`
- validation failures: `{metadata["validation_failures"]}`
- runtime warning crossed: `{metadata.get("runtime_warning", False)}`
- runtime warning threshold: `{metadata["runtime_warning_threshold_seconds"]}` seconds
- output-size warning crossed: `{metadata.get("output_warning", False)}`
- output-size warning threshold: `{metadata["output_warning_threshold_bytes"]}` bytes
- output-byte accounting: `{metadata["output_bytes_scope"]["definition"]}`
- SQLite: [`{Path(str(metadata["database_path"])).name}`]({Path(str(metadata["database_path"])).name})
- transition stream: [`{Path(str(metadata["transition_jsonl_path"])).name}`]\
({Path(str(metadata["transition_jsonl_path"])).name})
- failure stream: [`{Path(str(metadata["failure_jsonl_path"])).name}`]({Path(str(metadata["failure_jsonl_path"])).name})
- row table: [`{Path(str(metadata["row_csv_path"])).name}`]({Path(str(metadata["row_csv_path"])).name})
- metadata: [`{Path(str(metadata["metadata_path"])).name}`]({Path(str(metadata["metadata_path"])).name})
- log: [`{Path(str(metadata["log_path"])).name}`]({Path(str(metadata["log_path"])).name})
- launcher: [`{Path(str(metadata["launcher_path"])).name}`]({Path(str(metadata["launcher_path"])).name})
- executable command: `{metadata["executable_command"]}`
- detached session: `{metadata["session_name"]}`
- detached launch: `{metadata["screen_launch_command"]}`
- status check: `{metadata["screen_status_command"]}`
- log tail: `{metadata["log_tail_command"]}`
- recorded invocation: `{metadata["command"]}`

## Endpoint census

{endpoint_table}

## Transition and common-refinement census

{transition_table}

The three input transition namespaces remain distinct. Positive endpoint
return arcs, weighted common refinements, dense exchange holonomy,
top-indicator peeled corrections, and rational divided closure are
independently reconstructed. Rejected attempts and height-zero cases remain
typed, and integral adjacent-congruence fields are NULL with an explicit N/A
scope whenever the integral hypotheses are absent. Proper block CRT windows
remain explicitly unevaluated. No motif dictionary is extracted.
"""


def _hard_gates(  # noqa: C901
    *,
    output: sqlite3.Connection,
    m4b: sqlite3.Connection,
    m4c: sqlite3.Connection,
    rows: dict[tuple[int, int], RowSpec],
    transition_jsonl_path: Path,
    transition_records_persisted: int,
    failure_jsonl_path: Path,
    failure_records_persisted: int,
) -> None:
    _require_completed_input_databases(m4b, m4c, rows=rows)
    for row in rows.values():
        input_endpoint_counts = {
            CAP_NAMESPACE: int(
                m4b.execute(
                    "SELECT COUNT(*) FROM nodes WHERE row_id = ?",
                    (row.m4b_row_id,),
                ).fetchone()[0]
            ),
            NORMALIZED_NAMESPACE: int(
                m4c.execute(
                    """
                    SELECT COUNT(*) FROM normalized_vertices
                    WHERE row_id = ?
                    """,
                    (row.m4c_row_id,),
                ).fetchone()[0]
            ),
            ROOTED_NAMESPACE: int(
                m4c.execute(
                    """
                    SELECT COUNT(*) FROM rooted_vertices
                    WHERE row_id = ?
                    """,
                    (row.m4c_row_id,),
                ).fetchone()[0]
            ),
        }
        for namespace, expected_count in input_endpoint_counts.items():
            actual_count = int(
                output.execute(
                    """
                    SELECT COUNT(*) FROM endpoints
                    WHERE row_id = ? AND namespace = ?
                    """,
                    (row.row_id, namespace),
                ).fetchone()[0]
            )
            if actual_count != expected_count:
                raise ProbeInvariantError(
                    f"{namespace} endpoint row {row.key}: "
                    f"expected={expected_count} actual={actual_count}"
                )
        input_cap_edges = int(
            m4b.execute(
                "SELECT COUNT(*) FROM edges WHERE row_id = ?",
                (row.m4b_row_id,),
            ).fetchone()[0]
        )
        input_normalized_edges = int(
            m4c.execute(
                "SELECT COUNT(*) FROM normalized_edges WHERE row_id = ?",
                (row.m4c_row_id,),
            ).fetchone()[0]
        )
        input_rooted_edges = int(
            m4c.execute(
                "SELECT COUNT(*) FROM rooted_edges WHERE row_id = ?",
                (row.m4c_row_id,),
            ).fetchone()[0]
        )
        input_rejected = int(
            m4c.execute(
                """
                SELECT COUNT(*) FROM edit_attempts
                WHERE row_id = ? AND accepted = 0
                """,
                (row.m4c_row_id,),
            ).fetchone()[0]
        )
        input_accepted_attempts = int(
            m4c.execute(
                """
                SELECT COUNT(*) FROM edit_attempts
                WHERE row_id = ? AND accepted = 1
                """,
                (row.m4c_row_id,),
            ).fetchone()[0]
        )
        if input_accepted_attempts != 2 * input_normalized_edges:
            raise ProbeInvariantError(
                f"M4c row {row.key} lost directed accepted-edge symmetry"
            )
        if input_rooted_edges != input_normalized_edges:
            raise ProbeInvariantError(
                f"M4c row {row.key} lost rooted edge occurrences"
            )
        total_attempts = int(
            m4c.execute(
                "SELECT COUNT(*) FROM edit_attempts WHERE row_id = ?",
                (row.m4c_row_id,),
            ).fetchone()[0]
        )
        if total_attempts != (
            2 * row.u * input_endpoint_counts[NORMALIZED_NAMESPACE]
        ):
            raise ProbeInvariantError(
                f"M4c row {row.key} has an incomplete directed edit census"
            )
        expected = {
            CAP_NAMESPACE: input_cap_edges,
            NORMALIZED_NAMESPACE: input_normalized_edges,
            ROOTED_NAMESPACE: input_rooted_edges,
        }
        for namespace, expected_count in expected.items():
            actual = int(
                output.execute(
                    """
                    SELECT COUNT(*) FROM transitions
                    WHERE row_id = ? AND namespace = ?
                      AND transition_status = 'accepted'
                    """,
                    (row.row_id, namespace),
                ).fetchone()[0]
            )
            if actual != expected_count:
                raise ProbeInvariantError(
                    f"{namespace} row {row.key}: "
                    f"expected={expected_count} actual={actual}"
                )
        actual_rejected = int(
            output.execute(
                """
                SELECT COUNT(*) FROM transitions
                WHERE row_id = ?
                  AND input_object_kind = 'rejected_edit_attempt'
                """,
                (row.row_id,),
            ).fetchone()[0]
        )
        if actual_rejected != input_rejected:
            raise ProbeInvariantError(
                f"rejected row {row.key}: "
                f"expected={input_rejected} actual={actual_rejected}"
            )

    checks = {
        "invalid_endpoints": """
            SELECT COUNT(*) FROM endpoints
            WHERE stored_endpoint_validation != 1
        """,
        "invalid_native_arcs": """
            SELECT COUNT(*) FROM native_return_arcs WHERE all_valid != 1
        """,
        "invalid_transitions": """
            SELECT COUNT(*) FROM transitions WHERE validation_ok != 1
        """,
        "invalid_refinement_intervals": """
            SELECT COUNT(*) FROM refinement_intervals WHERE all_valid != 1
        """,
        "invalid_native_refinements": """
            SELECT COUNT(*) FROM native_refinement_checks
            WHERE reconstruction_valid != 1
        """,
        "invalid_positive_closure": """
            SELECT COUNT(*) FROM endpoints
            WHERE height > 0 AND divided_closure_valid != 1
        """,
        "endpoint_native_arc_cardinality": """
            SELECT COUNT(*) FROM endpoints e
            WHERE e.native_arc_count != (
                SELECT COUNT(*) FROM native_return_arcs a
                WHERE a.endpoint_id = e.endpoint_id
            )
        """,
        "transition_refinement_cardinality": """
            SELECT COUNT(*) FROM transitions t
            WHERE t.return_scope = 'applicable_positive_endpoints'
              AND t.refinement_interval_count != (
                SELECT COUNT(*) FROM refinement_intervals i
                WHERE i.transition_id = t.transition_id
              )
        """,
        "untyped_height_zero_endpoint": """
            SELECT COUNT(*) FROM endpoints
            WHERE height = 0
              AND (
                return_scope != 'N/A_height_zero_endpoint'
                OR top_indicator IS NOT NULL
                OR top_support IS NOT NULL
                OR top_entrances IS NOT NULL
                OR peeled_source IS NOT NULL
                OR peeled_response_numerators IS NOT NULL
                OR peel_sign_valid IS NOT NULL
                OR native_arc_count != 0
                OR divided_product_numerator IS NOT NULL
                OR divided_product_denominator IS NOT NULL
                OR divided_closure_valid IS NOT NULL
                OR integral_scope != 'N/A_height_zero_endpoint'
                OR integral_peeled_state IS NOT NULL
                OR integral_peeled_nonnegative IS NOT NULL
                OR proper_crt_status != 'N/A_height_zero_endpoint'
              )
        """,
        "incomplete_positive_endpoint": """
            SELECT COUNT(*) FROM endpoints
            WHERE height > 0
              AND (
                return_scope != 'applicable_positive_height'
                OR top_indicator IS NULL
                OR top_support IS NULL
                OR top_entrances IS NULL
                OR peeled_source IS NULL
                OR peeled_response_numerators IS NULL
                OR peel_sign_valid != 1
                OR native_arc_count < 1
                OR divided_product_numerator IS NULL
                OR divided_product_denominator IS NULL
                OR divided_closure_valid != 1
              )
        """,
        "untyped_rejected": """
            SELECT COUNT(*) FROM transitions
            WHERE transition_status = 'rejected'
              AND (
                target_endpoint_id IS NOT NULL
                OR return_scope != 'rejected_before_endpoint_pair'
                OR refinement_interval_count IS NOT NULL
                OR dense_holonomy_lhs IS NOT NULL
                OR integral_annotation_scope != 'N/A_rejected_transition'
              )
        """,
        "untyped_height_zero": """
            SELECT COUNT(*) FROM transitions
            WHERE transition_status = 'accepted'
              AND return_scope = 'N/A_height_zero_endpoint'
              AND (
                common_boundaries IS NOT NULL
                OR refinement_interval_count IS NOT NULL
                OR dense_holonomy_lhs IS NOT NULL
                OR peeled_holonomy_lhs IS NOT NULL
                OR top_indicator_correction_valid IS NOT NULL
              )
        """,
        "leaked_integral_annotations": """
            SELECT COUNT(*) FROM endpoints
            WHERE integral_response = 0
              AND (
                integral_scope NOT LIKE 'N/A_%'
                OR integral_peeled_state IS NOT NULL
                OR integral_peeled_nonnegative IS NOT NULL
                OR proper_crt_status NOT LIKE 'N/A_%'
              )
        """,
        "incomplete_integral_annotations": """
            SELECT COUNT(*) FROM endpoints
            WHERE integral_response = 1 AND height > 0
              AND (
                integral_scope != 'applicable_integral_response'
                OR integral_peeled_state IS NULL
                OR integral_peeled_nonnegative != 1
                OR proper_crt_status
                   != 'not_evaluated_without_a_proper_window_gate'
              )
        """,
        "incomplete_integral_adjacent_congruences": """
            SELECT COUNT(*) FROM native_return_arcs a
            JOIN endpoints e ON e.endpoint_id = a.endpoint_id
            WHERE e.integral_response = 1
              AND (
                a.integral_adjacent_congruence_scope
                   != 'applicable_integral_response'
                OR a.integral_adjacent_start_state IS NULL
                OR a.integral_adjacent_stop_state IS NULL
                OR a.adjacent_congruence_left_valid != 1
                OR a.adjacent_congruence_right_valid != 1
              )
        """,
        "leaked_adjacent_congruence_annotations": """
            SELECT COUNT(*) FROM native_return_arcs
            WHERE integral_adjacent_congruence_scope LIKE 'N/A_%'
              AND (
                integral_adjacent_start_state IS NOT NULL
                OR integral_adjacent_stop_state IS NOT NULL
                OR adjacent_congruence_left_valid IS NOT NULL
                OR adjacent_congruence_right_valid IS NOT NULL
              )
        """,
        "applicable_transition_without_intervals": """
            SELECT COUNT(*) FROM transitions
            WHERE return_scope = 'applicable_positive_endpoints'
              AND (
                refinement_interval_count IS NULL
                OR refinement_interval_count < 1
                OR dense_holonomy_valid != 1
                OR peeled_holonomy_valid != 1
                OR top_indicator_correction_valid != 1
                OR weighted_native_refinement_valid != 1
              )
        """,
    }
    for name, query in checks.items():
        failures = int(output.execute(query).fetchone()[0])
        if failures:
            raise ProbeInvariantError(f"hard gate {name} failed: {failures}")
    database_transitions = int(
        output.execute("SELECT COUNT(*) FROM transitions").fetchone()[0]
    )
    jsonl_transitions = _jsonl_record_count(transition_jsonl_path)
    checkpoint = output.execute(
        """
        SELECT transitions_processed, transition_stream_records,
               failures, failure_stream_records
        FROM checkpoints WHERE checkpoint_id = 1
        """
    ).fetchone()
    if checkpoint is None:
        raise ProbeInvariantError("final transition stream lacks a checkpoint")
    checkpointed_transitions = int(checkpoint["transitions_processed"])
    checkpointed_records = int(checkpoint["transition_stream_records"])
    if len(
        {
            database_transitions,
            jsonl_transitions,
            transition_records_persisted,
            checkpointed_transitions,
            checkpointed_records,
        }
    ) != 1:
        raise ProbeInvariantError(
            "transition table, JSONL, durable counter, and checkpoint diverged: "
            f"database={database_transitions}, jsonl={jsonl_transitions}, "
            f"counter={transition_records_persisted}, "
            f"checkpoint_transitions={checkpointed_transitions}, "
            f"checkpoint_records={checkpointed_records}"
        )
    database_failures = int(
        output.execute("SELECT COUNT(*) FROM failures").fetchone()[0]
    )
    jsonl_failures = _jsonl_record_count(failure_jsonl_path)
    checkpointed_failures = int(checkpoint["failures"])
    checkpointed_failure_records = int(
        checkpoint["failure_stream_records"]
    )
    if len(
        {
            database_failures,
            jsonl_failures,
            failure_records_persisted,
            checkpointed_failures,
            checkpointed_failure_records,
        }
    ) != 1:
        raise ProbeInvariantError(
            "failure table, JSONL, durable counter, and checkpoint diverged: "
            f"database={database_failures}, jsonl={jsonl_failures}, "
            f"counter={failure_records_persisted}, "
            f"checkpoint_failures={checkpointed_failures}, "
            f"checkpoint_records={checkpointed_failure_records}"
        )


def run_probe(  # noqa: C901, PLR0915
    *,
    input_m4b_database_path: Path,
    input_m4b_metadata_path: Path,
    input_m4c_database_path: Path,
    input_m4c_metadata_path: Path,
    rows: Rows,
    output_prefix: Path,
    checkpoint_every: int,
    progress_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
) -> dict[str, object]:
    """Run the bounded M4d common-refinement pilot."""
    _validate_rows(rows)
    if checkpoint_every < 1 or progress_seconds <= 0:
        raise ValueError("checkpoint and progress intervals must be positive")
    m4b_metadata = _load_metadata(
        database_path=input_m4b_database_path,
        metadata_path=input_m4b_metadata_path,
        schema=M4B_SCHEMA,
        label="M4b",
        rows=rows,
    )
    m4c_metadata = _load_metadata(
        database_path=input_m4c_database_path,
        metadata_path=input_m4c_metadata_path,
        schema=M4C_SCHEMA,
        label="M4c",
        rows=rows,
    )
    _validate_metadata_provenance(m4b_metadata, m4c_metadata)
    m4b, m4c = _open_inputs(
        input_m4b_database_path,
        input_m4c_database_path,
    )
    try:
        row_specs = _load_rows(m4b=m4b, m4c=m4c, rows=rows)
        _require_completed_input_databases(
            m4b,
            m4c,
            rows=row_specs,
        )
        _require_metadata_database_counts(
            m4b=m4b,
            m4c=m4c,
            m4b_metadata=m4b_metadata,
            m4c_metadata=m4c_metadata,
        )
    except BaseException:
        m4b.close()
        m4c.close()
        raise

    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    database_path = output_prefix.with_name(
        output_prefix.name + "_refinement.sqlite"
    )
    transition_jsonl_path = output_prefix.with_name(
        output_prefix.name + "_transitions.jsonl"
    )
    failure_jsonl_path = output_prefix.with_name(
        output_prefix.name + "_failures.jsonl"
    )
    row_csv_path = output_prefix.with_name(output_prefix.name + "_rows.csv")
    metadata_path = output_prefix.with_name(
        output_prefix.name + "_metadata.json"
    )
    summary_path = output_prefix.with_name(
        output_prefix.name + "_summary.md"
    )
    launcher_path = output_prefix.with_name(
        "run_" + output_prefix.name + ".zsh"
    )
    rows_argument = ",".join(f"{n}:{u}" for n, u in rows)
    executable_command = shlex.join(
        (
            "uv",
            "run",
            "python",
            "tools/probe_ctf_first_return_refinement.py",
            "--input-m4b-database",
            str(input_m4b_database_path),
            "--input-m4b-metadata",
            str(input_m4b_metadata_path),
            "--input-m4c-database",
            str(input_m4c_database_path),
            "--input-m4c-metadata",
            str(input_m4c_metadata_path),
            "--rows",
            rows_argument,
            "--output-prefix",
            str(output_prefix),
            "--checkpoint-every",
            str(checkpoint_every),
            "--progress-seconds",
            str(progress_seconds),
            "--session-name",
            session_name,
            "--log-path",
            str(log_path),
        )
    )
    screen_launch_command = shlex.join(
        ("screen", "-dmS", session_name, "/bin/zsh", str(launcher_path))
    )
    screen_status_command = shlex.join(("screen", "-ls", session_name))
    log_tail_command = shlex.join(("tail", "-n", "40", str(log_path)))
    artifacts = (
        database_path,
        database_path.with_name(database_path.name + "-wal"),
        database_path.with_name(database_path.name + "-shm"),
        transition_jsonl_path,
        failure_jsonl_path,
        row_csv_path,
        metadata_path,
        summary_path,
    )
    for path in artifacts:
        if path.exists():
            m4b.close()
            m4c.close()
            raise FileExistsError(f"refusing to overwrite {path}")

    started = time.time()
    metadata: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running / partial",
        "date": time.strftime("%Y-%m-%d", time.localtime(started)),
        "rows": [list(row) for row in rows],
        "input_m4b_database_path": str(input_m4b_database_path),
        "input_m4b_database_sha256": _sha256(input_m4b_database_path),
        "input_m4b_metadata_path": str(input_m4b_metadata_path),
        "input_m4b_metadata_sha256": _sha256(input_m4b_metadata_path),
        "input_m4b_schema": m4b_metadata.get("schema_version"),
        "input_m4c_database_path": str(input_m4c_database_path),
        "input_m4c_database_sha256": _sha256(input_m4c_database_path),
        "input_m4c_metadata_path": str(input_m4c_metadata_path),
        "input_m4c_metadata_sha256": _sha256(input_m4c_metadata_path),
        "input_m4c_schema": m4c_metadata.get("schema_version"),
        "transition_namespaces": list(NAMESPACES),
        "checkpoint_every": checkpoint_every,
        "progress_seconds": progress_seconds,
        "runtime_warning_threshold_seconds": RUNTIME_WARNING_SECONDS,
        "output_warning_threshold_bytes": OUTPUT_WARNING_BYTES,
        "output_bytes_scope": {
            "definition": OUTPUT_BYTES_DEFINITION,
            "included_paths": [
                str(database_path),
                str(transition_jsonl_path),
                str(failure_jsonl_path),
                str(row_csv_path),
            ],
            "excluded": [
                "metadata",
                "summary",
                "log",
                "launcher",
                "sqlite_wal",
                "sqlite_shm",
            ],
        },
        "transitions_processed": 0,
        "transition_stream_records": 0,
        "failure_stream_records": 0,
        "endpoints": 0,
        "native_return_arcs": 0,
        "cap_transitions": 0,
        "normalized_transitions": 0,
        "rooted_transitions": 0,
        "rejected_cell_attempts": 0,
        "applicable_refinements": 0,
        "not_applicable_transitions": 0,
        "refinement_intervals": 0,
        "validation_failures": 0,
        "row_facts": [],
        "database_path": str(database_path),
        "transition_jsonl_path": str(transition_jsonl_path),
        "failure_jsonl_path": str(failure_jsonl_path),
        "row_csv_path": str(row_csv_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "log_path": str(log_path),
        "launcher_path": str(launcher_path),
        "session_name": session_name,
        "command": command,
        "executable_command": executable_command,
        "screen_launch_command": screen_launch_command,
        "screen_status_command": screen_status_command,
        "log_tail_command": log_tail_command,
        "started_unix": started,
    }

    output = sqlite3.connect(database_path)
    output.row_factory = sqlite3.Row
    output.execute("PRAGMA journal_mode=WAL")
    output.execute("PRAGMA synchronous=FULL")
    _initialize_output_database(output)
    for row in row_specs.values():
        output.execute(
            """
            INSERT INTO rows (
                row_id, n, u, denominator, increments, weights,
                m4b_row_id, m4c_row_id
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                row.row_id,
                row.n,
                row.u,
                row.denominator,
                _encoded(row.increments),
                _encoded(row.weights),
                row.m4b_row_id,
                row.m4c_row_id,
            ),
        )
    output.commit()

    transition_handle = transition_jsonl_path.open("x", encoding="utf-8")
    failure_handle = failure_jsonl_path.open("x", encoding="utf-8")
    last_progress = started
    operations_since_checkpoint = 0
    transition_records_persisted = 0
    failure_records_persisted = 0
    database_frozen = False
    requested_signal: int | None = None
    previous_signal_handlers: dict[int, object] = {}

    def refresh_metadata() -> None:
        metadata["elapsed_seconds"] = time.time() - started
        metadata["endpoints"] = int(
            output.execute("SELECT COUNT(*) FROM endpoints").fetchone()[0]
        )
        metadata["native_return_arcs"] = int(
            output.execute(
                "SELECT COUNT(*) FROM native_return_arcs"
            ).fetchone()[0]
        )
        metadata["cap_transitions"] = int(
            output.execute(
                """
                SELECT COUNT(*) FROM transitions
                WHERE namespace = ? AND transition_status = 'accepted'
                """,
                (CAP_NAMESPACE,),
            ).fetchone()[0]
        )
        metadata["normalized_transitions"] = int(
            output.execute(
                """
                SELECT COUNT(*) FROM transitions
                WHERE namespace = ? AND transition_status = 'accepted'
                """,
                (NORMALIZED_NAMESPACE,),
            ).fetchone()[0]
        )
        metadata["rooted_transitions"] = int(
            output.execute(
                """
                SELECT COUNT(*) FROM transitions
                WHERE namespace = ? AND transition_status = 'accepted'
                """,
                (ROOTED_NAMESPACE,),
            ).fetchone()[0]
        )
        metadata["rejected_cell_attempts"] = int(
            output.execute(
                """
                SELECT COUNT(*) FROM transitions
                WHERE input_object_kind = 'rejected_edit_attempt'
                """
            ).fetchone()[0]
        )
        metadata["applicable_refinements"] = int(
            output.execute(
                """
                SELECT COUNT(*) FROM transitions
                WHERE return_scope = 'applicable_positive_endpoints'
                """
            ).fetchone()[0]
        )
        metadata["not_applicable_transitions"] = int(
            output.execute(
                """
                SELECT COUNT(*) FROM transitions
                WHERE transition_status = 'accepted'
                  AND return_scope LIKE 'N/A_%'
                """
            ).fetchone()[0]
        )
        metadata["refinement_intervals"] = int(
            output.execute(
                "SELECT COUNT(*) FROM refinement_intervals"
            ).fetchone()[0]
        )
        metadata["transitions_processed"] = int(
            output.execute("SELECT COUNT(*) FROM transitions").fetchone()[0]
        )
        metadata["transition_stream_records"] = (
            transition_records_persisted
        )
        metadata["failure_stream_records"] = failure_records_persisted
        metadata["validation_failures"] = int(
            output.execute("SELECT COUNT(*) FROM failures").fetchone()[0]
        )
        metadata["row_facts"] = _factual_summary_rows(output)

    def persist_transition(
        operation,
        **operation_kwargs,
    ) -> dict[str, object]:
        nonlocal operations_since_checkpoint
        nonlocal transition_records_persisted
        offset = transition_handle.tell()
        output.execute("SAVEPOINT transition_operation")
        try:
            record = operation(**operation_kwargs)
            _append_transition_record(transition_handle, record)
            output.execute("RELEASE SAVEPOINT transition_operation")
        except BaseException:
            try:
                output.execute("ROLLBACK TO SAVEPOINT transition_operation")
                output.execute("RELEASE SAVEPOINT transition_operation")
            except sqlite3.Error:
                output.rollback()
            finally:
                _truncate_stream(transition_handle, offset)
            raise
        _after_transition_commit()
        transition_records_persisted += 1
        operations_since_checkpoint += 1
        return record

    def record_failure(kind: str, payload: dict[str, object]) -> None:
        nonlocal failure_records_persisted
        record = {"kind": kind, **payload}
        offset = failure_handle.tell()
        output.execute("SAVEPOINT failure_record")
        try:
            output.execute(
                "INSERT INTO failures (kind, payload) VALUES (?, ?)",
                (kind, _json(record)),
            )
            _append_failure_record(failure_handle, record)
            output.execute("RELEASE SAVEPOINT failure_record")
        except BaseException:
            try:
                output.execute("ROLLBACK TO SAVEPOINT failure_record")
                output.execute("RELEASE SAVEPOINT failure_record")
            except sqlite3.Error:
                output.rollback()
            finally:
                _truncate_stream(failure_handle, offset)
            raise
        failure_records_persisted += 1

    def checkpoint(*, label: str, force_print: bool = False) -> None:
        nonlocal operations_since_checkpoint, last_progress
        output.commit()
        _flush_stream(transition_handle)
        _flush_stream(failure_handle)
        refresh_metadata()
        if (
            int(metadata["transitions_processed"])
            != transition_records_persisted
        ):
            raise ProbeInvariantError(
                "transition table and durable stream counter diverged"
            )
        failure_jsonl_records = _jsonl_record_count(failure_jsonl_path)
        if len(
            {
                int(metadata["validation_failures"]),
                failure_records_persisted,
                failure_jsonl_records,
            }
        ) != 1:
            raise ProbeInvariantError(
                "failure table, JSONL, and durable stream counter diverged"
            )
        output.execute(
            """
            INSERT INTO checkpoints (
                checkpoint_id, status, transitions_processed,
                transition_stream_records, failure_stream_records,
                endpoints, native_arcs, transitions, refinement_intervals,
                failures, elapsed_seconds
            ) VALUES (1, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(checkpoint_id) DO UPDATE SET
                status=excluded.status,
                transitions_processed=excluded.transitions_processed,
                transition_stream_records=excluded.transition_stream_records,
                failure_stream_records=excluded.failure_stream_records,
                endpoints=excluded.endpoints,
                native_arcs=excluded.native_arcs,
                transitions=excluded.transitions,
                refinement_intervals=excluded.refinement_intervals,
                failures=excluded.failures,
                elapsed_seconds=excluded.elapsed_seconds
            """,
            (
                metadata["status"],
                metadata["transitions_processed"],
                metadata["transition_stream_records"],
                metadata["failure_stream_records"],
                metadata["endpoints"],
                metadata["native_return_arcs"],
                metadata["transitions_processed"],
                metadata["refinement_intervals"],
                metadata["validation_failures"],
                metadata["elapsed_seconds"],
            ),
        )
        output.commit()
        failure_checkpoint = output.execute(
            """
            SELECT failures, failure_stream_records
            FROM checkpoints WHERE checkpoint_id = 1
            """
        ).fetchone()
        if (
            failure_checkpoint is None
            or int(failure_checkpoint["failures"])
            != failure_records_persisted
            or int(failure_checkpoint["failure_stream_records"])
            != failure_records_persisted
        ):
            raise ProbeInvariantError(
                "failure checkpoint and durable stream counter diverged"
            )
        _write_csv_atomic(
            row_csv_path,
            ROW_FIELDS,
            _row_csv_rows(output),
        )
        _write_json_atomic(metadata_path, metadata)
        _write_text_atomic(summary_path, _summary(metadata))
        now = time.time()
        if force_print or now - last_progress >= progress_seconds:
            print(
                f"[{label}] transitions={metadata['transitions_processed']} "
                f"endpoints={metadata['endpoints']} "
                f"intervals={metadata['refinement_intervals']} "
                f"failures={metadata['validation_failures']} "
                f"elapsed={now - started:.1f}s",
                flush=True,
            )
            last_progress = now
        operations_since_checkpoint = 0

    def maybe_checkpoint(label: str) -> None:
        if (
            operations_since_checkpoint >= checkpoint_every
            or time.time() - last_progress >= progress_seconds
        ):
            checkpoint(label=label)

    def remember_signal(signum: int, _frame: object) -> None:
        nonlocal requested_signal
        if requested_signal is None:
            requested_signal = signum

    def raise_if_signal_requested() -> None:
        if requested_signal is not None:
            raise ProbeSignalInterruption(requested_signal)

    for handled_signal in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP):
        previous_signal_handlers[handled_signal] = signal.getsignal(
            handled_signal
        )
        signal.signal(handled_signal, remember_signal)

    try:
        checkpoint(label="start", force_print=True)
        endpoints = _load_endpoints(
            output=output,
            m4b=m4b,
            m4c=m4c,
            rows=row_specs,
        )
        _cross_validate_endpoint_languages(endpoints)
        output.commit()
        checkpoint(label="endpoints", force_print=True)

        for row in row_specs.values():
            for record in m4b.execute(
                "SELECT * FROM edges WHERE row_id = ? ORDER BY edge_id",
                (row.m4b_row_id,),
            ):
                raise_if_signal_requested()
                source = endpoints[
                    (CAP_NAMESPACE, int(record["source_node_id"]))
                ]
                target = endpoints[
                    (CAP_NAMESPACE, int(record["target_node_id"]))
                ]
                provenance = _validate_m4b_edge(
                    record=record,
                    row=row,
                    source=source,
                    target=target,
                )
                persist_transition(
                    _insert_accepted_transition,
                    output=output,
                    namespace=CAP_NAMESPACE,
                    input_transition_id=int(record["edge_id"]),
                    row=row,
                    source=source,
                    target=target,
                    provenance=provenance,
                )
                maybe_checkpoint("cap")

            for record in m4c.execute(
                """
                SELECT * FROM normalized_edges
                WHERE row_id = ? ORDER BY edge_id
                """,
                (row.m4c_row_id,),
            ):
                raise_if_signal_requested()
                source = endpoints[
                    (NORMALIZED_NAMESPACE, int(record["left_vertex_id"]))
                ]
                target = endpoints[
                    (NORMALIZED_NAMESPACE, int(record["right_vertex_id"]))
                ]
                provenance = _validate_m4c_edge(
                    m4c=m4c,
                    record=record,
                    row=row,
                    source=source,
                    target=target,
                    rooted=False,
                )
                persist_transition(
                    _insert_accepted_transition,
                    output=output,
                    namespace=NORMALIZED_NAMESPACE,
                    input_transition_id=int(record["edge_id"]),
                    row=row,
                    source=source,
                    target=target,
                    provenance=provenance,
                )
                maybe_checkpoint("normalized-cell")

            for record in m4c.execute(
                """
                SELECT * FROM rooted_edges
                WHERE row_id = ? ORDER BY rooted_edge_id
                """,
                (row.m4c_row_id,),
            ):
                raise_if_signal_requested()
                source = endpoints[
                    (ROOTED_NAMESPACE, int(record["source_root_id"]))
                ]
                target = endpoints[
                    (ROOTED_NAMESPACE, int(record["target_root_id"]))
                ]
                provenance = _validate_m4c_edge(
                    m4c=m4c,
                    record=record,
                    row=row,
                    source=source,
                    target=target,
                    rooted=True,
                )
                persist_transition(
                    _insert_accepted_transition,
                    output=output,
                    namespace=ROOTED_NAMESPACE,
                    input_transition_id=int(record["rooted_edge_id"]),
                    row=row,
                    source=source,
                    target=target,
                    provenance=provenance,
                )
                maybe_checkpoint("rooted-cell")

            normalized_lookup = {
                endpoint.levels: endpoint
                for endpoint in endpoints.values()
                if endpoint.namespace == NORMALIZED_NAMESPACE
                and endpoint.row.key == row.key
            }
            for record in m4c.execute(
                """
                SELECT * FROM edit_attempts
                WHERE row_id = ? AND accepted = 0
                ORDER BY attempt_id
                """,
                (row.m4c_row_id,),
            ):
                raise_if_signal_requested()
                source = endpoints[
                    (
                        NORMALIZED_NAMESPACE,
                        int(record["source_vertex_id"]),
                    )
                ]
                persist_transition(
                    _insert_rejected_attempt,
                    output=output,
                    record=record,
                    row=row,
                    source=source,
                    normalized_lookup=normalized_lookup,
                )
                maybe_checkpoint("rejected-cell")
            checkpoint(label=f"row-{row.n}-{row.u}", force_print=True)

        _hard_gates(
            output=output,
            m4b=m4b,
            m4c=m4c,
            rows=row_specs,
            transition_jsonl_path=transition_jsonl_path,
            transition_records_persisted=transition_records_persisted,
            failure_jsonl_path=failure_jsonl_path,
            failure_records_persisted=failure_records_persisted,
        )
        metadata["status"] = "complete"
        refresh_metadata()
        checkpoint(label="complete", force_print=True)
        checkpoint_result = output.execute(
            "PRAGMA wal_checkpoint(TRUNCATE)"
        ).fetchone()
        database_frozen = True
        metadata["sqlite_wal_checkpoint"] = {
            "busy": int(checkpoint_result[0]),
            "log_frames": int(checkpoint_result[1]),
            "checkpointed_frames": int(checkpoint_result[2]),
        }
        output_bytes = sum(
            path.stat().st_size
            for path in (
                database_path,
                transition_jsonl_path,
                failure_jsonl_path,
                row_csv_path,
            )
            if path.exists()
        )
        metadata["output_bytes"] = output_bytes
        metadata["runtime_warning"] = (
            float(metadata["elapsed_seconds"]) > RUNTIME_WARNING_SECONDS
        )
        metadata["output_warning"] = output_bytes > OUTPUT_WARNING_BYTES
        _write_json_atomic(metadata_path, metadata)
        _write_text_atomic(summary_path, _summary(metadata))
    except BaseException as error:
        metadata["status"] = "failed / partial"
        metadata["failure"] = f"{type(error).__name__}: {error}"
        metadata["elapsed_seconds"] = time.time() - started
        try:
            if not database_frozen:
                output.rollback()
                record_failure(
                    "fatal",
                    {
                        "error_type": type(error).__name__,
                        "detail": str(error),
                    },
                )
                checkpoint(label="failed", force_print=True)
            else:
                try:
                    _write_json_atomic(metadata_path, metadata)
                    _write_text_atomic(summary_path, _summary(metadata))
                except OSError:
                    pass
        finally:
            for handled_signal, previous in previous_signal_handlers.items():
                signal.signal(handled_signal, previous)
            transition_handle.close()
            failure_handle.close()
            output.close()
            m4b.close()
            m4c.close()
        raise
    for handled_signal, previous in previous_signal_handlers.items():
        signal.signal(handled_signal, previous)
    transition_handle.close()
    failure_handle.close()
    output.close()
    m4b.close()
    m4c.close()
    return metadata


M4B_V2_PREFIX = Path(
    "working_data/cap_tower_first_return/"
    "ctf_m4b_cap_deletions_pilot_v2_20260728"
)
M4C_V2_PREFIX = Path(
    "working_data/cap_tower_first_return/"
    "ctf_m4c_cell_edit_charge_pilot_v2_20260728"
)


def build_parser() -> argparse.ArgumentParser:
    """Return the M4d command-line parser."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input-m4b-database",
        type=Path,
        default=M4B_V2_PREFIX.with_name(
            M4B_V2_PREFIX.name + "_cap_deletions.sqlite"
        ),
    )
    parser.add_argument(
        "--input-m4b-metadata",
        type=Path,
        default=M4B_V2_PREFIX.with_name(M4B_V2_PREFIX.name + "_metadata.json"),
    )
    parser.add_argument(
        "--input-m4c-database",
        type=Path,
        default=M4C_V2_PREFIX.with_name(M4C_V2_PREFIX.name + "_graphs.sqlite"),
    )
    parser.add_argument(
        "--input-m4c-metadata",
        type=Path,
        default=M4C_V2_PREFIX.with_name(M4C_V2_PREFIX.name + "_metadata.json"),
    )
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
    """Run M4d from the command line."""
    parser = build_parser()
    args = parser.parse_args(argv)
    command = shlex.join(sys.argv if argv is None else (parser.prog, *argv))
    metadata = run_probe(
        input_m4b_database_path=args.input_m4b_database,
        input_m4b_metadata_path=args.input_m4b_metadata,
        input_m4c_database_path=args.input_m4c_database,
        input_m4c_metadata_path=args.input_m4c_metadata,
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
