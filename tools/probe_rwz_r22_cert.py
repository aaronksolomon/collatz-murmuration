#!/usr/bin/env python3
"""Certify the remaining exact RWZ two-cap ``edge_3=22`` obligations."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import signal
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_rwz_k2_envelope import (
    largest_integer_strictly_below,
    multiplier_bound_interval,
)
from tools.verify_rwz_bounds import ROW_N, ROW_U, ROW_Z

SCHEMA_VERSION = 1
EDGE_3 = 22
MULTIPLIER_MAX = 556_387_125_038

CellKey = tuple[int, int, int, int]
CaseKey = tuple[int, int, int, int, int]
Progress = Callable[[str, int, int], None]


@dataclass(frozen=True, order=True)
class Cell:
    """One exact top-contact cell at fixed ternary edge."""

    edge_2: int
    first_phase: int
    prefix_depth: int
    first_generator: int
    multipliers: tuple[int, ...]

    @property
    def key(self) -> CellKey:
        return (
            self.edge_2,
            self.first_phase,
            self.prefix_depth,
            self.first_generator,
        )


@dataclass(frozen=True, order=True)
class Obligation:
    """One cell-level reachable set and its multiplier targets."""

    cell_key: CellKey
    multipliers: tuple[int, ...]
    depth: int


@dataclass(frozen=True, order=True)
class Schedule:
    """The late branch or one exact early second-cap schedule."""

    second_phase: int | None
    second_generator: int | None

    @property
    def label(self) -> str:
        if self.second_phase is None:
            return "late"
        return f"t2={self.second_phase},a2={self.second_generator}"


@dataclass(frozen=True)
class ForwardOutcome:
    """Forward reachable residues, split by exact join geometry."""

    residues: int
    geometry_residues: dict[str, int]
    peak_state_count: int


@dataclass(frozen=True)
class OutputPaths:
    """Durable artifacts for one certificate run."""

    partition: Path
    cells: Path
    targets: Path
    schedules: Path
    witnesses: Path
    events: Path
    checkpoint: Path
    summary: Path

    def all_paths(self) -> tuple[Path, ...]:
        return (
            self.partition,
            self.cells,
            self.targets,
            self.schedules,
            self.witnesses,
            self.events,
            self.checkpoint,
            self.summary,
        )


EXPECTED_CELL_MULTIPLIERS: dict[CellKey, tuple[int, ...]] = {
    (2, 2, 0, 1): (1, 3, 5, 7, 9, 11, 13, 15, 17),
    (3, 3, 0, 1): (1, 3, 5, 7),
    (4, 4, 0, 1): (1, 3),
    (4, 4, 0, 2): (1, 3),
    (5, 4, 1, 2): (1,),
    (5, 5, 0, 1): (1,),
    (5, 5, 0, 2): (1,),
    (6, 5, 1, 2): (1,),
    (6, 6, 0, 1): (1,),
    (6, 6, 0, 2): (1,),
    (6, 6, 0, 3): (1,),
}

FINITE_OBLIGATIONS = (
    Obligation((4, 4, 0, 1), (1,), 12),
    Obligation((4, 4, 0, 2), (1, 3), 12),
    Obligation((5, 5, 0, 1), (1,), 12),
    Obligation((5, 5, 0, 2), (1,), 12),
    Obligation((2, 2, 0, 1), (3, 5, 7, 9, 11), 16),
    Obligation((3, 3, 0, 1), (1, 3, 5), 20),
)

FULL_ENVELOPE_CELLS = {
    (6, 5, 1, 2),
    (6, 6, 0, 1),
    (6, 6, 0, 2),
    (6, 6, 0, 3),
}
ENVELOPE_SUBCASES = {
    (4, 4, 0, 1, 3),
    (2, 2, 0, 1, 13),
    (2, 2, 0, 1, 15),
    (2, 2, 0, 1, 17),
    (3, 3, 0, 1, 7),
}
LOWER_PIN_CASES = {(2, 2, 0, 1, 1)}
MOD8_CASES = {(5, 4, 1, 2, 1)}

ENVELOPE_BASE_CASES: tuple[CaseKey, ...] = (
    (6, 5, 1, 2, 1),
    (6, 6, 0, 1, 1),
    (6, 6, 0, 2, 1),
    (6, 6, 0, 3, 1),
    (4, 4, 0, 1, 3),
    (2, 2, 0, 1, 13),
    (3, 3, 0, 1, 7),
)

PARTITION_FIELDS = (
    "edge_2",
    "edge_3",
    "first_phase",
    "prefix_depth",
    "first_generator",
    "multiplier",
    "disposition",
    "depth",
    "reason",
)
CELL_FIELDS = (
    "edge_2",
    "edge_3",
    "first_phase",
    "prefix_depth",
    "first_generator",
    "depth",
    "multipliers",
    "schedule_count",
    "reachable_residue_count",
    "reachable_sha256",
    "overlap_residue_count",
    "seam_residue_count",
    "gap_residue_count",
    "late_residue_count",
    "peak_state_count",
    "surviving_target_count",
    "status",
    "elapsed_seconds",
)
TARGET_FIELDS = (
    "edge_2",
    "edge_3",
    "first_phase",
    "prefix_depth",
    "first_generator",
    "depth",
    "multiplier",
    "target",
    "status",
    "witness_id",
)
SCHEDULE_FIELDS = (
    "edge_2",
    "first_phase",
    "prefix_depth",
    "first_generator",
    "depth",
    "schedule_ordinal",
    "schedule",
    "second_phase",
    "second_generator",
    "reachable_residue_count",
    "overlap_residue_count",
    "seam_residue_count",
    "gap_residue_count",
    "late_residue_count",
    "matched_multipliers",
    "forward_backward_equal",
    "peak_state_count",
    "elapsed_seconds",
)


def output_paths(prefix: Path) -> OutputPaths:
    """Return standard artifact paths for ``prefix``."""
    return OutputPaths(
        partition=prefix.with_name(prefix.name + "-partition.csv"),
        cells=prefix.with_name(prefix.name + "-cells.csv"),
        targets=prefix.with_name(prefix.name + "-targets.csv"),
        schedules=prefix.with_name(prefix.name + "-schedules.csv"),
        witnesses=prefix.with_name(prefix.name + "-witnesses.jsonl"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def upper_zero(phase: int, *, row_u: int = ROW_U, row_z: int = ROW_Z) -> int:
    """Return the ambient zero-prefix ceiling ``U_t``."""
    return phase * row_z // row_u


def regenerate_r22_cells() -> tuple[Cell, ...]:
    """Regenerate every multiplier-feasible exact top cell at ``r=22``."""
    directed_max = largest_integer_strictly_below(multiplier_bound_interval(2, 384))
    if directed_max != MULTIPLIER_MAX:
        raise ArithmeticError("directed multiplier ceiling mismatch")

    cells: list[Cell] = []
    for edge_2 in range(2, 42):
        divisor = 2 ** (edge_2 - 2) * 3**EDGE_3
        quotient_max = MULTIPLIER_MAX // divisor
        if quotient_max < 1:
            continue
        multipliers = tuple(range(1, quotient_max + 1, 2))
        for first_phase in range(edge_2 + 1):
            prefix_depth = edge_2 - first_phase
            generator_min = prefix_depth + 1
            numerator = ROW_Z * first_phase - 1
            generator_max = numerator // ROW_U if numerator >= 0 else 0
            for first_generator in range(generator_min, generator_max + 1):
                cells.append(
                    Cell(
                        edge_2=edge_2,
                        first_phase=first_phase,
                        prefix_depth=prefix_depth,
                        first_generator=first_generator,
                        multipliers=multipliers,
                    )
                )
    cells.sort(key=lambda item: item.key)
    observed = {cell.key: cell.multipliers for cell in cells}
    if observed != EXPECTED_CELL_MULTIPLIERS:
        raise ArithmeticError("regenerated r=22 top-cell partition mismatch")
    if len(cells) != 11 or sum(len(cell.multipliers) for cell in cells) != 24:
        raise ArithmeticError("r=22 top-cell cardinality mismatch")
    return tuple(cells)


def partition_rows(cells: tuple[Cell, ...]) -> tuple[dict[str, object], ...]:
    """Return the pinned exhaustive disposition of all 24 cases."""
    finite_depth = {
        (*obligation.cell_key, multiplier): obligation.depth
        for obligation in FINITE_OBLIGATIONS
        for multiplier in obligation.multipliers
    }
    rows: list[dict[str, object]] = []
    counts: dict[str, int] = {}
    for cell in cells:
        for multiplier in cell.multipliers:
            case = (*cell.key, multiplier)
            if cell.key in FULL_ENVELOPE_CELLS or case in ENVELOPE_SUBCASES:
                disposition, depth, reason = "analytic", "", "cap-envelope"
            elif case in LOWER_PIN_CASES:
                disposition, depth, reason = "analytic", "", "lower-real-pin"
            elif case in MOD8_CASES:
                disposition, depth, reason = "analytic", 3, "early-cap-aware-mod8"
            elif case in finite_depth:
                disposition, depth, reason = "finite", finite_depth[case], "residual-congruence"
            else:
                raise ArithmeticError(f"unassigned r=22 case: {case}")
            counts[disposition] = counts.get(disposition, 0) + 1
            rows.append(
                {
                    "edge_2": cell.edge_2,
                    "edge_3": EDGE_3,
                    "first_phase": cell.first_phase,
                    "prefix_depth": cell.prefix_depth,
                    "first_generator": cell.first_generator,
                    "multiplier": multiplier,
                    "disposition": disposition,
                    "depth": depth,
                    "reason": reason,
                }
            )
    if len(rows) != 24 or counts != {"analytic": 11, "finite": 13}:
        raise ArithmeticError("r=22 analytic/finite partition control failed")
    return tuple(rows)


def envelope_margin(case: CaseKey) -> int:
    """Return the exact cross-multiplied cap-envelope exclusion margin."""
    edge_2, first_phase, prefix_depth, first_generator, multiplier = case
    delta_1 = first_generator - prefix_depth
    denominator = 2 * MULTIPLIER_MAX + 1
    return (
        2**edge_2 * multiplier * 3 ** (EDGE_3 + first_phase + 1)
        - 3 ** (first_phase + 1)
        - denominator * (3 * 2**edge_2 * (2**delta_1 - 1) + 3 ** (first_phase + 1))
    )


def lower_pin_margin(case: CaseKey) -> int:
    """Return the exact margin proving the mandatory first term is too large."""
    _edge_2, first_phase, prefix_depth, first_generator, multiplier = case
    delta_1 = first_generator - prefix_depth
    return (2**delta_1 - 1) * (2 * MULTIPLIER_MAX - 1) - multiplier * 3 ** (EDGE_3 + first_phase + 1)


def schedules(cell: Cell, depth: int) -> tuple[Schedule, ...]:
    """Enumerate the late branch and every contributing early cap."""
    result = [Schedule(None, None)]
    for second_phase in range(cell.first_phase + 1, cell.first_phase + depth):
        maximum = (ROW_Z * second_phase - 1) // ROW_U
        for second_generator in range(cell.first_generator + 1, maximum + 1):
            result.append(Schedule(second_phase, second_generator))
    return tuple(result)


def cap_at(cell: Cell, schedule: Schedule, phase: int) -> int:
    """Return the actual local cap at one phase."""
    if schedule.second_phase is None or phase < schedule.second_phase:
        return cell.first_generator
    if schedule.second_generator is None:
        raise ValueError("early schedule lacks a second generator")
    return schedule.second_generator


def valid_ceiling(cell: Cell, schedule: Schedule, phase: int) -> int:
    """Return the path ceiling, including early-cap bottom occupation."""
    ceiling = upper_zero(phase)
    if schedule.second_phase is not None and phase >= schedule.second_phase:
        if schedule.second_generator is None:
            raise ValueError("early schedule lacks a second generator")
        ceiling = min(ceiling, schedule.second_generator - 1)
    return ceiling


def normalized_term(cell: Cell, phase: int, prefix: int, cap: int, depth: int) -> int:
    """Return one normalized residual term modulo ``2^depth``."""
    if prefix >= cap:
        return 0
    valuation = phase + prefix - cell.edge_2
    if valuation < 0:
        raise ArithmeticError("negative residual valuation")
    if valuation >= depth:
        return 0
    modulus = 1 << depth
    return ((1 << valuation) * ((1 << (cap - prefix)) - 1) * pow(3, -(phase - cell.first_phase), modulus)) % modulus


def target_residue(cell: Cell, multiplier: int, depth: int) -> int:
    """Return ``-mu*3^(r+t1+1)`` in normalized coordinates."""
    return (-multiplier * pow(3, EDGE_3 + cell.first_phase + 1, 1 << depth)) % (1 << depth)


def _rotate_bits(bits: int, shift: int, modulus: int, mask: int) -> int:
    shift %= modulus
    if shift == 0:
        return bits
    return ((bits << shift) & mask) | (bits >> (modulus - shift))


def _join_geometry(cell: Cell, previous: int, current: int) -> str:
    if current < cell.first_generator:
        return "overlap"
    if previous < cell.first_generator:
        return "seam"
    return "gap"


def forward_reachable(
    cell: Cell,
    schedule: Schedule,
    depth: int,
    *,
    progress: Progress | None = None,
) -> ForwardOutcome:
    """Return exact reachable residues by a forward, geometry-aware DP."""
    modulus = 1 << depth
    mask = (1 << modulus) - 1
    initial_tag = "late" if schedule.second_phase is None else "pending"
    initial = normalized_term(
        cell,
        cell.first_phase,
        cell.prefix_depth,
        cell.first_generator,
        depth,
    )
    states: dict[tuple[int, str], int] = {(cell.prefix_depth, initial_tag): 1 << initial}
    peak = 1

    for offset in range(1, depth):
        phase = cell.first_phase + offset
        ceiling = valid_ceiling(cell, schedule, phase)
        cap = cap_at(cell, schedule, phase)
        next_states: dict[tuple[int, str], int] = {}
        at_switch = schedule.second_phase == phase
        if at_switch:
            for (previous, _tag), bits in states.items():
                for prefix in range(previous, ceiling + 1):
                    geometry = _join_geometry(cell, previous, prefix)
                    shift = normalized_term(cell, phase, prefix, cap, depth)
                    key = (prefix, geometry)
                    next_states[key] = next_states.get(key, 0) | _rotate_bits(bits, shift, modulus, mask)
        else:
            tags = {tag for _prefix, tag in states}
            for tag in tags:
                prefix_union = 0
                for prefix in range(cell.prefix_depth, ceiling + 1):
                    prefix_union |= states.get((prefix, tag), 0)
                    if not prefix_union:
                        continue
                    shift = normalized_term(cell, phase, prefix, cap, depth)
                    next_states[(prefix, tag)] = _rotate_bits(prefix_union, shift, modulus, mask)
        states = next_states
        peak = max(peak, sum(bits.bit_count() for bits in states.values()))
        if progress is not None:
            progress("forward-layer", offset, depth - 1)

    geometry_residues: dict[str, int] = {}
    residues = 0
    for (_prefix, geometry), bits in states.items():
        geometry_residues[geometry] = geometry_residues.get(geometry, 0) | bits
        residues |= bits
    return ForwardOutcome(residues, geometry_residues, peak)


def backward_layers(
    cell: Cell,
    schedule: Schedule,
    depth: int,
    *,
    progress: Progress | None = None,
) -> list[dict[int, int]]:
    """Build exact suffix residue sets by an independent backward DP."""
    modulus = 1 << depth
    mask = (1 << modulus) - 1
    layers: list[dict[int, int]] = [{} for _ in range(depth)]
    last_offset = depth - 1
    last_phase = cell.first_phase + last_offset
    last_cap = cap_at(cell, schedule, last_phase)
    for prefix in range(cell.prefix_depth, valid_ceiling(cell, schedule, last_phase) + 1):
        term = normalized_term(cell, last_phase, prefix, last_cap, depth)
        layers[last_offset][prefix] = 1 << term

    for offset in range(depth - 2, -1, -1):
        phase = cell.first_phase + offset
        cap = cap_at(cell, schedule, phase)
        current: dict[int, int] = {}
        next_layer = layers[offset + 1]
        next_prefixes = tuple(sorted(next_layer))
        for prefix in range(cell.prefix_depth, valid_ceiling(cell, schedule, phase) + 1):
            suffix = 0
            for next_prefix in next_prefixes:
                if next_prefix >= prefix:
                    suffix |= next_layer[next_prefix]
            if not suffix:
                continue
            term = normalized_term(cell, phase, prefix, cap, depth)
            current[prefix] = _rotate_bits(suffix, term, modulus, mask)
        layers[offset] = current
        if progress is not None:
            progress("backward-layer", depth - 1 - offset, depth - 1)
    return layers


def backward_reachable(
    cell: Cell,
    schedule: Schedule,
    depth: int,
    *,
    progress: Progress | None = None,
) -> int:
    """Return the exact total residue set from the backward DP."""
    layers = backward_layers(cell, schedule, depth, progress=progress)
    return layers[0].get(cell.prefix_depth, 0)


def reconstruct_path(
    cell: Cell,
    schedule: Schedule,
    depth: int,
    target: int,
    *,
    progress: Progress | None = None,
) -> tuple[int, ...] | None:
    """Reconstruct one target path from independently built suffix layers."""
    modulus = 1 << depth
    layers = backward_layers(cell, schedule, depth, progress=progress)
    initial_bits = layers[0].get(cell.prefix_depth, 0)
    if not (initial_bits >> target) & 1:
        return None
    path = [cell.prefix_depth]
    remaining = target
    for offset in range(depth - 1):
        phase = cell.first_phase + offset
        prefix = path[-1]
        term = normalized_term(cell, phase, prefix, cap_at(cell, schedule, phase), depth)
        suffix_target = (remaining - term) % modulus
        chosen = next(
            (
                candidate
                for candidate, bits in sorted(layers[offset + 1].items())
                if candidate >= prefix and (bits >> suffix_target) & 1
            ),
            None,
        )
        if chosen is None:
            raise ArithmeticError("backward witness reconstruction lost its target")
        path.append(chosen)
        remaining = suffix_target
    final_phase = cell.first_phase + depth - 1
    final_term = normalized_term(
        cell,
        final_phase,
        path[-1],
        cap_at(cell, schedule, final_phase),
        depth,
    )
    if remaining != final_term:
        raise ArithmeticError("backward witness terminal residue mismatch")
    return tuple(path)


def path_residue(cell: Cell, schedule: Schedule, path: tuple[int, ...], depth: int) -> int:
    """Independently evaluate and validate one explicit prefix path."""
    if len(path) != depth or path[0] != cell.prefix_depth:
        raise ValueError("path has the wrong length or top contact")
    total = 0
    previous = -1
    for offset, prefix in enumerate(path):
        phase = cell.first_phase + offset
        if prefix < previous or prefix > valid_ceiling(cell, schedule, phase):
            raise ValueError("path violates monotonicity or its exact ceiling")
        total += normalized_term(cell, phase, prefix, cap_at(cell, schedule, phase), depth)
        previous = prefix
    return total % (1 << depth)


def _geometry_for_path(cell: Cell, schedule: Schedule, path: tuple[int, ...]) -> str:
    if schedule.second_phase is None:
        return "late"
    offset = schedule.second_phase - cell.first_phase
    return _join_geometry(cell, path[offset - 1], path[offset])


def verified_witness(
    cell: Cell,
    schedule: Schedule,
    depth: int,
    multiplier: int,
    path: tuple[int, ...],
) -> dict[str, object]:
    """Cross-check a witness in normalized, direct, and raw coordinates."""
    modulus = 1 << depth
    target = target_residue(cell, multiplier, depth)
    normalized = path_residue(cell, schedule, path, depth)
    if normalized != target:
        raise ArithmeticError("normalized witness target mismatch")

    direct = 0
    for offset, prefix in enumerate(path):
        phase = cell.first_phase + offset
        cap = cap_at(cell, schedule, phase)
        if prefix >= cap:
            continue
        valuation = phase + prefix - cell.edge_2
        direct += (1 << valuation) * ((1 << (cap - prefix)) - 1) * pow(3, ROW_U - 1 - phase, modulus)
    direct %= modulus
    direct_target = (-multiplier * pow(3, EDGE_3 + ROW_U, modulus)) % modulus
    scaled = normalized * pow(3, ROW_U - 1 - cell.first_phase, modulus) % modulus
    if direct != direct_target or direct != scaled:
        raise ArithmeticError("direct witness target mismatch")

    raw_depth = depth + cell.edge_2 - 2
    raw_modulus = 1 << raw_depth
    raw = 0
    for offset, prefix in enumerate(path):
        phase = cell.first_phase + offset
        cap = cap_at(cell, schedule, phase)
        if prefix >= cap:
            continue
        raw += (1 << (phase + prefix - 2)) * ((1 << (cap - prefix)) - 1) * pow(3, ROW_U - 1 - phase, raw_modulus)
    raw %= raw_modulus
    multiplier_full = 2 ** (cell.edge_2 - 2) * 3**EDGE_3 * multiplier
    d_residue = (pow(2, ROW_N, raw_modulus) - pow(3, ROW_U, raw_modulus)) % raw_modulus
    raw_target = multiplier_full * d_residue % raw_modulus
    if raw != raw_target:
        raise ArithmeticError("raw witness target mismatch")

    return {
        "edge_2": cell.edge_2,
        "edge_3": EDGE_3,
        "first_phase": cell.first_phase,
        "prefix_depth": cell.prefix_depth,
        "first_generator": cell.first_generator,
        "depth": depth,
        "multiplier": multiplier,
        "schedule": schedule.label,
        "second_phase": schedule.second_phase,
        "second_generator": schedule.second_generator,
        "geometry": _geometry_for_path(cell, schedule, path),
        "path": list(path),
        "normalized_residue": normalized,
        "normalized_target": target,
        "direct_residue": direct,
        "direct_target": direct_target,
        "raw_residue": raw,
        "raw_target": raw_target,
        "raw_depth": raw_depth,
    }


def reachable_union(
    cell: Cell,
    depth: int,
    *,
    progress: Progress | None = None,
) -> tuple[int, dict[str, int]]:
    """Return the dual-verified union across every exact schedule."""
    union = 0
    geometry: dict[str, int] = {}
    all_schedules = schedules(cell, depth)
    for ordinal, schedule in enumerate(all_schedules, 1):
        forward = forward_reachable(cell, schedule, depth, progress=progress)
        backward = backward_reachable(cell, schedule, depth, progress=progress)
        if forward.residues != backward:
            raise ArithmeticError(f"forward/backward mismatch for {cell.key}, {schedule.label}")
        union |= forward.residues
        for name, bits in forward.geometry_residues.items():
            geometry[name] = geometry.get(name, 0) | bits
        if progress is not None:
            progress("schedule", ordinal, len(all_schedules))
    return union, geometry


def brute_force_reachable(cell: Cell, schedule: Schedule, depth: int) -> int:
    """Enumerate every path directly; intended only for small exact controls."""
    residues = 0

    def extend(path: tuple[int, ...]) -> None:
        nonlocal residues
        if len(path) == depth:
            residue = path_residue(cell, schedule, path, depth)
            residues |= 1 << residue
            return
        phase = cell.first_phase + len(path)
        for prefix in range(path[-1], valid_ceiling(cell, schedule, phase) + 1):
            extend((*path, prefix))

    extend((cell.prefix_depth,))
    return residues


def brute_force_union(cell: Cell, depth: int) -> int:
    """Return the direct path-enumeration union across every schedule."""
    union = 0
    for schedule in schedules(cell, depth):
        union |= brute_force_reachable(cell, schedule, depth)
    return union


def _certify_envelope_controls(
    cells: tuple[Cell, ...],
) -> tuple[dict[CaseKey, int], set[CaseKey]]:
    """Recompute the seven base margins and their monotone subcases."""
    margins = {case: envelope_margin(case) for case in ENVELOPE_BASE_CASES}
    if any(margin < 0 for margin in margins.values()):
        raise ArithmeticError("cap-envelope margin control failed")

    expected_envelope = {
        (*cell.key, multiplier) for cell in cells for multiplier in cell.multipliers if cell.key in FULL_ENVELOPE_CELLS
    } | ENVELOPE_SUBCASES
    recomputed_envelope = set(ENVELOPE_BASE_CASES)
    base_monotone = (2, 2, 0, 1, 13)
    base_margin = margins[base_monotone]
    for multiplier in (15, 17):
        case = (2, 2, 0, 1, multiplier)
        margin = envelope_margin(case)
        if margin <= base_margin:
            raise ArithmeticError("monotone envelope-subcase control failed")
        recomputed_envelope.add(case)
    if recomputed_envelope != expected_envelope:
        raise ArithmeticError("recomputed envelope partition mismatch")
    return margins, recomputed_envelope


def _certify_late_grouping(by_key: dict[CellKey, Cell]) -> dict[CellKey, int]:
    """Check that every switch outside a retained window is the late branch."""
    late_valuations: dict[CellKey, int] = {}
    for obligation in FINITE_OBLIGATIONS:
        cell = by_key[obligation.cell_key]
        first_late_phase = cell.first_phase + obligation.depth
        valuation = first_late_phase + cell.prefix_depth - cell.edge_2
        if valuation != obligation.depth:
            raise ArithmeticError("late-branch valuation grouping failed")
        second_generator = cell.first_generator + 1
        if second_generator > (ROW_Z * first_late_phase - 1) // ROW_U:
            raise ArithmeticError("late-branch boundary schedule is not legal")
        late = Schedule(None, None)
        boundary = Schedule(first_late_phase, second_generator)
        for phase in range(cell.first_phase, first_late_phase):
            if cap_at(cell, late, phase) != cap_at(cell, boundary, phase):
                raise ArithmeticError("late-branch cap grouping failed")
            if valid_ceiling(cell, late, phase) != valid_ceiling(cell, boundary, phase):
                raise ArithmeticError("late-branch path grouping failed")

        # Every retained terminal prefix extends to an actual later generator:
        # hold the prefix fixed until the mechanical ceiling admits a strictly
        # larger cap, then keep it below that cap through the occupied block.
        terminal_ceiling = upper_zero(first_late_phase - 1)
        last_phase = ROW_U - 1 - EDGE_3
        for terminal_prefix in range(cell.prefix_depth, terminal_ceiling + 1):
            required_generator = max(cell.first_generator + 1, terminal_prefix + 1)
            extension_phase = next(
                (
                    phase
                    for phase in range(first_late_phase, last_phase + 1)
                    if required_generator <= (ROW_Z * phase - 1) // ROW_U
                ),
                None,
            )
            if extension_phase is None:
                raise ArithmeticError("late-branch terminal path has no legal extension")
        late_valuations[cell.key] = valuation
    return late_valuations


def certify_partition_controls(cells: tuple[Cell, ...]) -> dict[str, object]:
    """Recompute every analytic disposition and late-branch control."""
    by_key = {cell.key: cell for cell in cells}
    margins, recomputed_envelope = _certify_envelope_controls(cells)

    lower_case = next(iter(LOWER_PIN_CASES))
    lower_margin = lower_pin_margin(lower_case)
    if lower_margin <= 0:
        raise ArithmeticError("lower real-pin control failed")

    mod8_case = next(iter(MOD8_CASES))
    mod8_cell = by_key[mod8_case[:4]]
    mod8_union, _geometry = reachable_union(mod8_cell, 3)
    if brute_force_union(mod8_cell, 3) != mod8_union:
        raise ArithmeticError("brute-force mod-8 reachability control failed")
    mod8_values = tuple(value for value in range(8) if (mod8_union >> value) & 1)
    mod8_target = target_residue(mod8_cell, mod8_case[4], 3)
    if mod8_values != (1, 3, 7) or mod8_target != 5:
        raise ArithmeticError("early-cap-aware mod-8 partition control failed")

    late_valuations = _certify_late_grouping(by_key)

    finite_cases = {
        (*obligation.cell_key, multiplier) for obligation in FINITE_OBLIGATIONS for multiplier in obligation.multipliers
    }
    all_cases = {(*cell.key, multiplier) for cell in cells for multiplier in cell.multipliers}
    if (recomputed_envelope | LOWER_PIN_CASES | MOD8_CASES | finite_cases) != all_cases:
        raise ArithmeticError("recomputed 24-case partition is incomplete")

    return {
        "envelope_margins": {",".join(map(str, case)): margin for case, margin in margins.items()},
        "lower_pin_margin": lower_margin,
        "mod8_reachable": list(mod8_values),
        "mod8_target": mod8_target,
        "late_branch_valuations": {",".join(map(str, key)): value for key, value in late_valuations.items()},
    }


def _bitset_sha256(bits: int, modulus: int) -> str:
    return hashlib.sha256(bits.to_bytes((modulus + 7) // 8, "little")).hexdigest()


def _durable_flush(handle: TextIO) -> None:
    handle.flush()
    os.fsync(handle.fileno())


def _open_csv(path: Path, fields: tuple[str, ...]) -> tuple[TextIO, csv.DictWriter]:
    handle = path.open("x", newline="", encoding="utf-8")
    writer = csv.DictWriter(handle, fieldnames=fields)
    writer.writeheader()
    _durable_flush(handle)
    return handle, writer


def _write_json_atomic(path: Path, value: object) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("w", encoding="utf-8") as handle:
        json.dump(value, handle, sort_keys=True, indent=2)
        handle.write("\n")
        _durable_flush(handle)
    temporary.replace(path)


def _write_summary(path: Path, text: str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("w", encoding="utf-8") as handle:
        handle.write(text)
        _durable_flush(handle)
    temporary.replace(path)


def _event(handle: TextIO, event: str, **payload: object) -> None:
    handle.write(json.dumps({"event": event, "time_unix": time.time(), **payload}, sort_keys=True) + "\n")
    _durable_flush(handle)


def _summary_text(metadata: dict[str, object], paths: OutputPaths) -> str:
    return f"""# RWZ R22 Certificate 01 Operational Manifest

