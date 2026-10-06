#!/usr/bin/env python3
"""Census exact fixed-height CTF fibers and raw cap collisions on frozen E1."""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
import math
import os
import sqlite3
import sys
import time
from collections import Counter, defaultdict
from collections.abc import Iterable, Sequence
from dataclasses import dataclass, field
from itertools import combinations
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_adversarial_admissibility_deficit import mechanical_increments  # noqa: E402
from tools.probe_constrained_rho_floor_loss import mechanical_weights  # noqa: E402
from tools.probe_ctf_cap_towers import cap_residues  # noqa: E402

SCHEMA_VERSION = "ctf-closure-adaptive-e1-v1"
PINNED_INPUT = Path("working_data/cap_tower_first_return/ctf_cap_towers_all_heights_20260727_records.csv.gz")
PINNED_SHA256 = "0c81ce0232fc00e7cadd4cd1059f0a451602ded836f31727758ff3ebb7567621"
EXPECTED_ROWS = (
    (5, 3),
    (7, 4),
    (8, 5),
    (12, 7),
    (13, 8),
    (18, 11),
    (21, 13),
    (23, 14),
    (27, 17),
    (29, 18),
)
EXPECTED_RECORDS = 1_552_622

REQUIRED_INPUT_FIELDS = {
    "ordinal",
    "n",
    "u",
    "height",
    "bridge",
    "cap_residues",
    "proper_zero_depths",
    "cap_primitive",
    "full_zero",
}

FIBER_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "denominator",
    "fixed_residue",
    "class_size",
    "minimum_height",
    "maximum_height",
    "contains_zero_control",
    "unordered_pairs",
    "witness_member_kind",
    "witness_member_key",
    "witness_input_ordinal",
    "witness_height",
    "witness_bridge",
)

MEMBER_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "denominator",
    "fixed_residue",
    "class_size",
    "contains_zero_control",
    "member_kind",
    "member_key",
    "input_ordinal",
    "height",
    "bridge",
    "native_source",
    "native_residue",
    "homogenization_multiplier",
    "fixed_source",
    "fixed_residue_scaled",
    "fixed_residue_direct",
    "cap_residues",
    "proper_zero_depths",
    "cap_primitive",
    "full_zero",
)

RAW_COLLISION_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "denominator",
    "source_ordinal",
    "bridge",
    "height",
    "depth_i",
    "depth_j",
    "common_raw_residue",
)

PRIMARY_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "denominator",
    "denominator_factorization",
    "prime",
    "exponent",
    "modulus",
    "scope",
    "augmented_profiles",
    "projected_class_count",
    "repeated_projected_classes",
    "maximum_projected_fiber_size",
    "projected_neutral_pairs",
    "full_lift_pairs",
    "quotient_only_failure_pairs",
    "projected_zero_profiles_full_nonzero",
    "distinct_nonzero_full_classes_in_projected_zero",
    "projected_zero_nonzero_full_class_witnesses",
)

PROJECTED_CAP_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "denominator",
    "prime",
    "exponent",
    "modulus",
    "scope",
    "profiles_scanned",
    "proper_depth_pairs_tested",
    "projected_collision_pairs",
    "full_collision_pairs",
    "quotient_only_collision_pairs",
    "profiles_with_projected_collision",
    "first_source_ordinal",
    "first_bridge",
    "first_height",
    "first_depth_i",
    "first_depth_j",
    "first_common_residue",
)


@dataclass(frozen=True)
class RowContext:
    """Exact arithmetic data for one indexed row."""

    n: int
    u: int
    z: int
    denominator: int
    increments: tuple[int, ...]
    weights: tuple[int, ...]
    factorization: tuple[tuple[int, int], ...]
    primary_moduli: tuple[tuple[int, int, int], ...]


@dataclass(frozen=True)
class Profile:
    """One independently validated E1 profile or explicit zero control."""

    context: RowContext
    member_kind: str
    member_key: str
    ordinal: int | None
    height: int
    bridge: tuple[int, ...]
    native_source: tuple[int, ...]
    native_residue: int
    multiplier: int
    fixed_source: tuple[int, ...]
    fixed_residue: int
    cap_values: tuple[int, ...]
    proper_zeros: tuple[int, ...]
    cap_primitive: bool
    full_zero: bool


@dataclass
class ProbeState:
    """Mutable counters that are serialized at every durable checkpoint."""

    metadata: dict[str, object]
    row_counts: dict[tuple[int, int], Counter[str]] = field(default_factory=lambda: defaultdict(Counter))
    projected_pending: dict[tuple[int, int, int, int, int], Counter[str]] = field(
        default_factory=lambda: defaultdict(Counter)
    )
    projected_first: dict[tuple[int, int, int, int, int], dict[str, object]] = field(default_factory=dict)


@dataclass(frozen=True)
class OutputPaths:
    """All durable artifacts produced under one prefix."""

    database: Path
    events: Path
    checkpoint: Path
    metadata: Path
    summary: Path
    repeated_fibers: Path
    repeated_members: Path
    raw_collisions: Path
    primary_quotients: Path
    projected_cap: Path
    failures: Path


def _json(value: object) -> str:
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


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
    with temporary.open("x", encoding="utf-8") as handle:
        handle.write(json.dumps(payload, indent=2, sort_keys=True) + "\n")
        handle.flush()
        os.fsync(handle.fileno())
    temporary.replace(path)


