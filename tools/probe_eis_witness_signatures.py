#!/usr/bin/env python3
"""Classify exact zero-sum blocks in retained high-row EIS chain witnesses."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import signal
import sys
import time
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_eis_hirow_closure import (
    GapPoset,
    LocalContext,
    RowSpec,
    build_gap_poset,
    exact_prime_power,
    local_context,
)
from tools.probe_ia11_endpoint_audit import flat_endpoint, ideal_from_bridge

SCHEMA_VERSION = 1
EXPECTED_HASHES = {
    "EIS-hirow-01-witnesses.jsonl": "4ecc236624da4b065ef992f53edd9444dda0275d2036ebd86ef3ed664e3a3ee4",
    "EIS-hirow-02-witnesses.jsonl": "13aed31b74c7e1b184b46a95bb7ba398db2c794f17733f390b37316b3a67927f",
    "EIS-hirow-01-checkpoint.json": "4f4d163efa139ab79a05098b81e2c8f7972eb4df19ccadf269086afc26c2448c",
    "EIS-hirow-02-checkpoint.json": "427c67f278ca6715eaca5fcc38ddfa8fdac12893d70f45f11b32a848f5722740",
}

BLOCK_FIELDS = (
    "schema_version",
    "witness_id",
    "run_id",
    "source_line",
    "n",
    "u",
    "z",
    "prime_power",
    "chain_seed",
    "lower_position",
    "middle_position",
    "upper_position",
    "gap_count",
    "block_size",
    "component_count",
    "connected",
    "proper_zero_prefixes",
    "block_residue",
    "minimum_gap",
    "maximum_gap",
    "minimum_p",
    "maximum_p",
    "minimum_q",
    "maximum_q",
    "p_span",
    "q_span",
    "lower_p_boundary",
    "lower_q_boundary",
    "upper_p_boundary",
    "upper_q_boundary",
    "shape_digest",
    "step_digest",
    "residue_digest",
    "combined_digest",
)
GROUP_FIELDS = (
    "schema_version",
    "group_kind",
    "signature_digest",
    "prime_power",
    "member_count",
    "distinct_n_count",
    "cross_scale",
    "n_values",
    "rows",
    "block_sizes",
    "witness_ids",
    "signature",
)


@dataclass(frozen=True)
class OutputPaths:
    blocks: Path
    cells: Path
    groups: Path
    events: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return self.blocks, self.cells, self.groups, self.events

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


@dataclass(frozen=True)
class SignatureRecord:
    witness_id: str
    n: int
    u: int
    z: int
    prime_power: int
    block_size: int
    shape: tuple[tuple[int, int], ...]
    residue: tuple[int, ...]
    shape_digest: str
    residue_digest: str
    combined_digest: str


@dataclass
class DeferredSignal:
    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        blocks=prefix.with_name(prefix.name + "-blocks.csv"),
        cells=prefix.with_name(prefix.name + "-cells.jsonl"),
        groups=prefix.with_name(prefix.name + "-groups.csv"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def canonical_json(value: object) -> str:
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def signature_digest(value: object) -> str:
    return hashlib.sha256(canonical_json(value).encode()).hexdigest()


def frobenius_coordinate(gap: int, *, u: int, z: int) -> tuple[int, int]:
    p_value = (-gap * pow(u, -1, z)) % z
    if p_value == 0:
        raise ArithmeticError("gap has zero Frobenius p-coordinate")
    numerator = u * z - gap - p_value * u
    if numerator % z:
        raise ArithmeticError("Frobenius coordinate is not integral")
    q_value = numerator // z
    if not (1 <= p_value < z and 1 <= q_value < u):
        raise ArithmeticError("Frobenius coordinate is outside the strict triangle")
    if gap != u * z - p_value * u - q_value * z:
        raise ArithmeticError("Frobenius coordinate reconstruction failed")
    return p_value, q_value


def component_count(cells: Sequence[int], *, u: int, z: int) -> int:
    remaining = set(cells)
    count = 0
    while remaining:
        count += 1
        stack = [remaining.pop()]
        while stack:
            gap = stack.pop()
            for neighbor in (gap - u, gap + u, gap - z, gap + z):
                if neighbor in remaining:
                    remaining.remove(neighbor)
                    stack.append(neighbor)
    return count


def replay_prefix(
    context: LocalContext,
    poset: GapPoset,
    *,
    seed: int,
    upper_position: int,
    snapshot_positions: set[int],
) -> tuple[list[int], dict[int, tuple[int, ...]], list[int]]:
    import random

    if not 0 < upper_position <= len(poset.gaps):
        raise ValueError("upper witness position is outside the gap poset")
    rng = random.Random(seed)
    indegrees = list(poset.indegrees)
    available = [index for index, degree in enumerate(indegrees) if degree == 0]
    heights = [0] * (context.spec.u + 1)
    ordered_gaps: list[int] = []
    ordered_indices: list[int] = []
    snapshots: dict[int, tuple[int, ...]] = {}
    for position in range(1, upper_position + 1):
        choice = rng.randrange(len(available))
        cell_index = available[choice]
        available[choice] = available[-1]
        available.pop()
        gap = poset.gaps[cell_index]
        ordered_gaps.append(gap)
        ordered_indices.append(cell_index)
        heights[poset.phases[cell_index]] += 1
        for successor in poset.successors[cell_index]:
            indegrees[successor] -= 1
            if indegrees[successor] == 0:
                available.append(successor)
        if position in snapshot_positions:
            snapshots[position] = tuple(heights)
    if set(snapshots) != snapshot_positions:
        raise ArithmeticError("chain replay missed a stored witness position")
    return ordered_gaps, snapshots, ordered_indices


def analyze_witness(
    record: dict[str, object],
    *,
    witness_id: str,
    context: LocalContext,
    poset: GapPoset,
) -> tuple[dict[str, object], dict[str, object], SignatureRecord]:
    lower_position = int(record["lower_position"])
    middle_position = int(record["middle_position"])
    upper_position = int(record["upper_position"])
    positions = {lower_position, middle_position, upper_position}
    ordered_gaps, snapshots, ordered_indices = replay_prefix(
        context,
        poset,
        seed=int(record["chain_seed"]),
        upper_position=upper_position,
        snapshot_positions=positions,
    )
    stored = {
        lower_position: tuple(int(value) for value in record["lower_bridge"]),
        middle_position: tuple(int(value) for value in record["middle_bridge"]),
        upper_position: tuple(int(value) for value in record["upper_bridge"]),
    }
    if snapshots != stored:
        raise ArithmeticError(f"stored bridge mismatch for {witness_id}")
    endpoint_values = []
    for position in (lower_position, middle_position, upper_position):
        bridge = snapshots[position]
        ideal = ideal_from_bridge(context.spec.u, context.spec.z, bridge)
        endpoint = flat_endpoint(ideal, alpha=context.alpha, modulus=context.spec.prime_power)
        if endpoint != context.endpoint(bridge):
            raise ArithmeticError("compressed and direct endpoints disagree")
        endpoint_values.append(endpoint)
    if endpoint_values[0] != 0 or endpoint_values[1] == 0 or endpoint_values[2] != 0:
        raise ArithmeticError("stored witness does not have target/non-target/target endpoints")

    block_gaps = ordered_gaps[lower_position:upper_position]
    block_indices = ordered_indices[lower_position:upper_position]
    if len(block_gaps) != upper_position - lower_position or not block_gaps:
        raise ArithmeticError("replayed witness block has the wrong length")
    deltas = [poset.endpoint_deltas[index] for index in block_indices]
    residue = sum(deltas) % context.spec.prime_power
    cumulative = 0
    proper_zero_prefixes = 0
    for delta in deltas[:-1]:
        cumulative = (cumulative + delta) % context.spec.prime_power
        proper_zero_prefixes += cumulative == 0
    if residue != 0 or proper_zero_prefixes:
        raise ArithmeticError("witness block is not a first-return zero-sum block")
    if math.gcd(deltas[0], context.spec.prime_power) != 1:
        raise ArithmeticError("first block increment is not a local unit")
    inverse_first = pow(deltas[0], -1, context.spec.prime_power)
    normalized_residue = tuple(delta * inverse_first % context.spec.prime_power for delta in deltas)
    coordinates = tuple(frobenius_coordinate(gap, u=context.spec.u, z=context.spec.z) for gap in block_gaps)
    minimum_p = min(value[0] for value in coordinates)
    maximum_p = max(value[0] for value in coordinates)
    minimum_q = min(value[1] for value in coordinates)
    maximum_q = max(value[1] for value in coordinates)
    shape = tuple((p_value - minimum_p, q_value - minimum_q) for p_value, q_value in coordinates)
    steps = tuple((right[0] - left[0], right[1] - left[1]) for left, right in zip(shape, shape[1:]))
    shape_hash = signature_digest(shape)
    step_hash = signature_digest(steps)
    residue_hash = signature_digest((context.spec.prime_power, normalized_residue))
    combined_hash = signature_digest((context.spec.prime_power, shape, normalized_residue))
    components = component_count(block_gaps, u=context.spec.u, z=context.spec.z)
    block_record = {
        "schema_version": SCHEMA_VERSION,
        "witness_id": witness_id,
        "run_id": witness_id.split(":", maxsplit=1)[0],
        "source_line": int(witness_id.rsplit(":", maxsplit=1)[1]),
        "n": context.spec.n,
        "u": context.spec.u,
        "z": context.spec.z,
        "prime_power": context.spec.prime_power,
        "chain_seed": int(record["chain_seed"]),
        "lower_position": lower_position,
        "middle_position": middle_position,
        "upper_position": upper_position,
        "gap_count": len(poset.gaps),
        "block_size": len(block_gaps),
        "component_count": components,
        "connected": int(components == 1),
        "proper_zero_prefixes": proper_zero_prefixes,
        "block_residue": residue,
        "minimum_gap": min(block_gaps),
        "maximum_gap": max(block_gaps),
        "minimum_p": minimum_p,
        "maximum_p": maximum_p,
        "minimum_q": minimum_q,
        "maximum_q": maximum_q,
        "p_span": maximum_p - minimum_p,
        "q_span": maximum_q - minimum_q,
        "lower_p_boundary": minimum_p - 1,
        "lower_q_boundary": minimum_q - 1,
        "upper_p_boundary": context.spec.z - 1 - maximum_p,
        "upper_q_boundary": context.spec.u - 1 - maximum_q,
        "shape_digest": shape_hash,
        "step_digest": step_hash,
        "residue_digest": residue_hash,
        "combined_digest": combined_hash,
    }
    cell_record = {
        "schema_version": SCHEMA_VERSION,
        "witness_id": witness_id,
        "row": [context.spec.n, context.spec.u, context.spec.z],
        "prime_power": context.spec.prime_power,
        "positions": [lower_position, middle_position, upper_position],
        "verified_endpoints": endpoint_values,
        "ordered_cells": [
            {
                "position": lower_position + index + 1,
                "gap": gap,
                "p": coordinates[index][0],
                "q": coordinates[index][1],
                "delta": deltas[index],
                "normalized_delta": normalized_residue[index],
            }
            for index, gap in enumerate(block_gaps)
        ],
        "translated_shape": shape,
        "ordered_steps": steps,
        "normalized_residue": normalized_residue,
    }
    signature_record = SignatureRecord(
        witness_id,
        context.spec.n,
        context.spec.u,
        context.spec.z,
        context.spec.prime_power,
        len(block_gaps),
        shape,
        normalized_residue,
        shape_hash,
        residue_hash,
        combined_hash,
    )
    return block_record, cell_record, signature_record


def _append_json(handle: TextIO, value: dict[str, object]) -> None:
    handle.write(canonical_json(value) + "\n")
    handle.flush()


def _write_json_atomic(path: Path, value: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _summary_text(state: dict[str, object]) -> str:
    return "\n".join(
        [
            "# EIS High-Row Witness-Signature Audit",
            "",
            f"Status: {state['status']}",
            "",
            f"- source chain witnesses: `{state['source_chain_witnesses']}`",
            f"- blocks verified: `{state['blocks_verified']}`",
            f"- connected blocks: `{state['connected_blocks']}`",
            f"- recurring shape groups: `{state['shape_groups']}`",
            f"- cross-scale shape groups: `{state['cross_scale_shape_groups']}`",
            f"- recurring residue groups: `{state['residue_groups']}`",
            f"- cross-scale residue groups: `{state['cross_scale_residue_groups']}`",
            f"- recurring combined groups: `{state['combined_groups']}`",
            f"- cross-scale combined groups: `{state['cross_scale_combined_groups']}`",
            f"- output prefix: `{state['output_prefix']}`",
            f"- log: `{state['log_path']}`",
            f"- session: `{state['session_name']}`",
            f"- command: `{state['command']}`",
            "",
            "This manifest records exact postprocessing of retained finite witnesses. ",
            "Signature recurrence is not a scaling theorem.",
            "",
        ]
    )


def _checkpoint(state: dict[str, object], paths: OutputPaths, handles: Iterable[TextIO] = ()) -> None:
    for handle in handles:
        handle.flush()
    state["updated_unix"] = time.time()
    _write_json_atomic(paths.checkpoint, state)
    paths.summary.write_text(_summary_text(state), encoding="utf-8")


def _group_records(records: Sequence[SignatureRecord], kind: str) -> list[tuple[object, list[SignatureRecord]]]:
    grouped: dict[object, list[SignatureRecord]] = defaultdict(list)
    for record in records:
        if kind == "shape":
            key: object = record.shape
        elif kind == "residue":
            key = record.prime_power, record.residue
        elif kind == "combined":
            key = record.prime_power, record.shape, record.residue
        else:
            raise ValueError(f"unknown signature kind: {kind}")
        grouped[key].append(record)
    return sorted(
        ((key, members) for key, members in grouped.items() if len(members) >= 2),
        key=lambda item: (-len(item[1]), canonical_json(item[0])),
    )


def run_probe(  # noqa: C901, PLR0913, PLR0915
    *,
    witness_paths: tuple[Path, ...],
    checkpoint_paths: tuple[Path, ...],
    output_prefix: Path,
    heartbeat_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    expected_witnesses: int = 600,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    if heartbeat_seconds <= 0:
        raise ValueError("heartbeat interval must be positive")
    if len(witness_paths) != len(checkpoint_paths):
        raise ValueError("witness and checkpoint input counts differ")
    for path in (*witness_paths, *checkpoint_paths):
        expected = EXPECTED_HASHES.get(path.name)
        if expected is None or file_sha256(path) != expected:
            raise ValueError(f"input hash mismatch: {path}")
    for path in checkpoint_paths:
        checkpoint = json.loads(path.read_text(encoding="utf-8"))
        if checkpoint.get("status") != "complete":
            raise ValueError(f"input checkpoint is not complete: {path}")

    sources: list[tuple[str, int, dict[str, object]]] = []
    for path in witness_paths:
        run_id = path.name.removesuffix("-witnesses.jsonl")
        with path.open(encoding="utf-8") as handle:
            for line_number, line in enumerate(handle, start=1):
                record = json.loads(line)
                if record.get("kind") == "chain_failure" and record.get("predicate") == "order_and_chain_convex":
                    sources.append((run_id, line_number, record))
    if len(sources) != expected_witnesses:
        raise ArithmeticError(f"expected {expected_witnesses} chain witnesses, found {len(sources)}")
    sources.sort(key=lambda item: (int(item[2]["n"]), int(item[2]["u"]), item[0], item[1]))

    paths = output_paths(output_prefix)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    existing = [path for path in paths.all_paths() if path.exists() or path.with_suffix(path.suffix + ".tmp").exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite existing artifacts: {existing}")
    for path in paths.streams():
        path.touch()
    state: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running",
        "inputs": [str(path) for path in witness_paths],
        "input_hashes": {path.name: EXPECTED_HASHES[path.name] for path in (*witness_paths, *checkpoint_paths)},
        "source_chain_witnesses": len(sources),
        "blocks_verified": 0,
        "connected_blocks": 0,
        "shape_groups": 0,
        "cross_scale_shape_groups": 0,
        "residue_groups": 0,
        "cross_scale_residue_groups": 0,
        "combined_groups": 0,
        "cross_scale_combined_groups": 0,
        "current": None,
        "output_prefix": str(output_prefix),
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
        "started_unix": time.time(),
    }
    deferred = DeferredSignal()
    old_handlers = {signum: signal.signal(signum, deferred.request) for signum in (signal.SIGINT, signal.SIGTERM)}
    last_heartbeat = time.monotonic()
    current_key: tuple[int, int, int] | None = None
    current_context: LocalContext | None = None
    current_poset: GapPoset | None = None
    signatures: list[SignatureRecord] = []
    try:
        with (
            paths.blocks.open("a", newline="", encoding="utf-8") as block_handle,
            paths.cells.open("a", encoding="utf-8") as cell_handle,
            paths.groups.open("a", newline="", encoding="utf-8") as group_handle,
            paths.events.open("a", encoding="utf-8") as event_handle,
        ):
            handles = (block_handle, cell_handle, group_handle, event_handle)
            block_writer = csv.DictWriter(block_handle, fieldnames=BLOCK_FIELDS)
            group_writer = csv.DictWriter(group_handle, fieldnames=GROUP_FIELDS)
            block_writer.writeheader()
            group_writer.writeheader()
            _append_json(event_handle, {"event": "started", "source_chain_witnesses": len(sources)})
            _checkpoint(state, paths, handles)
            for source_index, (run_id, line_number, record) in enumerate(sources, start=1):
                n, u, z = int(record["n"]), int(record["u"]), int(record["z"])
                prime = int(record["prime"])
                _, prime_power = exact_prime_power(n, u, prime)
                if prime_power != int(record["prime_power"]) or z != n - u:
                    raise ArithmeticError("witness row metadata or exact valuation changed")
                key = n, u, prime_power
                if key != current_key:
                    denominator, _ = exact_prime_power(n, u, prime)
                    spec = RowSpec(n, u, z, prime, prime_power, denominator.bit_length())
                    current_context = local_context(spec)
                    state["current"] = {"stage": "build_poset", "row": [n, u, z], "prime_power": prime_power}
                    print(f"[progress] build-poset row=({n},{u},{z}) q={prime_power}", file=out, flush=True)
                    current_poset = build_gap_poset(current_context)
                    current_key = key
                if current_context is None or current_poset is None:
                    raise ArithmeticError("row context was not initialized")
                witness_id = f"{run_id}:{line_number}"
                block, cells, signature = analyze_witness(
                    record,
                    witness_id=witness_id,
                    context=current_context,
                    poset=current_poset,
                )
                block_writer.writerow(block)
                block_handle.flush()
                _append_json(cell_handle, cells)
                signatures.append(signature)
                state["blocks_verified"] = int(state["blocks_verified"]) + 1
                state["connected_blocks"] = int(state["connected_blocks"]) + int(block["connected"])
                state["current"] = {"stage": "blocks", "source_index": source_index, "witness_id": witness_id}
                if source_index % 25 == 0:
                    _checkpoint(state, paths, handles)
                now = time.monotonic()
                if now - last_heartbeat >= heartbeat_seconds:
                    print(
                        f"[heartbeat] stage=blocks verified={state['blocks_verified']}/{len(sources)} "
                        f"row=({n},{u},{z})",
                        file=out,
                        flush=True,
                    )
                    last_heartbeat = now
                if deferred.signal_name:
                    state["status"] = f"stopped / signal {deferred.signal_name}"
                    _checkpoint(state, paths, handles)
                    raise InterruptedError(state["status"])

            for kind in ("shape", "residue", "combined"):
                groups = _group_records(signatures, kind)
                state[f"{kind}_groups"] = len(groups)
                cross_scale = 0
                for key, members in groups:
                    n_values = sorted({member.n for member in members})
                    rows = sorted({(member.n, member.u, member.z) for member in members})
                    is_cross_scale = len(n_values) >= 2
                    cross_scale += is_cross_scale
                    digest = (
                        members[0].shape_digest
                        if kind == "shape"
                        else members[0].residue_digest
                        if kind == "residue"
                        else members[0].combined_digest
                    )
                    group_writer.writerow(
                        {
                            "schema_version": SCHEMA_VERSION,
                            "group_kind": kind,
                            "signature_digest": digest,
                            "prime_power": "" if kind == "shape" else members[0].prime_power,
                            "member_count": len(members),
                            "distinct_n_count": len(n_values),
                            "cross_scale": int(is_cross_scale),
                            "n_values": canonical_json(n_values),
                            "rows": canonical_json(rows),
                            "block_sizes": canonical_json(sorted({member.block_size for member in members})),
                            "witness_ids": canonical_json([member.witness_id for member in members]),
                            "signature": canonical_json(key),
                        }
                    )
                    group_handle.flush()
                state[f"cross_scale_{kind}_groups"] = cross_scale
                state["current"] = {"stage": "groups", "kind": kind, "groups": len(groups)}
                _checkpoint(state, paths, handles)
                print(
                    f"[progress] stage=groups kind={kind} recurring={len(groups)} cross_scale={cross_scale}",
                    file=out,
                    flush=True,
                )

            state["status"] = "complete"
            state["current"] = None
            state["completed_unix"] = time.time()
            _append_json(event_handle, {"event": "complete", "time": state["completed_unix"]})
            _checkpoint(state, paths, handles)
            print(
                f"[complete] blocks={state['blocks_verified']} connected={state['connected_blocks']} "
                f"shape_groups={state['shape_groups']} combined_groups={state['combined_groups']}",
                file=out,
                flush=True,
            )
    except BaseException as error:
        if state["status"] == "running":
            state["status"] = "failed"
        state["error"] = f"{type(error).__name__}: {error}"
        _checkpoint(state, paths)
        raise
    finally:
        for signum, handler in old_handlers.items():
            signal.signal(signum, handler)
    return state


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--witness", action="append", type=Path, required=True)
    parser.add_argument("--checkpoint-input", action="append", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    parser.add_argument("--command", required=True)
    args = parser.parse_args()
    run_probe(
        witness_paths=tuple(args.witness),
        checkpoint_paths=tuple(args.checkpoint_input),
        output_prefix=args.output_prefix,
        heartbeat_seconds=args.heartbeat_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=args.command,
    )


if __name__ == "__main__":
    main()