Status: {metadata["status"]}

## Exact Domain

- schema: `{metadata["schema_version"]}`
- tool SHA-256: `{metadata["tool_sha256"]}`
- displayed row: `(n,u,z)=({ROW_N},{ROW_U},{ROW_Z})`
- ternary edge: `{EDGE_3}`
- regenerated top cells/cases: `{metadata["partition_cell_count"]}/{metadata["partition_case_count"]}`
- finite cells/targets: `{metadata["obligation_cell_count"]}/{metadata["obligation_target_count"]}`
- arithmetic: exact integers; forward and independent backward reachability
- verified-basin or state-size imports: none

## Current Counters

- completed cells: `{metadata.get("completed_cell_count", 0)}`
- completed schedules: `{metadata.get("completed_schedule_count", 0)}`
- dual reachability checks: `{metadata.get("dual_check_count", 0)}`
- completed targets: `{metadata.get("completed_target_count", 0)}`
- surviving targets: `{metadata.get("surviving_target_count", 0)}`
- active cell: `{metadata.get("active_cell", "pending")}`
- active schedule: `{metadata.get("active_schedule", "pending")}`
- inner stage: `{metadata.get("inner_stage", "pending")}`

## Artifacts

- partition: `{paths.partition}`
- cells: `{paths.cells}`
- targets: `{paths.targets}`
- schedules: `{paths.schedules}`
- witnesses: `{paths.witnesses}`
- events: `{paths.events}`
- checkpoint: `{paths.checkpoint}`
- log: `{metadata["log_path"]}`

