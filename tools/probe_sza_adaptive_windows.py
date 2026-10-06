#!/usr/bin/env python3
"""Probe maximal proper windows and rank-three triangle defects after SZA-R6."""

from __future__ import annotations

import argparse
import csv
import json
import math
import os
import signal
import sys
import time
from collections import Counter
from collections.abc import Iterator, Sequence
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_sza_crt_amplitude import ReturnArc, minimum_gate

ADAPTIVE_FIELDS = (
    "input_ordinal",
    "n",
    "u",
    "z",
    "denominator",
    "bridge",
    "height",
    "top_rank",
    "cap_floor",
    "base_candidate_count",
    "selected_windows",
    "adaptive_candidate_count",
    "adaptive_survivor",
    "unique_adaptive_amplitudes",
    "modulus_above_cap_entrances",
)

TRIANGLE_FIELDS = (
    "input_ordinal",
    "n",
    "u",
    "z",
    "denominator",
    "bridge",
    "height",
    "cap_floor",
    "exponent_signature",
    "source_signature",
    "local_candidate_count",
    "zero_defect_count",
    "positive_defect_count",
    "negative_defect_count",
    "minimum_absolute_defect",
    "defect_gcd_histogram",
    "full_circuit_amplitudes",
    "full_circuit_integral",
)

TRIANGLE_CANDIDATE_FIELDS = (
    "input_ordinal",
    "n",
    "u",
    "central_arc",
    "central_amplitude",
    "backward_amplitude",
    "forward_amplitude",
    "omitted_arc",
    "closure_defect",
    "defect_sign",
    "defect_gcd_denominator",
)

ROW_FIELDS = (
    "n",
    "u",
    "z",
    "input_records",
    "base_survivors",
    "rank_three_bridges",
    "rank_three_candidates",
    "rank_three_zero_defects",
    "distinct_exponent_signatures",
    "distinct_source_signatures",
    "adaptive_input_bridges",
    "adaptive_survivors",
    "adaptive_unique_bridges",
    "adaptive_modulus_above_cap_entrances",
    "adaptive_rank_histogram",
    "adaptive_survivor_rank_histogram",
)


@dataclass(frozen=True)
class SelectedWindow:
    """One deterministic proper asymmetric window at an entrance."""

    entrance_index: int
    backward_radius: int
    forward_radius: int
    backward: ReturnArc
    forward: ReturnArc
    modulus: int


@dataclass(frozen=True)
class TriangleCandidate:
    """One locally valid rank-three amplitude and its omitted-edge defect."""

    central_index: int
    central: int
    backward: int
    forward: int
    omitted_index: int
    defect: int


def _json(value: object) -> str:
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def _counter_json(counter: Counter[object]) -> str:
    return _json(dict(sorted(counter.items(), key=lambda item: str(item[0]))))


def parse_arcs(value: str) -> tuple[ReturnArc, ...]:
    """Decode and validate the first-stage arc payload."""
    payload = json.loads(value)
    arcs = tuple(
        ReturnArc(
            index=int(item["index"]),
            start=int(item["start"]),
            stop=int(item["stop"]),
            phases=tuple(int(phase) for phase in item["phases"]),
            dyadic=int(item["A"]),
            ternary=int(item["B"]),
            source=int(item["q"]),
        )
        for item in payload
    )
    if not arcs or any(arc.source <= 0 for arc in arcs):
        raise ArithmeticError("input arc payload is empty or nonpositive")
    return arcs


def compose_block(arcs: Sequence[ReturnArc], start: int, length: int, *, index: int) -> ReturnArc:
    """Compose a nonempty cyclic block of contracted equations."""
    if not arcs or not 1 <= length <= len(arcs):
        raise ValueError("invalid cyclic block length")
    ordered = tuple(arcs[(start + offset) % len(arcs)] for offset in range(length))
    dyadic = 1
    ternary = 1
    source = 0
    phases: list[int] = []
    for arc in ordered:
        source = arc.ternary * source + dyadic * arc.source
        dyadic *= arc.dyadic
        ternary *= arc.ternary
        phases.extend(arc.phases)
    return ReturnArc(
        index=index,
        start=ordered[0].start,
        stop=ordered[-1].stop,
        phases=tuple(phases),
        dyadic=dyadic,
        ternary=ternary,
        source=source,
    )


