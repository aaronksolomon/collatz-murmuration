#!/usr/bin/env python3
"""Construct maximal-factor-complexity subcubes in the XRS-R28 model."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import os
import random
import shlex
import signal
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_ut_charged_bridge import mechanical_increments

SCHEMA_VERSION = "ia14.3-sc1a-v1"
DEFAULT_ROWS = "89:56,233:147,997:629"

VERTEX_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "ell",
    "evaluation_index",
    "mask_hex",
    "raised_count",
    "factor_count",
    "maximal_complexity",
    "bridge_json",
    "word",
)
COORDINATE_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "coordinate",
    "disposition",
    "cube_dimension_before",
    "cube_dimension_after",
    "vertices_before",
    "vertices_after",
    "first_failing_mask_hex",
    "first_failing_factor_count",
)
CUBE_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "cube_vertex_index",
    "mask_hex",
    "raised_count",
    "factor_count",
    "bridge_json",
    "word",
)
ROW_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "denominator_bits",
    "ell",
    "raisable_dimension",
    "target_dimension",
    "target_vertices",
    "all_zero_factor_count",
    "base_mask_hex",
    "base_factor_count",
    "coordinates_scanned",
    "coordinates_accepted",
    "coordinates_rejected",
    "final_cube_dimension",
    "final_cube_vertices",
    "threshold_met",
    "disposition",
)


@dataclass(frozen=True, slots=True)
class RowSpec:
    n: int
    u: int
    z: int
    denominator: int


@dataclass(frozen=True)
class OutputPaths:
    vertices: Path
    coordinates: Path
    cube: Path
    rows: Path
    events: Path
    failures: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return (
            self.vertices,
            self.coordinates,
            self.cube,
            self.rows,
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
        vertices=prefix.with_name(prefix.name + "-vertices.csv"),
        coordinates=prefix.with_name(prefix.name + "-coordinates.csv"),
        cube=prefix.with_name(prefix.name + "-cube.csv"),
        rows=prefix.with_name(prefix.name + "-rows.csv"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        failures=prefix.with_name(prefix.name + "-failures.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def parse_rows(raw: str) -> tuple[RowSpec, ...]:
    rows: list[RowSpec] = []
    seen: set[tuple[int, int]] = set()
    for item in raw.split(","):
        try:
            n_text, u_text = item.split(":")
            n, u = int(n_text), int(u_text)
        except ValueError as error:
            raise ValueError("rows must use comma-separated n:u pairs") from error
        if (n, u) in seen:
            raise ValueError("row list contains a duplicate")
        seen.add((n, u))
        z = n - u
        denominator = (1 << n) - 3**u
        if not 0 < z < u or math.gcd(u, z) != 1 or denominator <= 1:
            raise ValueError("rows require coprime 0 < z < u and D > 1")
        if z + 24 >= n:
            raise ValueError("SC-1a rows require z + 24 < n")
        rows.append(RowSpec(n, u, z, denominator))
    if not rows:
        raise ValueError("at least one row is required")
    return tuple(rows)


def base_bridge(spec: RowSpec) -> tuple[int, ...]:
    return (0, 0, *((1,) * (spec.u - 2)), 0)


def raisable_coordinates(spec: RowSpec) -> tuple[int, ...]:
    increments = mechanical_increments(spec.u, spec.z)
    coordinates = tuple(t for t in range(3, spec.u) if increments[t - 1] == 1)
    if len(coordinates) != spec.z - 2:
        raise ArithmeticError("XRS-R28 raisable dimension is not z - 2")
    return coordinates


def bridge_from_mask(spec: RowSpec, coordinates: tuple[int, ...], mask: int) -> tuple[int, ...]:
    bridge = list(base_bridge(spec))
    for index, coordinate in enumerate(coordinates):
        bridge[coordinate] += (mask >> index) & 1
    return tuple(bridge)


def verify_legal_bridge(spec: RowSpec, bridge: tuple[int, ...]) -> None:
    if len(bridge) != spec.u + 1 or bridge[0] or bridge[-1]:
        raise ArithmeticError("bridge has incorrect length or endpoints")
    increments = mechanical_increments(spec.u, spec.z)
    for t, increment in enumerate(increments):
        if bridge[t] < 0 or bridge[t + 1] > bridge[t] + increment:
            raise ArithmeticError("bridge violates canonical legality")
    support = tuple(t for t, height in enumerate(bridge[:-1]) if height)
    if support != tuple(range(2, spec.u)):
        raise ArithmeticError("bridge support differs from [2,u-1]")


def word_from_bridge(spec: RowSpec, bridge: tuple[int, ...]) -> bytes:
    increments = mechanical_increments(spec.u, spec.z)
    bits = bytearray()
    for t, increment in enumerate(increments):
        gap = increment + bridge[t] - bridge[t + 1]
        if gap < 0:
            raise ArithmeticError("bridge has a negative zero gap")
        bits.append(1)
        bits.extend(b"\x00" * gap)
    word = bytes(bits)
    if len(word) != spec.n or sum(word) != spec.u:
        raise ArithmeticError("decoded word has incorrect length or weight")
    return word


def complete_transport_shadow(spec: RowSpec, ell: int) -> frozenset[int]:
    m_first = 2 + (2 * spec.z) // spec.u
    m_last = spec.u - 1 + ((spec.u - 1) * spec.z) // spec.u
    if (m_first - 1, m_last) != (2, spec.n - 2):
        raise ArithmeticError("fixed-support transport band endpoints changed")
    return frozenset(start % spec.n for start in range(m_first - ell, m_last + 1))


def cyclic_factor_count(word: bytes, ell: int) -> int:
    if not word or not 1 <= ell <= len(word):
        raise ValueError("factor length is outside the word")
    doubled = word + word
    return len({doubled[start : start + ell] for start in range(len(word))})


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


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _summary_text(state: dict[str, object], paths: OutputPaths) -> str:
    row_lines = "\n".join(
        f"- row `{row['n']}:{row['u']}`: dimension `{row['final_cube_dimension']}`, "
        f"vertices `{row['final_cube_vertices']}`, threshold `{row['target_vertices']}`, "
        f"disposition `{row['disposition']}`"
        for row in state["row_summaries"]
    )
    return f"""# IA14.3 SC-1a Maximal-Complexity Cube — Operational Manifest

