#!/usr/bin/env python3
"""Exact carrier transition audit for prefix refinement (1,1) to (2,1)."""

from __future__ import annotations

import argparse
import csv
import json
import shlex
import signal
import sys
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_ia142_ar0a import RowSpec, parse_rows
from tools.probe_ia142_ar0b import (
    EXPECTED_HASHES,
    CanonicalProfile,
    _chart_profiles,
    _durable_flush,
    _stable_key,
    _write_atomic,
    _write_jsonl,
    input_paths,
    load_profiles,
)
from tools.probe_ia142_ar1b import (
    CompiledFiber,
    SpectrumTarget,
    compile_fibers,
    compiled_state,
    spectrum_targets,
)

SCHEMA_VERSION = "ia14.2-ar1c-v1"
DEFAULT_ROWS = "19:10,19:11,20:11"
PINNED_FIBERS = {(19, 10): 383, (19, 11): 405, (20, 11): 567}
PINNED_ZERO_COUNTS = {(19, 10): (2, 0), (19, 11): (10, 0), (20, 11): (43, 0)}

FIBER_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "fiber_index",
    "support",
    "prefix_1",
    "prefix_2",
    "suffix",
    "profiles",
    "profile_indexes_json",
    "variable_coordinates",
    "p_minus_json",
    "p_plus_json",
    "rho_minus",
    "rho_plus",
)
TARGET_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "target_index",
    "target_kind",
    "target_rank",
    "profile_index",
    "target_residue",
    "fibers",
    "fiber_checks",
    "lift_0",
    "lift_1",
    "false_hard_1",
    "false_hard_2",
    "stay_hard",
    "drop",
    "enter",
    "stay_easy",
    "target_bearing_stay",
    "count_invariant",
    "carrierwise_identical",
    "balanced_exchange",
    "disposition",
)
TRANSITION_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "target_index",
    "target_kind",
    "target_rank",
    "target_residue",
    "fiber_index",
    "support",
    "prefix_1",
    "prefix_2",
    "suffix",
    "profiles",
    "variable_coordinates",
    "rho_minus",
    "rho_plus",
    "state_1",
    "state_2",
    "state_lift",
    "target_numerator_1",
    "target_numerator_2",
    "hard_1",
    "hard_2",
    "target_bearing",
    "false_hard_1",
    "false_hard_2",
    "disposition",
)
ROW_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "denominator",
    "profiles",
    "fibers",
    "targets",
    "fiber_checks",
    "hard_transition_records",
    "legal_targets",
    "legal_carrierwise_identity",
    "legal_balanced_exchange",
    "legal_positive_exchange",
    "legal_total_drops",
    "legal_total_enters",
    "zero_false_hard_1",
    "zero_false_hard_2",
    "zero_drops",
    "zero_enters",
    "disposition",
    "status",
)


@dataclass(frozen=True)
class OutputPaths:
    fibers: Path
    targets: Path
    transitions: Path
    rows: Path
    failures: Path
    events: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return (
            self.fibers,
            self.targets,
            self.transitions,
            self.rows,
            self.failures,
            self.events,
        )

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


@dataclass(frozen=True)
class PairedFiber:
    index: int
    first: CompiledFiber
    second: CompiledFiber
    profile_indexes: tuple[int, ...]


@dataclass
class DeferredSignal:
    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


