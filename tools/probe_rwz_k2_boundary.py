#!/usr/bin/env python3
"""Resume the RWZ K2 prefix test at Q=24, highest edge slice first."""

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

from tools.probe_rwz_k2_prefix import (
    PINNED_EDGE_HASH,
    PINNED_TOP_HASH,
    Match,
    TopTuple,
    compatible_q,
    direct_collision_residue,
    direct_target_residue,
    evaluate_tuple,
    path_residue,
    reconstruct_target_path,
    sha256_file,
    target_unit,
    validate_inputs,
)
from tools.verify_rwz_bounds import ROW_N, ROW_U, ROW_Z

SCHEMA_VERSION = 1
BOUNDARY_DEPTH = 24
PINNED_DEPTHS_HASH = "c0778b7930f504fb09ea0ce337e359444c18f8e178772e42bea42060f82366be"
PINNED_TUPLES_HASH = "f783873f21fab2ca589cdec791e723740825457941527d1e5c32676ef0d682ff"
PINNED_CHECKPOINT_HASH = "3c556c06073b5e3819a7486703e2a5869e1312de80df435e8df083cb96455256"

SLICE_FIELDS = (
    "edge_3",
    "input_tuples",
    "evaluated_tuples",
    "survivor_tuples",
    "eliminated_tuples",
    "status",
    "automatic_tuples",
    "simple_witness_tuples",
    "bitset_witness_tuples",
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
    "matched_q",
    "match_mode",
    "second_phase",
    "second_generator",
    "path",
    "normalized_residue",
    "normalized_target",
    "direct_residue",
    "direct_target",
)


@dataclass(frozen=True)
class OutputPaths:
    """Durable output paths for a boundary-first continuation."""

    slices: Path
    tuples: Path
    witnesses: Path
    events: Path
    checkpoint: Path
    summary: Path

    def all_paths(self) -> tuple[Path, ...]:
        return (
            self.slices,
            self.tuples,
            self.witnesses,
            self.events,
            self.checkpoint,
            self.summary,
        )