def _write_text_atomic(path: Path, content: str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("x", encoding="utf-8") as handle:
        handle.write(content)
        handle.flush()
        os.fsync(handle.fileno())
    temporary.replace(path)


def prime_factorization(value: int) -> tuple[tuple[int, int], ...]:
    """Return the exact increasing prime factorization of a positive integer."""
    if value < 1:
        raise ValueError("factorization requires a positive integer")
    factors: list[tuple[int, int]] = []
    divisor = 2
    remaining = value
    while divisor * divisor <= remaining:
        exponent = 0
        while remaining % divisor == 0:
            remaining //= divisor
            exponent += 1
        if exponent:
            factors.append((divisor, exponent))
        divisor = 3 if divisor == 2 else divisor + 2
    if remaining > 1:
        factors.append((remaining, 1))
    return tuple(factors)


def proper_prime_power_divisors(
    value: int,
) -> tuple[tuple[int, int, int], ...]:
    """Return every ``(prime, exponent, prime**exponent)`` strictly below value."""
    powers: list[tuple[int, int, int]] = []
    for prime, maximum_exponent in prime_factorization(value):
        modulus = 1
        for exponent in range(1, maximum_exponent + 1):
            modulus *= prime
            if modulus < value:
                powers.append((prime, exponent, modulus))
    return tuple(sorted(powers, key=lambda item: item[2]))


def raw_collision_pairs(values: Sequence[int], modulus: int) -> tuple[tuple[int, int, int], ...]:
    """Return all unordered equal-residue depth pairs modulo ``modulus``."""
    if modulus <= 1:
        raise ValueError("collision modulus must exceed one")
    return tuple(
        (left, right, values[left] % modulus)
        for left, right in combinations(range(len(values)), 2)
        if values[left] % modulus == values[right] % modulus
    )


def nonnegative_partition(total: int, lifted: int, *, label: str) -> tuple[int, int]:
    """Return ``(lifted, total-lifted)`` after validating an exact partition."""
    if lifted < 0 or total < lifted:
        raise ArithmeticError(
            f"{label} partition is invalid: expected 0 <= lifted <= total, found lifted={lifted}, total={total}"
        )
    return lifted, total - lifted


def _row_context(n: int, u: int) -> RowContext:
    if not (1 <= u < n < 2 * u) or math.gcd(n, u) != 1:
        raise ValueError(f"row {(n, u)} is outside the coprime binary strip")
    z = n - u
    denominator = (1 << n) - 3**u
    if denominator <= 1 or denominator % 2 == 0:
        raise ValueError(f"row {(n, u)} does not have odd D > 1")
    factorization = prime_factorization(denominator)
    if math.prod(prime**exponent for prime, exponent in factorization) != denominator:
        raise ArithmeticError("factorization failed exact reconstruction")
    return RowContext(
        n=n,
        u=u,
        z=z,
        denominator=denominator,
        increments=mechanical_increments(u, z),
        weights=mechanical_weights(u, z),
        factorization=factorization,
        primary_moduli=proper_prime_power_divisors(denominator),
    )


def _integer_tuple(encoded: str, *, field_name: str) -> tuple[int, ...]:
    value = json.loads(encoded)
    if not isinstance(value, list) or any(type(item) is not int for item in value):
        raise ValueError(f"{field_name} must encode an integer list")
    return tuple(value)


def _binary_flag(value: str, *, field_name: str) -> bool:
    if value not in {"0", "1"}:
        raise ValueError(f"{field_name} must be 0 or 1")
    return value == "1"


def validate_profile(raw: dict[str, str], *, expected_ordinal: int, context: RowContext) -> Profile:
    """Independently reconstruct and validate one raw E1 record."""
    ordinal = int(raw["ordinal"])
    n, u = int(raw["n"]), int(raw["u"])
    if ordinal != expected_ordinal:
        raise ValueError(f"input ordinal discontinuity: expected {expected_ordinal}, found {ordinal}")
    if (n, u) != (context.n, context.u):
        raise ValueError("row context does not match input record")
    height = int(raw["height"])
    bridge = _integer_tuple(raw["bridge"], field_name="bridge")
    if (
        len(bridge) != u + 1
        or bridge[0] != 0
        or bridge[-1] != 0
        or any(level < 0 or level > context.z for level in bridge)
        or height <= 0
        or height != max(bridge)
    ):
        raise ValueError("stored bridge, endpoints, or height is invalid")
    if any(bridge[phase + 1] > bridge[phase] + context.increments[phase] for phase in range(u)):
        raise ValueError("stored bridge violates the legal step inequality")

    stored_caps = _integer_tuple(raw["cap_residues"], field_name="cap_residues")
    reconstructed_caps = cap_residues(
        bridge,
        weights=context.weights,
        denominator=context.denominator,
    )
    if stored_caps != reconstructed_caps:
        raise ArithmeticError("stored raw cap sequence failed exact reconstruction")
    proper_zeros = tuple(depth for depth, residue in enumerate(reconstructed_caps[:-1]) if residue == 0)
    if _integer_tuple(raw["proper_zero_depths"], field_name="proper_zero_depths") != proper_zeros:
        raise ArithmeticError("stored proper-zero depths failed exact reconstruction")
    cap_primitive = _binary_flag(raw["cap_primitive"], field_name="cap_primitive")
    full_zero = _binary_flag(raw["full_zero"], field_name="full_zero")
    if cap_primitive != (not proper_zeros) or full_zero != (reconstructed_caps[-1] == 0):
        raise ArithmeticError("stored cap status flag failed exact reconstruction")

    native_source = tuple(1 << (height - level) for level in bridge[:-1])
    native_residue = (
        sum(value * weight for value, weight in zip(native_source, context.weights, strict=True)) % context.denominator
    )
    if native_residue != reconstructed_caps[-1]:
        raise ArithmeticError("native source character disagrees with the full raw cap")
    multiplier = 1 << (context.z - height)
    scaled = multiplier * native_residue % context.denominator
    fixed_source = tuple(1 << (context.z - level) for level in bridge[:-1])
    direct = (
        sum(value * weight for value, weight in zip(fixed_source, context.weights, strict=True)) % context.denominator
    )
    if scaled != direct:
        raise ArithmeticError("scaled and direct fixed-height classes disagree")
    return Profile(
        context=context,
        member_kind="positive",
        member_key=f"positive:{ordinal}",
        ordinal=ordinal,
        height=height,
        bridge=bridge,
        native_source=native_source,
        native_residue=native_residue,
        multiplier=multiplier,
        fixed_source=fixed_source,
        fixed_residue=direct,
        cap_values=reconstructed_caps,
        proper_zeros=proper_zeros,
        cap_primitive=cap_primitive,
        full_zero=full_zero,
    )


def zero_control(context: RowContext) -> Profile:
    """Construct the omitted zero ideal directly at native and common height."""
    bridge = (0,) * (context.u + 1)
    native_source = (1,) * context.u
    native_residue = sum(context.weights) % context.denominator
    multiplier = 1 << context.z
    fixed_source = (multiplier,) * context.u
    fixed_residue = (
        sum(value * weight for value, weight in zip(fixed_source, context.weights, strict=True)) % context.denominator
    )
    if fixed_residue != multiplier * native_residue % context.denominator:
        raise ArithmeticError("zero-control fixed class failed scaling")
    return Profile(
        context=context,
        member_kind="zero_control",
        member_key=f"zero:{context.n}:{context.u}",
        ordinal=None,
        height=0,
        bridge=bridge,
        native_source=native_source,
        native_residue=native_residue,
        multiplier=multiplier,
        fixed_source=fixed_source,
        fixed_residue=fixed_residue,
        cap_values=(native_residue,),
        proper_zeros=(),
        cap_primitive=True,
        full_zero=native_residue == 0,
    )


def _paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        database=prefix.with_name(prefix.name + "_classes.sqlite"),
        events=prefix.with_name(prefix.name + "_events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "_checkpoint.json"),
        metadata=prefix.with_name(prefix.name + "_metadata.json"),
        summary=prefix.with_name(prefix.name + "_summary.md"),
        repeated_fibers=prefix.with_name(prefix.name + "_repeated_fibers.csv"),
        repeated_members=prefix.with_name(prefix.name + "_repeated_members.csv"),
        raw_collisions=prefix.with_name(prefix.name + "_raw_cap_collisions.csv"),
        primary_quotients=prefix.with_name(prefix.name + "_primary_quotients.csv"),
        projected_cap=prefix.with_name(prefix.name + "_projected_cap.csv"),
        failures=prefix.with_name(prefix.name + "_failures.jsonl"),
    )


def _initialize_database(connection: sqlite3.Connection) -> None:
    connection.executescript(
        """
        CREATE TABLE fixed_classes (
            n INTEGER NOT NULL,
            u INTEGER NOT NULL,
            residue TEXT NOT NULL,
            count INTEGER NOT NULL,
            min_height INTEGER NOT NULL,
            max_height INTEGER NOT NULL,
            zero_controls INTEGER NOT NULL,
            witness_member_kind TEXT NOT NULL,
            witness_member_key TEXT NOT NULL,
            witness_input_ordinal INTEGER,
            witness_height INTEGER NOT NULL,
            witness_bridge TEXT NOT NULL,
            PRIMARY KEY (n, u, residue)
        );
        CREATE TABLE primary_classes (
            n INTEGER NOT NULL,
            u INTEGER NOT NULL,
            prime INTEGER NOT NULL,
            exponent INTEGER NOT NULL,
            modulus TEXT NOT NULL,
            residue TEXT NOT NULL,
            count INTEGER NOT NULL,
            PRIMARY KEY (n, u, modulus, residue)
        );
        CREATE TABLE primary_zero_full_classes (
            n INTEGER NOT NULL,
            u INTEGER NOT NULL,
            prime INTEGER NOT NULL,
            exponent INTEGER NOT NULL,
            modulus TEXT NOT NULL,
            full_residue TEXT NOT NULL,
            count INTEGER NOT NULL,
            witness_member_kind TEXT NOT NULL,
            witness_member_key TEXT NOT NULL,
            witness_input_ordinal INTEGER,
            witness_height INTEGER NOT NULL,
            witness_bridge TEXT NOT NULL,
            PRIMARY KEY (n, u, modulus, full_residue)
        );
        CREATE TABLE projected_cap_stats (
            n INTEGER NOT NULL,
            u INTEGER NOT NULL,
            prime INTEGER NOT NULL,
            exponent INTEGER NOT NULL,
            modulus TEXT NOT NULL,
            profiles_scanned INTEGER NOT NULL,
            proper_depth_pairs_tested INTEGER NOT NULL,
            collision_pairs INTEGER NOT NULL,
            profiles_with_collision INTEGER NOT NULL,
            first_source_ordinal INTEGER,
            first_bridge TEXT,
            first_height INTEGER,
            first_depth_i INTEGER,
            first_depth_j INTEGER,
            first_common_residue TEXT,
            PRIMARY KEY (n, u, modulus)
        );
        CREATE TABLE run_state (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL
        );
        """
    )


def _upsert_fixed_class(connection: sqlite3.Connection, profile: Profile) -> int:
    context = profile.context
    row = connection.execute(
        """
        INSERT INTO fixed_classes (
            n, u, residue, count, min_height, max_height, zero_controls,
            witness_member_kind, witness_member_key, witness_input_ordinal,
            witness_height, witness_bridge
        ) VALUES (?, ?, ?, 1, ?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT (n, u, residue) DO UPDATE SET
            count = fixed_classes.count + 1,
            min_height = MIN(fixed_classes.min_height, excluded.min_height),
            max_height = MAX(fixed_classes.max_height, excluded.max_height),
            zero_controls = fixed_classes.zero_controls + excluded.zero_controls
        RETURNING count
        """,
        (
            context.n,
            context.u,
            str(profile.fixed_residue),
            profile.height,
            profile.height,
            int(profile.member_kind == "zero_control"),
            profile.member_kind,
            profile.member_key,
            profile.ordinal,
            profile.height,
            _json(profile.bridge),
        ),
    ).fetchone()
    if row is None:
        raise ArithmeticError("fixed-class upsert did not return its new count")
    return int(row[0])


def _upsert_primary_classes(connection: sqlite3.Connection, profile: Profile) -> None:
    context = profile.context
    for prime, exponent, modulus in context.primary_moduli:
        projected = profile.fixed_residue % modulus
        connection.execute(
            """
            INSERT INTO primary_classes (
                n, u, prime, exponent, modulus, residue, count
            ) VALUES (?, ?, ?, ?, ?, ?, 1)
            ON CONFLICT (n, u, modulus, residue) DO UPDATE SET
                count = primary_classes.count + 1
            """,
            (context.n, context.u, prime, exponent, str(modulus), str(projected)),
        )
        if projected != 0 or profile.fixed_residue == 0:
            continue
        connection.execute(
            """
            INSERT INTO primary_zero_full_classes (
                n, u, prime, exponent, modulus, full_residue, count,
                witness_member_kind, witness_member_key, witness_input_ordinal,
                witness_height, witness_bridge
            ) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, ?, ?)
            ON CONFLICT (n, u, modulus, full_residue) DO UPDATE SET
                count = primary_zero_full_classes.count + 1
            """,
            (
                context.n,
                context.u,
                prime,
                exponent,
                str(modulus),
                str(profile.fixed_residue),
                profile.member_kind,
                profile.member_key,
                profile.ordinal,
                profile.height,
                _json(profile.bridge),
            ),
        )


def _insert_profile(connection: sqlite3.Connection, profile: Profile) -> int:
    class_size = _upsert_fixed_class(connection, profile)
    _upsert_primary_classes(connection, profile)
    return class_size


def _update_fixed_counters(state: ProbeState, profile: Profile, *, class_size: int) -> None:
    metadata = state.metadata
    metadata["augmented_profiles"] = int(metadata["augmented_profiles"]) + 1
    metadata["fixed_neutral_pairs"] = int(metadata["fixed_neutral_pairs"]) + class_size - 1
    metadata["fixed_zero_class_population"] = int(metadata["fixed_zero_class_population"]) + int(
        profile.fixed_residue == 0
    )
    if class_size == 1:
        metadata["fixed_class_count"] = int(metadata["fixed_class_count"]) + 1
    elif class_size == 2:
        metadata["repeated_fixed_classes"] = int(metadata["repeated_fixed_classes"]) + 1
    if class_size > int(metadata["maximum_fixed_fiber_size"]):
        metadata["maximum_fixed_fiber_size"] = class_size
        metadata["maximum_fixed_fiber_witness"] = {
            "n": profile.context.n,
            "u": profile.context.u,
            "fixed_residue": profile.fixed_residue,
            "member_key": profile.member_key,
            "bridge": list(profile.bridge),
        }


def _member_record(profile: Profile, *, class_size: int, contains_zero: bool) -> dict[str, object]:
    context = profile.context
    return {
        "schema_version": SCHEMA_VERSION,
        "n": context.n,
        "u": context.u,
        "z": context.z,
        "denominator": context.denominator,
        "fixed_residue": profile.fixed_residue,
        "class_size": class_size,
        "contains_zero_control": int(contains_zero),
        "member_kind": profile.member_kind,
        "member_key": profile.member_key,
        "input_ordinal": "" if profile.ordinal is None else profile.ordinal,
        "height": profile.height,
        "bridge": _json(profile.bridge),
        "native_source": _json(profile.native_source),
        "native_residue": profile.native_residue,
        "homogenization_multiplier": profile.multiplier,
        "fixed_source": _json(profile.fixed_source),
        "fixed_residue_scaled": profile.multiplier * profile.native_residue % context.denominator,
        "fixed_residue_direct": profile.fixed_residue,
        "cap_residues": _json(profile.cap_values),
        "proper_zero_depths": _json(profile.proper_zeros),
        "cap_primitive": int(profile.cap_primitive),
        "full_zero": int(profile.full_zero),
    }


def _summary(metadata: dict[str, object], paths: OutputPaths) -> str:
    return f"""# CTF Adaptive Closure Incidence Census

Date: 2026-07-30
Status: {metadata["status"]}
Schema: `{SCHEMA_VERSION}`

- stage: `{metadata["stage"]}`
- input: `{metadata["input_path"]}`
- verified SHA-256: `{metadata["input_sha256"]}`
- first-pass profiles validated: `{metadata["input_records_validated"]}`
- zero controls added: `{metadata["zero_controls_added"]}`
- augmented profiles: `{metadata["augmented_profiles"]}`
- fixed-height classes: `{metadata["fixed_class_count"]}`
- repeated fixed-height classes: `{metadata["repeated_fixed_classes"]}`
- fixed-height-neutral unordered pairs: `{metadata["fixed_neutral_pairs"]}`
- maximum fixed fiber size: `{metadata["maximum_fixed_fiber_size"]}`
- full raw proper-cap collisions: `{metadata["full_raw_cap_collisions"]}`
- second-pass repeated members recovered: `{metadata["repeated_members_recovered"]}`
- class/checkpoint database: [`{paths.database.name}`]({paths.database.name})
- events: [`{paths.events.name}`]({paths.events.name})
- checkpoint: [`{paths.checkpoint.name}`]({paths.checkpoint.name})
- repeated fibers: [`{paths.repeated_fibers.name}`]({paths.repeated_fibers.name})
- repeated members: [`{paths.repeated_members.name}`]({paths.repeated_members.name})
- full raw-cap collisions: [`{paths.raw_collisions.name}`]({paths.raw_collisions.name})
- fixed primary quotients: [`{paths.primary_quotients.name}`]({paths.primary_quotients.name})
- projected-cap aggregates: [`{paths.projected_cap.name}`]({paths.projected_cap.name})
- validation failures: [`{paths.failures.name}`]({paths.failures.name})
- run log: `{metadata["log_path"]}`
- detached session: `{metadata["session_name"]}`
- status command: `screen -ls | grep {metadata["session_name"]}`
- command: `{metadata["command"]}`

All arithmetic is exact Python integer arithmetic. Fixed classes use the
common height `H_hom = z`, and every stored cap sequence and fixed class is
independently reconstructed. Primary-quotient records are labeled
`quotient_only` and make no full-cokernel or admissibility claim.
"""


def _emit_event(handle, event: str, state: ProbeState, **payload: object) -> None:
    record = {
        "schema_version": SCHEMA_VERSION,
        "event": event,
        "stage": state.metadata["stage"],
        "unix_time": time.time(),
        **payload,
    }
    handle.write(_json(record) + "\n")
    handle.flush()


def _flush_projected_stats(connection: sqlite3.Connection, state: ProbeState) -> None:
    for key, counts in state.projected_pending.items():
        n, u, prime, exponent, modulus = key
        first = state.projected_first.get(key, {})
        connection.execute(
            """
            INSERT INTO projected_cap_stats (
                n, u, prime, exponent, modulus, profiles_scanned,
                proper_depth_pairs_tested, collision_pairs,
                profiles_with_collision, first_source_ordinal, first_bridge,
                first_height, first_depth_i, first_depth_j, first_common_residue
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT (n, u, modulus) DO UPDATE SET
                profiles_scanned = projected_cap_stats.profiles_scanned
                    + excluded.profiles_scanned,
                proper_depth_pairs_tested = projected_cap_stats.proper_depth_pairs_tested
                    + excluded.proper_depth_pairs_tested,
                collision_pairs = projected_cap_stats.collision_pairs
                    + excluded.collision_pairs,
                profiles_with_collision = projected_cap_stats.profiles_with_collision
                    + excluded.profiles_with_collision,
                first_source_ordinal = COALESCE(
                    projected_cap_stats.first_source_ordinal,
                    excluded.first_source_ordinal
                ),
                first_bridge = COALESCE(projected_cap_stats.first_bridge, excluded.first_bridge),
                first_height = COALESCE(projected_cap_stats.first_height, excluded.first_height),
                first_depth_i = COALESCE(projected_cap_stats.first_depth_i, excluded.first_depth_i),
                first_depth_j = COALESCE(projected_cap_stats.first_depth_j, excluded.first_depth_j),
                first_common_residue = COALESCE(
                    projected_cap_stats.first_common_residue,
                    excluded.first_common_residue
                )
            """,
            (
                n,
                u,
                prime,
                exponent,
                str(modulus),
                counts["profiles_scanned"],
                counts["proper_depth_pairs_tested"],
                counts["collision_pairs"],
                counts["profiles_with_collision"],
                first.get("source_ordinal"),
                first.get("bridge"),
                first.get("height"),
                first.get("depth_i"),
                first.get("depth_j"),
                None if "common_residue" not in first else str(first["common_residue"]),
            ),
        )
    state.projected_pending.clear()
    state.projected_first.clear()


def _checkpoint(
    *,
    connection: sqlite3.Connection,
    state: ProbeState,
    paths: OutputPaths,
    event_handle,
    output_handles: Iterable[object],
    event: str,
) -> None:
    _flush_projected_stats(connection, state)
    for key in (
        "stage",
        "input_records_validated",
        "second_pass_records_validated",
        "full_raw_cap_collisions",
        "repeated_members_recovered",
    ):
        connection.execute(
            "INSERT OR REPLACE INTO run_state (key, value) VALUES (?, ?)",
            (key, str(state.metadata[key])),
        )
    connection.commit()
    state.metadata["elapsed_seconds"] = time.time() - float(state.metadata["started_unix"])
    state.metadata["by_row"] = {
        f"{n},{u}": dict(sorted(counts.items())) for (n, u), counts in sorted(state.row_counts.items())
    }
    _emit_event(
        event_handle,
        event,
        state,
        input_records_validated=state.metadata["input_records_validated"],
        second_pass_records_validated=state.metadata["second_pass_records_validated"],
        full_raw_cap_collisions=state.metadata["full_raw_cap_collisions"],
    )
    for handle in (event_handle, *output_handles):
        handle.flush()
        os.fsync(handle.fileno())
    _write_json_atomic(paths.checkpoint, state.metadata)
    _write_json_atomic(paths.metadata, state.metadata)
    _write_text_atomic(paths.summary, _summary(state.metadata, paths))


def _record_cap_diagnostics(
    profile: Profile,
    *,
    state: ProbeState,
    raw_writer: csv.DictWriter,
) -> None:
    context = profile.context
    proper = profile.cap_values[:-1]
    pair_tests = len(proper) * (len(proper) - 1) // 2
    full_collisions = raw_collision_pairs(proper, context.denominator)
    row = state.row_counts[(context.n, context.u)]
    row["proper_depth_pairs_tested"] += pair_tests
    row["full_raw_cap_collisions"] += len(full_collisions)
    row["profiles_with_full_raw_collision"] += int(bool(full_collisions))
    state.metadata["full_raw_cap_collisions"] = int(state.metadata["full_raw_cap_collisions"]) + len(full_collisions)
    state.metadata["proper_depth_pairs_tested"] = int(state.metadata["proper_depth_pairs_tested"]) + pair_tests
    for left, right, residue in full_collisions:
        raw_writer.writerow(
            {
                "schema_version": SCHEMA_VERSION,
                "n": context.n,
                "u": context.u,
                "z": context.z,
                "denominator": context.denominator,
                "source_ordinal": profile.ordinal,
                "bridge": _json(profile.bridge),
                "height": profile.height,
                "depth_i": left,
                "depth_j": right,
                "common_raw_residue": residue,
            }
        )

    for prime, exponent, modulus in context.primary_moduli:
        key = context.n, context.u, prime, exponent, modulus
        collisions = raw_collision_pairs(proper, modulus)
        counts = state.projected_pending[key]
        counts["profiles_scanned"] += 1
        counts["proper_depth_pairs_tested"] += pair_tests
        counts["collision_pairs"] += len(collisions)
        counts["profiles_with_collision"] += int(bool(collisions))
        if collisions and key not in state.projected_first:
            left, right, residue = collisions[0]
            state.projected_first[key] = {
                "source_ordinal": profile.ordinal,
                "bridge": _json(profile.bridge),
                "height": profile.height,
                "depth_i": left,
                "depth_j": right,
                "common_residue": residue,
            }


def _class_statistics(connection: sqlite3.Connection) -> dict[str, int]:
    row = connection.execute(
        """
        SELECT COUNT(*), COALESCE(SUM(count > 1), 0),
               COALESCE(SUM(count * (count - 1) / 2), 0),
               COALESCE(SUM(CASE WHEN residue = '0' THEN count ELSE 0 END), 0),
               COALESCE(MAX(count), 0), COALESCE(SUM(count), 0)
        FROM fixed_classes
        """
    ).fetchone()
    if row is None:
        return {}
    return {
        "fixed_class_count": int(row[0]),
        "repeated_fixed_classes": int(row[1]),
        "fixed_neutral_pairs": int(row[2]),
        "fixed_zero_class_population": int(row[3]),
        "maximum_fixed_fiber_size": int(row[4]),
        "augmented_profiles": int(row[5]),
    }


def _write_repeated_fibers(
    connection: sqlite3.Connection,
    writer: csv.DictWriter,
    contexts: dict[tuple[int, int], RowContext],
) -> dict[tuple[int, int, int], tuple[int, bool]]:
    repeated: dict[tuple[int, int, int], tuple[int, bool]] = {}
    rows = connection.execute(
        """
        SELECT n, u, residue, count, min_height, max_height, zero_controls,
               witness_member_kind, witness_member_key, witness_input_ordinal,
               witness_height, witness_bridge
        FROM fixed_classes
        WHERE count > 1
        ORDER BY n, u, CAST(residue AS INTEGER)
        """
    )
    for row in rows:
        n, u, residue, count = int(row[0]), int(row[1]), int(row[2]), int(row[3])
        context = contexts[(n, u)]
        contains_zero = bool(row[6])
        repeated[(n, u, residue)] = count, contains_zero
        writer.writerow(
            {
                "schema_version": SCHEMA_VERSION,
                "n": n,
                "u": u,
                "z": context.z,
                "denominator": context.denominator,
                "fixed_residue": residue,
                "class_size": count,
                "minimum_height": int(row[4]),
                "maximum_height": int(row[5]),
                "contains_zero_control": int(contains_zero),
                "unordered_pairs": count * (count - 1) // 2,
                "witness_member_kind": row[7],
                "witness_member_key": row[8],
                "witness_input_ordinal": "" if row[9] is None else int(row[9]),
                "witness_height": int(row[10]),
                "witness_bridge": row[11],
            }
        )
    return repeated


def _primary_witnesses(
    connection: sqlite3.Connection,
    *,
    n: int,
    u: int,
    modulus: int,
) -> list[dict[str, object]]:
    rows = connection.execute(
        """
        SELECT full_residue, witness_member_kind, witness_member_key,
               witness_input_ordinal, witness_height, witness_bridge
        FROM primary_zero_full_classes
        WHERE n = ? AND u = ? AND modulus = ?
        ORDER BY CAST(full_residue AS INTEGER), witness_input_ordinal
        LIMIT 2
        """,
        (n, u, str(modulus)),
    )
    return [
        {
            "full_residue": int(row[0]),
            "member_kind": row[1],
            "kind_code": 0 if row[1] == "zero_control" else 1,
            "member_key": row[2],
            "input_ordinal": None if row[3] is None else int(row[3]),
            "ordinal_sentinel": -1 if row[3] is None else int(row[3]),
            "height": int(row[4]),
            "bridge": json.loads(row[5]),
        }
        for row in rows
    ]


def _write_primary_outputs(
    connection: sqlite3.Connection,
    *,
    primary_writer: csv.DictWriter,
    projected_writer: csv.DictWriter,
    contexts: dict[tuple[int, int], RowContext],
    row_counts: dict[tuple[int, int], Counter[str]],
) -> None:
    for (n, u), context in sorted(contexts.items()):
        augmented = int(
            connection.execute(
                "SELECT COALESCE(SUM(count), 0) FROM fixed_classes WHERE n = ? AND u = ?",
                (n, u),
            ).fetchone()[0]
        )
        full_fixed_pairs = int(
            connection.execute(
                """
                SELECT COALESCE(SUM(count * (count - 1) / 2), 0)
                FROM fixed_classes
                WHERE n = ? AND u = ?
                """,
                (n, u),
            ).fetchone()[0]
        )
        full_cap_collisions = row_counts[(n, u)]["full_raw_cap_collisions"]
        for prime, exponent, modulus in context.primary_moduli:
            aggregate = connection.execute(
                """
                SELECT COUNT(*), COALESCE(SUM(count > 1), 0),
                       COALESCE(MAX(count), 0),
                       COALESCE(SUM(count * (count - 1) / 2), 0)
                FROM primary_classes
                WHERE n = ? AND u = ? AND modulus = ?
                """,
                (n, u, str(modulus)),
            ).fetchone()
            projected_pairs = int(aggregate[3])
            full_lifts, quotient_only_failures = nonnegative_partition(
                projected_pairs,
                full_fixed_pairs,
                label=f"fixed quotient row {(n, u)} modulus {modulus}",
            )
            zero = connection.execute(
                """
                SELECT COALESCE(SUM(count), 0), COUNT(*)
                FROM primary_zero_full_classes
                WHERE n = ? AND u = ? AND modulus = ?
                """,
                (n, u, str(modulus)),
            ).fetchone()
            primary_writer.writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "n": n,
                    "u": u,
                    "z": context.z,
                    "denominator": context.denominator,
                    "denominator_factorization": _json(context.factorization),
                    "prime": prime,
                    "exponent": exponent,
                    "modulus": modulus,
                    "scope": "quotient_only",
                    "augmented_profiles": augmented,
                    "projected_class_count": int(aggregate[0]),
                    "repeated_projected_classes": int(aggregate[1]),
                    "maximum_projected_fiber_size": int(aggregate[2]),
                    "projected_neutral_pairs": projected_pairs,
                    "full_lift_pairs": full_lifts,
                    "quotient_only_failure_pairs": quotient_only_failures,
                    "projected_zero_profiles_full_nonzero": int(zero[0]),
                    "distinct_nonzero_full_classes_in_projected_zero": int(zero[1]),
                    "projected_zero_nonzero_full_class_witnesses": _json(
                        _primary_witnesses(connection, n=n, u=u, modulus=modulus)
                    ),
                }
            )
            cap = connection.execute(
                """
                SELECT profiles_scanned, proper_depth_pairs_tested, collision_pairs,
                       profiles_with_collision, first_source_ordinal, first_bridge,
                       first_height, first_depth_i, first_depth_j, first_common_residue
                FROM projected_cap_stats
                WHERE n = ? AND u = ? AND modulus = ?
                """,
                (n, u, str(modulus)),
            ).fetchone()
            cap_values = cap if cap is not None else (0, 0, 0, 0, None, None, None, None, None, None)
            projected_collisions = int(cap_values[2])
            full_collisions, quotient_only_collisions = nonnegative_partition(
                projected_collisions,
                full_cap_collisions,
                label=f"cap quotient row {(n, u)} modulus {modulus}",
            )
            projected_writer.writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "n": n,
                    "u": u,
                    "z": context.z,
                    "denominator": context.denominator,
                    "prime": prime,
                    "exponent": exponent,
                    "modulus": modulus,
                    "scope": "quotient_only",
                    "profiles_scanned": int(cap_values[0]),
                    "proper_depth_pairs_tested": int(cap_values[1]),
                    "projected_collision_pairs": projected_collisions,
                    "full_collision_pairs": full_collisions,
                    "quotient_only_collision_pairs": quotient_only_collisions,
                    "profiles_with_projected_collision": int(cap_values[3]),
                    "first_source_ordinal": "" if cap_values[4] is None else int(cap_values[4]),
                    "first_bridge": "" if cap_values[5] is None else cap_values[5],
                    "first_height": "" if cap_values[6] is None else int(cap_values[6]),
                    "first_depth_i": "" if cap_values[7] is None else int(cap_values[7]),
                    "first_depth_j": "" if cap_values[8] is None else int(cap_values[8]),
                    "first_common_residue": "" if cap_values[9] is None else int(cap_values[9]),
                }
            )