class ProbeStopped(RuntimeError):
    """Internal cooperative-stop marker."""


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        fibers=prefix.with_name(prefix.name + "-fibers.csv"),
        targets=prefix.with_name(prefix.name + "-targets.csv"),
        transitions=prefix.with_name(prefix.name + "-transitions.csv"),
        rows=prefix.with_name(prefix.name + "-rows.csv"),
        failures=prefix.with_name(prefix.name + "-failures.jsonl"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def _membership(compiled: CompiledFiber) -> tuple[int, ...]:
    return tuple(sorted(profile.source.index for profile in compiled.fiber.profiles))


def pair_prefix_fibers(
    profiles: Sequence[CanonicalProfile],
    spec: RowSpec,
) -> tuple[PairedFiber, ...]:
    chart = _chart_profiles(profiles, spec, 0)
    first = compile_fibers(chart, spec=spec, b=1, c=1)
    second = compile_fibers(chart, spec=spec, b=2, c=1)
    second_by_membership = {_membership(compiled): compiled for compiled in second}
    if len(second_by_membership) != len(second) or len(first) != len(second):
        raise ArithmeticError("prefix carrier partitions differ in fiber count or membership uniqueness")

    pairs = []
    for index, left in enumerate(first, start=1):
        membership = _membership(left)
        right = second_by_membership.get(membership)
        if right is None:
            raise ArithmeticError("prefix carrier partitions do not have identical profile fibers")
        left_key = left.fiber.key
        right_key = right.fiber.key
        if (
            left_key.support != right_key.support
            or left_key.suffix != right_key.suffix
            or right_key.prefix[:1] != left_key.prefix
        ):
            raise ArithmeticError("paired prefix carriers disagree outside the added bit")
        if (
            left.fiber.rho_minus != right.fiber.rho_minus
            or left.fiber.rho_plus != right.fiber.rho_plus
            or left.fiber.p_minus != right.fiber.p_minus
            or left.fiber.p_plus != right.fiber.p_plus
        ):
            raise ArithmeticError("paired prefix carrier envelopes disagree")
        pairs.append(PairedFiber(index, left, right, membership))
    return tuple(pairs)


def _target_own_fiber(
    target: SpectrumTarget,
    paired: Sequence[PairedFiber],
) -> int | None:
    if target.profile is None:
        return None
    matches = [fiber.index for fiber in paired if target.profile.index in fiber.profile_indexes]
    if len(matches) != 1:
        raise ArithmeticError("planted target does not have exactly one paired carrier")
    return matches[0]


def _transition_name(false_1: bool, false_2: bool) -> str:
    if false_1 and false_2:
        return "stay_hard"
    if false_1:
        return "drop"
    if false_2:
        return "enter"
    return "stay_easy"


def audit_target(  # noqa: C901, PLR0915
    *,
    spec: RowSpec,
    target: SpectrumTarget,
    paired: Sequence[PairedFiber],
    row_index: int,
    transition_writer: csv.DictWriter,
    state: dict[str, object],
    stop_if_requested: object,
    heartbeat: object,
) -> tuple[dict[str, object], dict[str, object]]:
    own_fiber = _target_own_fiber(target, paired)
    counts = {
        "lift_0": 0,
        "lift_1": 0,
        "false_hard_1": 0,
        "false_hard_2": 0,
        "stay_hard": 0,
        "drop": 0,
        "enter": 0,
        "stay_easy": 0,
        "target_bearing_stay": 0,
        "transition_records": 0,
    }
    last_context: dict[str, object] = {}
    for pair in paired:
        stop_if_requested()
        state["current_fiber"] = pair.index
        first = pair.first
        second = pair.second
        state_1 = compiled_state(first, target.residue)
        state_2 = compiled_state(second, target.residue)
        if state_2 % 6 != state_1 or state_2 - state_1 not in {0, 6}:
            raise ArithmeticError("prefix CRT state does not refine by a binary six-state lift")
        lift = (state_2 - state_1) // 6
        counts[f"lift_{lift}"] += 1
        numerator_1 = target.residue + state_1 * spec.denominator
        numerator_2 = target.residue + state_2 * spec.denominator
        fiber = first.fiber
        hard_1 = fiber.rho_minus <= numerator_1 <= fiber.rho_plus
        hard_2 = fiber.rho_minus <= numerator_2 <= fiber.rho_plus
        target_bearing = own_fiber == pair.index
        if target_bearing:
            quotient = (target.profile.numerator - target.residue) // spec.denominator
            if state_1 != quotient or state_2 != quotient or not hard_1 or not hard_2:
                raise ArithmeticError("target-bearing carrier failed exact quotient persistence")
            counts["target_bearing_stay"] += 1
        false_1 = hard_1 and not target_bearing
        false_2 = hard_2 and not target_bearing
        disposition = _transition_name(false_1, false_2)
        counts[disposition] += 1
        counts["false_hard_1"] += int(false_1)
        counts["false_hard_2"] += int(false_2)
        state["fiber_checks"] = int(state["fiber_checks"]) + 1
        last_context = {
            "row_index": row_index,
            "n": spec.n,
            "u": spec.u,
            "target_index": target.index,
            "target_residue": target.residue,
            "fiber_index": pair.index,
            "carrier_1": _stable_key(first.fiber.key),
            "carrier_2": _stable_key(second.fiber.key),
            "profile_indexes": pair.profile_indexes,
            "state_1": state_1,
            "state_2": state_2,
            "target_numerator_1": numerator_1,
            "target_numerator_2": numerator_2,
            "rho_minus": fiber.rho_minus,
            "rho_plus": fiber.rho_plus,
        }
        if hard_1 or hard_2:
            transition_writer.writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "row_index": row_index,
                    "n": spec.n,
                    "u": spec.u,
                    "z": spec.z,
                    "target_index": target.index,
                    "target_kind": target.kind,
                    "target_rank": "" if target.rank is None else target.rank,
                    "target_residue": target.residue,
                    "fiber_index": pair.index,
                    "support": json.dumps(fiber.key.support, separators=(",", ":")),
                    "prefix_1": "".join(map(str, first.fiber.key.prefix)),
                    "prefix_2": "".join(map(str, second.fiber.key.prefix)),
                    "suffix": "".join(map(str, fiber.key.suffix)),
                    "profiles": len(fiber.profiles),
                    "variable_coordinates": fiber.variable_coordinates,
                    "rho_minus": fiber.rho_minus,
                    "rho_plus": fiber.rho_plus,
                    "state_1": state_1,
                    "state_2": state_2,
                    "state_lift": lift,
                    "target_numerator_1": numerator_1,
                    "target_numerator_2": numerator_2,
                    "hard_1": int(hard_1),
                    "hard_2": int(hard_2),
                    "target_bearing": int(target_bearing),
                    "false_hard_1": int(false_1),
                    "false_hard_2": int(false_2),
                    "disposition": "target_bearing" if target_bearing else disposition,
                }
            )
            counts["transition_records"] += 1
            state["transitions"] = int(state["transitions"]) + 1
        heartbeat()

    if target.kind == "planted" and counts["target_bearing_stay"] != 1:
        raise ArithmeticError("planted target-bearing carrier count mismatch")
    if target.kind == "zero" and counts["target_bearing_stay"] != 0:
        raise ArithmeticError("zero unexpectedly has a target-bearing carrier")
    if sum(counts[name] for name in ("stay_hard", "drop", "enter", "stay_easy")) != len(paired):
        raise ArithmeticError("transition dispositions do not partition the carriers")
    count_invariant = counts["false_hard_1"] == counts["false_hard_2"]
    carrierwise = counts["drop"] == counts["enter"] == 0
    exchange = counts["drop"] == counts["enter"] and counts["drop"] > 0
    disposition = "carrierwise_identity" if carrierwise else "balanced_exchange" if exchange else "count_change"
    record = {
        "schema_version": SCHEMA_VERSION,
        "row_index": row_index,
        "n": spec.n,
        "u": spec.u,
        "z": spec.z,
        "target_index": target.index,
        "target_kind": target.kind,
        "target_rank": "" if target.rank is None else target.rank,
        "profile_index": "" if target.profile is None else target.profile.index,
        "target_residue": target.residue,
        "fibers": len(paired),
        "fiber_checks": len(paired),
        **{
            name: counts[name]
            for name in (
                "lift_0",
                "lift_1",
                "false_hard_1",
                "false_hard_2",
                "stay_hard",
                "drop",
                "enter",
                "stay_easy",
                "target_bearing_stay",
            )
        },
        "count_invariant": int(count_invariant),
        "carrierwise_identical": int(carrierwise),
        "balanced_exchange": int(exchange),
        "disposition": disposition,
    }
    return record, {"counts": counts, "context": last_context}


