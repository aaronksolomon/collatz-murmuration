#!/usr/bin/env python3
"""Compute exact adversarial conditional-information spectra on pinned EIS streams."""

from __future__ import annotations

import argparse
import csv
import hashlib
import itertools
import json
import math
import sys
import time
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_eis_anchor_lift import (
    determinant_coefficients,
    divide_two_minus_x,
    numerator_coefficients,
    subtract,
)
from tools.probe_eis_critical_types import row_parameters
from tools.probe_eis_replica_sync import roots_from_atlas
from tools.probe_eis_v2_arc_confounders import critical_type_from_word

IDENTITIES = {
    "atlas": ("3cee0a809e77e61872ffa1ee802b42175db4e9488ad1a024e6b558632bd618a6", 124_462),
    "frontier": ("f7c4e058e3bdede41f01409b78710676b57e1ea84a8e35329616a067e061764c", 869),
    "population": ("2862825b8ceabdf51147896a5d582187a4406068a4cfc512b2e124b16d720e38", 245),
    "replica_pairs": ("18b9997f5a874c16e7f6bb0052901fb020edfbe3092c62689073719955db9e5c", 3_622),
    "anchor_roots": ("7bb09f74f7f0e3947748825c469712a3560d1a007baa27f810827ac4730fdef7", 5_034),
    "anchor_pairs": ("81cfe26eda0dc9302832495c569b36e6e1b9ba0354fdb1454ead797c09980983", 3_622),
    "moduli": ("f5cf502ec7d97df749d71bd66fff2ea1f475e5ca40add28454fea8072acd7062", 36),
}
BLOCKS = ("critical", "cyclic", "jet_carry", "core")
PRIMARY_MASKS = (0, 1, 3, 7, 15)
SCHEMA_VERSION = 1


@dataclass(frozen=True)
class InputPaths:
    atlas: Path
    frontier: Path
    population: Path
    replica_pairs: Path
    anchor_roots: Path
    anchor_pairs: Path
    moduli: Path


@dataclass(frozen=True)
class OutputPaths:
    endpoints: Path
    cells: Path
    subsets: Path
    primary: Path
    orders: Path
    blocks: Path
    controls: Path
    events: Path
    checkpoint: Path
    summary: Path

    def all_paths(self) -> tuple[Path, ...]:
        return (
            self.endpoints,
            self.cells,
            self.subsets,
            self.primary,
            self.orders,
            self.blocks,
            self.controls,
            self.events,
            self.checkpoint,
            self.summary,
        )


