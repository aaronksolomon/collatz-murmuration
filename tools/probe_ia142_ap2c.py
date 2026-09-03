#!/usr/bin/env python3
"""Audit one-cell-family deletions from the anchored Hasse difference field."""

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
from dataclasses import dataclass
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_ia11_endpoint_audit import ideal_from_bridge

SCHEMA_VERSION = "ia14.2-ap2c-v1"
PINNED_INPUT_SHA256 = "221a05bf6314590b58d1a2c71f8122c06fc9b67ac6bee86f5a633509075e8744"
PINNED_U = 17
PINNED_Z = 10
PINNED_DENOMINATOR = 5_077_565
PINNED_PROFILES = 312_455
PINNED_IMAGE_SIZE = 307_338
PINNED_COLLISION_EXCESS = 5_117
PINNED_GAPS = 72

PROFILE_FIELDS = (
    "schema_version",
    "profile_index",
    "endpoint_residue",
    "bridge_json",
    "ideal_size",
    "zero_hit",
)
CELL_FIELDS = (
    "schema_version",
    "cell_index",
    "gap",
    "bridge_phase",
    "bridge_level",
    "deleted_hasse_edges",
    "component_minus_profiles",
    "component_plus_profiles",
    "component_plus_endpoints",
    "component_plus_collision_excess",
    "component_plus_singletons",
    "component_plus_repeated_residues",
    "least_singleton_endpoint",
    "disposition",
)
WITNESS_FIELDS = (
    "schema_version",
    "cell_index",
    "gap",
    "bridge_phase",
    "bridge_level",
    "deleted_hasse_edges",
    "singleton_endpoint",
    "source_profile_index",
    "source_bridge_json",
    "component_shift",
    "transformed_endpoint",
    "transformed_anchor",
    "zero_hits",
    "neutral_descent",
    "verification",
)


@dataclass(frozen=True, slots=True)
class Profile:
    index: int
    endpoint: int
    bridge: bytes


@dataclass(frozen=True, slots=True)
class CellCoordinate:
    gap: int
    phase: int
    level: int


@dataclass(frozen=True)
class OutputPaths:
    profiles: Path
    cells: Path
    witnesses: Path
    survivors: Path
    events: Path
    failures: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return (
            self.profiles,
            self.cells,
            self.witnesses,
            self.survivors,
            self.events,
            self.failures,
        )

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


@dataclass
class DeferredSignal:
    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