def _summary_text(
    state: dict[str, object],
    rows: Sequence[RowSpec],
    paths: OutputPaths,
    *,
    input_prefix: Path,
    session_name: str,
    command: str,
    log_path: Path,
) -> str:
    domain = ", ".join(f"({row.n},{row.u},{row.z})" for row in rows)
    return f"""# IA14.2 AR-1c Prefix-Transition Audit — Operational Manifest

Status: {state["status"]}

Exact domain: {domain}

- schema: `{SCHEMA_VERSION}`
- input prefix: `{input_prefix}`
- transition: `(1,1) -> (2,1)`
- session: `{session_name}`
- command: `{command}`
- status check: `screen -ls | rg {session_name}`
- log: `{log_path}`
- completed rows: {state["rows_completed"]}/{len(rows)}
- accepted canonical profiles: {state["profiles"]}
- paired carrier fibers: {state["fibers"]}
- completed target audits: {state["targets"]}
- completed target/fiber checks: {state["fiber_checks"]}
- hard-incidence transition records: {state["transitions"]}
- carrierwise-identity rows: {state["identity_rows"]}
- balanced-exchange rows: {state["exchange_rows"]}
- panel disposition: {state["panel_disposition"]}
- current stage: {state["current_stage"]}
- current row: {state["current_row"]}
- current target: {state["current_target"]}
- current fiber: {state["current_fiber"]}
- stopped by: {state["stopped_by"]}
- failure: {state["failure"]}

Artifacts: `{paths.fibers}`, `{paths.targets}`, `{paths.transitions}`,
`{paths.rows}`, `{paths.failures}`, `{paths.events}`, `{paths.checkpoint}`.

This manifest records an exact canonical prefix-carrier transition audit. It
does not establish an all-row target distinction or scale transition.
"""


