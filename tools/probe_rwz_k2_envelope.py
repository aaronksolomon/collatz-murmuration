#!/usr/bin/env python3
"""Certify the RWZ displayed-row two-generator multiscale relaxation."""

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

import gmpy2

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.verify_rwz_bounds import (
    ROW_N,
    ROW_U,
    ROW_Z,
    Interval,
    certify_filter_repair,
    certify_record_row,
    geometric_sum_interval,
    low_height_floor,
    row_expansion_interval,
)

HEIGHT_FIELDS = (
    "height",
    "raw_lower",
    "raw_upper",
    "low_floor",
    "new_best_edge3_count",
)

EDGE_FIELDS = (
    "edge_2",
    "edge_3",
    "divisor",
    "multiplier_max",
    "odd_multiplier_count",
    "largest_compatible_multiplier",
    "first_phase_count",
    "first_phase_min",
    "first_phase_max",
    "first_generator_min",
    "first_generator_max",
    "top_tuple_count",
    "status",
    "reason",
)

TOP_TUPLE_FIELDS = (
    "edge_2",
    "edge_3",
    "first_phase",
    "prefix_depth",
    "first_generator",
)

SURVIVOR_FIELDS = (
    "edge_2",
    "edge_3",
    "best_height",
    "low_floor",
    "first_phase_min",
    "first_phase_max",
    "first_generator_min",
    "first_generator_max",
    "second_generator_min",
    "child_root_power",
    "second_phase_generator_min",
    "second_phase_run_min",
    "second_phase_min",
    "last_phase",
    "phase_margin",
    "coordinate_margin",
    "odd_multiplier_count",
    "largest_compatible_multiplier",
)


@dataclass(frozen=True)
class OutputPaths:
    """Durable paths for one K2 envelope run."""

    heights: Path
    edges: Path
    top_tuples: Path
    survivors: Path
    events: Path
    checkpoint: Path
    summary: Path

    def all_paths(self) -> tuple[Path, ...]:
        return (
            self.heights,
            self.edges,
            self.top_tuples,
            self.survivors,
            self.events,
            self.checkpoint,
            self.summary,
        )


