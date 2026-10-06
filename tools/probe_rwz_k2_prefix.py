#!/usr/bin/env python3
"""Probe the exact Barina-independent RWZ two-cap prefix congruence."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import signal
import sys
import time
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_rwz_k2_envelope import (
    feasible_first_generators,
    largest_integer_strictly_below,
    multiplier_bound_interval,
)
from tools.verify_rwz_bounds import ROW_U, ROW_Z

SCHEMA_VERSION = 1
MULTIPLIER_MAX = 556_387_125_038
DEFAULT_DEPTHS = (3, 4, 6, 7, 8, 12, 16, 20, 24)
PINNED_TOP_HASH = "d04dad6a949271a4ce8b2b9459fdb8f0d8602d9cc32e2191f1bc149a6a78dcf9"
PINNED_EDGE_HASH = "9075e6014b707846e8b4391eeba3549c4e9192ed850ad899710e35f6fc162672"

DEPTH_FIELDS = (
    "depth",
    "input_tuples",
    "survivor_tuples",
    "eliminated_tuples",
    "input_edge_modes",
    "survivor_edge_modes",
    "maximum_surviving_edge_3",
    "input_tuples_by_edge_3",
    "survivor_tuples_by_edge_3",
    "eliminated_tuples_by_edge_3",
    "automatic_tuples",
    "simple_witness_tuples",
    "searched_tuples",
    "schedule_searches",
    "bitset_searches",
    "target_checks",
    "maximum_residue_count",
    "elapsed_seconds",
)

TUPLE_FIELDS = (
    "edge_2",
    "edge_3",
    "first_phase",
    "prefix_depth",
    "first_generator",
    "status",
    "eliminating_depth",
    "terminal_depth",
    "matched_q",
    "match_mode",
    "second_phase",
    "second_generator",
    "path",
)

EDGE_FIELDS = (
    "depth",
    "edge_2",
    "edge_3",
    "input_tuple_count",
    "survivor_tuple_count",
    "status",
)


@dataclass(frozen=True, order=True)
class TopTuple:
    """One exact multiplier-feasible first-contact tuple."""

    edge_2: int
    edge_3: int
    first_phase: int
    prefix_depth: int
    first_generator: int

    @property
    def key(self) -> tuple[int, int, int, int, int]:
        return (
            self.edge_2,
            self.edge_3,
            self.first_phase,
            self.prefix_depth,
            self.first_generator,
        )

    @property
    def multiplier_quotient_max(self) -> int:
        divisor = 2 ** (self.edge_2 - 2) * 3**self.edge_3
        return MULTIPLIER_MAX // divisor


@dataclass(frozen=True)
class Schedule:
    """A late switch or one exact early second-generator contact."""

    second_phase: int | None
    second_generator: int | None

    @property
    def label(self) -> str:
        if self.second_phase is None:
            return "late"
        return f"t2={self.second_phase},a2={self.second_generator}"


@dataclass(frozen=True)
class Match:
    """One compatible residual multiplier and optional explicit path."""

    q: int
    mode: str
    schedule: Schedule
    path: tuple[int, ...] | None


@dataclass(frozen=True)
class OutputPaths:
    """Durable artifact paths for one prefix run."""

    depths: Path
    tuples: Path
    edges: Path
    witnesses: Path
    events: Path
    checkpoint: Path
    summary: Path

    def all_paths(self) -> tuple[Path, ...]:
        return (
            self.depths,
            self.tuples,
            self.edges,
            self.witnesses,
            self.events,
            self.checkpoint,
            self.summary,
        )


def output_paths(prefix: Path) -> OutputPaths:
    """Return standard output paths for ``prefix``."""
    return OutputPaths(
        depths=prefix.with_name(prefix.name + "-depths.csv"),
        tuples=prefix.with_name(prefix.name + "-tuples.csv"),
        edges=prefix.with_name(prefix.name + "-edges.csv"),
        witnesses=prefix.with_name(prefix.name + "-witnesses.jsonl"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def sha256_file(path: Path) -> str:
    """Return the SHA-256 digest of ``path``."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def generate_top_tuples() -> tuple[TopTuple, ...]:
    """Regenerate every exact RWZ-R6--RWZ-R7 top-contact tuple."""
    tuples: list[TopTuple] = []
    for edge_2 in range(2, 42):
        first_contacts = feasible_first_generators(edge_2)
        for edge_3 in range(25):
            divisor = 2 ** (edge_2 - 2) * 3**edge_3
            if MULTIPLIER_MAX // divisor < 1:
                continue
            for first_phase, generator_min, generator_max in first_contacts:
                for first_generator in range(generator_min, generator_max + 1):
                    tuples.append(
                        TopTuple(
                            edge_2=edge_2,
                            edge_3=edge_3,
                            first_phase=first_phase,
                            prefix_depth=edge_2 - first_phase,
                            first_generator=first_generator,
                        )
                    )
    return tuple(tuples)


def parse_top_tuples(path: Path) -> tuple[TopTuple, ...]:
    """Parse the streamed envelope tuple ledger."""
    with path.open(newline="", encoding="utf-8") as handle:
        return tuple(
            TopTuple(
                edge_2=int(row["edge_2"]),
                edge_3=int(row["edge_3"]),
                first_phase=int(row["first_phase"]),
                prefix_depth=int(row["prefix_depth"]),
                first_generator=int(row["first_generator"]),
            )
            for row in csv.DictReader(handle)
        )