def run_probe(  # noqa: C901, PLR0915
    *,
    rows: Sequence[RowSpec],
    input_prefix: Path,
    output_prefix: Path,
    target_checkpoint_every: int,
    heartbeat_seconds: float,
    wall_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    expected_hashes: dict[str, str] | None = EXPECTED_HASHES,
    pinned_fibers: dict[tuple[int, int], int] | None = PINNED_FIBERS,
    pinned_zero_counts: dict[tuple[int, int], tuple[int, int]] | None = PINNED_ZERO_COUNTS,
    enforce_legal_count_identity: bool = True,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    if target_checkpoint_every < 1 or heartbeat_seconds <= 0 or wall_seconds <= 0:
        raise ValueError("checkpoint and time controls must be positive")
    inputs = input_paths(input_prefix)
    paths = output_paths(output_prefix)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    if existing := [path for path in paths.all_paths() if path.exists()]:
        raise FileExistsError(f"refusing to overwrite {existing[0]}")

    state: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running",
        "rows_total": len(rows),
        "rows_completed": 0,
        "profiles": 0,
        "fibers": 0,
        "targets": 0,
        "fiber_checks": 0,
        "transitions": 0,
        "identity_rows": 0,
        "exchange_rows": 0,
        "panel_disposition": None,
        "current_stage": "opening",
        "current_row": None,
        "current_target": None,
        "current_fiber": None,
        "stopped_by": None,
        "failure": None,
        "started_unix": time.time(),
        "updated_unix": time.time(),
    }
    context: dict[str, object] = {}
    deferred = DeferredSignal()
    old_handlers = {signum: signal.signal(signum, deferred.request) for signum in (signal.SIGINT, signal.SIGTERM)}
    start = time.monotonic()
    last_heartbeat = start

    handles = [path.open("x", newline="", encoding="utf-8") for path in paths.streams()]
    fibers_handle, targets_handle, transitions_handle, rows_handle, failures_handle, events_handle = handles
    fiber_writer = csv.DictWriter(fibers_handle, fieldnames=FIBER_FIELDS)
    target_writer = csv.DictWriter(targets_handle, fieldnames=TARGET_FIELDS)
    transition_writer = csv.DictWriter(transitions_handle, fieldnames=TRANSITION_FIELDS)
    row_writer = csv.DictWriter(rows_handle, fieldnames=ROW_FIELDS)
    for writer in (fiber_writer, target_writer, transition_writer, row_writer):
        writer.writeheader()
    for handle in handles:
        _durable_flush(handle)

    def persist() -> None:
        for handle in handles:
            _durable_flush(handle)
        state["updated_unix"] = time.time()
        _write_atomic(paths.checkpoint, json.dumps(state, indent=2, sort_keys=True) + "\n")
        _write_atomic(
            paths.summary,
            _summary_text(
                state,
                rows,
                paths,
                input_prefix=input_prefix,
                session_name=session_name,
                command=command,
                log_path=log_path,
            ),
        )

    def stop_if_requested() -> None:
        if deferred.signal_name:
            state["stopped_by"] = deferred.signal_name
            raise ProbeStopped
        if time.monotonic() - start >= wall_seconds:
            state["stopped_by"] = "wall_seconds"
            raise ProbeStopped

    def heartbeat(*, force: bool = False) -> None:
        nonlocal last_heartbeat
        now = time.monotonic()
        if force or now - last_heartbeat >= heartbeat_seconds:
            persist()
            print(
                f"[heartbeat] stage={state['current_stage']} row={state['current_row']} "
                f"target={state['current_target']} fiber={state['current_fiber']} "
                f"checks={state['fiber_checks']} elapsed={now - start:.2f}s",
                file=out,
                flush=True,
            )
            last_heartbeat = now

    try:
        _write_jsonl(
            events_handle,
            {
                "schema_version": SCHEMA_VERSION,
                "event": "start",
                "rows": [asdict(row) for row in rows],
                "input_hashes": expected_hashes,
                "pinned_fibers": (
                    None if pinned_fibers is None else {f"{n}:{u}": v for (n, u), v in pinned_fibers.items()}
                ),
                "pinned_zero_counts": (
                    None if pinned_zero_counts is None else {f"{n}:{u}": v for (n, u), v in pinned_zero_counts.items()}
                ),
                "session": session_name,
                "command": command,
            },
            durable=True,
        )
        persist()
        state["current_stage"] = "input_audit"
        profiles_by_row = load_profiles(inputs=inputs, rows=rows, expected_hashes=expected_hashes)
        state["profiles"] = sum(len(profiles) for profiles in profiles_by_row.values())
        persist()

        for row_index, spec in enumerate(rows, start=1):
            stop_if_requested()
            profiles = profiles_by_row[(spec.n, spec.u)]
            state["current_row"] = {"row_index": row_index, **asdict(spec)}
            state["current_stage"] = "pair_fibers"
            if 6 * spec.denominator <= max(profile.numerator for profile in profiles):
                raise ArithmeticError("the (1,1) transition origin is not saturated")
            paired = pair_prefix_fibers(profiles, spec)
            if pinned_fibers is not None and len(paired) != pinned_fibers.get((spec.n, spec.u)):
                raise ArithmeticError("pinned carrier-fiber count mismatch")
            state["fibers"] = int(state["fibers"]) + len(paired)
            for pair in paired:
                fiber = pair.first.fiber
                fiber_writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "row_index": row_index,
                        "n": spec.n,
                        "u": spec.u,
                        "z": spec.z,
                        "fiber_index": pair.index,
                        "support": json.dumps(fiber.key.support, separators=(",", ":")),
                        "prefix_1": "".join(map(str, pair.first.fiber.key.prefix)),
                        "prefix_2": "".join(map(str, pair.second.fiber.key.prefix)),
                        "suffix": "".join(map(str, fiber.key.suffix)),
                        "profiles": len(fiber.profiles),
                        "profile_indexes_json": json.dumps(pair.profile_indexes, separators=(",", ":")),
                        "variable_coordinates": fiber.variable_coordinates,
                        "p_minus_json": json.dumps(fiber.p_minus, separators=(",", ":")),
                        "p_plus_json": json.dumps(fiber.p_plus, separators=(",", ":")),
                        "rho_minus": fiber.rho_minus,
                        "rho_plus": fiber.rho_plus,
                    }
                )
            persist()

            targets = spectrum_targets(profiles, spec)
            row_transition_start = int(state["transitions"])
            legal_identity = legal_exchange = legal_positive_exchange = 0
            legal_drops = legal_enters = 0
            zero_record: dict[str, object] | None = None
            for target in targets:
                stop_if_requested()
                state["current_stage"] = "target_transitions"
                state["current_target"] = {
                    "index": target.index,
                    "kind": target.kind,
                    "rank": target.rank,
                    "residue": target.residue,
                }
                record, audit = audit_target(
                    spec=spec,
                    target=target,
                    paired=paired,
                    row_index=row_index,
                    transition_writer=transition_writer,
                    state=state,
                    stop_if_requested=stop_if_requested,
                    heartbeat=heartbeat,
                )
                context = audit["context"]
                if target.kind == "planted":
                    if enforce_legal_count_identity and not int(record["count_invariant"]):
                        raise ArithmeticError("AR-1b legal target count identity failed")
                    legal_identity += int(record["carrierwise_identical"])
                    legal_exchange += int(record["balanced_exchange"])
                    legal_positive_exchange += int(record["drop"]) > 0
                    legal_drops += int(record["drop"])
                    legal_enters += int(record["enter"])
                else:
                    zero_record = record
                target_writer.writerow(record)
                state["targets"] = int(state["targets"]) + 1
                if int(state["targets"]) % target_checkpoint_every == 0:
                    heartbeat(force=True)

            if zero_record is None:
                raise ArithmeticError("zero transition record is missing")
            pinned_zero = None if pinned_zero_counts is None else pinned_zero_counts.get((spec.n, spec.u))
            observed_zero = int(zero_record["false_hard_1"]), int(zero_record["false_hard_2"])
            if pinned_zero is not None and observed_zero != pinned_zero:
                raise ArithmeticError(f"pinned zero transition mismatch: {observed_zero} != {pinned_zero}")
            if int(zero_record["drop"]) != observed_zero[0] or int(zero_record["enter"]) != 0:
                raise ArithmeticError("zero transition is not an all-drop resolution")

            legal_targets = len(targets) - 1
            if legal_identity + legal_exchange != legal_targets:
                raise ArithmeticError("legal transition dispositions do not cover every target")
            row_disposition = "carrierwise_identity" if legal_identity == legal_targets else "balanced_exchange"
            state["identity_rows"] = int(state["identity_rows"]) + int(row_disposition == "carrierwise_identity")
            state["exchange_rows"] = int(state["exchange_rows"]) + int(row_disposition == "balanced_exchange")
            row_transitions = int(state["transitions"]) - row_transition_start
            row_writer.writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "row_index": row_index,
                    "n": spec.n,
                    "u": spec.u,
                    "z": spec.z,
                    "denominator": spec.denominator,
                    "profiles": len(profiles),
                    "fibers": len(paired),
                    "targets": len(targets),
                    "fiber_checks": len(paired) * len(targets),
                    "hard_transition_records": row_transitions,
                    "legal_targets": legal_targets,
                    "legal_carrierwise_identity": legal_identity,
                    "legal_balanced_exchange": legal_exchange,
                    "legal_positive_exchange": legal_positive_exchange,
                    "legal_total_drops": legal_drops,
                    "legal_total_enters": legal_enters,
                    "zero_false_hard_1": zero_record["false_hard_1"],
                    "zero_false_hard_2": zero_record["false_hard_2"],
                    "zero_drops": zero_record["drop"],
                    "zero_enters": zero_record["enter"],
                    "disposition": row_disposition,
                    "status": "complete",
                }
            )
            state["rows_completed"] = int(state["rows_completed"]) + 1
            state["current_target"] = None
            state["current_fiber"] = None
            _write_jsonl(
                events_handle,
                {
                    "schema_version": SCHEMA_VERSION,
                    "event": "row_complete",
                    "row_index": row_index,
                    "fibers": len(paired),
                    "legal_identity": legal_identity,
                    "legal_exchange": legal_exchange,
                    "legal_drops": legal_drops,
                    "legal_enters": legal_enters,
                    "zero_counts": observed_zero,
                    "disposition": row_disposition,
                },
                durable=True,
            )
            persist()
            print(
                f"[row_complete] row={row_index}/{len(rows)} n={spec.n} u={spec.u} "
                f"fibers={len(paired)} identity={legal_identity} exchange={legal_exchange} "
                f"drops={legal_drops} enters={legal_enters} zero={observed_zero} "
                f"disposition={row_disposition}",
                file=out,
                flush=True,
            )

        state["panel_disposition"] = (
            "carrierwise_identity"
            if int(state["identity_rows"]) == len(rows)
            else "balanced_exchange"
            if int(state["exchange_rows"]) == len(rows)
            else "mixed"
        )
        state["status"] = "complete"
        state["current_stage"] = "complete"
        state["current_row"] = None
        state["current_target"] = None
        state["current_fiber"] = None
        persist()
        elapsed = time.monotonic() - start
        _write_jsonl(
            events_handle,
            {
                "schema_version": SCHEMA_VERSION,
                "event": "complete",
                "elapsed_seconds": elapsed,
                "panel_disposition": state["panel_disposition"],
            },
            durable=True,
        )
        print(
            f"[complete] rows={state['rows_completed']} targets={state['targets']} "
            f"checks={state['fiber_checks']} transitions={state['transitions']} "
            f"disposition={state['panel_disposition']} elapsed={elapsed:.2f}s",
            file=out,
            flush=True,
        )
    except ProbeStopped:
        state["status"] = "partial"
        state["current_stage"] = "stopped"
        persist()
        _write_jsonl(
            events_handle,
            {"schema_version": SCHEMA_VERSION, "event": "stopped", "context": context, "state": state},
            durable=True,
        )
        print(f"[stopped] by={state['stopped_by']} context={context}", file=out, flush=True)
    except Exception as exc:
        state["status"] = "failed"
        state["current_stage"] = "failed"
        state["failure"] = f"{type(exc).__name__}: {exc}"
        failure = {"schema_version": SCHEMA_VERSION, "failure": state["failure"], "context": context}
        _write_jsonl(failures_handle, failure, durable=True)
        _write_jsonl(events_handle, {"event": "failure", **failure}, durable=True)
        persist()
        print(f"[failure] {failure}", file=out, flush=True)
        raise
    finally:
        for handle in handles:
            handle.close()
        for signum, handler in old_handlers.items():
            signal.signal(signum, handler)
    return state


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", default=DEFAULT_ROWS)
    parser.add_argument(
        "--input-prefix",
        type=Path,
        default=Path("working_data/cross-row-structure/IA14-hc0-01"),
    )
    parser.add_argument(
        "--output-prefix",
        type=Path,
        default=Path("working_data/cross-row-structure/IA14.2-ar1c-01"),
    )
    parser.add_argument("--target-checkpoint-every", type=int, default=100)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--wall-seconds", type=float, default=600.0)
    parser.add_argument("--session-name", default="ia142_ar1c_01")
    parser.add_argument(
        "--log-path",
        type=Path,
        default=Path("working_data/cross-row-structure/IA14.2-ar1c-01.log"),
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    command = shlex.join([str(Path(__file__)), *(sys.argv[1:] if argv is None else argv)])
    run_probe(
        rows=parse_rows(args.rows),
        input_prefix=args.input_prefix,
        output_prefix=args.output_prefix,
        target_checkpoint_every=args.target_checkpoint_every,
        heartbeat_seconds=args.heartbeat_seconds,
        wall_seconds=args.wall_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=command,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
