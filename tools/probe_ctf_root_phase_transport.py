#!/usr/bin/env python3
"""Audit the staged CTF indexed-phase and fixed-clock root transports.

The input is a completed ``probe_ctf_scale_orbits`` SQLite atlas.  This probe
reuses its row, profile, and membership provenance, checks every cyclic shift,
and stores only transport certificates and canonical representatives.  It does
not materialize rotated copies of the M1 state graph.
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
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_adversarial_admissibility_deficit import mechanical_increments  # noqa: E402
from tools.probe_constrained_rho_floor_loss import bridge_from_rooted, mechanical_weights  # noqa: E402
from tools.probe_ctf_cap_towers import cap_residues, parse_rows  # noqa: E402
from tools.probe_ctf_global_scale_wall import response_numerators  # noqa: E402
from tools.probe_ctf_scale_orbits import apply_bridge, class_order, debt_step  # noqa: E402

Vector = tuple[int, ...]
CapToken = tuple[int, int, int]
ReturnToken = tuple[int, int]

SCHEMA_VERSION = "ctf-m4a-root-phase-v1"
PROOF_AUDIT = "docs/research/integer-admissibility/descent-completion/cap-tower-first-return/archive/audits/ctf-root-phase-transport-proof-audit.md"
DEFAULT_ROWS = ((5, 3), (7, 4), (8, 5))

OBJECT_FIELDS = (
    "object_id",
    "input_profile_id",
    "n",
    "u",
    "object_type",
    "input_ordinal",
    "m1_status",
    "memberships",
    "phase_key",
    "phase_checks",
    "phase_checks_valid",
    "root_status",
    "root_key",
    "root_shift",
    "inverse_phase",
    "indexed_transport_unit",
    "physical_reroot_unit",
    "physical_residue_valid",
    "already_rooted",
    "roots_to_zero",
    "cap_transport_status",
    "return_transport_status",
    "inverse_reconstruction_valid",
)

ROW_FIELDS = (
    "n",
    "u",
    "objects",
    "profile_objects",
    "source_only_objects",
    "object_shift_checks",
    "row_shift_checks",
    "transport_failures",
    "rooted_objects",
    "distinct_roots",
    "collision_roots",
    "collision_members",
    "already_rooted_objects",
    "roots_to_zero_objects",
)

COLLISION_FIELDS = (
    "n",
    "u",
    "root_id",
    "root_key",
    "member_count",
    "has_collision",
    "root_is_zero",
    "includes_u5",
    "includes_non_u5",
    "member_object_ids",
)


@dataclass(frozen=True)
class RootData:
    """One fixed-clock canonical root and its inverse certificate."""

    gap: Vector
    rooted_gap: Vector
    rooted_bridge: Vector
    rooted_levels: Vector
    root_shift: int
    inverse_phase: int
    coboundary: Vector
    inverse_levels: Vector


def rotate(values: Sequence[int], shift: int) -> Vector:
    """Return the left cyclic rotation ``R_shift values``."""
    if not values:
        raise ValueError("cannot rotate an empty vector")
    size = len(values)
    normalized = shift % size
    data = tuple(int(value) for value in values)
    return data[normalized:] + data[:normalized]


def _encoded(values: Sequence[int]) -> str:
    return json.dumps(tuple(int(value) for value in values), separators=(",", ":"))


def _decode_vector(payload: str | None) -> Vector | None:
    if payload is None:
        return None
    decoded = json.loads(payload)
    if not isinstance(decoded, list):
        raise ValueError("encoded vector must be a JSON list")
    return tuple(int(value) for value in decoded)


def _digest(kind: str, payload: object) -> str:
    encoded = json.dumps(
        {"kind": kind, "payload": payload},
        separators=(",", ":"),
        sort_keys=True,
    ).encode()
    return hashlib.sha256(encoded).hexdigest()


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


def _write_csv_atomic(path: Path, fields: Sequence[str], rows: Iterable[dict[str, object]]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    temporary.replace(path)


def character_weights(increments: Sequence[int]) -> Vector:
    """Return the phase-zero-normalized cyclic cokernel weights."""
    if not increments:
        raise ValueError("increment word must be nonempty")
    size = len(increments)
    prefix = 0
    weights: list[int] = []
    for phase, increment in enumerate(increments):
        if increment not in (0, 1):
            raise ValueError("M4a pilot requires binary increments")
        weights.append((1 << (phase + prefix)) * 3 ** (size - 1 - phase))
        prefix += increment
    return tuple(weights)


def character(increments: Sequence[int], source: Sequence[int]) -> int:
    """Return the exact phase-zero-normalized cyclic character."""
    if len(increments) != len(source):
        raise ValueError("character data have incompatible dimensions")
    return sum(weight * value for weight, value in zip(character_weights(increments), source, strict=True))


def transport_unit(increments: Sequence[int], shift: int, denominator: int) -> int:
    """Return ``3^s 2^-E_s`` for the left-rotation convention."""
    if denominator <= 1 or denominator % 2 == 0:
        raise ValueError("transport unit requires an odd denominator above one")
    size = len(increments)
    normalized = shift % size
    exponent = sum(int(increments[index]) + 1 for index in range(normalized))
    return pow(3, normalized, denominator) * pow(2, -exponent, denominator) % denominator


def physical_reroot_transport(
    increments: Sequence[int],
    levels: Sequence[int],
    root: RootData,
    denominator: int,
) -> tuple[int, int, int, int]:
    """Return indexed and physical transport data for a fixed-clock root.

    The tuple is ``(indexed_unit, scale_exponent, scale_unit, physical_unit)``.
    The physical unit implements

    ``2^(H'-H+L_s) * 3^s * 2^-sum_{j<s}(a_j+1)`` modulo ``denominator``.
    """
    if len(increments) != len(levels) or len(levels) != len(root.rooted_levels):
        raise ValueError("physical reroot data have incompatible dimensions")
    shift = root.root_shift
    indexed_unit = transport_unit(increments, shift, denominator)
    scale_exponent = max(root.rooted_levels) - max(levels) + int(levels[shift])
    scale_unit = pow(2, scale_exponent, denominator)
    physical_unit = scale_unit * indexed_unit % denominator
    return indexed_unit, scale_exponent, scale_unit, physical_unit


def gap_word(increments: Sequence[int], levels: Sequence[int]) -> Vector:
    """Return ``gamma_t=a_t+L_t-L_(t+1)`` and validate legality."""
    if not increments or len(increments) != len(levels):
        raise ValueError("clock and profile have incompatible positive dimensions")
    size = len(levels)
    gap = tuple(int(increments[phase]) + int(levels[phase]) - int(levels[(phase + 1) % size]) for phase in range(size))
    if any(value < 0 for value in gap):
        raise ValueError("profile is not legal for its indexed clock")
    return gap


def root_from_gap(gap: Sequence[int]) -> tuple[int, Vector, Vector]:
    """Return unique coprime maximum-root shift, rooted gap, and bridge."""
    if not gap or any(value < 0 for value in gap):
        raise ValueError("gap word must be nonempty and nonnegative")
    values = tuple(int(value) for value in gap)
    size = len(values)
    zero_steps = sum(values)
    if math.gcd(size, zero_steps) != 1:
        raise ValueError("M4a canonical selector requires a coprime gap row")
    prefix = 0
    centered: list[int] = []
    for phase in range(size):
        centered.append(size * prefix - phase * zero_steps)
        prefix += values[phase]
    maximum = max(centered)
    roots = tuple(index for index, value in enumerate(centered) if value == maximum)
    if len(roots) != 1:
        raise ArithmeticError("coprime centered walk did not have a unique maximum")
    shift = roots[0]
    rooted_gap = rotate(values, shift)
    rooted_bridge = bridge_from_rooted(rooted_gap)
    if any(value < 0 for value in rooted_bridge):
        raise ArithmeticError("maximum-root bridge is negative")
    return shift, rooted_gap, rooted_bridge


def reconstruct_fixed_clock(
    rooted_gap: Sequence[int],
    inverse_phase: int,
    reference_increments: Sequence[int],
) -> Vector:
    """Reconstruct one normalized fixed-clock phase presentation."""
    if len(rooted_gap) != len(reference_increments):
        raise ValueError("root and reference clock have incompatible dimensions")
    presented_gap = rotate(rooted_gap, inverse_phase)
    path = [0]
    for increment, gap_value in zip(reference_increments, presented_gap, strict=True):
        path.append(path[-1] + int(increment) - int(gap_value))
    if path[-1] != path[0]:
        raise ArithmeticError("fixed-clock inverse did not close")
    minimum = min(path[:-1])
    return tuple(value - minimum for value in path[:-1])


def canonical_root(increments: Sequence[int], levels: Sequence[int]) -> RootData:
    """Return the fixed-clock root and reconstructive inverse for one profile."""
    if min(levels) != 0:
        raise ValueError("fixed-clock profile must be normalized by minimum zero")
    gap = gap_word(increments, levels)
    root_shift, rooted_gap, rooted_bridge = root_from_gap(gap)
    rooted_levels = rooted_bridge[:-1]
    inverse_phase = (-root_shift) % len(levels)
    inverse_levels = reconstruct_fixed_clock(rooted_gap, inverse_phase, increments)
    rotated_levels = rotate(levels, root_shift)
    coboundary = tuple(
        rooted - rotated + int(levels[root_shift])
        for rooted, rotated in zip(rooted_levels, rotated_levels, strict=True)
    )
    expected_coboundary = tuple(
        (phase * sum(increments)) // len(increments)
        - sum(int(increments[(root_shift + index) % len(increments)]) for index in range(phase))
        for phase in range(len(increments))
    )
    if coboundary != expected_coboundary:
        raise ArithmeticError("clock coboundary failed exact reconstruction")
    return RootData(
        gap=gap,
        rooted_gap=rooted_gap,
        rooted_bridge=rooted_bridge,
        rooted_levels=rooted_levels,
        root_shift=root_shift,
        inverse_phase=inverse_phase,
        coboundary=coboundary,
        inverse_levels=inverse_levels,
    )


def cyclic_components(mask: Sequence[bool]) -> tuple[tuple[int, int], ...]:
    """Return cyclic true components as ``(start,length)``."""
    if not mask or not any(mask):
        return ()
    size = len(mask)
    if all(mask):
        return ((0, size),)
    starts = tuple(phase for phase, value in enumerate(mask) if value and not mask[(phase - 1) % size])
    components: list[tuple[int, int]] = []
    for start in starts:
        length = 0
        while length < size and mask[(start + length) % size]:
            length += 1
        components.append((start, length))
    return tuple(components)


def cyclic_cap_tokens(levels: Sequence[int]) -> tuple[CapToken, ...]:
    """Return every positive superlevel component as a cyclic token."""
    if not levels or min(levels) < 0:
        raise ValueError("levels must be nonempty and nonnegative")
    return tuple(
        (height, start, length)
        for height in range(1, max(levels) + 1)
        for start, length in cyclic_components(tuple(level >= height for level in levels))
    )


def top_entrances(levels: Sequence[int]) -> Vector:
    """Return phases entering the cyclic top set."""
    if not levels:
        raise ValueError("levels must be nonempty")
    height = max(levels)
    if height == 0:
        return ()
    top = tuple(level == height for level in levels)
    return tuple(phase for phase in range(len(levels)) if not top[phase] and top[(phase + 1) % len(levels)])


def cyclic_return_tokens(levels: Sequence[int]) -> tuple[ReturnToken, ...]:
    """Return top-to-top arcs as ``(start,length)`` tokens."""
    entrances = top_entrances(levels)
    if not entrances:
        return ()
    size = len(levels)
    tokens: list[ReturnToken] = []
    for index, start in enumerate(entrances):
        stop = entrances[(index + 1) % len(entrances)]
        length = (stop - start) % size
        tokens.append((start, length or size))
    return tuple(tokens)


def rotate_cap_tokens(tokens: Sequence[CapToken], shift: int, size: int) -> tuple[CapToken, ...]:
    """Rotate cyclic cap tokens under the left phase convention."""
    return tuple(sorted((height, (start - shift) % size, length) for height, start, length in tokens))


def rotate_return_tokens(
    tokens: Sequence[ReturnToken],
    shift: int,
    size: int,
) -> tuple[ReturnToken, ...]:
    """Rotate cyclic return tokens under the left phase convention."""
    return tuple(sorted(((start - shift) % size, length) for start, length in tokens))


def profile_source(levels: Sequence[int]) -> Vector:
    """Return the canonically normalized dyadic source of one profile."""
    height = max(levels)
    return tuple(1 << (height - int(level)) for level in levels)


def profile_cap_residues(
    levels: Sequence[int],
    increments: Sequence[int],
    denominator: int,
) -> Vector:
    """Return exact cap-character residues in an arbitrary indexed phase."""
    height = max(levels)
    residues: list[int] = []
    for depth in range(height + 1):
        cap_source = tuple((1 << (height - int(level))) if height - int(level) <= depth else 0 for level in levels)
        residues.append(character(increments, cap_source) % denominator)
    return tuple(residues)


def _initialize_output_database(connection: sqlite3.Connection) -> None:
    connection.executescript(
        """
        CREATE TABLE rows (
            row_id INTEGER PRIMARY KEY,
            input_row_id INTEGER NOT NULL,
            n INTEGER NOT NULL,
            u INTEGER NOT NULL,
            z INTEGER NOT NULL,
            denominator INTEGER NOT NULL,
            reference_increments TEXT NOT NULL,
            reference_weights TEXT NOT NULL,
            clock_stabilizer TEXT NOT NULL,
            UNIQUE(n, u)
        );
        CREATE TABLE indexed_objects (
            object_id INTEGER PRIMARY KEY,
            input_profile_id INTEGER NOT NULL UNIQUE,
            row_id INTEGER NOT NULL,
            object_type TEXT NOT NULL,
            input_ordinal INTEGER,
            source TEXT NOT NULL,
            levels TEXT,
            height INTEGER,
            origins TEXT NOT NULL,
            m1_status TEXT NOT NULL,
            m1_residue INTEGER,
            m1_class_order INTEGER,
            m1_modular_start_state_id INTEGER,
            m1_carry_start_state_id INTEGER,
            m1_pair_start_id INTEGER,
            phase_key TEXT NOT NULL UNIQUE
        );
        CREATE TABLE memberships (
            object_id INTEGER NOT NULL,
            universe TEXT NOT NULL,
            stratum TEXT NOT NULL,
            construction_key TEXT NOT NULL,
            PRIMARY KEY(object_id, universe, stratum, construction_key)
        );
        CREATE TABLE phase_maps (
            object_id INTEGER PRIMARY KEY,
            phase_key TEXT NOT NULL,
            reference_shift INTEGER NOT NULL,
            inverse_shift INTEGER NOT NULL,
            stabilizer_shifts TEXT NOT NULL,
            orbit_size INTEGER NOT NULL,
            checked_shifts INTEGER NOT NULL,
            all_shifts_valid INTEGER NOT NULL
        );
        CREATE TABLE row_shift_checks (
            row_id INTEGER NOT NULL,
            shift INTEGER NOT NULL,
            transport_unit INTEGER NOT NULL,
            operator_checks INTEGER NOT NULL,
            operator_valid INTEGER NOT NULL,
            state_checks INTEGER NOT NULL,
            state_valid INTEGER NOT NULL,
            pair_checks INTEGER NOT NULL,
            pair_valid INTEGER NOT NULL,
            state_transport_digest TEXT NOT NULL,
            pair_transport_digest TEXT NOT NULL,
            all_valid INTEGER NOT NULL,
            PRIMARY KEY(row_id, shift)
        );
        CREATE TABLE object_shift_checks (
            object_id INTEGER NOT NULL,
            shift INTEGER NOT NULL,
            transport_unit INTEGER NOT NULL,
            target_clock_digest TEXT NOT NULL,
            target_source_digest TEXT NOT NULL,
            target_levels_digest TEXT,
            source_valid INTEGER NOT NULL,
            response_valid INTEGER NOT NULL,
            residue_valid INTEGER NOT NULL,
            class_order_valid INTEGER NOT NULL,
            scale_links_valid INTEGER NOT NULL,
            cap_tokens_valid INTEGER,
            cap_residues_valid INTEGER,
            return_tokens_valid INTEGER,
            root_invariant_valid INTEGER,
            all_valid INTEGER NOT NULL,
            PRIMARY KEY(object_id, shift)
        );
        CREATE TABLE rooted_profiles (
            root_id INTEGER PRIMARY KEY,
            row_id INTEGER NOT NULL,
            root_key TEXT NOT NULL UNIQUE,
            rooted_gap TEXT NOT NULL,
            rooted_bridge TEXT NOT NULL,
            rooted_levels TEXT NOT NULL,
            height INTEGER NOT NULL,
            source TEXT NOT NULL,
            response_numerators TEXT NOT NULL,
            residue INTEGER NOT NULL,
            class_order INTEGER NOT NULL,
            cap_residues TEXT NOT NULL,
            root_is_zero INTEGER NOT NULL,
            cap_transport_status TEXT NOT NULL,
            return_partition_status TEXT NOT NULL
        );
        CREATE TABLE root_maps (
            object_id INTEGER PRIMARY KEY,
            root_status TEXT NOT NULL,
            root_id INTEGER,
            root_key TEXT,
            root_shift INTEGER,
            inverse_phase INTEGER,
            clock_coboundary TEXT,
            inverse_reconstruction_valid INTEGER,
            already_rooted INTEGER,
            roots_to_zero INTEGER,
            indexed_transport_unit INTEGER,
            physical_scale_exponent INTEGER,
            physical_scale_unit INTEGER,
            physical_reroot_unit INTEGER,
            input_residue INTEGER,
            root_residue INTEGER,
            physical_residue_valid INTEGER,
            zero_status_valid INTEGER,
            residue_gcd_valid INTEGER,
            class_order_valid INTEGER,
            physical_transport_valid INTEGER,
            cap_transport_status TEXT NOT NULL,
            return_transport_status TEXT NOT NULL,
            input_height INTEGER,
            root_height INTEGER,
            collision_size INTEGER
        );
        CREATE TABLE indexed_cap_tokens (
            object_id INTEGER NOT NULL,
            height INTEGER NOT NULL,
            start INTEGER NOT NULL,
            length INTEGER NOT NULL,
            PRIMARY KEY(object_id, height, start, length)
        );
        CREATE TABLE rooted_cap_tokens (
            root_id INTEGER NOT NULL,
            height INTEGER NOT NULL,
            start INTEGER NOT NULL,
            length INTEGER NOT NULL,
            PRIMARY KEY(root_id, height, start, length)
        );
        CREATE TABLE indexed_return_arcs (
            object_id INTEGER NOT NULL,
            start INTEGER NOT NULL,
            length INTEGER NOT NULL,
            PRIMARY KEY(object_id, start, length)
        );
        CREATE TABLE rooted_return_arcs (
            root_id INTEGER NOT NULL,
            start INTEGER NOT NULL,
            length INTEGER NOT NULL,
            PRIMARY KEY(root_id, start, length)
        );
        CREATE TABLE root_collisions (
            root_id INTEGER PRIMARY KEY,
            root_key TEXT NOT NULL,
            member_count INTEGER NOT NULL,
            member_object_ids TEXT NOT NULL,
            has_collision INTEGER NOT NULL,
            root_is_zero INTEGER NOT NULL,
            includes_u5 INTEGER NOT NULL,
            includes_non_u5 INTEGER NOT NULL
        );
        """
    )


def _required_input_schema(connection: sqlite3.Connection) -> None:
    required = {
        "rows": {"row_id", "n", "u", "denominator", "increments", "weights"},
        "states": {
            "state_id",
            "row_id",
            "q",
            "parity_mask",
            "successor_id",
            "residue",
            "class_order",
        },
        "paired_states": {
            "pair_id",
            "row_id",
            "modular_state_id",
            "carry_state_id",
            "sync",
            "bit_difference",
            "successor_pair_id",
        },
        "profiles": {
            "profile_id",
            "row_id",
            "input_ordinal",
            "source",
            "levels",
            "height",
            "origins",
            "status",
            "response_numerators",
            "residue",
            "class_order",
            "modular_start_state_id",
            "carry_start_state_id",
            "pair_start_id",
            "top_modular_state_id",
            "top_carry_state_id",
        },
        "profile_memberships": {
            "profile_id",
            "universe",
            "stratum",
            "construction_key",
        },
    }
    tables = {row[0] for row in connection.execute("SELECT name FROM sqlite_master WHERE type = 'table'")}
    for table, columns in required.items():
        if table not in tables:
            raise ValueError(f"input M1 atlas is missing table {table!r}")
        actual = {row[1] for row in connection.execute(f"PRAGMA table_info({table})")}
        missing = columns - actual
        if missing:
            raise ValueError(f"input M1 table {table!r} is missing columns {sorted(missing)}")


def _derive_metadata_path(database_path: Path) -> Path:
    suffix = "_states.sqlite"
    if not database_path.name.endswith(suffix):
        raise ValueError("--input-metadata is required when the database name lacks _states.sqlite")
    return database_path.with_name(database_path.name[: -len(suffix)] + "_metadata.json")


def _validate_input_metadata(
    metadata_path: Path,
    database_path: Path,
    rows: Sequence[tuple[int, int]],
) -> dict[str, object]:
    if not metadata_path.exists():
        raise FileNotFoundError(metadata_path)
    metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    if metadata.get("status") != "complete":
        raise ValueError("M4a requires a completed M1 atlas")
    recorded_rows = {tuple(int(value) for value in row) for row in metadata.get("rows", [])}
    if not set(rows) <= recorded_rows:
        raise ValueError("requested M4a rows are absent from the completed M1 metadata")
    recorded_database = Path(str(metadata.get("database_path", "")))
    if recorded_database and recorded_database.exists():
        if recorded_database.resolve() != database_path.resolve():
            raise ValueError("M1 metadata points to a different state database")
    return metadata


def _phase_key(
    *,
    n: int,
    u: int,
    object_type: str,
    source: Vector,
    levels: Vector | None,
) -> str:
    payload = {
        "schema": SCHEMA_VERSION,
        "n": n,
        "u": u,
        "object_type": object_type,
        "source": source,
        "levels": levels,
    }
    return "phase:" + _digest("phase-key", payload)


def _root_key(*, n: int, u: int, rooted_gap: Vector) -> str:
    return "root:" + _digest(
        "root-key",
        {"schema": SCHEMA_VERSION, "n": n, "u": u, "rooted_gap": rooted_gap},
    )


def _state_rows(
    connection: sqlite3.Connection,
    input_row_id: int,
) -> dict[int, sqlite3.Row]:
    return {
        int(row["state_id"]): row
        for row in connection.execute(
            "SELECT * FROM states WHERE row_id = ? ORDER BY state_id",
            (input_row_id,),
        )
    }


def _pair_rows(
    connection: sqlite3.Connection,
    input_row_id: int,
) -> dict[int, sqlite3.Row]:
    return {
        int(row["pair_id"]): row
        for row in connection.execute(
            "SELECT * FROM paired_states WHERE row_id = ? ORDER BY pair_id",
            (input_row_id,),
        )
    }


def _record_failure(
    handle,
    metadata: dict[str, object],
    *,
    kind: str,
    n: int,
    u: int,
    detail: str,
    object_id: int | None = None,
    shift: int | None = None,
) -> None:
    payload = {
        "kind": kind,
        "n": n,
        "u": u,
        "object_id": object_id,
        "shift": shift,
        "detail": detail,
    }
    handle.write(json.dumps(payload, separators=(",", ":")) + "\n")
    handle.flush()
    metadata["transport_failures"] = int(metadata["transport_failures"]) + 1


def _verify_row_shift(  # noqa: C901
    *,
    input_connection: sqlite3.Connection,
    input_row_id: int,
    increments: Vector,
    denominator: int,
    shift: int,
    progress,
) -> dict[str, object]:
    shifted_increments = rotate(increments, shift)
    unit = transport_unit(increments, shift, denominator)
    operator_valid = True
    for phase in range(len(increments)):
        basis = tuple(int(index == phase) for index in range(len(increments)))
        operator_valid &= apply_bridge(shifted_increments, rotate(basis, shift)) == rotate(
            apply_bridge(increments, basis),
            shift,
        )

    states = _state_rows(input_connection, input_row_id)
    state_valid = True
    state_hasher = hashlib.sha256()
    for index, (state_id, row) in enumerate(states.items(), start=1):
        state = _decode_vector(row["q"])
        assert state is not None
        bits, successor = debt_step(increments, state)
        stored_mask = int(row["parity_mask"])
        state_valid &= stored_mask == sum(value << bit for bit, value in enumerate(bits))
        successor_id = row["successor_id"]
        if successor_id is not None:
            stored_successor = _decode_vector(states[int(successor_id)]["q"])
            state_valid &= stored_successor == successor
        shifted_state = rotate(state, shift)
        shifted_bits, shifted_successor = debt_step(shifted_increments, shifted_state)
        state_valid &= shifted_bits == rotate(bits, shift)
        state_valid &= shifted_successor == rotate(successor, shift)
        shifted_residue = character(shifted_increments, shifted_state) % denominator
        expected_residue = unit * int(row["residue"]) % denominator
        state_valid &= shifted_residue == expected_residue
        state_valid &= class_order(denominator, shifted_residue) == int(row["class_order"])
        state_hasher.update(
            json.dumps(
                (state_id, shifted_state, shifted_successor, shifted_residue),
                separators=(",", ":"),
            ).encode()
        )
        if index % 1000 == 0:
            progress("row-state")

    pairs = _pair_rows(input_connection, input_row_id)
    pair_valid = True
    pair_hasher = hashlib.sha256()
    for index, (pair_id, row) in enumerate(pairs.items(), start=1):
        modular_id = int(row["modular_state_id"])
        carry_id = int(row["carry_state_id"])
        modular = _decode_vector(states[modular_id]["q"])
        carry = _decode_vector(states[carry_id]["q"])
        sync = _decode_vector(row["sync"])
        difference = _decode_vector(row["bit_difference"])
        assert modular is not None and carry is not None and sync is not None and difference is not None
        expected_sync = tuple(left - right for left, right in zip(modular, carry, strict=True))
        expected_difference = tuple((left & 1) - (right & 1) for left, right in zip(modular, carry, strict=True))
        pair_valid &= sync == expected_sync
        pair_valid &= difference == expected_difference
        successor_pair_id = row["successor_pair_id"]
        if successor_pair_id is not None:
            successor_pair = pairs[int(successor_pair_id)]
            pair_valid &= states[modular_id]["successor_id"] == successor_pair["modular_state_id"]
            pair_valid &= states[carry_id]["successor_id"] == successor_pair["carry_state_id"]
        shifted_sync = rotate(sync, shift)
        shifted_difference = rotate(difference, shift)
        shifted_modular = rotate(modular, shift)
        shifted_carry = rotate(carry, shift)
        pair_valid &= shifted_sync == tuple(
            left - right for left, right in zip(shifted_modular, shifted_carry, strict=True)
        )
        pair_hasher.update(
            json.dumps(
                (pair_id, shifted_modular, shifted_carry, shifted_sync, shifted_difference),
                separators=(",", ":"),
            ).encode()
        )
        if index % 1000 == 0:
            progress("row-pair")

    return {
        "shift": shift,
        "transport_unit": unit,
        "operator_checks": len(increments),
        "operator_valid": int(operator_valid),
        "state_checks": len(states),
        "state_valid": int(state_valid),
        "pair_checks": len(pairs),
        "pair_valid": int(pair_valid),
        "state_transport_digest": state_hasher.hexdigest(),
        "pair_transport_digest": pair_hasher.hexdigest(),
        "all_valid": int(operator_valid and state_valid and pair_valid),
    }


def _scale_links_valid(
    *,
    profile: sqlite3.Row,
    states: dict[int, sqlite3.Row],
    pairs: dict[int, sqlite3.Row],
    increments: Vector,
    denominator: int,
    source: Vector,
    response: Vector,
) -> bool:
    if profile["status"] != "complete":
        return False
    modular_id = profile["modular_start_state_id"]
    carry_id = profile["carry_start_state_id"]
    pair_id = profile["pair_start_id"]
    if modular_id is None or carry_id is None or pair_id is None:
        return False
    modular = _decode_vector(states[int(modular_id)]["q"])
    carry = _decode_vector(states[int(carry_id)]["q"])
    if modular != source:
        return False
    floors = tuple(value // denominator for value in response)
    if carry != apply_bridge(increments, floors):
        return False
    pair = pairs[int(pair_id)]
    if int(pair["modular_state_id"]) != int(modular_id) or int(pair["carry_state_id"]) != int(carry_id):
        return False
    for field in ("top_modular_state_id", "top_carry_state_id"):
        state_id = profile[field]
        if state_id is not None and int(state_id) not in states:
            return False
    return True


def _insert_root(
    *,
    output_connection: sqlite3.Connection,
    row_id: int,
    n: int,
    u: int,
    increments: Vector,
    weights: Vector,
    denominator: int,
    root: RootData,
) -> tuple[int, str]:
    root_key = _root_key(n=n, u=u, rooted_gap=root.rooted_gap)
    rooted_levels = root.rooted_levels
    source = profile_source(rooted_levels)
    response = response_numerators(increments, source)
    residue = sum(value * weight for value, weight in zip(source, weights, strict=True)) % denominator
    cap_values = cap_residues(
        (*rooted_levels, rooted_levels[0]),
        weights=weights,
        denominator=denominator,
    )
    cursor = output_connection.execute(
        """
        INSERT OR IGNORE INTO rooted_profiles (
            row_id, root_key, rooted_gap, rooted_bridge, rooted_levels,
            height, source, response_numerators, residue, class_order,
            cap_residues, root_is_zero, cap_transport_status,
            return_partition_status
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            row_id,
            root_key,
            _encoded(root.rooted_gap),
            _encoded(root.rooted_bridge),
            _encoded(rooted_levels),
            max(rooted_levels),
            _encoded(source),
            _encoded(response),
            residue,
            class_order(denominator, residue),
            _encoded(cap_values),
            int(max(rooted_levels) == 0),
            "recomputed_normalized_legal_profile",
            ("not_applicable_height_zero" if max(rooted_levels) == 0 else "recomputed_positive_height_legal_profile"),
        ),
    )
    if cursor.rowcount:
        root_id = int(cursor.lastrowid)
        output_connection.executemany(
            """
            INSERT INTO rooted_cap_tokens (root_id, height, start, length)
            VALUES (?, ?, ?, ?)
            """,
            ((root_id, height, start, length) for height, start, length in cyclic_cap_tokens(rooted_levels)),
        )
        output_connection.executemany(
            """
            INSERT INTO rooted_return_arcs (root_id, start, length)
            VALUES (?, ?, ?)
            """,
            ((root_id, start, length) for start, length in cyclic_return_tokens(rooted_levels)),
        )
    else:
        root_id = int(
            output_connection.execute(
                "SELECT root_id FROM rooted_profiles WHERE root_key = ?",
                (root_key,),
            ).fetchone()[0]
        )
    return root_id, root_key