class ProbeStopped(RuntimeError):
    """Cooperative partial-run stop."""


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        profiles=prefix.with_name(prefix.name + "-profiles.csv"),
        cells=prefix.with_name(prefix.name + "-cells.csv"),
        witnesses=prefix.with_name(prefix.name + "-witnesses.csv"),
        survivors=prefix.with_name(prefix.name + "-survivors.jsonl"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        failures=prefix.with_name(prefix.name + "-failures.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def semigroup_gaps(u: int, z: int) -> tuple[int, ...]:
    """Return the positive gaps of the coprime two-generator semigroup."""
    if not 0 < z < u:
        raise ValueError("semigroup gaps require 0 < z < u")
    frobenius = u * z - u - z
    representable = {a * u + b * z for a in range(z) for b in range(u)}
    return tuple(value for value in range(1, frobenius + 1) if value not in representable)


def cell_coordinates(u: int, z: int) -> tuple[CellCoordinate, ...]:
    """Return every gap in the exact bridge phase/level coordinates."""
    inverse_z = pow(z, -1, u)
    coordinates: list[CellCoordinate] = []
    for gap in semigroup_gaps(u, z):
        residue = gap % u
        phase = residue * inverse_z % u
        level, remainder = divmod(gap - residue, u)
        if remainder or phase == 0 or phase * z % u != residue or level < 0:
            raise ArithmeticError("gap failed bridge-coordinate reconstruction")
        coordinates.append(CellCoordinate(gap, phase, level))
    return tuple(coordinates)


def bridge_contains(bridge: bytes | tuple[int, ...], cell: CellCoordinate) -> bool:
    """Return whether a bridge ideal contains the declared gap cell."""
    return bridge[cell.phase] > cell.level


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _durable_flush(handle: TextIO) -> None:
    handle.flush()
    os.fsync(handle.fileno())


def _write_jsonl(handle: TextIO, record: dict[str, object]) -> None:
    handle.write(json.dumps(record, sort_keys=True, separators=(",", ":")) + "\n")
    _durable_flush(handle)


def _write_atomic(path: Path, value: dict[str, object] | str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    text = value if isinstance(value, str) else json.dumps(value, indent=2, sort_keys=True) + "\n"
    temporary.write_text(text, encoding="utf-8")
    temporary.replace(path)


def _histogram_sha256(counts: Counter[int]) -> str:
    digest = hashlib.sha256()
    for residue in sorted(counts):
        digest.update(f"{residue},{counts[residue]}\n".encode())
    return digest.hexdigest()


def hasse_edge_counts(
    profiles: tuple[Profile, ...],
    *,
    u: int,
    z: int,
    gaps: frozenset[int],
) -> Counter[int]:
    """Count exact Hasse edges by the unique removed gap cell."""
    bridge_set = {profile.bridge for profile in profiles}
    counts: Counter[int] = Counter()
    for profile in profiles:
        bridge = profile.bridge
        for phase in range(1, u):
            height = bridge[phase]
            if height == 0:
                continue
            lower = bytearray(bridge)
            lower[phase] -= 1
            if bytes(lower) not in bridge_set:
                continue
            residue = phase * z % u
            gap = residue + u * (height - 1)
            if gap not in gaps:
                raise ArithmeticError("Hasse edge removed a non-gap cell")
            counts[gap] += 1
    return counts


def _summary_text(state: dict[str, object], paths: OutputPaths) -> str:
    return f"""# IA14.2 AP-2c Cell-Family Scale Deletion Audit — Operational Manifest

Status: {state["status"]}

Exact domain: complete $(17,10)$ gap-ideal lattice and endpoint map.

- schema: `{SCHEMA_VERSION}`
- input: `{state["input_path"]}`
- input SHA-256: `{state["input_sha256"]}`
- denominator: {state["denominator"]}
- accepted profiles: {state["profiles"]}
- endpoint image: {state["image_size"]}
- collision excess: {state["collision_excess"]}
- legal cells: {state["legal_cells"]}
- total Hasse edges: {state["hasse_edges"]}
- completed cell deletions: {state["cells_completed"]}
- isolated-zero witnesses: {state["witnesses"]}
- surviving deletions: {state["survivors"]}
- minimum component-plus profiles: {state["minimum_component_plus_profiles"]}
- minimum component-plus singletons: {state["minimum_component_plus_singletons"]}
- disposition: `{state["disposition"]}`
- stage: `{state["stage"]}`
- current gap: `{state["current_gap"]}`
- stopped by: `{state["stopped_by"]}`
- failure: `{state["failure"]}`
- profile audit: `{paths.profiles}`
- cell aggregates: `{paths.cells}`
- witnesses: `{paths.witnesses}`
- survivor histograms: `{paths.survivors}`
- events: `{paths.events}`
- failures: `{paths.failures}`
- checkpoint: `{paths.checkpoint}`
- command: `{state["command"]}`
- session: `{state["session_name"]}`
- status check: `screen -ls | rg {state["session_name"]}`
- log: `{state["log_path"]}`

Scope: exact only for deletion of one cell-typed Hasse-edge family on this
finite row. Component-shift controls are not canonical Collatz endpoint maps,
cycle witnesses, asymptotic results, or intrinsic complexity lower bounds.
"""


def run_probe(  # noqa: C901, PLR0913, PLR0915
    *,
    input_path: Path,
    expected_input_sha256: str,
    u: int,
    z: int,
    denominator: int,
    output_prefix: Path,
    checkpoint_every: int,
    heartbeat_seconds: float,
    wall_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    expected_profiles: int | None = PINNED_PROFILES,
    expected_image_size: int | None = PINNED_IMAGE_SIZE,
    expected_collision_excess: int | None = PINNED_COLLISION_EXCESS,
    expected_gap_count: int | None = PINNED_GAPS,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    """Run the complete cell-family deletion and isolated-zero audit."""
    if checkpoint_every <= 0 or not 0 < heartbeat_seconds <= 3 or wall_seconds <= 0:
        raise ValueError("checkpoint and wall must be positive; heartbeat must lie in (0,3]")
    digest = _sha256(input_path)
    if digest != expected_input_sha256:
        raise ValueError("input profile stream SHA-256 mismatch")
    cells = cell_coordinates(u, z)
    if expected_gap_count is not None and len(cells) != expected_gap_count:
        raise ArithmeticError("pinned legal-cell count gate failed")
    paths = output_paths(output_prefix)
    existing = [path for path in paths.all_paths() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite output artifacts: {existing}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)

    state: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running / partial",
        "input_path": str(input_path),
        "input_sha256": digest,
        "denominator": denominator,
        "profiles": 0,
        "image_size": 0,
        "collision_excess": 0,
        "legal_cells": len(cells),
        "hasse_edges": 0,
        "cells_completed": 0,
        "witnesses": 0,
        "survivors": 0,
        "minimum_component_plus_profiles": None,
        "minimum_component_plus_singletons": None,
        "stage": "initializing",
        "current_gap": None,
        "disposition": "running",
        "stopped_by": None,
        "failure": None,
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
    }
    started = time.monotonic()
    last_heartbeat = started
    deferred = DeferredSignal()
    old_handlers = {signum: signal.getsignal(signum) for signum in (signal.SIGINT, signal.SIGTERM)}
    for signum in old_handlers:
        signal.signal(signum, deferred.request)

    handles = [path.open("x", newline="", encoding="utf-8") for path in paths.streams()]
    profiles_handle, cells_handle, witnesses_handle, survivors_handle, events_handle, failures_handle = handles
    profile_writer = csv.DictWriter(profiles_handle, fieldnames=PROFILE_FIELDS)
    cell_writer = csv.DictWriter(cells_handle, fieldnames=CELL_FIELDS)
    witness_writer = csv.DictWriter(witnesses_handle, fieldnames=WITNESS_FIELDS)
    for writer in (profile_writer, cell_writer, witness_writer):
        writer.writeheader()

    def persist() -> None:
        state["elapsed_seconds"] = round(time.monotonic() - started, 6)
        for handle in handles:
            _durable_flush(handle)
        _write_atomic(paths.checkpoint, state)
        _write_atomic(paths.summary, _summary_text(state, paths))

    def progress(*, force: bool = False) -> None:
        nonlocal last_heartbeat
        now = time.monotonic()
        if deferred.signal_name is not None:
            state["stopped_by"] = deferred.signal_name
            raise ProbeStopped(deferred.signal_name)
        if now - started >= wall_seconds:
            state["stopped_by"] = "wall_seconds"
            raise ProbeStopped("wall_seconds")
        if force or now - last_heartbeat >= heartbeat_seconds:
            persist()
            print(
                f"[heartbeat] elapsed={now - started:.2f}s stage={state['stage']} "
                f"profiles={state['profiles']} cells={state['cells_completed']} "
                f"witnesses={state['witnesses']} survivors={state['survivors']} "
                f"gap={state['current_gap']}",
                file=out,
                flush=True,
            )
            last_heartbeat = now

    _write_jsonl(
        events_handle,
        {
            "schema_version": SCHEMA_VERSION,
            "event": "start",
            "input_path": str(input_path),
            "input_sha256": digest,
            "u": u,
            "z": z,
            "denominator": denominator,
            "legal_cells": len(cells),
            "command": command,
            "session": session_name,
        },
    )
    persist()
    print(f"[start] u={u} z={z} cells={len(cells)} D={denominator}", file=out, flush=True)

    profiles: list[Profile] = []
    endpoint_counts: Counter[int] = Counter()
    try:
        state["stage"] = "loading_profiles"
        gap_set = frozenset(cell.gap for cell in cells)
        with input_path.open(newline="", encoding="utf-8") as input_handle:
            reader = csv.DictReader(input_handle)
            required = {"profile_index", "flat_endpoint", "bridge_json"}
            if reader.fieldnames is None or not required.issubset(reader.fieldnames):
                raise ValueError("input profile stream is missing required fields")
            for expected_index, row in enumerate(reader, start=1):
                profile_index = int(row["profile_index"])
                endpoint = int(row["flat_endpoint"])
                bridge_tuple = tuple(int(value) for value in json.loads(row["bridge_json"]))
                if (
                    profile_index != expected_index
                    or not 0 <= endpoint < denominator
                    or len(bridge_tuple) != u + 1
                    or bridge_tuple[0] != 0
                    or bridge_tuple[-1] != 0
                    or any(not 0 <= value <= 255 for value in bridge_tuple)
                ):
                    raise ArithmeticError("input profile index, endpoint, or bridge is invalid")
                ideal = ideal_from_bridge(u, z, bridge_tuple)
                if len(ideal) != sum(bridge_tuple) or not ideal <= gap_set:
                    raise ArithmeticError("bridge did not reconstruct a legal gap ideal")
                bridge = bytes(bridge_tuple)
                for cell in cells:
                    if bridge_contains(bridge, cell) != (cell.gap in ideal):
                        raise ArithmeticError("bridge cell membership disagrees with reconstructed ideal")
                zero_hit = int(endpoint == 0)
                if zero_hit:
                    raise ArithmeticError("canonical input unexpectedly contains a zero endpoint")
                profiles.append(Profile(profile_index, endpoint, bridge))
                endpoint_counts[endpoint] += 1
                profile_writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "profile_index": profile_index,
                        "endpoint_residue": endpoint,
                        "bridge_json": row["bridge_json"],
                        "ideal_size": len(ideal),
                        "zero_hit": zero_hit,
                    }
                )
                state["profiles"] = profile_index
                state["image_size"] = len(endpoint_counts)
                state["collision_excess"] = profile_index - len(endpoint_counts)
                if profile_index % checkpoint_every == 0:
                    progress(force=True)
                else:
                    progress()

        if expected_profiles is not None and len(profiles) != expected_profiles:
            raise ArithmeticError("pinned profile population gate failed")
        if expected_image_size is not None and len(endpoint_counts) != expected_image_size:
            raise ArithmeticError("pinned endpoint-image size gate failed")
        collision_excess = len(profiles) - len(endpoint_counts)
        if expected_collision_excess is not None and collision_excess != expected_collision_excess:
            raise ArithmeticError("pinned collision-excess gate failed")
        profile_tuple = tuple(profiles)
        edge_counts = hasse_edge_counts(profile_tuple, u=u, z=z, gaps=gap_set)
        if set(edge_counts) != gap_set or any(edge_counts[gap] <= 0 for gap in gap_set):
            raise ArithmeticError("one or more cell families contain no Hasse edge")
        state["hasse_edges"] = sum(edge_counts.values())
        persist()

        state["stage"] = "auditing_cell_deletions"
        for cell_index, cell in enumerate(cells, start=1):
            state["current_gap"] = cell.gap
            component_counts: Counter[int] = Counter()
            component_profiles = 0
            for profile_index, profile in enumerate(profile_tuple, start=1):
                if bridge_contains(profile.bridge, cell):
                    component_counts[profile.endpoint] += 1
                    component_profiles += 1
                if profile_index % checkpoint_every == 0:
                    progress()
            singleton_endpoints = [residue for residue, count in component_counts.items() if count == 1]
            repeated_residues = len(component_counts) - len(singleton_endpoints)
            least_singleton = min(singleton_endpoints) if singleton_endpoints else None
            disposition = "isolated_zero_alias" if least_singleton is not None else "proper_scale_survivor"
            cell_writer.writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "cell_index": cell_index,
                    "gap": cell.gap,
                    "bridge_phase": cell.phase,
                    "bridge_level": cell.level,
                    "deleted_hasse_edges": edge_counts[cell.gap],
                    "component_minus_profiles": len(profile_tuple) - component_profiles,
                    "component_plus_profiles": component_profiles,
                    "component_plus_endpoints": len(component_counts),
                    "component_plus_collision_excess": component_profiles - len(component_counts),
                    "component_plus_singletons": len(singleton_endpoints),
                    "component_plus_repeated_residues": repeated_residues,
                    "least_singleton_endpoint": "" if least_singleton is None else least_singleton,
                    "disposition": disposition,
                }
            )
            _durable_flush(cells_handle)
            state["minimum_component_plus_profiles"] = (
                component_profiles
                if state["minimum_component_plus_profiles"] is None
                else min(int(state["minimum_component_plus_profiles"]), component_profiles)
            )
            state["minimum_component_plus_singletons"] = (
                len(singleton_endpoints)
                if state["minimum_component_plus_singletons"] is None
                else min(int(state["minimum_component_plus_singletons"]), len(singleton_endpoints))
            )

            if least_singleton is None:
                state["survivors"] = int(state["survivors"]) + 1
                _write_jsonl(
                    survivors_handle,
                    {
                        "schema_version": SCHEMA_VERSION,
                        "cell_index": cell_index,
                        "gap": cell.gap,
                        "bridge_phase": cell.phase,
                        "bridge_level": cell.level,
                        "component_profiles": component_profiles,
                        "component_endpoints": len(component_counts),
                        "histogram_sha256": _histogram_sha256(component_counts),
                        "disposition": disposition,
                    },
                )
            else:
                source = next(
                    profile
                    for profile in profile_tuple
                    if profile.endpoint == least_singleton and bridge_contains(profile.bridge, cell)
                )
                shift = (-least_singleton) % denominator
                transformed_endpoint = (source.endpoint + shift) % denominator
                if (
                    component_counts[least_singleton] != 1
                    or transformed_endpoint != 0
                    or bridge_contains(bytes(u + 1), cell)
                ):
                    raise ArithmeticError("isolated-zero component-shift witness failed")
                witness_writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "cell_index": cell_index,
                        "gap": cell.gap,
                        "bridge_phase": cell.phase,
                        "bridge_level": cell.level,
                        "deleted_hasse_edges": edge_counts[cell.gap],
                        "singleton_endpoint": least_singleton,
                        "source_profile_index": source.index,
                        "source_bridge_json": json.dumps(tuple(source.bridge), separators=(",", ":")),
                        "component_shift": shift,
                        "transformed_endpoint": transformed_endpoint,
                        "transformed_anchor": 1,
                        "zero_hits": 1,
                        "neutral_descent": 0,
                        "verification": "retained_edges_exact_anchor_fixed_unique_zero",
                    }
                )
                _durable_flush(witnesses_handle)
                state["witnesses"] = int(state["witnesses"]) + 1

            state["cells_completed"] = cell_index
            persist()
            _write_jsonl(
                events_handle,
                {
                    "schema_version": SCHEMA_VERSION,
                    "event": "cell_complete",
                    "cell_index": cell_index,
                    "gap": cell.gap,
                    "component_profiles": component_profiles,
                    "component_singletons": len(singleton_endpoints),
                    "disposition": disposition,
                },
            )
            print(
                f"[cell] index={cell_index}/{len(cells)} gap={cell.gap} "
                f"plus={component_profiles} singletons={len(singleton_endpoints)} "
                f"status={disposition}",
                file=out,
                flush=True,
            )

        state["status"] = "complete"
        state["stage"] = "complete"
        state["current_gap"] = None
        state["disposition"] = (
            "cell_family_deletion_minimal" if int(state["survivors"]) == 0 else "proper_absolute_scale_survivor"
        )
        persist()
        _write_jsonl(
            events_handle,
            {
                "schema_version": SCHEMA_VERSION,
                "event": "complete",
                "elapsed_seconds": time.monotonic() - started,
                "witnesses": state["witnesses"],
                "survivors": state["survivors"],
                "disposition": state["disposition"],
            },
        )
        print(
            f"[complete] cells={state['cells_completed']} witnesses={state['witnesses']} "
            f"survivors={state['survivors']} disposition={state['disposition']}",
            file=out,
            flush=True,
        )
    except ProbeStopped:
        state["status"] = "stopped / partial"
        state["disposition"] = "partial"
        persist()
        _write_jsonl(
            events_handle,
            {"schema_version": SCHEMA_VERSION, "event": "stopped", "reason": state["stopped_by"]},
        )
        print(f"[stopped] reason={state['stopped_by']}", file=out, flush=True)
    except Exception as error:
        state["status"] = "failed / partial"
        state["failure"] = f"{type(error).__name__}: {error}"
        state["disposition"] = "failed"
        _write_jsonl(
            failures_handle,
            {
                "schema_version": SCHEMA_VERSION,
                "error_type": type(error).__name__,
                "error": str(error),
                "stage": state["stage"],
                "profiles": state["profiles"],
                "cells_completed": state["cells_completed"],
                "current_gap": state["current_gap"],
            },
        )
        persist()
        print(f"[failed] {state['failure']}", file=out, flush=True)
        raise
    finally:
        for handle in handles:
            handle.close()
        for signum, old_handler in old_handlers.items():
            signal.signal(signum, old_handler)
    return state


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=2_048)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--wall-seconds", type=float, default=300.0)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    return parser


def main() -> int:
    args = _parser().parse_args()
    command = shlex.join(sys.argv)
    state = run_probe(
        input_path=args.input,
        expected_input_sha256=PINNED_INPUT_SHA256,
        u=PINNED_U,
        z=PINNED_Z,
        denominator=PINNED_DENOMINATOR,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        heartbeat_seconds=args.heartbeat_seconds,
        wall_seconds=args.wall_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=command,
    )
    return 0 if state["status"] == "complete" else 2


if __name__ == "__main__":
    raise SystemExit(main())
