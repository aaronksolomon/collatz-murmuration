#!/usr/bin/env python3
"""Audit the unsaturated canonical prefix transition at the first hard row."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import shlex
import signal
import sys
import threading
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_ia14_hc0_reference import rho_by_definition
from tools.probe_ia142_ar0a import RowSpec, parse_rows
from tools.probe_ia142_ar0b import (
    CanonicalProfile,
    TargetSpec,
    _durable_flush,
    _stable_key,
    _targets,
    _write_atomic,
    _write_jsonl,
    sha256_file,
)
from tools.probe_ia142_ar1b import compiled_state
from tools.probe_ia142_ar1c import PairedFiber, pair_prefix_fibers
from tools.probe_ut_charged_bridge import word_from_bridge

SCHEMA_VERSION = "ia14.4-hq1a-v1"
DEFAULT_ROW = "27:17"
PINNED_INPUT_HASH = "221a05bf6314590b58d1a2c71f8122c06fc9b67ac6bee86f5a633509075e8744"
PINNED_DENOMINATOR = 5_077_565
PINNED_PROFILES = 312_455
PINNED_MECHANICAL_NUMERATOR = 548_440_271

FIBER_FIELDS = (
    "schema_version",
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
    "membership_sha256",
    "variable_coordinates",
    "p_minus_json",
    "p_plus_json",
    "rho_minus",
    "rho_plus",
)
TARGET_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "target_name",
    "target_kind",
    "plant_rank",
    "plant_profile_index",
    "target_residue",
    "target_profiles",
    "target_bearing_fibers",
    "fibers",
    "hard_1",
    "hard_2",
    "false_hard_1",
    "false_hard_2",
    "stay_hard",
    "drop",
    "enter",
    "stay_easy",
    "candidate_count_1",
    "candidate_count_2",
    "candidate_loss",
    "maximum_candidates_1",
    "maximum_candidates_2",
    "disposition",
)
TRANSITION_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "target_name",
    "target_kind",
    "target_residue",
    "fiber_index",
    "support",
    "prefix_1",
    "prefix_2",
    "suffix",
    "profiles",
    "rho_minus",
    "rho_plus",
    "state_1",
    "state_2",
    "first_1",
    "last_1",
    "candidates_1",
    "first_2",
    "last_2",
    "candidates_2",
    "target_bearing_profiles",
    "false_hard_1",
    "false_hard_2",
    "disposition",
)
ROW_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "denominator",
    "profiles",
    "fibers",
    "targets",
    "fiber_checks",
    "mechanical_numerator",
    "x_mech_floor",
    "modulus_1",
    "modulus_2",
    "zero_false_hard_1",
    "zero_false_hard_2",
    "zero_drops",
    "zero_stays",
    "zero_candidate_loss",
    "control_false_hard_1",
    "control_false_hard_2",
    "control_drops",
    "disposition",
    "status",
)


@dataclass(frozen=True)
class OutputPaths:
    fibers: Path
    targets: Path
    transitions: Path
    rows: Path
    witnesses: Path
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
            self.witnesses,
            self.failures,
            self.events,
        )

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


@dataclass(frozen=True)
class CandidateWindow:
    first: int | None
    last: int | None
    count: int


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
        witnesses=prefix.with_name(prefix.name + "-witnesses.jsonl"),
        failures=prefix.with_name(prefix.name + "-failures.jsonl"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def candidate_window(
    *,
    residue: int,
    denominator: int,
    rho_minus: int,
    rho_plus: int,
    state: int,
    modulus: int,
) -> CandidateWindow:
    """Return all nonnegative quotients in an envelope and CRT class."""
    if denominator <= 0 or modulus <= 0 or not 0 <= state < modulus:
        raise ValueError("invalid denominator, modulus, or CRT state")
    if rho_minus > rho_plus:
        raise ValueError("reversed endpoint envelope")
    lower = max(0, -((residue - rho_minus) // denominator))
    upper = (rho_plus - residue) // denominator
    if upper < lower:
        return CandidateWindow(None, None, 0)
    multiplier = -((state - lower) // modulus)
    first = state + multiplier * modulus
    if first < lower:
        first += modulus
    if first > upper:
        return CandidateWindow(None, None, 0)
    last = first + ((upper - first) // modulus) * modulus
    return CandidateWindow(first, last, 1 + (last - first) // modulus)


def _membership_hash(indexes: Sequence[int]) -> str:
    payload = ",".join(map(str, indexes)).encode()
    return hashlib.sha256(payload).hexdigest()


def load_ap2a_profiles(
    *,
    input_path: Path,
    spec: RowSpec,
    expected_hash: str | None,
    progress_every: int,
    progress: object,
) -> tuple[CanonicalProfile, ...]:
    if expected_hash is not None and sha256_file(input_path) != expected_hash:
        raise ArithmeticError("AP-2a profile input hash mismatch")
    profiles: list[CanonicalProfile] = []
    with input_path.open(newline="", encoding="utf-8") as handle:
        for record in csv.DictReader(handle):
            if (int(record["n"]), int(record["u"])) != (spec.n, spec.u):
                raise ArithmeticError("AP-2a input contains an unexpected row")
            bridge = tuple(int(value) for value in json.loads(record["bridge_json"]))
            word = tuple(int(bit) for bit in record["word"])
            numerator = int(record["rho"])
            support = tuple(index for index, height in enumerate(bridge[:-1]) if height > 0)
            if (
                record["schema_version"] != "ia14.2-ap2a-v1"
                or int(record["z"]) != spec.z
                or int(record["denominator"]) != spec.denominator
                or len(bridge) != spec.u + 1
                or len(word) != spec.n
                or sum(word) != spec.u
                or word[0] != 1
                or word_from_bridge(bridge, u=spec.u, z=spec.z) != word
                or rho_by_definition(word) != numerator
                or len(support) != int(record["support_size"])
                or int(record["zero_hit"]) != int(numerator % spec.denominator == 0)
            ):
                raise ArithmeticError("AP-2a profile record failed reconciliation")
            profiles.append(
                CanonicalProfile(
                    index=int(record["profile_index"]),
                    bridge=bridge,
                    word=word,
                    support=support,
                    numerator=numerator,
                )
            )
            if len(profiles) % progress_every == 0:
                progress(len(profiles))
    if len(profiles) != spec.expected_profiles:
        raise ArithmeticError("AP-2a profile population mismatch")
    profiles.sort(key=lambda profile: profile.index)
    if [profile.index for profile in profiles] != list(range(1, len(profiles) + 1)):
        raise ArithmeticError("AP-2a profile indexes are not consecutive")
    if len({profile.word for profile in profiles}) != len(profiles):
        raise ArithmeticError("AP-2a profile words are not unique")
    if any(profile.numerator % spec.denominator == 0 for profile in profiles):
        raise ArithmeticError("AP-2a input contains a canonical zero")
    return tuple(profiles)


def audit_target(  # noqa: C901
    *,
    spec: RowSpec,
    target: TargetSpec,
    paired: Sequence[PairedFiber],
    transition_writer: csv.DictWriter,
    witness_handle: TextIO,
    progress: object,
) -> tuple[dict[str, object], dict[str, object]]:
    counts = {
        "hard_1": 0,
        "hard_2": 0,
        "false_hard_1": 0,
        "false_hard_2": 0,
        "stay_hard": 0,
        "drop": 0,
        "enter": 0,
        "stay_easy": 0,
        "candidate_count_1": 0,
        "candidate_count_2": 0,
        "maximum_candidates_1": 0,
        "maximum_candidates_2": 0,
        "target_profiles": 0,
        "target_bearing_fibers": 0,
    }
    adversary: tuple[tuple[int, int, int, int], dict[str, object]] | None = None
    for fiber_number, pair in enumerate(paired, start=1):
        fiber = pair.first.fiber
        state_1 = compiled_state(pair.first, target.residue)
        state_2 = compiled_state(pair.second, target.residue)
        if state_2 % 6 != state_1 or state_2 - state_1 not in {0, 6}:
            raise ArithmeticError("prefix CRT states do not form a 6-to-12 refinement")
        window_1 = candidate_window(
            residue=target.residue,
            denominator=spec.denominator,
            rho_minus=fiber.rho_minus,
            rho_plus=fiber.rho_plus,
            state=state_1,
            modulus=6,
        )
        window_2 = candidate_window(
            residue=target.residue,
            denominator=spec.denominator,
            rho_minus=fiber.rho_minus,
            rho_plus=fiber.rho_plus,
            state=state_2,
            modulus=12,
        )
        if window_2.count > window_1.count:
            raise ArithmeticError("refined candidate window is not nested")
        exact_profiles = tuple(
            profile.source for profile in fiber.profiles if profile.numerator % spec.denominator == target.residue
        )
        for profile in exact_profiles:
            quotient = (profile.numerator - target.residue) // spec.denominator
            if (
                window_1.first is None
                or window_1.last is None
                or window_2.first is None
                or window_2.last is None
                or not window_1.first <= quotient <= window_1.last
                or quotient % 6 != state_1
                or not window_2.first <= quotient <= window_2.last
                or quotient % 12 != state_2
            ):
                raise ArithmeticError("target-bearing quotient failed candidate persistence")
        target_bearing = bool(exact_profiles)
        hard_1 = window_1.count > 0
        hard_2 = window_2.count > 0
        false_1 = hard_1 and not target_bearing
        false_2 = hard_2 and not target_bearing
        if false_2 and not false_1:
            raise ArithmeticError("refined false-hard carrier entered from an easy carrier")
        disposition = "stay_hard" if false_1 and false_2 else "drop" if false_1 else "enter" if false_2 else "stay_easy"
        counts["hard_1"] += int(hard_1)
        counts["hard_2"] += int(hard_2)
        counts["false_hard_1"] += int(false_1)
        counts["false_hard_2"] += int(false_2)
        counts[disposition] += 1
        counts["candidate_count_1"] += window_1.count
        counts["candidate_count_2"] += window_2.count
        counts["maximum_candidates_1"] = max(counts["maximum_candidates_1"], window_1.count)
        counts["maximum_candidates_2"] = max(counts["maximum_candidates_2"], window_2.count)
        counts["target_profiles"] += len(exact_profiles)
        counts["target_bearing_fibers"] += int(target_bearing)
        if hard_1 or hard_2:
            transition_writer.writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "n": spec.n,
                    "u": spec.u,
                    "z": spec.z,
                    "target_name": target.name,
                    "target_kind": target.kind,
                    "target_residue": target.residue,
                    "fiber_index": pair.index,
                    "support": json.dumps(fiber.key.support, separators=(",", ":")),
                    "prefix_1": "".join(map(str, pair.first.fiber.key.prefix)),
                    "prefix_2": "".join(map(str, pair.second.fiber.key.prefix)),
                    "suffix": "".join(map(str, fiber.key.suffix)),
                    "profiles": len(fiber.profiles),
                    "rho_minus": fiber.rho_minus,
                    "rho_plus": fiber.rho_plus,
                    "state_1": state_1,
                    "state_2": state_2,
                    "first_1": "" if window_1.first is None else window_1.first,
                    "last_1": "" if window_1.last is None else window_1.last,
                    "candidates_1": window_1.count,
                    "first_2": "" if window_2.first is None else window_2.first,
                    "last_2": "" if window_2.last is None else window_2.last,
                    "candidates_2": window_2.count,
                    "target_bearing_profiles": len(exact_profiles),
                    "false_hard_1": int(false_1),
                    "false_hard_2": int(false_2),
                    "disposition": "target_bearing" if target_bearing else disposition,
                }
            )
        if false_2:
            score = (window_2.count, len(fiber.profiles), fiber.variable_coordinates, pair.index)
            witness = {
                "schema_version": SCHEMA_VERSION,
                "target_name": target.name,
                "target_kind": target.kind,
                "target_residue": target.residue,
                "fiber_index": pair.index,
                "carrier_key": _stable_key(pair.second.fiber.key),
                "profile_indexes": pair.profile_indexes,
                "rho_minus": fiber.rho_minus,
                "rho_plus": fiber.rho_plus,
                "state_1": state_1,
                "state_2": state_2,
                "window_1": asdict(window_1),
                "window_2": asdict(window_2),
            }
            if adversary is None or score > adversary[0]:
                adversary = score, witness
        if fiber_number % 1000 == 0:
            progress(fiber_number)

    if counts["enter"]:
        raise ArithmeticError("prefix refinement created a false-hard carrier")
    if target.kind == "zero" and counts["target_profiles"]:
        raise ArithmeticError("zero target unexpectedly has exact profiles")
    if target.kind == "planted" and not counts["target_profiles"]:
        raise ArithmeticError("planted control has no exact target profile")
    if sum(counts[name] for name in ("stay_hard", "drop", "enter", "stay_easy")) != len(paired):
        raise ArithmeticError("transition dispositions do not partition the fibers")
    if adversary is not None:
        _write_jsonl(witness_handle, adversary[1])
    disposition = "resolved" if counts["false_hard_2"] == 0 else "hard_survivor"
    record = {
        "schema_version": SCHEMA_VERSION,
        "n": spec.n,
        "u": spec.u,
        "z": spec.z,
        "target_name": target.name,
        "target_kind": target.kind,
        "plant_rank": "" if target.plant_rank is None else target.plant_rank,
        "plant_profile_index": "" if target.plant is None else target.plant.index,
        "target_residue": target.residue,
        **counts,
        "candidate_loss": counts["candidate_count_1"] - counts["candidate_count_2"],
        "disposition": disposition,
    }
    return record, adversary[1] if adversary is not None else {}


def _summary_text(state: dict[str, object], spec: RowSpec, paths: OutputPaths) -> str:
    return f"""# IA14.4 HQ-1a Unsaturated Prefix Audit — Operational Manifest

