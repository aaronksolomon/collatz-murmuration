#!/usr/bin/env python3
"""Audit exact target-specific adversarial survival in the TFT-R12 game."""

from __future__ import annotations

import argparse
import csv
import json
import os
import shlex
import signal
import sys
import time
from contextlib import ExitStack
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_ia11_endpoint_audit import inverse_knight_unit
from tools.probe_tft_hl_depth2 import PROFILES, D, N, U, W, Z, _load_profiles
from tools.probe_tft_hole_landing import cell_geometry, mass_of_mask, sha256_file

SCHEMA_VERSION = "tft-hl1s-v1"
DEPTH3_FAMILIES = Path("working_data/target-fiber-testing/TFT-hl1d3-01-families.csv")
DEPTH3_TARGETS = Path("working_data/target-fiber-testing/TFT-hl1d3-01-targets.csv")
EXPECTED_HASHES = {
    PROFILES: "c7d5df54f9b68f40f60876be8f5557b6ba830b0663468e687d667d7a0ec54ea4",
    DEPTH3_FAMILIES: "612800b2f07fcb364b6c6a117f2d09623c79bd8cd4e9da7772d321a628c3873e",
    DEPTH3_TARGETS: "2307cee91424e88aa13dfcb19b234defd7eb0273bedb4d50a3b26ccffcb6d5ad",
}

STATE_FIELDS = (
    "schema_version",
    "target_label",
    "retained_floor",
    "depth_remaining",
    "a_mask",
    "b_mask",
    "free_mask",
    "free_cells",
    "minimum_phase",
    "maximum_phase",
    "filter_minimum_mass",
    "filter_maximum_mass",
    "lower_deficit_slack",
    "upper_deficit_slack",
    "certified",
    "chosen_controller_cell_label",
    "adversary_ideal_positive_mask",
)
ROOT_FIELDS = (
    "schema_version",
    "target_label",
    "target_phase",
    "target_deficit",
    "depth",
    "q1_certified",
    "q2_status",
    "new_states",
    "total_states",
    "elapsed_seconds",
)
CONTROL_FIELDS = (
    "schema_version",
    "target_label",
    "target",
    "target_phase",
    "profile_index",
    "ideal_mask",
)


@dataclass(frozen=True, slots=True)
class Decision:
    certified: bool
    chosen_cell: int | None
    adversary_positive_mask: int


@dataclass(frozen=True, slots=True)
class SearchRecord:
    phase: int
    floor: int
    a_mask: int
    b_mask: int
    depth: int
    decision: Decision