def select_window(arcs: Sequence[ReturnArc], entrance_index: int) -> SelectedWindow:
    """Select the frozen maximal-modulus single proper window."""
    rank = len(arcs)
    if rank < 4:
        raise ValueError("adaptive proper window requires top rank at least four")
    choices: list[SelectedWindow] = []
    for backward_radius in range(1, rank - 1):
        for forward_radius in range(1, rank - backward_radius):
            if backward_radius + forward_radius >= rank:
                continue
            backward = compose_block(
                arcs,
                entrance_index - backward_radius,
                backward_radius,
                index=entrance_index - backward_radius,
            )
            forward = compose_block(
                arcs,
                entrance_index,
                forward_radius,
                index=entrance_index,
            )
            choices.append(
                SelectedWindow(
                    entrance_index,
                    backward_radius,
                    forward_radius,
                    backward,
                    forward,
                    backward.ternary * forward.dyadic,
                )
            )
    if not choices:
        raise ArithmeticError("no proper asymmetric window was generated")
    selected = max(
        choices,
        key=lambda window: (
            window.modulus,
            -abs(window.backward_radius - window.forward_radius),
            -(window.backward_radius + window.forward_radius),
            -window.backward_radius,
        ),
    )
    if selected.backward_radius + selected.forward_radius >= rank:
        raise ArithmeticError("selected adaptive window is not proper")
    return selected


def adaptive_gate(arcs: Sequence[ReturnArc], cap: int) -> tuple[dict[str, object], ...]:
    """Evaluate one selected proper block window at every possible minimum."""
    gates: list[dict[str, object]] = []
    for entrance_index in range(len(arcs)):
        window = select_window(arcs, entrance_index)
        gate = minimum_gate((window.forward, window.backward), 0, cap)
        gates.append(
            {
                "entrance_index": entrance_index,
                "entrance": arcs[entrance_index].start,
                "backward_radius": window.backward_radius,
                "forward_radius": window.forward_radius,
                "window_arc_count": window.backward_radius + window.forward_radius,
                "proper": True,
                "modulus": window.modulus,
                "modulus_above_cap": window.modulus > cap,
                "gate": gate,
            }
        )
    return tuple(gates)


def _integer_log(value: int, base: int) -> int:
    exponent = 0
    while value > 1 and value % base == 0:
        value //= base
        exponent += 1
    if value != 1:
        raise ArithmeticError("coefficient is not a pure prime power")
    return exponent


def _canonical_rotation(values: Sequence[tuple[int, ...]]) -> tuple[tuple[int, ...], ...]:
    rotations = tuple(
        tuple(values[(start + offset) % len(values)] for offset in range(len(values))) for start in range(len(values))
    )
    return min(rotations)


def triangle_signatures(
    arcs: Sequence[ReturnArc],
) -> tuple[tuple[tuple[int, ...], ...], tuple[tuple[int, ...], ...]]:
    """Return directed canonical exponent and full-source signatures."""
    if len(arcs) != 3:
        raise ValueError("triangle signatures require exactly three arcs")
    exponent = tuple((_integer_log(arc.dyadic, 2), _integer_log(arc.ternary, 3)) for arc in arcs)
    source = tuple((*shape, arc.source) for shape, arc in zip(exponent, arcs, strict=True))
    return _canonical_rotation(exponent), _canonical_rotation(source)


def triangle_candidates(
    arcs: Sequence[ReturnArc], minimum_gates: Sequence[dict[str, object]]
) -> tuple[TriangleCandidate, ...]:
    """Expand the compact local progressions and compute omitted-edge defects."""
    if len(arcs) != 3 or len(minimum_gates) != 3:
        raise ValueError("triangle candidates require three arcs and three gates")
    candidates: list[TriangleCandidate] = []
    for central_index, gate in enumerate(minimum_gates):
        a2 = dict(gate["a2"])
        count = int(a2["count"])
        if count == 0:
            continue
        first = int(a2["first"])
        step = int(a2["step"])
        incoming = arcs[(central_index - 1) % 3]
        outgoing = arcs[central_index]
        omitted_index = (central_index + 1) % 3
        omitted = arcs[omitted_index]
        for offset in range(count):
            central = first + offset * step
            backward_numerator = incoming.dyadic * central - incoming.source
            forward_numerator = outgoing.ternary * central + outgoing.source
            if backward_numerator % incoming.ternary or forward_numerator % outgoing.dyadic:
                raise ArithmeticError("triangle local candidate lost integrality")
            backward = backward_numerator // incoming.ternary
            forward = forward_numerator // outgoing.dyadic
            defect = omitted.dyadic * backward - omitted.ternary * forward - omitted.source
            candidates.append(
                TriangleCandidate(
                    central_index,
                    central,
                    backward,
                    forward,
                    omitted_index,
                    defect,
                )
            )
    return tuple(candidates)


