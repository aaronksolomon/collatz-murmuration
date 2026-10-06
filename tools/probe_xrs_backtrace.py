#!/usr/bin/env python3
"""Test exact backward traces on the completed XRS temporal panel."""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_xrs_ap_hulls import (
    PANEL_ROWS,
    PROFILE_IDENTITY,
    TemporalRow,
    _cut_channels,
    _full_channel,
    _load_pinned_bridges,
)
from tools.probe_xrs_attainable_defects import file_identity

SCHEMA_VERSION = 1
CARDINALITY_CAPS = (1, 2, 4, 8)
RUN_CAPS = (1, 2, 4)
PANEL_KEYS = ((5, 3), (7, 4), (8, 5))


@dataclass(frozen=True)
class OutputPaths:
    traces: Path
    failures: Path
    cuts: Path
    events: Path
    checkpoint: Path
    summary: Path

    def all_paths(self) -> tuple[Path, ...]:
        return self.traces, self.failures, self.cuts, self.events, self.checkpoint, self.summary


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        traces=prefix.with_name(prefix.name + "-traces.jsonl"),
        failures=prefix.with_name(prefix.name + "-failures.jsonl"),
        cuts=prefix.with_name(prefix.name + "-cuts.csv"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def affine_runs(values: Sequence[int]) -> tuple[int, tuple[tuple[int, ...], ...], int | None]:
    """Return global lattice step, maximal exact runs, and first internal hole."""
    ordered = tuple(sorted(set(values)))
    if not ordered:
        return 0, (), None
    if len(ordered) == 1:
        return 0, (ordered,), None
    step = 0
    for value in ordered[1:]:
        step = math.gcd(step, value - ordered[0])
    if step <= 0:
        raise ArithmeticError("non-singleton trace has no positive lattice step")
    runs: list[list[int]] = [[ordered[0]]]
    first_hole = None
    for previous, value in zip(ordered, ordered[1:]):
        if value == previous + step:
            runs[-1].append(value)
        else:
            if first_hole is None:
                first_hole = previous + step
            runs.append([value])
    return step, tuple(tuple(run) for run in runs), first_hole


def trace_record(
    row: TemporalRow,
    cut: int,
    height: int,
    x: int,
    channel: tuple[dict, dict, int, int, int, int],
) -> dict[str, object]:
    left, right, left_determinant, right_determinant, left_weight, right_weight = channel
    left_defects = tuple(sorted(rho - x * left_determinant for rho in left))
    right_defects = tuple(sorted(rho - x * right_determinant for rho in right))
    forward = tuple(defect // right_weight for defect in left_defects if defect % right_weight == 0)
    back_divisor = left_weight
    backward = tuple(-defect // back_divisor for defect in right_defects if defect % back_divisor == 0)
    forward = tuple(sorted(set(forward)))
    backward = tuple(sorted(set(backward)))
    if len(forward) > 1:
        raise ArithmeticError("XRS-R20d forward trace is not empty or singleton")
    step, runs, first_hole = affine_runs(backward)
    exact_zero = any(
        left_weight * left_defect + right_weight * right_defect == 0
        for left_defect in left_defects
        for right_defect in right_defects
    )
    if exact_zero != bool(set(forward) & set(backward)):
        raise ArithmeticError("exact trace intersection did not reproduce closure")
    return {
        "schema_version": SCHEMA_VERSION,
        "n": row.n,
        "u": row.u,
        "D": row.determinant,
        "cut": cut,
        "height": height,
        "x": x,
        "n_left": right_weight.bit_length() - 1,
        "u_right": row.u - cut,
        "left_word_count": len(left),
        "right_word_count": len(right),
        "forward_trace": forward,
        "backward_trace": backward,
        "backward_size": len(backward),
        "lattice_step": step,
        "affine_runs": runs,
        "affine_run_count": len(runs),
        "first_internal_hole": first_hole,
        "exact_zero": int(exact_zero),
    }


def _append_json(handle: TextIO, payload: dict[str, object]) -> None:
    handle.write(json.dumps(payload, sort_keys=True, separators=(",", ":")) + "\n")
    handle.flush()


def _write_checkpoint(path: Path, state: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _summary(state: dict[str, object], paths: OutputPaths) -> str:
    return f"""# XRS Backward Trace 01 — Operational Manifest

Status: {state['status']}

- termination: `{state['termination']}`
- completed cuts: `{state['cuts_completed']}`/`9`
- exact trace records: `{state['trace_records']}`
- maximum backward cardinality: `{state['max_backward_size']}`
- maximum affine-run count: `{state['max_affine_runs']}`
- failed cardinality caps: `{state['failed_cardinality_caps']}`
- failed affine-run caps: `{state['failed_run_caps']}`
- input SHA-256: `{PROFILE_IDENTITY[0]}`
- session: `{state['session_name']}`
- command: `{state['command']}`

## Artifacts

- traces: `{paths.traces}`
- first failures: `{paths.failures}`
- cut totals: `{paths.cuts}`
- events: `{paths.events}`
- checkpoint: `{paths.checkpoint}`
- log: `{state['log_path']}`

## Scope

Exact finite reuse of nine completed temporal cuts on rows $(5,3)$, $(7,4)$,
and $(8,5)$. No row-scale or cycle-exclusion inference is made.
"""


def run_probe(  # noqa: C901
    *,
    profiles_path: Path,
    output_prefix: Path,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    paths = output_paths(output_prefix)
    existing = [path for path in paths.all_paths() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite outputs: {existing}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    if file_identity(profiles_path) != PROFILE_IDENTITY:
        raise ArithmeticError("profile input identity mismatch")
    pinned = _load_pinned_bridges(profiles_path)
    rows = {key: row for row in PANEL_ROWS if (key := (row.n, row.u)) in PANEL_KEYS}
    state: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running",
        "termination": "running",
        "cuts_completed": 0,
        "trace_records": 0,
        "max_backward_size": 0,
        "max_affine_runs": 0,
        "failed_cardinality_caps": [],
        "failed_run_caps": [],
        "session_name": session_name,
        "command": command,
        "log_path": str(log_path),
        "updated_at": time.time(),
    }
    failed_cardinality: set[int] = set()
    failed_runs: set[int] = set()
    cut_rows: list[dict[str, object]] = []
    started = time.monotonic()
    with (
        paths.traces.open("x", encoding="utf-8") as trace_handle,
        paths.failures.open("x", encoding="utf-8") as failure_handle,
        paths.events.open("x", encoding="utf-8") as event_handle,
    ):
        try:
            _append_json(event_handle, {"event": "start", "time": time.time(), "command": command})
            _write_checkpoint(paths.checkpoint, state)
            for key in PANEL_KEYS:
                row = rows[key]
                increments, full = _full_channel(row, pinned[key])
                x_min = max(1, -((-min(full)) // row.determinant))
                x_max = max(full) // row.determinant
                for cut in range(1, row.u):
                    if time.monotonic() - started >= 600:
                        raise TimeoutError("ten-minute wall ceiling reached before next cut")
                    channels, _ = _cut_channels(row, cut, increments, full)
                    cut_max_size = 0
                    cut_max_runs = 0
                    cut_records = 0
                    for x in range(x_min, x_max + 1):
                        for height, channel in sorted(channels.items()):
                            record = trace_record(row, cut, height, x, channel)
                            _append_json(trace_handle, record)
                            cut_records += 1
                            state["trace_records"] = int(state["trace_records"]) + 1
                            size = int(record["backward_size"])
                            runs = int(record["affine_run_count"])
                            cut_max_size = max(cut_max_size, size)
                            cut_max_runs = max(cut_max_runs, runs)
                            state["max_backward_size"] = max(int(state["max_backward_size"]), size)
                            state["max_affine_runs"] = max(int(state["max_affine_runs"]), runs)
                            for cap in CARDINALITY_CAPS:
                                if size > cap and cap not in failed_cardinality:
                                    failed_cardinality.add(cap)
                                    _append_json(failure_handle, {"class": "cardinality", "cap": cap, **record})
                            for cap in RUN_CAPS:
                                if runs > cap and cap not in failed_runs:
                                    failed_runs.add(cap)
                                    _append_json(failure_handle, {"class": "affine_run_union", "cap": cap, **record})
                    cut_row = {
                        "schema_version": SCHEMA_VERSION,
                        "n": row.n,
                        "u": row.u,
                        "cut": cut,
                        "heights": json.dumps(sorted(channels), separators=(",", ":")),
                        "targets": max(0, x_max - x_min + 1),
                        "trace_records": cut_records,
                        "max_backward_size": cut_max_size,
                        "max_affine_runs": cut_max_runs,
                    }
                    cut_rows.append(cut_row)
                    state["cuts_completed"] = int(state["cuts_completed"]) + 1
                    state["failed_cardinality_caps"] = sorted(failed_cardinality)
                    state["failed_run_caps"] = sorted(failed_runs)
                    state["updated_at"] = time.time()
                    _append_json(event_handle, {"event": "cut_complete", "time": time.time(), **cut_row})
                    _write_checkpoint(paths.checkpoint, state)
                    print(
                        f"[cut-complete] row={key} cut={cut} records={cut_records} "
                        f"max_back={cut_max_size} max_runs={cut_max_runs}",
                        file=out,
                        flush=True,
                    )
            state["status"] = "complete"
            state["termination"] = "stored_temporal_panel_complete"
            state["updated_at"] = time.time()
            _append_json(event_handle, {"event": "complete", "time": time.time(), **state})
            _write_checkpoint(paths.checkpoint, state)
        except BaseException as error:
            state["status"] = "partial" if state["cuts_completed"] else "failed"
            state["termination"] = type(error).__name__
            state["updated_at"] = time.time()
            _append_json(event_handle, {"event": "failure", "time": time.time(), "error": repr(error)})
            _write_checkpoint(paths.checkpoint, state)
            raise
    with paths.cuts.open("x", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=tuple(cut_rows[0]))
        writer.writeheader()
        writer.writerows(cut_rows)
    paths.summary.write_text(_summary(state, paths), encoding="utf-8")
    print(
        f"[complete] cuts={state['cuts_completed']} records={state['trace_records']} "
        f"max_back={state['max_backward_size']} max_runs={state['max_affine_runs']}",
        file=out,
        flush=True,
    )
    return state


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profiles", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--session-name", default="xrs_backtrace_01")
    parser.add_argument("--log-path", type=Path, required=True)
    parser.add_argument("--command", default="tools/probe_xrs_backtrace.py")
    args = parser.parse_args()
    run_probe(
        profiles_path=args.profiles,
        output_prefix=args.output_prefix,
        session_name=args.session_name,
        log_path=args.log_path,
        command=args.command,
    )


if __name__ == "__main__":
    main()