def validate_edge_ledger(edge_path: Path, expected: tuple[TopTuple, ...]) -> None:
    """Check the aggregate edge ledger against reconstructed top tuples."""
    counts: dict[tuple[int, int], int] = {}
    for item in expected:
        edge = (item.edge_2, item.edge_3)
        counts[edge] = counts.get(edge, 0) + 1

    with edge_path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    if len(rows) != 1_000:
        raise ValueError("edge ledger must contain 1,000 rows")
    for row in rows:
        edge = (int(row["edge_2"]), int(row["edge_3"]))
        if int(row["top_tuple_count"]) != counts.get(edge, 0):
            raise ValueError(f"edge tuple count mismatch at {edge}")
        divisor = 2 ** (edge[0] - 2) * 3 ** edge[1]
        q_max = MULTIPLIER_MAX // divisor
        if int(row["odd_multiplier_count"]) != (q_max + 1) // 2:
            raise ValueError(f"edge multiplier count mismatch at {edge}")


def validate_inputs(top_path: Path, edge_path: Path) -> tuple[TopTuple, ...]:
    """Validate hashes, exact tuple reconstruction, and edge aggregation."""
    if sha256_file(top_path) != PINNED_TOP_HASH:
        raise ValueError("top-tuple input hash mismatch")
    if sha256_file(edge_path) != PINNED_EDGE_HASH:
        raise ValueError("edge input hash mismatch")

    directed_max = largest_integer_strictly_below(multiplier_bound_interval(2, 384))
    if directed_max != MULTIPLIER_MAX:
        raise ArithmeticError("directed multiplier ceiling mismatch")

    expected = generate_top_tuples()
    observed = parse_top_tuples(top_path)
    if observed != expected:
        raise ValueError("top-tuple input differs from exact reconstruction")
    validate_edge_ledger(edge_path, expected)

    edge_modes = {(item.edge_2, item.edge_3) for item in expected}
    phase_cells = {(item.edge_2, item.edge_3, item.first_phase, item.prefix_depth) for item in expected}
    if len(expected) != 18_206 or len(edge_modes) != 512 or len(phase_cells) != 2_767:
        raise ArithmeticError("exact input cardinality control failed")
    return expected


def upper_zero(phase: int, *, row_u: int = ROW_U, row_z: int = ROW_Z) -> int:
    """Return the ambient zero-prefix ceiling ``U_t``."""
    return phase * row_z // row_u


def schedules(item: TopTuple, depth: int) -> tuple[Schedule, ...]:
    """Enumerate the late branch and every contributing early cap switch."""
    result = [Schedule(None, None)]
    stop = item.first_phase + depth
    for second_phase in range(item.first_phase + 1, stop):
        generator_max = (ROW_Z * second_phase - 1) // ROW_U
        for second_generator in range(item.first_generator + 1, generator_max + 1):
            result.append(Schedule(second_phase, second_generator))
    return tuple(result)


def normalized_term(
    item: TopTuple,
    *,
    phase: int,
    prefix: int,
    cap: int,
    depth: int,
) -> int:
    """Return one term of the normalized residual congruence."""
    if prefix >= cap:
        return 0
    valuation = phase + prefix - item.edge_2
    if valuation < 0:
        raise ArithmeticError("negative residual valuation")
    if valuation >= depth:
        return 0
    modulus = 1 << depth
    inverse_three = pow(3, -1, modulus)
    phase_scale = pow(inverse_three, phase - item.first_phase, modulus)
    return ((1 << valuation) * ((1 << (cap - prefix)) - 1) * phase_scale) % modulus


def target_unit(item: TopTuple, depth: int) -> int:
    """Return the odd coefficient multiplying ``q`` on the target side."""
    modulus = 1 << depth
    return (-pow(3, item.edge_3 + item.first_phase + 1, modulus)) % modulus


def direct_target_residue(item: TopTuple, q: int, depth: int) -> int:
    """Return ``3^r q D`` in the direct residual coordinates."""
    modulus = 1 << depth
    return (-q * pow(3, item.edge_3 + ROW_U, modulus)) % modulus


def cap_at(item: TopTuple, schedule: Schedule, phase: int) -> int:
    """Return the active cap at ``phase``."""
    if schedule.second_phase is None or phase < schedule.second_phase:
        return item.first_generator
    if schedule.second_generator is None:
        raise ValueError("early schedule is missing its second generator")
    return schedule.second_generator


def path_residue(
    item: TopTuple,
    schedule: Schedule,
    path: tuple[int, ...],
    depth: int,
    *,
    row_u: int = ROW_U,
    row_z: int = ROW_Z,
) -> int:
    """Independently evaluate one explicit monotone prefix path."""
    if len(path) != depth:
        raise ValueError("path length must equal residual depth")
    if path[0] != item.prefix_depth:
        raise ValueError("path does not start at the exact top contact")
    previous = -1
    total = 0
    for offset, prefix in enumerate(path):
        phase = item.first_phase + offset
        if prefix < previous or prefix > upper_zero(phase, row_u=row_u, row_z=row_z):
            raise ValueError("path is not a legal monotone ambient prefix")
        if schedule.second_phase is not None:
            if schedule.second_generator is None:
                raise ValueError("early schedule is missing its second generator")
            if prefix >= schedule.second_generator:
                raise ValueError("early-switch path violates bottom occupation")
        total += normalized_term(
            item,
            phase=phase,
            prefix=prefix,
            cap=cap_at(item, schedule, phase),
            depth=depth,
        )
        previous = prefix
    return total % (1 << depth)


def compatible_q(item: TopTuple, residue: int, depth: int) -> int | None:
    """Return the canonical compatible positive odd ``q``, when allowed."""
    modulus = 1 << depth
    q = residue * pow(target_unit(item, depth), -1, modulus) % modulus
    if q == 0 or q % 2 == 0 or q > item.multiplier_quotient_max:
        return None
    return q