def output_paths(prefix: Path) -> OutputPaths:
    """Return the standard boundary artifact paths for ``prefix``."""
    return OutputPaths(
        slices=prefix.with_name(prefix.name + "-slices.csv"),
        tuples=prefix.with_name(prefix.name + "-tuples.csv"),
        witnesses=prefix.with_name(prefix.name + "-witnesses.jsonl"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def _tuple_from_row(row: dict[str, str]) -> TopTuple:
    return TopTuple(
        edge_2=int(row["edge_2"]),
        edge_3=int(row["edge_3"]),
        first_phase=int(row["first_phase"]),
        prefix_depth=int(row["prefix_depth"]),
        first_generator=int(row["first_generator"]),
    )


def validate_prior_ledgers(  # noqa: C901 - all pinned-provenance checks stay together
    depths_path: Path,
    tuples_path: Path,
    checkpoint_path: Path,
    expected: tuple[TopTuple, ...],
) -> tuple[TopTuple, ...]:
    """Validate the stopped run and reconstruct its exact Q=20 survivors."""
    pinned = {
        depths_path: PINNED_DEPTHS_HASH,
        tuples_path: PINNED_TUPLES_HASH,
        checkpoint_path: PINNED_CHECKPOINT_HASH,
    }
    for path, digest in pinned.items():
        if sha256_file(path) != digest:
            raise ValueError(f"stopped prefix artifact hash mismatch: {path}")

    with depths_path.open(newline="", encoding="utf-8") as handle:
        depth_rows = list(csv.DictReader(handle))
    observed_depths = tuple(int(row["depth"]) for row in depth_rows)
    if observed_depths != (3, 4, 6, 7, 8, 12, 16, 20):
        raise ValueError("stopped depth ledger is not terminal through Q=20")
    q20 = depth_rows[-1]
    if (
        int(q20["input_tuples"]) != 17_799
        or int(q20["survivor_tuples"]) != 17_530
        or int(q20["survivor_edge_modes"]) != 499
        or int(q20["maximum_surviving_edge_3"]) != 21
    ):
        raise ValueError("Q=20 depth-row controls failed")
    survivor_counts = json.loads(q20["survivor_tuples_by_edge_3"])
    if survivor_counts.get("20") != 12:
        raise ValueError("Q=20 r=20 survivor-count control failed")

    with checkpoint_path.open(encoding="utf-8") as handle:
        checkpoint = json.load(handle)
    if checkpoint.get("status") != "stopped":
        raise ValueError("prior checkpoint must record a stopped run")
    if checkpoint.get("completed_depths") != list(observed_depths):
        raise ValueError("prior checkpoint/depth ledger disagreement")
    if checkpoint.get("top_input_sha256") != PINNED_TOP_HASH:
        raise ValueError("prior checkpoint top-input provenance mismatch")
    if checkpoint.get("edge_input_sha256") != PINNED_EDGE_HASH:
        raise ValueError("prior checkpoint edge-input provenance mismatch")

    expected_by_key = {item.key: item for item in expected}
    eliminated_through_20: set[tuple[int, int, int, int, int]] = set()
    seen_rows: set[tuple[int, int, int, int, int]] = set()
    depth_24_eliminations = 0
    with tuples_path.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            item = _tuple_from_row(row)
            if item.key not in expected_by_key:
                raise ValueError(f"unknown tuple in stopped ledger: {item.key}")
            if item.key in seen_rows:
                raise ValueError(f"duplicate tuple in stopped ledger: {item.key}")
            seen_rows.add(item.key)
            eliminating_depth = int(row["eliminating_depth"])
            if row["status"] != "eliminated":
                raise ValueError("streamed stopped tuple row is not an elimination")
            if eliminating_depth <= 20:
                eliminated_through_20.add(item.key)
            elif eliminating_depth != 24:
                raise ValueError("unexpected partial-run elimination depth")
            else:
                depth_24_eliminations += 1
    if depth_24_eliminations != 4:
        raise ValueError("stopped tuple ledger must contain exactly four Q=24 eliminations")

    survivors = tuple(item for item in expected if item.key not in eliminated_through_20)
    if len(survivors) != 17_530:
        raise ArithmeticError("reconstructed Q=20 survivor count mismatch")
    if max(item.edge_3 for item in survivors) != 21:
        raise ArithmeticError("reconstructed Q=20 maximum edge_3 mismatch")
    boundary = tuple(item for item in survivors if item.edge_3 == 21)
    expected_boundary = (
        TopTuple(5, 21, 5, 0, 2),
        TopTuple(7, 21, 7, 0, 4),
    )
    if boundary != expected_boundary:
        raise ArithmeticError("Q=20 r=21 boundary tuple control failed")
    return survivors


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
        json.dump(value, handle, indent=2, sort_keys=True)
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
    return f"""# RWZ K2 Boundary 01 Operational Manifest

Status: {metadata["status"]}

## Exact Domain

- schema: `{metadata["schema_version"]}`
- tool SHA-256: `{metadata["tool_sha256"]}`
- displayed row: `(n,u,z)=({metadata["row_n"]},{metadata["row_u"]},{metadata["row_z"]})`
- residual depth: `{BOUNDARY_DEPTH}`
- reconstructed Q=20 survivors: `{metadata["input_tuple_count"]}`
- initial maximum edge_3: `{metadata["initial_maximum_edge_3"]}`
- strategy: process edge_3 slices descending and stop at the first nonempty slice
- verified-basin or state-size imports: none

## Current Counters

- completed slices: `{metadata.get("completed_slices", [])}`
- active edge_3: `{metadata.get("active_edge_3", "pending")}`
- evaluated tuples: `{metadata.get("evaluated_tuple_count", 0)}`
- survivor tuples in stopping slice: `{metadata.get("stopping_slice_survivors", "pending")}`
- stopping edge_3: `{metadata.get("stopping_edge_3", "pending")}`
- schedules searched: `{metadata.get("schedule_searches", 0)}`
- bitset searches: `{metadata.get("bitset_searches", 0)}`
- target checks: `{metadata.get("target_checks", 0)}`

## Pinned Inputs

- top tuples SHA-256: `{metadata["top_input_sha256"]}`
- edge modes SHA-256: `{metadata["edge_input_sha256"]}`
- stopped depths SHA-256: `{metadata["prior_depths_sha256"]}`
- stopped tuples SHA-256: `{metadata["prior_tuples_sha256"]}`
- stopped checkpoint SHA-256: `{metadata["prior_checkpoint_sha256"]}`

## Artifacts

- slices: `{paths.slices}`
- tuples: `{paths.tuples}`
- witnesses: `{paths.witnesses}`
- events: `{paths.events}`
- checkpoint: `{paths.checkpoint}`
- log: `{metadata["log_path"]}`

## Reproduction

- session: `{metadata["session_name"]}`
- command: `{metadata["command"]}`

## Scope Boundary

A survivor satisfies only the declared two-cap prefix relaxation through
residual depth Q=24. It is not a legal ideal, full-D zero, or cycle. An empty
slice is likewise only a finite prefix-relaxation outcome until separately
audited.
"""


def _verified_witness(item: TopTuple, match: Match, progress: Callable[[str, int, int], None]) -> dict[str, object]:
    path = match.path
    if path is None:
        path = reconstruct_target_path(item, match.schedule, BOUNDARY_DEPTH, match.q, progress=progress)
    if path is None:
        raise ArithmeticError(f"failed to reconstruct bitset witness for {item.key}")
    normalized = path_residue(item, match.schedule, path, BOUNDARY_DEPTH)
    normalized_target = target_unit(item, BOUNDARY_DEPTH) * match.q % (1 << BOUNDARY_DEPTH)
    if normalized != normalized_target or compatible_q(item, normalized, BOUNDARY_DEPTH) != match.q:
        raise ArithmeticError(f"normalized witness check failed for {item.key}")
    direct, scaled = direct_collision_residue(item, match.schedule, path, BOUNDARY_DEPTH)
    direct_target = direct_target_residue(item, match.q, BOUNDARY_DEPTH)
    if direct != scaled or direct != direct_target:
        raise ArithmeticError(f"direct witness check failed for {item.key}")
    return {
        "edge_2": item.edge_2,
        "edge_3": item.edge_3,
        "first_phase": item.first_phase,
        "prefix_depth": item.prefix_depth,
        "first_generator": item.first_generator,
        "depth": BOUNDARY_DEPTH,
        "q": match.q,
        "mode": match.mode,
        "second_phase": match.schedule.second_phase,
        "second_generator": match.schedule.second_generator,
        "path": list(path),
        "normalized_residue": normalized,
        "normalized_target": normalized_target,
        "direct_residue": direct,
        "direct_target": direct_target,
    }


Evaluator = Callable[[TopTuple, int, Callable[[str, int, int], None] | None], tuple[Match | None, dict[str, int]]]


def _default_evaluator(
    item: TopTuple,
    depth: int,
    progress: Callable[[str, int, int], None] | None,
) -> tuple[Match | None, dict[str, int]]:
    return evaluate_tuple(item, depth, progress=progress)


def run_probe(  # noqa: C901, PLR0915 - durability and signal boundaries stay visible
    *,
    top_path: Path,
    edge_path: Path,
    prior_depths_path: Path,
    prior_tuples_path: Path,
    prior_checkpoint_path: Path,
    output_prefix: Path,
    heartbeat_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO = sys.stdout,
    evaluator: Evaluator = _default_evaluator,
    witness_verifier: Callable[
        [TopTuple, Match, Callable[[str, int, int], None]], dict[str, object]
    ] = _verified_witness,
) -> dict[str, object]:
    """Run the boundary-first exact Q=24 continuation."""
    paths = output_paths(output_prefix)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    claimed = tuple(
        candidate for path in paths.all_paths() for candidate in (path, path.with_suffix(path.suffix + ".tmp"))
    )
    existing = [path for path in claimed if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite existing output: {existing[0]}")

    expected = validate_inputs(top_path, edge_path)
    survivors = validate_prior_ledgers(
        prior_depths_path,
        prior_tuples_path,
        prior_checkpoint_path,
        expected,
    )
    grouped = {
        edge_3: tuple(item for item in survivors if item.edge_3 == edge_3)
        for edge_3 in range(max(item.edge_3 for item in survivors), -1, -1)
    }
    metadata: dict[str, object] = {
        "status": "running",
        "schema_version": SCHEMA_VERSION,
        "tool_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "row_n": ROW_N,
        "row_u": ROW_U,
        "row_z": ROW_Z,
        "depth": BOUNDARY_DEPTH,
        "input_tuple_count": len(survivors),
        "initial_maximum_edge_3": max(grouped),
        "top_input_sha256": sha256_file(top_path),
        "edge_input_sha256": sha256_file(edge_path),
        "prior_depths_sha256": sha256_file(prior_depths_path),
        "prior_tuples_sha256": sha256_file(prior_tuples_path),
        "prior_checkpoint_sha256": sha256_file(prior_checkpoint_path),
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
        "completed_slices": [],
        "evaluated_tuple_count": 0,
        "schedule_searches": 0,
        "bitset_searches": 0,
        "target_checks": 0,
        "maximum_residue_count": 0,
    }
    _write_json_atomic(paths.checkpoint, metadata)
    _write_summary(paths.summary, _summary_text(metadata, paths))
    slices_handle, slices_writer = _open_csv(paths.slices, SLICE_FIELDS)
    tuples_handle, tuples_writer = _open_csv(paths.tuples, TUPLE_FIELDS)
    witnesses_handle = paths.witnesses.open("x", encoding="utf-8")
    events_handle = paths.events.open("x", encoding="utf-8")
    _durable_flush(witnesses_handle)
    _durable_flush(events_handle)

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
            _event(
                events_handle,
                "signal_boundary",
                signal=signal_name,
                edge_3=metadata.get("active_edge_3"),
                tuple_key=metadata.get("active_tuple_key"),
                inner_stage=stage,
                inner_current=current,
                inner_total=total,
            )
            print(
                f"[signal-boundary] signal={signal_name} stage={stage} {current}/{total}",
                file=out,
                flush=True,
            )
            raise InterruptedError(f"received {signal_name}")
        now = time.monotonic()
        if now - last_output < heartbeat_seconds:
            return
        persist()
        _event(
            events_handle,
            "heartbeat",
            edge_3=metadata.get("active_edge_3"),
            tuple_key=metadata.get("active_tuple_key"),
            inner_stage=stage,
            inner_current=current,
            inner_total=total,
        )
        print(
            f"[heartbeat] r={metadata.get('active_edge_3')} "
            f"tuple={metadata.get('active_tuple_ordinal')} stage={stage} {current}/{total}",
            file=out,
            flush=True,
        )
        last_output = now

    try:
        _event(events_handle, "start", command=command, input_tuples=len(survivors))
        print(f"[start] Q=24 boundary-first tuples={len(survivors)}", file=out, flush=True)
        for edge_3 in sorted(grouped, reverse=True):
            slice_items = grouped[edge_3]
            if not slice_items:
                continue
            slice_start = time.monotonic()
            slice_stats = Counter()
            slice_survivors: list[dict[str, object]] = []
            metadata.update(
                {
                    "active_edge_3": edge_3,
                    "active_slice_input_count": len(slice_items),
                    "active_slice_evaluated_count": 0,
                    "active_slice_survivor_count": 0,
                }
            )
            persist()
            _event(events_handle, "slice_start", edge_3=edge_3, input_tuples=len(slice_items))
            print(f"[slice] r={edge_3} tuples={len(slice_items)}", file=out, flush=True)

            for ordinal, item in enumerate(slice_items, 1):
                metadata.update(
                    {
                        "active_tuple_ordinal": ordinal,
                        "active_tuple_key": list(item.key),
                    }
                )
                match, stats = evaluator(item, BOUNDARY_DEPTH, progress)
                for key, value in stats.items():
                    if key == "maximum_residue_count":
                        slice_stats[key] = max(slice_stats[key], value)
                    else:
                        slice_stats[key] += value
                metadata["evaluated_tuple_count"] = int(metadata["evaluated_tuple_count"]) + 1
                metadata["active_slice_evaluated_count"] = ordinal
                metadata["schedule_searches"] = int(metadata["schedule_searches"]) + stats.get("schedule_searches", 0)
                metadata["bitset_searches"] = int(metadata["bitset_searches"]) + stats.get("bitset_searches", 0)
                metadata["target_checks"] = int(metadata["target_checks"]) + stats.get("target_checks", 0)
                metadata["maximum_residue_count"] = max(
                    int(metadata["maximum_residue_count"]),
                    stats.get("maximum_residue_count", 0),
                )

                if match is None:
                    tuple_row: dict[str, object] = {
                        "edge_2": item.edge_2,
                        "edge_3": item.edge_3,
                        "first_phase": item.first_phase,
                        "prefix_depth": item.prefix_depth,
                        "first_generator": item.first_generator,
                        "status": "eliminated",
                        "matched_q": "",
                        "match_mode": "",
                        "second_phase": "",
                        "second_generator": "",
                        "path": "",
                        "normalized_residue": "",
                        "normalized_target": "",
                        "direct_residue": "",
                        "direct_target": "",
                    }
                else:
                    witness = witness_verifier(item, match, progress)
                    slice_survivors.append(witness)
                    metadata["active_slice_survivor_count"] = len(slice_survivors)
                    witnesses_handle.write(json.dumps(witness, sort_keys=True) + "\n")
                    _durable_flush(witnesses_handle)
                    tuple_row = {
                        "edge_2": item.edge_2,
                        "edge_3": item.edge_3,
                        "first_phase": item.first_phase,
                        "prefix_depth": item.prefix_depth,
                        "first_generator": item.first_generator,
                        "status": "survived",
                        "matched_q": witness["q"],
                        "match_mode": witness["mode"],
                        "second_phase": witness["second_phase"],
                        "second_generator": witness["second_generator"],
                        "path": json.dumps(witness["path"], separators=(",", ":")),
                        "normalized_residue": witness["normalized_residue"],
                        "normalized_target": witness["normalized_target"],
                        "direct_residue": witness["direct_residue"],
                        "direct_target": witness["direct_target"],
                    }
                tuples_writer.writerow(tuple_row)
                _durable_flush(tuples_handle)
                persist()
                _event(
                    events_handle,
                    "tuple",
                    tuple_key=item.key,
                    status=tuple_row["status"],
                    q=tuple_row["matched_q"],
                )
                print(
                    f"[tuple] r={edge_3} {ordinal}/{len(slice_items)} key={item.key} status={tuple_row['status']}",
                    file=out,
                    flush=True,
                )
                last_output = time.monotonic()
                if pending_signal is not None:
                    raise InterruptedError(f"received {signal.Signals(pending_signal).name}")

            slice_status = "nonempty" if slice_survivors else "empty"
            slices_writer.writerow(
                {
                    "edge_3": edge_3,
                    "input_tuples": len(slice_items),
                    "evaluated_tuples": len(slice_items),
                    "survivor_tuples": len(slice_survivors),
                    "eliminated_tuples": len(slice_items) - len(slice_survivors),
                    "status": slice_status,
                    "automatic_tuples": slice_stats["automatic"],
                    "simple_witness_tuples": slice_stats["simple"],
                    "bitset_witness_tuples": sum(1 for witness in slice_survivors if witness["mode"] == "bitset"),
                    "schedule_searches": slice_stats["schedule_searches"],
                    "bitset_searches": slice_stats["bitset_searches"],
                    "target_checks": slice_stats["target_checks"],
                    "maximum_residue_count": slice_stats["maximum_residue_count"],
                    "elapsed_seconds": f"{time.monotonic() - slice_start:.6f}",
                }
            )
            _durable_flush(slices_handle)
            completed = list(metadata["completed_slices"])
            completed.append(edge_3)
            metadata["completed_slices"] = completed
            _event(
                events_handle,
                "slice_complete",
                edge_3=edge_3,
                survivors=len(slice_survivors),
                status=slice_status,
            )
            if slice_survivors:
                metadata.update(
                    {
                        "status": "complete",
                        "stopping_edge_3": edge_3,
                        "stopping_slice_survivors": len(slice_survivors),
                        "outcome": "first_nonempty_slice",
                    }
                )
                break
            persist()
        else:
            metadata.update(
                {
                    "status": "complete",
                    "stopping_edge_3": None,
                    "stopping_slice_survivors": 0,
                    "outcome": "empty_all_slices",
                }
            )

        persist()
        _event(events_handle, "complete", **metadata)
        print(
            f"[complete] stopping_r={metadata['stopping_edge_3']} survivors={metadata['stopping_slice_survivors']}",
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
        slices_handle.close()
        tuples_handle.close()
        witnesses_handle.close()
        events_handle.close()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--top-tuples", required=True, type=Path)
    parser.add_argument("--edges", required=True, type=Path)
    parser.add_argument("--prior-depths", required=True, type=Path)
    parser.add_argument("--prior-tuples", required=True, type=Path)
    parser.add_argument("--prior-checkpoint", required=True, type=Path)
    parser.add_argument("--output-prefix", required=True, type=Path)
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
        prior_depths_path=args.prior_depths,
        prior_tuples_path=args.prior_tuples,
        prior_checkpoint_path=args.prior_checkpoint,
        output_prefix=args.output_prefix,
        heartbeat_seconds=args.heartbeat_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=args.command,
    )


if __name__ == "__main__":
    main()
