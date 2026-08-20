#!/usr/bin/env python3
"""Run the staged exact EIS Direction-12 mass, closure, alias, and CRT audits."""

from __future__ import annotations

import argparse
import csv
import hashlib
import itertools
import json
import math
import os
import sys
import time
from collections import defaultdict
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_ia11_endpoint_audit import (
    factor_prime_powers,
    flat_endpoint,
    inverse_knight_unit,
    minimal_nonfaces,
)

CANONICAL_PROFILE_SHA256 = "eb9c1fbf97eb94809402350a828f2137c43d7552ca732270f3bf838e756835d9"
CANONICAL_COLLISION_SHA256 = "c096483e077d7958e33b8feb3e06defead8199b57bed71ee6475610708dfd18a"

MASS_FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "profile_index",
    "ideal",
    "ideal_size",
    "positive_mass",
    "mass_mod_d",
    "target_residue",
    "flat_endpoint",
    "coverage_divisor",
    "target_hit",
    "target_wrap",
)

WRAP_FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "left_ordinal",
    "right_ordinal",
    "left_mass",
    "right_mass",
    "mass_difference",
    "wrap_number",
    "component_cells",
    "component_signs",
    "component_masses",
    "signed_component_mass",
    "component_whole_match",
)

CLOSURE_FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "prime_power",
    "profile_count",
    "target_count",
    "vacuous",
    "meet_checks",
    "join_checks",
    "meet_closed",
    "join_closed",
    "sublattice",
    "order_convex",
    "chain_convex",
)

COMPONENT_FIELDS = (
    "component_id",
    "n",
    "u",
    "z",
    "denominator",
    "mask_hex",
    "cells",
    "size",
    "span",
    "positive_mass",
    "rewrite_count",
    "connected_rewrite_count",
)

ALIAS_FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "positive_mass",
    "member_count",
    "pair_count",
    "component_ids",
    "component_cells",
    "component_sizes",
    "direct_rule_edges",
    "direct_rule_edge_count",
    "unresolved_pair_count",
    "known_collision_alias",
    "known_direct_rule_count",
)

NONFACE_FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "mask",
    "order",
    "prime_powers",
    "profile_count",
    "target_sizes",
    "intersection_size",
    "proper_subface_sizes",
    "lambda_numerator",
    "lambda_denominator",
    "lambda_decimal",
    "pair_disjoint_numerator",
    "pair_disjoint_denominator",
    "pair_disjoint_decimal",
)


@dataclass(frozen=True)
class OutputPaths:
    masses: Path
    wraps: Path
    closure: Path
    closure_witnesses: Path
    components: Path
    aliases: Path
    nonfaces: Path
    events: Path
    checkpoint: Path
    summary: Path

    def all_paths(self) -> tuple[Path, ...]:
        return (
            self.masses,
            self.wraps,
            self.closure,
            self.closure_witnesses,
            self.components,
            self.aliases,
            self.nonfaces,
            self.events,
            self.checkpoint,
            self.summary,
        )


@dataclass(frozen=True)
class IdealRecord:
    ordinal: int
    cells: tuple[int, ...]
    mask: int
    endpoint: int
    mass: int


@dataclass(frozen=True)
class RowData:
    n: int
    u: int
    z: int
    denominator: int
    alpha: int
    gaps: tuple[int, ...]
    cell_masses: tuple[int, ...]
    ideals: tuple[IdealRecord, ...]

    @property
    def masks(self) -> tuple[int, ...]:
        return tuple(record.mask for record in self.ideals)


