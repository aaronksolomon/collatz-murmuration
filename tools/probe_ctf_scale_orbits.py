#!/usr/bin/env python3
"""Build the staged exact CTF modular/Archimedean scale-orbit atlas."""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import itertools
import json
import math
import sqlite3
import sys
import time
from collections import Counter, defaultdict
from collections.abc import Callable, Iterable, Sequence
from dataclasses import dataclass, field
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_adversarial_admissibility_deficit import mechanical_increments  # noqa: E402
from tools.probe_constrained_rho_floor_loss import mechanical_weights  # noqa: E402
from tools.probe_ctf_cap_towers import cap_residues, parse_rows  # noqa: E402
from tools.probe_ctf_digit_excursions import interval_phases, top_entrances  # noqa: E402
from tools.probe_ctf_global_scale_wall import response_numerators, strict_dyadic_depth  # noqa: E402

Vector = tuple[int, ...]
Membership = tuple[str, str, str]
ProgressCallback = Callable[[str], None]

MIN_REUSE_FRACTION = 0.25
MIN_ATTEMPTED_TO_DISTINCT_RATIO = 4 / 3
MAX_PERIOD_TO_SHADOW_FACTOR = 2
TRANSIENT_U_FACTOR = 4
MAX_PROJECTED_RUNTIME_SECONDS = 2 * 60 * 60
MAX_PROJECTED_OUTPUT_BYTES = 5 * 1024**3
PROFILE_CERTIFICATE_SCHEMA = "ctf-m1-vector-profile-v1"
DEFAULT_FULL_RESPONSE_BASELINE_SECONDS = 117.51368808746338
DEFAULT_FULL_RESPONSE_BASELINE_PROVENANCE = (
    "working_data/cap_tower_first_return/"
    "ctf_global_scale_wall_full_20260728_metadata.json:elapsed_seconds"
)


@dataclass(frozen=True)
class OrbitResolution:
    """Compact certificate locating one state relative to its eventual cycle."""

    transient: int
    cycle_id: str
    entry_state_id: int
    entry_offset: int
    period: int


@dataclass
class SourceSpec:
    """One exact source with every retained construction provenance tag."""

    n: int
    u: int
    source: Vector
    levels: Vector | None = None
    input_ordinal: int | None = None
    input_cap_residues: tuple[int, ...] | None = None
    memberships: set[Membership] = field(default_factory=set)
    origins: set[int] = field(default_factory=set)

    @property
    def is_input_legal(self) -> bool:
        return self.input_ordinal is not None


class OrbitMaterializationLimit(RuntimeError):
    """Raised before a literal orbit would exceed its preregistered cap."""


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


def _encoded(values: Sequence[int]) -> str:
    return json.dumps(tuple(values), separators=(",", ":"))


def _json_bytes(payload: object) -> int:
    return len(json.dumps(payload, separators=(",", ":")).encode())


def evaluate_profile_warning_gates(
    *,
    period: int,
    shadow_period: int,
    transient: int,
    u: int,
    height: int | None,
    certificate_bytes: int,
    explicit_orbit_bytes: int,
) -> dict[str, int | None]:
    """Evaluate the preregistered per-profile M1 warning gates."""
    if (
        period < 1
        or shadow_period < 1
        or transient < 0
        or u < 1
        or (height is not None and height < 0)
        or certificate_bytes < 0
        or explicit_orbit_bytes < 0
    ):
        raise ValueError("invalid per-profile warning-gate input")
    transient_bound = None if height is None else TRANSIENT_U_FACTOR * u + height
    return {
        "period_shadow_warning": int(period > MAX_PERIOD_TO_SHADOW_FACTOR * shadow_period),
        "transient_bound": transient_bound,
        "transient_bound_warning": (None if transient_bound is None else int(transient > transient_bound)),
        "certificate_size_warning": int(certificate_bytes >= explicit_orbit_bytes),
    }


def apply_bridge(increments: Sequence[int], vector: Sequence[int]) -> Vector:
    """Apply the indexed CTF bridge operator exactly."""
    if not increments or len(increments) != len(vector):
        raise ValueError("bridge data have incompatible positive dimensions")
    period = len(vector)
    return tuple(
        (1 << (increments[phase] + 1)) * vector[(phase + 1) % period] - 3 * vector[phase] for phase in range(period)
    )