class TargetSearch:
    """Exact target-only TFT-R9 recurrence with compact adversary choices."""

    def __init__(
        self,
        *,
        weights: tuple[int, ...],
        down_masks: tuple[int, ...],
        up_masks: tuple[int, ...],
        on_state: Callable[[SearchRecord], None] | None = None,
    ) -> None:
        if not weights or len(weights) != len(down_masks) or len(weights) != len(up_masks):
            raise ValueError("weights and closure masks must have equal positive length")
        self.weights = weights
        self.down_masks = down_masks
        self.up_masks = up_masks
        self.full_mask = (1 << len(weights)) - 1
        self.total_mass = sum(weights)
        self.on_state = on_state
        self.memo: dict[tuple[int, int, int, int, int], Decision] = {}
        self.mass_cache = {0: 0, self.full_mask: self.total_mass}

    def mass(self, mask: int) -> int:
        if mask not in self.mass_cache:
            self.mass_cache[mask] = mass_of_mask(mask, self.weights)
        return self.mass_cache[mask]

    def children(self, a_mask: int, b_mask: int, cell: int) -> tuple[tuple[int, int], tuple[int, int]]:
        bit = 1 << cell
        if not b_mask & bit or a_mask & bit:
            raise ValueError("query cell is not free")
        positive = a_mask | self.down_masks[cell], b_mask
        negative = a_mask, b_mask & ~self.up_masks[cell]
        if positive[0] & ~positive[1] or negative[0] & ~negative[1]:
            raise ArithmeticError("closure produced an inconsistent child")
        return positive, negative

    def slacks(self, phase: int, a_mask: int, b_mask: int) -> tuple[int, int]:
        target_deficit = self.total_mass - phase
        filter_minimum = self.total_mass - self.mass(b_mask)
        filter_maximum = self.total_mass - self.mass(a_mask)
        return target_deficit - filter_minimum, filter_maximum - target_deficit

    def certify(self, phase: int, a_mask: int, b_mask: int, depth: int, *, floor: int) -> bool:
        if floor not in {1, 2} or depth < 0 or a_mask & ~b_mask:
            raise ValueError("invalid target recurrence state")
        key = phase, floor, a_mask, b_mask, depth
        if key in self.memo:
            return self.memo[key].certified

        low = self.mass(a_mask)
        high = self.mass(b_mask)
        miss = phase < low or phase > high
        if miss and (floor == 1 or a_mask != b_mask):
            decision = Decision(True, None, 0)
        elif depth == 0:
            decision = Decision(False, None, 0)
        else:
            remaining = b_mask & ~a_mask
            adversary_positive_mask = 0
            chosen_cell: int | None = None
            while remaining:
                bit = remaining & -remaining
                cell = bit.bit_length() - 1
                remaining ^= bit
                positive, negative = self.children(a_mask, b_mask, cell)
                if not self.certify(phase, *positive, depth - 1, floor=floor):
                    adversary_positive_mask |= bit
                    continue
                if not self.certify(phase, *negative, depth - 1, floor=floor):
                    continue
                chosen_cell = cell
                break
            decision = Decision(
                chosen_cell is not None,
                chosen_cell,
                0 if chosen_cell is not None else adversary_positive_mask,
            )

        self.memo[key] = decision
        if self.on_state is not None:
            self.on_state(SearchRecord(phase, floor, a_mask, b_mask, depth, decision))
        return decision.certified

    def policy(self, phase: int, a_mask: int, b_mask: int, depth: int, *, floor: int) -> dict[str, object] | None:
        if not self.certify(phase, a_mask, b_mask, depth, floor=floor):
            return None
        decision = self.memo[(phase, floor, a_mask, b_mask, depth)]
        if decision.chosen_cell is None:
            return {
                "kind": "leaf",
                "a_mask": a_mask,
                "b_mask": b_mask,
                "minimum_phase": self.mass(a_mask),
                "maximum_phase": self.mass(b_mask),
            }
        positive, negative = self.children(a_mask, b_mask, decision.chosen_cell)
        positive_policy = self.policy(phase, *positive, depth - 1, floor=floor)
        negative_policy = self.policy(phase, *negative, depth - 1, floor=floor)
        if positive_policy is None or negative_policy is None:
            raise ArithmeticError("certified state lacks a controller policy")
        return {
            "kind": "query",
            "cell_index": decision.chosen_cell,
            "positive": positive_policy,
            "negative": negative_policy,
        }


@dataclass(frozen=True, slots=True)
class OutputPaths:
    states: Path
    roots: Path
    strategies: Path
    controls: Path
    events: Path
    failures: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return (self.states, self.roots, self.strategies, self.controls, self.events, self.failures)

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


@dataclass
class DeferredStop:
    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


