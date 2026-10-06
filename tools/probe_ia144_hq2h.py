#!/usr/bin/env python3
"""Trace exact zero and control frontiers from hardness to reconstruction."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import shlex
import signal
import sys
import threading
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_ia142_ar0a import CarrierKey, RowSpec, parse_rows
from tools.probe_ia142_ar0b import (
    CanonicalProfile,
    ChartProfile,
    TargetSpec,
    _chart_profiles,
    _durable_flush,
    _stable_key,
    _targets,
    _write_atomic,
    _write_jsonl,
    carrier_key,
)
from tools.probe_ia142_ar1b import CompiledFiber, compile_fibers, compiled_state
from tools.probe_ia144_hq1a import (
    PINNED_DENOMINATOR,
    PINNED_INPUT_HASH,
    PINNED_MECHANICAL_NUMERATOR,
    PINNED_PROFILES,
    candidate_window,
    load_ap2a_profiles,
)

SCHEMA_VERSION = "ia14.4-hq2h-v1"
DEFAULT_ROW = "27:17"
BASELINE_EXPECTED = {
    "zero": (0, 2_752, 2_938),
    "low": (2_069_966, 2_761, 2_934),
    "middle": (343_122, 2_750, 2_939),
    "high": (63_251, 2_746, 2_932),
}
BASELINE_WORST = {
    "fiber_index": 17,
    "profiles": 20_423,
    "variable_coordinates": 12,
    "prefix": "11",
    "suffix": "1000",
    "first": 31,
    "last": 55,
    "count": 3,
}

PAIR_FIELDS = (
    "schema_version",
    "path",
    "step",
    "b",
    "c",
    "modulus",
    "budget_bits",
    "target_name",
    "target_kind",
    "target_residue",
    "fibers",
    "maximum_fiber_size",
    "maximum_variable_coordinates",
    "reconstructive",
    "hard_fibers",
    "false_hard_fibers",
    "candidate_incidences",
    "maximum_candidates",
    "target_profiles",
    "target_bearing_fibers",
    "previous_worst_descendants",
    "previous_worst_hard_descendants",
    "easy_parent_entries",
    "resolved",
    "worst_fiber_index",
    "worst_candidate_count",
    "worst_fiber_size",
    "worst_variable_coordinates",
)
HARD_FIELDS = (
    "schema_version",
    "path",
    "step",
    "b",
    "c",
    "target_name",
    "target_kind",
    "target_residue",
    "fiber_index",
    "carrier_key",
    "parent_key",
    "previous_worst_descendant",
    "profiles",
    "variable_coordinates",
    "rho_minus",
    "rho_plus",
    "state",
    "first_quotient",
    "last_quotient",
    "candidate_count",
    "target_bearing_profiles",
    "false_hard",
)
PATH_FIELDS = (
    "schema_version",
    "path",
    "declared_pairs",
    "completed_pairs",
    "target_name",
    "target_kind",
    "first_resolution_step",
    "resolution_b",
    "resolution_c",
    "resolution_modulus",
    "reconstruction_step",
    "reconstruction_b",
    "reconstruction_c",
    "reconstruction_modulus",
    "step_margin",
    "bit_margin",
    "path_class",
    "last_hard_step",
    "last_hard_b",
    "last_hard_c",
    "last_hard_worst_fiber",
)


@dataclass(frozen=True)
class OutputPaths:
    pairs: Path
    hard: Path
    paths: Path
    witnesses: Path
    failures: Path
    events: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return (
            self.pairs,
            self.hard,
            self.paths,
            self.witnesses,
            self.failures,
            self.events,
        )

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


@dataclass(frozen=True)
class TargetAudit:
    record: dict[str, object]
    hard_keys: frozenset[CarrierKey]
    worst_key: CarrierKey | None
    worst_record: dict[str, object] | None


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
        pairs=prefix.with_name(prefix.name + "-pairs.csv"),
        hard=prefix.with_name(prefix.name + "-hard.csv"),
        paths=prefix.with_name(prefix.name + "-paths.csv"),
        witnesses=prefix.with_name(prefix.name + "-witnesses.jsonl"),
        failures=prefix.with_name(prefix.name + "-failures.jsonl"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def frontier_paths(n: int, u: int) -> dict[str, tuple[tuple[int, int], ...]]:
    if n < 2 or u < 1:
        raise ValueError("frontier paths require n >= 2 and u >= 1")
    prefix = tuple((b, 1) for b in range(2, n + 1))
    suffix = tuple((2, c) for c in range(1, u + 1))
    b, c = 2, 1
    balanced = [(b, c)]
    log_three = math.log2(3)
    while b < n or c < u:
        if b == n:
            c += 1
        elif c == u:
            b += 1
        elif abs((b + 1) - c * log_three) <= abs(b - (c + 1) * log_three):
            b += 1
        else:
            c += 1
        balanced.append((b, c))
    return {"prefix": prefix, "suffix": suffix, "balanced": tuple(balanced)}


def _suffix_with_last_ones(suffix: Sequence[int], count: int) -> tuple[int, ...]:
    bits = tuple(suffix)
    ones = [index for index, bit in enumerate(bits) if bit]
    if count < 1 or len(ones) < count:
        raise ValueError("suffix does not contain the requested number of ones")
    return bits[ones[-count] :]


def parent_key(key: CarrierKey, *, b: int, c: int) -> CarrierKey:
    return CarrierKey(
        support=key.support,
        prefix=key.prefix[:b],
        suffix=_suffix_with_last_ones(key.suffix, c),
    )


def _membership_hash(compiled: CompiledFiber) -> str:
    digest = hashlib.sha256()
    for profile in compiled.fiber.profiles:
        digest.update(profile.source.index.to_bytes(4, "big"))
    return digest.hexdigest()


def _target_key_counts(
    *,
    target: TargetSpec,
    profiles_by_index: dict[int, ChartProfile],
    all_profiles: Sequence[CanonicalProfile],
    denominator: int,
    b: int,
    c: int,
) -> tuple[dict[CarrierKey, tuple[CanonicalProfile, ...]], int]:
    hits = [profile for profile in all_profiles if profile.numerator % denominator == target.residue]
    grouped: dict[CarrierKey, list[CanonicalProfile]] = {}
    for profile in hits:
        key = carrier_key(profiles_by_index[profile.index], b=b, c=c)
        grouped.setdefault(key, []).append(profile)
    return {key: tuple(values) for key, values in grouped.items()}, len(hits)


def _audit_target(  # noqa: C901, PLR0913, PLR0915
    *,
    spec: RowSpec,
    path_name: str,
    step: int,
    b: int,
    c: int,
    target: TargetSpec,
    fibers: Sequence[CompiledFiber],
    profiles: Sequence[CanonicalProfile],
    profiles_by_index: dict[int, ChartProfile],
    previous_b: int | None,
    previous_c: int | None,
    previous_hard: frozenset[CarrierKey],
    previous_worst: CarrierKey | None,
    hard_writer: csv.DictWriter,
    progress: object,
) -> TargetAudit:
    bearing, target_profiles = _target_key_counts(
        target=target,
        profiles_by_index=profiles_by_index,
        all_profiles=profiles,
        denominator=spec.denominator,
        b=b,
        c=c,
    )
    modulus = (1 << b) * 3**c
    hard_keys: set[CarrierKey] = set()
    counts = {
        "hard": 0,
        "false_hard": 0,
        "candidates": 0,
        "maximum_candidates": 0,
        "target_bearing_fibers": 0,
        "previous_worst_descendants": 0,
        "previous_worst_hard_descendants": 0,
        "easy_parent_entries": 0,
    }
    worst: tuple[tuple[object, ...], CompiledFiber, object, CarrierKey | None] | None = None
    for position, compiled in enumerate(fibers, start=1):
        fiber = compiled.fiber
        old_key = (
            None if previous_b is None or previous_c is None else parent_key(fiber.key, b=previous_b, c=previous_c)
        )
        is_previous_worst_descendant = old_key is not None and old_key == previous_worst
        counts["previous_worst_descendants"] += int(is_previous_worst_descendant)
        state = compiled_state(compiled, target.residue)
        window = candidate_window(
            residue=target.residue,
            denominator=spec.denominator,
            rho_minus=fiber.rho_minus,
            rho_plus=fiber.rho_plus,
            state=state,
            modulus=modulus,
        )
        exact_profiles = bearing.get(fiber.key, ())
        for profile in exact_profiles:
            quotient = (profile.numerator - target.residue) // spec.denominator
            if (
                window.first is None
                or window.last is None
                or not window.first <= quotient <= window.last
                or quotient % modulus != state
            ):
                raise ArithmeticError("target-bearing quotient failed frontier persistence")
        hard = window.count > 0
        if hard:
            hard_keys.add(fiber.key)
            counts["hard"] += 1
            counts["candidates"] += window.count
            counts["maximum_candidates"] = max(counts["maximum_candidates"], window.count)
            counts["target_bearing_fibers"] += int(bool(exact_profiles))
            if old_key is not None and old_key not in previous_hard:
                counts["easy_parent_entries"] += 1
            counts["previous_worst_hard_descendants"] += int(is_previous_worst_descendant)
            false_hard = not exact_profiles
            counts["false_hard"] += int(false_hard)
            hard_writer.writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "path": path_name,
                    "step": step,
                    "b": b,
                    "c": c,
                    "target_name": target.name,
                    "target_kind": target.kind,
                    "target_residue": target.residue,
                    "fiber_index": compiled.index,
                    "carrier_key": _stable_key(fiber.key),
                    "parent_key": "" if old_key is None else _stable_key(old_key),
                    "previous_worst_descendant": int(is_previous_worst_descendant),
                    "profiles": len(fiber.profiles),
                    "variable_coordinates": fiber.variable_coordinates,
                    "rho_minus": fiber.rho_minus,
                    "rho_plus": fiber.rho_plus,
                    "state": state,
                    "first_quotient": window.first,
                    "last_quotient": window.last,
                    "candidate_count": window.count,
                    "target_bearing_profiles": len(exact_profiles),
                    "false_hard": int(false_hard),
                }
            )
            if false_hard:
                score: tuple[object, ...] = (
                    window.count,
                    len(fiber.profiles),
                    fiber.variable_coordinates,
                    _stable_key(fiber.key),
                )
                if worst is None or score > worst[0]:
                    worst = score, compiled, window, old_key
        if position % 1000 == 0:
            progress(position)

    if counts["easy_parent_entries"]:
        raise ArithmeticError("hard child descended from an easy parent")
    if target.kind == "zero" and target_profiles:
        raise ArithmeticError("zero target unexpectedly has exact profiles")
    if target.kind == "planted" and not target_profiles:
        raise ArithmeticError("planted target has no exact profiles")
    maximum_fiber = max(len(compiled.fiber.profiles) for compiled in fibers)
    maximum_variable = max(compiled.fiber.variable_coordinates for compiled in fibers)
    worst_record = None
    worst_key = None
    if worst is not None:
        _, compiled, window, old_key = worst
        fiber = compiled.fiber
        worst_key = fiber.key
        worst_record = {
            "schema_version": SCHEMA_VERSION,
            "path": path_name,
            "step": step,
            "b": b,
            "c": c,
            "target_name": target.name,
            "target_kind": target.kind,
            "target_residue": target.residue,
            "fiber_index": compiled.index,
            "carrier_key": _stable_key(fiber.key),
            "parent_key": "" if old_key is None else _stable_key(old_key),
            "membership_sha256": _membership_hash(compiled),
            "profile_indexes": tuple(profile.source.index for profile in fiber.profiles),
            "profiles": len(fiber.profiles),
            "variable_coordinates": fiber.variable_coordinates,
            "p_minus": fiber.p_minus,
            "p_plus": fiber.p_plus,
            "rho_minus": fiber.rho_minus,
            "rho_plus": fiber.rho_plus,
            "state": compiled_state(compiled, target.residue),
            "first_quotient": window.first,
            "last_quotient": window.last,
            "candidate_count": window.count,
        }
    record = {
        "schema_version": SCHEMA_VERSION,
        "path": path_name,
        "step": step,
        "b": b,
        "c": c,
        "modulus": modulus,
        "budget_bits": math.log2(modulus),
        "target_name": target.name,
        "target_kind": target.kind,
        "target_residue": target.residue,
        "fibers": len(fibers),
        "maximum_fiber_size": maximum_fiber,
        "maximum_variable_coordinates": maximum_variable,
        "reconstructive": int(maximum_fiber == 1),
        "hard_fibers": counts["hard"],
        "false_hard_fibers": counts["false_hard"],
        "candidate_incidences": counts["candidates"],
        "maximum_candidates": counts["maximum_candidates"],
        "target_profiles": target_profiles,
        "target_bearing_fibers": counts["target_bearing_fibers"],
        "previous_worst_descendants": counts["previous_worst_descendants"],
        "previous_worst_hard_descendants": counts["previous_worst_hard_descendants"],
        "easy_parent_entries": counts["easy_parent_entries"],
        "resolved": int(counts["false_hard"] == 0),
        "worst_fiber_index": "" if worst_record is None else worst_record["fiber_index"],
        "worst_candidate_count": "" if worst_record is None else worst_record["candidate_count"],
        "worst_fiber_size": "" if worst_record is None else worst_record["profiles"],
        "worst_variable_coordinates": "" if worst_record is None else worst_record["variable_coordinates"],
    }
    return TargetAudit(record, frozenset(hard_keys), worst_key, worst_record)


def _path_class(margin: int) -> str:
    if margin == 0:
        return "HQ-2W"
    if margin <= 2:
        return "HQ-2N"
    return "HQ-2S"


def _path_record(
    *,
    path_name: str,
    declared_pairs: int,
    records: Sequence[dict[str, object]],
) -> dict[str, object]:
    resolution = next((record for record in records if int(record["resolved"])), None)
    reconstruction = next((record for record in records if int(record["reconstructive"])), None)
    if resolution is None or reconstruction is None:
        raise ArithmeticError("path did not reach both resolution and reconstruction")
    resolution_step = int(resolution["step"])
    reconstruction_step = int(reconstruction["step"])
    margin = reconstruction_step - resolution_step
    if margin < 0:
        raise ArithmeticError("resolution occurred after reconstruction")
    last_hard = next(
        (record for record in reversed(records[: resolution_step + 1]) if int(record["false_hard_fibers"])),
        None,
    )
    return {
        "schema_version": SCHEMA_VERSION,
        "path": path_name,
        "declared_pairs": declared_pairs,
        "completed_pairs": len({int(record["step"]) for record in records}),
        "target_name": records[0]["target_name"],
        "target_kind": records[0]["target_kind"],
        "first_resolution_step": resolution_step,
        "resolution_b": resolution["b"],
        "resolution_c": resolution["c"],
        "resolution_modulus": resolution["modulus"],
        "reconstruction_step": reconstruction_step,
        "reconstruction_b": reconstruction["b"],
        "reconstruction_c": reconstruction["c"],
        "reconstruction_modulus": reconstruction["modulus"],
        "step_margin": margin,
        "bit_margin": math.log2(int(reconstruction["modulus"]) / int(resolution["modulus"])),
        "path_class": _path_class(margin),
        "last_hard_step": "" if last_hard is None else last_hard["step"],
        "last_hard_b": "" if last_hard is None else last_hard["b"],
        "last_hard_c": "" if last_hard is None else last_hard["c"],
        "last_hard_worst_fiber": "" if last_hard is None else last_hard["worst_fiber_index"],
    }


def _summary_text(state: dict[str, object], spec: RowSpec, paths: OutputPaths) -> str:
    return f"""# IA14.4 HQ-2H Hard-Survivor Frontier — Operational Manifest