Status: {state["status"]}

Exact domain: complete canonical legal language on $({spec.n},{spec.u},{spec.z})$;
zero plus deterministic low-, middle-, and high-numerator planted controls.

- schema: `{SCHEMA_VERSION}`
- input: `{state["input_path"]}`
- input SHA-256: `{state["input_hash"]}`
- accepted profiles: {state["profiles"]}/{spec.expected_profiles}
- paired fibers: {state["fibers"]}
- completed targets: {state["targets"]}/4
- completed fiber checks: {state["fiber_checks"]}
- mechanical numerator: {state["mechanical_numerator"]}
- $\\lfloor X_{{\\mathrm{{mech}}}}\\rfloor$: {state["x_mech_floor"]}
- transition: $M=6\\to12$, both unsaturated
- zero false-hard carriers: {state["zero_false_hard_1"]} $\\to$ {state["zero_false_hard_2"]}
- zero disposition: `{state["zero_disposition"]}`
- panel disposition: `{state["panel_disposition"]}`
- current stage: `{state["stage"]}`
- current target: `{state["current_target"]}`
- current item: {state["current_item"]}
- stopped by: `{state["stopped_by"]}`
- failure: `{state["failure"]}`
- session: `{state["session_name"]}`
- command: `{state["command"]}`
- status check: `screen -ls | rg {state["session_name"]}`
- log: `{state["log_path"]}`

