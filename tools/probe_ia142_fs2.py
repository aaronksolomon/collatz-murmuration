#!/usr/bin/env python3
"""Audit a frozen structural-block lattice on repeated endpoint fibers."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import shlex
import signal
import sys
import time
from collections import Counter
from collections.abc import Iterable
from dataclasses import dataclass, field
from pathlib import Path
from typing import TextIO

SCHEMA_VERSION = "ia14.2-fs2-v1"
PINNED_INPUT_SHA256 = "ae96a171ae9d8433b125ddebf8daee0077985284cfad7edb86d6d880f34ecb9e"
BLOCK_CODES = ("P", "B", "M", "H", "A", "R", "E", "S", "T", "V")
POSITIVE_ROW = (27, 17, 10)


@dataclass(frozen=True, slots=True)
class RowExpectation:
    denominator: int
    pairs: int
    repeated_fibers: int
    comparable_fibers: int


EXPECTED_PANEL = {
    (21, 13, 8): RowExpectation(502_829, 2, 2, 0),
    (27, 17, 10): RowExpectation(5_077_565, 5_142, 5_092, 1_298),
    (29, 18, 11): RowExpectation(149_450_423, 117, 117, 0),
}

CARRIER_FIELDS = (
    "schema_version",
    "mask",
    "blocks",
    "block_count",
    "fibers",
    "positive_fibers",
    "negative_fibers",
    "carrier_cells",
    "compression",
    "singleton_cells",
    "nonsingleton_cells",
    "members_in_nonsingleton_cells",
    "maximum_cell_size",
    "alias",
    "classification",
)
ALIAS_FIELDS = (
    "schema_version",
    "mask",
    "blocks",
    "negative_residue",
    "positive_residue",
    "negative_label",
    "positive_label",
)
MINIMAL_FIELDS = CARRIER_FIELDS + ("minimal_kind",)
ROW_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "denominator",
    "pairs",
    "repeated_fibers",
    "comparable_pairs",
    "comparable_fibers",
    "control_type",
)


@dataclass(slots=True)
class Fiber:
    residue: int
    denominator: int
    expected_size: int
    members: dict[str, tuple[int, tuple[int, ...]]] = field(default_factory=dict)
    pairs: list[dict[str, object]] = field(default_factory=list)
    label: int = 0


@dataclass(frozen=True, slots=True)
class FiberFeatures:
    residue: int
    label: int
    blocks: dict[str, object]


@dataclass(frozen=True, slots=True)
class CarrierResult:
    mask: int
    blocks: tuple[str, ...]
    fibers: int
    positive_fibers: int
    negative_fibers: int
    carrier_cells: int
    compression: int
    singleton_cells: int
    nonsingleton_cells: int
    members_in_nonsingleton_cells: int
    maximum_cell_size: int
    alias: tuple[int, int] | None
    classification: str

    def csv_record(self) -> dict[str, object]:
        return {
            "schema_version": SCHEMA_VERSION,
            "mask": self.mask,
            "blocks": "".join(self.blocks) or "empty",
            "block_count": len(self.blocks),
            "fibers": self.fibers,
            "positive_fibers": self.positive_fibers,
            "negative_fibers": self.negative_fibers,
            "carrier_cells": self.carrier_cells,
            "compression": self.compression,
            "singleton_cells": self.singleton_cells,
            "nonsingleton_cells": self.nonsingleton_cells,
            "members_in_nonsingleton_cells": self.members_in_nonsingleton_cells,
            "maximum_cell_size": self.maximum_cell_size,
            "alias": int(self.alias is not None),
            "classification": self.classification,
        }


@dataclass(frozen=True, slots=True)
class OutputPaths:
    carriers: Path
    aliases: Path
    minimal: Path
    cells: Path
    rows: Path
    events: Path
    failures: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return (self.carriers, self.aliases, self.minimal, self.cells, self.rows, self.events, self.failures)

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


@dataclass(slots=True)
class DeferredSignal:
    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


class ProbeStopped(RuntimeError):
    """Raised after a cooperative signal or wall stop."""


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        carriers=prefix.with_name(prefix.name + "-carriers.csv"),
        aliases=prefix.with_name(prefix.name + "-aliases.csv"),
        minimal=prefix.with_name(prefix.name + "-minimal.csv"),
        cells=prefix.with_name(prefix.name + "-cells.jsonl"),
        rows=prefix.with_name(prefix.name + "-rows.csv"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        failures=prefix.with_name(prefix.name + "-failures.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _json_tuple(value: str, *, field_name: str) -> tuple[int, ...]:
    parsed = json.loads(value)
    if not isinstance(parsed, list) or not all(isinstance(item, int) for item in parsed):
        raise ValueError(f"{field_name} is not an integer list")
    return tuple(parsed)


def coordinatewise_comparable(left: tuple[int, ...], right: tuple[int, ...]) -> bool:
    """Return whether two distinct bridge profiles are coordinatewise nested."""
    if len(left) != len(right) or left == right:
        return False
    return all(a <= b for a, b in zip(left, right, strict=True)) or all(
        b <= a for a, b in zip(left, right, strict=True)
    )


def _pair_features(record: dict[str, str]) -> dict[str, object]:
    return {
        "rank": int(record["rank"]),
        "edit_support": _json_tuple(record["edit_support"], field_name="edit_support"),
        "response_scalars": (
            int(record["response_character_quotient"]),
            record["response_sign_pattern"],
            int(record["response_support_size"]),
            int(record["response_cyclic_span"]),
            int(record["response_l1"]),
            int(record["response_linf"]),
        ),
        "tree_seam": (
            int(record["least_standard_node_depth"]),
            int(record["least_standard_left_child_length"]),
            int(record["least_standard_right_child_length"]),
            int(record["least_standard_seam_location"]),
            len(_json_tuple(record["least_standard_left_support"], field_name="least_standard_left_support")),
            len(_json_tuple(record["least_standard_right_support"], field_name="least_standard_right_support")),
        ),
        "integral_response": _json_tuple(record["integral_response"], field_name="integral_response"),
    }


def load_fibers(  # noqa: C901, PLR0912, PLR0915
    path: Path,
    *,
    expected_sha256: str,
    expected_panel: dict[tuple[int, int, int], RowExpectation],
    positive_row: tuple[int, int, int],
) -> tuple[
    dict[int, Fiber],
    dict[tuple[int, int, int], dict[str, int]],
    str,
]:
    """Load, independently validate, and aggregate the pinned pair catalog."""
    digest = _sha256(path)
    if digest != expected_sha256:
        raise ValueError("pair catalog SHA-256 mismatch")
    required = {
        "n",
        "u",
        "z",
        "denominator",
        "fixed_residue",
        "fiber_size",
        "left_member_key",
        "right_member_key",
        "left_height",
        "right_height",
        "left_bridge",
        "right_bridge",
        "rank",
        "edit_support",
        "comparable",
        "response_character_quotient",
        "response_sign_pattern",
        "response_support_size",
        "response_cyclic_span",
        "response_l1",
        "response_linf",
        "least_standard_node_depth",
        "least_standard_left_child_length",
        "least_standard_right_child_length",
        "least_standard_seam_location",
        "least_standard_left_support",
        "least_standard_right_support",
        "integral_response",
        "validation_ok",
    }
    all_fibers: dict[tuple[int, int, int], dict[int, Fiber]] = {key: {} for key in expected_panel}
    row_stats = {
        key: {"pairs": 0, "comparable_pairs": 0, "comparable_fibers": 0}
        for key in expected_panel
    }
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None or not required.issubset(reader.fieldnames):
            raise ValueError("pair catalog schema is missing FS-2 fields")
        for record in reader:
            key = (int(record["n"]), int(record["u"]), int(record["z"]))
            if key not in all_fibers:
                raise ValueError(f"unexpected row in pair catalog: {key}")
            if record["validation_ok"] != "1":
                raise ArithmeticError("pair catalog contains a failed validation record")
            denominator = int(record["denominator"])
            if denominator != expected_panel[key].denominator:
                raise ArithmeticError("catalog denominator mismatch")
            residue = int(record["fixed_residue"])
            size = int(record["fiber_size"])
            fibers = all_fibers[key]
            fiber = fibers.setdefault(residue, Fiber(residue, denominator, size))
            if fiber.expected_size != size:
                raise ArithmeticError("inconsistent fiber size")
            left = _json_tuple(record["left_bridge"], field_name="left_bridge")
            right = _json_tuple(record["right_bridge"], field_name="right_bridge")
            if len(left) != key[1] + 1 or len(right) != key[1] + 1:
                raise ArithmeticError("bridge length mismatch")
            comparable = coordinatewise_comparable(left, right)
            if comparable != (record["comparable"] == "1"):
                raise ArithmeticError("catalog comparable flag disagrees with bridge containment")
            fiber.members[record["left_member_key"]] = (int(record["left_height"]), left)
            fiber.members[record["right_member_key"]] = (int(record["right_height"]), right)
            fiber.pairs.append(_pair_features(record))
            fiber.label |= int(comparable)
            row_stats[key]["pairs"] += 1
            row_stats[key]["comparable_pairs"] += int(comparable)
    for key, expectation in expected_panel.items():
        fibers = all_fibers[key]
        for fiber in fibers.values():
            if len(fiber.members) != fiber.expected_size:
                raise ArithmeticError("reconstructed member count disagrees with fiber size")
            expected_pairs = fiber.expected_size * (fiber.expected_size - 1) // 2
            if len(fiber.pairs) != expected_pairs:
                raise ArithmeticError("fiber pair catalog is incomplete")
        row_stats[key]["comparable_fibers"] = sum(fiber.label for fiber in fibers.values())
        actual = (
            row_stats[key]["pairs"],
            len(fibers),
            row_stats[key]["comparable_fibers"],
        )
        expected = (expectation.pairs, expectation.repeated_fibers, expectation.comparable_fibers)
        if actual != expected:
            raise ValueError(f"exact row gate failed for {key}: actual={actual}, expected={expected}")
    return all_fibers[positive_row], row_stats, digest


def build_features(fibers: dict[int, Fiber]) -> list[FiberFeatures]:
    """Construct exactly the ten preregistered carrier blocks."""
    features: list[FiberFeatures] = []
    for residue, fiber in sorted(fibers.items()):
        members = tuple(fiber.members.values())
        member_bridges = tuple(sorted(bridge for _height, bridge in members))
        heights = tuple(sorted(height for height, _bridge in members))
        member_shape = tuple(
            sorted(
                (
                    sum(bridge),
                    max(bridge),
                    sum(value > 0 for value in bridge),
                    sum(abs(right - left) for left, right in zip(bridge, bridge[1:])),
                )
                for _height, bridge in members
            )
        )
        blocks: dict[str, object] = {
            "P": residue,
            "B": member_bridges,
            "M": fiber.expected_size,
            "H": heights,
            "A": member_shape,
            "R": tuple(sorted(int(pair["rank"]) for pair in fiber.pairs)),
            "E": tuple(sorted(pair["edit_support"] for pair in fiber.pairs)),
            "S": tuple(sorted(pair["response_scalars"] for pair in fiber.pairs)),
            "T": tuple(sorted(pair["tree_seam"] for pair in fiber.pairs)),
            "V": tuple(sorted(pair["integral_response"] for pair in fiber.pairs)),
        }
        if tuple(blocks) != BLOCK_CODES:
            raise ArithmeticError("feature block order changed")
        features.append(FiberFeatures(residue=residue, label=fiber.label, blocks=blocks))
    return features


def blocks_for_mask(mask: int) -> tuple[str, ...]:
    if not 0 <= mask < 1 << len(BLOCK_CODES):
        raise ValueError("carrier mask is outside the frozen lattice")
    return tuple(code for index, code in enumerate(BLOCK_CODES) if mask & (1 << index))


def carrier_key(feature: FiberFeatures, blocks: tuple[str, ...]) -> tuple[object, ...]:
    return tuple(feature.blocks[block] for block in blocks)


def evaluate_carrier(features: list[FiberFeatures], mask: int) -> CarrierResult:
    """Evaluate one exact carrier partition and its first mixed-label cell."""
    blocks = blocks_for_mask(mask)
    groups: dict[tuple[object, ...], dict[int, list[int]]] = {}
    for feature in features:
        labels = groups.setdefault(carrier_key(feature, blocks), {0: [], 1: []})
        labels[feature.label].append(feature.residue)
    alias_candidates = [
        (min(labels[0]), min(labels[1]))
        for labels in groups.values()
        if labels[0] and labels[1]
    ]
    alias = min(alias_candidates) if alias_candidates else None
    cell_sizes = [len(labels[0]) + len(labels[1]) for labels in groups.values()]
    singleton_cells = sum(size == 1 for size in cell_sizes)
    nonsingleton_cells = len(cell_sizes) - singleton_cells
    members_in_nonsingletons = sum(size for size in cell_sizes if size > 1)
    if alias is not None:
        classification = "alias"
    elif "P" in blocks:
        classification = "target_identifier"
    elif "B" in blocks:
        classification = "member_reconstructive"
    elif len(groups) == len(features):
        classification = "injective_fingerprint"
    else:
        classification = "proper_finite_factorization"
    positives = sum(feature.label for feature in features)
    return CarrierResult(
        mask=mask,
        blocks=blocks,
        fibers=len(features),
        positive_fibers=positives,
        negative_fibers=len(features) - positives,
        carrier_cells=len(groups),
        compression=len(features) - len(groups),
        singleton_cells=singleton_cells,
        nonsingleton_cells=nonsingleton_cells,
        members_in_nonsingleton_cells=members_in_nonsingletons,
        maximum_cell_size=max(cell_sizes),
        alias=alias,
        classification=classification,
    )


def minimal_sufficient(results: list[CarrierResult]) -> list[CarrierResult]:
    """Return inclusion-minimal no-alias carriers using lattice monotonicity."""
    sufficient = {result.mask for result in results if result.alias is None}
    minimal: list[CarrierResult] = []
    for result in results:
        if result.mask not in sufficient:
            continue
        immediate_sufficient = any(
            result.mask & (1 << bit) and result.mask ^ (1 << bit) in sufficient
            for bit in range(len(BLOCK_CODES))
        )
        if not immediate_sufficient:
            minimal.append(result)
    return minimal


def complete_cells(features: list[FiberFeatures], result: CarrierResult) -> list[dict[str, object]]:
    """Return every decoded carrier cell for a minimal finite factor."""
    groups: dict[tuple[object, ...], list[FiberFeatures]] = {}
    for feature in features:
        groups.setdefault(carrier_key(feature, result.blocks), []).append(feature)
    cells: list[dict[str, object]] = []
    for key, members in sorted(groups.items(), key=lambda item: min(member.residue for member in item[1])):
        labels = {member.label for member in members}
        if len(labels) != 1:
            raise ArithmeticError("sufficient carrier cell has mixed labels")
        cells.append(
            {
                "schema_version": SCHEMA_VERSION,
                "mask": result.mask,
                "blocks": "".join(result.blocks),
                "key": key,
                "label": next(iter(labels)),
                "residues": sorted(member.residue for member in members),
            }
        )
    return cells


def _write_jsonl(handle: TextIO, record: dict[str, object]) -> None:
    handle.write(json.dumps(record, sort_keys=True, separators=(",", ":")) + "\n")


def _write_atomic(path: Path, value: dict[str, object] | str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    if isinstance(value, str):
        temporary.write_text(value, encoding="utf-8")
    else:
        temporary.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _flush(*handles: TextIO) -> None:
    for handle in handles:
        handle.flush()
        os.fsync(handle.fileno())


def _summary_text(state: dict[str, object], paths: OutputPaths) -> str:
    return f"""# IA14.2 FS-2 Structural-Block Audit 01 — Operational Manifest