def _row_csv_rows(connection: sqlite3.Connection) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for row in connection.execute("SELECT row_id, n, u FROM rows ORDER BY n, u"):
        row_id = int(row["row_id"])
        counts = connection.execute(
            """
            SELECT
                COUNT(*) AS objects,
                COALESCE(SUM(object_type = 'profile'), 0) AS profile_objects,
                COALESCE(SUM(object_type = 'source_only'), 0) AS source_only_objects
            FROM indexed_objects WHERE row_id = ?
            """,
            (row_id,),
        ).fetchone()
        rooted = connection.execute(
            """
            SELECT
                COALESCE(SUM(root_status = 'rooted'), 0),
                COALESCE(SUM(already_rooted), 0),
                COALESCE(SUM(roots_to_zero), 0)
            FROM root_maps rm
            JOIN indexed_objects io ON io.object_id = rm.object_id
            WHERE io.row_id = ?
            """,
            (row_id,),
        ).fetchone()
        collision = connection.execute(
            """
            SELECT
                COUNT(DISTINCT rp.root_id),
                COALESCE(SUM(rc.has_collision), 0),
                COALESCE(SUM(CASE WHEN rc.has_collision THEN rc.member_count ELSE 0 END), 0)
            FROM rooted_profiles rp
            LEFT JOIN root_collisions rc ON rc.root_id = rp.root_id
            WHERE rp.row_id = ?
            """,
            (row_id,),
        ).fetchone()
        shift_checks = int(
            connection.execute(
                """
                SELECT COUNT(*) FROM object_shift_checks osc
                JOIN indexed_objects io ON io.object_id = osc.object_id
                WHERE io.row_id = ?
                """,
                (row_id,),
            ).fetchone()[0]
        )
        row_shift_checks = int(
            connection.execute(
                "SELECT COUNT(*) FROM row_shift_checks WHERE row_id = ?",
                (row_id,),
            ).fetchone()[0]
        )
        failures = int(
            connection.execute(
                """
                SELECT COUNT(*) FROM object_shift_checks osc
                JOIN indexed_objects io ON io.object_id = osc.object_id
                WHERE io.row_id = ? AND NOT osc.all_valid
                """,
                (row_id,),
            ).fetchone()[0]
        ) + int(
            connection.execute(
                "SELECT COUNT(*) FROM row_shift_checks WHERE row_id = ? AND NOT all_valid",
                (row_id,),
            ).fetchone()[0]
        )
        failures += int(
            connection.execute(
                """
                SELECT COUNT(*) FROM root_maps rm
                JOIN indexed_objects io ON io.object_id = rm.object_id
                WHERE io.row_id = ? AND rm.physical_transport_valid = 0
                """,
                (row_id,),
            ).fetchone()[0]
        )
        rows.append(
            {
                "n": row["n"],
                "u": row["u"],
                "objects": counts["objects"],
                "profile_objects": counts["profile_objects"],
                "source_only_objects": counts["source_only_objects"],
                "object_shift_checks": shift_checks,
                "row_shift_checks": row_shift_checks,
                "transport_failures": failures,
                "rooted_objects": rooted[0],
                "distinct_roots": collision[0],
                "collision_roots": collision[1],
                "collision_members": collision[2],
                "already_rooted_objects": rooted[1],
                "roots_to_zero_objects": rooted[2],
            }
        )
    return rows


