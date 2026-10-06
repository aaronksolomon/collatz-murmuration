#!/usr/bin/env python3
"""Certify both residual ``r=21`` RWZ targets through exact depth 24."""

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
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_rwz_k2_boundary import validate_prior_ledgers
from tools.probe_rwz_k2_prefix import (
    Schedule as PrefixSchedule,
)
from tools.probe_rwz_k2_prefix import (
    TopTuple,
    compatible_q,
    direct_collision_residue,
    direct_target_residue,
    sha256_file,
    target_unit,
    validate_inputs,
)
from tools.probe_rwz_k2_prefix import (
    path_residue as prefix_path_residue,
)
from tools.probe_rwz_r22_cert import (
    Cell,
    Schedule,
    backward_reachable,
    cap_at,
    forward_reachable,
    reconstruct_path,
    schedules,
    upper_zero,
    valid_ceiling,
)
from tools.probe_rwz_r22_cert import (
    path_residue as engine_path_residue,
)
from tools.verify_rwz_bounds import ROW_N, ROW_U, ROW_Z

SCHEMA_VERSION = 1
EDGE_3 = 21
DEPTH = 24
MULTIPLIER_MAX = 556_387_125_038
TARGET_MULTIPLIERS = (1, 3)
ANALYTIC_MULTIPLIER = 5
EXPECTED_SCHEDULE_COUNT = 173
EXPECTED_R14_MARGIN = 88_404_185_268_882

CELL = Cell(
    edge_2=5,
    first_phase=5,
    prefix_depth=0,
    first_generator=2,
    multipliers=TARGET_MULTIPLIERS,
)
PREFIX_ITEM = TopTuple(5, EDGE_3, 5, 0, 2)
Q20_BOUNDARY = (
    TopTuple(5, EDGE_3, 5, 0, 2),
    TopTuple(7, EDGE_3, 7, 0, 4),
)

PINNED_Q24_HASHES = {
    "tuples": "257f33aad9ddc07377e9dfd9eb50665d90ddf0b1ac8e4fd56463252ea36ac151",
    "slices": "1ca09146b2565e7b35604b8369ece2ab139dfb36af823986cd94749ffc03ec36",
    "checkpoint": "4484a4a771170ca81500009728ded2be5e2873b276dfe4a3b05139979d31a575",
    "witnesses": "973ef331474f7788a800c668f33ae622ab1795e79a986ac9e414015a627122b9",
}
PINNED_DEPENDENCY_HASHES = {
    "probe_rwz_r22_cert.py": "2a259920b858a4054b2d1f55b885ad63fbf3ea45d7dab5dac19f002dd0e4d396",
    "probe_rwz_k2_prefix.py": "dada39055b85ce0203cb5a2570e47c1b9407f0a7675bcc16929f1b178c37c1b2",
    "probe_rwz_k2_boundary.py": "cecfe85da86503fd365e91ffb7de436238010993d501d252836b575a013c6dbc",
}