## Reproduction

- session: `{metadata["session_name"]}`
- command: `{metadata["command"]}`

## Scope Boundary

An empty 13-target matrix is an exact finite certificate for the named
`edge_3=22` obligation only after independent mathematical audit. A retained
target is a two-cap prefix-relaxation witness, not a legal ideal, full-D zero,
or cycle.
"""


def run_probe(  # noqa: C901, PLR0912, PLR0915
    *,
    output_prefix: Path,
    heartbeat_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO = sys.stdout,
    obligations: tuple[Obligation, ...] | None = None,
) -> dict[str, object]:
    """Run the exact dual-engine ``r=22`` certificate."""
    canonical_run = obligations is None
    selected = FINITE_OBLIGATIONS if obligations is None else obligations
    paths = output_paths(output_prefix)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    claimed = tuple(
        candidate for path in paths.all_paths() for candidate in (path, path.with_suffix(path.suffix + ".tmp"))
    )
    existing = [path for path in claimed if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite existing output: {existing[0]}")

    cells = regenerate_r22_cells()
    by_key = {cell.key: cell for cell in cells}
    partition = partition_rows(cells)
    analytic_controls = certify_partition_controls(cells)
    for obligation in selected:
        cell = by_key.get(obligation.cell_key)
        if cell is None:
            raise ValueError(f"unknown obligation cell: {obligation.cell_key}")
        if not set(obligation.multipliers).issubset(cell.multipliers):
            raise ValueError(f"invalid obligation multiplier at {obligation.cell_key}")
        if obligation.depth < 1:
            raise ValueError("obligation depth must be positive")

    metadata: dict[str, object] = {
        "status": "running",
        "schema_version": SCHEMA_VERSION,
        "tool_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "canonical_run": canonical_run,
        "partition_cell_count": len(cells),
        "partition_case_count": len(partition),
        "obligation_cell_count": len(selected),
        "obligation_target_count": sum(len(item.multipliers) for item in selected),
        "analytic_controls": analytic_controls,
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
        "completed_cell_count": 0,
        "completed_schedule_count": 0,
        "dual_check_count": 0,
        "completed_target_count": 0,
        "surviving_target_count": 0,
    }

    partition_handle, partition_writer = _open_csv(paths.partition, PARTITION_FIELDS)
    for row in partition:
        partition_writer.writerow(row)
    _durable_flush(partition_handle)
    cells_handle, cells_writer = _open_csv(paths.cells, CELL_FIELDS)
    targets_handle, targets_writer = _open_csv(paths.targets, TARGET_FIELDS)
    schedules_handle, schedules_writer = _open_csv(paths.schedules, SCHEDULE_FIELDS)
    witnesses_handle = paths.witnesses.open("x", encoding="utf-8")
    events_handle = paths.events.open("x", encoding="utf-8")
    _durable_flush(witnesses_handle)
    _durable_flush(events_handle)
    _write_json_atomic(paths.checkpoint, metadata)
    _write_summary(paths.summary, _summary_text(metadata, paths))

    pending_signal: int | None = None
    last_output = time.monotonic()

    def request_stop(signum: int, _frame: object) -> None:
        nonlocal pending_signal
        pending_signal = signum

    watched = (signal.SIGHUP, signal.SIGINT, signal.SIGTERM)
    old_handlers = {signum: signal.getsignal(signum) for signum in watched}
    for signum in watched:
        signal.signal(signum, request_stop)

    def persist() -> None:
        _write_json_atomic(paths.checkpoint, metadata)
        _write_summary(paths.summary, _summary_text(metadata, paths))

    def progress(stage: str, current: int, total: int) -> None:
        nonlocal last_output
        metadata.update({"inner_stage": stage, "inner_current": current, "inner_total": total})
        if pending_signal is not None:
            persist()
            signal_name = signal.Signals(pending_signal).name
            _event(events_handle, "signal-boundary", signal=signal_name, stage=stage, current=current, total=total)
            print(f"[signal-boundary] {signal_name} {stage} {current}/{total}", file=out, flush=True)
            raise InterruptedError(f"received {signal_name}")
        now = time.monotonic()
        if now - last_output >= heartbeat_seconds:
            persist()
            _event(events_handle, "heartbeat", stage=stage, current=current, total=total)
            print(
                f"[heartbeat] cell={metadata.get('active_cell')} schedule={metadata.get('active_schedule')} "
                f"stage={stage} {current}/{total}",
                file=out,
                flush=True,
            )
            last_output = now

    try:
        _event(events_handle, "start", command=command, targets=metadata["obligation_target_count"])
        print(
            f"[start] r=22 cells={len(selected)} targets={metadata['obligation_target_count']}",
            file=out,
            flush=True,
        )
        witness_ids: dict[CaseKey, str] = {}
        for cell_ordinal, obligation in enumerate(selected, 1):
            cell = by_key[obligation.cell_key]
            cell_start = time.monotonic()
            all_schedules = schedules(cell, obligation.depth)
            cell_union = 0
            geometry_union: dict[str, int] = {}
            peak = 0
            metadata.update(
                {
                    "active_cell_ordinal": cell_ordinal,
                    "active_cell": list(cell.key),
                    "active_depth": obligation.depth,
                    "active_schedule_count": len(all_schedules),
                }
            )
            persist()
            _event(
                events_handle,
                "cell-start",
                cell=cell.key,
                depth=obligation.depth,
                schedules=len(all_schedules),
            )
            for schedule_ordinal, schedule in enumerate(all_schedules, 1):
                schedule_start = time.monotonic()
                metadata.update(
                    {
                        "active_schedule_ordinal": schedule_ordinal,
                        "active_schedule": schedule.label,
                    }
                )
                forward = forward_reachable(cell, schedule, obligation.depth, progress=progress)
                backward = backward_reachable(cell, schedule, obligation.depth, progress=progress)
                if forward.residues != backward:
                    raise ArithmeticError(f"forward/backward mismatch for {cell.key}, {schedule.label}")
                metadata["dual_check_count"] = int(metadata["dual_check_count"]) + 1
                cell_union |= forward.residues
                peak = max(peak, forward.peak_state_count)
                for name, bits in forward.geometry_residues.items():
                    geometry_union[name] = geometry_union.get(name, 0) | bits

                matched: list[int] = []
                for multiplier in obligation.multipliers:
                    target = target_residue(cell, multiplier, obligation.depth)
                    if not (forward.residues >> target) & 1:
                        continue
                    matched.append(multiplier)
                    case = (*cell.key, multiplier)
                    if case in witness_ids:
                        continue
                    path = reconstruct_path(
                        cell,
                        schedule,
                        obligation.depth,
                        target,
                        progress=progress,
                    )
                    if path is None:
                        raise ArithmeticError("reachable target lacked a reconstructible witness")
                    witness = verified_witness(cell, schedule, obligation.depth, multiplier, path)
                    witness_id = f"w{len(witness_ids) + 1:03d}"
                    witness_ids[case] = witness_id
                    witnesses_handle.write(json.dumps({"witness_id": witness_id, **witness}, sort_keys=True) + "\n")
                    _durable_flush(witnesses_handle)
                    _event(events_handle, "witness", witness_id=witness_id, case=case)

                schedules_writer.writerow(
                    {
                        "edge_2": cell.edge_2,
                        "first_phase": cell.first_phase,
                        "prefix_depth": cell.prefix_depth,
                        "first_generator": cell.first_generator,
                        "depth": obligation.depth,
                        "schedule_ordinal": schedule_ordinal,
                        "schedule": schedule.label,
                        "second_phase": "" if schedule.second_phase is None else schedule.second_phase,
                        "second_generator": "" if schedule.second_generator is None else schedule.second_generator,
                        "reachable_residue_count": forward.residues.bit_count(),
                        "overlap_residue_count": forward.geometry_residues.get("overlap", 0).bit_count(),
                        "seam_residue_count": forward.geometry_residues.get("seam", 0).bit_count(),
                        "gap_residue_count": forward.geometry_residues.get("gap", 0).bit_count(),
                        "late_residue_count": forward.geometry_residues.get("late", 0).bit_count(),
                        "matched_multipliers": json.dumps(matched, separators=(",", ":")),
                        "forward_backward_equal": 1,
                        "peak_state_count": forward.peak_state_count,
                        "elapsed_seconds": f"{time.monotonic() - schedule_start:.6f}",
                    }
                )
                _durable_flush(schedules_handle)
                metadata["completed_schedule_count"] = int(metadata["completed_schedule_count"]) + 1
                persist()
                _event(
                    events_handle,
                    "schedule",
                    cell=cell.key,
                    schedule=schedule.label,
                    matched_multipliers=matched,
                )
                print(
                    f"[schedule] cell={cell.key} {schedule_ordinal}/{len(all_schedules)} "
                    f"{schedule.label} residues={forward.residues.bit_count()} matches={matched}",
                    file=out,
                    flush=True,
                )
                last_output = time.monotonic()
                if pending_signal is not None:
                    raise InterruptedError(f"received {signal.Signals(pending_signal).name}")

            surviving = 0
            for multiplier in obligation.multipliers:
                target = target_residue(cell, multiplier, obligation.depth)
                case = (*cell.key, multiplier)
                status = "survived" if (cell_union >> target) & 1 else "eliminated"
                if status == "survived":
                    surviving += 1
                targets_writer.writerow(
                    {
                        "edge_2": cell.edge_2,
                        "edge_3": EDGE_3,
                        "first_phase": cell.first_phase,
                        "prefix_depth": cell.prefix_depth,
                        "first_generator": cell.first_generator,
                        "depth": obligation.depth,
                        "multiplier": multiplier,
                        "target": target,
                        "status": status,
                        "witness_id": witness_ids.get(case, ""),
                    }
                )
                metadata["completed_target_count"] = int(metadata["completed_target_count"]) + 1
                if status == "survived":
                    metadata["surviving_target_count"] = int(metadata["surviving_target_count"]) + 1
            _durable_flush(targets_handle)

            modulus = 1 << obligation.depth
            cells_writer.writerow(
                {
                    "edge_2": cell.edge_2,
                    "edge_3": EDGE_3,
                    "first_phase": cell.first_phase,
                    "prefix_depth": cell.prefix_depth,
                    "first_generator": cell.first_generator,
                    "depth": obligation.depth,
                    "multipliers": json.dumps(obligation.multipliers, separators=(",", ":")),
                    "schedule_count": len(all_schedules),
                    "reachable_residue_count": cell_union.bit_count(),
                    "reachable_sha256": _bitset_sha256(cell_union, modulus),
                    "overlap_residue_count": geometry_union.get("overlap", 0).bit_count(),
                    "seam_residue_count": geometry_union.get("seam", 0).bit_count(),
                    "gap_residue_count": geometry_union.get("gap", 0).bit_count(),
                    "late_residue_count": geometry_union.get("late", 0).bit_count(),
                    "peak_state_count": peak,
                    "surviving_target_count": surviving,
                    "status": "nonempty" if surviving else "empty",
                    "elapsed_seconds": f"{time.monotonic() - cell_start:.6f}",
                }
            )
            _durable_flush(cells_handle)
            metadata["completed_cell_count"] = int(metadata["completed_cell_count"]) + 1
            persist()
            _event(events_handle, "cell-complete", cell=cell.key, surviving_targets=surviving)

        metadata.update(
            {
                "status": "complete",
                "outcome": "all_targets_eliminated"
                if int(metadata["surviving_target_count"]) == 0
                else "target_witnesses_retained",
                "active_cell": None,
                "active_schedule": None,
                "inner_stage": "complete",
            }
        )
        persist()
        _event(events_handle, "complete", **metadata)
        print(
            f"[complete] targets={metadata['completed_target_count']} survivors={metadata['surviving_target_count']}",
            file=out,
            flush=True,
        )
        return metadata
    except Exception as error:
        status = "stopped" if isinstance(error, InterruptedError) else "failed"
        metadata.update({"status": status, "error": repr(error)})
        persist()
        _event(events_handle, status, error=repr(error))
        print(f"[{status}] {error!r}", file=out, flush=True)
        raise
    finally:
        for signum, handler in old_handlers.items():
            signal.signal(signum, handler)
        partition_handle.close()
        cells_handle.close()
        targets_handle.close()
        schedules_handle.close()
        witnesses_handle.close()
        events_handle.close()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-prefix", required=True, type=Path)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", required=True, type=Path)
    parser.add_argument("--command", required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    run_probe(
        output_prefix=args.output_prefix,
        heartbeat_seconds=args.heartbeat_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=args.command,
    )


if __name__ == "__main__":
    main()