Status: {state['status']}

Exact domain: all repeated endpoint fibers in the pinned CTF pair catalog;
the frozen ten-block lattice is evaluated on the $5,092$ repeated fibers at
$(n,u,z)=(27,17,10)$.

- source SHA-256: `{state['input_sha256']}`
- fibers: {state['fibers']}
- positive / negative fibers: {state['positive_fibers']} / {state['negative_fibers']}
- carriers completed: {state['carriers_completed']} / 1024
- classification counts: `{state['classification_counts']}`
- minimal sufficient carriers: `{state['minimal_sufficient']}`
- minimal proper finite factors: `{state['minimal_proper']}`
- disposition: `{state['disposition']}`
- carriers: `{paths.carriers}`
- aliases: `{paths.aliases}`
- minimal carriers: `{paths.minimal}`
- complete minimal-factor cells: `{paths.cells}`
- row controls: `{paths.rows}`
- events: `{paths.events}`
- failures: `{paths.failures}`
- checkpoint: `{paths.checkpoint}`
- command: `{state['command']}`
- session: `{state['session_name']}`
- log: `{state['log_path']}`

Scope: registered reproduction after an outcome-exposing implementation
preflight; exact only for the frozen ten-block lattice conditional on repeated
fibers on the pinned row. No row-stable carrier, canonical-zero exclusion, or
complexity lower bound follows.
"""


def run_probe(  # noqa: C901, PLR0915
    *,
    input_path: Path,
    expected_input_sha256: str,
    expected_panel: dict[tuple[int, int, int], RowExpectation],
    positive_row: tuple[int, int, int],
    output_prefix: Path,
    checkpoint_every: int,
    heartbeat_seconds: float,
    wall_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    """Run the frozen 1,024-carrier structural-block lattice audit."""
    if checkpoint_every < 1 or not 0 < heartbeat_seconds <= 3 or wall_seconds <= 0:
        raise ValueError("invalid checkpoint, heartbeat, or wall setting")
    paths = output_paths(output_prefix)
    for path in paths.all_paths():
        if path.exists() or path.with_suffix(path.suffix + ".tmp").exists():
            raise FileExistsError(f"refusing to overwrite {path}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    state: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running / partial",
        "input_path": str(input_path),
        "input_sha256": "pending",
        "fibers": 0,
        "positive_fibers": 0,
        "negative_fibers": 0,
        "carriers_completed": 0,
        "classification_counts": {},
        "minimal_sufficient": [],
        "minimal_proper": [],
        "disposition": "running",
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
    }
    deferred = DeferredSignal()
    previous_handlers = {
        signum: signal.signal(signum, deferred.request) for signum in (signal.SIGINT, signal.SIGTERM)
    }

    def guard() -> None:
        if deferred.signal_name is not None:
            raise ProbeStopped(deferred.signal_name)
        if time.monotonic() - started > wall_seconds:
            raise ProbeStopped("wall_ceiling")

    def checkpoint() -> None:
        state["elapsed_seconds"] = round(time.monotonic() - started, 6)
        _write_atomic(paths.checkpoint, state)
        _write_atomic(paths.summary, _summary_text(state, paths))

    try:
        with (
            paths.carriers.open("x", newline="", encoding="utf-8") as carriers_handle,
            paths.aliases.open("x", newline="", encoding="utf-8") as aliases_handle,
            paths.minimal.open("x", newline="", encoding="utf-8") as minimal_handle,
            paths.cells.open("x", encoding="utf-8") as cells_handle,
            paths.rows.open("x", newline="", encoding="utf-8") as rows_handle,
            paths.events.open("x", encoding="utf-8") as events_handle,
            paths.failures.open("x", encoding="utf-8") as failures_handle,
        ):
            carrier_writer = csv.DictWriter(carriers_handle, fieldnames=CARRIER_FIELDS)
            alias_writer = csv.DictWriter(aliases_handle, fieldnames=ALIAS_FIELDS)
            minimal_writer = csv.DictWriter(minimal_handle, fieldnames=MINIMAL_FIELDS)
            row_writer = csv.DictWriter(rows_handle, fieldnames=ROW_FIELDS)
            carrier_writer.writeheader()
            alias_writer.writeheader()
            minimal_writer.writeheader()
            row_writer.writeheader()
            _flush(
                carriers_handle,
                aliases_handle,
                minimal_handle,
                cells_handle,
                rows_handle,
                events_handle,
                failures_handle,
            )
            _write_jsonl(events_handle, {"event": "launch", "schema_version": SCHEMA_VERSION})
            _flush(events_handle)
            print("[launch] FS-2 structural-block lattice audit", file=out, flush=True)
            fibers, row_stats, digest = load_fibers(
                input_path,
                expected_sha256=expected_input_sha256,
                expected_panel=expected_panel,
                positive_row=positive_row,
            )
            state["input_sha256"] = digest
            for key in sorted(expected_panel):
                stats = row_stats[key]
                row_writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "n": key[0],
                        "u": key[1],
                        "z": key[2],
                        "denominator": expected_panel[key].denominator,
                        "pairs": stats["pairs"],
                        "repeated_fibers": expected_panel[key].repeated_fibers,
                        "comparable_pairs": stats["comparable_pairs"],
                        "comparable_fibers": stats["comparable_fibers"],
                        "control_type": "positive_descent" if key == positive_row else "constant_negative",
                    }
                )
            _flush(rows_handle)
            features = build_features(fibers)
            state["fibers"] = len(features)
            state["positive_fibers"] = sum(feature.label for feature in features)
            state["negative_fibers"] = len(features) - int(state["positive_fibers"])
            checkpoint()
            print(
                f"[domain] fibers={state['fibers']} positive={state['positive_fibers']} "
                f"negative={state['negative_fibers']}",
                file=out,
                flush=True,
            )

            results: list[CarrierResult] = []
            classifications: Counter[str] = Counter()
            last_progress = time.monotonic()
            for mask in range(1 << len(BLOCK_CODES)):
                guard()
                result = evaluate_carrier(features, mask)
                results.append(result)
                classifications[result.classification] += 1
                carrier_writer.writerow(result.csv_record())
                if result.alias is not None:
                    negative, positive = result.alias
                    alias_writer.writerow(
                        {
                            "schema_version": SCHEMA_VERSION,
                            "mask": mask,
                            "blocks": "".join(result.blocks) or "empty",
                            "negative_residue": negative,
                            "positive_residue": positive,
                            "negative_label": 0,
                            "positive_label": 1,
                        }
                    )
                state["carriers_completed"] = mask + 1
                state["classification_counts"] = dict(sorted(classifications.items()))
                now = time.monotonic()
                if (mask + 1) % checkpoint_every == 0 or now - last_progress >= heartbeat_seconds:
                    _flush(carriers_handle, aliases_handle)
                    checkpoint()
                    print(
                        f"[progress] carriers={mask + 1}/1024 classes={dict(classifications)}",
                        file=out,
                        flush=True,
                    )
                    last_progress = now

            minimal = minimal_sufficient(results)
            proper_minimal = [
                result for result in minimal if result.classification == "proper_finite_factorization"
            ]
            for result in minimal:
                record = result.csv_record()
                record["minimal_kind"] = (
                    "proper" if result.classification == "proper_finite_factorization" else "typed_control"
                )
                minimal_writer.writerow(record)
            _flush(minimal_handle)
            for result in proper_minimal:
                guard()
                for cell in complete_cells(features, result):
                    _write_jsonl(cells_handle, cell)
                _flush(cells_handle)
                _write_jsonl(
                    events_handle,
                    {
                        "event": "minimal_cells_complete",
                        "mask": result.mask,
                        "blocks": "".join(result.blocks),
                        "cells": result.carrier_cells,
                    },
                )
                _flush(events_handle)
            if results[0].classification != "alias":
                raise ArithmeticError("empty-carrier alias control failed")
            if results[1].classification != "target_identifier" or results[1].carrier_cells != len(features):
                raise ArithmeticError("phase identifier control failed")
            if results[2].classification != "member_reconstructive" or results[2].carrier_cells != len(features):
                raise ArithmeticError("member reconstruction control failed")
            state["minimal_sufficient"] = ["".join(result.blocks) for result in minimal]
            state["minimal_proper"] = ["".join(result.blocks) for result in proper_minimal]
            state["disposition"] = (
                "finite_structural_factorization" if proper_minimal else "reconstructive_only"
            )
            state["status"] = "complete"
            checkpoint()
            _write_jsonl(
                events_handle,
                {
                    "event": "complete",
                    "minimal_sufficient": state["minimal_sufficient"],
                    "minimal_proper": state["minimal_proper"],
                    "disposition": state["disposition"],
                    "elapsed_seconds": state["elapsed_seconds"],
                },
            )
            _flush(events_handle)
            print(
                f"[complete] carriers=1024 minimal={state['minimal_sufficient']} "
                f"proper={state['minimal_proper']} disposition={state['disposition']} "
                f"elapsed={state['elapsed_seconds']}s",
                file=out,
                flush=True,
            )
    except BaseException as error:
        state["status"] = "terminated / partial" if isinstance(error, ProbeStopped) else "failed / partial"
        state["error_type"] = type(error).__name__
        state["error_message"] = str(error)
        if paths.failures.exists():
            with paths.failures.open("a", encoding="utf-8") as handle:
                _write_jsonl(
                    handle,
                    {
                        "error_type": type(error).__name__,
                        "error_message": str(error),
                        "state": state,
                    },
                )
                _flush(handle)
        checkpoint()
        raise
    finally:
        for signum, handler in previous_handlers.items():
            signal.signal(signum, handler)
    return state


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-path", type=Path, required=True)
    parser.add_argument("--expected-input-sha256", default=PINNED_INPUT_SHA256)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=16)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--wall-seconds", type=float, default=300.0)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    return parser


def main(argv: Iterable[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    run_probe(
        input_path=args.input_path,
        expected_input_sha256=args.expected_input_sha256,
        expected_panel=EXPECTED_PANEL,
        positive_row=POSITIVE_ROW,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        heartbeat_seconds=args.heartbeat_seconds,
        wall_seconds=args.wall_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=shlex.join(sys.argv),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