Artifacts: `{paths.fibers}`, `{paths.targets}`, `{paths.transitions}`,
`{paths.rows}`, `{paths.witnesses}`, `{paths.failures}`, `{paths.events}`,
and `{paths.checkpoint}`.

Scope: exact finite unsaturated-envelope evidence on one row. This manifest
does not assert an all-row quotient bound, target distinction, scale onset,
or zero-fiber theorem.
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
    require_unsaturated: bool = True,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    if profile_checkpoint_every < 1 or not 0 < heartbeat_seconds <= 3 or wall_seconds <= 0:
        raise ValueError("checkpoint and wall must be positive; heartbeat must lie in (0,3]")
    if expected_denominator is not None and spec.denominator != expected_denominator:
        raise ArithmeticError("row denominator does not match the pinned value")
    if expected_profiles is not None and spec.expected_profiles != expected_profiles:
        raise ArithmeticError("row population does not match the pinned value")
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
        "fibers": 0,
        "targets": 0,
        "fiber_checks": 0,
        "mechanical_numerator": None,
        "x_mech_floor": None,
        "zero_false_hard_1": None,
        "zero_false_hard_2": None,
        "zero_disposition": None,
        "panel_disposition": None,
        "stage": "opening",
        "current_target": None,
        "current_item": 0,
        "stopped_by": None,
        "failure": None,
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
        "started_unix": time.time(),
        "updated_unix": time.time(),
    }
    context: dict[str, object] = {}
    deferred = DeferredSignal()
    stop_heartbeat = threading.Event()

    handles = [path.open("x", newline="", encoding="utf-8") for path in paths.streams()]
    (
        fibers_handle,
        targets_handle,
        transitions_handle,
        rows_handle,
        witnesses_handle,
        failures_handle,
        events_handle,
    ) = handles
    fiber_writer = csv.DictWriter(fibers_handle, fieldnames=FIBER_FIELDS)
    target_writer = csv.DictWriter(targets_handle, fieldnames=TARGET_FIELDS)
    transition_writer = csv.DictWriter(transitions_handle, fieldnames=TRANSITION_FIELDS)
    row_writer = csv.DictWriter(rows_handle, fieldnames=ROW_FIELDS)
    for writer in (fiber_writer, target_writer, transition_writer, row_writer):
        writer.writeheader()
    for handle in handles:
        _durable_flush(handle)

    def persist() -> None:
        state["updated_unix"] = time.time()
        _write_atomic(paths.checkpoint, json.dumps(state, indent=2, sort_keys=True) + "\n")
        _write_atomic(paths.summary, _summary_text(state, spec, paths))

    def progress(item: int) -> None:
        state["current_item"] = item
        stop_if_requested()
        for handle in handles:
            _durable_flush(handle)
        persist()
        print(f"[progress] stage={state['stage']} item={item}", file=out, flush=True)

    def heartbeat() -> None:
        while not stop_heartbeat.wait(heartbeat_seconds):
            print(
                f"[heartbeat] stage={state['stage']} target={state['current_target']} "
                f"item={state['current_item']} checks={state['fiber_checks']}",
                file=out,
                flush=True,
            )

    def stop_if_requested() -> None:
        if deferred.signal_name is not None:
            state["stopped_by"] = deferred.signal_name
            raise ProbeStopped
        if time.time() - float(state["started_unix"]) > wall_seconds:
            state["stopped_by"] = "wall_seconds"
            raise ProbeStopped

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
        stop_if_requested()
        mechanical_numerator = max(profile.numerator for profile in profiles)
        if expected_mechanical_numerator is not None and mechanical_numerator != expected_mechanical_numerator:
            raise ArithmeticError("mechanical numerator does not match the pinned value")
        state["mechanical_numerator"] = mechanical_numerator
        state["x_mech_floor"] = mechanical_numerator // spec.denominator
        if require_unsaturated and 12 * spec.denominator > mechanical_numerator:
            raise ArithmeticError("declared M=12 transition is not unsaturated")

        state["stage"] = "pairing_fibers"
        state["current_item"] = 0
        persist()
        paired = pair_prefix_fibers(profiles, spec)
        state["fibers"] = len(paired)
        for pair_number, pair in enumerate(paired, start=1):
            fiber = pair.first.fiber
            indexes = pair.profile_indexes
            fiber_writer.writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "n": spec.n,
                    "u": spec.u,
                    "z": spec.z,
                    "fiber_index": pair.index,
                    "support": json.dumps(fiber.key.support, separators=(",", ":")),
                    "prefix_1": "".join(map(str, pair.first.fiber.key.prefix)),
                    "prefix_2": "".join(map(str, pair.second.fiber.key.prefix)),
                    "suffix": "".join(map(str, fiber.key.suffix)),
                    "profiles": len(indexes),
                    "profile_indexes_json": json.dumps(indexes, separators=(",", ":")),
                    "membership_sha256": _membership_hash(indexes),
                    "variable_coordinates": fiber.variable_coordinates,
                    "p_minus_json": json.dumps(fiber.p_minus, separators=(",", ":")),
                    "p_plus_json": json.dumps(fiber.p_plus, separators=(",", ":")),
                    "rho_minus": fiber.rho_minus,
                    "rho_plus": fiber.rho_plus,
                }
            )
            if pair_number % 1000 == 0:
                state["current_item"] = pair_number
                _durable_flush(fibers_handle)
                persist()
        _durable_flush(fibers_handle)

        targets = _targets(profiles, spec, 0)
        target_records: list[dict[str, object]] = []
        state["stage"] = "auditing_targets"
        for target_number, target in enumerate(targets, start=1):
            stop_if_requested()
            state["current_target"] = target.name
            state["current_item"] = 0
            persist()
            record, _ = audit_target(
                spec=spec,
                target=target,
                paired=paired,
                transition_writer=transition_writer,
                witness_handle=witnesses_handle,
                progress=progress,
            )
            target_writer.writerow(record)
            _durable_flush(targets_handle)
            _durable_flush(transitions_handle)
            target_records.append(record)
            state["targets"] = target_number
            state["fiber_checks"] = target_number * len(paired)
            if target.kind == "zero":
                state["zero_false_hard_1"] = record["false_hard_1"]
                state["zero_false_hard_2"] = record["false_hard_2"]
                state["zero_disposition"] = record["disposition"]
            persist()
            print(
                f"[target] name={target.name} false_hard={record['false_hard_1']}->"
                f"{record['false_hard_2']} candidates={record['candidate_count_1']}->"
                f"{record['candidate_count_2']}",
                file=out,
                flush=True,
            )

        zero = target_records[0]
        controls = target_records[1:]
        zero_stays = int(zero["stay_hard"])
        panel_disposition = (
            "zero_resolved"
            if int(zero["false_hard_2"]) == 0
            else "zero_hard_target_selective"
            if all(int(record["false_hard_2"]) != int(zero["false_hard_2"]) for record in controls)
            else "zero_hard_control_overlap"
        )
        state["panel_disposition"] = panel_disposition
        row_record = {
            "schema_version": SCHEMA_VERSION,
            "n": spec.n,
            "u": spec.u,
            "z": spec.z,
            "denominator": spec.denominator,
            "profiles": len(profiles),
            "fibers": len(paired),
            "targets": len(targets),
            "fiber_checks": len(targets) * len(paired),
            "mechanical_numerator": mechanical_numerator,
            "x_mech_floor": mechanical_numerator // spec.denominator,
            "modulus_1": 6,
            "modulus_2": 12,
            "zero_false_hard_1": zero["false_hard_1"],
            "zero_false_hard_2": zero["false_hard_2"],
            "zero_drops": zero["drop"],
            "zero_stays": zero_stays,
            "zero_candidate_loss": zero["candidate_loss"],
            "control_false_hard_1": sum(int(record["false_hard_1"]) for record in controls),
            "control_false_hard_2": sum(int(record["false_hard_2"]) for record in controls),
            "control_drops": sum(int(record["drop"]) for record in controls),
            "disposition": panel_disposition,
            "status": "complete",
        }
        row_writer.writerow(row_record)
        for handle in handles:
            _durable_flush(handle)
        state["status"] = "complete"
        state["stage"] = "complete"
        state["current_target"] = None
        state["current_item"] = 0
        persist()
        _write_jsonl(events_handle, {"schema_version": SCHEMA_VERSION, "event": "complete", "row": row_record})
        print(
            f"[complete] profiles={len(profiles)} fibers={len(paired)} "
            f"zero={zero['false_hard_1']}->{zero['false_hard_2']} "
            f"disposition={panel_disposition}",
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
        failure = {"schema_version": SCHEMA_VERSION, "failure": state["failure"], "context": context}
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
        default=Path("working_data/cross-row-structure/IA14.4-hq1a-02"),
    )
    parser.add_argument("--profile-checkpoint-every", type=int, default=10_000)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--wall-seconds", type=float, default=600.0)
    parser.add_argument("--session-name", default="ia144_hq1a_02")
    parser.add_argument(
        "--log-path",
        type=Path,
        default=Path("working_data/cross-row-structure/IA14.4-hq1a-02.log"),
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    rows = parse_rows(args.row)
    if len(rows) != 1:
        raise ValueError("HQ-1a accepts exactly one n:u row")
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