def canonical_paths(item: TopTuple, schedule: Schedule, depth: int) -> tuple[tuple[int, ...], ...]:
    """Return a small deterministic adversarial path family."""
    start = item.prefix_depth
    constant = tuple(start for _ in range(depth))
    maximum = [start]
    current = start
    for offset in range(1, depth):
        phase = item.first_phase + offset
        ceiling = upper_zero(phase)
        if schedule.second_phase is not None:
            if schedule.second_generator is None:
                raise ValueError("early schedule is missing its second generator")
            ceiling = min(ceiling, schedule.second_generator - 1)
        current = max(current, ceiling)
        maximum.append(current)
    paths = [constant, tuple(maximum)]

    for delay in range(1, depth):
        delayed = list(constant)
        current = start
        for offset in range(delay, depth):
            phase = item.first_phase + offset
            ceiling = upper_zero(phase)
            if schedule.second_phase is not None:
                if schedule.second_generator is None:
                    raise ValueError("early schedule is missing its second generator")
                ceiling = min(ceiling, schedule.second_generator - 1)
            current = max(current, ceiling)
            delayed[offset] = current
        paths.append(tuple(delayed))
    return tuple(dict.fromkeys(paths))


def rotate_bits(bits: int, shift: int, modulus: int, mask: int) -> int:
    """Rotate an ``N``-bit residue set by an additive residue."""
    shift %= modulus
    if shift == 0:
        return bits
    return ((bits << shift) & mask) | (bits >> (modulus - shift))


def reachable_residues(
    item: TopTuple,
    schedule: Schedule,
    depth: int,
    *,
    row_u: int = ROW_U,
    row_z: int = ROW_Z,
    progress: Callable[[str, int, int], None] | None = None,
) -> tuple[int, int]:
    """Return the exact residue bitset and peak reachable-state count."""
    modulus = 1 << depth
    mask = (1 << modulus) - 1
    start = item.prefix_depth
    initial = normalized_term(
        item,
        phase=item.first_phase,
        prefix=start,
        cap=item.first_generator,
        depth=depth,
    )
    states: dict[int, int] = {start: 1 << initial}
    peak = 1

    for offset in range(1, depth):
        phase = item.first_phase + offset
        ceiling = upper_zero(phase, row_u=row_u, row_z=row_z)
        if schedule.second_phase is not None:
            if schedule.second_generator is None:
                raise ValueError("early schedule is missing its second generator")
            ceiling = min(ceiling, schedule.second_generator - 1)
        cap = cap_at(item, schedule, phase)
        prefix_union = 0
        next_states: dict[int, int] = {}
        for prefix in range(start, ceiling + 1):
            prefix_union |= states.get(prefix, 0)
            if not prefix_union:
                continue
            shift = normalized_term(
                item,
                phase=phase,
                prefix=prefix,
                cap=cap,
                depth=depth,
            )
            next_states[prefix] = rotate_bits(prefix_union, shift, modulus, mask)
        states = next_states
        peak = max(peak, sum(bits.bit_count() for bits in states.values()))
        if progress is not None:
            progress("dp_layer", offset, depth - 1)

    combined = 0
    for bits in states.values():
        combined |= bits
    return combined, peak


def reconstruct_target_path(  # noqa: C901 - exact locked-bit recovery stays local
    item: TopTuple,
    schedule: Schedule,
    depth: int,
    q: int,
    *,
    row_u: int = ROW_U,
    row_z: int = ROW_Z,
    progress: Callable[[str, int, int], None] | None = None,
) -> tuple[int, ...] | None:
    """Recover one exact path by pruning on the locked low residue bits."""
    modulus = 1 << depth
    target = target_unit(item, depth) * q % modulus
    start = item.prefix_depth
    initial = normalized_term(
        item,
        phase=item.first_phase,
        prefix=start,
        cap=item.first_generator,
        depth=depth,
    )
    if (initial - target) % 2:
        return None
    states: dict[tuple[int, int], tuple[int, ...]] = {(start, initial): (start,)}

    for offset in range(1, depth):
        phase = item.first_phase + offset
        ceiling = upper_zero(phase, row_u=row_u, row_z=row_z)
        if schedule.second_phase is not None:
            if schedule.second_generator is None:
                raise ValueError("early schedule is missing its second generator")
            ceiling = min(ceiling, schedule.second_generator - 1)
        locked_mask = (1 << (offset + 1)) - 1
        next_states: dict[tuple[int, int], tuple[int, ...]] = {}
        state_total = len(states)
        for state_ordinal, ((previous, residue), path) in enumerate(states.items(), 1):
            for prefix in range(previous, ceiling + 1):
                updated = (
                    residue
                    + normalized_term(
                        item,
                        phase=phase,
                        prefix=prefix,
                        cap=cap_at(item, schedule, phase),
                        depth=depth,
                    )
                ) % modulus
                if (updated - target) & locked_mask:
                    continue
                next_states.setdefault((prefix, updated), (*path, prefix))
            if progress is not None and state_ordinal % 4_096 == 0:
                progress("witness_state", state_ordinal, state_total)
        states = next_states
        if progress is not None:
            progress("witness_layer", offset, depth - 1)
        if not states:
            return None

    return next(
        (path for (_prefix, residue), path in states.items() if residue == target),
        None,
    )