SCHEDULE_FIELDS = (
    "edge_2",
    "edge_3",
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
    "matched_schedule_count",
    "witness_id",
)
UNION_FIELDS = (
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


@dataclass(frozen=True)
class ProvenancePaths:
    """Pinned inputs establishing the exact two-target successor scope."""

    top_tuples: Path
    edges: Path
    q20_depths: Path
    q20_tuples: Path
    q20_checkpoint: Path
    q24_tuples: Path
    q24_slices: Path
    q24_checkpoint: Path
    q24_witnesses: Path


@dataclass(frozen=True)
class OutputPaths:
    """Durable artifacts for one exact successor run."""

    controls: Path
    schedules: Path
    targets: Path
    union: Path
    witnesses: Path
    events: Path
    checkpoint: Path
    summary: Path

    def all_paths(self) -> tuple[Path, ...]:
        return (
            self.controls,
            self.schedules,
            self.targets,
            self.union,
            self.witnesses,
            self.events,
            self.checkpoint,
            self.summary,
        )


def output_paths(prefix: Path) -> OutputPaths:
    """Return standard artifact paths for ``prefix``."""
    return OutputPaths(
        controls=prefix.with_name(prefix.name + "-controls.json"),
        schedules=prefix.with_name(prefix.name + "-schedules.csv"),
        targets=prefix.with_name(prefix.name + "-targets.csv"),
        union=prefix.with_name(prefix.name + "-union.csv"),
        witnesses=prefix.with_name(prefix.name + "-witnesses.jsonl"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def _tuple_from_row(row: dict[str, str]) -> tuple[int, int, int, int, int]:
    return (
        int(row["edge_2"]),
        int(row["edge_3"]),
        int(row["first_phase"]),
        int(row["prefix_depth"]),
        int(row["first_generator"]),
    )


def _validate_dependency_hashes() -> dict[str, str]:
    """Pin the reused engines and provenance reconstruction implementation."""
    tool_dir = Path(__file__).resolve().parent
    observed = {name: sha256_file(tool_dir / name) for name in PINNED_DEPENDENCY_HASHES}
    if observed != PINNED_DEPENDENCY_HASHES:
        raise ValueError("RWZ certificate dependency hash mismatch")
    return observed


def r14_margin(multiplier: int) -> int:
    """Return the exact cross-multiplied R14 cap-envelope margin."""
    delta_1 = CELL.first_generator - CELL.prefix_depth
    denominator = 2 * MULTIPLIER_MAX + 1
    return (
        2**CELL.edge_2 * multiplier * 3 ** (EDGE_3 + CELL.first_phase + 1)
        - 3 ** (CELL.first_phase + 1)
        - denominator * (3 * 2**CELL.edge_2 * (2**delta_1 - 1) + 3 ** (CELL.first_phase + 1))
    )


def _validate_late_grouping() -> dict[str, int]:
    """Certify the exact switch boundary represented by the late schedule."""
    first_late_phase = CELL.first_phase + DEPTH
    valuation = first_late_phase + CELL.prefix_depth - CELL.edge_2
    boundary = Schedule(first_late_phase, CELL.first_generator + 1)
    late = Schedule(None, None)
    if valuation != DEPTH:
        raise ArithmeticError("late-branch valuation mismatch")
    if boundary.second_generator is None or boundary.second_generator > (ROW_Z * first_late_phase - 1) // ROW_U:
        raise ArithmeticError("late boundary schedule is not legal")
    for phase in range(CELL.first_phase, first_late_phase):
        if cap_at(CELL, late, phase) != cap_at(CELL, boundary, phase):
            raise ArithmeticError("late cap grouping mismatch")
        if valid_ceiling(CELL, late, phase) != valid_ceiling(CELL, boundary, phase):
            raise ArithmeticError("late path grouping mismatch")

    terminal_ceiling = upper_zero(first_late_phase - 1)
    last_phase = ROW_U - 1 - EDGE_3
    for terminal_prefix in range(CELL.prefix_depth, terminal_ceiling + 1):
        required_generator = max(CELL.first_generator + 1, terminal_prefix + 1)
        extension_phase = next(
            (
                phase
                for phase in range(first_late_phase, last_phase + 1)
                if required_generator <= (ROW_Z * phase - 1) // ROW_U
            ),
            None,
        )
        if extension_phase is None:
            raise ArithmeticError("late terminal path has no legal extension")
    return {
        "first_late_phase": first_late_phase,
        "first_omitted_valuation": valuation,
        "boundary_second_generator": boundary.second_generator,
        "terminal_prefix_max": terminal_ceiling,
    }


def _validate_q24_boundary(paths: ProvenancePaths) -> dict[str, object]:
    """Validate the old Q24 artifacts and pin their intentionally narrow scope."""
    artifacts = {
        "tuples": paths.q24_tuples,
        "slices": paths.q24_slices,
        "checkpoint": paths.q24_checkpoint,
        "witnesses": paths.q24_witnesses,
    }
    observed_hashes = {name: sha256_file(path) for name, path in artifacts.items()}
    if observed_hashes != PINNED_Q24_HASHES:
        raise ValueError("old Q24 boundary artifact hash mismatch")

    with paths.q24_tuples.open(newline="", encoding="utf-8") as handle:
        tuple_rows = list(csv.DictReader(handle))
    if len(tuple_rows) != 2 or tuple(_tuple_from_row(row) for row in tuple_rows) != tuple(
        item.key for item in Q20_BOUNDARY
    ):
        raise ValueError("old Q24 tuple scope mismatch")
    fixed_row, other_row = tuple_rows
    if (
        fixed_row["status"] != "survived"
        or int(fixed_row["matched_q"]) != ANALYTIC_MULTIPLIER
        or fixed_row["match_mode"] != "bitset"
        or int(fixed_row["second_phase"]) != 16
        or int(fixed_row["second_generator"]) != 7
        or other_row["status"] != "eliminated"
    ):
        raise ValueError("old Q24 tuple decisions mismatch")

    fixed_schedules = schedules(CELL, DEPTH)
    first_hit_ordinal = fixed_schedules.index(Schedule(16, 7)) + 1
    other_schedule_count = len(schedules(Cell(7, 7, 0, 4, (1,)), DEPTH))
    if first_hit_ordinal != 43 or other_schedule_count != 153 or first_hit_ordinal + other_schedule_count != 196:
        raise ArithmeticError("old Q24 short-circuit schedule scope mismatch")

    with paths.q24_slices.open(newline="", encoding="utf-8") as handle:
        slice_rows = list(csv.DictReader(handle))
    if len(slice_rows) != 1:
        raise ValueError("old Q24 slice count mismatch")
    slice_row = slice_rows[0]
    expected_slice = {
        "edge_3": 21,
        "input_tuples": 2,
        "evaluated_tuples": 2,
        "survivor_tuples": 1,
        "eliminated_tuples": 1,
        "schedule_searches": 196,
        "bitset_searches": 196,
        "target_checks": 4,
    }
    if any(int(slice_row[name]) != value for name, value in expected_slice.items()):
        raise ValueError("old Q24 slice controls mismatch")
    if slice_row["status"] != "nonempty":
        raise ValueError("old Q24 slice status mismatch")

    with paths.q24_checkpoint.open(encoding="utf-8") as handle:
        checkpoint = json.load(handle)
    expected_checkpoint = {
        "status": "complete",
        "depth": DEPTH,
        "input_tuple_count": 17_530,
        "initial_maximum_edge_3": EDGE_3,
        "completed_slices": [EDGE_3],
        "evaluated_tuple_count": 2,
        "stopping_edge_3": EDGE_3,
        "stopping_slice_survivors": 1,
        "schedule_searches": 196,
        "bitset_searches": 196,
        "target_checks": 4,
    }
    if any(checkpoint.get(name) != value for name, value in expected_checkpoint.items()):
        raise ValueError("old Q24 checkpoint controls mismatch")

    with paths.q24_witnesses.open(encoding="utf-8") as handle:
        witness_rows = [json.loads(line) for line in handle if line.strip()]
    witness_key_fields = (
        "edge_2",
        "edge_3",
        "first_phase",
        "prefix_depth",
        "first_generator",
    )
    if (
        len(witness_rows) != 1
        or tuple(witness_rows[0][name] for name in witness_key_fields) != PREFIX_ITEM.key
        or witness_rows[0]["q"] != ANALYTIC_MULTIPLIER
    ):
        raise ValueError("old Q24 witness scope mismatch")

    return {
        "hashes": observed_hashes,
        "tuple_count": 2,
        "fixed_first_hit_schedule_ordinal": first_hit_ordinal,
        "fixed_total_schedule_count": len(fixed_schedules),
        "other_exhausted_schedule_count": other_schedule_count,
        "aggregate_evaluated_schedule_count": 196,
        "fixed_decision": "first compatible multiplier hit; not a decision for mu=1 or mu=3 over later schedules",
        "other_decision": "exhaustively eliminated through Q=24",
    }


def validate_provenance(paths: ProvenancePaths) -> dict[str, object]:
    """Reconstruct the Q20 boundary and certify the exact successor partition."""
    dependency_hashes = _validate_dependency_hashes()
    expected = validate_inputs(paths.top_tuples, paths.edges)
    q20_survivors = validate_prior_ledgers(
        paths.q20_depths,
        paths.q20_tuples,
        paths.q20_checkpoint,
        expected,
    )
    q20_boundary = tuple(item for item in q20_survivors if item.edge_3 == EDGE_3)
    if q20_boundary != Q20_BOUNDARY:
        raise ArithmeticError("Q20 boundary must contain exactly the two pinned tuples")

    q24 = _validate_q24_boundary(paths)
    allowed = tuple(range(1, PREFIX_ITEM.multiplier_quotient_max + 1, 2))
    margin = r14_margin(ANALYTIC_MULTIPLIER)
    if allowed != (*TARGET_MULTIPLIERS, ANALYTIC_MULTIPLIER) or margin != EXPECTED_R14_MARGIN or margin <= 0:
        raise ArithmeticError("R14 multiplier partition control failed")
    schedule_count = len(schedules(CELL, DEPTH))
    if schedule_count != EXPECTED_SCHEDULE_COUNT:
        raise ArithmeticError("fixed-cell schedule count mismatch")
    late_grouping = _validate_late_grouping()

    return {
        "row": {"n": ROW_N, "u": ROW_U, "z": ROW_Z},
        "depth": DEPTH,
        "cell": list(CELL.key),
        "dependency_hashes": dependency_hashes,
        "base_artifact_hashes": {
            "top_tuples": sha256_file(paths.top_tuples),
            "edges": sha256_file(paths.edges),
        },
        "q20": {
            "artifact_hashes": {
                "depths": sha256_file(paths.q20_depths),
                "tuples": sha256_file(paths.q20_tuples),
                "checkpoint": sha256_file(paths.q20_checkpoint),
            },
            "survivor_count": len(q20_survivors),
            "maximum_edge_3": max(item.edge_3 for item in q20_survivors),
            "boundary_tuples": [list(item.key) for item in q20_boundary],
        },
        "q24_old_boundary": q24,
        "r14": {
            "allowed_odd_multipliers_before_screen": list(allowed),
            "excluded_multiplier": ANALYTIC_MULTIPLIER,
            "exact_margin": margin,
            "remaining_multipliers": list(TARGET_MULTIPLIERS),
        },
        "successor": {
            "schedule_count": schedule_count,
            "late_schedule_count": 1,
            "early_schedule_count": schedule_count - 1,
            "target_count": len(TARGET_MULTIPLIERS),
            "late_grouping": late_grouping,
        },
    }


def target_residue(multiplier: int, depth: int) -> int:
    """Return the exact normalized target through ``depth`` bits."""
    return target_unit(PREFIX_ITEM, depth) * multiplier % (1 << depth)


def _prefix_schedule(schedule: Schedule) -> PrefixSchedule:
    return PrefixSchedule(schedule.second_phase, schedule.second_generator)


def _geometry_for_path(schedule: Schedule, path: tuple[int, ...]) -> str:
    if schedule.second_phase is None:
        return "late"
    offset = schedule.second_phase - CELL.first_phase
    previous, current = path[offset - 1], path[offset]
    if current < CELL.first_generator:
        return "overlap"
    if previous < CELL.first_generator:
        return "seam"
    return "gap"


def verified_witness(
    schedule: Schedule,
    depth: int,
    multiplier: int,
    path: tuple[int, ...],
) -> dict[str, object]:
    """Verify one hit with the engine, prefix tool, direct form, and raw form."""
    target = target_residue(multiplier, depth)
    engine_residue = engine_path_residue(CELL, schedule, path, depth)
    prefix_schedule = _prefix_schedule(schedule)
    prefix_residue = prefix_path_residue(PREFIX_ITEM, prefix_schedule, path, depth)
    if engine_residue != target or prefix_residue != target:
        raise ArithmeticError("normalized witness coordinate mismatch")
    if compatible_q(PREFIX_ITEM, prefix_residue, depth) != multiplier:
        raise ArithmeticError("prefix-tool multiplier reconstruction mismatch")

    direct, scaled = direct_collision_residue(
        PREFIX_ITEM,
        prefix_schedule,
        path,
        depth,
    )
    direct_target = direct_target_residue(PREFIX_ITEM, multiplier, depth)
    if direct != scaled or direct != direct_target:
        raise ArithmeticError("direct witness coordinate mismatch")

    raw_depth = depth + CELL.edge_2 - 2
    raw_modulus = 1 << raw_depth
    raw = 0
    for offset, prefix in enumerate(path):
        phase = CELL.first_phase + offset
        cap = cap_at(CELL, schedule, phase)
        if prefix >= cap:
            continue
        raw += (1 << (phase + prefix - 2)) * ((1 << (cap - prefix)) - 1) * pow(3, ROW_U - 1 - phase, raw_modulus)
    raw %= raw_modulus
    multiplier_full = 2 ** (CELL.edge_2 - 2) * 3**EDGE_3 * multiplier
    determinant = (pow(2, ROW_N, raw_modulus) - pow(3, ROW_U, raw_modulus)) % raw_modulus
    raw_target = multiplier_full * determinant % raw_modulus
    if raw != raw_target:
        raise ArithmeticError("raw witness coordinate mismatch")

    return {
        "edge_2": CELL.edge_2,
        "edge_3": EDGE_3,
        "first_phase": CELL.first_phase,
        "prefix_depth": CELL.prefix_depth,
        "first_generator": CELL.first_generator,
        "depth": depth,
        "multiplier": multiplier,
        "schedule": schedule.label,
        "second_phase": schedule.second_phase,
        "second_generator": schedule.second_generator,
        "geometry": _geometry_for_path(schedule, path),
        "path": list(path),
        "engine_residue": engine_residue,
        "prefix_residue": prefix_residue,
        "normalized_target": target,
        "direct_residue": direct,
        "direct_target": direct_target,
        "raw_residue": raw,
        "raw_target": raw_target,
        "raw_depth": raw_depth,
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
    record = {"event": event, "time_unix": time.time(), **payload}
    handle.write(json.dumps(record, sort_keys=True) + "\n")
    _durable_flush(handle)


def _summary_text(metadata: dict[str, object], paths: OutputPaths) -> str:
    return f"""# RWZ R21 Certificate 01 Operational Manifest

Status: {metadata["status"]}

## Exact Domain

- schema: `{metadata["schema_version"]}`
- tool SHA-256: `{metadata["tool_sha256"]}`
- displayed row: `(n,u,z)=({ROW_N},{ROW_U},{ROW_Z})`
- cell: `(edge_2,r,t_1,p_{{t_1}},a_1)=(5,21,5,0,2)`
- residual depth: `{metadata["depth"]}`
- target multipliers: `{metadata["multipliers"]}`
- schedules: `{metadata["schedule_count"]}`
- arithmetic: exact integers; dual forward/backward reachability
- verified-basin or state-size imports: none

## Current Counters

- completed schedules: `{metadata.get("completed_schedule_count", 0)}`
- dual reachability checks: `{metadata.get("dual_check_count", 0)}`
- completed targets: `{metadata.get("completed_target_count", 0)}`
- surviving targets: `{metadata.get("surviving_target_count", 0)}`
- active schedule: `{metadata.get("active_schedule", "pending")}`
- inner stage: `{metadata.get("inner_stage", "pending")}`

## Artifacts

- controls: `{paths.controls}`
- schedules: `{paths.schedules}`
- targets: `{paths.targets}`
- union: `{paths.union}`
- witnesses: `{paths.witnesses}`
- events: `{paths.events}`
- checkpoint: `{paths.checkpoint}`
- log: `{metadata["log_path"]}`

## Reproduction

- session: `{metadata["session_name"]}`
- command: `{metadata["command"]}`

## Scope Boundary

This run decides only the two registered multiplier targets in the fixed
two-cap prefix relaxation through residual depth Q={metadata["depth"]}. A
retained target is not a legal ideal, full-D zero, or cycle. No conclusion
uses a verified-basin or state-size bound.
"""


def run_probe(  # noqa: C901, PLR0912, PLR0915
    *,
    provenance_paths: ProvenancePaths,
    output_prefix: Path,
    heartbeat_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO = sys.stdout,
    depth: int = DEPTH,
    multipliers: tuple[int, ...] = TARGET_MULTIPLIERS,
) -> dict[str, object]:
    """Run the exact all-schedule dual-engine successor certificate."""
    if depth < 1:
        raise ValueError("depth must be positive")
    if not multipliers or any(value <= 0 or value % 2 == 0 for value in multipliers):
        raise ValueError("multipliers must be positive and odd")
    if len(set(multipliers)) != len(multipliers):
        raise ValueError("multipliers must be unique")
    canonical_run = depth == DEPTH and multipliers == TARGET_MULTIPLIERS

    paths = output_paths(output_prefix)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    claimed = tuple(
        candidate for path in paths.all_paths() for candidate in (path, path.with_suffix(path.suffix + ".tmp"))
    )
    existing = [path for path in claimed if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite existing output: {existing[0]}")

    controls = validate_provenance(provenance_paths)
    all_schedules = schedules(CELL, depth)
    if canonical_run and len(all_schedules) != EXPECTED_SCHEDULE_COUNT:
        raise ArithmeticError("canonical schedule cardinality mismatch")

    metadata: dict[str, object] = {
        "status": "running",
        "schema_version": SCHEMA_VERSION,
        "tool_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "canonical_run": canonical_run,
        "depth": depth,
        "multipliers": list(multipliers),
        "schedule_count": len(all_schedules),
        "provenance_controls": controls,
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
        "completed_schedule_count": 0,
        "dual_check_count": 0,
        "completed_target_count": 0,
        "surviving_target_count": 0,
        "matched_schedule_counts": {str(value): 0 for value in multipliers},
    }

    with paths.controls.open("x", encoding="utf-8") as handle:
        json.dump(controls, handle, indent=2, sort_keys=True)
        handle.write("\n")
        _durable_flush(handle)
    schedules_handle, schedules_writer = _open_csv(paths.schedules, SCHEDULE_FIELDS)
    targets_handle, targets_writer = _open_csv(paths.targets, TARGET_FIELDS)
    union_handle, union_writer = _open_csv(paths.union, UNION_FIELDS)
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
            _event(
                events_handle,
                "signal-boundary",
                signal=signal_name,
                stage=stage,
                current=current,
                total=total,
            )
            print(
                f"[signal-boundary] {signal_name} {stage} {current}/{total}",
                file=out,
                flush=True,
            )
            raise InterruptedError(f"received {signal_name}")
        now = time.monotonic()
        if now - last_output >= heartbeat_seconds:
            persist()
            _event(
                events_handle,
                "heartbeat",
                stage=stage,
                current=current,
                total=total,
            )
            print(
                f"[heartbeat] schedule={metadata.get('active_schedule')} stage={stage} {current}/{total}",
                file=out,
                flush=True,
            )
            last_output = now

    try:
        _event(
            events_handle,
            "start",
            command=command,
            schedules=len(all_schedules),
            targets=len(multipliers),
        )
        print(
            f"[start] r=21 cell={CELL.key} schedules={len(all_schedules)} targets={len(multipliers)}",
            file=out,
            flush=True,
        )
        start = time.monotonic()
        cell_union = 0
        geometry_union: dict[str, int] = {}
        peak = 0
        witness_ids: dict[int, str] = {}

        for ordinal, schedule in enumerate(all_schedules, 1):
            schedule_start = time.monotonic()
            metadata.update(
                {
                    "active_schedule_ordinal": ordinal,
                    "active_schedule": schedule.label,
                }
            )
            forward = forward_reachable(CELL, schedule, depth, progress=progress)
            backward = backward_reachable(CELL, schedule, depth, progress=progress)
            if forward.residues != backward:
                raise ArithmeticError(f"forward/backward mismatch at schedule {schedule.label}")
            metadata["dual_check_count"] = int(metadata["dual_check_count"]) + 1
            cell_union |= forward.residues
            peak = max(peak, forward.peak_state_count)
            for name, bits in forward.geometry_residues.items():
                geometry_union[name] = geometry_union.get(name, 0) | bits

            matched: list[int] = []
            for multiplier in multipliers:
                target = target_residue(multiplier, depth)
                if not (forward.residues >> target) & 1:
                    continue
                matched.append(multiplier)
                key = str(multiplier)
                matched_counts = metadata["matched_schedule_counts"]
                if not isinstance(matched_counts, dict):
                    raise TypeError("matched-schedule counters lost their mapping")
                matched_counts[key] = int(matched_counts[key]) + 1
                if multiplier in witness_ids:
                    continue
                path = reconstruct_path(
                    CELL,
                    schedule,
                    depth,
                    target,
                    progress=progress,
                )
                if path is None:
                    raise ArithmeticError("reachable target lacked a reconstructed path")
                witness = verified_witness(schedule, depth, multiplier, path)
                witness_id = f"w{len(witness_ids) + 1:02d}"
                witness_ids[multiplier] = witness_id
                witnesses_handle.write(
                    json.dumps(
                        {
                            "witness_id": witness_id,
                            "first_hit_schedule_ordinal": ordinal,
                            **witness,
                        },
                        sort_keys=True,
                    )
                    + "\n"
                )
                _durable_flush(witnesses_handle)
                _event(
                    events_handle,
                    "witness",
                    witness_id=witness_id,
                    multiplier=multiplier,
                    schedule_ordinal=ordinal,
                )

            schedules_writer.writerow(
                {
                    "edge_2": CELL.edge_2,
                    "edge_3": EDGE_3,
                    "first_phase": CELL.first_phase,
                    "prefix_depth": CELL.prefix_depth,
                    "first_generator": CELL.first_generator,
                    "depth": depth,
                    "schedule_ordinal": ordinal,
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
                schedule_ordinal=ordinal,
                schedule=schedule.label,
                matched_multipliers=matched,
            )
            print(
                f"[schedule] {ordinal}/{len(all_schedules)} {schedule.label} "
                f"residues={forward.residues.bit_count()} matches={matched}",
                file=out,
                flush=True,
            )
            last_output = time.monotonic()
            if pending_signal is not None:
                raise InterruptedError(f"received {signal.Signals(pending_signal).name}")

        surviving = 0
        matched_counts = metadata["matched_schedule_counts"]
        if not isinstance(matched_counts, dict):
            raise TypeError("matched-schedule counters lost their mapping")
        for multiplier in multipliers:
            target = target_residue(multiplier, depth)
            status = "survived" if (cell_union >> target) & 1 else "eliminated"
            if status == "survived":
                surviving += 1
            targets_writer.writerow(
                {
                    "edge_2": CELL.edge_2,
                    "edge_3": EDGE_3,
                    "first_phase": CELL.first_phase,
                    "prefix_depth": CELL.prefix_depth,
                    "first_generator": CELL.first_generator,
                    "depth": depth,
                    "multiplier": multiplier,
                    "target": target,
                    "status": status,
                    "matched_schedule_count": matched_counts[str(multiplier)],
                    "witness_id": witness_ids.get(multiplier, ""),
                }
            )
            metadata["completed_target_count"] = int(metadata["completed_target_count"]) + 1
        _durable_flush(targets_handle)

        modulus = 1 << depth
        union_writer.writerow(
            {
                "edge_2": CELL.edge_2,
                "edge_3": EDGE_3,
                "first_phase": CELL.first_phase,
                "prefix_depth": CELL.prefix_depth,
                "first_generator": CELL.first_generator,
                "depth": depth,
                "multipliers": json.dumps(multipliers, separators=(",", ":")),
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
                "elapsed_seconds": f"{time.monotonic() - start:.6f}",
            }
        )
        _durable_flush(union_handle)

        metadata.update(
            {
                "status": "complete",
                "outcome": "all_targets_eliminated" if surviving == 0 else "target_witnesses_retained",
                "surviving_target_count": surviving,
                "reachable_residue_count": cell_union.bit_count(),
                "reachable_sha256": _bitset_sha256(cell_union, modulus),
                "active_schedule": None,
                "inner_stage": "complete",
            }
        )
        persist()
        _event(events_handle, "complete", **metadata)
        print(
            f"[complete] targets={len(multipliers)} survivors={surviving} schedules={len(all_schedules)}",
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
        schedules_handle.close()
        targets_handle.close()
        union_handle.close()
        witnesses_handle.close()
        events_handle.close()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--top-tuples", required=True, type=Path)
    parser.add_argument("--edges", required=True, type=Path)
    parser.add_argument("--q20-depths", required=True, type=Path)
    parser.add_argument("--q20-tuples", required=True, type=Path)
    parser.add_argument("--q20-checkpoint", required=True, type=Path)
    parser.add_argument("--q24-tuples", required=True, type=Path)
    parser.add_argument("--q24-slices", required=True, type=Path)
    parser.add_argument("--q24-checkpoint", required=True, type=Path)
    parser.add_argument("--q24-witnesses", required=True, type=Path)
    parser.add_argument("--output-prefix", required=True, type=Path)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", required=True, type=Path)
    parser.add_argument("--command", required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    provenance_paths = ProvenancePaths(
        top_tuples=args.top_tuples,
        edges=args.edges,
        q20_depths=args.q20_depths,
        q20_tuples=args.q20_tuples,
        q20_checkpoint=args.q20_checkpoint,
        q24_tuples=args.q24_tuples,
        q24_slices=args.q24_slices,
        q24_checkpoint=args.q24_checkpoint,
        q24_witnesses=args.q24_witnesses,
    )
    run_probe(
        provenance_paths=provenance_paths,
        output_prefix=args.output_prefix,
        heartbeat_seconds=args.heartbeat_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=args.command,
    )


if __name__ == "__main__":
    main()