class ProbeStopped(RuntimeError):
    """The probe reached a resource ceiling or received a stop signal."""


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        states=prefix.with_name(prefix.name + "-states.csv"),
        roots=prefix.with_name(prefix.name + "-roots.csv"),
        strategies=prefix.with_name(prefix.name + "-strategies.jsonl"),
        controls=prefix.with_name(prefix.name + "-controls.csv"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        failures=prefix.with_name(prefix.name + "-failures.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def _write_atomic(path: Path, value: dict[str, object] | str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    text = value if isinstance(value, str) else json.dumps(value, indent=2, sort_keys=True) + "\n"
    temporary.write_text(text, encoding="utf-8")
    temporary.replace(path)


def _flush(handles: tuple[TextIO, ...]) -> None:
    for handle in handles:
        handle.flush()
        os.fsync(handle.fileno())


def _jsonl(handle: TextIO, record: dict[str, object], *, durable: bool = False) -> None:
    handle.write(json.dumps(record, sort_keys=True, separators=(",", ":")) + "\n")
    if durable:
        _flush((handle,))


def _target_rows() -> dict[str, dict[str, str]]:
    selected: dict[str, dict[str, str]] = {}
    with DEPTH3_TARGETS.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            label = row["target_label"]
            if label in selected:
                for field in ("target", "target_phase", "target_deficit", "occupied"):
                    if row[field] != selected[label][field]:
                        raise ArithmeticError("depth-three target rows disagree across depths")
            else:
                selected[label] = row
    if set(selected) != {"zero", "gap_alias", "occupied_left", "anchor"}:
        raise ArithmeticError("unexpected target labels")
    return selected


def _population(a_mask: int, b_mask: int, profile_masks: list[int]) -> int:
    return sum(1 for mask in profile_masks if mask & a_mask == a_mask and mask & ~b_mask == 0)


def _annotate_policy(policy: dict[str, object], *, cells: tuple[int, ...], profile_masks: list[int]) -> None:
    if policy["kind"] == "leaf":
        policy["population"] = _population(int(policy["a_mask"]), int(policy["b_mask"]), profile_masks)
        return
    cell_index = int(policy.pop("cell_index"))
    policy["cell_label"] = cells[cell_index]
    _annotate_policy(policy["positive"], cells=cells, profile_masks=profile_masks)  # type: ignore[arg-type]
    _annotate_policy(policy["negative"], cells=cells, profile_masks=profile_masks)  # type: ignore[arg-type]


def _summary_text(state: dict[str, object], paths: OutputPaths, command: str) -> str:
    return (
        "# TFT-HL1 Target-Survival Audit 01 — Operational Manifest\n\n"
        f"Status: {state['status']}\n\n"
        f"Disposition: `{state['disposition']}`\n\n"
        f"Command: `{command}`\n\n"
        "Exact domain: complete prime row $(n,u,z,D)=(22,13,9,2{,}599{,}981)$; "
        "zero and matched missing target through maximum depth six.\n\n"
        f"Memoized states: {state['states']}.\n\n"
        f"Completed root-depth evaluations: {state['root_depths']}.\n\n"
        "## Artifacts\n\n" + "\n".join(f"- `{path}`" for path in paths.streams()) + "\n"
    )


def run_probe(  # noqa: C901, PLR0913, PLR0915
    *,
    output_prefix: Path,
    max_depth: int,
    checkpoint_interval: int,
    heartbeat_seconds: float,
    wall_seconds: float,
    output_gib: float,
    session_name: str,
    log_path: Path,
    command: str,
    deferred_stop: DeferredStop,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    if max_depth < 0 or checkpoint_interval < 1 or heartbeat_seconds <= 0 or wall_seconds <= 0 or output_gib <= 0:
        raise ValueError("resource controls must be positive and depth nonnegative")
    paths = output_paths(output_prefix)
    paths.states.parent.mkdir(parents=True, exist_ok=True)
    existing = [path for path in paths.all_paths() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite outputs: {existing}")
    for path, expected in EXPECTED_HASHES.items():
        if sha256_file(path) != expected:
            raise ArithmeticError(f"pinned input hash mismatch: {path}")

    start = time.monotonic()
    last_heartbeat = start
    output_limit = int(output_gib * 1024**3)
    counters = {"states": 0, "root_depths": 0, "strategies": 0, "controls": 0}
    completed: dict[str, int] = {}
    with ExitStack() as stack:
        handles = {path: stack.enter_context(path.open("x", newline="", encoding="utf-8")) for path in paths.streams()}
        writers = {
            "states": csv.DictWriter(handles[paths.states], fieldnames=STATE_FIELDS),
            "roots": csv.DictWriter(handles[paths.roots], fieldnames=ROOT_FIELDS),
            "controls": csv.DictWriter(handles[paths.controls], fieldnames=CONTROL_FIELDS),
        }
        for writer in writers.values():
            writer.writeheader()
        _jsonl(
            handles[paths.events],
            {
                "schema_version": SCHEMA_VERSION,
                "event": "start",
                "session_name": session_name,
                "log_path": str(log_path),
                "command": command,
            },
            durable=True,
        )

        def progress(stage: str, *, force: bool = False) -> None:
            nonlocal last_heartbeat
            now = time.monotonic()
            if deferred_stop.signal_name:
                raise ProbeStopped(f"received {deferred_stop.signal_name}")
            if now - start > wall_seconds:
                raise ProbeStopped("wall ceiling reached")
            if force or now - last_heartbeat >= heartbeat_seconds or counters["states"] % checkpoint_interval == 0:
                _flush(tuple(handles.values()))
                output_bytes = sum(path.stat().st_size for path in paths.streams())
                if output_bytes > output_limit:
                    raise ProbeStopped("output ceiling reached")
                _write_atomic(
                    paths.checkpoint,
                    {
                        "schema_version": SCHEMA_VERSION,
                        "status": "running",
                        "stage": stage,
                        "elapsed_seconds": round(now - start, 6),
                        "completed_depths": completed,
                        **counters,
                    },
                )
                print(
                    f"[heartbeat] stage={stage} states={counters['states']} roots={counters['root_depths']} "
                    f"elapsed={now - start:.1f}s output_mib={output_bytes / 1024**2:.1f}",
                    file=out,
                    flush=True,
                )
                last_heartbeat = now

        cells, weights, down_masks, up_masks, _ = cell_geometry(u=U, z=Z)
        if len(cells) != 48 or sum(weights) != W:
            raise ArithmeticError("row cell geometry failed")
        alpha = inverse_knight_unit(U, Z, D)
        kappa = 24 * (alpha - 1) * pow(2, -N, D) % D
        profile_masks, profile_masses = _load_profiles(cells=cells, cell_masses=weights, kappa=kappa)
        target_rows = _target_rows()
        phase_labels = {
            int(target_rows["zero"]["target_phase"]): "zero",
            int(target_rows["gap_alias"]["target_phase"]): "gap_alias",
        }
        progress("inputs", force=True)

        for label in ("occupied_left", "anchor"):
            row = target_rows[label]
            phase = int(row["target_phase"])
            try:
                index = profile_masses.index(phase)
            except ValueError as error:
                raise ArithmeticError("occupied control lacks a profile witness") from error
            writers["controls"].writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "target_label": label,
                    "target": row["target"],
                    "target_phase": phase,
                    "profile_index": index + 1,
                    "ideal_mask": profile_masks[index],
                }
            )
            counters["controls"] += 1

        def record_state(record: SearchRecord) -> None:
            counters["states"] += 1
            label = phase_labels[record.phase]
            low = search.mass(record.a_mask)
            high = search.mass(record.b_mask)
            lower_slack, upper_slack = search.slacks(record.phase, record.a_mask, record.b_mask)
            free_mask = record.b_mask & ~record.a_mask
            writers["states"].writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "target_label": label,
                    "retained_floor": record.floor,
                    "depth_remaining": record.depth,
                    "a_mask": record.a_mask,
                    "b_mask": record.b_mask,
                    "free_mask": free_mask,
                    "free_cells": free_mask.bit_count(),
                    "minimum_phase": low,
                    "maximum_phase": high,
                    "filter_minimum_mass": W - high,
                    "filter_maximum_mass": W - low,
                    "lower_deficit_slack": lower_slack,
                    "upper_deficit_slack": upper_slack,
                    "certified": int(record.decision.certified),
                    "chosen_controller_cell_label": ""
                    if record.decision.chosen_cell is None
                    else cells[record.decision.chosen_cell],
                    "adversary_ideal_positive_mask": record.decision.adversary_positive_mask,
                }
            )
            progress("recurrence")

        search = TargetSearch(weights=weights, down_masks=down_masks, up_masks=up_masks, on_state=record_state)
        first_hits: dict[str, tuple[int, bool]] = {}
        alias_active = True
        for depth in range(max_depth + 1):
            for label in ("zero", "gap_alias"):
                if label == "gap_alias" and not alias_active:
                    continue
                if label in first_hits:
                    continue
                row = target_rows[label]
                phase = int(row["target_phase"])
                before = counters["states"]
                q1 = search.certify(phase, 0, search.full_mask, depth, floor=1)
                q2_status = "inferred_false"
                q2 = False
                if q1:
                    q2 = search.certify(phase, 0, search.full_mask, depth, floor=2)
                    q2_status = "exact_true" if q2 else "exact_false"
                    first_hits[label] = depth, q2
                    if label == "gap_alias":
                        alias_active = False
                writers["roots"].writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "target_label": label,
                        "target_phase": phase,
                        "target_deficit": W - phase,
                        "depth": depth,
                        "q1_certified": int(q1),
                        "q2_status": q2_status,
                        "new_states": counters["states"] - before,
                        "total_states": counters["states"],
                        "elapsed_seconds": format(time.monotonic() - start, ".6f"),
                    }
                )
                counters["root_depths"] += 1
                if q1:
                    policy = search.policy(phase, 0, search.full_mask, depth, floor=2 if q2 else 1)
                    if policy is None:
                        raise ArithmeticError("root certificate lacks a controller policy")
                    _annotate_policy(policy, cells=cells, profile_masks=profile_masks)
                    _jsonl(
                        handles[paths.strategies],
                        {
                            "schema_version": SCHEMA_VERSION,
                            "strategy_role": "controller",
                            "target_label": label,
                            "depth": depth,
                            "retained_floor": 2 if q2 else 1,
                            "policy": policy,
                        },
                    )
                else:
                    decision = search.memo[(phase, 1, 0, search.full_mask, depth)]
                    _jsonl(
                        handles[paths.strategies],
                        {
                            "schema_version": SCHEMA_VERSION,
                            "strategy_role": "adversary_root",
                            "target_label": label,
                            "depth": depth,
                            "retained_floor": 1,
                            "root_adversary_ideal_positive_mask": decision.adversary_positive_mask,
                            "state_stream": str(paths.states),
                        },
                    )
                counters["strategies"] += 1
                completed[label] = depth
                progress("root_depth", force=True)
            if "zero" in first_hits:
                break

        if "zero" in first_hits:
            zero_depth, zero_q2 = first_hits["zero"]
            disposition = "HL-1SZ" if zero_q2 else "HL-1SR"
        elif "gap_alias" in first_hits:
            disposition = "HL-1SG"
        elif completed.get("zero") == max_depth and completed.get("gap_alias") == max_depth:
            disposition = "HL-1SS"
        else:
            raise ArithmeticError("target depth loop ended without a disposition")

        _flush(tuple(handles.values()))
        elapsed = time.monotonic() - start
        state: dict[str, object] = {
            "schema_version": SCHEMA_VERSION,
            "status": "complete",
            "disposition": disposition,
            **counters,
            "completed_depths": completed,
            "first_hits": {key: {"depth": value[0], "q2": int(value[1])} for key, value in first_hits.items()},
            "memo_entries": len(search.memo),
            "elapsed_seconds": round(elapsed, 6),
        }
        _jsonl(handles[paths.events], {"event": "complete", **state}, durable=True)
        _flush(tuple(handles.values()))
        _write_atomic(paths.checkpoint, state)
        _write_atomic(paths.summary, _summary_text(state, paths, command))
        print(
            f"[complete] disposition={disposition} completed={completed} states={counters['states']} "
            f"elapsed={elapsed:.1f}s",
            file=out,
            flush=True,
        )
        return state