def _collision_csv_rows(connection: sqlite3.Connection) -> list[dict[str, object]]:
    return [
        dict(row)
        for row in connection.execute(
            """
            SELECT r.n, r.u, rc.root_id, rc.root_key, rc.member_count,
                   rc.has_collision, rc.root_is_zero, rc.includes_u5,
                   rc.includes_non_u5, rc.member_object_ids
            FROM root_collisions rc
            JOIN rooted_profiles rp ON rp.root_id = rc.root_id
            JOIN rows r ON r.row_id = rp.row_id
            ORDER BY r.n, r.u, rc.root_key
            """
        )
    ]


def _summary(metadata: dict[str, object]) -> str:
    rows = ", ".join(f"({n},{u})" for n, u in metadata["rows"])
    return rf"""# CTF M4a Root and Phase Transport Pilot

Date: 2026-07-28
Status: {metadata["status"]}

- rows: `{rows}`
- M1 indexed objects: `{metadata["objects_processed"]}`
- profile objects with typed roots: `{metadata["rooted_objects"]}`
- source-only objects with typed N/A roots: `{metadata["source_only_objects"]}`
- object/shift checks: `{metadata["object_shift_checks"]}`
- row/shift graph checks: `{metadata["row_shift_checks"]}`
- transport failures: `{metadata["transport_failures"]}`
- distinct physical roots: `{metadata["distinct_roots"]}`
- collision roots: `{metadata["collision_roots"]}`
- already-canonical rooted objects: `{metadata["already_rooted_objects"]}`
- objects canonically rooting to height zero: `{metadata["roots_to_zero_objects"]}`
- transport database: [`{Path(str(metadata["database_path"])).name}`]({Path(str(metadata["database_path"])).name})
- indexed-object stream: [`{Path(str(metadata["object_path"])).name}`]({Path(str(metadata["object_path"])).name})
- root/collision table: [`{Path(str(metadata["collision_path"])).name}`]({Path(str(metadata["collision_path"])).name})
- row aggregates: [`{Path(str(metadata["row_path"])).name}`]({Path(str(metadata["row_path"])).name})
- failure witnesses: [`{Path(str(metadata["failure_path"])).name}`]({Path(str(metadata["failure_path"])).name})
- metadata: [`{Path(str(metadata["metadata_path"])).name}`]({Path(str(metadata["metadata_path"])).name})
- log: [`{Path(str(metadata["log_path"])).name}`]({Path(str(metadata["log_path"])).name})
- command: `{metadata["command"]}`
- detached session: `{metadata["session_name"]}`

This is a structural transport audit, not a motif analysis. Indexed phase
conjugacy and fixed-clock physical rooting have separate keys. Every cyclic
shift was checked without writing rotated copies of the M1 state graph.
Source-only controls retain phase transport and an explicit not-applicable
root status.
"""