def full_circuit_amplitudes(arcs: Sequence[ReturnArc], denominator: int) -> tuple[Fraction, ...]:
    """Solve every rotated full-circuit entrance equation exactly."""
    amplitudes: list[Fraction] = []
    for start in range(len(arcs)):
        block = compose_block(arcs, start, len(arcs), index=start)
        if block.dyadic - block.ternary != denominator:
            raise ArithmeticError("full circuit determinant disagrees with the row")
        amplitudes.append(Fraction(block.source, denominator))
    for index, arc in enumerate(arcs):
        if arc.dyadic * amplitudes[(index + 1) % len(arcs)] != (arc.ternary * amplitudes[index] + arc.source):
            raise ArithmeticError("full rational circuit fails an arc equation")
    return tuple(amplitudes)


def _write_json_atomic(path: Path, value: object) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(temporary, path)


def _write_summary(path: Path, metadata: dict[str, object]) -> None:
    status = "complete" if metadata["status"] == "complete" else "running / partial"
    path.write_text(
        "\n".join(
            [
                "# SZA Adaptive Proper-Window And Rank-Three Triangle Spike",
                "",
                f"Date: {metadata['date']}  ",
                f"Status: {status}",
                "",
                f"- input: `{metadata['input_path']}`",
                f"- input records scanned: `{metadata['input_records']}`",
                f"- base survivors: `{metadata['base_survivors']}`",
                f"- triangle bridges: `{metadata['triangle_bridges']}`",
                f"- adaptive bridges: `{metadata['adaptive_bridges']}`",
                f"- adaptive survivors: `{metadata['adaptive_survivors']}`",
                f"- triangle table: `{metadata['triangle_path']}`",
                f"- triangle candidates: `{metadata['triangle_candidate_path']}`",
                f"- adaptive table: `{metadata['adaptive_path']}`",
                f"- row table: `{metadata['row_path']}`",
                f"- events: `{metadata['events_path']}`",
                f"- checkpoint: `{metadata['checkpoint_path']}`",
                f"- log: `{metadata['log_path']}`",
                f"- command: `{metadata['command']}`",
                f"- detached session: `{metadata['session_name']}`",
                "",
                "This is a finite necessary-gate and classification probe.",
                "Triangle defect zero is a full-circuit diagnostic, not a",
                "proper-window theorem.",
            ]
        )
        + "\n",
        encoding="utf-8",
    )


def _checkpoint(metadata: dict[str, object], summary_path: Path, checkpoint_path: Path) -> None:
    metadata["updated_unix"] = time.time()
    _write_json_atomic(checkpoint_path, metadata)
    _write_summary(summary_path, metadata)