Status: {state["status"]}

Exact domain: complete canonical legal language on $({spec.n},{spec.u},{spec.z})$;
zero plus deterministic low-, middle-, and high-numerator planted controls.

- schema: `{SCHEMA_VERSION}`
- input: `{state["input_path"]}`
- input SHA-256: `{state["input_hash"]}`
- accepted profiles: {state["profiles"]}/{spec.expected_profiles}
- declared paths: prefix, suffix, balanced
- completed paths: {state["paths_completed"]}/3
- completed coordinate pairs: {state["pairs_completed"]}
- completed target audits: {state["targets_completed"]}
- hard incidence records: {state["hard_records"]}
- ranked witness records: {state["witnesses"]}
- panel disposition: `{state["panel_disposition"]}`
- control relation: `{state["control_relation"]}`
- current stage: `{state["stage"]}`
- current path: `{state["current_path"]}`
- current pair: `{state["current_pair"]}`
- current target: `{state["current_target"]}`
- current fiber: {state["current_fiber"]}
- stopped by: `{state["stopped_by"]}`
- failure: `{state["failure"]}`
- session: `{state["session_name"]}`
- command: `{state["command"]}`
- status check: `screen -ls | rg {state["session_name"]}`
- log: `{state["log_path"]}`

Artifacts: `{paths.pairs}`, `{paths.hard}`, `{paths.paths}`,
`{paths.witnesses}`, `{paths.failures}`, `{paths.events}`, and
`{paths.checkpoint}`.

