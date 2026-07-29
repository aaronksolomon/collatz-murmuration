#!/usr/bin/env python3
"""Audit fixed-index CTF cap deletions and every two-layer deletion diamond."""

from __future__ import annotations

import argparse
import csv
import hashlib
import itertools
import json
import math
import os
import signal
import sqlite3
import sys
import time
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_adversarial_admissibility_deficit import mechanical_increments  # noqa: E402
from tools.probe_constrained_rho_floor_loss import mechanical_weights  # noqa: E402
from tools.probe_ctf_cap_towers import cap_residues, mechanical_character, parse_rows  # noqa: E402
from tools.probe_ctf_digit_excursions import interval_phases, top_entrances  # noqa: E402
from tools.probe_ctf_global_scale_wall import response_numerators  # noqa: E402

Vector = tuple[int, ...]
Rows = tuple[tuple[int, int], ...]

DEFAULT_ROWS: Rows = ((5, 3), (7, 4), (8, 5))
SCHEMA_VERSION = "ctf-m4b-fixed-index-cap-deletion-v1"
SELECTION_SCOPE = "typed positive-height (canonical legal OR U4) M1 profiles"
INDEXING_MODE = "fixed_index_no_rotation_or_reroot"
ORBIT_ANNOTATION_MODE = "geometry_only_with_m1_profile_references"


class ProbeInvariantError(ArithmeticError):
    """Raised after a failed exact M4b identity has been stored durably."""


class ProbeSignalInterruption(InterruptedError):
    """Raised at an operation boundary after a termination signal."""

    def __init__(self, signum: int) -> None:
        self.signum = signum
        self.signal_name = signal.Signals(signum).name
        super().__init__(f"received {self.signal_name}")


@dataclass(frozen=True)
class RowSpec:
    """Exact indexed row data imported from the M1 pilot database."""

    input_row_id: int
    n: int
    u: int
    denominator: int
    increments: Vector
    weights: Vector

    @property
    def key(self) -> tuple[int, int]:
        return self.n, self.u


@dataclass(frozen=True)
class M1Profile:
    """One typed fixed-index profile and its M1 provenance."""

    profile_id: int
    input_ordinal: int | None
    levels: Vector
    height: int
    source: Vector
    status: str
    response: Vector | None
    residue: int | None
    is_canonical_legal: bool
    is_u4: bool

    @property
    def is_selected_root(self) -> bool:
        return self.height > 0 and (self.is_canonical_legal or self.is_u4)


def _encoded(values: Sequence[int]) -> str:
    return json.dumps(tuple(values), separators=(",", ":"))


def _json_compact(value: object) -> str:
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def _decode_vector(value: object, *, field: str) -> Vector:
    if not isinstance(value, str):
        raise ValueError(f"{field} must be encoded JSON")
    decoded = json.loads(value)
    if not isinstance(decoded, list) or any(isinstance(item, bool) or not isinstance(item, int) for item in decoded):
        raise ValueError(f"{field} must be a JSON integer vector")
    return tuple(decoded)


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