def _new_metadata(
    *,
    input_path: Path,
    input_sha256: str,
    paths: OutputPaths,
    session_name: str,
    log_path: Path,
    command: str,
    expected_rows: Sequence[tuple[int, int]],
    expected_records: int,
) -> dict[str, object]:
    return {
        "schema_version": SCHEMA_VERSION,
        "status": "running / partial",
        "stage": "first_pass",
        "input_path": str(input_path),
        "expected_input_sha256": input_sha256,
        "input_sha256": input_sha256,
        "expected_rows": [list(row) for row in expected_rows],
        "expected_records": expected_records,
        "input_records_validated": 0,
        "second_pass_records_validated": 0,
        "zero_controls_added": 0,
        "augmented_profiles": 0,
        "fixed_class_count": 0,
        "repeated_fixed_classes": 0,
        "fixed_neutral_pairs": 0,
        "fixed_zero_class_population": 0,
        "maximum_fixed_fiber_size": 0,
        "maximum_fixed_fiber_witness": None,
        "proper_depth_pairs_tested": 0,
        "full_raw_cap_collisions": 0,
        "repeated_members_recovered": 0,
        "database_path": str(paths.database),
        "event_path": str(paths.events),
        "checkpoint_path": str(paths.checkpoint),
        "metadata_path": str(paths.metadata),
        "summary_path": str(paths.summary),
        "repeated_fiber_path": str(paths.repeated_fibers),
        "repeated_member_path": str(paths.repeated_members),
        "raw_collision_path": str(paths.raw_collisions),
        "primary_quotient_path": str(paths.primary_quotients),
        "projected_cap_path": str(paths.projected_cap),
        "failure_path": str(paths.failures),
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
        "started_unix": time.time(),
    }