Scope: exact finite prefix/suffix/balanced completion frontiers on one row.
No all-row resolution margin, zero-specific obstruction, scale onset, or
complexity lower bound follows from this manifest.
"""


def run_probe(  # noqa: C901, PLR0913, PLR0915
    *,
    spec: RowSpec,
    input_path: Path,
    output_prefix: Path,
    profile_checkpoint_every: int,
    heartbeat_seconds: float,
    wall_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    expected_hash: str | None = PINNED_INPUT_HASH,
    expected_denominator: int | None = PINNED_DENOMINATOR,
    expected_profiles: int | None = PINNED_PROFILES,
    expected_mechanical_numerator: int | None = PINNED_MECHANICAL_NUMERATOR,
    baseline_expected: dict[str, tuple[int, int, int]] | None = BASELINE_EXPECTED,
    baseline_worst: dict[str, object] | None = BASELINE_WORST,
    path_panel: dict[str, tuple[tuple[int, int], ...]] | None = None,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    if profile_checkpoint_every < 1 or not 0 < heartbeat_seconds <= 3 or wall_seconds <= 0:
        raise ValueError("checkpoint and wall must be positive; heartbeat must lie in (0,3]")
    if expected_denominator is not None and spec.denominator != expected_denominator:
        raise ArithmeticError("row denominator does not match the pinned value")
    if expected_profiles is not None and spec.expected_profiles != expected_profiles:
        raise ArithmeticError("row population does not match the pinned value")
    declared_paths = frontier_paths(spec.n, spec.u) if path_panel is None else path_panel
    if set(declared_paths) != {"prefix", "suffix", "balanced"}:
        raise ValueError("path panel must contain prefix, suffix, and balanced")
    paths = output_paths(output_prefix)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    if existing := [path for path in paths.all_paths() if path.exists()]:
        raise FileExistsError(f"refusing to overwrite {existing[0]}")

    state: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running",
        "input_path": str(input_path),
        "input_hash": expected_hash or "unchecked",
        "profiles": 0,
        "paths_completed": 0,
        "pairs_completed": 0,
        "targets_completed": 0,
        "hard_records": 0,
        "witnesses": 0,
        "panel_disposition": None,
        "control_relation": None,
        "stage": "opening",
        "current_path": None,
        "current_pair": None,
        "current_target": None,
        "current_fiber": 0,
        "stopped_by": None,
        "failure": None,
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
        "started_unix": time.time(),
        "updated_unix": time.time(),
    }
    deferred = DeferredSignal()
    stop_heartbeat = threading.Event()
    handles = [path.open("x", newline="", encoding="utf-8") for path in paths.streams()]
    pairs_handle, hard_handle, path_handle, witness_handle, failures_handle, events_handle = handles
    pair_writer = csv.DictWriter(pairs_handle, fieldnames=PAIR_FIELDS)
    hard_writer = csv.DictWriter(hard_handle, fieldnames=HARD_FIELDS)
    path_writer = csv.DictWriter(path_handle, fieldnames=PATH_FIELDS)
    for writer in (pair_writer, hard_writer, path_writer):
        writer.writeheader()
    for handle in handles:
        _durable_flush(handle)

    def persist() -> None:
        state["updated_unix"] = time.time()
        _write_atomic(paths.checkpoint, json.dumps(state, indent=2, sort_keys=True) + "\n")
        _write_atomic(paths.summary, _summary_text(state, spec, paths))

    def stop_if_requested() -> None:
        if deferred.signal_name is not None:
            state["stopped_by"] = deferred.signal_name
            raise ProbeStopped
        if time.time() - float(state["started_unix"]) > wall_seconds:
            state["stopped_by"] = "wall_seconds"
            raise ProbeStopped

    def progress(item: int) -> None:
        state["current_fiber"] = item
        stop_if_requested()
        for handle in handles:
            _durable_flush(handle)
        persist()
        print(
            f"[progress] path={state['current_path']} pair={state['current_pair']} "
            f"target={state['current_target']} fiber={item}",
            file=out,
            flush=True,
        )

    def heartbeat() -> None:
        while not stop_heartbeat.wait(heartbeat_seconds):
            print(
                f"[heartbeat] stage={state['stage']} path={state['current_path']} "
                f"pair={state['current_pair']} target={state['current_target']} "
                f"fiber={state['current_fiber']}",
                file=out,
                flush=True,
            )

    old_handlers = {signum: signal.getsignal(signum) for signum in (signal.SIGINT, signal.SIGTERM)}
    for signum in old_handlers:
        signal.signal(signum, deferred.request)
    heartbeat_thread = threading.Thread(target=heartbeat, daemon=True)
    heartbeat_thread.start()
    persist()
    try:
        _write_jsonl(events_handle, {"schema_version": SCHEMA_VERSION, "event": "start", "state": state})
        state["stage"] = "loading_profiles"
        profiles = load_ap2a_profiles(
            input_path=input_path,
            spec=spec,
            expected_hash=expected_hash,
            progress_every=profile_checkpoint_every,
            progress=progress,
        )
        state["profiles"] = len(profiles)
        mechanical_numerator = max(profile.numerator for profile in profiles)
        if expected_mechanical_numerator is not None and mechanical_numerator != expected_mechanical_numerator:
            raise ArithmeticError("mechanical numerator does not match the pinned value")
        state["stage"] = "building_chart"
        persist()
        chart = _chart_profiles(profiles, spec, 0)
        profiles_by_index = {profile.source.index: profile for profile in chart}
        targets = _targets(profiles, spec, 0)
        target_names = [target.name for target in targets]
        all_path_records: list[dict[str, object]] = []

        for path_name, coordinate_path in declared_paths.items():
            state["current_path"] = path_name
            state["stage"] = "frontier"
            target_records: dict[str, list[dict[str, object]]] = {name: [] for name in target_names}
            previous_hard: dict[str, frozenset[CarrierKey]] = {name: frozenset() for name in target_names}
            previous_zero_worst: CarrierKey | None = None
            previous_b = previous_c = None
            for step, (b, c) in enumerate(coordinate_path):
                stop_if_requested()
                state["current_pair"] = f"({b},{c})"
                state["current_target"] = None
                state["current_fiber"] = 0
                persist()
                compiled = compile_fibers(chart, spec=spec, b=b, c=c)
                if previous_zero_worst is not None and previous_b is not None and previous_c is not None:
                    compiled = tuple(
                        sorted(
                            compiled,
                            key=lambda fiber: (
                                parent_key(fiber.fiber.key, b=previous_b, c=previous_c) != previous_zero_worst,
                                fiber.index,
                            ),
                        )
                    )
                step_audits: dict[str, TargetAudit] = {}
                for target in targets:
                    state["current_target"] = target.name
                    state["current_fiber"] = 0
                    audit = _audit_target(
                        spec=spec,
                        path_name=path_name,
                        step=step,
                        b=b,
                        c=c,
                        target=target,
                        fibers=compiled,
                        profiles=profiles,
                        profiles_by_index=profiles_by_index,
                        previous_b=previous_b,
                        previous_c=previous_c,
                        previous_hard=previous_hard[target.name],
                        previous_worst=previous_zero_worst,
                        hard_writer=hard_writer,
                        progress=progress,
                    )
                    if step == 0 and baseline_expected is not None:
                        residue, false_hard, candidates = baseline_expected[target.name]
                        if (
                            target.residue != residue
                            or int(audit.record["false_hard_fibers"]) != false_hard
                            or int(audit.record["candidate_incidences"]) != candidates
                        ):
                            raise ArithmeticError("HQ-1a baseline reconciliation failed")
                    pair_writer.writerow(audit.record)
                    target_records[target.name].append(audit.record)
                    previous_hard[target.name] = audit.hard_keys
                    step_audits[target.name] = audit
                    if audit.worst_record is not None:
                        _write_jsonl(witness_handle, audit.worst_record)
                        state["witnesses"] = int(state["witnesses"]) + 1
                    state["targets_completed"] = int(state["targets_completed"]) + 1
                    state["hard_records"] = int(state["hard_records"]) + int(audit.record["hard_fibers"])
                    for handle in (pairs_handle, hard_handle):
                        _durable_flush(handle)
                zero_audit = step_audits["zero"]
                if step == 0 and baseline_worst is not None:
                    witness = zero_audit.worst_record
                    observed = (
                        None
                        if witness is None
                        else {
                            "fiber_index": witness["fiber_index"],
                            "profiles": witness["profiles"],
                            "variable_coordinates": witness["variable_coordinates"],
                            "prefix": json.loads(witness["carrier_key"])["prefix"],
                            "suffix": json.loads(witness["carrier_key"])["suffix"],
                            "first": witness["first_quotient"],
                            "last": witness["last_quotient"],
                            "count": witness["candidate_count"],
                        }
                    )
                    if observed != baseline_worst:
                        raise ArithmeticError("HQ-1a ranked witness reconciliation failed")
                previous_zero_worst = zero_audit.worst_key
                previous_b, previous_c = b, c
                state["pairs_completed"] = int(state["pairs_completed"]) + 1
                persist()
                print(
                    f"[pair] path={path_name} step={step} pair=({b},{c}) "
                    f"fibers={zero_audit.record['fibers']} zero_false={zero_audit.record['false_hard_fibers']} "
                    f"max_fiber={zero_audit.record['maximum_fiber_size']}",
                    file=out,
                    flush=True,
                )
                if int(zero_audit.record["reconstructive"]):
                    break

            for target in targets:
                record = _path_record(
                    path_name=path_name,
                    declared_pairs=len(coordinate_path),
                    records=target_records[target.name],
                )
                path_writer.writerow(record)
                all_path_records.append(record)
            _durable_flush(path_handle)
            state["paths_completed"] = int(state["paths_completed"]) + 1
            persist()

        zero_paths = [record for record in all_path_records if record["target_name"] == "zero"]
        zero_classes = {str(record["path_class"]) for record in zero_paths}
        panel_disposition = next(iter(zero_classes)) if len(zero_classes) == 1 else "HQ-2M"
        control_overlap = True
        for zero_record in zero_paths:
            controls = [
                record
                for record in all_path_records
                if record["path"] == zero_record["path"] and record["target_kind"] == "planted"
            ]
            margins = [int(record["step_margin"]) for record in controls]
            control_overlap &= min(margins) <= int(zero_record["step_margin"]) <= max(margins)
        state["panel_disposition"] = panel_disposition
        state["control_relation"] = "control_overlap" if control_overlap else "zero_separated"
        state["status"] = "complete"
        state["stage"] = "complete"
        state["current_path"] = None
        state["current_pair"] = None
        state["current_target"] = None
        state["current_fiber"] = 0
        persist()
        _write_jsonl(
            events_handle,
            {
                "schema_version": SCHEMA_VERSION,
                "event": "complete",
                "panel_disposition": panel_disposition,
                "control_relation": state["control_relation"],
                "path_records": all_path_records,
            },
        )
        print(
            f"[complete] disposition={panel_disposition} control={state['control_relation']} "
            f"pairs={state['pairs_completed']} hard={state['hard_records']}",
            file=out,
            flush=True,
        )
    except ProbeStopped:
        state["status"] = "partial"
        state["stage"] = "stopped"
        persist()
        _write_jsonl(events_handle, {"schema_version": SCHEMA_VERSION, "event": "stopped", "state": state})
        print(f"[stopped] by={state['stopped_by']}", file=out, flush=True)
    except Exception as exc:
        state["status"] = "failed"
        state["stage"] = "failed"
        state["failure"] = f"{type(exc).__name__}: {exc}"
        failure = {"schema_version": SCHEMA_VERSION, "failure": state["failure"], "state": state}
        _write_jsonl(failures_handle, failure)
        _write_jsonl(events_handle, {"event": "failure", **failure})
        persist()
        print(f"[failure] {failure}", file=out, flush=True)
        raise
    finally:
        stop_heartbeat.set()
        heartbeat_thread.join(timeout=heartbeat_seconds + 0.5)
        for handle in handles:
            handle.close()
        for signum, handler in old_handlers.items():
            signal.signal(signum, handler)
    return state


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", default=DEFAULT_ROW)
    parser.add_argument(
        "--input-path",
        type=Path,
        default=Path("working_data/endpoint-image-tractability/IA14.2-ap2a-01-profiles.csv"),
    )
    parser.add_argument(
        "--output-prefix",
        type=Path,
        default=Path("working_data/cross-row-structure/IA14.4-hq2h-01"),
    )
    parser.add_argument("--profile-checkpoint-every", type=int, default=10_000)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--wall-seconds", type=float, default=1_800.0)
    parser.add_argument("--session-name", default="ia144_hq2h_01")
    parser.add_argument(
        "--log-path",
        type=Path,
        default=Path("working_data/cross-row-structure/IA14.4-hq2h-01.log"),
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    rows = parse_rows(args.row)
    if len(rows) != 1:
        raise ValueError("HQ-2H accepts exactly one n:u row")
    command = shlex.join([str(Path(__file__)), *(sys.argv[1:] if argv is None else argv)])
    run_probe(
        spec=rows[0],
        input_path=args.input_path,
        output_prefix=args.output_prefix,
        profile_checkpoint_every=args.profile_checkpoint_every,
        heartbeat_seconds=args.heartbeat_seconds,
        wall_seconds=args.wall_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=command,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