def run_probe(  # noqa: C901, PLR0915
    *,
    input_database_path: Path,
    input_metadata_path: Path | None,
    rows: tuple[tuple[int, int], ...],
    output_prefix: Path,
    checkpoint_every: int,
    progress_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
) -> dict[str, object]:
    """Run the staged M4a transport audit and return final metadata."""
    if checkpoint_every < 1 or progress_seconds <= 0:
        raise ValueError("checkpoint and progress intervals must be positive")
    if not input_database_path.exists():
        raise FileNotFoundError(input_database_path)
    if not rows:
        raise ValueError("at least one row is required")
    metadata_source = input_metadata_path or _derive_metadata_path(input_database_path)
    input_metadata = _validate_input_metadata(metadata_source, input_database_path, rows)

    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    database_path = output_prefix.with_name(output_prefix.name + "_transport.sqlite")
    object_path = output_prefix.with_name(output_prefix.name + "_objects.csv")
    collision_path = output_prefix.with_name(output_prefix.name + "_collisions.csv")
    row_path = output_prefix.with_name(output_prefix.name + "_rows.csv")
    failure_path = output_prefix.with_name(output_prefix.name + "_failures.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    artifacts = (
        database_path,
        database_path.with_name(database_path.name + "-wal"),
        database_path.with_name(database_path.name + "-shm"),
        object_path,
        collision_path,
        row_path,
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
        "proof_audit": PROOF_AUDIT,
        "rows": [list(row) for row in rows],
        "input_database_path": str(input_database_path),
        "input_database_sha256": _sha256(input_database_path),
        "input_database_wal_bytes": (
            input_database_path.with_name(input_database_path.name + "-wal").stat().st_size
            if input_database_path.with_name(input_database_path.name + "-wal").exists()
            else 0
        ),
        "input_metadata_path": str(metadata_source),
        "input_metadata_sha256": _sha256(metadata_source),
        "input_m1_schema": input_metadata.get("profile_certificate_schema"),
        "checkpoint_every": checkpoint_every,
        "progress_seconds": progress_seconds,
        "objects_processed": 0,
        "profile_objects": 0,
        "source_only_objects": 0,
        "object_shift_checks": 0,
        "row_shift_checks": 0,
        "state_transport_checks": 0,
        "pair_transport_checks": 0,
        "transport_failures": 0,
        "physical_transport_checks": 0,
        "physical_transport_failures": 0,
        "rooted_objects": 0,
        "distinct_roots": 0,
        "collision_roots": 0,
        "collision_members": 0,
        "already_rooted_objects": 0,
        "roots_to_zero_objects": 0,
        "database_path": str(database_path),
        "object_path": str(object_path),
        "collision_path": str(collision_path),
        "row_path": str(row_path),
        "failure_path": str(failure_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "log_path": str(log_path),
        "session_name": session_name,
        "command": command,
        "started_unix": started,
    }

    input_uri = f"file:{input_database_path.resolve()}?mode=ro"
    input_connection = sqlite3.connect(input_uri, uri=True)
    input_connection.row_factory = sqlite3.Row
    input_connection.execute("PRAGMA query_only=ON")
    _required_input_schema(input_connection)

    output_connection = sqlite3.connect(database_path)
    output_connection.row_factory = sqlite3.Row
    output_connection.execute("PRAGMA journal_mode=WAL")
    output_connection.execute("PRAGMA synchronous=FULL")
    _initialize_output_database(output_connection)
    output_connection.commit()

    last_progress = started

    def progress(stage: str, *, force: bool = False) -> None:
        nonlocal last_progress
        now = time.time()
        if force or now - last_progress >= progress_seconds:
            print(
                f"[heartbeat] stage={stage} objects={metadata['objects_processed']} "
                f"object_shifts={metadata['object_shift_checks']} "
                f"row_shifts={metadata['row_shift_checks']} "
                f"failures={metadata['transport_failures']} elapsed={now - started:.2f}s",
                flush=True,
            )
            last_progress = now

    def checkpoint() -> None:
        output_connection.commit()
        metadata["elapsed_seconds"] = time.time() - started
        _write_json_atomic(metadata_path, metadata)
        _write_csv_atomic(row_path, ROW_FIELDS, _row_csv_rows(output_connection))
        _write_csv_atomic(collision_path, COLLISION_FIELDS, _collision_csv_rows(output_connection))
        summary_path.write_text(_summary(metadata), encoding="utf-8")

    selected = set(rows)
    row_records = [
        row
        for row in input_connection.execute("SELECT * FROM rows ORDER BY n, u")
        if (int(row["n"]), int(row["u"])) in selected
    ]
    if {(int(row["n"]), int(row["u"])) for row in row_records} != selected:
        raise ValueError("requested rows are absent from the M1 database")
    incomplete = int(
        input_connection.execute(
            f"""
            SELECT COUNT(*) FROM profiles p
            JOIN rows r ON r.row_id = p.row_id
            WHERE (r.n, r.u) IN ({",".join("(?, ?)" for _ in rows)})
              AND p.status != 'complete'
            """,
            tuple(value for row in rows for value in row),
        ).fetchone()[0]
    )
    if incomplete:
        raise ValueError("M4a requires every selected M1 profile to be complete")

    with (
        object_path.open("x", newline="", encoding="utf-8") as object_handle,
        failure_path.open("x", encoding="utf-8") as failure_handle,
    ):
        object_writer = csv.DictWriter(object_handle, fieldnames=OBJECT_FIELDS)
        object_writer.writeheader()
        object_handle.flush()
        checkpoint()

        for output_row_id, input_row in enumerate(row_records, start=1):
            input_row_id = int(input_row["row_id"])
            n = int(input_row["n"])
            u = int(input_row["u"])
            z = n - u
            denominator = int(input_row["denominator"])
            increments = _decode_vector(input_row["increments"])
            weights = _decode_vector(input_row["weights"])
            assert increments is not None and weights is not None
            expected_increments = mechanical_increments(u, z)
            expected_weights = mechanical_weights(u, z)
            if (
                increments != expected_increments
                or weights != expected_weights
                or denominator != (1 << n) - 3**u
                or denominator <= 1
                or math.gcd(u, z) != 1
            ):
                raise ValueError(f"M1 row {(n, u)} violates the M4a staged scope")
            stabilizer = tuple(shift for shift in range(u) if rotate(increments, shift) == increments)
            if stabilizer != (0,):
                raise ArithmeticError(f"coprime clock {(n, u)} has a nontrivial stabilizer")
            output_connection.execute(
                """
                INSERT INTO rows (
                    row_id, input_row_id, n, u, z, denominator,
                    reference_increments, reference_weights, clock_stabilizer
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    output_row_id,
                    input_row_id,
                    n,
                    u,
                    z,
                    denominator,
                    _encoded(increments),
                    _encoded(weights),
                    _encoded(stabilizer),
                ),
            )
            output_connection.commit()

            states = _state_rows(input_connection, input_row_id)
            pairs = _pair_rows(input_connection, input_row_id)
            for shift in range(u):
                check = _verify_row_shift(
                    input_connection=input_connection,
                    input_row_id=input_row_id,
                    increments=increments,
                    denominator=denominator,
                    shift=shift,
                    progress=progress,
                )
                output_connection.execute(
                    """
                    INSERT INTO row_shift_checks (
                        row_id, shift, transport_unit, operator_checks,
                        operator_valid, state_checks, state_valid, pair_checks,
                        pair_valid, state_transport_digest,
                        pair_transport_digest, all_valid
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        output_row_id,
                        check["shift"],
                        check["transport_unit"],
                        check["operator_checks"],
                        check["operator_valid"],
                        check["state_checks"],
                        check["state_valid"],
                        check["pair_checks"],
                        check["pair_valid"],
                        check["state_transport_digest"],
                        check["pair_transport_digest"],
                        check["all_valid"],
                    ),
                )
                metadata["row_shift_checks"] = int(metadata["row_shift_checks"]) + 1
                metadata["state_transport_checks"] = int(metadata["state_transport_checks"]) + int(
                    check["state_checks"]
                )
                metadata["pair_transport_checks"] = int(metadata["pair_transport_checks"]) + int(check["pair_checks"])
                if not check["all_valid"]:
                    _record_failure(
                        failure_handle,
                        metadata,
                        kind="row_shift_transport",
                        n=n,
                        u=u,
                        shift=shift,
                        detail=json.dumps(check, separators=(",", ":")),
                    )
                progress("row-shift")
            output_connection.commit()

            profiles = input_connection.execute(
                "SELECT * FROM profiles WHERE row_id = ? ORDER BY profile_id",
                (input_row_id,),
            )
            for profile in profiles:
                object_id = int(profile["profile_id"])
                source = _decode_vector(profile["source"])
                levels = _decode_vector(profile["levels"])
                response = _decode_vector(profile["response_numerators"])
                assert source is not None and response is not None
                object_type = "profile" if levels is not None else "source_only"
                phase_key = _phase_key(
                    n=n,
                    u=u,
                    object_type=object_type,
                    source=source,
                    levels=levels,
                )
                memberships = list(
                    input_connection.execute(
                        """
                        SELECT universe, stratum, construction_key
                        FROM profile_memberships
                        WHERE profile_id = ?
                        ORDER BY universe, stratum, construction_key
                        """,
                        (object_id,),
                    )
                )
                membership_names = tuple(sorted({str(row["universe"]) for row in memberships}))
                output_connection.execute(
                    """
                    INSERT INTO indexed_objects (
                        object_id, input_profile_id, row_id, object_type,
                        input_ordinal, source, levels, height, origins,
                        m1_status, m1_residue, m1_class_order,
                        m1_modular_start_state_id, m1_carry_start_state_id,
                        m1_pair_start_id, phase_key
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        object_id,
                        object_id,
                        output_row_id,
                        object_type,
                        profile["input_ordinal"],
                        _encoded(source),
                        _encoded(levels) if levels is not None else None,
                        profile["height"],
                        profile["origins"],
                        profile["status"],
                        profile["residue"],
                        profile["class_order"],
                        profile["modular_start_state_id"],
                        profile["carry_start_state_id"],
                        profile["pair_start_id"],
                        phase_key,
                    ),
                )
                output_connection.executemany(
                    """
                    INSERT INTO memberships (
                        object_id, universe, stratum, construction_key
                    ) VALUES (?, ?, ?, ?)
                    """,
                    (
                        (
                            object_id,
                            row["universe"],
                            row["stratum"],
                            row["construction_key"],
                        )
                        for row in memberships
                    ),
                )

                scale_valid = _scale_links_valid(
                    profile=profile,
                    states=states,
                    pairs=pairs,
                    increments=increments,
                    denominator=denominator,
                    source=source,
                    response=response,
                )
                base_cap_tokens = cyclic_cap_tokens(levels) if levels is not None else ()
                base_returns = cyclic_return_tokens(levels) if levels is not None else ()
                base_cap_residues = profile_cap_residues(levels, increments, denominator) if levels is not None else ()
                root = canonical_root(increments, levels) if levels is not None else None
                object_checks_valid = True
                for shift in range(u):
                    unit = transport_unit(increments, shift, denominator)
                    shifted_increments = rotate(increments, shift)
                    shifted_source = rotate(source, shift)
                    shifted_response = response_numerators(shifted_increments, shifted_source)
                    response_floors = tuple(value // denominator for value in response)
                    source_valid = apply_bridge(
                        shifted_increments,
                        rotate(response_floors, shift),
                    ) == rotate(
                        apply_bridge(increments, response_floors),
                        shift,
                    )
                    response_valid = shifted_response == rotate(response, shift)
                    shifted_residue = character(shifted_increments, shifted_source) % denominator
                    residue_valid = shifted_residue == unit * int(profile["residue"]) % denominator
                    order_valid = class_order(denominator, shifted_residue) == int(profile["class_order"])
                    cap_valid: int | None = None
                    cap_residue_valid: int | None = None
                    return_valid: int | None = None
                    root_valid: int | None = None
                    shifted_levels: Vector | None = None
                    if levels is not None and root is not None:
                        shifted_levels = rotate(levels, shift)
                        cap_valid = int(
                            tuple(sorted(cyclic_cap_tokens(shifted_levels)))
                            == rotate_cap_tokens(base_cap_tokens, shift, u)
                        )
                        shifted_cap_residues = profile_cap_residues(
                            shifted_levels,
                            shifted_increments,
                            denominator,
                        )
                        cap_residue_valid = int(
                            shifted_cap_residues == tuple(unit * value % denominator for value in base_cap_residues)
                        )
                        if max(levels) > 0:
                            return_valid = int(
                                tuple(sorted(cyclic_return_tokens(shifted_levels)))
                                == rotate_return_tokens(base_returns, shift, u)
                            )
                        shifted_gap = gap_word(shifted_increments, shifted_levels)
                        _, shifted_root_gap, shifted_root_bridge = root_from_gap(shifted_gap)
                        root_valid = int(
                            shifted_root_gap == root.rooted_gap and shifted_root_bridge == root.rooted_bridge
                        )
                    check_values = (
                        int(source_valid),
                        int(response_valid),
                        int(residue_valid),
                        int(order_valid),
                        int(scale_valid),
                        cap_valid,
                        cap_residue_valid,
                        return_valid,
                        root_valid,
                    )
                    applicable = tuple(value for value in check_values if value is not None)
                    all_valid = int(all(applicable))
                    object_checks_valid &= bool(all_valid)
                    output_connection.execute(
                        """
                        INSERT INTO object_shift_checks (
                            object_id, shift, transport_unit,
                            target_clock_digest, target_source_digest,
                            target_levels_digest, source_valid, response_valid,
                            residue_valid, class_order_valid, scale_links_valid,
                            cap_tokens_valid, cap_residues_valid,
                            return_tokens_valid, root_invariant_valid, all_valid
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                        """,
                        (
                            object_id,
                            shift,
                            unit,
                            _digest("clock", shifted_increments),
                            _digest("source", shifted_source),
                            _digest("levels", shifted_levels) if shifted_levels is not None else None,
                            int(source_valid),
                            int(response_valid),
                            int(residue_valid),
                            int(order_valid),
                            int(scale_valid),
                            cap_valid,
                            cap_residue_valid,
                            return_valid,
                            root_valid,
                            all_valid,
                        ),
                    )
                    metadata["object_shift_checks"] = int(metadata["object_shift_checks"]) + 1
                    if not all_valid:
                        _record_failure(
                            failure_handle,
                            metadata,
                            kind="object_shift_transport",
                            n=n,
                            u=u,
                            object_id=object_id,
                            shift=shift,
                            detail=json.dumps(check_values, separators=(",", ":")),
                        )

                output_connection.execute(
                    """
                    INSERT INTO phase_maps (
                        object_id, phase_key, reference_shift, inverse_shift,
                        stabilizer_shifts, orbit_size, checked_shifts,
                        all_shifts_valid
                    ) VALUES (?, ?, 0, 0, ?, ?, ?, ?)
                    """,
                    (
                        object_id,
                        phase_key,
                        _encoded((0,)),
                        u,
                        u,
                        int(object_checks_valid),
                    ),
                )

                root_status = "not_applicable_source_only"
                root_key: str | None = None
                root_shift: int | None = None
                inverse_phase: int | None = None
                already_rooted: int | None = None
                roots_to_zero: int | None = None
                inverse_valid: int | None = None
                root_id: int | None = None
                indexed_transport_value: int | None = None
                physical_scale_exponent: int | None = None
                physical_scale_unit: int | None = None
                physical_reroot_unit: int | None = None
                input_residue: int | None = None
                root_residue: int | None = None
                physical_residue_valid: int | None = None
                zero_status_valid: int | None = None
                residue_gcd_valid: int | None = None
                rooted_class_order_valid: int | None = None
                physical_transport_valid: int | None = None
                cap_transport_status = "not_applicable_source_only"
                return_transport_status = "not_applicable_source_only"
                if levels is not None and root is not None:
                    if profile_source(levels) != source:
                        _record_failure(
                            failure_handle,
                            metadata,
                            kind="profile_source_mismatch",
                            n=n,
                            u=u,
                            object_id=object_id,
                            detail="M1 levels do not reconstruct the stored dyadic source",
                        )
                    root_id, root_key = _insert_root(
                        output_connection=output_connection,
                        row_id=output_row_id,
                        n=n,
                        u=u,
                        increments=increments,
                        weights=weights,
                        denominator=denominator,
                        root=root,
                    )
                    root_status = "rooted"
                    root_shift = root.root_shift
                    inverse_phase = root.inverse_phase
                    inverse_valid = int(root.inverse_levels == levels)
                    already_rooted = int(root.rooted_levels == levels)
                    roots_to_zero = int(max(root.rooted_levels) == 0)
                    root_record = output_connection.execute(
                        "SELECT * FROM rooted_profiles WHERE root_id = ?",
                        (root_id,),
                    ).fetchone()
                    if root_record is None:
                        raise ArithmeticError("inserted physical root is absent")
                    (
                        indexed_transport_value,
                        physical_scale_exponent,
                        physical_scale_unit,
                        physical_reroot_unit,
                    ) = physical_reroot_transport(
                        increments,
                        levels,
                        root,
                        denominator,
                    )
                    input_residue = int(profile["residue"])
                    root_residue = int(root_record["residue"])
                    physical_residue_valid = int(root_residue == physical_reroot_unit * input_residue % denominator)
                    zero_status_valid = int((root_residue == 0) == (input_residue == 0))
                    residue_gcd_valid = int(math.gcd(denominator, root_residue) == math.gcd(denominator, input_residue))
                    rooted_class_order_valid = int(
                        int(root_record["class_order"])
                        == int(profile["class_order"])
                        == class_order(denominator, root_residue)
                    )
                    physical_transport_valid = int(
                        physical_residue_valid and zero_status_valid and residue_gcd_valid and rooted_class_order_valid
                    )
                    cap_transport_status = "recomputed_normalized_legal_profile"
                    return_transport_status = (
                        "not_applicable_root_height_zero"
                        if max(root.rooted_levels) == 0
                        else "recomputed_positive_height_legal_profile"
                    )
                    metadata["physical_transport_checks"] = int(metadata["physical_transport_checks"]) + 1
                    if not physical_transport_valid:
                        metadata["physical_transport_failures"] = int(metadata["physical_transport_failures"]) + 1
                        _record_failure(
                            failure_handle,
                            metadata,
                            kind="physical_reroot_transport",
                            n=n,
                            u=u,
                            object_id=object_id,
                            shift=root.root_shift,
                            detail=json.dumps(
                                {
                                    "input_residue": input_residue,
                                    "root_residue": root_residue,
                                    "indexed_unit": indexed_transport_value,
                                    "scale_exponent": physical_scale_exponent,
                                    "scale_unit": physical_scale_unit,
                                    "physical_unit": physical_reroot_unit,
                                    "physical_residue_valid": physical_residue_valid,
                                    "zero_status_valid": zero_status_valid,
                                    "residue_gcd_valid": residue_gcd_valid,
                                    "class_order_valid": rooted_class_order_valid,
                                },
                                separators=(",", ":"),
                            ),
                        )
                    if "U5" in membership_names and not already_rooted:
                        _record_failure(
                            failure_handle,
                            metadata,
                            kind="raw_u5_not_already_rooted",
                            n=n,
                            u=u,
                            object_id=object_id,
                            detail="a raw CTF-E1 object changed under canonical rooting",
                        )
                    if not inverse_valid:
                        _record_failure(
                            failure_handle,
                            metadata,
                            kind="root_inverse_failure",
                            n=n,
                            u=u,
                            object_id=object_id,
                            detail="rooted gap plus inverse phase did not reconstruct levels",
                        )
                    output_connection.executemany(
                        """
                        INSERT INTO indexed_cap_tokens (
                            object_id, height, start, length
                        ) VALUES (?, ?, ?, ?)
                        """,
                        ((object_id, height, start, length) for height, start, length in base_cap_tokens),
                    )
                    output_connection.executemany(
                        """
                        INSERT INTO indexed_return_arcs (
                            object_id, start, length
                        ) VALUES (?, ?, ?)
                        """,
                        ((object_id, start, length) for start, length in base_returns),
                    )
                    metadata["rooted_objects"] = int(metadata["rooted_objects"]) + 1
                    metadata["already_rooted_objects"] = int(metadata["already_rooted_objects"]) + int(already_rooted)
                    metadata["roots_to_zero_objects"] = int(metadata["roots_to_zero_objects"]) + int(roots_to_zero)
                else:
                    metadata["source_only_objects"] = int(metadata["source_only_objects"]) + 1

                output_connection.execute(
                    """
                    INSERT INTO root_maps (
                        object_id, root_status, root_id, root_key, root_shift,
                        inverse_phase, clock_coboundary,
                        inverse_reconstruction_valid, already_rooted,
                        roots_to_zero, indexed_transport_unit,
                        physical_scale_exponent, physical_scale_unit,
                        physical_reroot_unit, input_residue, root_residue,
                        physical_residue_valid, zero_status_valid,
                        residue_gcd_valid, class_order_valid,
                        physical_transport_valid, cap_transport_status,
                        return_transport_status, input_height, root_height
                    ) VALUES (
                        ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?,
                        ?, ?, ?, ?, ?, ?, ?, ?
                    )
                    """,
                    (
                        object_id,
                        root_status,
                        root_id,
                        root_key,
                        root_shift,
                        inverse_phase,
                        _encoded(root.coboundary) if root is not None else None,
                        inverse_valid,
                        already_rooted,
                        roots_to_zero,
                        indexed_transport_value,
                        physical_scale_exponent,
                        physical_scale_unit,
                        physical_reroot_unit,
                        input_residue,
                        root_residue,
                        physical_residue_valid,
                        zero_status_valid,
                        residue_gcd_valid,
                        rooted_class_order_valid,
                        physical_transport_valid,
                        cap_transport_status,
                        return_transport_status,
                        max(levels) if levels is not None else None,
                        max(root.rooted_levels) if root is not None else None,
                    ),
                )
                metadata["profile_objects"] = int(metadata["profile_objects"]) + int(object_type == "profile")
                metadata["objects_processed"] = int(metadata["objects_processed"]) + 1
                object_writer.writerow(
                    {
                        "object_id": object_id,
                        "input_profile_id": object_id,
                        "n": n,
                        "u": u,
                        "object_type": object_type,
                        "input_ordinal": profile["input_ordinal"],
                        "m1_status": profile["status"],
                        "memberships": json.dumps(membership_names, separators=(",", ":")),
                        "phase_key": phase_key,
                        "phase_checks": u,
                        "phase_checks_valid": int(object_checks_valid),
                        "root_status": root_status,
                        "root_key": root_key,
                        "root_shift": root_shift,
                        "inverse_phase": inverse_phase,
                        "indexed_transport_unit": indexed_transport_value,
                        "physical_reroot_unit": physical_reroot_unit,
                        "physical_residue_valid": physical_residue_valid,
                        "already_rooted": already_rooted,
                        "roots_to_zero": roots_to_zero,
                        "cap_transport_status": cap_transport_status,
                        "return_transport_status": return_transport_status,
                        "inverse_reconstruction_valid": inverse_valid,
                    }
                )
                object_handle.flush()
                if int(metadata["objects_processed"]) % checkpoint_every == 0:
                    checkpoint()
                    progress("checkpoint", force=True)
                else:
                    progress("object")

        output_connection.commit()
        output_connection.execute("DELETE FROM root_collisions")
        collision_groups = output_connection.execute(
            """
            SELECT rp.root_id, rp.root_key, rp.root_is_zero,
                   COUNT(rm.object_id) AS member_count,
                   json_group_array(rm.object_id) AS member_object_ids,
                   MAX(CASE WHEN m.universe = 'U5' THEN 1 ELSE 0 END) AS includes_u5,
                   MAX(CASE WHEN m.universe IS NULL OR m.universe != 'U5' THEN 1 ELSE 0 END)
                       AS includes_non_u5
            FROM rooted_profiles rp
            JOIN root_maps rm ON rm.root_id = rp.root_id
            LEFT JOIN memberships m ON m.object_id = rm.object_id
            GROUP BY rp.root_id, rp.root_key, rp.root_is_zero
            ORDER BY rp.root_id
            """
        ).fetchall()
        for group in collision_groups:
            member_ids = tuple(sorted(set(int(value) for value in json.loads(group["member_object_ids"]))))
            member_count = len(member_ids)
            includes_u5 = int(
                output_connection.execute(
                    f"""
                    SELECT EXISTS(
                        SELECT 1 FROM memberships
                        WHERE universe = 'U5'
                          AND object_id IN ({",".join("?" for _ in member_ids)})
                    )
                    """,
                    member_ids,
                ).fetchone()[0]
            )
            includes_non_u5 = int(
                output_connection.execute(
                    f"""
                    SELECT EXISTS(
                        SELECT 1 FROM indexed_objects io
                        WHERE io.object_id IN ({",".join("?" for _ in member_ids)})
                          AND NOT EXISTS (
                              SELECT 1 FROM memberships m
                              WHERE m.object_id = io.object_id AND m.universe = 'U5'
                          )
                    )
                    """,
                    member_ids,
                ).fetchone()[0]
            )
            output_connection.execute(
                """
                INSERT INTO root_collisions (
                    root_id, root_key, member_count, member_object_ids,
                    has_collision, root_is_zero, includes_u5, includes_non_u5
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    group["root_id"],
                    group["root_key"],
                    member_count,
                    _encoded(member_ids),
                    int(member_count > 1),
                    group["root_is_zero"],
                    includes_u5,
                    includes_non_u5,
                ),
            )
            output_connection.execute(
                "UPDATE root_maps SET collision_size = ? WHERE root_id = ?",
                (member_count, group["root_id"]),
            )

        u5_duplicate_roots = int(
            output_connection.execute(
                """
                SELECT COUNT(*) FROM (
                    SELECT rm.root_id
                    FROM root_maps rm
                    JOIN memberships m ON m.object_id = rm.object_id
                    WHERE m.universe = 'U5'
                    GROUP BY rm.root_id
                    HAVING COUNT(DISTINCT rm.object_id) > 1
                )
                """
            ).fetchone()[0]
        )
        if u5_duplicate_roots:
            _record_failure(
                failure_handle,
                metadata,
                kind="raw_u5_physical_duplicate",
                n=0,
                u=0,
                detail=f"{u5_duplicate_roots} rooted keys have multiple U5 objects",
            )

        output_connection.commit()
        metadata["distinct_roots"] = int(
            output_connection.execute("SELECT COUNT(*) FROM rooted_profiles").fetchone()[0]
        )
        metadata["collision_roots"] = int(
            output_connection.execute("SELECT COUNT(*) FROM root_collisions WHERE has_collision").fetchone()[0]
        )
        metadata["collision_members"] = int(
            output_connection.execute(
                "SELECT COALESCE(SUM(member_count), 0) FROM root_collisions WHERE has_collision"
            ).fetchone()[0]
        )
        metadata["status"] = (
            "complete" if int(metadata["transport_failures"]) == 0 else "complete with transport failures"
        )
        metadata["elapsed_seconds"] = time.time() - started
        checkpoint_result = output_connection.execute("PRAGMA wal_checkpoint(TRUNCATE)").fetchone()
        metadata["sqlite_wal_checkpoint"] = {
            "busy": int(checkpoint_result[0]),
            "checkpointed_frames": int(checkpoint_result[1]),
            "remaining_log_frames": int(checkpoint_result[2]),
        }
        checkpoint()
        progress("complete", force=True)

    input_connection.close()
    output_connection.close()
    return metadata


def build_parser() -> argparse.ArgumentParser:
    """Return the command-line parser."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-database", type=Path, required=True)
    parser.add_argument("--input-metadata", type=Path)
    parser.add_argument(
        "--rows",
        type=parse_rows,
        default=DEFAULT_ROWS,
        help="comma-separated staged n:u rows",
    )
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=100)
    parser.add_argument("--progress-seconds", type=float, default=3.0)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the command-line probe."""
    parser = build_parser()
    args = parser.parse_args(argv)
    command = shlex.join(sys.argv if argv is None else (parser.prog, *argv))
    metadata = run_probe(
        input_database_path=args.input_database,
        input_metadata_path=args.input_metadata,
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