@dataclass(frozen=True)
class RefinementRule:
    p: int
    q: int
    k: int
    lhs_mask: int
    rhs_mask: int

    @property
    def label(self) -> str:
        return f"p={self.p},q={self.q},k={self.k}"


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        masses=prefix.with_name(prefix.name + "-masses.csv"),
        wraps=prefix.with_name(prefix.name + "-wraps.csv"),
        closure=prefix.with_name(prefix.name + "-closure.csv"),
        closure_witnesses=prefix.with_name(prefix.name + "-closure-witnesses.jsonl"),
        components=prefix.with_name(prefix.name + "-components.csv"),
        aliases=prefix.with_name(prefix.name + "-aliases.csv"),
        nonfaces=prefix.with_name(prefix.name + "-nonfaces.csv"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _write_json_atomic(path: Path, value: object) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(temporary, path)


def _summary_text(metadata: dict[str, object]) -> str:
    lines = [
        "# EIS Direction-12 Exact Audit",
        "",
        f"Status: {metadata['status']}",
        "",
        f"- current stage: `{metadata.get('stage')}`",
        f"- profile rows completed: `{metadata['profile_rows_completed']}`",
        f"- profiles augmented: `{metadata['profiles_augmented']}`",
        f"- endpoint/mass failures: `{metadata['mass_identity_failures']}`",
        f"- collision wraps written: `{metadata['wraps_written']}`",
        f"- closure records: `{metadata['closure_records']}`",
        f"- closure witnesses: `{metadata['closure_witnesses']}`",
        f"- comparable intervals checked: `{metadata['comparable_intervals']}`",
        f"- distinct components: `{metadata['distinct_components']}`",
        f"- repeated-mass classes: `{metadata['alias_classes']}`",
        f"- minimal nonfaces: `{metadata['minimal_nonfaces']}`",
        f"- profiles input: `{metadata['profiles_input']}`",
        f"- collisions input: `{metadata['collisions_input']}`",
        f"- output prefix: `{metadata['output_prefix']}`",
        f"- log: `{metadata['log_path']}`",
        f"- session: `{metadata['session_name']}`",
        f"- command: `{metadata['command']}`",
        "",
        "This manifest records an exact finite probe outcome. It contains no extrapolation.",
        "",
    ]
    if metadata.get("error"):
        lines.insert(4, f"- error: `{metadata['error']}`")
    return "\n".join(lines)


def _checkpoint(metadata: dict[str, object], paths: OutputPaths) -> None:
    metadata["updated_unix"] = time.time()
    _write_json_atomic(paths.checkpoint, metadata)
    paths.summary.write_text(_summary_text(metadata), encoding="utf-8")


def ferrers_cells(u: int, z: int) -> dict[int, tuple[int, int, int]]:
    """Return ``gap -> (p, q, normalized positive mass)`` for one row."""
    cells: dict[int, tuple[int, int, int]] = {}
    for p_value in range(1, z):
        for q_value in range(1, u):
            gap = u * z - p_value * u - q_value * z
            if gap <= 0:
                continue
            mass_numerator = 2 ** (u + p_value - q_value) * 3**q_value
            if mass_numerator % 24:
                raise ArithmeticError("Ferrers cell mass is not integral")
            if gap in cells:
                raise ArithmeticError("Frobenius cell coordinates are not unique")
            cells[gap] = (p_value, q_value, mass_numerator // 24)
    expected = (u - 1) * (z - 1) // 2
    if len(cells) != expected:
        raise ArithmeticError("Ferrers triangle has the wrong cell count")
    return cells


def mass_parameters(u: int, z: int, denominator: int, alpha: int) -> tuple[int, int]:
    n = u + z
    kappa = 24 * (alpha - 1) * pow(2, -n, denominator) % denominator
    if math.gcd(kappa, denominator) != 1:
        raise ArithmeticError("endpoint/mass multiplier is not a unit")
    return kappa, -pow(kappa, -1, denominator) % denominator


def _mask(cells: Iterable[int], gap_index: dict[int, int]) -> int:
    value = 0
    for gap in cells:
        try:
            value |= 1 << gap_index[gap]
        except KeyError as error:
            raise ArithmeticError(f"ideal contains non-Ferrers gap {gap}") from error
    return value


def _mask_cells(mask: int, gaps: Sequence[int]) -> tuple[int, ...]:
    return tuple(gap for index, gap in enumerate(gaps) if mask & (1 << index))


def _all_faces(observed_masks: Iterable[int]) -> set[int]:
    faces = {0}
    for mask in observed_masks:
        submask = mask
        while True:
            faces.add(submask)
            if submask == 0:
                break
            submask = (submask - 1) & mask
    return faces


def closure_properties(  # noqa: C901
    all_masks: Sequence[int],
    target_masks: set[int],
    *,
    gaps: Sequence[int],
) -> tuple[dict[str, object], list[dict[str, object]]]:
    """Return exact lattice closure flags and first lexicographic witnesses."""

    def mask_key(value: int) -> tuple[int, ...]:
        return _mask_cells(value, gaps)

    targets = sorted(target_masks, key=mask_key)
    ambient = sorted(all_masks, key=mask_key)
    meet_witness: tuple[int, int, int] | None = None
    join_witness: tuple[int, int, int] | None = None
    pair_checks = 0
    for left_index, left in enumerate(targets):
        for right in targets[left_index:]:
            pair_checks += 1
            meet = left & right
            join = left | right
            if meet not in target_masks and meet_witness is None:
                meet_witness = left, right, meet
            if join not in target_masks and join_witness is None:
                join_witness = left, right, join

    convex_witness: tuple[int, int, int] | None = None
    for middle in ambient:
        if middle in target_masks:
            continue
        lower = next((value for value in targets if value & ~middle == 0), None)
        if lower is None:
            continue
        upper = next((value for value in targets if middle & ~value == 0), None)
        if upper is not None:
            convex_witness = lower, middle, upper
            break

    witnesses: list[dict[str, object]] = []
    if meet_witness is not None:
        left, right, result = meet_witness
        witnesses.append(
            {
                "predicate": "meet_closed",
                "left": mask_key(left),
                "right": mask_key(right),
                "result": mask_key(result),
            }
        )
    if join_witness is not None:
        left, right, result = join_witness
        witnesses.append(
            {
                "predicate": "join_closed",
                "left": mask_key(left),
                "right": mask_key(right),
                "result": mask_key(result),
            }
        )
    if convex_witness is not None:
        lower, middle, upper = convex_witness
        witnesses.append(
            {
                "predicate": "order_and_chain_convex",
                "lower": mask_key(lower),
                "middle": mask_key(middle),
                "upper": mask_key(upper),
            }
        )
    meet_closed = meet_witness is None
    join_closed = join_witness is None
    order_convex = convex_witness is None
    return (
        {
            "vacuous": len(targets) <= 1,
            "meet_checks": pair_checks,
            "join_checks": pair_checks,
            "meet_closed": meet_closed,
            "join_closed": join_closed,
            "sublattice": meet_closed and join_closed,
            "order_convex": order_convex,
            "chain_convex": order_convex,
        },
        witnesses,
    )


def refinement_rules(row: RowData) -> tuple[RefinementRule, ...]:
    coordinates = ferrers_cells(row.u, row.z)
    gap_index = {gap: index for index, gap in enumerate(row.gaps)}
    coordinate_gap = {(p_value, q_value): gap for gap, (p_value, q_value, _) in coordinates.items()}
    rules: list[RefinementRule] = []
    for (p_value, q_value), lhs_gap in sorted(coordinate_gap.items()):
        if p_value < 2:
            continue
        for k_value in range(1, q_value):
            rhs_coordinates = [(p_value, q_value - k_value)] + [
                (p_value - 1, q_value - index) for index in range(1, k_value + 1)
            ]
            if any(coordinate not in coordinate_gap for coordinate in rhs_coordinates):
                raise ArithmeticError("EIS-R7 refinement left the Ferrers triangle")
            rhs_gaps = [coordinate_gap[coordinate] for coordinate in rhs_coordinates]
            lhs_mask = 1 << gap_index[lhs_gap]
            rhs_mask = _mask(rhs_gaps, gap_index)
            lhs_mass = row.cell_masses[gap_index[lhs_gap]]
            rhs_mass = sum(row.cell_masses[gap_index[gap]] for gap in rhs_gaps)
            if lhs_mass != rhs_mass:
                raise ArithmeticError("EIS-R7 refinement failed exact mass equality")
            rules.append(RefinementRule(p_value, q_value, k_value, lhs_mask, rhs_mask))
    return tuple(rules)


def applicable_rewrites(mask: int, rules: Sequence[RefinementRule]) -> tuple[tuple[RefinementRule, int], ...]:
    rewrites = []
    for rule in rules:
        if mask & rule.rhs_mask == rule.rhs_mask and not mask & rule.lhs_mask:
            rewrites.append((rule, (mask ^ rule.rhs_mask) | rule.lhs_mask))
    return tuple(rewrites)


def _component_function(row: RowData):
    gap_index = {gap: index for index, gap in enumerate(row.gaps)}
    neighbor_masks = []
    for gap in row.gaps:
        neighbors = 0
        for candidate in (gap - row.u, gap + row.u, gap - row.z, gap + row.z):
            if candidate in gap_index:
                neighbors |= 1 << gap_index[candidate]
        neighbor_masks.append(neighbors)

    @lru_cache(maxsize=100_000)
    def components(mask: int) -> tuple[int, ...]:
        remaining = mask
        values = []
        while remaining:
            seed = remaining & -remaining
            remaining ^= seed
            component = seed
            frontier = seed
            while frontier:
                bit = frontier & -frontier
                frontier ^= bit
                index = bit.bit_length() - 1
                additions = neighbor_masks[index] & remaining
                remaining ^= additions
                component |= additions
                frontier |= additions
            values.append(component)
        return tuple(sorted(values, key=lambda value: _mask_cells(value, row.gaps)))

    return components


def _fraction_decimal(value: Fraction) -> str:
    return format(float(value), ".12g")


def _load_collisions(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
    required = {"n", "u", "z", "denominator", "left_ordinal", "right_ordinal", "component_cells", "component_signs"}
    if not required <= set(reader.fieldnames or ()):
        raise ValueError("collision input has an incompatible schema")
    return rows


def _stage_a(  # noqa: C901, PLR0913
    *,
    profiles_path: Path,
    collision_rows: Sequence[dict[str, str]],
    mass_writer: csv.DictWriter,
    mass_handle: TextIO,
    events_handle: TextIO,
    metadata: dict[str, object],
    paths: OutputPaths,
    retain_max_n: int,
    component_row: tuple[int, int],
    checkpoint_every: int,
    heartbeat_seconds: float,
    out: TextIO | None,
) -> tuple[dict[tuple[int, int, int, int], RowData], dict[tuple[int, int, int, int, int], IdealRecord]]:
    retained: dict[tuple[int, int, int, int], RowData] = {}
    needed_keys = {
        (int(row["n"]), int(row["u"]), int(row["z"]), int(row["denominator"]), int(row[field]))
        for row in collision_rows
        for field in ("left_ordinal", "right_ordinal")
    }
    needed: dict[tuple[int, int, int, int, int], IdealRecord] = {}
    last_heartbeat = time.monotonic()
    with profiles_path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        required = {"n", "u", "z", "denominator", "profile_index", "ideal", "flat_endpoint"}
        if not required <= set(reader.fieldnames or ()):
            raise ValueError("profile input has an incompatible schema")

        def key_function(row: dict[str, str]) -> tuple[int, int, int, int]:
            return int(row["n"]), int(row["u"]), int(row["z"]), int(row["denominator"])

        seen_rows: set[tuple[int, int, int, int]] = set()
        for key, group in itertools.groupby(reader, key=key_function):
            if key in seen_rows:
                raise ArithmeticError("profile input row is not contiguous")
            seen_rows.add(key)
            n, u, z, denominator = key
            if n != u + z or denominator != (1 << n) - 3**u or math.gcd(u, z) != 1:
                raise ArithmeticError("profile row metadata is inconsistent")
            cells = ferrers_cells(u, z)
            gaps = tuple(sorted(cells))
            gap_index = {gap: index for index, gap in enumerate(gaps)}
            cell_masses = tuple(cells[gap][2] for gap in gaps)
            alpha = inverse_knight_unit(u, z, denominator)
            kappa, target = mass_parameters(u, z, denominator, alpha)
            row_records: list[IdealRecord] = []
            row_masks: set[int] = set()
            for source in group:
                ordinal = int(source["profile_index"])
                ideal_cells = tuple(int(value) for value in json.loads(source["ideal"]))
                mask = _mask(ideal_cells, gap_index)
                if mask in row_masks:
                    raise ArithmeticError("profile input repeats an ideal")
                row_masks.add(mask)
                mass = sum(cells[gap][2] for gap in ideal_cells)
                endpoint = int(source["flat_endpoint"])
                direct_endpoint = flat_endpoint(ideal_cells, alpha=alpha, modulus=denominator)
                mass_endpoint = (1 + kappa * mass) % denominator
                if endpoint != direct_endpoint or endpoint != mass_endpoint:
                    metadata["mass_identity_failures"] = int(metadata["mass_identity_failures"]) + 1
                    raise ArithmeticError("flat endpoint and positive mass disagree")
                target_hit = mass % denominator == target
                if target_hit != (endpoint == 0):
                    raise ArithmeticError("mass target residue and endpoint zero disagree")
                record = IdealRecord(ordinal, ideal_cells, mask, endpoint, mass)
                if n <= retain_max_n or (u, z) == component_row:
                    row_records.append(record)
                needed_key = (*key, ordinal)
                if needed_key in needed_keys:
                    needed[needed_key] = record
                mass_writer.writerow(
                    {
                        "n": n,
                        "u": u,
                        "z": z,
                        "denominator": denominator,
                        "profile_index": ordinal,
                        "ideal": json.dumps(ideal_cells, separators=(",", ":")),
                        "ideal_size": len(ideal_cells),
                        "positive_mass": mass,
                        "mass_mod_d": mass % denominator,
                        "target_residue": target,
                        "flat_endpoint": endpoint,
                        "coverage_divisor": math.gcd(denominator, endpoint),
                        "target_hit": int(target_hit),
                        "target_wrap": (mass - target) // denominator if target_hit else "",
                    }
                )
                metadata["profiles_augmented"] = int(metadata["profiles_augmented"]) + 1
                if int(metadata["profiles_augmented"]) % checkpoint_every == 0:
                    mass_handle.flush()
                    metadata["current"] = {"row": key, "profile_index": ordinal}
                    _checkpoint(metadata, paths)
                now = time.monotonic()
                if now - last_heartbeat >= heartbeat_seconds:
                    mass_handle.flush()
                    if out is not None:
                        print(
                            f"[heartbeat] stage=mass row=({n},{u}) profiles={metadata['profiles_augmented']}",
                            file=out,
                            flush=True,
                        )
                    last_heartbeat = now

            expected = math.comb(n, u) // n
            if len(row_masks) != expected:
                raise ArithmeticError("row population disagrees with the rational-Catalan count")
            if n <= retain_max_n or (u, z) == component_row:
                retained[key] = RowData(n, u, z, denominator, alpha, gaps, cell_masses, tuple(row_records))
            metadata["profile_rows_completed"] = int(metadata["profile_rows_completed"]) + 1
            events_handle.write(
                json.dumps({"event": "mass_row_complete", "row": key, "profiles": expected}, sort_keys=True) + "\n"
            )
            events_handle.flush()
            mass_handle.flush()
            metadata["current"] = {"row": key, "stage": "mass_row_complete"}
            _checkpoint(metadata, paths)
            if out is not None:
                print(f"[row-complete] stage=mass row=({n},{u}) profiles={expected}", file=out, flush=True)
    if needed.keys() != needed_keys:
        raise ArithmeticError("collision profile ordinals were not all found")
    return retained, needed


def _stage_wraps(
    collision_rows: Sequence[dict[str, str]],
    needed: dict[tuple[int, int, int, int, int], IdealRecord],
    *,
    writer: csv.DictWriter,
    handle: TextIO,
    metadata: dict[str, object],
) -> None:
    for source in collision_rows:
        key = tuple(int(source[field]) for field in ("n", "u", "z", "denominator"))
        n, u, z, denominator = key
        left_ordinal = int(source["left_ordinal"])
        right_ordinal = int(source["right_ordinal"])
        left = needed[(*key, left_ordinal)]
        right = needed[(*key, right_ordinal)]
        difference = left.mass - right.mass
        if difference == 0 or difference % denominator:
            raise ArithmeticError("nontrivial flat collision is not a nonzero integer mass wrap")
        components = [tuple(int(gap) for gap in component) for component in json.loads(source["component_cells"])]
        signs = [int(value) for value in json.loads(source["component_signs"])]
        cells = ferrers_cells(u, z)
        component_masses = [sum(cells[gap][2] for gap in component) for component in components]
        signed_component_mass = sum(sign * mass for sign, mass in zip(signs, component_masses, strict=True))
        if signed_component_mass != difference:
            raise ArithmeticError("component mass difference does not match whole-ideal mass difference")
        writer.writerow(
            {
                "n": n,
                "u": u,
                "z": z,
                "denominator": denominator,
                "left_ordinal": left_ordinal,
                "right_ordinal": right_ordinal,
                "left_mass": left.mass,
                "right_mass": right.mass,
                "mass_difference": difference,
                "wrap_number": difference // denominator,
                "component_cells": json.dumps(components, separators=(",", ":")),
                "component_signs": json.dumps(signs, separators=(",", ":")),
                "component_masses": json.dumps(component_masses, separators=(",", ":")),
                "signed_component_mass": signed_component_mass,
                "component_whole_match": 1,
            }
        )
        handle.flush()
        metadata["wraps_written"] = int(metadata["wraps_written"]) + 1


def _stage_closure(  # noqa: PLR0913
    rows: Sequence[RowData],
    *,
    writer: csv.DictWriter,
    witness_handle: TextIO,
    metadata: dict[str, object],
    paths: OutputPaths,
    out: TextIO | None,
) -> None:
    for row in rows:
        all_masks = row.masks
        for _, _, prime_power in factor_prime_powers(row.denominator):
            alpha = row.alpha % prime_power
            _, target = mass_parameters(row.u, row.z, prime_power, alpha)
            target_masks = {record.mask for record in row.ideals if record.mass % prime_power == target}
            endpoint_masks = {record.mask for record in row.ideals if record.endpoint % prime_power == 0}
            if target_masks != endpoint_masks:
                raise ArithmeticError("local target mass and endpoint sets disagree")
            properties, witnesses = closure_properties(all_masks, target_masks, gaps=row.gaps)
            writer.writerow(
                {
                    "n": row.n,
                    "u": row.u,
                    "z": row.z,
                    "denominator": row.denominator,
                    "prime_power": prime_power,
                    "profile_count": len(row.ideals),
                    "target_count": len(target_masks),
                    **{key: int(value) if isinstance(value, bool) else value for key, value in properties.items()},
                }
            )
            metadata["closure_records"] = int(metadata["closure_records"]) + 1
            for witness in witnesses:
                witness_handle.write(
                    json.dumps(
                        {"n": row.n, "u": row.u, "z": row.z, "prime_power": prime_power, **witness},
                        sort_keys=True,
                    )
                    + "\n"
                )
                metadata["closure_witnesses"] = int(metadata["closure_witnesses"]) + 1
            witness_handle.flush()
            metadata["current"] = {"stage": "closure", "row": [row.n, row.u], "prime_power": prime_power}
            _checkpoint(metadata, paths)
            if out is not None:
                print(
                    f"[progress] stage=closure row=({row.n},{row.u}) q={prime_power} hits={len(target_masks)}",
                    file=out,
                    flush=True,
                )


def _stage_components(  # noqa: C901, PLR0913
    row: RowData,
    *,
    component_writer: csv.DictWriter,
    component_handle: TextIO,
    alias_writer: csv.DictWriter,
    alias_handle: TextIO,
    metadata: dict[str, object],
    paths: OutputPaths,
    checkpoint_every: int,
    heartbeat_seconds: float,
    out: TextIO | None,
) -> None:
    component_function = _component_function(row)
    rules = refinement_rules(row)
    masks = tuple(sorted(row.masks, key=lambda value: (value.bit_count(), _mask_cells(value, row.gaps))))
    components: dict[int, dict[str, object]] = {}
    last_heartbeat = time.monotonic()
    for upper_index, upper in enumerate(masks, start=1):
        upper_size = upper.bit_count()
        for lower in masks:
            if lower.bit_count() > upper_size:
                break
            if lower & ~upper:
                continue
            metadata["comparable_intervals"] = int(metadata["comparable_intervals"]) + 1
            skew = upper ^ lower
            if not skew:
                continue
            for component in component_function(skew):
                if component in components:
                    continue
                component_id = len(components) + 1
                component_cells = _mask_cells(component, row.gaps)
                mass = sum(row.cell_masses[index] for index in range(len(row.gaps)) if component & (1 << index))
                rewrites = applicable_rewrites(component, rules)
                connected_rewrites = sum(len(component_function(result)) == 1 for _, result in rewrites)
                record = {
                    "component_id": component_id,
                    "mask": component,
                    "cells": component_cells,
                    "mass": mass,
                    "size": component.bit_count(),
                    "rewrite_count": len(rewrites),
                    "connected_rewrite_count": connected_rewrites,
                }
                components[component] = record
                component_writer.writerow(
                    {
                        "component_id": component_id,
                        "n": row.n,
                        "u": row.u,
                        "z": row.z,
                        "denominator": row.denominator,
                        "mask_hex": hex(component),
                        "cells": json.dumps(component_cells, separators=(",", ":")),
                        "size": component.bit_count(),
                        "span": component_cells[-1] - component_cells[0],
                        "positive_mass": mass,
                        "rewrite_count": len(rewrites),
                        "connected_rewrite_count": connected_rewrites,
                    }
                )
                metadata["distinct_components"] = len(components)
        if upper_index % checkpoint_every == 0:
            component_handle.flush()
            metadata["current"] = {
                "stage": "components",
                "upper_ideals_completed": upper_index,
                "upper_ideals_total": len(masks),
                "comparable_intervals": metadata["comparable_intervals"],
                "distinct_components": len(components),
            }
            _checkpoint(metadata, paths)
        now = time.monotonic()
        if now - last_heartbeat >= heartbeat_seconds:
            component_handle.flush()
            if out is not None:
                print(
                    f"[heartbeat] stage=components upper={upper_index}/{len(masks)} "
                    f"intervals={metadata['comparable_intervals']} unique={len(components)}",
                    file=out,
                    flush=True,
                )
            last_heartbeat = now

    by_mass: dict[int, list[int]] = defaultdict(list)
    for component, record in components.items():
        by_mass[int(record["mass"])].append(component)
    known_left = frozenset({1, 2, 4, 7, 9, 10, 12, 15, 17, 18, 20, 23, 25, 28, 31, 36, 44})
    known_right = frozenset({2, 4, 7, 9, 10, 12, 15, 17, 18, 20, 22, 23, 25, 28, 30, 31, 33, 36, 38, 44, 46})
    for mass, members in sorted(by_mass.items()):
        if len(members) < 2:
            continue
        member_set = set(members)
        edges: list[dict[str, object]] = []
        for source in sorted(members, key=lambda value: int(components[value]["component_id"])):
            for rule, result in applicable_rewrites(source, rules):
                if result in member_set:
                    edges.append(
                        {
                            "from": components[source]["component_id"],
                            "to": components[result]["component_id"],
                            "rule": rule.label,
                        }
                    )
        cells_list = [components[member]["cells"] for member in members]
        known_alias = known_left in map(frozenset, cells_list) and known_right in map(frozenset, cells_list)
        known_masks = {
            member for member in members if frozenset(components[member]["cells"]) in {known_left, known_right}
        }
        known_ids = {components[member]["component_id"] for member in known_masks}
        known_direct = sum(edge["from"] in known_ids and edge["to"] in known_ids for edge in edges)
        pair_count = math.comb(len(members), 2)
        directly_related_pairs = {frozenset((int(edge["from"]), int(edge["to"]))) for edge in edges}
        alias_writer.writerow(
            {
                "n": row.n,
                "u": row.u,
                "z": row.z,
                "denominator": row.denominator,
                "positive_mass": mass,
                "member_count": len(members),
                "pair_count": pair_count,
                "component_ids": json.dumps(
                    [components[member]["component_id"] for member in members], separators=(",", ":")
                ),
                "component_cells": json.dumps(cells_list, separators=(",", ":")),
                "component_sizes": json.dumps(
                    [components[member]["size"] for member in members], separators=(",", ":")
                ),
                "direct_rule_edges": json.dumps(edges, separators=(",", ":"), sort_keys=True),
                "direct_rule_edge_count": len(edges),
                "unresolved_pair_count": pair_count - len(directly_related_pairs),
                "known_collision_alias": int(known_alias),
                "known_direct_rule_count": known_direct,
            }
        )
        metadata["alias_classes"] = int(metadata["alias_classes"]) + 1
    component_handle.flush()
    alias_handle.flush()


def _stage_nonfaces(  # noqa: C901
    rows: Sequence[RowData],
    *,
    writer: csv.DictWriter,
    handle: TextIO,
    metadata: dict[str, object],
    paths: OutputPaths,
    out: TextIO | None,
) -> None:
    for row in rows:
        prime_powers = tuple(item[2] for item in factor_prime_powers(row.denominator))
        target_sets = [
            {record.mask for record in row.ideals if record.endpoint % prime_power == 0} for prime_power in prime_powers
        ]
        observed_masks = []
        for record in row.ideals:
            coverage = 0
            for index, prime_power in enumerate(prime_powers):
                if record.endpoint % prime_power == 0:
                    coverage |= 1 << index
            observed_masks.append(coverage)
        faces = _all_faces(observed_masks)
        nonfaces = minimal_nonfaces(faces, len(prime_powers))
        for mask in nonfaces:
            indices = [index for index in range(len(prime_powers)) if mask & (1 << index)]
            sizes = [len(target_sets[index]) for index in indices]
            intersection = set(row.masks)
            for index in indices:
                intersection &= target_sets[index]
            if intersection:
                raise ArithmeticError("minimal nonface has a nonempty target intersection")
            proper_sizes = []
            for removed in indices:
                proper = set(row.masks)
                for index in indices:
                    if index != removed:
                        proper &= target_sets[index]
                if not proper:
                    raise ArithmeticError("nonface is not inclusion-minimal")
                proper_sizes.append(len(proper))
            profile_count = len(row.ideals)
            lambda_value = Fraction(math.prod(sizes), profile_count ** (len(indices) - 1))
            pair_probability: Fraction | None = None
            if len(indices) == 2:
                left_size, right_size = sizes
                pair_probability = (
                    Fraction(math.comb(profile_count - left_size, right_size), math.comb(profile_count, right_size))
                    if left_size + right_size <= profile_count
                    else Fraction(0, 1)
                )
            writer.writerow(
                {
                    "n": row.n,
                    "u": row.u,
                    "z": row.z,
                    "denominator": row.denominator,
                    "mask": mask,
                    "order": len(indices),
                    "prime_powers": json.dumps([prime_powers[index] for index in indices], separators=(",", ":")),
                    "profile_count": profile_count,
                    "target_sizes": json.dumps(sizes, separators=(",", ":")),
                    "intersection_size": 0,
                    "proper_subface_sizes": json.dumps(proper_sizes, separators=(",", ":")),
                    "lambda_numerator": lambda_value.numerator,
                    "lambda_denominator": lambda_value.denominator,
                    "lambda_decimal": _fraction_decimal(lambda_value),
                    "pair_disjoint_numerator": pair_probability.numerator if pair_probability is not None else "",
                    "pair_disjoint_denominator": pair_probability.denominator if pair_probability is not None else "",
                    "pair_disjoint_decimal": (
                        _fraction_decimal(pair_probability) if pair_probability is not None else ""
                    ),
                }
            )
            metadata["minimal_nonfaces"] = int(metadata["minimal_nonfaces"]) + 1
        handle.flush()
        metadata["current"] = {"stage": "nonfaces", "row": [row.n, row.u], "count": len(nonfaces)}
        _checkpoint(metadata, paths)
        if out is not None:
            print(
                f"[progress] stage=nonfaces row=({row.n},{row.u}) minimal={len(nonfaces)}",
                file=out,
                flush=True,
            )


def run_probe(  # noqa: C901, PLR0913
    *,
    profiles_path: Path,
    collisions_path: Path,
    output_prefix: Path,
    expected_profiles_sha256: str,
    expected_collisions_sha256: str,
    crt_max_n: int,
    component_u: int,
    component_z: int,
    checkpoint_every: int,
    component_checkpoint_every: int,
    heartbeat_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO | None,
) -> dict[str, object]:
    """Run all four exact Direction-12 audits with durable streamed outputs."""
    if checkpoint_every < 1 or component_checkpoint_every < 1 or heartbeat_seconds <= 0:
        raise ValueError("checkpoint and heartbeat intervals must be positive")
    if not profiles_path.is_file() or not collisions_path.is_file():
        raise FileNotFoundError("both pinned input files must exist")
    profile_hash = _sha256(profiles_path)
    collision_hash = _sha256(collisions_path)
    if profile_hash != expected_profiles_sha256 or collision_hash != expected_collisions_sha256:
        raise ValueError("input SHA-256 does not match the preregistered identity")
    paths = output_paths(output_prefix)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    for path in paths.all_paths():
        if path.exists():
            raise FileExistsError(f"refusing to overwrite existing output: {path}")

    metadata: dict[str, object] = {
        "status": "running",
        "stage": "initializing",
        "current": None,
        "profiles_input": str(profiles_path),
        "profiles_sha256": profile_hash,
        "collisions_input": str(collisions_path),
        "collisions_sha256": collision_hash,
        "output_prefix": str(output_prefix),
        "crt_max_n": crt_max_n,
        "component_row": [component_u + component_z, component_u, component_z],
        "profile_rows_completed": 0,
        "profiles_augmented": 0,
        "mass_identity_failures": 0,
        "wraps_written": 0,
        "closure_records": 0,
        "closure_witnesses": 0,
        "comparable_intervals": 0,
        "distinct_components": 0,
        "alias_classes": 0,
        "minimal_nonfaces": 0,
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
        "started_unix": time.time(),
    }
    _checkpoint(metadata, paths)

    try:
        collision_rows = _load_collisions(collisions_path)
        with (
            paths.masses.open("w", newline="", encoding="utf-8") as mass_handle,
            paths.wraps.open("w", newline="", encoding="utf-8") as wrap_handle,
            paths.closure.open("w", newline="", encoding="utf-8") as closure_handle,
            paths.closure_witnesses.open("w", encoding="utf-8") as witness_handle,
            paths.components.open("w", newline="", encoding="utf-8") as component_handle,
            paths.aliases.open("w", newline="", encoding="utf-8") as alias_handle,
            paths.nonfaces.open("w", newline="", encoding="utf-8") as nonface_handle,
            paths.events.open("w", encoding="utf-8") as events_handle,
        ):
            mass_writer = csv.DictWriter(mass_handle, fieldnames=MASS_FIELDS)
            wrap_writer = csv.DictWriter(wrap_handle, fieldnames=WRAP_FIELDS)
            closure_writer = csv.DictWriter(closure_handle, fieldnames=CLOSURE_FIELDS)
            component_writer = csv.DictWriter(component_handle, fieldnames=COMPONENT_FIELDS)
            alias_writer = csv.DictWriter(alias_handle, fieldnames=ALIAS_FIELDS)
            nonface_writer = csv.DictWriter(nonface_handle, fieldnames=NONFACE_FIELDS)
            for writer in (mass_writer, wrap_writer, closure_writer, component_writer, alias_writer, nonface_writer):
                writer.writeheader()
            for handle in (mass_handle, wrap_handle, closure_handle, component_handle, alias_handle, nonface_handle):
                handle.flush()

            metadata["stage"] = "mass"
            retained, needed = _stage_a(
                profiles_path=profiles_path,
                collision_rows=collision_rows,
                mass_writer=mass_writer,
                mass_handle=mass_handle,
                events_handle=events_handle,
                metadata=metadata,
                paths=paths,
                retain_max_n=crt_max_n,
                component_row=(component_u, component_z),
                checkpoint_every=checkpoint_every,
                heartbeat_seconds=heartbeat_seconds,
                out=out,
            )

            metadata["stage"] = "wraps"
            _stage_wraps(collision_rows, needed, writer=wrap_writer, handle=wrap_handle, metadata=metadata)
            _checkpoint(metadata, paths)

            crt_rows = tuple(
                sorted(
                    (row for row in retained.values() if row.n <= crt_max_n),
                    key=lambda row: (row.n, row.u),
                )
            )
            metadata["stage"] = "closure"
            _stage_closure(
                crt_rows,
                writer=closure_writer,
                witness_handle=witness_handle,
                metadata=metadata,
                paths=paths,
                out=out,
            )

            component_n = component_u + component_z
            component_key = (
                component_n,
                component_u,
                component_z,
                (1 << component_n) - 3**component_u,
            )
            if component_key not in retained:
                raise ArithmeticError("component-audit row is absent from the profile input")
            metadata["stage"] = "components"
            _stage_components(
                retained[component_key],
                component_writer=component_writer,
                component_handle=component_handle,
                alias_writer=alias_writer,
                alias_handle=alias_handle,
                metadata=metadata,
                paths=paths,
                checkpoint_every=component_checkpoint_every,
                heartbeat_seconds=heartbeat_seconds,
                out=out,
            )

            metadata["stage"] = "nonfaces"
            _stage_nonfaces(
                crt_rows,
                writer=nonface_writer,
                handle=nonface_handle,
                metadata=metadata,
                paths=paths,
                out=out,
            )

        metadata["status"] = "complete"
        metadata["stage"] = "complete"
        metadata["current"] = None
        metadata["completed_unix"] = time.time()
        _checkpoint(metadata, paths)
        if out is not None:
            print(
                f"[complete] profiles={metadata['profiles_augmented']} closures={metadata['closure_records']} "
                f"components={metadata['distinct_components']} aliases={metadata['alias_classes']} "
                f"nonfaces={metadata['minimal_nonfaces']}",
                file=out,
                flush=True,
            )
        return metadata
    except BaseException as error:
        metadata["status"] = "failed"
        metadata["error"] = f"{type(error).__name__}: {error}"
        _checkpoint(metadata, paths)
        if out is not None:
            print(f"[failed] {metadata['error']}", file=out, flush=True)
        raise


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profiles", type=Path, required=True)
    parser.add_argument("--collisions", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--profiles-sha256", default=CANONICAL_PROFILE_SHA256)
    parser.add_argument("--collisions-sha256", default=CANONICAL_COLLISION_SHA256)
    parser.add_argument("--crt-max-n", type=int, default=18)
    parser.add_argument("--component-u", type=int, default=13)
    parser.add_argument("--component-z", type=int, default=8)
    parser.add_argument("--checkpoint-every", type=int, default=1000)
    parser.add_argument("--component-checkpoint-every", type=int, default=25)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--session-name", default="eis_d12_01")
    parser.add_argument("--log-path", type=Path, required=True)
    parser.add_argument("--command", default=" ".join(sys.argv))
    args = parser.parse_args()
    run_probe(
        profiles_path=args.profiles,
        collisions_path=args.collisions,
        output_prefix=args.output_prefix,
        expected_profiles_sha256=args.profiles_sha256,
        expected_collisions_sha256=args.collisions_sha256,
        crt_max_n=args.crt_max_n,
        component_u=args.component_u,
        component_z=args.component_z,
        checkpoint_every=args.checkpoint_every,
        component_checkpoint_every=args.component_checkpoint_every,
        heartbeat_seconds=args.heartbeat_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=args.command,
        out=sys.stdout,
    )


if __name__ == "__main__":
    main()