def _check_headers(reader: csv.DictReader) -> None:
    if not REQUIRED_INPUT_FIELDS.issubset(reader.fieldnames or ()):
        missing = sorted(REQUIRED_INPUT_FIELDS - set(reader.fieldnames or ()))
        raise ValueError(f"input is missing required fields: {missing}")


def _failure_record(handle, state: ProbeState, error: BaseException) -> None:
    handle.write(
        _json(
            {
                "schema_version": SCHEMA_VERSION,
                "stage": state.metadata["stage"],
                "input_records_validated": state.metadata["input_records_validated"],
                "second_pass_records_validated": state.metadata["second_pass_records_validated"],
                "error_type": type(error).__name__,
                "error": str(error),
                "unix_time": time.time(),
            }
        )
        + "\n"
    )
    handle.flush()


def run_probe(  # noqa: C901
    *,
    input_path: Path,
    expected_sha256: str,
    output_prefix: Path,
    checkpoint_every: int,
    progress_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    expected_rows: Sequence[tuple[int, int]] = EXPECTED_ROWS,
    expected_records: int = EXPECTED_RECORDS,
) -> dict[str, object]:
    """Run the exact two-pass incidence and primary-quotient census."""
    if checkpoint_every < 1 or not 0 < progress_seconds <= 3:
        raise ValueError("checkpoint interval must be positive and progress seconds must be in (0, 3]")
    if expected_records < 0 or not expected_rows:
        raise ValueError("expected universe must be nonempty")
    actual_sha256 = _sha256(input_path)
    if actual_sha256 != expected_sha256:
        raise ValueError(f"input SHA-256 mismatch: expected {expected_sha256}, found {actual_sha256}")

    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    paths = _paths(output_prefix)
    for path in vars(paths).values():
        for candidate in (path, path.with_suffix(path.suffix + ".tmp")):
            if candidate.exists():
                raise FileExistsError(f"refusing to overwrite {candidate}")

    contexts = {row: _row_context(*row) for row in expected_rows}
    metadata = _new_metadata(
        input_path=input_path,
        input_sha256=actual_sha256,
        paths=paths,
        session_name=session_name,
        log_path=log_path,
        command=command,
        expected_rows=expected_rows,
        expected_records=expected_records,
    )
    state = ProbeState(metadata=metadata)

    connection = sqlite3.connect(paths.database)
    connection.execute("PRAGMA journal_mode=WAL")
    connection.execute("PRAGMA synchronous=FULL")
    _initialize_database(connection)

    with (
        paths.events.open("x", encoding="utf-8") as event_handle,
        paths.failures.open("x", encoding="utf-8") as failure_handle,
        paths.raw_collisions.open("x", newline="", encoding="utf-8") as raw_handle,
        paths.repeated_fibers.open("x", newline="", encoding="utf-8") as fiber_handle,
        paths.repeated_members.open("x", newline="", encoding="utf-8") as member_handle,
        paths.primary_quotients.open("x", newline="", encoding="utf-8") as primary_handle,
        paths.projected_cap.open("x", newline="", encoding="utf-8") as projected_handle,
    ):
        raw_writer = csv.DictWriter(raw_handle, fieldnames=RAW_COLLISION_FIELDS)
        fiber_writer = csv.DictWriter(fiber_handle, fieldnames=FIBER_FIELDS)
        member_writer = csv.DictWriter(member_handle, fieldnames=MEMBER_FIELDS)
        primary_writer = csv.DictWriter(primary_handle, fieldnames=PRIMARY_FIELDS)
        projected_writer = csv.DictWriter(projected_handle, fieldnames=PROJECTED_CAP_FIELDS)
        for writer in (raw_writer, fiber_writer, member_writer, primary_writer, projected_writer):
            writer.writeheader()
        output_handles = (
            raw_handle,
            fiber_handle,
            member_handle,
            primary_handle,
            projected_handle,
            failure_handle,
        )
        _checkpoint(
            connection=connection,
            state=state,
            paths=paths,
            event_handle=event_handle,
            output_handles=output_handles,
            event="started",
        )

        try:
            seen_rows: set[tuple[int, int]] = set()
            zero_profiles: dict[tuple[int, int], Profile] = {}
            last_progress = time.time()
            with _open_csv(input_path) as input_handle:
                reader = csv.DictReader(input_handle)
                _check_headers(reader)
                for scanned, raw in enumerate(reader, start=1):
                    row_key = int(raw["n"]), int(raw["u"])
                    if row_key not in contexts:
                        raise ValueError(f"unexpected row {row_key}")
                    context = contexts[row_key]
                    if row_key not in seen_rows:
                        control = zero_control(context)
                        zero_profiles[row_key] = control
                        control_class_size = _insert_profile(connection, control)
                        _update_fixed_counters(state, control, class_size=control_class_size)
                        seen_rows.add(row_key)
                        state.metadata["zero_controls_added"] = int(state.metadata["zero_controls_added"]) + 1
                        state.row_counts[row_key]["zero_controls"] += 1
                    profile = validate_profile(raw, expected_ordinal=scanned, context=context)
                    class_size = _insert_profile(connection, profile)
                    _update_fixed_counters(state, profile, class_size=class_size)
                    _record_cap_diagnostics(profile, state=state, raw_writer=raw_writer)
                    state.metadata["input_records_validated"] = scanned
                    state.row_counts[row_key]["positive_profiles"] += 1
                    now = time.time()
                    if scanned % checkpoint_every == 0 or now - last_progress >= progress_seconds:
                        _checkpoint(
                            connection=connection,
                            state=state,
                            paths=paths,
                            event_handle=event_handle,
                            output_handles=output_handles,
                            event="first_pass_checkpoint",
                        )
                        print(
                            f"[closure-first] records={scanned} rows={len(seen_rows)} "
                            f"full_cap_collisions={state.metadata['full_raw_cap_collisions']} "
                            f"elapsed={now - float(state.metadata['started_unix']):.1f}s",
                            flush=True,
                        )
                        last_progress = now
            if int(state.metadata["input_records_validated"]) != expected_records:
                raise ValueError(
                    "input record count mismatch: "
                    f"expected {expected_records}, found {state.metadata['input_records_validated']}"
                )
            if seen_rows != set(expected_rows):
                raise ValueError(f"input row set mismatch: expected {sorted(expected_rows)}, found {sorted(seen_rows)}")

            _flush_projected_stats(connection, state)
            connection.commit()
            exact_class_statistics = _class_statistics(connection)
            counter_statistics = {key: int(state.metadata[key]) for key in exact_class_statistics}
            if counter_statistics != exact_class_statistics:
                raise ArithmeticError("streaming fixed-class counters disagree with the exact database aggregate")
            state.metadata.update(exact_class_statistics)
            maximum = int(state.metadata["maximum_fixed_fiber_size"])
            witness_row = connection.execute(
                """
                SELECT n, u, residue, witness_member_key, witness_bridge
                FROM fixed_classes
                WHERE count = ?
                ORDER BY n, u, CAST(residue AS INTEGER)
                LIMIT 1
                """,
                (maximum,),
            ).fetchone()
            if witness_row is not None:
                state.metadata["maximum_fixed_fiber_witness"] = {
                    "n": int(witness_row[0]),
                    "u": int(witness_row[1]),
                    "fixed_residue": int(witness_row[2]),
                    "member_key": witness_row[3],
                    "bridge": json.loads(witness_row[4]),
                }
            repeated = _write_repeated_fibers(connection, fiber_writer, contexts)
            fiber_handle.flush()
            state.metadata["stage"] = "second_pass"
            _checkpoint(
                connection=connection,
                state=state,
                paths=paths,
                event_handle=event_handle,
                output_handles=output_handles,
                event="first_pass_complete",
            )
            print(
                f"[closure-first-complete] augmented={state.metadata['augmented_profiles']} "
                f"classes={state.metadata['fixed_class_count']} "
                f"repeated={state.metadata['repeated_fixed_classes']} "
                f"pairs={state.metadata['fixed_neutral_pairs']}",
                flush=True,
            )

            recovered: Counter[tuple[int, int, int]] = Counter()
            for row_key, control in sorted(zero_profiles.items()):
                key = row_key[0], row_key[1], control.fixed_residue
                if key in repeated:
                    count, contains_zero = repeated[key]
                    member_writer.writerow(_member_record(control, class_size=count, contains_zero=contains_zero))
                    recovered[key] += 1
                    state.metadata["repeated_members_recovered"] = int(state.metadata["repeated_members_recovered"]) + 1
            last_progress = time.time()
            with _open_csv(input_path) as input_handle:
                reader = csv.DictReader(input_handle)
                _check_headers(reader)
                for scanned, raw in enumerate(reader, start=1):
                    row_key = int(raw["n"]), int(raw["u"])
                    profile = validate_profile(
                        raw,
                        expected_ordinal=scanned,
                        context=contexts[row_key],
                    )
                    key = row_key[0], row_key[1], profile.fixed_residue
                    if key in repeated:
                        count, contains_zero = repeated[key]
                        member_writer.writerow(
                            _member_record(
                                profile,
                                class_size=count,
                                contains_zero=contains_zero,
                            )
                        )
                        recovered[key] += 1
                        state.metadata["repeated_members_recovered"] = (
                            int(state.metadata["repeated_members_recovered"]) + 1
                        )
                    state.metadata["second_pass_records_validated"] = scanned
                    now = time.time()
                    if scanned % checkpoint_every == 0 or now - last_progress >= progress_seconds:
                        _checkpoint(
                            connection=connection,
                            state=state,
                            paths=paths,
                            event_handle=event_handle,
                            output_handles=output_handles,
                            event="second_pass_checkpoint",
                        )
                        print(
                            f"[closure-second] records={scanned} "
                            f"members={state.metadata['repeated_members_recovered']} "
                            f"elapsed={now - float(state.metadata['started_unix']):.1f}s",
                            flush=True,
                        )
                        last_progress = now
            if int(state.metadata["second_pass_records_validated"]) != expected_records:
                raise ValueError("second-pass record count mismatch")
            mismatches = {
                key: (recovered[key], expected[0])
                for key, expected in repeated.items()
                if recovered[key] != expected[0]
            }
            if mismatches:
                raise ArithmeticError(f"repeated-fiber recovery mismatch: {mismatches}")

            state.metadata["stage"] = "primary_outputs"
            _write_primary_outputs(
                connection,
                primary_writer=primary_writer,
                projected_writer=projected_writer,
                contexts=contexts,
                row_counts=state.row_counts,
            )
            state.metadata["status"] = "complete"
            state.metadata["stage"] = "complete"
            _checkpoint(
                connection=connection,
                state=state,
                paths=paths,
                event_handle=event_handle,
                output_handles=output_handles,
                event="complete",
            )
            print(
                f"[closure-complete] records={state.metadata['input_records_validated']} "
                f"repeated_members={state.metadata['repeated_members_recovered']} "
                f"elapsed={state.metadata['elapsed_seconds']:.1f}s",
                flush=True,
            )
        except BaseException as error:
            state.metadata["status"] = "failed / partial"
            _failure_record(failure_handle, state, error)
            _checkpoint(
                connection=connection,
                state=state,
                paths=paths,
                event_handle=event_handle,
                output_handles=output_handles,
                event="failed",
            )
            connection.close()
            raise
    connection.close()
    return state.metadata


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=PINNED_INPUT)
    parser.add_argument("--expected-sha256", default=PINNED_SHA256)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=10_000)
    parser.add_argument("--progress-seconds", type=float, default=3.0)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    return parser


def main(argv: Iterable[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    command = " ".join(sys.argv)
    run_probe(
        input_path=args.input,
        expected_sha256=args.expected_sha256,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        progress_seconds=args.progress_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=command,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