def _input_rows(path: Path) -> Iterator[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        yield from csv.DictReader(handle)


def run_probe(  # noqa: C901, PLR0913, PLR0915
    *,
    input_path: Path,
    output_prefix: Path,
    heartbeat_seconds: float,
    checkpoint_every: int,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO | None = None,
) -> dict[str, object]:
    """Run the streamed two-panel adaptive spike."""
    adaptive_path = output_prefix.with_name(output_prefix.name + "_adaptive.csv")
    triangle_path = output_prefix.with_name(output_prefix.name + "_triangles.csv")
    triangle_candidate_path = output_prefix.with_name(output_prefix.name + "_triangle_candidates.csv")
    row_path = output_prefix.with_name(output_prefix.name + "_rows.csv")
    events_path = output_prefix.with_name(output_prefix.name + "_events.jsonl")
    checkpoint_path = output_prefix.with_name(output_prefix.name + "_checkpoint.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    paths = (
        adaptive_path,
        triangle_path,
        triangle_candidate_path,
        row_path,
        events_path,
        checkpoint_path,
        summary_path,
    )
    for path in paths:
        if path.exists():
            raise FileExistsError(f"refusing to overwrite existing output: {path}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    metadata: dict[str, object] = {
        "date": time.strftime("%Y-%m-%d"),
        "status": "running",
        "input_path": str(input_path),
        "input_records": 0,
        "base_survivors": 0,
        "triangle_bridges": 0,
        "triangle_candidates": 0,
        "adaptive_bridges": 0,
        "adaptive_survivors": 0,
        "completed_rows": 0,
        "adaptive_path": str(adaptive_path),
        "triangle_path": str(triangle_path),
        "triangle_candidate_path": str(triangle_candidate_path),
        "row_path": str(row_path),
        "events_path": str(events_path),
        "checkpoint_path": str(checkpoint_path),
        "summary_path": str(summary_path),
        "log_path": str(log_path),
        "command": command,
        "session_name": session_name,
        "started_unix": time.time(),
        "current": None,
    }
    _checkpoint(metadata, summary_path, checkpoint_path)
    interrupted = False
    with (
        adaptive_path.open("w", newline="", encoding="utf-8") as adaptive_handle,
        triangle_path.open("w", newline="", encoding="utf-8") as triangle_handle,
        triangle_candidate_path.open("w", newline="", encoding="utf-8") as candidate_handle,
        row_path.open("w", newline="", encoding="utf-8") as row_handle,
        events_path.open("w", encoding="utf-8") as event_handle,
    ):
        adaptive_writer = csv.DictWriter(adaptive_handle, fieldnames=ADAPTIVE_FIELDS)
        triangle_writer = csv.DictWriter(triangle_handle, fieldnames=TRIANGLE_FIELDS)
        candidate_writer = csv.DictWriter(candidate_handle, fieldnames=TRIANGLE_CANDIDATE_FIELDS)
        row_writer = csv.DictWriter(row_handle, fieldnames=ROW_FIELDS)
        for writer in (adaptive_writer, triangle_writer, candidate_writer, row_writer):
            writer.writeheader()
        for handle in (adaptive_handle, triangle_handle, candidate_handle, row_handle):
            handle.flush()

        current_key: tuple[int, int] | None = None
        row_stats: dict[str, object] | None = None

        def finish_row() -> None:
            nonlocal row_stats
            if row_stats is None:
                return
            row_writer.writerow(
                {
                    **{key: row_stats[key] for key in ("n", "u", "z")},
                    "input_records": row_stats["input_records"],
                    "base_survivors": row_stats["base_survivors"],
                    "rank_three_bridges": row_stats["rank_three_bridges"],
                    "rank_three_candidates": row_stats["rank_three_candidates"],
                    "rank_three_zero_defects": row_stats["rank_three_zero_defects"],
                    "distinct_exponent_signatures": len(row_stats["exponent_signatures"]),
                    "distinct_source_signatures": len(row_stats["source_signatures"]),
                    "adaptive_input_bridges": row_stats["adaptive_input_bridges"],
                    "adaptive_survivors": row_stats["adaptive_survivors"],
                    "adaptive_unique_bridges": row_stats["adaptive_unique_bridges"],
                    "adaptive_modulus_above_cap_entrances": row_stats["modulus_above_cap"],
                    "adaptive_rank_histogram": _counter_json(row_stats["adaptive_ranks"]),
                    "adaptive_survivor_rank_histogram": _counter_json(row_stats["adaptive_survivor_ranks"]),
                }
            )
            row_handle.flush()
            metadata["completed_rows"] = int(metadata["completed_rows"]) + 1

        last_heartbeat = time.time()
        try:
            for record in _input_rows(input_path):
                metadata["input_records"] = int(metadata["input_records"]) + 1
                n = int(record["n"])
                u = int(record["u"])
                z = int(record["z"])
                key = (n, u)
                if key != current_key:
                    finish_row()
                    current_key = key
                    row_stats = {
                        "n": n,
                        "u": u,
                        "z": z,
                        "input_records": 0,
                        "base_survivors": 0,
                        "rank_three_bridges": 0,
                        "rank_three_candidates": 0,
                        "rank_three_zero_defects": 0,
                        "exponent_signatures": Counter(),
                        "source_signatures": Counter(),
                        "adaptive_input_bridges": 0,
                        "adaptive_survivors": 0,
                        "adaptive_unique_bridges": 0,
                        "modulus_above_cap": 0,
                        "adaptive_ranks": Counter(),
                        "adaptive_survivor_ranks": Counter(),
                    }
                    if out is not None:
                        print(f"[progress] row=({n},{u}) panels=start", file=out, flush=True)
                if row_stats is None:
                    raise ArithmeticError("row statistics were not initialized")
                row_stats["input_records"] = int(row_stats["input_records"]) + 1
                if not int(record["gate_survivor"]):
                    continue
                metadata["base_survivors"] = int(metadata["base_survivors"]) + 1
                row_stats["base_survivors"] = int(row_stats["base_survivors"]) + 1
                arcs = parse_arcs(record["arcs"])
                rank = len(arcs)
                if math.prod(arc.dyadic for arc in arcs) != 1 << n:
                    raise ArithmeticError("input arc dyadic product failed")
                if math.prod(arc.ternary for arc in arcs) != 3**u:
                    raise ArithmeticError("input arc ternary product failed")
                cap = int(record["cap_floor"])
                denominator = int(record["denominator"])
                ordinal = int(record["ordinal"])
                terminal_hit = bool(int(record["terminal_hit"]))
                if rank == 3:
                    metadata["triangle_bridges"] = int(metadata["triangle_bridges"]) + 1
                    row_stats["rank_three_bridges"] = int(row_stats["rank_three_bridges"]) + 1
                    gates = json.loads(record["minimum_gates"])
                    candidates = triangle_candidates(arcs, gates)
                    metadata["triangle_candidates"] = int(metadata["triangle_candidates"]) + len(candidates)
                    row_stats["rank_three_candidates"] = int(row_stats["rank_three_candidates"]) + len(candidates)
                    exponent_signature, source_signature = triangle_signatures(arcs)
                    row_stats["exponent_signatures"][exponent_signature] += 1
                    row_stats["source_signatures"][source_signature] += 1
                    defects = [candidate.defect for candidate in candidates]
                    zero_count = sum(defect == 0 for defect in defects)
                    row_stats["rank_three_zero_defects"] = int(row_stats["rank_three_zero_defects"]) + zero_count
                    full_amplitudes = full_circuit_amplitudes(arcs, denominator)
                    full_integral = all(value.denominator == 1 for value in full_amplitudes)
                    if full_integral != terminal_hit or bool(zero_count) != terminal_hit:
                        raise ArithmeticError("triangle full-circuit diagnostics disagree with terminal status")
                    gcd_histogram = Counter(math.gcd(abs(defect), denominator) for defect in defects)
                    triangle_writer.writerow(
                        {
                            "input_ordinal": ordinal,
                            "n": n,
                            "u": u,
                            "z": z,
                            "denominator": denominator,
                            "bridge": record["bridge"],
                            "height": record["height"],
                            "cap_floor": cap,
                            "exponent_signature": _json(exponent_signature),
                            "source_signature": _json(source_signature),
                            "local_candidate_count": len(candidates),
                            "zero_defect_count": zero_count,
                            "positive_defect_count": sum(defect > 0 for defect in defects),
                            "negative_defect_count": sum(defect < 0 for defect in defects),
                            "minimum_absolute_defect": min(map(abs, defects)),
                            "defect_gcd_histogram": _counter_json(gcd_histogram),
                            "full_circuit_amplitudes": _json(tuple(str(value) for value in full_amplitudes)),
                            "full_circuit_integral": int(full_integral),
                        }
                    )
                    for candidate in candidates:
                        candidate_writer.writerow(
                            {
                                "input_ordinal": ordinal,
                                "n": n,
                                "u": u,
                                "central_arc": candidate.central_index,
                                "central_amplitude": candidate.central,
                                "backward_amplitude": candidate.backward,
                                "forward_amplitude": candidate.forward,
                                "omitted_arc": candidate.omitted_index,
                                "closure_defect": candidate.defect,
                                "defect_sign": (candidate.defect > 0) - (candidate.defect < 0),
                                "defect_gcd_denominator": math.gcd(abs(candidate.defect), denominator),
                            }
                        )
                    if zero_count or len(candidates) >= 50:
                        event_handle.write(
                            _json(
                                {
                                    "event": "triangle_large_lift_or_zero",
                                    "n": n,
                                    "u": u,
                                    "ordinal": ordinal,
                                    "candidate_count": len(candidates),
                                    "zero_defects": zero_count,
                                    "exponent_signature": exponent_signature,
                                }
                            )
                            + "\n"
                        )
                elif rank >= 4:
                    metadata["adaptive_bridges"] = int(metadata["adaptive_bridges"]) + 1
                    row_stats["adaptive_input_bridges"] = int(row_stats["adaptive_input_bridges"]) + 1
                    row_stats["adaptive_ranks"][rank] += 1
                    windows = adaptive_gate(arcs, cap)
                    adaptive_count = sum(int(window["gate"]["a2"]["count"]) for window in windows)
                    survivor = adaptive_count > 0
                    unique = adaptive_count == 1
                    modulus_above = sum(bool(window["modulus_above_cap"]) for window in windows)
                    metadata["adaptive_survivors"] = int(metadata["adaptive_survivors"]) + int(survivor)
                    row_stats["adaptive_survivors"] = int(row_stats["adaptive_survivors"]) + int(survivor)
                    row_stats["adaptive_unique_bridges"] = int(row_stats["adaptive_unique_bridges"]) + int(unique)
                    row_stats["modulus_above_cap"] = int(row_stats["modulus_above_cap"]) + modulus_above
                    if survivor:
                        row_stats["adaptive_survivor_ranks"][rank] += 1
                    adaptive_writer.writerow(
                        {
                            "input_ordinal": ordinal,
                            "n": n,
                            "u": u,
                            "z": z,
                            "denominator": denominator,
                            "bridge": record["bridge"],
                            "height": record["height"],
                            "top_rank": rank,
                            "cap_floor": cap,
                            "base_candidate_count": record["crt_a2_candidate_count"],
                            "selected_windows": _json(windows),
                            "adaptive_candidate_count": adaptive_count,
                            "adaptive_survivor": int(survivor),
                            "unique_adaptive_amplitudes": int(unique),
                            "modulus_above_cap_entrances": modulus_above,
                        }
                    )
                    if survivor:
                        event_handle.write(
                            _json(
                                {
                                    "event": "adaptive_survivor",
                                    "n": n,
                                    "u": u,
                                    "ordinal": ordinal,
                                    "rank": rank,
                                    "adaptive_count": adaptive_count,
                                    "modulus_above_cap_entrances": modulus_above,
                                }
                            )
                            + "\n"
                        )
                else:
                    raise ArithmeticError("base survivor has top rank below three")

                if int(metadata["base_survivors"]) % checkpoint_every == 0:
                    for handle in (adaptive_handle, triangle_handle, candidate_handle, event_handle):
                        handle.flush()
                    metadata["current"] = {
                        "row": [n, u],
                        "input_records": metadata["input_records"],
                        "base_survivors": metadata["base_survivors"],
                    }
                    _checkpoint(metadata, summary_path, checkpoint_path)
                now = time.time()
                if now - last_heartbeat >= heartbeat_seconds:
                    for handle in (adaptive_handle, triangle_handle, candidate_handle):
                        handle.flush()
                    if out is not None:
                        print(
                            f"[heartbeat] row=({n},{u}) scanned={metadata['input_records']} "
                            f"base={metadata['base_survivors']} adaptive={metadata['adaptive_survivors']}",
                            file=out,
                            flush=True,
                        )
                    last_heartbeat = now
            finish_row()
        except KeyboardInterrupt:
            interrupted = True
            metadata["status"] = "partial_interrupted"
            for handle in (adaptive_handle, triangle_handle, candidate_handle, row_handle, event_handle):
                handle.flush()
            _checkpoint(metadata, summary_path, checkpoint_path)
            if out is not None:
                print("[partial] interrupted; durable checkpoint written", file=out, flush=True)
    if interrupted:
        return metadata
    metadata["status"] = "complete"
    metadata["current"] = None
    metadata["completed_unix"] = time.time()
    _checkpoint(metadata, summary_path, checkpoint_path)
    if out is not None:
        print(
            f"[complete] scanned={metadata['input_records']} base={metadata['base_survivors']} "
            f"triangles={metadata['triangle_bridges']} adaptive_survivors={metadata['adaptive_survivors']}",
            file=out,
            flush=True,
        )
    return metadata


def _install_signal_handlers() -> None:
    def interrupt(_signum: int, _frame: object) -> None:
        raise KeyboardInterrupt

    signal.signal(signal.SIGTERM, interrupt)
    signal.signal(signal.SIGHUP, interrupt)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output-prefix", required=True, type=Path)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument("--checkpoint-every", type=int, default=1000)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", required=True, type=Path)
    parser.add_argument("--command", required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.heartbeat_seconds <= 0 or args.checkpoint_every < 1:
        raise SystemExit("heartbeat seconds and checkpoint interval must be positive")
    _install_signal_handlers()
    run_probe(
        input_path=args.input,
        output_prefix=args.output_prefix,
        heartbeat_seconds=args.heartbeat_seconds,
        checkpoint_every=args.checkpoint_every,
        session_name=args.session_name,
        log_path=args.log_path,
        command=args.command,
        out=sys.stdout,
    )


if __name__ == "__main__":
    main()