def first_target_match(
    item: TopTuple,
    bits: int,
    depth: int,
    *,
    progress: Callable[[str, int, int], None] | None = None,
) -> tuple[int | None, int]:
    """Find the first compatible target residue in an exact residue bitset."""
    modulus = 1 << depth
    data = bits.to_bytes((modulus + 7) // 8, "little")
    unit = target_unit(item, depth)
    checks = 0
    total_checks = (item.multiplier_quotient_max + 1) // 2
    for q in range(1, item.multiplier_quotient_max + 1, 2):
        target = unit * q % modulus
        checks += 1
        if data[target >> 3] & (1 << (target & 7)):
            return q, checks
        if progress is not None and checks % 65_536 == 0:
            progress("target_scan", checks, total_checks)
    return None, checks


def permitted_target_bits(
    item: TopTuple,
    depth: int,
    *,
    progress: Callable[[str, int, int], None] | None = None,
) -> tuple[int, int]:
    """Build the exact constrained target set once for a tuple and depth."""
    modulus = 1 << depth
    if item.multiplier_quotient_max >= modulus - 1:
        raise ValueError("automatic-open target sets do not need materialization")
    data = bytearray((modulus + 7) // 8)
    unit = target_unit(item, depth)
    total = (item.multiplier_quotient_max + 1) // 2
    for ordinal, q in enumerate(range(1, item.multiplier_quotient_max + 1, 2), 1):
        target = unit * q % modulus
        data[target >> 3] |= 1 << (target & 7)
        if progress is not None and ordinal % 65_536 == 0:
            progress("target_build", ordinal, total)
    return int.from_bytes(data, "little"), total


def evaluate_tuple(
    item: TopTuple,
    depth: int,
    *,
    progress: Callable[[str, int, int], None] | None = None,
) -> tuple[Match | None, dict[str, int]]:
    """Test every cap schedule for one tuple at one residual depth."""
    stats = {
        "automatic": 0,
        "simple": 0,
        "schedule_searches": 0,
        "bitset_searches": 0,
        "target_checks": 0,
        "maximum_residue_count": 0,
    }
    modulus = 1 << depth
    if item.multiplier_quotient_max >= modulus - 1:
        schedule = Schedule(None, None)
        path = canonical_paths(item, schedule, depth)[0]
        residue = path_residue(item, schedule, path, depth)
        q = compatible_q(item, residue, depth)
        if q is None:
            raise ArithmeticError("automatic odd-residue control failed")
        stats["automatic"] = 1
        return Match(q, "automatic", schedule, path), stats

    all_schedules = schedules(item, depth)
    target_bits: int | None = None
    for schedule_ordinal, schedule in enumerate(all_schedules, 1):
        stats["schedule_searches"] += 1
        for path in canonical_paths(item, schedule, depth):
            residue = path_residue(item, schedule, path, depth)
            q = compatible_q(item, residue, depth)
            if q is not None:
                stats["simple"] = 1
                return Match(q, "simple", schedule, path), stats

        bits, peak = reachable_residues(item, schedule, depth, progress=progress)
        stats["bitset_searches"] += 1
        stats["maximum_residue_count"] = max(stats["maximum_residue_count"], bits.bit_count(), peak)
        if target_bits is None:
            target_bits, checks = permitted_target_bits(item, depth, progress=progress)
            stats["target_checks"] += checks
        intersection = bits & target_bits
        if intersection:
            target = (intersection & -intersection).bit_length() - 1
            q = target * pow(target_unit(item, depth), -1, modulus) % modulus
            if q == 0 or q % 2 == 0 or q > item.multiplier_quotient_max:
                raise ArithmeticError("target-bitset multiplier reconstruction failed")
            return Match(q, "bitset", schedule, None), stats
        if progress is not None:
            progress("schedule", schedule_ordinal, len(all_schedules))
    return None, stats


def certify_boundary_controls() -> dict[str, object]:
    """Certify the Barina-free ``r=24`` kill and ``r=23`` obstruction."""
    extreme = TopTuple(2, 24, 2, 0, 1)
    extreme_residues = 0
    extreme_schedules = schedules(extreme, 3)
    for schedule_item in extreme_schedules:
        bits, _ = reachable_residues(extreme, schedule_item, 3)
        extreme_residues |= bits
    extreme_match, _ = evaluate_tuple(extreme, 3)
    if extreme_match is not None:
        raise ArithmeticError("r=24 must be empty at residual depth 3")
    residue_values = [value for value in range(8) if extreme_residues & (1 << value)]
    extreme_target = target_unit(extreme, 3)
    direct_scale = pow(3, ROW_U - 1 - extreme.first_phase, 8)
    direct_residue_values = sorted({value * direct_scale % 8 for value in residue_values})
    direct_target = direct_target_residue(extreme, 1, 3)
    if residue_values != [1, 3, 7] or extreme_target != 5 or direct_residue_values != [1, 3, 5] or direct_target != 7:
        raise ArithmeticError("r=24 residue certificate mismatch")

    reopened = TopTuple(4, 23, 4, 0, 1)
    schedule = Schedule(6, 3)
    path = (0, 0, 1, 2, 2, 2)
    normalized = path_residue(reopened, schedule, path, 6)
    direct, scaled = direct_collision_residue(reopened, schedule, path, 6)
    q = compatible_q(reopened, normalized, 6)
    direct_target = direct_target_residue(reopened, 1, 6)
    raw_mass = direct * 2 ** (reopened.edge_2 - 2) % 256
    if normalized != 15 or direct != 53 or scaled != direct or direct_target != direct or raw_mass != 212 or q != 1:
        raise ArithmeticError("r=23 reopening control failed")
    return {
        "r24_residual_depth": 3,
        "r24_status": "eliminated",
        "r24_multiplier": 3**24,
        "r24_q_max": extreme.multiplier_quotient_max,
        "r24_schedule_count": len(extreme_schedules),
        "r24_normalized_residues": residue_values,
        "r24_normalized_target": extreme_target,
        "r24_direct_residues": direct_residue_values,
        "r24_direct_target": direct_target_residue(extreme, 1, 3),
        "r23_residual_depth": 6,
        "r23_normalized_residue": normalized,
        "r23_direct_residue": direct,
        "r23_raw_mass_residue": raw_mass,
        "r23_q": q,
        "r23_path": path,
    }


def direct_collision_residue(
    item: TopTuple,
    schedule: Schedule,
    path: tuple[int, ...],
    depth: int,
) -> tuple[int, int]:
    """Cross-check normalized and direct ``D`` forms of the congruence."""
    modulus = 1 << depth
    direct = 0
    for offset, prefix in enumerate(path):
        phase = item.first_phase + offset
        cap = cap_at(item, schedule, phase)
        if prefix >= cap:
            continue
        valuation = phase + prefix - item.edge_2
        if valuation >= depth:
            continue
        direct += (1 << valuation) * ((1 << (cap - prefix)) - 1) * pow(3, ROW_U - 1 - phase, modulus)
    direct %= modulus
    scale = pow(3, ROW_U - 1 - item.first_phase, modulus)
    normalized = path_residue(item, schedule, path, depth)
    return direct, normalized * scale % modulus


def _durable_flush(handle: TextIO) -> None:
    handle.flush()
    os.fsync(handle.fileno())


def _write_json_atomic(path: Path, value: object) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("w", encoding="utf-8") as handle:
        json.dump(value, handle, indent=2, sort_keys=True)
        handle.write("\n")
        _durable_flush(handle)
    temporary.replace(path)


def _open_csv(path: Path, fields: tuple[str, ...]) -> tuple[TextIO, csv.DictWriter]:
    handle = path.open("x", newline="", encoding="utf-8")
    writer = csv.DictWriter(handle, fieldnames=fields)
    writer.writeheader()
    _durable_flush(handle)
    return handle, writer


def _write_event(handle: TextIO, event: str, **payload: object) -> None:
    record = {"event": event, "time_unix": time.time(), **payload}
    handle.write(json.dumps(record, sort_keys=True) + "\n")
    _durable_flush(handle)


def _append_event(handle: TextIO, event: str, **payload: object) -> None:
    """Append an event for durability at the next declared chunk boundary."""
    record = {"event": event, "time_unix": time.time(), **payload}
    handle.write(json.dumps(record, sort_keys=True) + "\n")


def _summary_text(metadata: dict[str, object], paths: OutputPaths) -> str:
    return f"""# RWZ K2 Prefix Congruence 01 Operational Manifest

Status: {metadata["status"]}

## Exact Domain

- row: `(n,u,z)=(217976794617,137528045312,80448749305)`
- schema: `{metadata["schema_version"]}`
- tool SHA-256: `{metadata["tool_sha256"]}`
- residual depths: `{metadata["depths"]}`
- top tuples: `{metadata["input_tuple_count"]}`
- edge modes: `{metadata["input_edge_mode_count"]}`
- verified-basin or state-size imports: none

## Current Counters

- completed depths: `{metadata.get("completed_depths", [])}`
- active tuples: `{metadata.get("active_tuple_count", metadata["input_tuple_count"])}`
- eliminated tuples: `{metadata.get("eliminated_tuple_count", 0)}`
- maximum surviving edge_3: `{metadata.get("maximum_surviving_edge_3", "pending")}`
- automatic accepts: `{metadata.get("automatic_tuples", 0)}`
- simple-path accepts: `{metadata.get("simple_witness_tuples", 0)}`
- exhaustive tuple searches: `{metadata.get("searched_tuples", 0)}`
- cap schedules searched: `{metadata.get("schedule_searches", 0)}`
- bitset searches: `{metadata.get("bitset_searches", 0)}`

## Artifacts

- depths: `{paths.depths}`
- tuples: `{paths.tuples}`
- edges: `{paths.edges}`
- witnesses: `{paths.witnesses}`
- events: `{paths.events}`
- checkpoint: `{paths.checkpoint}`
- log: `{metadata["log_path"]}`

## Reproduction

- session: `{metadata["session_name"]}`
- command: `{metadata["command"]}`

## Scope Boundary

Eliminations concern only the exact preregistered two-cap prefix relaxation.
A survivor is not a neutral filter, full-D zero, legal cycle, or Collatz
cycle. No conclusion uses verification through 2^75.
"""


def _write_summary(path: Path, text: str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("w", encoding="utf-8") as handle:
        handle.write(text)
        _durable_flush(handle)
    temporary.replace(path)


def _tuple_row(item: TopTuple, status: str, depth: int, match: Match | None) -> dict[str, object]:
    second_phase: int | str = ""
    if match is not None:
        second_phase = match.schedule.second_phase or "late"
    return {
        "edge_2": item.edge_2,
        "edge_3": item.edge_3,
        "first_phase": item.first_phase,
        "prefix_depth": item.prefix_depth,
        "first_generator": item.first_generator,
        "status": status,
        "eliminating_depth": depth if status == "eliminated" else "",
        "terminal_depth": depth if status == "survived" else "",
        "matched_q": match.q if match else "",
        "match_mode": match.mode if match else "",
        "second_phase": second_phase,
        "second_generator": match.schedule.second_generator if match and match.schedule.second_generator else "",
        "path": json.dumps(match.path) if match and match.path is not None else "",
    }


class ProbeInterrupted(RuntimeError):
    """Raised after a deferred signal reaches a durable boundary."""


def run_probe(  # noqa: C901 - streaming orchestration keeps durability together
    *,
    top_path: Path,
    edge_path: Path,
    output_prefix: Path,
    depths: tuple[int, ...],
    heartbeat_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    """Run the adaptive exact prefix ladder."""
    if not depths or any(depth < 1 for depth in depths) or tuple(sorted(set(depths))) != depths:
        raise ValueError("depths must be positive, unique, and increasing")
    paths = output_paths(output_prefix)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    claimed = tuple(
        candidate for path in paths.all_paths() for candidate in (path, path.with_suffix(path.suffix + ".tmp"))
    )
    existing = [path for path in claimed if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite existing output: {existing[0]}")

    tuples = validate_inputs(top_path, edge_path)
    active = set(range(len(tuples)))
    matches: dict[int, Match] = {}
    edge_modes = {(item.edge_2, item.edge_3) for item in tuples}
    metadata: dict[str, object] = {
        "status": "running",
        "schema_version": SCHEMA_VERSION,
        "tool_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "top_input_sha256": PINNED_TOP_HASH,
        "edge_input_sha256": PINNED_EDGE_HASH,
        "depths": list(depths),
        "input_tuple_count": len(tuples),
        "input_edge_mode_count": len(edge_modes),
        "active_tuple_count": len(active),
        "eliminated_tuple_count": 0,
        "completed_depths": [],
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
        "automatic_tuples": 0,
        "simple_witness_tuples": 0,
        "searched_tuples": 0,
        "schedule_searches": 0,
        "bitset_searches": 0,
        "target_checks": 0,
        "maximum_residue_count": 0,
    }
    _write_json_atomic(paths.checkpoint, metadata)
    _write_summary(paths.summary, _summary_text(metadata, paths))

    depths_handle, depths_writer = _open_csv(paths.depths, DEPTH_FIELDS)
    tuples_handle, tuples_writer = _open_csv(paths.tuples, TUPLE_FIELDS)
    edges_handle, edges_writer = _open_csv(paths.edges, EDGE_FIELDS)
    witnesses_handle = paths.witnesses.open("x", encoding="utf-8")
    events_handle = paths.events.open("x", encoding="utf-8")
    _durable_flush(witnesses_handle)
    _durable_flush(events_handle)

    stop_signal: str | None = None

    def request_stop(signum: int, _frame: object) -> None:
        nonlocal stop_signal
        if stop_signal is None:
            stop_signal = signal.Signals(signum).name

    previous_handlers = {signum: signal.getsignal(signum) for signum in (signal.SIGHUP, signal.SIGINT, signal.SIGTERM)}
    for signum in previous_handlers:
        signal.signal(signum, request_stop)

    last_output = time.monotonic()
    try:
        _write_event(events_handle, "start", depths=depths, tuples=len(tuples))
        controls = certify_boundary_controls()
        metadata["boundary_controls"] = controls
        witnesses_handle.write(
            json.dumps(
                {
                    "kind": "elimination_control",
                    "edge_2": 2,
                    "edge_3": 24,
                    "first_phase": 2,
                    "prefix_depth": 0,
                    "first_generator": 1,
                    "depth": controls["r24_residual_depth"],
                    "multiplier": controls["r24_multiplier"],
                    "q_max": controls["r24_q_max"],
                    "schedule_count": controls["r24_schedule_count"],
                    "normalized_residues": controls["r24_normalized_residues"],
                    "normalized_target": controls["r24_normalized_target"],
                    "direct_residues": controls["r24_direct_residues"],
                    "direct_target": controls["r24_direct_target"],
                    "status": controls["r24_status"],
                },
                sort_keys=True,
            )
            + "\n"
        )
        witnesses_handle.write(
            json.dumps(
                {
                    "kind": "survivor_control",
                    "edge_2": 4,
                    "edge_3": 23,
                    "first_phase": 4,
                    "prefix_depth": 0,
                    "first_generator": 1,
                    "second_phase": 6,
                    "second_generator": 3,
                    "depth": controls["r23_residual_depth"],
                    "q": controls["r23_q"],
                    "path": controls["r23_path"],
                    "normalized_residue": controls["r23_normalized_residue"],
                    "direct_residue": controls["r23_direct_residue"],
                    "raw_mass_residue": controls["r23_raw_mass_residue"],
                    "status": "survived",
                },
                sort_keys=True,
            )
            + "\n"
        )
        _durable_flush(witnesses_handle)
        _write_json_atomic(paths.checkpoint, metadata)
        _write_summary(paths.summary, _summary_text(metadata, paths))
        _write_event(events_handle, "boundary_controls", **controls)
        print(f"[start] RWZ K2 prefix tuples={len(tuples)}", file=out, flush=True)

        for depth in depths:
            started = time.monotonic()
            input_active = set(active)
            input_edges = {(tuples[index].edge_2, tuples[index].edge_3) for index in active}
            depth_stats = {
                "automatic": 0,
                "simple": 0,
                "searched": 0,
                "schedule_searches": 0,
                "bitset_searches": 0,
                "target_checks": 0,
                "maximum_residue_count": 0,
            }
            print(f"[depth-start] Q={depth} tuples={len(active)}", file=out, flush=True)
            last_output = time.monotonic()

            for ordinal, index in enumerate(sorted(input_active), 1):
                item = tuples[index]

                def report_inner(stage: str, current: int, total: int) -> None:
                    nonlocal last_output
                    now = time.monotonic()
                    if now - last_output < heartbeat_seconds and stop_signal is None:
                        return
                    metadata.update(
                        {
                            "active_depth": depth,
                            "active_tuple_ordinal": ordinal,
                            "active_tuple_key": item.key,
                            "inner_stage": stage,
                            "inner_current": current,
                            "inner_total": total,
                            "active_depth_stats": depth_stats,
                        }
                    )
                    _durable_flush(events_handle)
                    _write_json_atomic(paths.checkpoint, metadata)
                    _write_summary(paths.summary, _summary_text(metadata, paths))
                    _write_event(
                        events_handle,
                        "inner_progress",
                        depth=depth,
                        tuple_ordinal=ordinal,
                        tuple_key=item.key,
                        stage=stage,
                        current=current,
                        total=total,
                    )
                    print(
                        f"[heartbeat] Q={depth} tuple={ordinal}/{len(input_active)} "
                        f"stage={stage} progress={current}/{total} active={len(active)}",
                        file=out,
                        flush=True,
                    )
                    last_output = now
                    if stop_signal is not None:
                        raise ProbeInterrupted(f"received {stop_signal}")

                match, stats = evaluate_tuple(item, depth, progress=report_inner)
                if stats["automatic"]:
                    depth_stats["automatic"] += 1
                if stats["simple"]:
                    depth_stats["simple"] += 1
                if stats["bitset_searches"]:
                    depth_stats["searched"] += 1
                for key in ("schedule_searches", "bitset_searches", "target_checks"):
                    depth_stats[key] += stats[key]
                depth_stats["maximum_residue_count"] = max(
                    depth_stats["maximum_residue_count"], stats["maximum_residue_count"]
                )

                if match is None:
                    active.remove(index)
                    tuples_writer.writerow(_tuple_row(item, "eliminated", depth, None))
                    _durable_flush(tuples_handle)
                    _append_event(events_handle, "elimination", depth=depth, **dict(zip(TUPLE_FIELDS[:5], item.key)))
                else:
                    matches[index] = match
                    _append_event(
                        events_handle,
                        "accept",
                        depth=depth,
                        edge_2=item.edge_2,
                        edge_3=item.edge_3,
                        first_phase=item.first_phase,
                        prefix_depth=item.prefix_depth,
                        first_generator=item.first_generator,
                        q=match.q,
                        mode=match.mode,
                        second_phase=match.schedule.second_phase,
                        second_generator=match.schedule.second_generator,
                        path=match.path,
                    )

                metadata.update(
                    {
                        "active_depth": depth,
                        "active_tuple_ordinal": ordinal,
                        "active_tuple_count": len(active),
                        "eliminated_tuple_count": len(tuples) - len(active),
                        "active_depth_stats": depth_stats,
                    }
                )
                durable_boundary = ordinal % 25 == 0 or match is None
                if durable_boundary:
                    _durable_flush(events_handle)
                    _write_json_atomic(paths.checkpoint, metadata)
                    _write_summary(paths.summary, _summary_text(metadata, paths))

                now = time.monotonic()
                if now - last_output >= heartbeat_seconds:
                    print(
                        f"[heartbeat] Q={depth} tuple={ordinal}/{len(input_active)} active={len(active)}",
                        file=out,
                        flush=True,
                    )
                    last_output = now
                if stop_signal is not None and durable_boundary:
                    raise ProbeInterrupted(f"received {stop_signal}")

            _durable_flush(events_handle)

            input_edge_counts = Counter((tuples[index].edge_2, tuples[index].edge_3) for index in input_active)
            survivor_edge_counts = Counter((tuples[index].edge_2, tuples[index].edge_3) for index in active)
            survivor_edges = set(survivor_edge_counts)
            for edge_2, edge_3 in sorted(input_edges):
                input_count = input_edge_counts[edge_2, edge_3]
                survivor_count = survivor_edge_counts[edge_2, edge_3]
                edges_writer.writerow(
                    {
                        "depth": depth,
                        "edge_2": edge_2,
                        "edge_3": edge_3,
                        "input_tuple_count": input_count,
                        "survivor_tuple_count": survivor_count,
                        "status": "survived" if survivor_count else "eliminated",
                    }
                )
            _durable_flush(edges_handle)

            elapsed = time.monotonic() - started
            input_by_r = Counter(tuples[index].edge_3 for index in input_active)
            survivor_by_r = Counter(tuples[index].edge_3 for index in active)
            eliminated_by_r = {edge_3: input_by_r[edge_3] - survivor_by_r[edge_3] for edge_3 in sorted(input_by_r)}
            depths_writer.writerow(
                {
                    "depth": depth,
                    "input_tuples": len(input_active),
                    "survivor_tuples": len(active),
                    "eliminated_tuples": len(input_active) - len(active),
                    "input_edge_modes": len(input_edges),
                    "survivor_edge_modes": len(survivor_edges),
                    "maximum_surviving_edge_3": max((edge[1] for edge in survivor_edges), default=""),
                    "input_tuples_by_edge_3": json.dumps(dict(sorted(input_by_r.items()))),
                    "survivor_tuples_by_edge_3": json.dumps(dict(sorted(survivor_by_r.items()))),
                    "eliminated_tuples_by_edge_3": json.dumps(eliminated_by_r),
                    "automatic_tuples": depth_stats["automatic"],
                    "simple_witness_tuples": depth_stats["simple"],
                    "searched_tuples": depth_stats["searched"],
                    "schedule_searches": depth_stats["schedule_searches"],
                    "bitset_searches": depth_stats["bitset_searches"],
                    "target_checks": depth_stats["target_checks"],
                    "maximum_residue_count": depth_stats["maximum_residue_count"],
                    "elapsed_seconds": f"{elapsed:.6f}",
                }
            )
            _durable_flush(depths_handle)

            metadata["completed_depths"] = [*metadata["completed_depths"], depth]
            metadata["maximum_surviving_edge_3"] = max((tuples[index].edge_3 for index in active), default=None)
            metadata["automatic_tuples"] = int(metadata["automatic_tuples"]) + depth_stats["automatic"]
            metadata["simple_witness_tuples"] = int(metadata["simple_witness_tuples"]) + depth_stats["simple"]
            metadata["searched_tuples"] = int(metadata["searched_tuples"]) + depth_stats["searched"]
            for key in ("schedule_searches", "bitset_searches", "target_checks"):
                metadata[key] = int(metadata[key]) + depth_stats[key]
            metadata["maximum_residue_count"] = max(
                int(metadata["maximum_residue_count"]), depth_stats["maximum_residue_count"]
            )
            _write_json_atomic(paths.checkpoint, metadata)
            _write_summary(paths.summary, _summary_text(metadata, paths))
            _write_event(events_handle, "depth_complete", depth=depth, survivors=len(active))
            print(
                f"[depth-complete] Q={depth} survivors={len(active)} "
                f"edges={len(survivor_edges)} max_r={metadata['maximum_surviving_edge_3']}",
                file=out,
                flush=True,
            )
            last_output = time.monotonic()
            if not active:
                break

        terminal_depth = int(metadata["completed_depths"][-1])
        for index in sorted(active):
            item = tuples[index]
            match = matches[index]
            tuples_writer.writerow(_tuple_row(item, "survived", terminal_depth, match))
        _durable_flush(tuples_handle)

        survivor_edges = {(tuples[index].edge_2, tuples[index].edge_3) for index in active}
        witness_edges: set[tuple[int, int]] = set()

        def report_witness(stage: str, current: int, total: int) -> None:
            nonlocal last_output
            now = time.monotonic()
            if now - last_output < heartbeat_seconds and stop_signal is None:
                return
            metadata.update(
                {
                    "phase": "witness_reconstruction",
                    "inner_stage": stage,
                    "inner_current": current,
                    "inner_total": total,
                    "terminal_witness_edge_count": len(witness_edges),
                }
            )
            _write_json_atomic(paths.checkpoint, metadata)
            _write_summary(paths.summary, _summary_text(metadata, paths))
            _write_event(
                events_handle,
                "witness_progress",
                stage=stage,
                current=current,
                total=total,
                completed_edges=len(witness_edges),
            )
            print(
                f"[heartbeat] phase=witness stage={stage} progress={current}/{total} "
                f"edges={len(witness_edges)}/{len(survivor_edges)}",
                file=out,
                flush=True,
            )
            last_output = now
            if stop_signal is not None:
                raise ProbeInterrupted(f"received {stop_signal}")

        ordered_active = sorted(
            active,
            key=lambda value: (matches[value].path is None, tuples[value].key),
        )
        for index in ordered_active:
            item = tuples[index]
            edge = (item.edge_2, item.edge_3)
            match = matches[index]
            if edge in witness_edges:
                continue
            path = match.path
            if path is None:
                path = reconstruct_target_path(
                    item,
                    match.schedule,
                    terminal_depth,
                    match.q,
                    progress=report_witness,
                )
            if path is None:
                raise ArithmeticError("failed to reconstruct an exact bitset witness")
            residue = path_residue(item, match.schedule, path, terminal_depth)
            direct, scaled = direct_collision_residue(item, match.schedule, path, terminal_depth)
            if (
                direct != scaled
                or direct != direct_target_residue(item, match.q, terminal_depth)
                or compatible_q(item, residue, terminal_depth) != match.q
            ):
                raise ArithmeticError("terminal witness reconstruction failed")
            witnesses_handle.write(
                json.dumps(
                    {
                        "edge_2": item.edge_2,
                        "edge_3": item.edge_3,
                        "first_phase": item.first_phase,
                        "prefix_depth": item.prefix_depth,
                        "first_generator": item.first_generator,
                        "depth": terminal_depth,
                        "q": match.q,
                        "mode": match.mode,
                        "second_phase": match.schedule.second_phase,
                        "second_generator": match.schedule.second_generator,
                        "path": path,
                        "normalized_residue": residue,
                        "direct_residue": direct,
                    },
                    sort_keys=True,
                )
                + "\n"
            )
            witness_edges.add(edge)
            _durable_flush(witnesses_handle)
            metadata["terminal_witness_edge_count"] = len(witness_edges)
            _write_json_atomic(paths.checkpoint, metadata)
        _durable_flush(witnesses_handle)
        if witness_edges != survivor_edges:
            missing = sorted(survivor_edges - witness_edges)
            raise ArithmeticError(f"missing terminal edge witnesses: {missing[:3]}")

        metadata.update(
            {
                "status": "complete",
                "phase": "complete",
                "active_tuple_count": len(active),
                "eliminated_tuple_count": len(tuples) - len(active),
                "terminal_witness_edge_count": len(witness_edges),
                "terminal_survivor_edge_count": len(survivor_edges),
            }
        )
        _write_json_atomic(paths.checkpoint, metadata)
        _write_summary(paths.summary, _summary_text(metadata, paths))
        _write_event(events_handle, "complete", survivors=len(active), **metadata)
        print(
            f"[complete] survivors={len(active)} eliminated={len(tuples) - len(active)} "
            f"max_r={metadata['maximum_surviving_edge_3']}",
            file=out,
            flush=True,
        )
        return metadata
    except Exception as error:
        status = "stopped" if isinstance(error, ProbeInterrupted) else "failed"
        metadata.update({"status": status, "error": repr(error)})
        _write_json_atomic(paths.checkpoint, metadata)
        _write_summary(paths.summary, _summary_text(metadata, paths))
        _write_event(events_handle, status, error=repr(error))
        print(f"[{status}] {error!r}", file=out, flush=True)
        raise
    finally:
        for signum, handler in previous_handlers.items():
            signal.signal(signum, handler)
        depths_handle.close()
        tuples_handle.close()
        edges_handle.close()
        witnesses_handle.close()
        events_handle.close()


def parse_depths(raw: str) -> tuple[int, ...]:
    """Parse a comma-separated residual-depth ladder."""
    return tuple(int(value.strip()) for value in raw.split(",") if value.strip())


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--top-tuples",
        type=Path,
        default=Path("working_data/root-word-zero-exclusion/RWZ-k2-env-01-top-tuples.csv"),
    )
    parser.add_argument(
        "--edges",
        type=Path,
        default=Path("working_data/root-word-zero-exclusion/RWZ-k2-env-01-edges.csv"),
    )
    parser.add_argument("--output-prefix", required=True, type=Path)
    parser.add_argument("--depths", type=parse_depths, default=DEFAULT_DEPTHS)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", required=True, type=Path)
    parser.add_argument("--command", required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    run_probe(
        top_path=args.top_tuples,
        edge_path=args.edges,
        output_prefix=args.output_prefix,
        depths=args.depths,
        heartbeat_seconds=args.heartbeat_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=args.command,
    )


if __name__ == "__main__":
    main()