Status: {state["status"]}

- schema: `{SCHEMA_VERSION}`
- rows: `{state["rows"]}`
- seed: `{state["seed"]}`
- completed rows: {state["rows_completed"]}
- evaluated vertices: {state["vertices_evaluated"]}
- accepted coordinates: {state["coordinates_accepted"]}
- rejected coordinates: {state["coordinates_rejected"]}
- threshold rows: {state["threshold_rows"]}
- disposition: `{state["disposition"]}`
- stage: `{state["stage"]}`
- current row: `{state["current_row"]}`
- stopped by: `{state["stopped_by"]}`
- failure: `{state["failure"]}`
- evaluated vertices: `{paths.vertices}`
- coordinate decisions: `{paths.coordinates}`
- final cubes: `{paths.cube}`
- row aggregates: `{paths.rows}`
- event stream: `{paths.events}`
- failure stream: `{paths.failures}`
- checkpoint: `{paths.checkpoint}`
- command: `{state["command"]}`
- session: `{state["session_name"]}`
- log: `{state["log_path"]}`

## Rows

{row_lines or "- none completed"}

## Scope

This is an exact finite modeled-scale probe outcome. It does not assert that
any cube vertex is endpoint-zero or that the displayed cycle-facing row has
the same maximal-complexity cube.
"""


def run_probe(  # noqa: C901
    *,
    rows: tuple[RowSpec, ...],
    seed: int,
    output_prefix: Path,
    checkpoint_every: int,
    heartbeat_seconds: float,
    wall_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO,
) -> dict[str, object]:
    if checkpoint_every <= 0 or heartbeat_seconds <= 0 or wall_seconds <= 0:
        raise ValueError("checkpoint, heartbeat, and wall settings must be positive")
    paths = output_paths(output_prefix)
    existing = [path for path in paths.all_paths() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite {existing[0]}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)

    started = time.monotonic()
    last_heartbeat = started
    deferred = DeferredSignal()
    previous_handlers = {signum: signal.signal(signum, deferred.request) for signum in (signal.SIGINT, signal.SIGTERM)}
    state: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running",
        "rows": ",".join(f"{row.n}:{row.u}" for row in rows),
        "seed": seed,
        "rows_completed": 0,
        "vertices_evaluated": 0,
        "coordinates_accepted": 0,
        "coordinates_rejected": 0,
        "threshold_rows": 0,
        "disposition": "running",
        "stage": "initializing",
        "current_row": None,
        "stopped_by": None,
        "failure": None,
        "row_summaries": [],
        "command": command,
        "session_name": session_name,
        "log_path": str(log_path),
    }

    handles: list[TextIO] = []
    pending_error: BaseException | None = None
    try:
        vertices_handle = paths.vertices.open("w", newline="", encoding="utf-8")
        coordinates_handle = paths.coordinates.open("w", newline="", encoding="utf-8")
        cube_handle = paths.cube.open("w", newline="", encoding="utf-8")
        rows_handle = paths.rows.open("w", newline="", encoding="utf-8")
        events_handle = paths.events.open("w", encoding="utf-8")
        failures_handle = paths.failures.open("w", encoding="utf-8")
        handles.extend([vertices_handle, coordinates_handle, cube_handle, rows_handle, events_handle, failures_handle])
        vertex_writer = csv.DictWriter(vertices_handle, fieldnames=VERTEX_FIELDS)
        coordinate_writer = csv.DictWriter(coordinates_handle, fieldnames=COORDINATE_FIELDS)
        cube_writer = csv.DictWriter(cube_handle, fieldnames=CUBE_FIELDS)
        row_writer = csv.DictWriter(rows_handle, fieldnames=ROW_FIELDS)
        for writer in (vertex_writer, coordinate_writer, cube_writer, row_writer):
            writer.writeheader()
        for handle in handles:
            _durable_flush(handle)

        def checkpoint() -> None:
            for handle in handles:
                _durable_flush(handle)
            _write_atomic(paths.checkpoint, state)
            _write_atomic(paths.summary, _summary_text(state, paths))

        def check_stop() -> None:
            nonlocal last_heartbeat
            now = time.monotonic()
            if deferred.signal_name:
                state["stopped_by"] = deferred.signal_name
                raise ProbeStopped(deferred.signal_name)
            if now - started > wall_seconds:
                state["stopped_by"] = "wall_seconds"
                raise ProbeStopped("wall_seconds")
            if now - last_heartbeat >= heartbeat_seconds:
                print(
                    f"[heartbeat] elapsed={now - started:.2f}s row={state['current_row']} "
                    f"vertices={state['vertices_evaluated']}",
                    file=out,
                    flush=True,
                )
                last_heartbeat = now

        _write_jsonl(events_handle, {"event": "start", "rows": state["rows"], "seed": seed})
        print(f"[start] rows={state['rows']} seed={seed}", file=out, flush=True)

        for row_index, spec in enumerate(rows, start=1):
            check_stop()
            ell = spec.z + 24
            coordinates = raisable_coordinates(spec)
            target_dimension = math.ceil(math.log2(spec.n))
            target_vertices = 1 << target_dimension
            state["stage"] = "row"
            state["current_row"] = f"{spec.n}:{spec.u}"
            shadow = complete_transport_shadow(spec, ell)
            if len(shadow) != spec.n:
                raise ArithmeticError("fixed-support transport shadow is not complete")

            evaluation_cache: dict[int, tuple[int, tuple[int, ...], bytes]] = {}

            def evaluate(mask: int) -> tuple[int, tuple[int, ...], bytes]:
                check_stop()
                cached = evaluation_cache.get(mask)
                if cached is not None:
                    return cached
                bridge = bridge_from_mask(spec, coordinates, mask)
                verify_legal_bridge(spec, bridge)
                word = word_from_bridge(spec, bridge)
                factor_count = cyclic_factor_count(word, ell)
                evaluation_cache[mask] = (factor_count, bridge, word)
                evaluation_index = int(state["vertices_evaluated"]) + 1
                vertex_writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "row_index": row_index,
                        "n": spec.n,
                        "u": spec.u,
                        "z": spec.z,
                        "ell": ell,
                        "evaluation_index": evaluation_index,
                        "mask_hex": hex(mask),
                        "raised_count": mask.bit_count(),
                        "factor_count": factor_count,
                        "maximal_complexity": int(factor_count == spec.n),
                        "bridge_json": json.dumps(bridge, separators=(",", ":")),
                        "word": "".join(str(bit) for bit in word),
                    }
                )
                state["vertices_evaluated"] = evaluation_index
                if evaluation_index % checkpoint_every == 0:
                    checkpoint()
                return factor_count, bridge, word

            all_zero_factor_count = evaluate(0)[0]
            generator = random.Random(seed + spec.n)
            base_mask = sum(generator.getrandbits(1) << index for index in range(len(coordinates)))
            base_factor_count = evaluate(base_mask)[0]
            cube_masks = [base_mask]
            accepted: list[int] = []
            rejected = 0
            scanned = 0

            if base_factor_count == spec.n:
                for coordinate_index, coordinate in enumerate(coordinates):
                    check_stop()
                    scanned += 1
                    candidates: list[int] = []
                    failing_mask: int | None = None
                    failing_count: int | None = None
                    for mask in cube_masks:
                        toggled = mask ^ (1 << coordinate_index)
                        factor_count = evaluate(toggled)[0]
                        if factor_count != spec.n:
                            failing_mask = toggled
                            failing_count = factor_count
                            break
                        candidates.append(toggled)
                    dimension_before = len(accepted)
                    if failing_mask is None:
                        cube_masks.extend(candidates)
                        accepted.append(coordinate)
                        state["coordinates_accepted"] = int(state["coordinates_accepted"]) + 1
                        disposition = "accepted"
                    else:
                        rejected += 1
                        state["coordinates_rejected"] = int(state["coordinates_rejected"]) + 1
                        disposition = "rejected"
                    coordinate_writer.writerow(
                        {
                            "schema_version": SCHEMA_VERSION,
                            "row_index": row_index,
                            "n": spec.n,
                            "coordinate": coordinate,
                            "disposition": disposition,
                            "cube_dimension_before": dimension_before,
                            "cube_dimension_after": len(accepted),
                            "vertices_before": 1 << dimension_before,
                            "vertices_after": len(cube_masks),
                            "first_failing_mask_hex": "" if failing_mask is None else hex(failing_mask),
                            "first_failing_factor_count": "" if failing_count is None else failing_count,
                        }
                    )
                    _durable_flush(coordinates_handle)
                    print(
                        f"[coordinate] row={spec.n}:{spec.u} t={coordinate} "
                        f"disposition={disposition} dimension={len(accepted)}",
                        file=out,
                        flush=True,
                    )
                    checkpoint()
                    if len(accepted) == target_dimension:
                        break

            for cube_vertex_index, mask in enumerate(sorted(cube_masks), start=1):
                factor_count, bridge, word = evaluate(mask)
                if factor_count != spec.n:
                    raise ArithmeticError("final cube contains a nonmaximal vertex")
                cube_writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "row_index": row_index,
                        "n": spec.n,
                        "cube_vertex_index": cube_vertex_index,
                        "mask_hex": hex(mask),
                        "raised_count": mask.bit_count(),
                        "factor_count": factor_count,
                        "bridge_json": json.dumps(bridge, separators=(",", ":")),
                        "word": "".join(str(bit) for bit in word),
                    }
                )
            _durable_flush(cube_handle)

            threshold_met = len(accepted) == target_dimension
            disposition = (
                "threshold_cube"
                if threshold_met
                else ("base_not_maximal" if base_factor_count != spec.n else "greedy_shortfall")
            )
            row_summary = {
                "schema_version": SCHEMA_VERSION,
                "row_index": row_index,
                "n": spec.n,
                "u": spec.u,
                "z": spec.z,
                "denominator_bits": spec.denominator.bit_length(),
                "ell": ell,
                "raisable_dimension": len(coordinates),
                "target_dimension": target_dimension,
                "target_vertices": target_vertices,
                "all_zero_factor_count": all_zero_factor_count,
                "base_mask_hex": hex(base_mask),
                "base_factor_count": base_factor_count,
                "coordinates_scanned": scanned,
                "coordinates_accepted": len(accepted),
                "coordinates_rejected": rejected,
                "final_cube_dimension": len(accepted),
                "final_cube_vertices": len(cube_masks),
                "threshold_met": int(threshold_met),
                "disposition": disposition,
            }
            row_writer.writerow(row_summary)
            _durable_flush(rows_handle)
            state["row_summaries"].append(row_summary)
            state["rows_completed"] = int(state["rows_completed"]) + 1
            if threshold_met:
                state["threshold_rows"] = int(state["threshold_rows"]) + 1
            _write_jsonl(events_handle, {"event": "row_complete", **row_summary})
            print(
                f"[row-complete] row={spec.n}:{spec.u} dimension={len(accepted)} "
                f"vertices={len(cube_masks)} disposition={disposition}",
                file=out,
                flush=True,
            )
            checkpoint()

        state["status"] = "complete"
        state["stage"] = "complete"
        state["current_row"] = None
        state["disposition"] = (
            "threshold_cube_all_rows" if int(state["threshold_rows"]) == len(rows) else "mixed_or_shortfall"
        )
        _write_jsonl(events_handle, {"event": "complete", "disposition": state["disposition"]})
        checkpoint()
        print(
            f"[complete] rows={state['rows_completed']} thresholds={state['threshold_rows']} "
            f"vertices={state['vertices_evaluated']}",
            file=out,
            flush=True,
        )
    except ProbeStopped as error:
        state["status"] = "partial"
        state["stage"] = "stopped"
        state["failure"] = str(error)
    except BaseException as error:  # preserve a durable failed manifest before re-raising
        state["status"] = "failed"
        state["stage"] = "failed"
        state["failure"] = f"{type(error).__name__}: {error}"
        pending_error = error
        if handles:
            _write_jsonl(handles[-1], {"event": "failure", "failure": state["failure"]})
    finally:
        try:
            for handle in handles:
                _durable_flush(handle)
            _write_atomic(paths.checkpoint, state)
            _write_atomic(paths.summary, _summary_text(state, paths))
        finally:
            for handle in handles:
                handle.close()
            for signum, previous in previous_handlers.items():
                signal.signal(signum, previous)
    if pending_error is not None:
        raise pending_error
    return state


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", default=DEFAULT_ROWS)
    parser.add_argument("--seed", type=int, default=14311)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=64)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--wall-seconds", type=float, default=60.0)
    parser.add_argument("--session-name", default="manual")
    parser.add_argument("--log-path", type=Path, required=True)
    return parser


def main() -> int:
    args = build_parser().parse_args()
    command = shlex.join(sys.argv)
    state = run_probe(
        rows=parse_rows(args.rows),
        seed=args.seed,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        heartbeat_seconds=args.heartbeat_seconds,
        wall_seconds=args.wall_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=command,
        out=sys.stdout,
    )
    return 0 if state["status"] == "complete" else 2


if __name__ == "__main__":
    raise SystemExit(main())