def output_paths(prefix: Path) -> OutputPaths:
    """Return all output paths derived from ``prefix``."""
    return OutputPaths(
        endpoints=prefix.with_name(prefix.name + "-endpoints.jsonl"),
        cells=prefix.with_name(prefix.name + "-cells.jsonl"),
        subsets=prefix.with_name(prefix.name + "-subsets.csv"),
        primary=prefix.with_name(prefix.name + "-primary.csv"),
        orders=prefix.with_name(prefix.name + "-orders.csv"),
        blocks=prefix.with_name(prefix.name + "-blocks.csv"),
        controls=prefix.with_name(prefix.name + "-controls.csv"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def file_identity(path: Path) -> tuple[str, int]:
    """Return SHA-256 and physical line count."""
    digest = hashlib.sha256()
    records = 0
    with path.open("rb") as handle:
        for line in handle:
            digest.update(line)
            records += 1
    return digest.hexdigest(), records


def _write_json_line(handle: TextIO, payload: dict[str, object]) -> None:
    handle.write(json.dumps(payload, separators=(",", ":"), sort_keys=True) + "\n")


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def checkpoint(
    path: Path,
    *,
    status: str,
    phase: str,
    processed_pairs: int,
    endpoints: int,
    panels: int,
    command: str,
    session_name: str,
) -> None:
    """Write an atomic progress checkpoint."""
    _write_json_atomic(
        path,
        {
            "schema_version": SCHEMA_VERSION,
            "status": status,
            "phase": phase,
            "processed_pairs": processed_pairs,
            "endpoints": endpoints,
            "panels": panels,
            "command": command,
            "session_name": session_name,
            "updated_at": time.time(),
        },
    )


def polynomial_stats(coefficients: Sequence[int]) -> dict[str, int]:
    """Return support, degree, span, and sign changes after trimming zeros."""
    nonzero = [index for index, value in enumerate(coefficients) if value]
    if not nonzero:
        return {"support": 0, "degree": -1, "span": 0, "sign_changes": 0}
    signs = [coefficients[index] > 0 for index in nonzero]
    return {
        "support": len(nonzero),
        "degree": nonzero[-1],
        "span": nonzero[-1] - nonzero[0],
        "sign_changes": sum(left != right for left, right in zip(signs, signs[1:])),
    }


def trim(coefficients: Sequence[int]) -> tuple[int, ...]:
    """Remove only high-degree zero coefficients."""
    values = list(coefficients)
    while values and values[-1] == 0:
        values.pop()
    return tuple(values)


def centered_pair_data(anchor: dict[str, object]) -> dict[str, object]:
    """Verify EIS-R27 and return the grouped centered-pair coordinates."""
    n, u = (int(anchor[key]) for key in ("n", "u"))
    determinant = 2**n - 3**u
    plus_word, minus_word = str(anchor["plus_word"]), str(anchor["minus_word"])
    plus_rho = sum(value * 2**index for index, value in enumerate(numerator_coefficients(plus_word)))
    minus_rho = sum(value * 2**index for index, value in enumerate(numerator_coefficients(minus_word)))
    quotient = int(anchor["wrap_quotient"])
    if plus_rho - minus_rho != quotient * determinant or quotient <= 0:
        raise ArithmeticError("anchored orientation or quotient failed")
    determinant_coeffs = determinant_coefficients(n, u)
    kernel = divide_two_minus_x(subtract((determinant,), determinant_coeffs))
    raw_carry = tuple(int(value) for value in anchor["signed_pair_carry"]["coefficients"])
    centered_from_carry = subtract(raw_carry, kernel, quotient)
    plus_numdd = divide_two_minus_x(subtract(numerator_coefficients(plus_word), (plus_rho,)))
    minus_numdd = divide_two_minus_x(subtract(numerator_coefficients(minus_word), (minus_rho,)))
    centered_from_words = subtract(plus_numdd, minus_numdd)
    if trim(centered_from_carry) != trim(centered_from_words):
        raise ArithmeticError("EIS-R27 centered-pair identity failed")
    stats = polynomial_stats(centered_from_words)
    depth = int(anchor["jet_first_difference"])
    expected = n - 2 - depth
    if stats["degree"] != expected or stats["span"] != expected:
        raise ArithmeticError("EIS-R27 jet-degree identity failed")
    if centered_from_words[0] >= 0:
        raise ArithmeticError("centered carry constant term is not negative")
    return {
        "plus_rho": plus_rho,
        "minus_rho": minus_rho,
        "quotient": quotient,
        "kernel": kernel,
        "centered": centered_from_words,
        "stats": stats,
    }


def conditional_metrics(cells: dict[tuple[object, ...], Counter[int]]) -> dict[str, object]:
    """Return exact collision and reconstructible conditional entropy data."""
    cell_hist: Counter[int] = Counter()
    joint_hist: Counter[int] = Counter()
    collision = 0
    maximum_fiber = 0
    zero_count = 0
    maximum_zero_cell = 0
    total = 0
    for counts in cells.values():
        cell_size = sum(counts.values())
        total += cell_size
        cell_hist[cell_size] += 1
        for residue, count in counts.items():
            joint_hist[count] += 1
            collision += count * count
            maximum_fiber = max(maximum_fiber, count)
            if residue == 0:
                zero_count += count
                maximum_zero_cell = max(maximum_zero_cell, count)
    numerator = sum(multiplicity * size * math.log2(size) for size, multiplicity in cell_hist.items())
    numerator -= sum(multiplicity * size * math.log2(size) for size, multiplicity in joint_hist.items())
    return {
        "records": total,
        "cells": len(cells),
        "singleton_cells": cell_hist[1],
        "maximum_cell": max(cell_hist, default=0),
        "outcome_support": len({outcome for counts in cells.values() for outcome in counts}),
        "maximum_conditional_fiber": maximum_fiber,
        "zero_count": zero_count,
        "maximum_zero_cell": maximum_zero_cell,
        "collision": collision,
        "entropy_bits": numerator / total if total else 0.0,
        "cell_size_hist": dict(sorted(cell_hist.items())),
        "joint_count_hist": dict(sorted(joint_hist.items())),
    }


def build_cells(
    records: Sequence[dict[str, object]],
    mask: int,
    override: tuple[int, Sequence[object]] | None = None,
) -> dict[tuple[object, ...], Counter[int]]:
    """Build exact role-conditioned cells for one feature subset."""
    cells: dict[tuple[object, ...], Counter[int]] = defaultdict(Counter)
    for index, record in enumerate(records):
        key: list[object] = [record["role"], record["reuse_class"]]
        for block_index, block in enumerate(BLOCKS):
            if mask & (1 << block_index):
                value = override[1][index] if override and override[0] == block_index else record[block]
                key.append(value)
        cells[tuple(key)][int(record["outcome"])] += 1
    return cells


def is_prime(value: int) -> bool:
    """Return exact primality for the small panel determinants."""
    if value < 2:
        return False
    if value % 2 == 0:
        return value == 2
    divisor = 3
    while divisor * divisor <= value:
        if value % divisor == 0:
            return False
        divisor += 2
    return True


def mask_name(mask: int) -> str:
    """Return a stable feature-subset label."""
    selected = [block for index, block in enumerate(BLOCKS) if mask & (1 << index)]
    return "+".join(selected) if selected else "baseline"


def _load_jsonl(path: Path) -> list[dict[str, object]]:
    with path.open(encoding="utf-8") as handle:
        return [json.loads(line) for line in handle]


def _validate_identities(inputs: InputPaths) -> None:
    for name, expected in IDENTITIES.items():
        path = getattr(inputs, name)
        if file_identity(path) != expected:
            raise ArithmeticError(f"{name} input identity mismatch")


def _reconcile_atlas(inputs: InputPaths, population: Sequence[dict[str, object]]) -> None:
    """Verify every selected population record against the pinned atlas."""
    embedded = {
        (int(item["record"]["n"]), int(item["record"]["u"]), str(item["record"]["necklace"])): item["record"]
        for item in population
    }
    if len(embedded) != IDENTITIES["population"][1]:
        raise ArithmeticError("replica population contains duplicate necklaces")
    found: set[tuple[int, int, str]] = set()
    with inputs.atlas.open(encoding="utf-8") as handle:
        for line in handle:
            record = json.loads(line)
            key = (int(record["n"]), int(record["u"]), str(record["necklace"]))
            if key in embedded:
                if record != embedded[key]:
                    raise ArithmeticError("embedded population atlas record mismatch")
                found.add(key)
    if found != set(embedded):
        raise ArithmeticError("selected population is absent from atlas")


def _reconcile_frontier(inputs: InputPaths, population: Sequence[dict[str, object]]) -> None:
    """Verify every selected population coordinate against the pinned frontier."""
    frontier_coordinates = {
        (
            int(item["n"]),
            int(item["u"]),
            json.dumps(item["coordinates"], sort_keys=True, separators=(",", ":")),
        )
        for item in _load_jsonl(inputs.frontier)
        if item["stratum"] == "all"
    }
    if len(frontier_coordinates) != 244:
        raise ArithmeticError("global frontier class count mismatch")
    for item in population:
        coordinate = (
            int(item["record"]["n"]),
            int(item["record"]["u"]),
            json.dumps(item["coordinates"], sort_keys=True, separators=(",", ":")),
        )
        if coordinate not in frontier_coordinates:
            raise ArithmeticError("population coordinate is absent from global frontier")


def _reconcile_roots(inputs: InputPaths, population: Sequence[dict[str, object]]) -> None:
    """Verify pinned roots against fresh reconstruction from the atlas records."""
    expected_roots = {}
    for item in population:
        for root in roots_from_atlas(item["record"]):
            expected_roots[root.identity] = root
    if len(expected_roots) != IDENTITIES["anchor_roots"][1]:
        raise ArithmeticError("selected root reconstruction count mismatch")
    seen_roots = set()
    for record in _load_jsonl(inputs.anchor_roots):
        identity = str(record["root_id"])
        root = expected_roots[identity]
        if (
            int(record["n"]),
            int(record["u"]),
            int(record["D"]),
            str(record["word"]),
            int(record["rho"]),
            int(record["residue"]),
        ) != (root.n, root.u, root.determinant, root.word, root.numerator, root.residue):
            raise ArithmeticError("anchored root does not reconcile")
        seen_roots.add(identity)
    if seen_roots != set(expected_roots):
        raise ArithmeticError("anchored root identities do not reconcile")


def _reconcile_population(inputs: InputPaths) -> list[dict[str, object]]:
    """Reconcile atlas, frontier, population, and selected-root stages."""
    population = _load_jsonl(inputs.population)
    _reconcile_atlas(inputs, population)
    _reconcile_frontier(inputs, population)
    _reconcile_roots(inputs, population)
    return population


def _load_moduli(path: Path) -> dict[tuple[int, int], list[dict[str, int]]]:
    by_row: dict[tuple[int, int], list[dict[str, int]]] = defaultdict(list)
    with path.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            record = {key: int(row[key]) for key in ("n", "u", "D", "M", "offset", "is_determinant")}
            by_row[(record["n"], record["u"])].append(record)
    if len(by_row) != 7 or any(len(records) != 5 for records in by_row.values()):
        raise ArithmeticError("nearby-modulus panel does not have seven rows of five")
    return by_row


def _pair_endpoints(
    anchor: dict[str, object], replica: dict[str, object], centered: dict[str, object]
) -> tuple[dict[str, object], dict[str, object]]:
    """Return the two fully typed endpoint records for one reconciled pair."""
    n, u = (int(anchor[key]) for key in ("n", "u"))
    determinant = 2**n - 3**u
    if (
        n,
        u,
        determinant,
        int(anchor["residue"]),
        str(anchor["reuse_class"]),
    ) != (
        int(replica["n"]),
        int(replica["u"]),
        int(replica["D"]),
        int(replica["residue"]),
        str(replica["reuse_class"]),
    ):
        raise ArithmeticError("replica and anchor pair context mismatch")
    replica_words = {str(replica["left_word"]), str(replica["right_word"])}
    if replica_words != {str(anchor["plus_word"]), str(anchor["minus_word"])}:
        raise ArithmeticError("replica and anchor pair words mismatch")
    _, _, threshold = row_parameters(n, u)
    critical = {role: critical_type_from_word(str(anchor[f"{role}_word"]), n, threshold) for role in ("plus", "minus")}
    cyclic = (
        int(replica["lcp"]),
        int(replica["lcs"]),
        int(replica["hamming_support"]),
        int(replica["support_runs"]),
        int(replica["difference_arc"]),
        int(replica["longest_common_cyclic_arc"]),
        int(replica["difference_period"]),
    )
    stats = centered["stats"]
    jet_carry = (
        int(anchor["jet_first_difference"]),
        int(stats["support"]),
        int(stats["degree"]),
        int(stats["span"]),
        int(stats["sign_changes"]),
        str(anchor["signed_pair_carry_sign"]),
        int(anchor["wrap_quotient"]),
    )
    core = str(anchor["signed_pair_carry_core_id"])
    result = []
    for role, partner in (("plus", "minus"), ("minus", "plus")):
        result.append(
            {
                "schema_version": SCHEMA_VERSION,
                "pair_id": int(anchor["pair_id"]),
                "role": role,
                "reuse_class": str(replica["reuse_class"]),
                "n": n,
                "u": u,
                "D": determinant,
                "rho": int(centered[f"{role}_rho"]),
                "critical": (critical[role], critical[partner]),
                "cyclic": cyclic,
                "jet_carry": jet_carry,
                "core": core,
            }
        )
    return result[0], result[1]


def _reconcile_pairs(
    inputs: InputPaths,
    endpoint_out: TextIO,
    event_out: TextIO,
    checkpoint_path: Path,
    command: str,
    session_name: str,
    out: TextIO,
) -> list[dict[str, object]]:
    replicas = {int(record["pair_id"]): record for record in _load_jsonl(inputs.replica_pairs)}
    if len(replicas) != IDENTITIES["replica_pairs"][1]:
        raise ArithmeticError("replica pair identifiers are not unique")
    endpoints = []
    last_report = time.monotonic()
    with inputs.anchor_pairs.open(encoding="utf-8") as handle:
        for processed, line in enumerate(handle, start=1):
            anchor = json.loads(line)
            centered = centered_pair_data(anchor)
            for endpoint in _pair_endpoints(anchor, replicas[int(anchor["pair_id"])], centered):
                endpoints.append(endpoint)
                _write_json_line(endpoint_out, endpoint)
            endpoint_out.flush()
            now = time.monotonic()
            if processed % 250 == 0 or now - last_report >= 2:
                checkpoint(
                    checkpoint_path,
                    status="running",
                    phase="reconcile_pairs",
                    processed_pairs=processed,
                    endpoints=len(endpoints),
                    panels=0,
                    command=command,
                    session_name=session_name,
                )
                _write_json_line(
                    event_out,
                    {"event": "pair_progress", "time": time.time(), "pairs": processed, "endpoints": len(endpoints)},
                )
                event_out.flush()
                print(f"[progress] pairs={processed}/3622 endpoints={len(endpoints)}/7244", file=out, flush=True)
                last_report = now
    if len(endpoints) != 7_244:
        raise ArithmeticError("endpoint population count mismatch")
    return endpoints


def _affine_label_checks(
    records: Sequence[dict[str, object]], mask: int, expected: dict[str, object], modulus: int
) -> int:
    units = [value for value in range(2, min(modulus, 20)) if math.gcd(value, modulus) == 1]
    maps = ((1, 1), (units[0], 0), (units[-1], modulus // 2))
    verified = 0
    original = [int(record["outcome"]) for record in records]
    for multiplier, offset in maps:
        transformed = [
            {**record, "outcome": (multiplier * original[index] + offset) % modulus}
            for index, record in enumerate(records)
        ]
        metrics = conditional_metrics(build_cells(transformed, mask))
        for key in ("collision", "cell_size_hist", "joint_count_hist"):
            if metrics[key] != expected[key]:
                raise ArithmeticError("affine target-label invariance failed")
        verified += 1
    return verified


def _shifted_values(records: Sequence[dict[str, object]], block_index: int) -> list[object]:
    values: list[object] = [None] * len(records)
    strata = sorted({(record["role"], record["reuse_class"]) for record in records})
    for role, reuse_class in strata:
        indices = [
            index
            for index, record in enumerate(records)
            if (record["role"], record["reuse_class"]) == (role, reuse_class)
        ]
        shift = (2 * block_index + 1) % len(indices)
        for position, index in enumerate(indices):
            values[index] = records[indices[(position - shift) % len(indices)]][BLOCKS[block_index]]
    if any(value is None for value in values):
        raise ArithmeticError("shifted feature assignment is incomplete")
    return values


def _panel_context(row: dict[str, int], records: Sequence[dict[str, object]]) -> dict[str, object]:
    determinant = int(row["D"])
    return {
        "schema_version": SCHEMA_VERSION,
        "n": int(row["n"]),
        "u": int(row["u"]),
        "D": determinant,
        "M": int(row["M"]),
        "offset": int(row["offset"]),
        "is_determinant": int(row["is_determinant"]),
        "D_prime": int(is_prime(determinant)),
        "records": len(records),
    }


def _analyze_panel(
    *,
    row: dict[str, int],
    base_records: Sequence[dict[str, object]],
    cell_out: TextIO,
) -> tuple[list[dict[str, object]], list[dict[str, object]], list[dict[str, object]], list[dict[str, object]]]:
    modulus = int(row["M"])
    records = [{**record, "outcome": int(record["rho"]) % modulus} for record in base_records]
    context = _panel_context(row, records)
    subset_rows = []
    subset_metrics: dict[int, dict[str, object]] = {}
    for mask in range(16):
        cells = build_cells(records, mask)
        metrics = conditional_metrics(cells)
        subset_metrics[mask] = metrics
        label_checks = _affine_label_checks(records, mask, metrics, modulus)
        subset_rows.append(
            {
                **context,
                "mask": mask,
                "subset": mask_name(mask),
                **{key: metrics[key] for key in metrics if key not in {"cell_size_hist", "joint_count_hist"}},
                "cell_size_hist": json.dumps(metrics["cell_size_hist"], separators=(",", ":")),
                "joint_count_hist": json.dumps(metrics["joint_count_hist"], separators=(",", ":")),
                "label_bijections_verified": label_checks,
            }
        )
        for cell_number, (key, counts) in enumerate(sorted(cells.items(), key=lambda item: repr(item[0])), start=1):
            _write_json_line(
                cell_out,
                {
                    **context,
                    "mask": mask,
                    "subset": mask_name(mask),
                    "cell_number": cell_number,
                    "cell_key": key,
                    "cell_size": sum(counts.values()),
                    "residue_counts": dict(sorted(counts.items())),
                },
            )
        cell_out.flush()

    order_rows = []
    block_increments: dict[str, list[tuple[int, float]]] = defaultdict(list)
    for order_number, order in enumerate(itertools.permutations(range(4)), start=1):
        mask = 0
        previous = subset_metrics[0]
        for step, block_index in enumerate(order, start=1):
            mask |= 1 << block_index
            current = subset_metrics[mask]
            collision_gain = int(previous["collision"]) - int(current["collision"])
            entropy_gain = float(previous["entropy_bits"]) - float(current["entropy_bits"])
            block = BLOCKS[block_index]
            block_increments[block].append((collision_gain, entropy_gain))
            order_rows.append(
                {
                    **context,
                    "order_number": order_number,
                    "order": ">".join(BLOCKS[index] for index in order),
                    "step": step,
                    "block": block,
                    "mask": mask,
                    "collision_gain": collision_gain,
                    "entropy_gain_bits": entropy_gain,
                }
            )
            previous = current

    primary_order = tuple(range(4))
    primary_masks = PRIMARY_MASKS
    primary_rows = []
    previous = subset_metrics[0]
    for step, mask in enumerate(primary_masks):
        current = subset_metrics[mask]
        block = "baseline" if step == 0 else BLOCKS[primary_order[step - 1]]
        primary_rows.append(
            {
                **context,
                "step": step,
                "block": block,
                "mask": mask,
                "subset": mask_name(mask),
                "collision": current["collision"],
                "collision_gain": 0 if step == 0 else int(previous["collision"]) - int(current["collision"]),
                "entropy_bits": current["entropy_bits"],
                "entropy_gain_bits": 0.0
                if step == 0
                else float(previous["entropy_bits"]) - float(current["entropy_bits"]),
                "cells": current["cells"],
                "singleton_cells": current["singleton_cells"],
                "maximum_cell": current["maximum_cell"],
                "maximum_conditional_fiber": current["maximum_conditional_fiber"],
                "zero_count": current["zero_count"],
                "maximum_zero_cell": current["maximum_zero_cell"],
            }
        )
        previous = current

    control_rows = []
    base = subset_metrics[0]
    for block_index, block in enumerate(BLOCKS):
        observed = subset_metrics[1 << block_index]
        shifted = conditional_metrics(
            build_cells(records, 1 << block_index, override=(block_index, _shifted_values(records, block_index)))
        )
        observed_gain = int(base["collision"]) - int(observed["collision"])
        shifted_gain = int(base["collision"]) - int(shifted["collision"])
        control_rows.append(
            {
                **context,
                "block": block,
                "observed_collision_gain": observed_gain,
                "shifted_collision_gain": shifted_gain,
                "excess_collision_gain": observed_gain - shifted_gain,
                "observed_entropy_gain_bits": float(base["entropy_bits"]) - float(observed["entropy_bits"]),
                "shifted_entropy_gain_bits": float(base["entropy_bits"]) - float(shifted["entropy_bits"]),
                "observed_cells": observed["cells"],
                "shifted_cells": shifted["cells"],
                "observed_singletons": observed["singleton_cells"],
                "shifted_singletons": shifted["singleton_cells"],
            }
        )

    block_rows = []
    control_by_block = {row["block"]: row for row in control_rows}
    for block in BLOCKS:
        collision_values = [value[0] for value in block_increments[block]]
        entropy_values = [value[1] for value in block_increments[block]]
        block_rows.append(
            {
                **context,
                "block": block,
                "orders": len(collision_values),
                "collision_gain_min": min(collision_values),
                "collision_gain_max": max(collision_values),
                "collision_gain_sum": sum(collision_values),
                "collision_gain_mean": sum(collision_values) / len(collision_values),
                "entropy_gain_min_bits": min(entropy_values),
                "entropy_gain_max_bits": max(entropy_values),
                "entropy_gain_mean_bits": sum(entropy_values) / len(entropy_values),
                "univariate_excess_collision_gain": control_by_block[block]["excess_collision_gain"],
            }
        )
    return subset_rows, primary_rows, order_rows, block_rows + control_rows


def _write_csv(path: Path, rows: Sequence[dict[str, object]]) -> None:
    if not rows:
        raise ArithmeticError(f"no rows for {path}")
    with path.open("x", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=tuple(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def _summary_text(
    *,
    status: str,
    inputs: InputPaths,
    endpoints: int,
    panels: int,
    command: str,
    session_name: str,
    paths: OutputPaths,
) -> str:
    input_lines = "\n".join(
        f"- `{getattr(inputs, name)}` — SHA-256 `{identity[0]}`, {identity[1]} physical lines"
        for name, identity in IDENTITIES.items()
    )
    return f"""# EIS Conditional Information 01 — Operational Manifest

Status: {status}

## Exact Domain

- collision pairs: 3622
- oriented endpoints: {endpoints}
- row/modulus panels: {panels}
- feature subsets per panel: 16
- conditioning orders per panel: 24

## Inputs

{input_lines}

## Execution

- session: `{session_name}`
- command: `{command}`

## Artifacts

- endpoints: `{paths.endpoints}`
- complete conditioning cells: `{paths.cells}`
- subset statistics: `{paths.subsets}`
- primary order: `{paths.primary}`
- all order increments: `{paths.orders}`
- block summaries: `{paths.blocks}`
- shifted controls: `{paths.controls}`
- events: `{paths.events}`
- checkpoint: `{paths.checkpoint}`

## Scope

This is exact finite postprocessing of pinned nonzero collision streams and
matched nearby moduli. It supplies no zero-fiber model, asymptotic entropy
bound, empirical result, theorem, or cycle exclusion.
"""


def run_probe(
    *,
    inputs: InputPaths,
    output_prefix: Path,
    session_name: str,
    command: str,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    """Run the pinned conditional-information postprocessor."""
    paths = output_paths(output_prefix)
    existing = [path for path in paths.all_paths() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite outputs: {existing}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    status = "running"
    processed_pairs = 0
    endpoints: list[dict[str, object]] = []
    panels = 0
    print("[start] validating pinned inputs", file=out, flush=True)
    with (
        paths.endpoints.open("x", encoding="utf-8") as endpoint_out,
        paths.cells.open("x", encoding="utf-8") as cell_out,
        paths.events.open("x", encoding="utf-8") as event_out,
    ):
        try:
            _write_json_line(event_out, {"event": "start", "time": time.time(), "command": command})
            event_out.flush()
            _validate_identities(inputs)
            _reconcile_population(inputs)
            moduli = _load_moduli(inputs.moduli)
            endpoints = _reconcile_pairs(
                inputs,
                endpoint_out,
                event_out,
                paths.checkpoint,
                command,
                session_name,
                out,
            )
            processed_pairs = 3_622
            endpoints_by_row: dict[tuple[int, int], list[dict[str, object]]] = defaultdict(list)
            for endpoint in endpoints:
                endpoints_by_row[(int(endpoint["n"]), int(endpoint["u"]))].append(endpoint)

            subset_rows: list[dict[str, object]] = []
            primary_rows: list[dict[str, object]] = []
            order_rows: list[dict[str, object]] = []
            mixed_rows: list[dict[str, object]] = []
            for row_key in sorted(moduli):
                base_records = sorted(endpoints_by_row[row_key], key=lambda record: (record["role"], record["pair_id"]))
                for modulus_row in sorted(moduli[row_key], key=lambda record: record["M"]):
                    subsets, primary, orders, mixed = _analyze_panel(
                        row=modulus_row, base_records=base_records, cell_out=cell_out
                    )
                    subset_rows.extend(subsets)
                    primary_rows.extend(primary)
                    order_rows.extend(orders)
                    mixed_rows.extend(mixed)
                    panels += 1
                    checkpoint(
                        paths.checkpoint,
                        status="running",
                        phase="panels",
                        processed_pairs=processed_pairs,
                        endpoints=len(endpoints),
                        panels=panels,
                        command=command,
                        session_name=session_name,
                    )
                    print(f"[progress] panels={panels}/35 row={row_key} M={modulus_row['M']}", file=out, flush=True)

            block_rows = [row for row in mixed_rows if "orders" in row]
            control_rows = [row for row in mixed_rows if "observed_collision_gain" in row]
            _write_csv(paths.subsets, subset_rows)
            _write_csv(paths.primary, primary_rows)
            _write_csv(paths.orders, order_rows)
            _write_csv(paths.blocks, block_rows)
            _write_csv(paths.controls, control_rows)
            status = "complete"
            _write_json_line(
                event_out,
                {
                    "event": "complete",
                    "time": time.time(),
                    "pairs": processed_pairs,
                    "endpoints": len(endpoints),
                    "panels": panels,
                },
            )
            event_out.flush()
            checkpoint(
                paths.checkpoint,
                status=status,
                phase="complete",
                processed_pairs=processed_pairs,
                endpoints=len(endpoints),
                panels=panels,
                command=command,
                session_name=session_name,
            )
        except BaseException as error:
            status = "failed"
            _write_json_line(event_out, {"event": "failure", "time": time.time(), "error": repr(error)})
            event_out.flush()
            checkpoint(
                paths.checkpoint,
                status=status,
                phase="failed",
                processed_pairs=processed_pairs,
                endpoints=len(endpoints),
                panels=panels,
                command=command,
                session_name=session_name,
            )
            raise
    paths.summary.write_text(
        _summary_text(
            status=status,
            inputs=inputs,
            endpoints=len(endpoints),
            panels=panels,
            command=command,
            session_name=session_name,
            paths=paths,
        ),
        encoding="utf-8",
    )
    print(f"[complete] pairs={processed_pairs} endpoints={len(endpoints)} panels={panels}", file=out, flush=True)
    return {"status": status, "pairs": processed_pairs, "endpoints": len(endpoints), "panels": panels}


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line parser."""
    parser = argparse.ArgumentParser(description=__doc__)
    for name in IDENTITIES:
        parser.add_argument(f"--{name.replace('_', '-')}", dest=name, type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--session-name", default="eis_condinfo_01")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the command-line probe."""
    args = build_parser().parse_args(argv)
    inputs = InputPaths(**{name: getattr(args, name) for name in IDENTITIES})
    run_probe(
        inputs=inputs,
        output_prefix=args.output_prefix,
        session_name=args.session_name,
        command=" ".join(sys.argv),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