def _record_failure(prefix: Path, error: BaseException, command: str) -> None:
    paths = output_paths(prefix)
    disposition = "HL-1SX" if isinstance(error, ProbeStopped) else "HL-1SA"
    prior: dict[str, object] = {}
    if paths.checkpoint.exists():
        try:
            prior = json.loads(paths.checkpoint.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            prior = {}
    record = {
        "schema_version": SCHEMA_VERSION,
        "event": "failure",
        "disposition": disposition,
        "error_type": type(error).__name__,
        "error": str(error),
        "command": command,
    }
    paths.failures.parent.mkdir(parents=True, exist_ok=True)
    with paths.failures.open("a", encoding="utf-8") as handle:
        _jsonl(handle, record, durable=True)
    _write_atomic(paths.checkpoint, {**prior, "status": "incomplete", **record})
    if not paths.summary.exists():
        _write_atomic(
            paths.summary,
            "# TFT-HL1 Target-Survival Audit 01 — Operational Manifest\n\n"
            f"Status: incomplete\n\nDisposition: `{disposition}`\n\n"
            f"Failure: `{type(error).__name__}: {error}`\n",
        )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--max-depth", type=int, default=6)
    parser.add_argument("--checkpoint-interval", type=int, default=250)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--wall-seconds", type=float, default=1800.0)
    parser.add_argument("--output-gib", type=float, default=1.0)
    parser.add_argument("--session-name", default="tft_hl1s_01")
    parser.add_argument("--log-path", type=Path, required=True)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    command = shlex.join(sys.argv)
    deferred = DeferredStop()
    previous = {signum: signal.signal(signum, deferred.request) for signum in (signal.SIGINT, signal.SIGTERM)}
    try:
        run_probe(
            output_prefix=args.output_prefix,
            max_depth=args.max_depth,
            checkpoint_interval=args.checkpoint_interval,
            heartbeat_seconds=args.heartbeat_seconds,
            wall_seconds=args.wall_seconds,
            output_gib=args.output_gib,
            session_name=args.session_name,
            log_path=args.log_path,
            command=command,
            deferred_stop=deferred,
        )
    except BaseException as error:
        _record_failure(args.output_prefix, error, command)
        print(f"[failed] error={type(error).__name__}: {error}", flush=True)
        return 1
    finally:
        for signum, handler in previous.items():
            signal.signal(signum, handler)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