def _write_text_atomic(path: Path, text: str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(text, encoding="utf-8")
    temporary.replace(path)


def _write_csv_atomic(path: Path, fields: Sequence[str], rows: Iterable[dict[str, object]]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    temporary.replace(path)


def source_from_levels(levels: Sequence[int]) -> Vector:
    """Return the normalized dyadic source for one indexed height profile."""
    if not levels or any(isinstance(level, bool) or not isinstance(level, int) or level < 0 for level in levels):
        raise ValueError("levels must be a nonempty vector of nonnegative integers")
    if min(levels) != 0:
        raise ValueError("levels must be normalized with minimum zero")
    height = max(levels)
    return tuple(1 << (height - level) for level in levels)


def legal_gaps(levels: Sequence[int], increments: Sequence[int]) -> Vector:
    """Return the cyclic legality gaps ``a_t + L_t - L_{t+1}``."""
    if not levels or len(levels) != len(increments):
        raise ValueError("levels and increments must have the same positive dimension")
    return tuple(
        increments[phase] + levels[phase] - levels[(phase + 1) % len(levels)]
        for phase in range(len(levels))
    )


def cyclic_components(mask: Sequence[bool]) -> tuple[Vector, ...]:
    """Return stable cyclic components of one Boolean mask."""
    if not mask or not any(mask):
        return ()
    if all(mask):
        return (tuple(range(len(mask))),)
    starts = tuple(index for index, value in enumerate(mask) if value and not mask[index - 1])
    components: list[Vector] = []
    for start in starts:
        phases: list[int] = []
        phase = start
        while mask[phase]:
            phases.append(phase)
            phase = (phase + 1) % len(mask)
        components.append(tuple(phases))
    return tuple(components)


def cap_tree(levels: Sequence[int]) -> tuple[dict[str, object], ...]:
    """Return the exact laminar superlevel-component tree."""
    height = max(levels)
    components_by_level = {
        level: cyclic_components(tuple(value >= level for value in levels))
        for level in range(1, height + 1)
    }
    tokens: list[dict[str, object]] = []
    for level in range(1, height + 1):
        lower = components_by_level.get(level - 1, ())
        for component_index, phases in enumerate(components_by_level[level]):
            parent: str | None = None
            if level > 1:
                phase_set = set(phases)
                matches = [
                    lower_index
                    for lower_index, lower_phases in enumerate(lower)
                    if phase_set <= set(lower_phases)
                ]
                if len(matches) != 1:
                    raise ArithmeticError("laminar cap component has no unique parent")
                parent = f"{level - 1}:{matches[0]}"
            tokens.append(
                {
                    "token": f"{level}:{component_index}",
                    "level": level,
                    "component": component_index,
                    "phases": phases,
                    "parent": parent,
                }
            )
    return tuple(tokens)


def _top_partition(levels: Vector) -> tuple[Vector, Vector, tuple[Vector, ...]]:
    height = max(levels)
    if height == 0:
        return (), (), ()
    support = tuple(index for index, value in enumerate(levels) if value == height)
    entrances = top_entrances((*levels, levels[0]))
    intervals = tuple(
        interval_phases(
            start=start,
            stop=entrances[(index + 1) % len(entrances)],
            period=len(levels),
        )
        for index, start in enumerate(entrances)
    )
    return support, entrances, intervals


def analyze_node(row: RowSpec, levels: Sequence[int]) -> dict[str, object]:
    """Compute one exact fixed-index node package without any orbit materialization."""
    level_vector = tuple(levels)
    if len(level_vector) != row.u:
        raise ValueError("profile dimension does not match the indexed row")
    source = source_from_levels(level_vector)
    gaps = legal_gaps(level_vector, row.increments)
    if min(gaps) < 0:
        raise ValueError("profile is not mechanically legal on the indexed row")
    response = response_numerators(row.increments, source)
    character = mechanical_character(source, weights=row.weights)
    residue = character % row.denominator
    integral = all(value % row.denominator == 0 for value in response)
    if integral != (residue == 0):
        raise ArithmeticError("response integrality and cokernel class disagree")
    height = max(level_vector)
    masks = tuple(
        tuple(int(value >= level) for value in level_vector)
        for level in range(1, height + 1)
    )
    tree = cap_tree(level_vector)
    components = tuple(
        len(cyclic_components(tuple(bool(value) for value in mask)))
        for mask in masks
    )
    top_support, entrances, intervals = _top_partition(level_vector)
    return {
        "levels": level_vector,
        "height": height,
        "source": source,
        "gaps": gaps,
        "response_numerators": response,
        "denominator": row.denominator,
        "character": character,
        "class_residue": residue,
        "input_integral": integral,
        "superlevel_masks": masks,
        "cap_components": components,
        "cap_tree": tree,
        "top_support": top_support,
        "top_entrances": entrances,
        "top_return_intervals": intervals,
    }


def delete_cap(levels: Sequence[int], height_threshold: int) -> Vector:
    """Delete one current indexed superlevel layer."""
    level_vector = tuple(levels)
    height = max(level_vector)
    if not 1 <= height_threshold <= height:
        raise ValueError("deletion threshold must lie between one and the current height")
    return tuple(value - int(value >= height_threshold) for value in level_vector)


def delete_original_layers(levels: Sequence[int], layers: Iterable[int]) -> Vector:
    """Return the order-free endpoint after deleting named original layers."""
    level_vector = tuple(levels)
    selected = tuple(layers)
    if len(set(selected)) != len(selected) or any(not 1 <= layer <= max(level_vector) for layer in selected):
        raise ValueError("original deletion layers must be distinct and in range")
    return tuple(value - sum(layer <= value for layer in selected) for value in level_vector)


def delete_layers_in_order(levels: Sequence[int], order: Iterable[int]) -> Vector:
    """Delete original layers in one order using their current dynamic thresholds."""
    original_order = tuple(order)
    if len(set(original_order)) != len(original_order):
        raise ValueError("deletion order cannot repeat an original layer")
    original_height = max(levels)
    if any(not 1 <= layer <= original_height for layer in original_order):
        raise ValueError("original deletion layer is out of range")
    current = tuple(levels)
    deleted: list[int] = []
    for original_layer in original_order:
        threshold = original_layer - sum(layer < original_layer for layer in deleted)
        current = delete_cap(current, threshold)
        deleted.append(original_layer)
    return current


def integral_criterion_annotation(
    *,
    denominator: int,
    source_response: Sequence[int],
    cap_response: Sequence[int],
    target_response: Sequence[int],
    cap_class_residue: int,
) -> dict[str, object]:
    """Apply the CTF-R1 integral criterion only on an integral source."""
    if denominator <= 0 or len(source_response) != len(cap_response) or len(cap_response) != len(target_response):
        raise ValueError("invalid integral-criterion data")
    if any(
        source + cap != 2 * target
        for source, cap, target in zip(source_response, cap_response, target_response, strict=True)
    ):
        raise ValueError("target response is not the normalized source-plus-cap response")
    source_integral = all(value % denominator == 0 for value in source_response)
    cap_integral = all(value % denominator == 0 for value in cap_response)
    target_integral = all(value % denominator == 0 for value in target_response)
    cap_zero = cap_class_residue % denominator == 0
    if not source_integral:
        scope = "not_applicable_nonintegral_source"
        status = "N/A"
    else:
        scope = "applicable_integral_source"
        status = "verified" if cap_zero == cap_integral == target_integral else "failed"
    return {
        "source_integral": source_integral,
        "cap_character_zero": cap_zero,
        "xi_integral": cap_integral,
        "target_integral": target_integral,
        "integral_criterion_scope": scope,
        "integral_criterion_status": status,
    }


def analyze_deletion(row: RowSpec, levels: Sequence[int], height_threshold: int) -> dict[str, object]:
    """Return the exact two-stage annotation for one normalized cap deletion."""
    source_node = analyze_node(row, levels)
    level_vector = tuple(levels)
    height = int(source_node["height"])
    if height < 1 or not 1 <= height_threshold <= height:
        raise ValueError("cap deletion requires a positive-height source and an in-range threshold")
    indicator = tuple(int(value >= height_threshold) for value in level_vector)
    target_levels = delete_cap(level_vector, height_threshold)
    target_node = analyze_node(row, target_levels)
    source = tuple(source_node["source"])
    target = tuple(target_node["source"])
    cap_source = tuple(value * bit for value, bit in zip(source, indicator, strict=True))
    fixed_height_source = tuple(value + cap for value, cap in zip(source, cap_source, strict=True))
    normalized_delta = tuple(right - left for left, right in zip(source, target, strict=True))
    cap_response = response_numerators(row.increments, cap_source)
    source_response = tuple(source_node["response_numerators"])
    target_response = tuple(target_node["response_numerators"])
    fixed_height_response = tuple(
        source_value + cap_value
        for source_value, cap_value in zip(source_response, cap_response, strict=True)
    )
    response_delta = tuple(
        target_value - source_value
        for source_value, target_value in zip(source_response, target_response, strict=True)
    )
    source_character = int(source_node["character"])
    cap_character = mechanical_character(cap_source, weights=row.weights)
    target_character = int(target_node["character"])
    source_residue = source_character % row.denominator
    cap_residue = cap_character % row.denominator
    target_residue = target_character % row.denominator
    inverse_two = pow(2, -1, row.denominator)
    charge_residue = (target_residue - source_residue) % row.denominator
    cap_depth = height - height_threshold
    cap_residue_sequence = cap_residues(
        (*level_vector, level_vector[0]),
        weights=row.weights,
        denominator=row.denominator,
    )
    gap_delta = tuple(
        right - left
        for left, right in zip(source_node["gaps"], target_node["gaps"], strict=True)
    )
    expected_gap_delta = tuple(
        -indicator[phase] + indicator[(phase + 1) % row.u]
        for phase in range(row.u)
    )
    target_to_source_levels = tuple(
        (level, level if level < height_threshold else level + 1)
        for level in range(1, height)
    )
    source_masks = tuple(source_node["superlevel_masks"])
    target_masks = tuple(target_node["superlevel_masks"])
    expected_target_masks = tuple(
        source_masks[source_level - 1]
        for _target_level, source_level in target_to_source_levels
    )
    source_top = tuple(source_node["top_support"])
    target_top = tuple(target_node["top_support"])
    if height == 1:
        top_edit_type = "height_zero_target"
        expected_target_top: Vector = ()
    elif height_threshold < height:
        top_edit_type = "top_partition_unchanged"
        expected_target_top = source_top
    else:
        top_edit_type = "top_layer_expansion"
        expected_target_top = tuple(index for index, value in enumerate(level_vector) if value >= height - 1)
    top_added = tuple(index for index in target_top if index not in source_top)
    top_removed = tuple(index for index in source_top if index not in target_top)
    source_components = tuple(source_node["cap_components"])
    removed_tokens = source_components[height_threshold - 1]
    parent_contractions = 0 if height_threshold == height else source_components[height_threshold]
    integral = integral_criterion_annotation(
        denominator=row.denominator,
        source_response=source_response,
        cap_response=cap_response,
        target_response=target_response,
        cap_class_residue=cap_residue,
    )
    failures: list[str] = []

    def check(predicate: bool, label: str) -> None:
        if not predicate:
            failures.append(label)

    check(int(target_node["height"]) == height - 1, "target_height")
    check(min(target_levels) == 0, "target_normalization")
    check(fixed_height_source == tuple(2 * value for value in target), "fixed_height_source_factorization")
    check(
        fixed_height_response == tuple(2 * value for value in target_response),
        "fixed_height_response_factorization",
    )
    check(all(0 < cap < source_value for cap, source_value in zip(cap_response, source_response, strict=True)), "xi")
    check(
        all(
            0 < target_value < source_value
            for target_value, source_value in zip(target_response, source_response, strict=True)
        ),
        "strict_rational_contraction",
    )
    check(gap_delta == expected_gap_delta and min(target_node["gaps"]) >= 0, "gap_legality")
    check(expected_target_masks == target_masks, "cap_tree_superlevel_reindex")
    check(target_top == expected_target_top, "top_support_type")
    if height_threshold < height:
        check(source_node["top_entrances"] == target_node["top_entrances"], "top_entrances_unchanged")
        check(
            source_node["top_return_intervals"] == target_node["top_return_intervals"],
            "top_return_partition_unchanged",
        )
    check(source_character + cap_character == 2 * target_character, "character_factorization")
    check(
        target_residue == (source_residue + cap_residue) * inverse_two % row.denominator,
        "class_target",
    )
    check(
        charge_residue == (cap_residue - source_residue) * inverse_two % row.denominator,
        "class_charge",
    )
    check(cap_residue_sequence[cap_depth] == cap_residue, "cap_depth_residue")
    if integral["integral_criterion_status"] == "failed":
        failures.append("integral_criterion")
    return {
        "indexing_mode": INDEXING_MODE,
        "height_threshold": height_threshold,
        "cap_depth": cap_depth,
        "source_levels": level_vector,
        "target_levels": target_levels,
        "source_height": height,
        "target_height": height - 1,
        "indicator": indicator,
        "indexed_support": tuple(index for index, bit in enumerate(indicator) if bit),
        "source": source,
        "cap_source": cap_source,
        "fixed_height_source": fixed_height_source,
        "target_source": target,
        "normalized_source_delta": normalized_delta,
        "normalized_delta_support": tuple(index for index, value in enumerate(normalized_delta) if value),
        "normalized_change_scope": "height_renormalizing_not_cap_local",
        "height_renormalization_divisor": 2,
        "source_response_numerators": source_response,
        "cap_response_numerators": cap_response,
        "fixed_height_response_numerators": fixed_height_response,
        "target_response_numerators": target_response,
        "response_delta_numerators": response_delta,
        "denominator": row.denominator,
        "source_character": source_character,
        "cap_character": cap_character,
        "target_character": target_character,
        "source_class_residue": source_residue,
        "cap_class_residue": cap_residue,
        "target_class_residue": target_residue,
        "edge_charge_residue": charge_residue,
        "source_gaps": source_node["gaps"],
        "target_gaps": target_node["gaps"],
        "gap_delta": gap_delta,
        "cap_tree_level_map": target_to_source_levels,
        "removed_layer_token_count": removed_tokens,
        "parent_contractions": parent_contractions,
        "source_cap_tree": source_node["cap_tree"],
        "target_cap_tree": target_node["cap_tree"],
        "top_edit_type": top_edit_type,
        "source_top_support": source_top,
        "target_top_support": target_top,
        "top_support_added": top_added,
        "top_support_removed": top_removed,
        "source_top_entrances": source_node["top_entrances"],
        "target_top_entrances": target_node["top_entrances"],
        "source_top_return_intervals": source_node["top_return_intervals"],
        "target_top_return_intervals": target_node["top_return_intervals"],
        **integral,
        "validation_failures": tuple(failures),
        "validation_ok": not failures,
    }


def diamond_endpoints(levels: Sequence[int], lower_layer: int, upper_layer: int) -> dict[str, Vector]:
    """Return both dynamic-threshold paths and the closed-form subset endpoint."""
    if not 1 <= lower_layer < upper_layer <= max(levels):
        raise ValueError("a deletion diamond requires two ordered original layers")
    lower_first = delete_cap(delete_cap(levels, lower_layer), upper_layer - 1)
    upper_first = delete_cap(delete_cap(levels, upper_layer), lower_layer)
    subset = delete_original_layers(levels, (lower_layer, upper_layer))
    return {
        "lower_first": lower_first,
        "upper_first": upper_first,
        "subset_formula": subset,
    }


def _require_input_schema(connection: sqlite3.Connection) -> None:
    required = {
        "rows": {"row_id", "n", "u", "denominator", "increments", "weights"},
        "profiles": {
            "profile_id",
            "row_id",
            "input_ordinal",
            "source",
            "levels",
            "height",
            "status",
            "response_numerators",
            "residue",
        },
        "profile_memberships": {"profile_id", "universe"},
    }
    for table, columns in required.items():
        actual = {
            str(row[1])
            for row in connection.execute(f"PRAGMA table_info({table})")  # noqa: S608
        }
        if not columns <= actual:
            missing = sorted(columns - actual)
            raise ValueError(f"M1 database table {table!r} is missing columns {missing}")


def _validate_input_metadata(
    input_metadata: Path,
    input_database: Path,
    rows: Rows,
) -> dict[str, object]:
    """Require completed M1 metadata for the exact input database and rows."""
    if not input_metadata.is_file():
        raise FileNotFoundError(input_metadata)
    payload = json.loads(input_metadata.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("M1 metadata must be a JSON object")
    if payload.get("status") != "complete":
        raise ValueError("M4b requires completed M1 metadata")
    raw_rows = payload.get("rows")
    if not isinstance(raw_rows, list):
        raise ValueError("M1 metadata rows must be a list")
    try:
        recorded_rows = {
            (int(row[0]), int(row[1]))
            for row in raw_rows
            if isinstance(row, list) and len(row) == 2
        }
    except (TypeError, ValueError) as error:
        raise ValueError("M1 metadata rows must contain integer pairs") from error
    if len(recorded_rows) != len(raw_rows):
        raise ValueError("M1 metadata rows must contain distinct integer pairs")
    if not set(rows) <= recorded_rows:
        raise ValueError("requested M4b rows are absent from the completed M1 metadata")
    recorded_database = payload.get("database_path")
    if not isinstance(recorded_database, str) or not recorded_database:
        raise ValueError("M1 metadata is missing database_path provenance")
    if Path(recorded_database).resolve() != input_database.resolve():
        raise ValueError("M1 metadata points to a different state database")
    return payload


def load_m1_selection(  # noqa: C901
    input_database: Path,
    rows: Rows,
) -> tuple[
    dict[tuple[int, int], RowSpec],
    dict[tuple[int, int], dict[Vector, M1Profile]],
    dict[tuple[int, int], tuple[M1Profile, ...]],
]:
    """Load and validate the bounded fixed-index M1 profile selection."""
    if not input_database.is_file():
        raise FileNotFoundError(input_database)
    if not rows or len(set(rows)) != len(rows):
        raise ValueError("rows must be a nonempty sequence without duplicates")
    if not set(rows) <= set(DEFAULT_ROWS):
        raise ValueError(f"bounded M4b pilot rows must be drawn from {DEFAULT_ROWS}")
    uri = input_database.resolve().as_uri() + "?mode=ro"
    connection = sqlite3.connect(uri, uri=True)
    connection.execute("PRAGMA query_only=ON")
    try:
        _require_input_schema(connection)
        raw_rows = {
            (int(record[1]), int(record[2])): record
            for record in connection.execute(
                "SELECT row_id, n, u, denominator, increments, weights FROM rows"
            )
        }
        missing = tuple(row for row in rows if row not in raw_rows)
        if missing:
            raise ValueError(f"selected rows absent from M1 database: {missing}")
        row_specs: dict[tuple[int, int], RowSpec] = {}
        profiles_by_row: dict[tuple[int, int], dict[Vector, M1Profile]] = {}
        roots_by_row: dict[tuple[int, int], tuple[M1Profile, ...]] = {}
        for key in rows:
            record = raw_rows[key]
            n, u = key
            denominator = int(record[3])
            increments = _decode_vector(record[4], field="rows.increments")
            weights = _decode_vector(record[5], field="rows.weights")
            expected_increments = mechanical_increments(u, n - u)
            expected_weights = mechanical_weights(u, n - u)
            if denominator != (1 << n) - 3**u or denominator <= 0 or math.gcd(n, u) != 1:
                raise ValueError(f"row {key} is not a coprime positive-D row")
            if increments != expected_increments or weights != expected_weights:
                raise ValueError(f"row {key} does not match the indexed mechanical operator")
            row_spec = RowSpec(
                input_row_id=int(record[0]),
                n=n,
                u=u,
                denominator=denominator,
                increments=increments,
                weights=weights,
            )
            row_specs[key] = row_spec
            profile_lookup: dict[Vector, M1Profile] = {}
            query = connection.execute(
                """
                SELECT p.profile_id, p.input_ordinal, p.levels, p.height,
                       p.source, p.status, p.response_numerators, p.residue,
                       EXISTS (
                           SELECT 1 FROM profile_memberships m
                           WHERE m.profile_id = p.profile_id AND m.universe = 'U4'
                       )
                FROM profiles p
                WHERE p.row_id = ? AND p.levels IS NOT NULL
                ORDER BY p.profile_id
                """,
                (row_spec.input_row_id,),
            )
            for profile_record in query:
                status = str(profile_record[5])
                if status != "complete":
                    raise ValueError(
                        f"M4b requires every selected-row M1 profile to be complete; "
                        f"profile {profile_record[0]} has status {status!r}"
                    )
                levels = _decode_vector(profile_record[2], field="profiles.levels")
                source = _decode_vector(profile_record[4], field="profiles.source")
                if profile_record[6] is None or profile_record[7] is None:
                    raise ValueError(
                        f"completed M1 profile {profile_record[0]} lacks response/residue provenance"
                    )
                response = _decode_vector(
                    profile_record[6],
                    field="profiles.response_numerators",
                )
                height = int(profile_record[3])
                if len(levels) != u or height != max(levels) or source != source_from_levels(levels):
                    raise ValueError(f"M1 profile {profile_record[0]} has inconsistent indexed geometry")
                node = analyze_node(row_spec, levels)
                if response != node["response_numerators"]:
                    raise ValueError(f"M1 profile {profile_record[0]} has inconsistent response numerators")
                residue = int(profile_record[7])
                if residue != node["class_residue"]:
                    raise ValueError(f"M1 profile {profile_record[0]} has inconsistent class residue")
                profile = M1Profile(
                    profile_id=int(profile_record[0]),
                    input_ordinal=None if profile_record[1] is None else int(profile_record[1]),
                    levels=levels,
                    height=height,
                    source=source,
                    status=status,
                    response=response,
                    residue=residue,
                    is_canonical_legal=profile_record[1] is not None,
                    is_u4=bool(profile_record[8]),
                )
                if levels in profile_lookup:
                    raise ValueError(f"M1 row {key} contains duplicate indexed levels {levels}")
                profile_lookup[levels] = profile
            roots = tuple(
                sorted(
                    (profile for profile in profile_lookup.values() if profile.is_selected_root),
                    key=lambda profile: (profile.height, profile.levels, profile.profile_id),
                )
            )
            if not roots:
                raise ValueError(f"M1 row {key} has no typed positive-height legal/U4 profiles")
            profiles_by_row[key] = profile_lookup
            roots_by_row[key] = roots
        return row_specs, profiles_by_row, roots_by_row
    finally:
        connection.close()


def _initialize_output_database(connection: sqlite3.Connection) -> None:
    connection.executescript(
        """
        PRAGMA foreign_keys=ON;
        CREATE TABLE source_rows (
            row_id INTEGER PRIMARY KEY,
            input_row_id INTEGER NOT NULL,
            n INTEGER NOT NULL,
            u INTEGER NOT NULL,
            denominator INTEGER NOT NULL,
            increments TEXT NOT NULL,
            weights TEXT NOT NULL,
            UNIQUE(n, u)
        );
        CREATE TABLE nodes (
            node_id INTEGER PRIMARY KEY,
            row_id INTEGER NOT NULL REFERENCES source_rows(row_id),
            levels TEXT NOT NULL,
            height INTEGER NOT NULL,
            source TEXT NOT NULL,
            gaps TEXT NOT NULL,
            response_numerators TEXT NOT NULL,
            character INTEGER NOT NULL,
            class_residue INTEGER NOT NULL,
            input_integral INTEGER NOT NULL,
            cap_tree TEXT NOT NULL,
            top_support TEXT NOT NULL,
            top_entrances TEXT NOT NULL,
            top_return_intervals TEXT NOT NULL,
            selected_root INTEGER NOT NULL,
            deletion_target INTEGER NOT NULL,
            m1_profile_id INTEGER,
            m1_input_ordinal INTEGER,
            m1_status TEXT,
            m1_is_canonical_legal INTEGER NOT NULL,
            m1_is_u4 INTEGER NOT NULL,
            provenance TEXT NOT NULL,
            payload TEXT NOT NULL,
            UNIQUE(row_id, levels)
        );
        CREATE TABLE edges (
            edge_id INTEGER PRIMARY KEY,
            row_id INTEGER NOT NULL REFERENCES source_rows(row_id),
            source_node_id INTEGER NOT NULL REFERENCES nodes(node_id),
            target_node_id INTEGER NOT NULL REFERENCES nodes(node_id),
            height_threshold INTEGER NOT NULL,
            cap_depth INTEGER NOT NULL,
            root_edge INTEGER NOT NULL,
            diamond_edge INTEGER NOT NULL,
            top_edit_type TEXT NOT NULL,
            integral_criterion_scope TEXT NOT NULL,
            integral_criterion_status TEXT NOT NULL,
            validation_ok INTEGER NOT NULL,
            payload TEXT NOT NULL,
            UNIQUE(source_node_id, height_threshold)
        );
        CREATE TABLE diamonds (
            diamond_id INTEGER PRIMARY KEY,
            row_id INTEGER NOT NULL REFERENCES source_rows(row_id),
            root_node_id INTEGER NOT NULL REFERENCES nodes(node_id),
            lower_layer INTEGER NOT NULL,
            upper_layer INTEGER NOT NULL,
            lower_first_edge_1 INTEGER NOT NULL REFERENCES edges(edge_id),
            lower_first_edge_2 INTEGER NOT NULL REFERENCES edges(edge_id),
            upper_first_edge_1 INTEGER NOT NULL REFERENCES edges(edge_id),
            upper_first_edge_2 INTEGER NOT NULL REFERENCES edges(edge_id),
            endpoint_node_id INTEGER NOT NULL REFERENCES nodes(node_id),
            validation_ok INTEGER NOT NULL,
            payload TEXT NOT NULL,
            UNIQUE(root_node_id, lower_layer, upper_layer)
        );
        CREATE TABLE failures (
            failure_id INTEGER PRIMARY KEY,
            kind TEXT NOT NULL,
            payload TEXT NOT NULL
        );
        CREATE TABLE checkpoints (
            checkpoint_id INTEGER PRIMARY KEY CHECK (checkpoint_id = 1),
            status TEXT NOT NULL,
            selected_roots_processed INTEGER NOT NULL,
            operations_processed INTEGER NOT NULL,
            nodes INTEGER NOT NULL,
            edges INTEGER NOT NULL,
            diamonds INTEGER NOT NULL,
            failures INTEGER NOT NULL,
            elapsed_seconds REAL NOT NULL
        );
        """
    )


NODE_CSV_FIELDS = (
    "node_id",
    "n",
    "u",
    "levels",
    "height",
    "source",
    "gaps",
    "response_numerators",
    "class_residue",
    "input_integral",
    "selected_root",
    "deletion_target",
    "m1_profile_id",
    "m1_input_ordinal",
    "m1_status",
    "m1_is_canonical_legal",
    "m1_is_u4",
    "provenance",
    "top_support",
    "top_entrances",
)

ROW_CSV_FIELDS = (
    "n",
    "u",
    "selected_roots",
    "canonical_legal_roots",
    "u4_roots",
    "nodes",
    "derived_unmatched_nodes",
    "root_edges",
    "all_edges",
    "diamonds",
    "integral_applicable_edges",
    "top_partition_unchanged_edges",
    "top_layer_expansion_edges",
    "height_zero_edges",
    "validation_failures",
)


def _node_csv_rows(connection: sqlite3.Connection) -> list[dict[str, object]]:
    return [
        dict(zip(NODE_CSV_FIELDS, record, strict=True))
        for record in connection.execute(
            """
            SELECT nd.node_id, sr.n, sr.u, nd.levels, nd.height, nd.source,
                   nd.gaps, nd.response_numerators, nd.class_residue,
                   nd.input_integral, nd.selected_root, nd.deletion_target,
                   nd.m1_profile_id, nd.m1_input_ordinal, nd.m1_status,
                   nd.m1_is_canonical_legal, nd.m1_is_u4, nd.provenance,
                   nd.top_support, nd.top_entrances
            FROM nodes nd
            JOIN source_rows sr ON sr.row_id = nd.row_id
            ORDER BY sr.n, sr.u, nd.height, nd.levels
            """
        )
    ]


def _row_csv_rows(connection: sqlite3.Connection) -> list[dict[str, object]]:
    records: list[dict[str, object]] = []
    for row_id, n, u in connection.execute("SELECT row_id, n, u FROM source_rows ORDER BY n, u"):
        node_counts = connection.execute(
            """
            SELECT SUM(selected_root), SUM(selected_root AND m1_is_canonical_legal),
                   SUM(selected_root AND m1_is_u4), COUNT(*),
                   SUM(deletion_target AND m1_profile_id IS NULL)
            FROM nodes WHERE row_id = ?
            """,
            (row_id,),
        ).fetchone()
        edge_counts = connection.execute(
            """
            SELECT SUM(root_edge), COUNT(*),
                   SUM(integral_criterion_scope = 'applicable_integral_source'),
                   SUM(top_edit_type = 'top_partition_unchanged'),
                   SUM(top_edit_type = 'top_layer_expansion'),
                   SUM(top_edit_type = 'height_zero_target'),
                   SUM(NOT validation_ok)
            FROM edges WHERE row_id = ?
            """,
            (row_id,),
        ).fetchone()
        diamonds = int(
            connection.execute("SELECT COUNT(*) FROM diamonds WHERE row_id = ?", (row_id,)).fetchone()[0]
        )
        records.append(
            {
                "n": int(n),
                "u": int(u),
                "selected_roots": int(node_counts[0] or 0),
                "canonical_legal_roots": int(node_counts[1] or 0),
                "u4_roots": int(node_counts[2] or 0),
                "nodes": int(node_counts[3] or 0),
                "derived_unmatched_nodes": int(node_counts[4] or 0),
                "root_edges": int(edge_counts[0] or 0),
                "all_edges": int(edge_counts[1] or 0),
                "diamonds": diamonds,
                "integral_applicable_edges": int(edge_counts[2] or 0),
                "top_partition_unchanged_edges": int(edge_counts[3] or 0),
                "top_layer_expansion_edges": int(edge_counts[4] or 0),
                "height_zero_edges": int(edge_counts[5] or 0),
                "validation_failures": int(edge_counts[6] or 0),
            }
        )
    return records


def _summary(metadata: dict[str, object]) -> str:
    rows = ", ".join(f"({n},{u})" for n, u in metadata["rows"])
    database_name = Path(str(metadata["database_path"])).name
    node_csv_name = Path(str(metadata["node_csv_path"])).name
    edge_jsonl_name = Path(str(metadata["edge_jsonl_path"])).name
    diamond_jsonl_name = Path(str(metadata["diamond_jsonl_path"])).name
    failure_jsonl_name = Path(str(metadata["failure_jsonl_path"])).name
    row_csv_name = Path(str(metadata["row_csv_path"])).name
    metadata_name = Path(str(metadata["metadata_path"])).name
    log_name = Path(str(metadata["log_path"])).name
    return f"""# CTF M4b Fixed-Index Cap-Deletion Pilot

Date: {metadata["date"]}
Status: {metadata["status"]}

- indexed rows: `{rows}`
- selected-profile scope: `{metadata["selection_scope"]}`
- indexing mode: `{metadata["indexing_mode"]}`
- orbit annotation mode: `{metadata["orbit_annotation_mode"]}`
- selected roots: `{metadata["selected_roots"]}`
- selected roots processed: `{metadata["selected_roots_processed"]}`
- memoized nodes: `{metadata["nodes"]}`
- one-step edge records: `{metadata["edges"]}`
- root-source cap deletions: `{metadata["root_edges"]}`
- two-layer diamonds: `{metadata["diamonds"]}`
- derived targets absent from M1: `{metadata["derived_unmatched_nodes"]}`
- integral-criterion applicable edges: `{metadata["integral_applicable_edges"]}`
- exact validation failures: `{metadata["validation_failures"]}`
- source M1 database: `{metadata["input_database"]}`
- SQLite: [`{database_name}`]({database_name})
- node CSV: [`{node_csv_name}`]({node_csv_name})
- edge JSONL: [`{edge_jsonl_name}`]({edge_jsonl_name})
- diamond JSONL: [`{diamond_jsonl_name}`]({diamond_jsonl_name})
- failure JSONL: [`{failure_jsonl_name}`]({failure_jsonl_name})
- row CSV: [`{row_csv_name}`]({row_csv_name})
- metadata: [`{metadata_name}`]({metadata_name})
- log: [`{log_name}`]({log_name})
- detached session: `{metadata["session_name"]}`
- command: `{metadata["command"]}`

The pilot is geometry-only and fixed-indexed. It neither rotates nor reroots a
derived target. Each edge stores the fixed-height indexed addition
`v + s`, the separate height-renormalization division by two, exact rational
response numerators over `D`, cokernel residues, laminar cap-tree reindexing,
and top-return typing. The CTF-R1 integral criterion is marked `N/A` whenever
the source response is not integral.

Every root has all of its one-layer cap deletions. Every pair of original
layers has the exact diamond
`D_(k-1)(D_j L) = D_j(D_k L)` plus the closed subset endpoint certificate.
No claim of a finite deletion grammar follows from these endpoint identities.
"""


def run_probe(  # noqa: C901, PLR0915
    *,
    input_database: Path,
    input_metadata: Path,
    rows: Rows,
    output_prefix: Path,
    checkpoint_every: int,
    progress_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
) -> dict[str, object]:
    """Run the bounded fixed-index M4b pilot."""
    if checkpoint_every < 1 or progress_seconds <= 0:
        raise ValueError("checkpoint count and progress interval must be positive")
    m1_metadata = _validate_input_metadata(input_metadata, input_database, rows)
    row_specs, profile_lookups, roots_by_row = load_m1_selection(input_database, rows)
    selected_roots = sum(len(roots) for roots in roots_by_row.values())
    expected_root_edges = sum(profile.height for roots in roots_by_row.values() for profile in roots)
    expected_diamonds = sum(
        profile.height * (profile.height - 1) // 2
        for roots in roots_by_row.values()
        for profile in roots
    )
    preregistered_edge_keys: set[tuple[tuple[int, int], Vector, int]] = set()
    preregistered_diamond_edge_keys: set[tuple[tuple[int, int], Vector, int]] = set()
    for key, roots in roots_by_row.items():
        for profile in roots:
            for threshold in range(1, profile.height + 1):
                preregistered_edge_keys.add((key, profile.levels, threshold))
            for lower_layer, upper_layer in itertools.combinations(range(1, profile.height + 1), 2):
                lower_intermediate = delete_cap(profile.levels, lower_layer)
                upper_intermediate = delete_cap(profile.levels, upper_layer)
                diamond_keys = {
                    (key, profile.levels, lower_layer),
                    (key, profile.levels, upper_layer),
                    (key, lower_intermediate, upper_layer - 1),
                    (key, upper_intermediate, lower_layer),
                }
                preregistered_edge_keys.update(diamond_keys)
                preregistered_diamond_edge_keys.update(diamond_keys)
    expected_unique_edges = len(preregistered_edge_keys)

    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    database_path = output_prefix.with_name(output_prefix.name + "_cap_deletions.sqlite")
    node_csv_path = output_prefix.with_name(output_prefix.name + "_nodes.csv")
    edge_jsonl_path = output_prefix.with_name(output_prefix.name + "_edges.jsonl")
    diamond_jsonl_path = output_prefix.with_name(output_prefix.name + "_diamonds.jsonl")
    failure_jsonl_path = output_prefix.with_name(output_prefix.name + "_failures.jsonl")
    row_csv_path = output_prefix.with_name(output_prefix.name + "_rows.csv")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    artifacts = (
        database_path,
        node_csv_path,
        edge_jsonl_path,
        diamond_jsonl_path,
        failure_jsonl_path,
        row_csv_path,
        metadata_path,
        summary_path,
    )
    for path in artifacts:
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")

    started = time.time()
    metadata: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running / partial",
        "date": time.strftime("%Y-%m-%d", time.localtime(started)),
        "input_database": str(input_database),
        "input_database_sha256": _sha256(input_database),
        "input_database_bytes": input_database.stat().st_size,
        "input_metadata": str(input_metadata),
        "input_metadata_sha256": _sha256(input_metadata),
        "input_m1_schema": m1_metadata.get("profile_certificate_schema"),
        "rows": [list(row) for row in rows],
        "selection_scope": SELECTION_SCOPE,
        "indexing_mode": INDEXING_MODE,
        "orbit_annotation_mode": ORBIT_ANNOTATION_MODE,
        "selected_roots": selected_roots,
        "expected_root_edges": expected_root_edges,
        "expected_unique_edges": expected_unique_edges,
        "expected_diamonds": expected_diamonds,
        "selected_roots_processed": 0,
        "operations_processed": 0,
        "nodes": 0,
        "edges": 0,
        "root_edges": 0,
        "diamonds": 0,
        "derived_unmatched_nodes": 0,
        "integral_applicable_edges": 0,
        "validation_failures": 0,
        "checkpoint_every": checkpoint_every,
        "progress_seconds": progress_seconds,
        "database_path": str(database_path),
        "node_csv_path": str(node_csv_path),
        "edge_jsonl_path": str(edge_jsonl_path),
        "diamond_jsonl_path": str(diamond_jsonl_path),
        "failure_jsonl_path": str(failure_jsonl_path),
        "row_csv_path": str(row_csv_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "log_path": str(log_path),
        "session_name": session_name,
        "command": command,
        "started_unix": started,
        "warnings": [],
    }
    connection = sqlite3.connect(database_path)
    connection.execute("PRAGMA journal_mode=WAL")
    connection.execute("PRAGMA synchronous=FULL")
    _initialize_output_database(connection)
    output_row_ids: dict[tuple[int, int], int] = {}
    for key in rows:
        row = row_specs[key]
        cursor = connection.execute(
            """
            INSERT INTO source_rows (
                input_row_id, n, u, denominator, increments, weights
            ) VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                row.input_row_id,
                row.n,
                row.u,
                row.denominator,
                _encoded(row.increments),
                _encoded(row.weights),
            ),
        )
        output_row_ids[key] = int(cursor.lastrowid)
    connection.commit()

    edge_handle = edge_jsonl_path.open("x", encoding="utf-8")
    diamond_handle = diamond_jsonl_path.open("x", encoding="utf-8")
    failure_handle = failure_jsonl_path.open("x", encoding="utf-8")
    node_cache: dict[tuple[tuple[int, int], Vector], tuple[int, dict[str, object]]] = {}
    edge_cache: dict[tuple[int, int], tuple[int, dict[str, object], int]] = {}
    operations_since_checkpoint = 0
    last_progress = started
    requested_signal: int | None = None
    previous_signal_handlers: dict[int, object] = {}

    def refresh_metadata() -> None:
        metadata["nodes"] = int(connection.execute("SELECT COUNT(*) FROM nodes").fetchone()[0])
        metadata["edges"] = int(connection.execute("SELECT COUNT(*) FROM edges").fetchone()[0])
        metadata["root_edges"] = int(
            connection.execute("SELECT COUNT(*) FROM edges WHERE root_edge").fetchone()[0]
        )
        metadata["diamonds"] = int(connection.execute("SELECT COUNT(*) FROM diamonds").fetchone()[0])
        metadata["derived_unmatched_nodes"] = int(
            connection.execute(
                "SELECT COUNT(*) FROM nodes WHERE deletion_target AND m1_profile_id IS NULL"
            ).fetchone()[0]
        )
        metadata["integral_applicable_edges"] = int(
            connection.execute(
                """
                SELECT COUNT(*) FROM edges
                WHERE integral_criterion_scope = 'applicable_integral_source'
                """
            ).fetchone()[0]
        )
        metadata["validation_failures"] = int(
            connection.execute("SELECT COUNT(*) FROM failures").fetchone()[0]
        )
        metadata["elapsed_seconds"] = time.time() - started

    def durable_flush(handle) -> None:
        handle.flush()
        os.fsync(handle.fileno())

    def persist_stream_acceptance(handle, record: dict[str, object]) -> None:
        """Durably pair one append-only record with its current SQLite transaction."""
        offset = handle.tell()
        try:
            handle.write(_json_compact(record) + "\n")
            durable_flush(handle)
            connection.commit()
        except BaseException:
            connection.rollback()
            handle.seek(offset)
            handle.truncate()
            durable_flush(handle)
            raise

    def remember_signal(signum: int, _frame: object) -> None:
        nonlocal requested_signal
        if requested_signal is None:
            requested_signal = signum

    def raise_if_signal_requested() -> None:
        if requested_signal is not None:
            raise ProbeSignalInterruption(requested_signal)

    def checkpoint(*, label: str, force_print: bool = False) -> None:
        nonlocal operations_since_checkpoint, last_progress
        refresh_metadata()
        connection.execute(
            """
            INSERT INTO checkpoints (
                checkpoint_id, status, selected_roots_processed,
                operations_processed, nodes, edges, diamonds, failures,
                elapsed_seconds
            ) VALUES (1, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(checkpoint_id) DO UPDATE SET
                status=excluded.status,
                selected_roots_processed=excluded.selected_roots_processed,
                operations_processed=excluded.operations_processed,
                nodes=excluded.nodes,
                edges=excluded.edges,
                diamonds=excluded.diamonds,
                failures=excluded.failures,
                elapsed_seconds=excluded.elapsed_seconds
            """,
            (
                metadata["status"],
                metadata["selected_roots_processed"],
                metadata["operations_processed"],
                metadata["nodes"],
                metadata["edges"],
                metadata["diamonds"],
                metadata["validation_failures"],
                metadata["elapsed_seconds"],
            ),
        )
        connection.commit()
        for handle in (edge_handle, diamond_handle, failure_handle):
            durable_flush(handle)
        _write_csv_atomic(node_csv_path, NODE_CSV_FIELDS, _node_csv_rows(connection))
        _write_csv_atomic(row_csv_path, ROW_CSV_FIELDS, _row_csv_rows(connection))
        _write_json_atomic(metadata_path, metadata)
        _write_text_atomic(summary_path, _summary(metadata))
        now = time.time()
        if force_print or now - last_progress >= progress_seconds:
            print(
                f"[{label}] roots={metadata['selected_roots_processed']}/{selected_roots} "
                f"nodes={metadata['nodes']} edges={metadata['edges']} "
                f"diamonds={metadata['diamonds']} failures={metadata['validation_failures']} "
                f"elapsed={now - started:.1f}s",
                flush=True,
            )
            last_progress = now
        operations_since_checkpoint = 0

    def maybe_checkpoint(label: str) -> None:
        if operations_since_checkpoint >= checkpoint_every or time.time() - last_progress >= progress_seconds:
            checkpoint(label=label)

    def ensure_node(
        key: tuple[int, int],
        levels: Vector,
        *,
        deletion_target: bool,
    ) -> tuple[int, dict[str, object]]:
        nonlocal operations_since_checkpoint
        cache_key = key, levels
        if cache_key in node_cache:
            node_id, data = node_cache[cache_key]
            if deletion_target:
                connection.execute(
                    "UPDATE nodes SET deletion_target = 1 WHERE node_id = ?",
                    (node_id,),
                )
            return node_id, data
        row = row_specs[key]
        data = analyze_node(row, levels)
        m1_profile = profile_lookups[key].get(levels)
        selected_root = bool(m1_profile and m1_profile.is_selected_root)
        if selected_root:
            provenance = "selected_m1_profile"
        elif m1_profile is not None:
            provenance = "derived_target_with_exact_m1_match"
        else:
            provenance = "derived_indexed_target_absent_from_m1"
        output_row_id = output_row_ids[key]
        cursor = connection.execute(
            """
            INSERT INTO nodes (
                row_id, levels, height, source, gaps, response_numerators,
                character, class_residue, input_integral, cap_tree,
                top_support, top_entrances, top_return_intervals,
                selected_root, deletion_target, m1_profile_id,
                m1_input_ordinal, m1_status, m1_is_canonical_legal,
                m1_is_u4, provenance, payload
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                output_row_id,
                _encoded(levels),
                data["height"],
                _encoded(data["source"]),
                _encoded(data["gaps"]),
                _encoded(data["response_numerators"]),
                data["character"],
                data["class_residue"],
                int(bool(data["input_integral"])),
                _json_compact(data["cap_tree"]),
                _encoded(data["top_support"]),
                _encoded(data["top_entrances"]),
                _json_compact(data["top_return_intervals"]),
                int(selected_root),
                int(deletion_target),
                None if m1_profile is None else m1_profile.profile_id,
                None if m1_profile is None else m1_profile.input_ordinal,
                None if m1_profile is None else m1_profile.status,
                int(bool(m1_profile and m1_profile.is_canonical_legal)),
                int(bool(m1_profile and m1_profile.is_u4)),
                provenance,
                _json_compact(data),
            ),
        )
        node_id = int(cursor.lastrowid)
        node_cache[cache_key] = node_id, data
        operations_since_checkpoint += 1
        metadata["operations_processed"] = int(metadata["operations_processed"]) + 1
        return node_id, data

    def record_failure(kind: str, payload: dict[str, object]) -> None:
        nonlocal operations_since_checkpoint
        record = {"kind": kind, **payload}
        connection.execute(
            "INSERT INTO failures (kind, payload) VALUES (?, ?)",
            (kind, _json_compact(record)),
        )
        persist_stream_acceptance(failure_handle, record)
        operations_since_checkpoint += 1
        metadata["operations_processed"] = int(metadata["operations_processed"]) + 1

    def ensure_edge(
        key: tuple[int, int],
        source_node_id: int,
        source_data: dict[str, object],
        height_threshold: int,
        *,
        diamond_role: bool,
    ) -> tuple[int, dict[str, object], int]:
        nonlocal operations_since_checkpoint
        raise_if_signal_requested()
        cache_key = source_node_id, height_threshold
        if cache_key in edge_cache:
            edge_id, data, target_node_id = edge_cache[cache_key]
            edge_key = key, tuple(source_data["levels"]), height_threshold
            if diamond_role and edge_key not in preregistered_diamond_edge_keys:
                raise ProbeInvariantError("runtime diamond edge was absent from the preregistered edge set")
            raise_if_signal_requested()
            return edge_id, data, target_node_id
        data = analyze_deletion(row_specs[key], source_data["levels"], height_threshold)
        target_levels = tuple(data["target_levels"])
        target_node_id, _target_data = ensure_node(key, target_levels, deletion_target=True)
        root_edge = bool(
            connection.execute(
                "SELECT selected_root FROM nodes WHERE node_id = ?",
                (source_node_id,),
            ).fetchone()[0]
        )
        edge_key = key, tuple(source_data["levels"]), height_threshold
        if edge_key not in preregistered_edge_keys:
            raise ProbeInvariantError("runtime edge was absent from the preregistered edge set")
        is_diamond_edge = edge_key in preregistered_diamond_edge_keys
        if diamond_role and not is_diamond_edge:
            raise ProbeInvariantError("runtime diamond role disagrees with preregistration")
        cursor = connection.execute(
            """
            INSERT INTO edges (
                row_id, source_node_id, target_node_id, height_threshold,
                cap_depth, root_edge, diamond_edge, top_edit_type,
                integral_criterion_scope, integral_criterion_status,
                validation_ok, payload
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                output_row_ids[key],
                source_node_id,
                target_node_id,
                height_threshold,
                data["cap_depth"],
                int(root_edge),
                int(is_diamond_edge),
                data["top_edit_type"],
                data["integral_criterion_scope"],
                data["integral_criterion_status"],
                int(bool(data["validation_ok"])),
                _json_compact(data),
            ),
        )
        edge_id = int(cursor.lastrowid)
        edge_record = {
            "edge_id": edge_id,
            "n": key[0],
            "u": key[1],
            "source_node_id": source_node_id,
            "target_node_id": target_node_id,
            "root_edge": root_edge,
            "diamond_edge": is_diamond_edge,
            **data,
        }
        persist_stream_acceptance(edge_handle, edge_record)
        edge_cache[cache_key] = edge_id, data, target_node_id
        operations_since_checkpoint += 1
        metadata["operations_processed"] = int(metadata["operations_processed"]) + 1
        if not data["validation_ok"]:
            record_failure("edge_validation", edge_record)
            checkpoint(label="edge-failure", force_print=True)
            raise ProbeInvariantError(
                f"edge {edge_id} failed identities: {data['validation_failures']}"
            )
        raise_if_signal_requested()
        return edge_id, data, target_node_id

    def store_diamond(
        key: tuple[int, int],
        root_node_id: int,
        root_data: dict[str, object],
        lower_layer: int,
        upper_layer: int,
    ) -> None:
        nonlocal operations_since_checkpoint
        raise_if_signal_requested()
        lower_edge_1, lower_data_1, lower_node = ensure_edge(
            key,
            root_node_id,
            root_data,
            lower_layer,
            diamond_role=True,
        )
        upper_edge_1, upper_data_1, upper_node = ensure_edge(
            key,
            root_node_id,
            root_data,
            upper_layer,
            diamond_role=True,
        )
        lower_intermediate = node_cache[(key, tuple(lower_data_1["target_levels"]))][1]
        upper_intermediate = node_cache[(key, tuple(upper_data_1["target_levels"]))][1]
        lower_edge_2, lower_data_2, lower_endpoint = ensure_edge(
            key,
            lower_node,
            lower_intermediate,
            upper_layer - 1,
            diamond_role=True,
        )
        upper_edge_2, upper_data_2, upper_endpoint = ensure_edge(
            key,
            upper_node,
            upper_intermediate,
            lower_layer,
            diamond_role=True,
        )
        endpoints = diamond_endpoints(root_data["levels"], lower_layer, upper_layer)
        failures: list[str] = []
        if not (
            endpoints["lower_first"]
            == endpoints["upper_first"]
            == endpoints["subset_formula"]
            == tuple(lower_data_2["target_levels"])
            == tuple(upper_data_2["target_levels"])
        ):
            failures.append("endpoint_profile")
        if lower_endpoint != upper_endpoint:
            failures.append("endpoint_node")
        source_vector = tuple(root_data["source"])
        endpoint_data = node_cache[(key, endpoints["subset_formula"])][1]
        endpoint_vector = tuple(endpoint_data["source"])
        lower_source_delta = tuple(
            left + right
            for left, right in zip(
                lower_data_1["normalized_source_delta"],
                lower_data_2["normalized_source_delta"],
                strict=True,
            )
        )
        upper_source_delta = tuple(
            left + right
            for left, right in zip(
                upper_data_1["normalized_source_delta"],
                upper_data_2["normalized_source_delta"],
                strict=True,
            )
        )
        endpoint_source_delta = tuple(
            target - source
            for source, target in zip(source_vector, endpoint_vector, strict=True)
        )
        if lower_source_delta != upper_source_delta or lower_source_delta != endpoint_source_delta:
            failures.append("source_telescoping")
        lower_response_delta = tuple(
            left + right
            for left, right in zip(
                lower_data_1["response_delta_numerators"],
                lower_data_2["response_delta_numerators"],
                strict=True,
            )
        )
        upper_response_delta = tuple(
            left + right
            for left, right in zip(
                upper_data_1["response_delta_numerators"],
                upper_data_2["response_delta_numerators"],
                strict=True,
            )
        )
        endpoint_response_delta = tuple(
            target - source
            for source, target in zip(
                root_data["response_numerators"],
                endpoint_data["response_numerators"],
                strict=True,
            )
        )
        if lower_response_delta != upper_response_delta or lower_response_delta != endpoint_response_delta:
            failures.append("response_telescoping")
        denominator = row_specs[key].denominator
        lower_charge = (
            int(lower_data_1["edge_charge_residue"])
            + int(lower_data_2["edge_charge_residue"])
        ) % denominator
        upper_charge = (
            int(upper_data_1["edge_charge_residue"])
            + int(upper_data_2["edge_charge_residue"])
        ) % denominator
        endpoint_charge = (
            int(endpoint_data["class_residue"]) - int(root_data["class_residue"])
        ) % denominator
        if lower_charge != upper_charge or lower_charge != endpoint_charge:
            failures.append("class_charge_telescoping")
        diamond_record: dict[str, object] = {
            "n": key[0],
            "u": key[1],
            "root_node_id": root_node_id,
            "original_layers": (lower_layer, upper_layer),
            "relation": "D_(k-1)(D_j L) = D_j(D_k L)",
            "lower_first": {
                "dynamic_thresholds": (lower_layer, upper_layer - 1),
                "edge_ids": (lower_edge_1, lower_edge_2),
            },
            "upper_first": {
                "dynamic_thresholds": (upper_layer, lower_layer),
                "edge_ids": (upper_edge_1, upper_edge_2),
            },
            "subset_formula_endpoint": endpoints["subset_formula"],
            "endpoint_node_id": lower_endpoint,
            "source_delta": endpoint_source_delta,
            "response_delta_numerators": endpoint_response_delta,
            "class_charge_residue": endpoint_charge,
            "validation_failures": tuple(failures),
            "validation_ok": not failures,
        }
        cursor = connection.execute(
            """
            INSERT INTO diamonds (
                row_id, root_node_id, lower_layer, upper_layer,
                lower_first_edge_1, lower_first_edge_2,
                upper_first_edge_1, upper_first_edge_2,
                endpoint_node_id, validation_ok, payload
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                output_row_ids[key],
                root_node_id,
                lower_layer,
                upper_layer,
                lower_edge_1,
                lower_edge_2,
                upper_edge_1,
                upper_edge_2,
                lower_endpoint,
                int(not failures),
                _json_compact(diamond_record),
            ),
        )
        diamond_id = int(cursor.lastrowid)
        diamond_record["diamond_id"] = diamond_id
        persist_stream_acceptance(diamond_handle, diamond_record)
        operations_since_checkpoint += 1
        metadata["operations_processed"] = int(metadata["operations_processed"]) + 1
        if failures:
            record_failure("diamond_validation", diamond_record)
            checkpoint(label="diamond-failure", force_print=True)
            raise ProbeInvariantError(
                f"diamond {diamond_id} failed identities: {tuple(failures)}"
            )
        raise_if_signal_requested()

    try:
        for handled_signal in (signal.SIGTERM, signal.SIGHUP):
            previous_handler = signal.getsignal(handled_signal)
            signal.signal(handled_signal, remember_signal)
            previous_signal_handlers[handled_signal] = previous_handler
        checkpoint(label="start", force_print=True)
        root_nodes: list[tuple[tuple[int, int], int, dict[str, object]]] = []
        for key in rows:
            for profile in roots_by_row[key]:
                raise_if_signal_requested()
                node_id, node_data = ensure_node(key, profile.levels, deletion_target=False)
                root_nodes.append((key, node_id, node_data))
                raise_if_signal_requested()
        checkpoint(label="roots-loaded", force_print=True)

        for key, root_node_id, root_data in root_nodes:
            raise_if_signal_requested()
            height = int(root_data["height"])
            for height_threshold in range(1, height + 1):
                ensure_edge(
                    key,
                    root_node_id,
                    root_data,
                    height_threshold,
                    diamond_role=height >= 2,
                )
                raise_if_signal_requested()
                maybe_checkpoint("root-edge")
            metadata["selected_roots_processed"] = int(metadata["selected_roots_processed"]) + 1
            maybe_checkpoint("root")

        for key, root_node_id, root_data in root_nodes:
            raise_if_signal_requested()
            height = int(root_data["height"])
            for lower_layer, upper_layer in itertools.combinations(range(1, height + 1), 2):
                store_diamond(
                    key,
                    root_node_id,
                    root_data,
                    lower_layer,
                    upper_layer,
                )
                raise_if_signal_requested()
                maybe_checkpoint("diamond")

        raise_if_signal_requested()
        refresh_metadata()
        if int(metadata["root_edges"]) != expected_root_edges:
            raise ProbeInvariantError("root-edge count does not match the preregistered profile-height sum")
        if int(metadata["edges"]) != expected_unique_edges:
            raise ProbeInvariantError("unique-edge count does not match the preregistered edge set")
        if int(metadata["diamonds"]) != expected_diamonds:
            raise ProbeInvariantError("diamond count does not match the preregistered pair-of-layers sum")
        if int(metadata["validation_failures"]):
            raise ProbeInvariantError("probe completed with stored exact-validation failures")
        metadata["status"] = "complete"
        checkpoint(label="complete", force_print=True)
        checkpoint_result = connection.execute("PRAGMA wal_checkpoint(TRUNCATE)").fetchone()
        metadata["sqlite_wal_checkpoint"] = {
            "mode": "TRUNCATE",
            "busy": int(checkpoint_result[0]),
            "remaining_log_frames": int(checkpoint_result[1]),
            "checkpointed_frames": int(checkpoint_result[2]),
        }
        metadata["output_bytes"] = sum(
            path.stat().st_size
            for path in (
                database_path,
                node_csv_path,
                edge_jsonl_path,
                diamond_jsonl_path,
                failure_jsonl_path,
                row_csv_path,
            )
        )
        _write_json_atomic(metadata_path, metadata)
        _write_text_atomic(summary_path, _summary(metadata))
        return metadata
    except ProbeSignalInterruption as error:
        metadata["status"] = "interrupted / partial"
        metadata["warnings"] = [*metadata["warnings"], error.signal_name]
        checkpoint(label=error.signal_name.lower(), force_print=True)
        raise
    except KeyboardInterrupt:
        metadata["status"] = "interrupted / partial"
        metadata["warnings"] = [*metadata["warnings"], "KeyboardInterrupt"]
        checkpoint(label="interrupted", force_print=True)
        raise
    except Exception as error:
        metadata["status"] = "failed / partial"
        metadata["warnings"] = [
            *metadata["warnings"],
            f"{type(error).__name__}: {error}",
        ]
        checkpoint(label="failed", force_print=True)
        raise
    finally:
        for handled_signal, previous_handler in previous_signal_handlers.items():
            signal.signal(handled_signal, previous_handler)
        edge_handle.close()
        diamond_handle.close()
        failure_handle.close()
        connection.close()


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-database", type=Path, required=True)
    parser.add_argument("--input-metadata", type=Path, required=True)
    parser.add_argument("--rows", type=parse_rows, default=DEFAULT_ROWS)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=100)
    parser.add_argument("--progress-seconds", type=float, default=3.0)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    return parser


def main(argv: Iterable[str] | None = None) -> int:
    """CLI entry point."""
    args = _parser().parse_args(argv)
    run_probe(
        input_database=args.input_database,
        input_metadata=args.input_metadata,
        rows=args.rows,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        progress_seconds=args.progress_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=" ".join(sys.argv),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