def output_paths(prefix: Path) -> OutputPaths:
    """Return the standard streamed outputs for ``prefix``."""
    return OutputPaths(
        heights=prefix.with_name(prefix.name + "-heights.csv"),
        edges=prefix.with_name(prefix.name + "-edges.csv"),
        top_tuples=prefix.with_name(prefix.name + "-top-tuples.csv"),
        survivors=prefix.with_name(prefix.name + "-survivors.csv"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def ceil_div(numerator: int, denominator: int) -> int:
    """Return the exact integer ceiling of a rational number."""
    return -(-numerator // denominator)


def largest_integer_strictly_below(interval: Interval) -> int:
    """Return an isolated largest integer below every value in ``interval``."""
    lower = int(gmpy2.ceil(interval.lower)) - 1
    upper = int(gmpy2.ceil(interval.upper)) - 1
    if lower != upper:
        raise ArithmeticError("precision does not isolate a strict integer ceiling")
    return lower


def multiplier_bound_interval(generator_count: int, precision: int) -> Interval:
    """Enclose ``k Lambda / (4 (Lambda - 1))``."""
    expansion = row_expansion_interval(precision)
    base = gmpy2.get_context().copy()
    base.precision = precision
    lower_context = base.copy()
    lower_context.round = gmpy2.RoundDown
    upper_context = base.copy()
    upper_context.round = gmpy2.RoundUp
    with gmpy2.context(lower_context):
        lower = generator_count * (1 + expansion.upper) / (4 * expansion.upper)
    with gmpy2.context(upper_context):
        upper = generator_count * (1 + expansion.lower) / (4 * expansion.lower)
    return Interval(lower, upper)


def asymptotic_low_upper(precision: int) -> int:
    """Return a certified integer upper bound for all CCA-R11.6 floors."""
    expansion = row_expansion_interval(precision)
    geometric = geometric_sum_interval(precision)
    base = gmpy2.get_context().copy()
    base.precision = precision
    lower_context = base.copy()
    lower_context.round = gmpy2.RoundDown
    upper_context = base.copy()
    upper_context.round = gmpy2.RoundUp
    with gmpy2.context(upper_context):
        raw_upper = 3 * expansion.upper * 2**71
    with gmpy2.context(lower_context):
        subtractor_lower = (1 + expansion.lower) * geometric.lower
    if subtractor_lower <= raw_upper:
        raise ArithmeticError("failed to certify the low-height asymptotic side")
    return int(gmpy2.ceil(raw_upper))


def second_generator_floor(low_floor: int, edge_3: int, height: int) -> int:
    """Invert the exact low-height ceiling for the least possible ``a_2``."""
    target = low_floor - edge_3
    if target <= 0:
        return 1
    combined_min = ((target - 1) * ROW_Z) // ROW_U + 1
    return max(1, combined_min - height)


def future_second_generator_upper(
    low_upper: int,
    edge_3: int,
    first_unscanned_height: int,
) -> int:
    """Bound every future multiscale floor using the limiting low count."""
    return second_generator_floor(low_upper, edge_3, first_unscanned_height)


def feasible_first_generators(edge_2: int) -> tuple[tuple[int, int, int], ...]:
    """Enumerate ``(t_1, a_1_min, a_1_max)`` under the exact top-row link."""
    feasible = []
    for first_phase in range(edge_2 + 1):
        prefix_depth = edge_2 - first_phase
        generator_min = prefix_depth + 1
        numerator = ROW_Z * first_phase - 1
        generator_max = numerator // ROW_U if numerator >= 0 else 0
        if generator_min <= generator_max:
            feasible.append((first_phase, generator_min, generator_max))
    return tuple(feasible)


def root_power_ceiling(state_upper: gmpy2.mpfr, multiplier: int, precision: int) -> int:
    """Return the least integer ``c`` certified by ``x_0 + 4m < 2**c``."""
    context = gmpy2.get_context().copy()
    context.precision = precision
    context.round = gmpy2.RoundUp
    with gmpy2.context(context):
        child_upper = state_upper + 4 * multiplier
        power = max(1, int(gmpy2.ceil(gmpy2.log2(child_upper))))
        while child_upper > gmpy2.mpfr(2) ** power:
            power += 1
        while power > 1 and child_upper <= gmpy2.mpfr(2) ** (power - 1):
            power -= 1
    return power


def second_phase_floor(
    *,
    second_generator: int,
    edge_3: int,
    child_root_power: int,
) -> tuple[int, int, int]:
    """Return generator, child-run, and combined exact phase floors."""
    generator_floor = (second_generator * ROW_U) // ROW_Z + 1
    # If x'_0 < 2**c is integral, then x'_0 <= 2**c - 1.  Combined
    # with XRS-R12 and the odd-run congruence this gives R <= L' + c,
    # one unit sharper than discarding integrality below the power.
    run_rhs = ROW_U + second_generator - edge_3 - child_root_power - 1
    run_floor = max(0, ceil_div(run_rhs * ROW_U, ROW_N))
    return generator_floor, run_floor, max(generator_floor, run_floor)


def _write_checkpoint(path: Path, state: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("w", encoding="utf-8") as handle:
        json.dump(state, handle, sort_keys=True, indent=2)
        handle.write("\n")
        handle.flush()
        os.fsync(handle.fileno())
    temporary.replace(path)


def _durable_flush(handle: TextIO) -> None:
    handle.flush()
    os.fsync(handle.fileno())


def _event(handle: TextIO, event: str, **payload: object) -> None:
    record = {"event": event, "time_unix": time.time(), **payload}
    handle.write(json.dumps(record, sort_keys=True) + "\n")
    _durable_flush(handle)


def _heartbeat(
    *,
    out: TextIO,
    last_output: float,
    heartbeat_seconds: float,
    message: str,
) -> float:
    now = time.monotonic()
    if now - last_output >= heartbeat_seconds:
        print(f"[heartbeat] {message}", file=out, flush=True)
        return now
    return last_output


def _open_csv(path: Path, fields: tuple[str, ...]) -> tuple[TextIO, csv.DictWriter]:
    handle = path.open("x", newline="", encoding="utf-8")
    writer = csv.DictWriter(handle, fieldnames=fields)
    writer.writeheader()
    _durable_flush(handle)
    return handle, writer


def _write_summary(path: Path, text: str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("w", encoding="utf-8") as handle:
        handle.write(text)
        _durable_flush(handle)
    temporary.replace(path)


def _summary_text(metadata: dict[str, object], paths: OutputPaths) -> str:
    child_power_min = metadata.get("child_root_power_min", "pending")
    child_power_max = metadata.get("child_root_power_max", "pending")
    return f"""# RWZ K2 Envelope 01 Operational Manifest

Status: {metadata["status"]}

## Exact Domain

- row: `(n,u,z)=({ROW_N},{ROW_U},{ROW_Z})`
- generator count: `k=2`
- schema: `{metadata.get("schema_version", "unknown")}`
- tool SHA-256: `{metadata.get("tool_sha256", "unknown")}`
- precision: `{metadata["precision"]}` MPFR bits with directed rounding
- scanned heights: `0..{metadata.get("last_height", metadata.get("active_height", "pending"))}`
- enumerated edge box: `2 <= edge_2 <= 41`, `0 <= edge_3 <= 24`

## Terminal Counters

- heights: `{metadata["height_count"]}`
- edge pairs: `{metadata["edge_pair_count"]}`
- feasible edge modes: `{metadata.get("feasible_edge_mode_count", 0)}`
- feasible first-phase cells: `{metadata.get("top_phase_cell_count", 0)}`
- feasible exact top-prefix tuples: `{metadata.get("top_tuple_count", 0)}`
- strict multiplier ceiling: `{metadata.get("multiplier_max", "pending")}`
- multiplier eliminations: `{metadata["multiplier_eliminations"]}`
- first-generator eliminations: `{metadata["first_generator_eliminations"]}`
- geometry eliminations: `{metadata["geometry_eliminations"]}`
- surviving relaxation cells: `{metadata["survivor_count"]}`
- all-survivor second-generator floor: `{metadata.get("all_survivor_second_generator_floor", "pending")}`
- all-survivor second-phase floor: `{metadata.get("all_survivor_second_phase_floor", "pending")}`

## Controls

- `low_3={metadata.get("low_3", "pending")}`
- `low_4={metadata.get("low_4", "pending")}`
- `low_8={metadata.get("low_8", "pending")}`
- received `h=4` second-generator floor: `{metadata.get("control_a2_h4", "pending")}`
- received coarse second-phase floor: `{metadata.get("control_t2_h4_coarse", "pending")}`
- child-root power ceiling range: `{child_power_min}..{child_power_max}`

## Artifacts

- heights: `{paths.heights}`
- edges: `{paths.edges}`
- exact top-prefix tuples: `{paths.top_tuples}`
- survivors: `{paths.survivors}`
- events: `{paths.events}`
- checkpoint: `{paths.checkpoint}`
- log: `{metadata["log_path"]}`

## Reproduction

- session: `{metadata["session_name"]}`
- command: `{metadata["command"]}`

## Scope Boundary

A survivor is a tuple satisfying only the preregistered necessary inequality
system at the aggregated edge-mode level. It is not a legal ideal, neutral
filter, full-zero word, or cycle. The top-prefix ledger is exact only for its
explicitly stated top-contact constraints.
An empty relaxation requires a separate analytic audit before theorem use.
"""


def run_probe(  # noqa: C901 - streaming orchestration keeps durable updates together
    *,
    output_prefix: Path,
    precision: int,
    heartbeat_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    """Run the exact K2 envelope round and return its terminal metadata."""
    paths = output_paths(output_prefix)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    claimed_paths = tuple(
        candidate for path in paths.all_paths() for candidate in (path, path.with_suffix(path.suffix + ".tmp"))
    )
    existing = [path for path in claimed_paths if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite existing output: {existing[0]}")

    metadata: dict[str, object] = {
        "status": "running",
        "schema_version": 1,
        "tool_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "precision": precision,
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
        "phase": "initializing",
        "height_count": 0,
        "edge_pair_count": 0,
        "feasible_edge_mode_count": 0,
        "top_phase_cell_count": 0,
        "top_tuple_count": 0,
        "multiplier_eliminations": 0,
        "first_generator_eliminations": 0,
        "geometry_eliminations": 0,
        "survivor_count": 0,
    }
    _write_checkpoint(paths.checkpoint, metadata)
    _write_summary(paths.summary, _summary_text(metadata, paths))

    heights_handle, heights_writer = _open_csv(paths.heights, HEIGHT_FIELDS)
    edges_handle, edges_writer = _open_csv(paths.edges, EDGE_FIELDS)
    top_tuples_handle, top_tuples_writer = _open_csv(paths.top_tuples, TOP_TUPLE_FIELDS)
    survivors_handle, survivors_writer = _open_csv(paths.survivors, SURVIVOR_FIELDS)
    events_handle = paths.events.open("x", encoding="utf-8")
    _durable_flush(events_handle)
    last_output = time.monotonic()
    stop_signal: int | None = None

    def request_stop(signum: int, _frame: object) -> None:
        nonlocal stop_signal
        stop_signal = signum

    previous_handlers = {signum: signal.getsignal(signum) for signum in (signal.SIGINT, signal.SIGTERM)}
    for signum in previous_handlers:
        signal.signal(signum, request_stop)

    try:
        _event(events_handle, "start", command=command, precision=precision)
        print("[start] RWZ K2 multiscale envelope", file=out, flush=True)

        low_limit = asymptotic_low_upper(precision)
        metadata["asymptotic_low_upper"] = low_limit
        best_by_edge3 = {edge_3: (1, 0, 0) for edge_3 in range(25)}
        height = 0
        while True:
            low_floor, raw = low_height_floor(height, precision)
            new_best_count = 0
            for edge_3 in range(25):
                candidate = second_generator_floor(low_floor, edge_3, height)
                if candidate > best_by_edge3[edge_3][0]:
                    best_by_edge3[edge_3] = (candidate, height, low_floor)
                    new_best_count += 1
                    _event(
                        events_handle,
                        "new_best",
                        edge_3=edge_3,
                        height=height,
                        low_floor=low_floor,
                        second_generator_min=candidate,
                    )
            heights_writer.writerow(
                {
                    "height": height,
                    "raw_lower": str(raw.lower),
                    "raw_upper": str(raw.upper),
                    "low_floor": low_floor,
                    "new_best_edge3_count": new_best_count,
                }
            )
            _durable_flush(heights_handle)
            metadata.update(
                {
                    "phase": "heights",
                    "active_height": height,
                    "height_count": height + 1,
                    "best_by_edge3": {
                        str(edge_3): {
                            "second_generator_min": values[0],
                            "height": values[1],
                            "low_floor": values[2],
                        }
                        for edge_3, values in best_by_edge3.items()
                    },
                }
            )
            _write_checkpoint(paths.checkpoint, metadata)
            _write_summary(paths.summary, _summary_text(metadata, paths))
            print(
                f"[height] h={height} low={low_floor} new_best={new_best_count}",
                file=out,
                flush=True,
            )
            last_output = time.monotonic()
            if stop_signal is not None:
                raise InterruptedError(f"received signal {stop_signal}")

            first_unscanned = height + 1
            future_can_improve = any(
                future_second_generator_upper(low_limit, edge_3, first_unscanned) > best_by_edge3[edge_3][0]
                for edge_3 in range(25)
            )
            if not future_can_improve:
                break
            height += 1
            if height > 10_000:
                raise ArithmeticError("certified height stop did not trigger")

        metadata["last_height"] = height
        controls = {control_height: low_height_floor(control_height, precision)[0] for control_height in (3, 4, 8)}
        expected_controls = {3: 176_343_262, 4: 3_370_832_656, 8: 6_183_983_786}
        if controls != expected_controls:
            raise ArithmeticError(f"low-height controls failed: {controls}")
        control_a2 = second_generator_floor(controls[4], 24, 4)
        control_t2 = ceil_div((ROW_U + control_a2 - 102) * ROW_U, ROW_N)
        if control_a2 != 1_971_810_682 or control_t2 != 88_014_609_702:
            raise ArithmeticError("received K2 controls failed")

        filter_certificate = certify_filter_repair(precision)
        if filter_certificate["binary_edge_two"] != 41 or filter_certificate["ternary_edge_two"] != 24:
            raise ArithmeticError("edge controls failed")

        multiplier_interval = multiplier_bound_interval(2, precision)
        multiplier_max = largest_integer_strictly_below(multiplier_interval)
        metadata["multiplier_max"] = multiplier_max
        state_upper = certify_record_row(precision)["state_upper"]
        if not isinstance(state_upper, gmpy2.mpfr):
            raise TypeError("record-row state endpoint must be MPFR")

        survivor_records: list[dict[str, int]] = []
        child_powers: list[int] = []
        for edge_2 in range(2, 42):
            for edge_3 in range(25):
                metadata["edge_pair_count"] = int(metadata["edge_pair_count"]) + 1
                divisor = 2 ** (edge_2 - 2) * 3**edge_3
                quotient_max = multiplier_max // divisor
                largest_odd = quotient_max if quotient_max % 2 else quotient_max - 1
                odd_count = (quotient_max + 1) // 2
                compatible_multiplier = divisor * largest_odd if largest_odd > 0 else 0
                first_generators = feasible_first_generators(edge_2)
                status = "candidate"
                reason = ""
                if odd_count == 0:
                    status = "eliminated"
                    reason = "multiplier"
                    metadata["multiplier_eliminations"] = int(metadata["multiplier_eliminations"]) + 1
                elif not first_generators:
                    status = "eliminated"
                    reason = "first_generator"
                    metadata["first_generator_eliminations"] = int(metadata["first_generator_eliminations"]) + 1

                first_phase_min = first_generators[0][0] if first_generators else ""
                first_phase_max = first_generators[-1][0] if first_generators else ""
                first_generator_min = min(item[1] for item in first_generators) if first_generators else ""
                first_generator_max = max(item[2] for item in first_generators) if first_generators else ""
                top_tuple_count = 0
                if status == "candidate":
                    metadata["feasible_edge_mode_count"] = int(metadata["feasible_edge_mode_count"]) + 1
                    metadata["top_phase_cell_count"] = int(metadata["top_phase_cell_count"]) + len(first_generators)
                    for first_phase, generator_min, generator_max in first_generators:
                        for first_generator in range(generator_min, generator_max + 1):
                            top_tuples_writer.writerow(
                                {
                                    "edge_2": edge_2,
                                    "edge_3": edge_3,
                                    "first_phase": first_phase,
                                    "prefix_depth": edge_2 - first_phase,
                                    "first_generator": first_generator,
                                }
                            )
                            top_tuple_count += 1
                    metadata["top_tuple_count"] = int(metadata["top_tuple_count"]) + top_tuple_count
                    _durable_flush(top_tuples_handle)

                if status == "candidate":
                    second_generator, best_height, best_low = best_by_edge3[edge_3]
                    second_generator = max(second_generator, int(first_generator_min) + 1)
                    child_power = root_power_ceiling(state_upper, compatible_multiplier, precision)
                    child_powers.append(child_power)
                    generator_phase, run_phase, second_phase = second_phase_floor(
                        second_generator=second_generator,
                        edge_3=edge_3,
                        child_root_power=child_power,
                    )
                    second_phase = max(second_phase, int(first_phase_min) + 1)
                    last_phase = ROW_U - 1 - edge_3
                    phase_margin = last_phase - second_phase
                    coordinate_margin = ROW_Z - 1 - second_generator
                    if phase_margin < 0 or coordinate_margin < 0:
                        status = "eliminated"
                        reason = "geometry"
                        metadata["geometry_eliminations"] = int(metadata["geometry_eliminations"]) + 1
                        _event(
                            events_handle,
                            "rejection",
                            edge_2=edge_2,
                            edge_3=edge_3,
                            reason=reason,
                            phase_margin=phase_margin,
                            coordinate_margin=coordinate_margin,
                        )
                    else:
                        record = {
                            "edge_2": edge_2,
                            "edge_3": edge_3,
                            "best_height": best_height,
                            "low_floor": best_low,
                            "first_phase_min": int(first_phase_min),
                            "first_phase_max": int(first_phase_max),
                            "first_generator_min": int(first_generator_min),
                            "first_generator_max": int(first_generator_max),
                            "second_generator_min": second_generator,
                            "child_root_power": child_power,
                            "second_phase_generator_min": generator_phase,
                            "second_phase_run_min": run_phase,
                            "second_phase_min": second_phase,
                            "last_phase": last_phase,
                            "phase_margin": phase_margin,
                            "coordinate_margin": coordinate_margin,
                            "odd_multiplier_count": odd_count,
                            "largest_compatible_multiplier": compatible_multiplier,
                        }
                        survivor_records.append(record)
                        survivors_writer.writerow(record)
                        _durable_flush(survivors_handle)

                edges_writer.writerow(
                    {
                        "edge_2": edge_2,
                        "edge_3": edge_3,
                        "divisor": divisor,
                        "multiplier_max": multiplier_max,
                        "odd_multiplier_count": odd_count,
                        "largest_compatible_multiplier": compatible_multiplier,
                        "first_phase_count": len(first_generators),
                        "first_phase_min": first_phase_min,
                        "first_phase_max": first_phase_max,
                        "first_generator_min": first_generator_min,
                        "first_generator_max": first_generator_max,
                        "top_tuple_count": top_tuple_count,
                        "status": status,
                        "reason": reason,
                    }
                )
                _durable_flush(edges_handle)

                metadata.update(
                    {
                        "phase": "edges",
                        "active_edge_2": edge_2,
                        "active_edge_3": edge_3,
                        "survivor_count": len(survivor_records),
                        "current_all_survivor_second_generator_floor": (
                            min(record["second_generator_min"] for record in survivor_records)
                            if survivor_records
                            else None
                        ),
                        "current_all_survivor_second_phase_floor": (
                            min(record["second_phase_min"] for record in survivor_records) if survivor_records else None
                        ),
                    }
                )
                _write_checkpoint(paths.checkpoint, metadata)
                _write_summary(paths.summary, _summary_text(metadata, paths))
                last_output = _heartbeat(
                    out=out,
                    last_output=last_output,
                    heartbeat_seconds=heartbeat_seconds,
                    message=(f"edges={metadata['edge_pair_count']}/1000 survivors={len(survivor_records)}"),
                )
                if stop_signal is not None:
                    raise InterruptedError(f"received signal {stop_signal}")

        if survivor_records:
            all_a2 = min(record["second_generator_min"] for record in survivor_records)
            all_t2 = min(record["second_phase_min"] for record in survivor_records)
            lexicographic = min(survivor_records, key=lambda record: (record["edge_2"], record["edge_3"]))
            tight_phase = min(survivor_records, key=lambda record: record["phase_margin"])
            _event(events_handle, "lexicographic_survivor", **lexicographic)
            _event(events_handle, "tight_phase_survivor", **tight_phase)
        else:
            all_a2 = None
            all_t2 = None

        metadata.update(
            {
                "status": "complete",
                "phase": "complete",
                "survivor_count": len(survivor_records),
                "all_survivor_second_generator_floor": all_a2,
                "all_survivor_second_phase_floor": all_t2,
                "low_3": controls[3],
                "low_4": controls[4],
                "low_8": controls[8],
                "control_a2_h4": control_a2,
                "control_t2_h4_coarse": control_t2,
                "child_root_power_min": min(child_powers) if child_powers else None,
                "child_root_power_max": max(child_powers) if child_powers else None,
            }
        )
        _write_checkpoint(paths.checkpoint, metadata)
        _event(events_handle, "complete", **metadata)
        _write_summary(paths.summary, _summary_text(metadata, paths))
        print(
            f"[complete] edges={metadata['edge_pair_count']} "
            f"survivors={metadata['survivor_count']} "
            f"a2_floor={all_a2} t2_floor={all_t2}",
            file=out,
            flush=True,
        )
        return metadata
    except Exception as error:
        status = "stopped" if isinstance(error, InterruptedError) else "failed"
        metadata.update({"status": status, "error": repr(error)})
        _write_checkpoint(paths.checkpoint, metadata)
        _event(events_handle, status, error=repr(error), phase=metadata.get("phase"))
        _write_summary(paths.summary, _summary_text(metadata, paths))
        print(f"[failed] {error!r}", file=out, flush=True)
        raise
    finally:
        for signum, previous_handler in previous_handlers.items():
            signal.signal(signum, previous_handler)
        heights_handle.close()
        edges_handle.close()
        top_tuples_handle.close()
        survivors_handle.close()
        events_handle.close()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-prefix", required=True, type=Path)
    parser.add_argument("--precision", type=int, default=384)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", required=True, type=Path)
    parser.add_argument("--command", required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    run_probe(
        output_prefix=args.output_prefix,
        precision=args.precision,
        heartbeat_seconds=args.heartbeat_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=args.command,
    )


if __name__ == "__main__":
    main()