def debt_step(increments: Sequence[int], state: Sequence[int]) -> tuple[Vector, Vector]:
    """Return ``([q]_2, Step_a^debt(q))``."""
    bits = tuple(value & 1 for value in state)
    residual = tuple(value - bridge for value, bridge in zip(state, apply_bridge(increments, bits), strict=True))
    if any(value & 1 for value in residual):
        raise ArithmeticError("debt step lost exact divisibility by two")
    return bits, tuple(value // 2 for value in residual)


def reconstruct_source(increments: Sequence[int], bits: Sequence[Vector], final_state: Sequence[int]) -> Vector:
    """Reconstruct a source from emitted bits and one terminal debt state."""
    if any(len(bit) != len(increments) for bit in bits) or len(final_state) != len(increments):
        raise ValueError("reconstruction data have incompatible dimensions")
    code = [0] * len(increments)
    for depth, bit in enumerate(bits):
        for phase, value in enumerate(bit):
            code[phase] += value << depth
    return tuple(
        bridge + (value << len(bits)) for bridge, value in zip(apply_bridge(increments, code), final_state, strict=True)
    )


def class_order(denominator: int, residue: int) -> int:
    """Return the additive order of one class in the cyclic cokernel."""
    if denominator <= 0:
        raise ValueError("denominator must be positive")
    return denominator // math.gcd(denominator, residue)


def _factor_integer(value: int) -> dict[int, int]:
    factors: dict[int, int] = {}
    divisor = 2
    while divisor * divisor <= value:
        while value % divisor == 0:
            factors[divisor] = factors.get(divisor, 0) + 1
            value //= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    if value > 1:
        factors[value] = factors.get(value, 0) + 1
    return factors


def multiplicative_order_two(modulus: int) -> int:
    """Return the order of two modulo one positive odd modulus."""
    if modulus == 1:
        return 1
    if modulus < 1 or modulus % 2 == 0:
        raise ValueError("class order must be positive and odd")
    factors = _factor_integer(modulus)
    candidate = modulus
    for prime in factors:
        candidate = candidate // prime * (prime - 1)
    for prime in _factor_integer(candidate):
        while candidate % prime == 0 and pow(2, candidate // prime, modulus) == 1:
            candidate //= prime
    if pow(2, candidate, modulus) != 1:
        raise ArithmeticError("multiplicative-order reduction failed")
    return candidate


def cyclic_component_count(mask: Sequence[bool]) -> int:
    """Return the number of cyclic true components."""
    if not mask or not any(mask):
        return 0
    if all(mask):
        return 1
    return sum(value and not mask[index - 1] for index, value in enumerate(mask))


def canonical_cycle(states: Sequence[Vector]) -> tuple[Vector, ...]:
    """Rotate a nonempty vector cycle to its lexicographically least state."""
    if not states:
        raise ValueError("cycle must be nonempty")
    anchor = min(range(len(states)), key=lambda index: states[index])
    return tuple((*states[anchor:], *states[:anchor]))


def cycle_digest(increments: Sequence[int], states: Sequence[Vector], *, kind: str = "vector") -> str:
    """Return a content address for one canonically ordered exact cycle."""
    payload = json.dumps(
        {"kind": kind, "increments": tuple(increments), "states": tuple(states)},
        separators=(",", ":"),
    ).encode()
    return hashlib.sha256(payload).hexdigest()


def verify_cycle_certificate(
    increments: Sequence[int],
    anchor: Vector,
    period: int,
    digest: str,
) -> bool:
    """Verify closure, least return, canonical anchor, and content hash."""
    if period < 1:
        return False
    states: list[Vector] = []
    seen: set[Vector] = set()
    state = anchor
    for _ in range(period):
        if state in seen:
            return False
        seen.add(state)
        states.append(state)
        _, state = debt_step(increments, state)
    canonical = canonical_cycle(states)
    return state == anchor and canonical[0] == anchor and cycle_digest(increments, canonical) == digest


def _initialize_database(connection: sqlite3.Connection) -> None:
    connection.executescript(
        """
        CREATE TABLE rows (
            row_id INTEGER PRIMARY KEY,
            n INTEGER NOT NULL,
            u INTEGER NOT NULL,
            denominator INTEGER NOT NULL,
            increments TEXT NOT NULL,
            weights TEXT NOT NULL,
            UNIQUE(n, u)
        );
        CREATE TABLE states (
            state_id INTEGER PRIMARY KEY,
            row_id INTEGER NOT NULL,
            q TEXT NOT NULL,
            parity_mask INTEGER NOT NULL,
            successor_id INTEGER,
            residue INTEGER NOT NULL,
            class_order INTEGER NOT NULL,
            shadow_period INTEGER NOT NULL,
            cycle_id TEXT,
            distance_to_cycle INTEGER,
            cycle_entry_state_id INTEGER,
            cycle_entry_offset INTEGER,
            UNIQUE(row_id, q)
        );
        CREATE TABLE cycles (
            cycle_id TEXT PRIMARY KEY,
            row_id INTEGER NOT NULL,
            anchor_state_id INTEGER NOT NULL,
            anchor_q TEXT NOT NULL,
            period INTEGER NOT NULL,
            class_order INTEGER NOT NULL,
            shadow_period INTEGER NOT NULL,
            state_digest TEXT NOT NULL,
            state_ids TEXT NOT NULL,
            certificate_bytes INTEGER NOT NULL
        );
        CREATE TABLE paired_states (
            pair_id INTEGER PRIMARY KEY,
            row_id INTEGER NOT NULL,
            modular_state_id INTEGER NOT NULL,
            carry_state_id INTEGER NOT NULL,
            sync TEXT NOT NULL,
            bit_difference TEXT NOT NULL,
            sync_support_mask INTEGER NOT NULL,
            disagreement_support_mask INTEGER NOT NULL,
            sync_components INTEGER NOT NULL,
            successor_pair_id INTEGER,
            cycle_id TEXT,
            distance_to_cycle INTEGER,
            cycle_entry_pair_id INTEGER,
            cycle_entry_offset INTEGER,
            UNIQUE(row_id, modular_state_id, carry_state_id)
        );
        CREATE TABLE pair_cycles (
            cycle_id TEXT PRIMARY KEY,
            row_id INTEGER NOT NULL,
            anchor_pair_id INTEGER NOT NULL,
            period INTEGER NOT NULL,
            state_digest TEXT NOT NULL,
            pair_ids TEXT NOT NULL,
            certificate_bytes INTEGER NOT NULL
        );
        CREATE TABLE profiles (
            profile_id INTEGER PRIMARY KEY,
            row_id INTEGER NOT NULL,
            input_ordinal INTEGER,
            source TEXT NOT NULL,
            levels TEXT,
            height INTEGER,
            cap_residues TEXT,
            cap_components TEXT,
            top_entrances TEXT,
            return_intervals TEXT,
            origins TEXT NOT NULL,
            status TEXT NOT NULL,
            response_numerators TEXT,
            residue INTEGER,
            class_order INTEGER,
            shadow_period INTEGER,
            modular_start_state_id INTEGER,
            modular_transient INTEGER,
            vector_period INTEGER,
            vector_cycle_id TEXT,
            vector_entry_offset INTEGER,
            carry_start_state_id INTEGER,
            arch_extinction_depth INTEGER,
            pair_start_id INTEGER,
            pair_transient INTEGER,
            pair_period INTEGER,
            pair_cycle_id TEXT,
            top_depth INTEGER,
            top_modular_state_id INTEGER,
            top_carry_state_id INTEGER,
            synchronization_zero INTEGER,
            reconstruction_depth INTEGER,
            reconstruction_code TEXT,
            reconstruction_ok INTEGER,
            period_shadow_warning INTEGER,
            transient_bound INTEGER,
            transient_bound_warning INTEGER,
            profile_certificate_bytes INTEGER,
            explicit_orbit_bytes INTEGER,
            certificate_size_warning INTEGER,
            UNIQUE(row_id, source)
        );
        CREATE TABLE profile_memberships (
            profile_id INTEGER NOT NULL,
            universe TEXT NOT NULL,
            stratum TEXT NOT NULL,
            construction_key TEXT NOT NULL,
            PRIMARY KEY(profile_id, universe, stratum, construction_key)
        );
        """
    )


class StateGraph:
    """One exact row-local memoized debt functional graph."""

    def __init__(
        self,
        *,
        connection: sqlite3.Connection,
        row_id: int,
        n: int,
        u: int,
        increments: Vector,
        weights: Vector,
        denominator: int,
        cycle_writer,
        progress: ProgressCallback,
        max_states_per_trace: int,
    ) -> None:
        self.connection = connection
        self.row_id = row_id
        self.n = n
        self.u = u
        self.increments = increments
        self.weights = weights
        self.denominator = denominator
        self.cycle_writer = cycle_writer
        self.progress = progress
        self.max_states_per_trace = max_states_per_trace
        self.state_ids: dict[Vector, int] = {}
        self.states: dict[int, Vector] = {}
        self.bits: dict[int, Vector] = {}
        self.successors: dict[int, int] = {}
        self.resolutions: dict[int, OrbitResolution] = {}
        self.period_cache: dict[int, int] = {}
        self.cycles: dict[str, dict[str, object]] = {}
        self.new_states = 0

    def _character(self, state: Sequence[int]) -> int:
        return sum(value * weight for value, weight in zip(state, self.weights, strict=True))

    def _period(self, order: int) -> int:
        if order not in self.period_cache:
            self.period_cache[order] = multiplicative_order_two(order)
        return self.period_cache[order]

    def ensure_state(self, state: Vector) -> int:
        if state in self.state_ids:
            return self.state_ids[state]
        bits, _ = debt_step(self.increments, state)
        residue = self._character(state) % self.denominator
        order = class_order(self.denominator, residue)
        cursor = self.connection.execute(
            """
            INSERT INTO states (
                row_id, q, parity_mask, residue, class_order, shadow_period
            ) VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                self.row_id,
                _encoded(state),
                sum(value << index for index, value in enumerate(bits)),
                residue,
                order,
                self._period(order),
            ),
        )
        state_id = int(cursor.lastrowid)
        self.state_ids[state] = state_id
        self.states[state_id] = state
        self.bits[state_id] = bits
        self.new_states += 1
        if self.new_states % 1_000 == 0:
            self.progress("state")
        return state_id

    def ensure_successor(self, state_id: int) -> int:
        if state_id in self.successors:
            return self.successors[state_id]
        state = self.states[state_id]
        _, successor = debt_step(self.increments, state)
        successor_id = self.ensure_state(successor)
        residue = self._character(state) % self.denominator
        next_residue = self._character(successor) % self.denominator
        if next_residue != residue * pow(2, -1, self.denominator) % self.denominator:
            raise ArithmeticError("cokernel shadow failed exact inverse-two rotation")
        self.connection.execute("UPDATE states SET successor_id = ? WHERE state_id = ?", (successor_id, state_id))
        self.successors[state_id] = successor_id
        return successor_id

    def _store_resolution(self, state_id: int, resolution: OrbitResolution) -> None:
        self.resolutions[state_id] = resolution
        self.connection.execute(
            """
            UPDATE states
            SET cycle_id = ?, distance_to_cycle = ?, cycle_entry_state_id = ?,
                cycle_entry_offset = ?
            WHERE state_id = ?
            """,
            (
                resolution.cycle_id,
                resolution.transient,
                resolution.entry_state_id,
                resolution.entry_offset,
                state_id,
            ),
        )

    def _close_cycle(self, cycle_ids: Sequence[int]) -> None:
        cycle_states = tuple(self.states[state_id] for state_id in cycle_ids)
        canonical_states = canonical_cycle(cycle_states)
        anchor = canonical_states[0]
        rotation = cycle_states.index(anchor)
        canonical_ids = tuple((*cycle_ids[rotation:], *cycle_ids[:rotation]))
        digest = cycle_digest(self.increments, canonical_states)
        cycle_id = f"vector:{self.n}:{self.u}:{digest}"
        anchor_id = canonical_ids[0]
        order = class_order(self.denominator, self._character(anchor) % self.denominator)
        shadow_period = self._period(order)
        period = len(canonical_ids)
        if period % shadow_period:
            raise ArithmeticError("vector period is not divisible by class-shadow period")
        if not verify_cycle_certificate(self.increments, anchor, period, digest):
            raise ArithmeticError("vector cycle certificate failed exact verification")
        payload = {
            "kind": "vector",
            "cycle_id": cycle_id,
            "n": self.n,
            "u": self.u,
            "anchor_q": anchor,
            "period": period,
            "class_order": order,
            "shadow_period": shadow_period,
            "state_digest": digest,
        }
        certificate_bytes = len(json.dumps(payload, separators=(",", ":")).encode())
        self.connection.execute(
            """
            INSERT INTO cycles (
                cycle_id, row_id, anchor_state_id, anchor_q, period,
                class_order, shadow_period, state_digest, state_ids,
                certificate_bytes
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                cycle_id,
                self.row_id,
                anchor_id,
                _encoded(anchor),
                period,
                order,
                shadow_period,
                digest,
                _encoded(canonical_ids),
                certificate_bytes,
            ),
        )
        self.cycle_writer.write(json.dumps(payload, separators=(",", ":")) + "\n")
        self.cycle_writer.flush()
        self.cycles[cycle_id] = payload
        for offset, state_id in enumerate(canonical_ids):
            self._store_resolution(state_id, OrbitResolution(0, cycle_id, state_id, offset, period))

    def trace(self, start: Vector) -> tuple[int, OrbitResolution]:
        start_id = self.ensure_state(start)
        if start_id in self.resolutions:
            return start_id, self.resolutions[start_id]
        path: list[int] = []
        local: dict[int, int] = {}
        state_id = start_id
        while state_id not in self.resolutions and state_id not in local:
            if len(path) >= self.max_states_per_trace:
                raise OrbitMaterializationLimit(
                    f"row {(self.n, self.u)} exceeded {self.max_states_per_trace} literal states"
                )
            local[state_id] = len(path)
            path.append(state_id)
            state_id = self.ensure_successor(state_id)
        if state_id in local:
            cycle_start = local[state_id]
            self._close_cycle(path[cycle_start:])
            tail = path[:cycle_start]
        else:
            tail = path
        resolution = self.resolutions[state_id]
        for tail_state_id in reversed(tail):
            resolution = OrbitResolution(
                resolution.transient + 1,
                resolution.cycle_id,
                resolution.entry_state_id,
                resolution.entry_offset,
                resolution.period,
            )
            self._store_resolution(tail_state_id, resolution)
        return start_id, self.resolutions[start_id]

    def advance(self, state_id: int, depth: int) -> int:
        for _ in range(depth):
            state_id = self.ensure_successor(state_id)
        return state_id

    def orbit_vectors(self, start_id: int, depth: int) -> tuple[Vector, ...]:
        """Return the exact vectors at depths ``0`` through ``depth - 1``."""
        states: list[Vector] = []
        state_id = start_id
        for _ in range(depth):
            states.append(self.states[state_id])
            state_id = self.ensure_successor(state_id)
        return tuple(states)

    def reconstruction(self, start_id: int, depth: int) -> tuple[Vector, Vector]:
        bits: list[Vector] = []
        state_id = start_id
        for _ in range(depth):
            bits.append(self.bits[state_id])
            state_id = self.ensure_successor(state_id)
        return reconstruct_source(self.increments, bits, self.states[state_id]), tuple(
            sum(bit[phase] << index for index, bit in enumerate(bits)) for phase in range(self.u)
        )


class PairGraph:
    """Memoized paired modular/Archimedean state graph."""

    def __init__(
        self,
        *,
        connection: sqlite3.Connection,
        state_graph: StateGraph,
        cycle_writer,
        progress: ProgressCallback,
        max_states_per_trace: int,
    ) -> None:
        self.connection = connection
        self.graph = state_graph
        self.cycle_writer = cycle_writer
        self.progress = progress
        self.max_states_per_trace = max_states_per_trace
        self.pair_ids: dict[tuple[int, int], int] = {}
        self.pairs: dict[int, tuple[int, int]] = {}
        self.successors: dict[int, int] = {}
        self.resolutions: dict[int, OrbitResolution] = {}
        self.new_pairs = 0

    def ensure_pair(self, modular_id: int, carry_id: int) -> int:
        key = modular_id, carry_id
        if key in self.pair_ids:
            return self.pair_ids[key]
        modular = self.graph.states[modular_id]
        carry = self.graph.states[carry_id]
        sync = tuple(left - right for left, right in zip(modular, carry, strict=True))
        bit_difference = tuple(
            left - right for left, right in zip(self.graph.bits[modular_id], self.graph.bits[carry_id], strict=True)
        )
        sync_mask = sum((value != 0) << index for index, value in enumerate(sync))
        disagreement_mask = sum((value != 0) << index for index, value in enumerate(bit_difference))
        cursor = self.connection.execute(
            """
            INSERT INTO paired_states (
                row_id, modular_state_id, carry_state_id, sync, bit_difference,
                sync_support_mask, disagreement_support_mask, sync_components
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                self.graph.row_id,
                modular_id,
                carry_id,
                _encoded(sync),
                _encoded(bit_difference),
                sync_mask,
                disagreement_mask,
                cyclic_component_count(tuple(value != 0 for value in sync)),
            ),
        )
        pair_id = int(cursor.lastrowid)
        self.pair_ids[key] = pair_id
        self.pairs[pair_id] = key
        self.new_pairs += 1
        if self.new_pairs % 1_000 == 0:
            self.progress("pair")
        return pair_id

    def ensure_successor(self, pair_id: int) -> int:
        if pair_id in self.successors:
            return self.successors[pair_id]
        modular_id, carry_id = self.pairs[pair_id]
        successor_id = self.ensure_pair(
            self.graph.ensure_successor(modular_id),
            self.graph.ensure_successor(carry_id),
        )
        sync = tuple(
            left - right for left, right in zip(self.graph.states[modular_id], self.graph.states[carry_id], strict=True)
        )
        bit_difference = tuple(
            left - right for left, right in zip(self.graph.bits[modular_id], self.graph.bits[carry_id], strict=True)
        )
        predicted = tuple(
            value // 2
            for value in (
                left - right
                for left, right in zip(sync, apply_bridge(self.graph.increments, bit_difference), strict=True)
            )
        )
        next_modular, next_carry = self.pairs[successor_id]
        actual = tuple(
            left - right
            for left, right in zip(self.graph.states[next_modular], self.graph.states[next_carry], strict=True)
        )
        if predicted != actual:
            raise ArithmeticError("synchronization-defect recurrence failed")
        self.connection.execute(
            "UPDATE paired_states SET successor_pair_id = ? WHERE pair_id = ?",
            (successor_id, pair_id),
        )
        self.successors[pair_id] = successor_id
        return successor_id

    def _store_resolution(self, pair_id: int, resolution: OrbitResolution) -> None:
        self.resolutions[pair_id] = resolution
        self.connection.execute(
            """
            UPDATE paired_states
            SET cycle_id = ?, distance_to_cycle = ?, cycle_entry_pair_id = ?,
                cycle_entry_offset = ?
            WHERE pair_id = ?
            """,
            (
                resolution.cycle_id,
                resolution.transient,
                resolution.entry_state_id,
                resolution.entry_offset,
                pair_id,
            ),
        )

    def _close_cycle(self, pair_ids: Sequence[int]) -> None:
        keys = tuple(self.pairs[pair_id] for pair_id in pair_ids)
        anchor_index = min(
            range(len(keys)),
            key=lambda index: (
                self.graph.states[keys[index][0]],
                self.graph.states[keys[index][1]],
            ),
        )
        canonical_ids = tuple((*pair_ids[anchor_index:], *pair_ids[:anchor_index]))
        canonical_keys = tuple(self.pairs[pair_id] for pair_id in canonical_ids)
        payload_states = tuple(
            (self.graph.states[modular_id], self.graph.states[carry_id]) for modular_id, carry_id in canonical_keys
        )
        digest = hashlib.sha256(
            json.dumps(
                {"kind": "pair", "increments": self.graph.increments, "states": payload_states},
                separators=(",", ":"),
            ).encode()
        ).hexdigest()
        cycle_id = f"pair:{self.graph.n}:{self.graph.u}:{digest}"
        payload = {
            "kind": "pair",
            "cycle_id": cycle_id,
            "n": self.graph.n,
            "u": self.graph.u,
            "anchor_pair_id": canonical_ids[0],
            "period": len(canonical_ids),
            "state_digest": digest,
        }
        certificate_bytes = len(json.dumps(payload, separators=(",", ":")).encode())
        self.connection.execute(
            """
            INSERT INTO pair_cycles (
                cycle_id, row_id, anchor_pair_id, period, state_digest,
                pair_ids, certificate_bytes
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                cycle_id,
                self.graph.row_id,
                canonical_ids[0],
                len(canonical_ids),
                digest,
                _encoded(canonical_ids),
                certificate_bytes,
            ),
        )
        self.cycle_writer.write(json.dumps(payload, separators=(",", ":")) + "\n")
        self.cycle_writer.flush()
        for offset, pair_id in enumerate(canonical_ids):
            self._store_resolution(pair_id, OrbitResolution(0, cycle_id, pair_id, offset, len(canonical_ids)))

    def trace(self, modular_id: int, carry_id: int) -> tuple[int, OrbitResolution]:
        start_id = self.ensure_pair(modular_id, carry_id)
        if start_id in self.resolutions:
            return start_id, self.resolutions[start_id]
        path: list[int] = []
        local: dict[int, int] = {}
        pair_id = start_id
        while pair_id not in self.resolutions and pair_id not in local:
            if len(path) >= self.max_states_per_trace:
                raise OrbitMaterializationLimit("paired orbit exceeded literal-state cap")
            local[pair_id] = len(path)
            path.append(pair_id)
            pair_id = self.ensure_successor(pair_id)
        if pair_id in local:
            cycle_start = local[pair_id]
            self._close_cycle(path[cycle_start:])
            tail = path[:cycle_start]
        else:
            tail = path
        resolution = self.resolutions[pair_id]
        for tail_pair_id in reversed(tail):
            resolution = OrbitResolution(
                resolution.transient + 1,
                resolution.cycle_id,
                resolution.entry_state_id,
                resolution.entry_offset,
                resolution.period,
            )
            self._store_resolution(tail_pair_id, resolution)
        return start_id, self.resolutions[start_id]


def _merge_source(
    sources: dict[Vector, SourceSpec],
    *,
    n: int,
    u: int,
    source: Vector,
    membership: Membership,
    levels: Vector | None = None,
    input_ordinal: int | None = None,
    input_cap_residues: tuple[int, ...] | None = None,
    origin: int | None = None,
) -> SourceSpec:
    spec = sources.setdefault(source, SourceSpec(n=n, u=u, source=source))
    if levels is not None:
        if spec.levels is not None and spec.levels != levels:
            raise ArithmeticError("one normalized dyadic source decoded to two height arrays")
        spec.levels = levels
    if input_ordinal is not None:
        spec.input_ordinal = input_ordinal
        spec.input_cap_residues = input_cap_residues
    if origin is not None:
        spec.origins.add(origin)
    spec.memberships.add(membership)
    return spec


def add_control_sources(
    *,
    sources: dict[Vector, SourceSpec],
    n: int,
    u: int,
    legal_sources: Sequence[SourceSpec],
) -> None:
    """Add the frozen complete U0--U4 comparison boxes."""
    increments = mechanical_increments(u, n - u)
    denominator = (1 << n) - 3**u
    for source in itertools.product(range(1, 5), repeat=u):
        _merge_source(
            sources,
            n=n,
            u=u,
            source=source,
            membership=("U0", "ambient_box_1_4", _encoded(source)),
        )
        exponents = tuple(value.bit_length() - 1 for value in source)
        is_normalized_dyadic = (
            all(value == 1 << exponent for value, exponent in zip(source, exponents, strict=True))
            and min(exponents) == 0
        )
        if is_normalized_dyadic:
            sources[source].memberships.add(("U3", "dyadic_exponent_box_0_2", _encoded(exponents)))
    for response_box in itertools.product((1, 2), repeat=u):
        source = tuple(denominator * value for value in response_box)
        _merge_source(
            sources,
            n=n,
            u=u,
            source=source,
            membership=("U1", "guaranteed_image_box_D_times_1_2", _encoded(response_box)),
        ).memberships.add(("U0", "inherited", "U1"))
    for legal in legal_sources:
        weights = mechanical_weights(u, n - u)
        residue = sum(value * weight for value, weight in zip(legal.source, weights, strict=True)) % denominator
        order = class_order(denominator, residue)
        source = tuple(order * value for value in legal.source)
        spec = _merge_source(
            sources,
            n=n,
            u=u,
            source=source,
            membership=("U2", "integralized_legal_ray", str(legal.input_ordinal)),
            origin=legal.input_ordinal,
        )
        spec.memberships.update({("U1", "inherited", "U2"), ("U0", "inherited", "U2")})
    for levels in itertools.product(range(3), repeat=u):
        if min(levels) != 0 or any(levels[(phase + 1) % u] > levels[phase] + increments[phase] for phase in range(u)):
            continue
        height = max(levels)
        source = tuple(1 << (height - level) for level in levels)
        spec = _merge_source(
            sources,
            n=n,
            u=u,
            source=source,
            levels=levels,
            membership=("U4", "mechanical_height_box_0_2", _encoded(levels)),
        )
        spec.memberships.update(
            {
                ("U3", "inherited", "U4"),
                ("U0", "inherited", "U4"),
            }
        )


def _geometry_fields(spec: SourceSpec, *, weights: Vector, denominator: int) -> dict[str, object]:
    if spec.levels is None:
        return {
            "height": None,
            "cap_residues": None,
            "cap_components": None,
            "top_entrances": None,
            "return_intervals": None,
        }
    levels = spec.levels
    height = max(levels)
    bridge = (*levels, levels[0])
    residues = cap_residues(bridge, weights=weights, denominator=denominator)
    if spec.input_cap_residues is not None and residues != spec.input_cap_residues:
        raise ArithmeticError("input cap residues failed exact reconstruction")
    components = tuple(
        cyclic_component_count(tuple(level >= superlevel for level in levels)) for superlevel in range(1, height + 1)
    )
    entrances = top_entrances(bridge)
    intervals = tuple(
        interval_phases(start=start, stop=entrances[(index + 1) % len(entrances)], period=len(levels))
        for index, start in enumerate(entrances)
    )
    return {
        "height": height,
        "cap_residues": _encoded(residues),
        "cap_components": _encoded(components),
        "top_entrances": _encoded(entrances),
        "return_intervals": json.dumps(intervals, separators=(",", ":")),
    }


def _insert_profile(
    connection: sqlite3.Connection,
    *,
    row_id: int,
    spec: SourceSpec,
    geometry: dict[str, object],
) -> int:
    cursor = connection.execute(
        """
        INSERT INTO profiles (
            row_id, input_ordinal, source, levels, height, cap_residues,
            cap_components, top_entrances, return_intervals, origins, status
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'pending')
        """,
        (
            row_id,
            spec.input_ordinal,
            _encoded(spec.source),
            _encoded(spec.levels) if spec.levels is not None else None,
            geometry["height"],
            geometry["cap_residues"],
            geometry["cap_components"],
            geometry["top_entrances"],
            geometry["return_intervals"],
            _encoded(sorted(spec.origins)),
        ),
    )
    profile_id = int(cursor.lastrowid)
    connection.executemany(
        """
        INSERT INTO profile_memberships (
            profile_id, universe, stratum, construction_key
        ) VALUES (?, ?, ?, ?)
        """,
        ((profile_id, universe, stratum, key) for universe, stratum, key in sorted(spec.memberships)),
    )
    return profile_id


def _analyze_profile(  # noqa: C901
    *,
    connection: sqlite3.Connection,
    profile_id: int,
    spec: SourceSpec,
    graph: StateGraph,
    pair_graph: PairGraph,
    max_materialized_shadow_period: int,
) -> dict[str, int]:
    source = spec.source
    response = response_numerators(graph.increments, source)
    residue = sum(value * weight for value, weight in zip(source, graph.weights, strict=True)) % graph.denominator
    order = class_order(graph.denominator, residue)
    shadow_period = graph._period(order)
    if shadow_period > max_materialized_shadow_period:
        connection.execute(
            """
            UPDATE profiles
            SET status = 'deferred_long_shadow_period', response_numerators = ?,
                residue = ?, class_order = ?, shadow_period = ?
            WHERE profile_id = ?
            """,
            (_encoded(response), residue, order, shadow_period, profile_id),
        )
        return {"deferred": 1, "single_visits": 0, "pair_visits": 0}

    modular_start, modular = graph.trace(source)
    floors = tuple(numerator // graph.denominator for numerator in response)
    carry_source = apply_bridge(graph.increments, floors)
    carry_start, carry = graph.trace(carry_source)
    arch_extinction = max(floors).bit_length()
    zero_state_id = graph.ensure_state((0,) * graph.u)
    if graph.advance(carry_start, arch_extinction) != zero_state_id:
        raise ArithmeticError("Archimedean carry did not reach zero at exact extinction depth")
    pair_start, pair = pair_graph.trace(modular_start, carry_start)
    expected_pair_transient = max(modular.transient, arch_extinction)
    if pair.transient != expected_pair_transient or pair.period != modular.period:
        raise ArithmeticError("paired orbit certificate disagrees with separate orbit certificates")

    reconstruction_depth = modular.transient + modular.period
    reconstructed, code = graph.reconstruction(modular_start, reconstruction_depth)
    reconstruction_ok = reconstructed == source
    if not reconstruction_ok:
        raise ArithmeticError("modular orbit failed lossless source reconstruction")
    profile_certificate = (
        PROFILE_CERTIFICATE_SCHEMA,
        graph.n,
        graph.u,
        modular_start,
        modular.transient,
        modular.cycle_id,
        modular.entry_offset,
        modular.period,
    )
    profile_certificate_bytes = _json_bytes(profile_certificate)
    explicit_orbit_bytes = _json_bytes(graph.orbit_vectors(modular_start, reconstruction_depth))
    height = None if spec.levels is None else max(spec.levels)
    gate_flags = evaluate_profile_warning_gates(
        period=modular.period,
        shadow_period=shadow_period,
        transient=modular.transient,
        u=graph.u,
        height=height,
        certificate_bytes=profile_certificate_bytes,
        explicit_orbit_bytes=explicit_orbit_bytes,
    )

    synchronization_zero = 0
    pair_id = pair_start
    for _ in range(pair.transient + pair.period):
        modular_id, carry_id = pair_graph.pairs[pair_id]
        synchronization_zero += int(graph.states[modular_id] == graph.states[carry_id])
        pair_id = pair_graph.ensure_successor(pair_id)
    integral = order == 1
    if bool(synchronization_zero) != integral:
        raise ArithmeticError("one-scale synchronization criterion failed")

    top_depth = None
    top_modular = None
    top_carry = None
    if spec.levels is not None and max(spec.levels) > 0:
        entrances = top_entrances((*spec.levels, spec.levels[0]))
        if entrances:
            height = max(spec.levels)
            top_numerator = max((1 << height) * graph.denominator, *(response[phase] for phase in entrances))
            top_depth = strict_dyadic_depth(top_numerator, graph.denominator)
            top_modular = graph.advance(modular_start, top_depth)
            top_carry = graph.advance(carry_start, top_depth)
            pair_graph.ensure_pair(top_modular, top_carry)

    connection.execute(
        """
        UPDATE profiles
        SET status = 'complete', response_numerators = ?, residue = ?,
            class_order = ?, shadow_period = ?, modular_start_state_id = ?,
            modular_transient = ?, vector_period = ?, vector_cycle_id = ?,
            vector_entry_offset = ?, carry_start_state_id = ?,
            arch_extinction_depth = ?, pair_start_id = ?, pair_transient = ?,
            pair_period = ?, pair_cycle_id = ?, top_depth = ?,
            top_modular_state_id = ?, top_carry_state_id = ?,
            synchronization_zero = ?, reconstruction_depth = ?,
            reconstruction_code = ?, reconstruction_ok = ?,
            period_shadow_warning = ?, transient_bound = ?,
            transient_bound_warning = ?, profile_certificate_bytes = ?,
            explicit_orbit_bytes = ?, certificate_size_warning = ?
        WHERE profile_id = ?
        """,
        (
            _encoded(response),
            residue,
            order,
            shadow_period,
            modular_start,
            modular.transient,
            modular.period,
            modular.cycle_id,
            modular.entry_offset,
            carry_start,
            arch_extinction,
            pair_start,
            pair.transient,
            pair.period,
            pair.cycle_id,
            top_depth,
            top_modular,
            top_carry,
            synchronization_zero,
            reconstruction_depth,
            _encoded(code),
            1,
            gate_flags["period_shadow_warning"],
            gate_flags["transient_bound"],
            gate_flags["transient_bound_warning"],
            profile_certificate_bytes,
            explicit_orbit_bytes,
            gate_flags["certificate_size_warning"],
            profile_id,
        ),
    )
    return {
        "deferred": 0,
        "single_visits": modular.transient + modular.period + carry.transient + carry.period,
        "pair_visits": pair.transient + pair.period,
        "transient": modular.transient,
        "period": modular.period,
        "arch_extinction": arch_extinction,
        "period_shadow_warning": int(gate_flags["period_shadow_warning"] or 0),
        "transient_bound_warning": int(gate_flags["transient_bound_warning"] or 0),
        "certificate_size_warning": int(gate_flags["certificate_size_warning"] or 0),
    }


def _artifact_bytes(paths: Sequence[Path]) -> int:
    return sum(path.stat().st_size for path in paths if path.exists())


def _resource_estimates(
    *,
    metadata: dict[str, object],
    orbit_elapsed: float,
    output_bytes: int,
) -> dict[str, object]:
    pilot_profiles = max(1, int(metadata["legal_profiles_processed"]))
    full_profiles = int(metadata["input_profiles_scanned"])
    single_visits = int(metadata["legal_single_visits"])
    pair_visits = int(metadata["legal_pair_visits"])
    distinct_single = int(metadata["legal_distinct_states"])
    distinct_pair = int(metadata["legal_distinct_pairs"])
    work_units = max(
        1,
        int(metadata["profiles_processed"]) + int(metadata["states"]) + int(metadata["paired_states"]),
    )
    seconds_per_unit = orbit_elapsed / work_units
    bytes_per_unit = output_bytes / work_units
    full_scale = full_profiles / pilot_profiles
    threshold_states = int(dict(metadata["thresholds"])["max_states_per_profile"]) * full_profiles
    primary_scenario = "stable_observed_sharing"
    scenarios = {}
    for name, single_states, pair_states in (
        (
            "stable_observed_sharing",
            math.ceil(distinct_single * full_scale),
            math.ceil(distinct_pair * full_scale),
        ),
        (
            "no_cross_profile_sharing",
            math.ceil(single_visits * full_scale),
            math.ceil(pair_visits * full_scale),
        ),
        ("threshold_envelope", threshold_states, threshold_states),
    ):
        projected_units = full_profiles + single_states + pair_states
        projected_runtime = float(metadata["baseline_full_response_seconds"]) + seconds_per_unit * projected_units
        projected_output = math.ceil(bytes_per_unit * projected_units)
        scenarios[name] = {
            "role": "primary preregistered estimate" if name == primary_scenario else "sensitivity bound",
            "projected_profiles": full_profiles,
            "projected_single_states": single_states,
            "projected_pair_states": pair_states,
            "projected_runtime_seconds": projected_runtime,
            "projected_output_bytes": projected_output,
            "runtime_gate_crossed": projected_runtime > MAX_PROJECTED_RUNTIME_SECONDS,
            "output_gate_crossed": projected_output > MAX_PROJECTED_OUTPUT_BYTES,
        }
    return {
        "primary_scenario": primary_scenario,
        "projected_runtime_gate_seconds": MAX_PROJECTED_RUNTIME_SECONDS,
        "projected_output_gate_bytes": MAX_PROJECTED_OUTPUT_BYTES,
        "calibration": {
            "pilot_legal_profiles": pilot_profiles,
            "single_logical_visits": single_visits,
            "pair_logical_visits": pair_visits,
            "single_distinct_states": distinct_single,
            "pair_distinct_states": distinct_pair,
            "observed_orbit_work_units": work_units,
            "orbit_analysis_seconds": orbit_elapsed,
            "orbit_seconds_per_observed_work_unit": seconds_per_unit,
            "bytes_per_observed_work_unit": bytes_per_unit,
            "full_scan_baseline_seconds": float(metadata["baseline_full_response_seconds"]),
            "full_scan_baseline_source": "predeclared",
        },
        "scenarios": scenarios,
        "warning": "Pilot extrapolations are scenarios, not authorization for literal full-panel cycle expansion.",
    }


def _summary(metadata: dict[str, object]) -> str:
    rows = ", ".join(f"({n},{u})" for n, u in metadata["rows"])
    reuse_fraction = metadata.get("legal_state_reuse_fraction")
    attempted_ratio = metadata.get("legal_attempted_to_distinct_ratio")
    reuse_text = "pending" if reuse_fraction is None else f"{float(reuse_fraction):.6f}"
    ratio_text = "pending" if attempted_ratio is None else f"{float(attempted_ratio):.6f}"
    resource_estimates = metadata.get("resource_estimates")
    if isinstance(resource_estimates, dict):
        primary_name = str(resource_estimates["primary_scenario"])
        primary = dict(dict(resource_estimates["scenarios"])[primary_name])
        projection_text = (
            f"`{primary_name}`: {float(primary['projected_runtime_seconds']):.3f} seconds, "
            f"{int(primary['projected_output_bytes'])} bytes; "
            f"runtime gate crossed `{primary['runtime_gate_crossed']}`, "
            f"output gate crossed `{primary['output_gate_crossed']}`"
        )
    else:
        projection_text = "pending"
    warnings = metadata.get("warnings", [])
    warning_text = "none" if not warnings else "; ".join(str(value) for value in warnings)
    return f"""# CTF M1--M2 Shared Scale-Orbit Pilot

Date: 2026-07-28
Status: {metadata["status"]}

- selected rows: `{rows}`
- controls included: `{metadata["include_controls"]}`
- input profiles scanned: `{metadata["input_profiles_scanned"]}`
- selected legal profiles: `{metadata["selected_legal_profiles"]}`
- unique sources processed: `{metadata["profiles_processed"]}`
- deferred long-period sources: `{metadata["deferred_profiles"]}`
- distinct debt states: `{metadata["states"]}`
- distinct paired states: `{metadata["paired_states"]}`
- vector cycles: `{metadata["vector_cycles"]}`
- paired cycles: `{metadata["pair_cycles"]}`
- maximum vector transient: `{metadata["maximum_transient"]}`
- maximum vector period: `{metadata["maximum_period"]}`
- maximum algebraic class-shadow period in the full input: `{metadata["full_input_max_shadow_period"]}`
- full-input profiles above the literal-period cap: `{metadata["full_input_long_shadow_profiles"]}`
- legal state-reuse fraction: `{reuse_text}`
- legal attempted-to-distinct state ratio: `{ratio_text}`
- profiles crossing period/class-shadow gate: `{metadata["period_shadow_warning_profiles"]}`
- profiles crossing transient/$4u+H$ gate: `{metadata["transient_bound_warning_profiles"]}`
- profiles crossing compact-certificate-size gate: `{metadata["certificate_size_warning_profiles"]}`
- input preflight elapsed: `{float(metadata["input_preflight_elapsed_seconds"]):.3f}` seconds
- deterministic control-build elapsed: `{float(metadata["control_build_elapsed_seconds"]):.3f}` seconds
- orbit-analysis elapsed: `{float(metadata["orbit_analysis_elapsed_seconds"]):.3f}` seconds
- fixed full-response baseline: `{float(metadata["baseline_full_response_seconds"]):.3f}` seconds
  from `{metadata["baseline_full_response_provenance"]}`
- actual pilot durable output: `{metadata.get("output_bytes", "pending")}` bytes
- primary full-panel projection: {projection_text}
- warning gates crossed: {warning_text}
- state database: [`{Path(str(metadata["database_path"])).name}`]({Path(str(metadata["database_path"])).name})
- cycle certificates: [`{Path(str(metadata["cycle_path"])).name}`]({Path(str(metadata["cycle_path"])).name})
- row aggregates: [`{Path(str(metadata["row_path"])).name}`]({Path(str(metadata["row_path"])).name})
- universe aggregates: [`{Path(str(metadata["universe_path"])).name}`]({Path(str(metadata["universe_path"])).name})
- metadata and resource estimates:
  [`{Path(str(metadata["metadata_path"])).name}`]({Path(str(metadata["metadata_path"])).name})
- log: [`{Path(str(metadata["log_path"])).name}`]({Path(str(metadata["log_path"])).name})
- command: `{metadata["command"]}`
- detached session: `{metadata["session_name"]}`

Every row-local debt state is stored once under its exact indexed operator and
integer vector. Profile certificates store only a start, transient, cycle,
and entry offset. The same state table serves the modular and Archimedean
orbits; paired states retain exact synchronization and bit-disagreement
anatomy. Vector cycles are materialized only below the preregistered cap.
Class-shadow periods are always computed algebraically, and long future rows
are deferred rather than expanded literally.

The certificate-size gate compares the canonical JSON byte length of one
profile's compact vector-orbit reference against the canonical JSON byte
length of its exact reconstructed $q$-vector orbit through
$\\mu+\\lambda$ states. Shared state and cycle tables are reported separately
and are not charged repeatedly to each profile. Output accounting is taken
after a committed and truncated SQLite WAL and is the exact sum of the
database, cycle stream, and two CSV aggregates. Metadata and this summary are
excluded to avoid making the stored byte total self-referential.
"""


def run_probe(  # noqa: C901
    *,
    input_path: Path,
    rows: tuple[tuple[int, int], ...],
    output_prefix: Path,
    include_controls: bool,
    checkpoint_every: int,
    progress_seconds: float,
    max_materialized_shadow_period: int,
    max_states_per_trace: int,
    threshold_max_states_per_profile: int,
    baseline_full_response_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
) -> dict[str, object]:
    """Run the exact staged M1--M2 pilot."""
    if (
        checkpoint_every < 1
        or progress_seconds <= 0
        or max_materialized_shadow_period < 1
        or max_states_per_trace < 1
        or threshold_max_states_per_profile < 1
        or baseline_full_response_seconds < 0
    ):
        raise ValueError("invalid checkpoint, cap, or threshold setting")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    database_path = output_prefix.with_name(output_prefix.name + "_states.sqlite")
    cycle_path = output_prefix.with_name(output_prefix.name + "_cycles.jsonl")
    row_path = output_prefix.with_name(output_prefix.name + "_rows.csv")
    universe_path = output_prefix.with_name(output_prefix.name + "_universes.csv")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    artifacts = (database_path, cycle_path, row_path, universe_path, metadata_path, summary_path)
    accounted_artifacts = (database_path, cycle_path, row_path, universe_path)
    for path in artifacts:
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")

    selected = set(rows)
    started = time.time()
    metadata: dict[str, object] = {
        "status": "running / partial",
        "input_path": str(input_path),
        "input_sha256": _sha256(input_path),
        "rows": [list(row) for row in rows],
        "include_controls": include_controls,
        "checkpoint_every": checkpoint_every,
        "progress_seconds": progress_seconds,
        "max_materialized_shadow_period": max_materialized_shadow_period,
        "max_states_per_trace": max_states_per_trace,
        "thresholds": {
            "min_reuse_fraction": MIN_REUSE_FRACTION,
            "min_attempted_to_distinct_ratio": MIN_ATTEMPTED_TO_DISTINCT_RATIO,
            "max_period_to_shadow_factor": MAX_PERIOD_TO_SHADOW_FACTOR,
            "transient_u_factor": TRANSIENT_U_FACTOR,
            "max_states_per_profile": threshold_max_states_per_profile,
            "max_projected_output_bytes": MAX_PROJECTED_OUTPUT_BYTES,
            "max_projected_runtime_seconds": MAX_PROJECTED_RUNTIME_SECONDS,
        },
        "profile_certificate_schema": PROFILE_CERTIFICATE_SCHEMA,
        "certificate_gate_definition": (
            "canonical compact vector-reference JSON bytes >= canonical exact "
            "q-vector orbit JSON bytes over mu+lambda states; shared atlas "
            "storage is not charged per profile"
        ),
        "artifact_accounting_definition": (
            "sum of SQLite main database after commit and WAL TRUNCATE, cycle JSONL, "
            "row CSV, and universe CSV; metadata JSON and summary Markdown are excluded "
            "to avoid self-referential byte accounting"
        ),
        "motif_warning_gates_status": "not evaluated until the frozen Step 5 motif dictionary",
        "baseline_full_response_seconds": baseline_full_response_seconds,
        "baseline_full_response_provenance": (
            DEFAULT_FULL_RESPONSE_BASELINE_PROVENANCE
            if baseline_full_response_seconds == DEFAULT_FULL_RESPONSE_BASELINE_SECONDS
            else "caller-supplied override recorded in the command"
        ),
        "input_profiles_scanned": 0,
        "selected_legal_profiles": 0,
        "profiles_processed": 0,
        "legal_profiles_processed": 0,
        "deferred_profiles": 0,
        "states": 0,
        "paired_states": 0,
        "vector_cycles": 0,
        "pair_cycles": 0,
        "maximum_transient": 0,
        "maximum_period": 0,
        "maximum_arch_extinction": 0,
        "full_input_max_shadow_period": 0,
        "full_input_shadow_period_sum": 0,
        "full_input_long_shadow_profiles": 0,
        "legal_single_visits": 0,
        "legal_pair_visits": 0,
        "legal_distinct_states": 0,
        "legal_distinct_pairs": 0,
        "period_shadow_warning_profiles": 0,
        "transient_gate_evaluated_profiles": 0,
        "transient_bound_warning_profiles": 0,
        "certificate_size_warning_profiles": 0,
        "profile_certificate_bytes_total": 0,
        "explicit_orbit_bytes_total": 0,
        "shared_cycle_certificate_bytes_total": 0,
        "legal_state_reuse_fraction": None,
        "legal_attempted_to_distinct_ratio": None,
        "input_preflight_elapsed_seconds": 0.0,
        "control_build_elapsed_seconds": 0.0,
        "preflight_control_elapsed_seconds": 0.0,
        "orbit_analysis_elapsed_seconds": 0.0,
        "warnings": [],
        "database_path": str(database_path),
        "cycle_path": str(cycle_path),
        "row_path": str(row_path),
        "universe_path": str(universe_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "log_path": str(log_path),
        "session_name": session_name,
        "command": command,
        "started_unix": started,
    }
    connection = sqlite3.connect(database_path)
    connection.execute("PRAGMA journal_mode=WAL")
    connection.execute("PRAGMA synchronous=FULL")
    _initialize_database(connection)
    row_ids: dict[tuple[int, int], int] = {}
    row_data: dict[tuple[int, int], tuple[Vector, Vector, int]] = {}
    for n, u in rows:
        increments = mechanical_increments(u, n - u)
        weights = mechanical_weights(u, n - u)
        denominator = (1 << n) - 3**u
        if denominator <= 0 or math.gcd(n, u) != 1:
            raise ValueError(f"row {(n, u)} is not a coprime positive-D row")
        cursor = connection.execute(
            "INSERT INTO rows (n, u, denominator, increments, weights) VALUES (?, ?, ?, ?, ?)",
            (n, u, denominator, _encoded(increments), _encoded(weights)),
        )
        row_ids[(n, u)] = int(cursor.lastrowid)
        row_data[(n, u)] = increments, weights, denominator
    connection.commit()

    last_progress = started

    def refresh_counts() -> None:
        metadata["states"] = int(connection.execute("SELECT COUNT(*) FROM states").fetchone()[0])
        metadata["paired_states"] = int(connection.execute("SELECT COUNT(*) FROM paired_states").fetchone()[0])
        metadata["vector_cycles"] = int(connection.execute("SELECT COUNT(*) FROM cycles").fetchone()[0])
        metadata["pair_cycles"] = int(connection.execute("SELECT COUNT(*) FROM pair_cycles").fetchone()[0])
        profile_gates = connection.execute(
            """
            SELECT COALESCE(SUM(period_shadow_warning), 0),
                   COALESCE(SUM(transient_bound IS NOT NULL), 0),
                   COALESCE(SUM(transient_bound_warning), 0),
                   COALESCE(SUM(certificate_size_warning), 0),
                   COALESCE(SUM(profile_certificate_bytes), 0),
                   COALESCE(SUM(explicit_orbit_bytes), 0)
            FROM profiles WHERE status = 'complete'
            """
        ).fetchone()
        metadata["period_shadow_warning_profiles"] = int(profile_gates[0])
        metadata["transient_gate_evaluated_profiles"] = int(profile_gates[1])
        metadata["transient_bound_warning_profiles"] = int(profile_gates[2])
        metadata["certificate_size_warning_profiles"] = int(profile_gates[3])
        metadata["profile_certificate_bytes_total"] = int(profile_gates[4])
        metadata["explicit_orbit_bytes_total"] = int(profile_gates[5])
        metadata["shared_cycle_certificate_bytes_total"] = int(
            connection.execute("SELECT COALESCE(SUM(certificate_bytes), 0) FROM cycles").fetchone()[0]
        )

    def aggregate_rows() -> list[dict[str, object]]:
        output = []
        for (n, u), row_id in row_ids.items():
            profile = connection.execute(
                """
                SELECT COUNT(*), SUM(status = 'complete'),
                       SUM(status = 'deferred_long_shadow_period'),
                       COALESCE(MAX(modular_transient), 0),
                       COALESCE(MAX(vector_period), 0),
                       COALESCE(MAX(arch_extinction_depth), 0),
                       COALESCE(SUM(period_shadow_warning), 0),
                       COALESCE(SUM(transient_bound_warning), 0),
                       COALESCE(SUM(certificate_size_warning), 0)
                FROM profiles WHERE row_id = ?
                """,
                (row_id,),
            ).fetchone()
            state_count = connection.execute("SELECT COUNT(*) FROM states WHERE row_id = ?", (row_id,)).fetchone()[0]
            pair_count = connection.execute(
                "SELECT COUNT(*) FROM paired_states WHERE row_id = ?", (row_id,)
            ).fetchone()[0]
            output.append(
                {
                    "n": n,
                    "u": u,
                    "profiles": int(profile[0] or 0),
                    "complete": int(profile[1] or 0),
                    "deferred": int(profile[2] or 0),
                    "states": int(state_count),
                    "paired_states": int(pair_count),
                    "maximum_transient": int(profile[3] or 0),
                    "maximum_period": int(profile[4] or 0),
                    "maximum_arch_extinction": int(profile[5] or 0),
                    "period_shadow_warnings": int(profile[6] or 0),
                    "transient_bound_warnings": int(profile[7] or 0),
                    "certificate_size_warnings": int(profile[8] or 0),
                }
            )
        return output

    def aggregate_universes() -> list[dict[str, object]]:
        return [
            {
                "n": int(row[0]),
                "u": int(row[1]),
                "universe": str(row[2]),
                "stratum": str(row[3]),
                "memberships": int(row[4]),
                "unique_profiles": int(row[5]),
            }
            for row in connection.execute(
                """
                SELECT r.n, r.u, m.universe, m.stratum, COUNT(*),
                       COUNT(DISTINCT m.profile_id)
                FROM profile_memberships m
                JOIN profiles p ON p.profile_id = m.profile_id
                JOIN rows r ON r.row_id = p.row_id
                GROUP BY r.n, r.u, m.universe, m.stratum
                ORDER BY r.n, r.u, m.universe, m.stratum
                """
            )
        ]

    def checkpoint(*, force_print: bool = False, label: str = "checkpoint") -> None:
        nonlocal last_progress
        connection.commit()
        refresh_counts()
        metadata["elapsed_seconds"] = time.time() - started
        row_rows = aggregate_rows()
        universe_rows = aggregate_universes()
        _write_csv_atomic(
            row_path,
            (
                "n",
                "u",
                "profiles",
                "complete",
                "deferred",
                "states",
                "paired_states",
                "maximum_transient",
                "maximum_period",
                "maximum_arch_extinction",
                "period_shadow_warnings",
                "transient_bound_warnings",
                "certificate_size_warnings",
            ),
            row_rows,
        )
        _write_csv_atomic(
            universe_path,
            ("n", "u", "universe", "stratum", "memberships", "unique_profiles"),
            universe_rows,
        )
        _write_json_atomic(metadata_path, metadata)
        summary_path.write_text(_summary(metadata), encoding="utf-8")
        now = time.time()
        if force_print or now - last_progress >= progress_seconds:
            print(
                f"[{label}] profiles={metadata['profiles_processed']} states={metadata['states']} "
                f"pairs={metadata['paired_states']} deferred={metadata['deferred_profiles']} "
                f"elapsed={now - started:.1f}s",
                flush=True,
            )
            last_progress = now

    checkpoint(force_print=True, label="start")
    sources_by_row: dict[tuple[int, int], dict[Vector, SourceSpec]] = {row: {} for row in rows}
    period_cache: dict[tuple[int, int], int] = {}
    input_preflight_started = time.time()
    with _open_csv(input_path) as input_handle:
        reader = csv.DictReader(input_handle)
        required = {"ordinal", "n", "u", "height", "bridge", "cap_residues"}
        if not required.issubset(reader.fieldnames or ()):
            raise ValueError("input does not contain the complete CTF profile fields")
        for scanned, row in enumerate(reader, start=1):
            n, u = int(row["n"]), int(row["u"])
            key = n, u
            denominator = (1 << n) - 3**u
            residue_values = tuple(int(value) for value in json.loads(row["cap_residues"]))
            order = class_order(denominator, residue_values[-1])
            cache_key = denominator, order
            if cache_key not in period_cache:
                period_cache[cache_key] = multiplicative_order_two(order)
            shadow = period_cache[cache_key]
            metadata["full_input_max_shadow_period"] = max(int(metadata["full_input_max_shadow_period"]), shadow)
            metadata["full_input_shadow_period_sum"] = int(metadata["full_input_shadow_period_sum"]) + shadow
            metadata["full_input_long_shadow_profiles"] = int(metadata["full_input_long_shadow_profiles"]) + int(
                shadow > max_materialized_shadow_period
            )
            metadata["input_profiles_scanned"] = scanned
            if key in selected:
                levels_with_endpoint = tuple(int(value) for value in json.loads(row["bridge"]))
                levels = levels_with_endpoint[:-1]
                height = max(levels)
                source = tuple(1 << (height - level) for level in levels)
                spec = _merge_source(
                    sources_by_row[key],
                    n=n,
                    u=u,
                    source=source,
                    levels=levels,
                    input_ordinal=int(row["ordinal"]),
                    input_cap_residues=residue_values,
                    membership=("U5", "canonical_legal_input", row["ordinal"]),
                )
                spec.memberships.update(
                    {
                        ("U4", "inherited", "U5"),
                        ("U3", "inherited", "U5"),
                        ("U0", "inherited", "U5"),
                    }
                )
                metadata["selected_legal_profiles"] = int(metadata["selected_legal_profiles"]) + 1
            if scanned % max(10_000, checkpoint_every) == 0 or time.time() - last_progress >= progress_seconds:
                checkpoint(label="input")
    metadata["input_preflight_elapsed_seconds"] = time.time() - input_preflight_started
    missing = tuple(row for row in rows if not any(spec.is_input_legal for spec in sources_by_row[row].values()))
    if missing:
        raise ValueError(f"selected rows absent from input: {missing}")

    legal_by_row = {
        row: tuple(spec for spec in sources.values() if spec.is_input_legal) for row, sources in sources_by_row.items()
    }
    control_build_started = time.time()
    if include_controls:
        for n, u in rows:
            add_control_sources(
                sources=sources_by_row[(n, u)],
                n=n,
                u=u,
                legal_sources=legal_by_row[(n, u)],
            )
    metadata["control_build_elapsed_seconds"] = time.time() - control_build_started
    metadata["preflight_control_elapsed_seconds"] = float(metadata["input_preflight_elapsed_seconds"]) + float(
        metadata["control_build_elapsed_seconds"]
    )

    row_stats: dict[tuple[int, int], Counter[str]] = defaultdict(Counter)
    orbit_analysis_started = time.time()
    with cycle_path.open("x", encoding="utf-8") as cycle_handle:
        graphs: dict[tuple[int, int], StateGraph] = {}
        pair_graphs: dict[tuple[int, int], PairGraph] = {}

        def orbit_progress(label: str) -> None:
            if time.time() - last_progress >= progress_seconds:
                checkpoint(label=f"orbit-{label}")

        for key in rows:
            n, u = key
            increments, weights, denominator = row_data[key]
            graph = StateGraph(
                connection=connection,
                row_id=row_ids[key],
                n=n,
                u=u,
                increments=increments,
                weights=weights,
                denominator=denominator,
                cycle_writer=cycle_handle,
                progress=orbit_progress,
                max_states_per_trace=max_states_per_trace,
            )
            graphs[key] = graph
            pair_graphs[key] = PairGraph(
                connection=connection,
                state_graph=graph,
                cycle_writer=cycle_handle,
                progress=orbit_progress,
                max_states_per_trace=max_states_per_trace,
            )

        ordered_specs = [
            spec
            for legal_stage in (True, False)
            for key in rows
            for spec in sorted(sources_by_row[key].values(), key=lambda item: item.source)
            if spec.is_input_legal is legal_stage
        ]
        legal_snapshot_taken = False
        for index, spec in enumerate(ordered_specs, start=1):
            if not spec.is_input_legal and not legal_snapshot_taken:
                checkpoint(force_print=True, label="legal-stage-complete")
                metadata["legal_distinct_states"] = int(metadata["states"])
                metadata["legal_distinct_pairs"] = int(metadata["paired_states"])
                legal_snapshot_taken = True
            key = spec.n, spec.u
            graph = graphs[key]
            geometry = _geometry_fields(spec, weights=graph.weights, denominator=graph.denominator)
            profile_id = _insert_profile(
                connection,
                row_id=row_ids[key],
                spec=spec,
                geometry=geometry,
            )
            try:
                analysis = _analyze_profile(
                    connection=connection,
                    profile_id=profile_id,
                    spec=spec,
                    graph=graph,
                    pair_graph=pair_graphs[key],
                    max_materialized_shadow_period=max_materialized_shadow_period,
                )
            except OrbitMaterializationLimit:
                connection.execute(
                    "UPDATE profiles SET status = 'deferred_materialization_limit' WHERE profile_id = ?",
                    (profile_id,),
                )
                analysis = {"deferred": 1, "single_visits": 0, "pair_visits": 0}
            metadata["profiles_processed"] = index
            metadata["deferred_profiles"] = int(metadata["deferred_profiles"]) + analysis["deferred"]
            if spec.is_input_legal:
                metadata["legal_profiles_processed"] = int(metadata["legal_profiles_processed"]) + 1
                metadata["legal_single_visits"] = int(metadata["legal_single_visits"]) + analysis["single_visits"]
                metadata["legal_pair_visits"] = int(metadata["legal_pair_visits"]) + analysis["pair_visits"]
            for field in ("transient", "period", "arch_extinction"):
                if field in analysis:
                    row_stats[key][f"maximum_{field}"] = max(row_stats[key][f"maximum_{field}"], analysis[field])
            metadata["maximum_transient"] = max(
                int(metadata["maximum_transient"]),
                int(analysis.get("transient", 0)),
            )
            metadata["maximum_period"] = max(int(metadata["maximum_period"]), int(analysis.get("period", 0)))
            metadata["maximum_arch_extinction"] = max(
                int(metadata["maximum_arch_extinction"]),
                int(analysis.get("arch_extinction", 0)),
            )
            if index % checkpoint_every == 0 or time.time() - last_progress >= progress_seconds:
                checkpoint(label="profile")
        if not legal_snapshot_taken:
            checkpoint(force_print=True, label="legal-stage-complete")
            metadata["legal_distinct_states"] = int(metadata["states"])
            metadata["legal_distinct_pairs"] = int(metadata["paired_states"])

    metadata["orbit_analysis_elapsed_seconds"] = time.time() - orbit_analysis_started
    checkpoint(force_print=True, label="analysis-complete")
    elapsed = time.time() - started
    attempted = int(metadata["legal_single_visits"])
    distinct = int(metadata["legal_distinct_states"])
    metadata["legal_state_reuse_fraction"] = None if attempted == 0 else 1 - distinct / attempted
    metadata["legal_attempted_to_distinct_ratio"] = None if distinct == 0 else attempted / distinct
    metadata["elapsed_seconds"] = elapsed
    metadata["status"] = "complete"
    connection.commit()
    checkpoint_result = connection.execute("PRAGMA wal_checkpoint(TRUNCATE)").fetchone()
    metadata["sqlite_wal_checkpoint"] = {
        "mode": "TRUNCATE",
        "busy": int(checkpoint_result[0]),
        "remaining_log_frames": int(checkpoint_result[1]),
        "checkpointed_frames": int(checkpoint_result[2]),
        "completed_before_artifact_measurement": True,
    }

    def set_final_accounting(output_bytes: int) -> None:
        metadata["output_bytes"] = output_bytes
        metadata["resource_estimates"] = _resource_estimates(
            metadata=metadata,
            orbit_elapsed=float(metadata["orbit_analysis_elapsed_seconds"]),
            output_bytes=output_bytes,
        )
        warnings: list[str] = []
        reuse_fraction = metadata["legal_state_reuse_fraction"]
        attempted_ratio = metadata["legal_attempted_to_distinct_ratio"]
        if (reuse_fraction is not None and float(reuse_fraction) < MIN_REUSE_FRACTION) or (
            attempted_ratio is not None and float(attempted_ratio) < MIN_ATTEMPTED_TO_DISTINCT_RATIO
        ):
            warnings.append("legal state-sharing gate crossed")
        if int(metadata["period_shadow_warning_profiles"]):
            warnings.append("one or more vector periods exceed twice their class-shadow periods")
        if int(metadata["transient_bound_warning_profiles"]):
            warnings.append("one or more vector transients exceed 4u+H")
        if int(metadata["certificate_size_warning_profiles"]):
            warnings.append("one or more compact profile certificates are not smaller than explicit orbits")
        primary_name = str(dict(metadata["resource_estimates"])["primary_scenario"])
        primary = dict(dict(dict(metadata["resource_estimates"])["scenarios"])[primary_name])
        if bool(primary["runtime_gate_crossed"]):
            warnings.append("primary full-panel runtime projection exceeds two hours")
        if bool(primary["output_gate_crossed"]):
            warnings.append("primary full-panel durable-output projection exceeds 5 GiB")
        if int(metadata["full_input_long_shadow_profiles"]):
            warnings.append("full input contains class-shadow periods above the literal materialization cap")
        metadata["warnings"] = warnings

    set_final_accounting(_artifact_bytes(accounted_artifacts))
    _write_json_atomic(metadata_path, metadata)
    summary_path.write_text(_summary(metadata), encoding="utf-8")

    print(
        f"[complete] profiles={metadata['profiles_processed']} states={metadata['states']} "
        f"pairs={metadata['paired_states']} deferred={metadata['deferred_profiles']} "
        f"elapsed={elapsed:.1f}s",
        flush=True,
    )
    connection.close()
    return metadata


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-path", type=Path, required=True)
    parser.add_argument("--rows", type=parse_rows, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--include-controls", action="store_true")
    parser.add_argument("--checkpoint-every", type=int, default=100)
    parser.add_argument("--progress-seconds", type=float, default=3.0)
    parser.add_argument("--max-materialized-shadow-period", type=int, default=100_000)
    parser.add_argument("--max-states-per-trace", type=int, default=200_000)
    parser.add_argument("--threshold-max-states-per-profile", type=int, default=1_000)
    parser.add_argument(
        "--baseline-full-response-seconds",
        type=float,
        default=DEFAULT_FULL_RESPONSE_BASELINE_SECONDS,
    )
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    return parser


def main(argv: Iterable[str] | None = None) -> int:
    """CLI entry point."""
    args = _parser().parse_args(argv)
    run_probe(
        input_path=args.input_path,
        rows=args.rows,
        output_prefix=args.output_prefix,
        include_controls=args.include_controls,
        checkpoint_every=args.checkpoint_every,
        progress_seconds=args.progress_seconds,
        max_materialized_shadow_period=args.max_materialized_shadow_period,
        max_states_per_trace=args.max_states_per_trace,
        threshold_max_states_per_profile=args.threshold_max_states_per_profile,
        baseline_full_response_seconds=args.baseline_full_response_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=" ".join(sys.argv),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
