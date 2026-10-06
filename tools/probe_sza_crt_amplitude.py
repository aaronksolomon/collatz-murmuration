#!/usr/bin/env python3
"""Probe the exact SZA-R6 source-side CRT and amplitude gate."""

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
from collections.abc import Sequence
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_aps_unit_seam_two_phase_join import _nint
from tools.probe_aps_valuation_geometry import iter_legal_bridges
from tools.probe_ctf_digit_excursions import interval_phases, top_entrances
from tools.probe_ctf_global_scale_wall import response_numerators
from tools.probe_oac_variational_bottom_shapes import (
    legal_gap_word,
    lower_mechanical_increments,
    row_denominator,
)
from tools.probe_sza_residual_tower import apply_transfer, parse_row

BRIDGE_FIELDS = (
    "ordinal",
    "n",
    "u",
    "z",
    "denominator",
    "bridge",
    "height",
    "top_rank",
    "arcs",
    "cap_floor",
    "gate_branch",
    "possible_minimum_count",
    "crt_a1_candidate_count",
    "crt_a2_candidate_count",
    "minimum_gates",
    "gate_survivor",
    "rejection_reason",
    "maximum_modulus",
    "maximum_modulus_to_cap",
    "low_rank_amplitudes",
    "low_rank_integral_cap_pass",
    "terminal_residual",
    "terminal_hit",
)

ROW_FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "legal_bridges",
    "positive_height_bridges",
    "gate_survivors",
    "proper_rank_bridges",
    "proper_rank_survivors",
    "low_rank_bridges",
    "low_rank_integral_cap_passes",
    "terminal_hits",
    "top_rank_histogram",
    "rejection_histogram",
    "crt_a1_count_histogram",
    "crt_a2_count_histogram",
)

CAP_FIELDS = (
    "n",
    "u",
    "z",
    "height",
    "cap_floor",
    "lower_numerator",
    "lower_denominator",
    "upper_numerator",
    "upper_denominator",
    "bisection_steps",
)


@dataclass(frozen=True)
class ReturnArc:
    """One exact peeled-source first-return arc."""

    index: int
    start: int
    stop: int
    phases: tuple[int, ...]
    dyadic: int
    ternary: int
    source: int


@dataclass(frozen=True)
class Progression:
    """A finite arithmetic progression, represented without expansion."""

    first: int | None
    last: int | None
    step: int
    count: int


@dataclass(frozen=True)
class CapCertificate:
    """Certified rational enclosure of one algebraic amplitude cap."""

    floor: int
    lower: Fraction
    upper: Fraction
    steps: int


def _ceil_div(numerator: int, denominator: int) -> int:
    if denominator <= 0:
        raise ValueError("denominator must be positive")
    return -(-numerator // denominator)


def generalized_crt(
    first_residue: int,
    first_modulus: int,
    second_residue: int,
    second_modulus: int,
) -> tuple[int, int] | None:
    """Combine two possibly noncoprime congruences."""
    if first_modulus < 1 or second_modulus < 1:
        raise ValueError("CRT moduli must be positive")
    first_residue %= first_modulus
    second_residue %= second_modulus
    common = math.gcd(first_modulus, second_modulus)
    difference = second_residue - first_residue
    if difference % common:
        return None
    reduced_second = second_modulus // common
    if reduced_second == 1:
        multiplier = 0
    else:
        multiplier = ((difference // common) * pow(first_modulus // common, -1, reduced_second)) % reduced_second
    modulus = first_modulus * reduced_second
    return (first_residue + first_modulus * multiplier) % modulus, modulus


def progression_in_interval(
    residue: int,
    modulus: int,
    lower: int,
    upper: int,
) -> Progression:
    """Return the complete residue-class intersection with an integer interval."""
    if modulus < 1:
        raise ValueError("modulus must be positive")
    if lower > upper:
        return Progression(None, None, modulus, 0)
    residue %= modulus
    first = residue + _ceil_div(lower - residue, modulus) * modulus
    if first > upper:
        return Progression(None, None, modulus, 0)
    count = 1 + (upper - first) // modulus
    return Progression(first, first + (count - 1) * modulus, modulus, count)


def certified_cap_floor(n: int, u: int, height: int) -> CapCertificate:
    """Certify ``floor(Y_n,u,H)`` using rational isolation of ``2^(1/u)``."""
    if min(n, u, height) < 1 or n <= u or (1 << n) <= 3**u:
        raise ValueError("cap certification requires a positive row and height")
    lower = Fraction(1)
    upper = Fraction(2)
    numerator = 1 << (height - 1)
    for steps in range(1, 2049):
        midpoint = (lower + upper) / 2
        if midpoint**u < 2:
            lower = midpoint
        else:
            upper = midpoint
        if lower**n <= 3:
            continue
        lower_denominator = (lower - 1) * (lower**n - 3)
        upper_denominator = (upper - 1) * (upper**n - 3)
        cap_lower = Fraction(numerator, 1) / upper_denominator
        cap_upper = Fraction(numerator, 1) / lower_denominator
        if cap_lower.numerator // cap_lower.denominator == cap_upper.numerator // cap_upper.denominator:
            return CapCertificate(
                floor=cap_lower.numerator // cap_lower.denominator,
                lower=cap_lower,
                upper=cap_upper,
                steps=steps,
            )
    raise ArithmeticError("failed to isolate the amplitude-cap floor")


def peeled_source(bridge: Sequence[int], increments: Sequence[int]) -> tuple[int, ...]:
    """Return the exact source ``(2^(H-L)-A e_top)/2``."""
    legal_gap_word(tuple(bridge), tuple(increments))
    levels = tuple(bridge[:-1])
    height = max(levels)
    if height <= 0:
        raise ValueError("top peel requires positive height")
    top = tuple(int(level == height) for level in levels)
    native = tuple(1 << (height - level) for level in levels)
    top_image = apply_transfer(top, increments)
    twice = tuple(value - top_image[phase] for phase, value in enumerate(native))
    if any(value % 2 for value in twice):
        raise ArithmeticError("peeled source is not integral")
    return tuple(value // 2 for value in twice)


def contract_return_arcs(bridge: Sequence[int], increments: Sequence[int]) -> tuple[ReturnArc, ...]:
    """Contract the canonical peeled source between consecutive top entrances."""
    entrances = top_entrances(bridge)
    if not entrances:
        raise ValueError("positive bridge has no top entrance")
    source = peeled_source(bridge, increments)
    arcs: list[ReturnArc] = []
    for index, start in enumerate(entrances):
        stop = entrances[(index + 1) % len(entrances)]
        phases = interval_phases(start=start, stop=stop, period=len(increments))
        dyadic = 1
        ternary = 1
        residual = 0
        for phase in phases:
            residual = 3 * residual + dyadic * source[phase]
            dyadic *= 1 << (increments[phase] + 1)
            ternary *= 3
        if residual <= 0:
            raise ArithmeticError("first-return contraction lost source positivity")
        arcs.append(ReturnArc(index, start, stop, phases, dyadic, ternary, residual))
    if math.prod(arc.dyadic for arc in arcs) != 1 << (sum(increments) + len(increments)):
        raise ArithmeticError("contracted dyadic product does not recover the row")
    if math.prod(arc.ternary for arc in arcs) != 3 ** len(increments):
        raise ArithmeticError("contracted ternary product does not recover the row")
    return tuple(arcs)


def _progression_payload(progression: Progression) -> dict[str, int | None]:
    return {
        "first": progression.first,
        "last": progression.last,
        "step": progression.step,
        "count": progression.count,
    }


def minimum_gate(  # noqa: C901
    arcs: Sequence[ReturnArc], index: int, cap: int
) -> dict[str, object]:
    """Evaluate CRT-A1 and CRT-A2 at one possible minimum entrance."""
    incoming = arcs[(index - 1) % len(arcs)]
    outgoing = arcs[index]
    if incoming.dyadic <= incoming.ternary:
        return {
            "entrance": arcs[index].start,
            "status": "incoming_not_supercritical",
            "a1": _progression_payload(Progression(None, None, 1, 0)),
            "a2": _progression_payload(Progression(None, None, 1, 0)),
            "modulus": 0,
        }

    lower = max(1, _ceil_div(incoming.source, incoming.dyadic - incoming.ternary))
    incoming_residue = pow(incoming.dyadic, -1, incoming.ternary) * incoming.source
    outgoing_residue = -pow(outgoing.ternary, -1, outgoing.dyadic) * outgoing.source
    a1_crt = generalized_crt(
        incoming_residue,
        incoming.ternary,
        outgoing_residue,
        outgoing.dyadic,
    )
    if a1_crt is None:
        raise ArithmeticError("coprime adjacent CRT unexpectedly incompatible")
    a1_with_odd = generalized_crt(*a1_crt, 1, 2)
    if a1_with_odd is None:
        a1 = Progression(None, None, math.lcm(a1_crt[1], 2), 0)
    else:
        a1 = progression_in_interval(*a1_with_odd, lower, cap)

    incoming_odd_rhs = incoming.source + incoming.ternary
    if incoming_odd_rhs % 2:
        a2_crt = None
    else:
        incoming_odd_residue = (
            pow(incoming.dyadic // 2, -1, incoming.ternary) * (incoming_odd_rhs // 2)
        ) % incoming.ternary
        outgoing_odd_residue = (
            pow(outgoing.ternary, -1, 2 * outgoing.dyadic) * (outgoing.dyadic - outgoing.source)
        ) % (2 * outgoing.dyadic)
        a2_crt = generalized_crt(
            incoming_odd_residue,
            incoming.ternary,
            outgoing_odd_residue,
            2 * outgoing.dyadic,
        )

    upper = cap
    upper = min(
        upper,
        (incoming.ternary * cap + incoming.source) // incoming.dyadic,
        (outgoing.dyadic * cap - outgoing.source) // outgoing.ternary,
    )
    if outgoing.dyadic > outgoing.ternary:
        upper = min(
            upper,
            outgoing.source // (outgoing.dyadic - outgoing.ternary),
        )
    if a2_crt is None:
        a2 = Progression(None, None, 1, 0)
    else:
        a2_with_odd = generalized_crt(*a2_crt, 1, 2)
        if a2_with_odd is None:
            a2 = Progression(None, None, math.lcm(a2_crt[1], 2), 0)
        else:
            a2 = progression_in_interval(*a2_with_odd, lower, upper)

    for candidate in (a2.first, a2.last):
        if candidate is None:
            continue
        left_numerator = incoming.dyadic * candidate - incoming.source
        right_numerator = outgoing.ternary * candidate + outgoing.source
        if left_numerator % incoming.ternary or right_numerator % outgoing.dyadic:
            raise ArithmeticError("adjacent candidate lost integrality")
        left = left_numerator // incoming.ternary
        right = right_numerator // outgoing.dyadic
        if not (left % 2 == right % 2 == candidate % 2 == 1 and candidate <= left <= cap and candidate <= right <= cap):
            raise ArithmeticError("adjacent candidate failed its compact gate")

    return {
        "entrance": arcs[index].start,
        "status": "survivor" if a2.count else ("a1_empty" if not a1.count else "a2_empty"),
        "lower": lower,
        "upper": upper,
        "incoming_arc": incoming.index,
        "outgoing_arc": outgoing.index,
        "a1": _progression_payload(a1),
        "a2": _progression_payload(a2),
        "modulus": outgoing.dyadic * incoming.ternary,
    }


def _compose_arcs(arcs: Sequence[ReturnArc]) -> tuple[int, int, int]:
    dyadic = 1
    ternary = 1
    source = 0
    for arc in arcs:
        source = arc.ternary * source + dyadic * arc.source
        dyadic *= arc.dyadic
        ternary *= arc.ternary
    return dyadic, ternary, source


def low_rank_gate(arcs: Sequence[ReturnArc], denominator: int, cap: int) -> tuple[tuple[str, ...], bool]:
    """Solve the exact one- or two-edge contracted circuit."""
    if len(arcs) not in {1, 2}:
        raise ValueError("low-rank gate requires one or two arcs")
    amplitudes: list[Fraction] = []
    for start in range(len(arcs)):
        ordered = tuple(arcs[(start + offset) % len(arcs)] for offset in range(len(arcs)))
        dyadic, ternary, source = _compose_arcs(ordered)
        if dyadic - ternary != denominator:
            raise ArithmeticError("full contracted determinant mismatch")
        amplitudes.append(Fraction(source, denominator))
    for index, arc in enumerate(arcs):
        left = arc.dyadic * amplitudes[(index + 1) % len(arcs)]
        right = arc.ternary * amplitudes[index] + arc.source
        if left != right:
            raise ArithmeticError("low-rank amplitudes fail an edge equation")
    passed = all(
        value.denominator == 1 and 1 <= value.numerator <= cap and value.numerator % 2 == 1 for value in amplitudes
    )
    return tuple(str(value) for value in amplitudes), passed


def terminal_residual(bridge: Sequence[int], increments: Sequence[int], denominator: int) -> tuple[int, ...]:
    """Compute the terminal APS residual after all source-side gate work."""
    levels = tuple(bridge[:-1])
    height = max(levels)
    source = tuple(1 << (height - level) for level in levels)
    numerators = response_numerators(increments, source)
    shadow = tuple(_nint(value, denominator) for value in numerators)
    return tuple(value - source[phase] for phase, value in enumerate(apply_transfer(shadow, increments)))


def _json(value: object) -> str:
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def _counter_json(counter: Counter[object]) -> str:
    return _json(dict(sorted(counter.items(), key=lambda item: str(item[0]))))


def _write_json_atomic(path: Path, value: object) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(temporary, path)


def _write_summary(path: Path, metadata: dict[str, object]) -> None:
    status = "complete" if metadata["status"] == "complete" else "running / partial"
    path.write_text(
        "\n".join(
            [
                "# SZA First-Return CRT/Amplitude Gate",
                "",
                f"Date: {metadata['date']}  ",
                f"Status: {status}",
                "",
                f"- rows: `{metadata['rows']}`",
                f"- completed rows: `{metadata['completed_rows']}`",
                f"- legal bridges visited: `{metadata['legal_bridges']}`",
                f"- positive bridges streamed: `{metadata['positive_bridges']}`",
                f"- gate survivors: `{metadata['gate_survivors']}`",
                f"- terminal hits (calibration only): `{metadata['terminal_hits']}`",
                f"- bridge records: `{metadata['bridge_path']}`",
                f"- row records: `{metadata['row_path']}`",
                f"- cap certificates: `{metadata['cap_path']}`",
                f"- events: `{metadata['events_path']}`",
                f"- checkpoint: `{metadata['checkpoint_path']}`",
                f"- log: `{metadata['log_path']}`",
                f"- command: `{metadata['command']}`",
                f"- detached session: `{metadata['session_name']}`",
                "",
                "This is a finite necessary-gate probe. A gate survivor is not",
                "an integral repayment or a terminal hit.",
            ]
        )
        + "\n",
        encoding="utf-8",
    )


def _checkpoint(metadata: dict[str, object], summary_path: Path, checkpoint_path: Path) -> None:
    metadata["updated_unix"] = time.time()
    _write_json_atomic(checkpoint_path, metadata)
    _write_summary(summary_path, metadata)


def run_probe(  # noqa: C901, PLR0913, PLR0915
    *,
    rows: Sequence[tuple[int, int]],
    output_prefix: Path,
    heartbeat_seconds: float,
    checkpoint_every: int,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO | None = None,
) -> dict[str, object]:
    """Run the streamed exhaustive CRT/amplitude census."""
    bridge_path = output_prefix.with_name(output_prefix.name + "_bridges.csv")
    row_path = output_prefix.with_name(output_prefix.name + "_rows.csv")
    cap_path = output_prefix.with_name(output_prefix.name + "_caps.csv")
    events_path = output_prefix.with_name(output_prefix.name + "_events.jsonl")
    checkpoint_path = output_prefix.with_name(output_prefix.name + "_checkpoint.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    paths = (bridge_path, row_path, cap_path, events_path, checkpoint_path, summary_path)
    for path in paths:
        if path.exists():
            raise FileExistsError(f"refusing to overwrite existing output: {path}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    metadata: dict[str, object] = {
        "date": time.strftime("%Y-%m-%d"),
        "status": "running",
        "rows": [list(row) for row in rows],
        "completed_rows": 0,
        "legal_bridges": 0,
        "positive_bridges": 0,
        "gate_survivors": 0,
        "terminal_hits": 0,
        "bridge_path": str(bridge_path),
        "row_path": str(row_path),
        "cap_path": str(cap_path),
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
        bridge_path.open("w", newline="", encoding="utf-8") as bridge_handle,
        row_path.open("w", newline="", encoding="utf-8") as row_handle,
        cap_path.open("w", newline="", encoding="utf-8") as cap_handle,
        events_path.open("w", encoding="utf-8") as event_handle,
    ):
        bridge_writer = csv.DictWriter(bridge_handle, fieldnames=BRIDGE_FIELDS)
        row_writer = csv.DictWriter(row_handle, fieldnames=ROW_FIELDS)
        cap_writer = csv.DictWriter(cap_handle, fieldnames=CAP_FIELDS)
        bridge_writer.writeheader()
        row_writer.writeheader()
        cap_writer.writeheader()
        for handle in (bridge_handle, row_handle, cap_handle):
            handle.flush()
        try:
            for n, u in rows:
                z = n - u
                denominator = row_denominator(u, z)
                increments = lower_mechanical_increments(u, z)
                if out is not None:
                    print(f"[progress] row=({n},{u}) D={denominator} gate=start", file=out, flush=True)
                started = last_heartbeat = time.time()
                legal_count = positive_count = survivor_count = terminal_count = 0
                proper_count = proper_survivors = low_count = low_passes = 0
                top_ranks: Counter[int] = Counter()
                rejections: Counter[str] = Counter()
                a1_histogram: Counter[int] = Counter()
                a2_histogram: Counter[int] = Counter()
                cap_cache: dict[int, CapCertificate] = {}
                for legal_count, bridge in enumerate(iter_legal_bridges(u, z), start=1):
                    metadata["legal_bridges"] = int(metadata["legal_bridges"]) + 1
                    height = max(bridge)
                    if height == 0:
                        continue
                    positive_count += 1
                    metadata["positive_bridges"] = int(metadata["positive_bridges"]) + 1
                    if height not in cap_cache:
                        certificate = certified_cap_floor(n, u, height)
                        cap_cache[height] = certificate
                        cap_writer.writerow(
                            {
                                "n": n,
                                "u": u,
                                "z": z,
                                "height": height,
                                "cap_floor": certificate.floor,
                                "lower_numerator": certificate.lower.numerator,
                                "lower_denominator": certificate.lower.denominator,
                                "upper_numerator": certificate.upper.numerator,
                                "upper_denominator": certificate.upper.denominator,
                                "bisection_steps": certificate.steps,
                            }
                        )
                        cap_handle.flush()
                    cap = cap_cache[height].floor
                    arcs = contract_return_arcs(bridge, increments)
                    top_rank = len(arcs)
                    top_ranks[top_rank] += 1
                    arc_payload = [
                        {
                            "index": arc.index,
                            "start": arc.start,
                            "stop": arc.stop,
                            "phases": arc.phases,
                            "A": arc.dyadic,
                            "B": arc.ternary,
                            "q": arc.source,
                        }
                        for arc in arcs
                    ]
                    gates: list[dict[str, object]] = []
                    low_amplitudes: tuple[str, ...] = ()
                    low_pass: bool | None = None
                    if top_rank >= 3:
                        proper_count += 1
                        gates = [minimum_gate(arcs, index, cap) for index in range(top_rank)]
                        a1_count = sum(int(dict(gate["a1"])["count"]) for gate in gates)
                        a2_count = sum(int(dict(gate["a2"])["count"]) for gate in gates)
                        possible_minima = sum(gate["status"] != "incoming_not_supercritical" for gate in gates)
                        gate_survivor = a2_count > 0
                        proper_survivors += int(gate_survivor)
                        if gate_survivor:
                            rejection = "survivor"
                        elif possible_minima == 0:
                            rejection = "no_supercritical_incoming"
                        elif a1_count == 0:
                            rejection = "crt_a1_empty"
                        else:
                            rejection = "adjacent_amplitude_empty"
                    else:
                        low_count += 1
                        low_amplitudes, low_pass = low_rank_gate(arcs, denominator, cap)
                        low_passes += int(low_pass)
                        possible_minima = 0
                        a1_count = 0
                        a2_count = 0
                        gate_survivor = low_pass
                        rejection = "low_rank_exact_pass" if low_pass else "low_rank_exact_fail"
                    a1_histogram[a1_count] += 1
                    a2_histogram[a2_count] += 1
                    rejections[rejection] += 1
                    survivor_count += int(gate_survivor)
                    metadata["gate_survivors"] = int(metadata["gate_survivors"]) + int(gate_survivor)

                    residual = terminal_residual(bridge, increments, denominator)
                    terminal_hit = not any(residual)
                    terminal_count += int(terminal_hit)
                    metadata["terminal_hits"] = int(metadata["terminal_hits"]) + int(terminal_hit)
                    if terminal_hit and not gate_survivor:
                        raise ArithmeticError("terminal hit failed the necessary CRT/amplitude gate")

                    maximum_modulus = max((int(gate["modulus"]) for gate in gates), default=0)
                    bridge_writer.writerow(
                        {
                            "ordinal": legal_count,
                            "n": n,
                            "u": u,
                            "z": z,
                            "denominator": denominator,
                            "bridge": _json(bridge),
                            "height": height,
                            "top_rank": top_rank,
                            "arcs": _json(arc_payload),
                            "cap_floor": cap,
                            "gate_branch": "proper_radius_one" if top_rank >= 3 else f"low_rank_{top_rank}",
                            "possible_minimum_count": possible_minima,
                            "crt_a1_candidate_count": a1_count,
                            "crt_a2_candidate_count": a2_count,
                            "minimum_gates": _json(gates),
                            "gate_survivor": int(gate_survivor),
                            "rejection_reason": rejection,
                            "maximum_modulus": maximum_modulus,
                            "maximum_modulus_to_cap": f"{maximum_modulus / cap:.17g}",
                            "low_rank_amplitudes": _json(low_amplitudes),
                            "low_rank_integral_cap_pass": "" if low_pass is None else int(low_pass),
                            "terminal_residual": _json(residual),
                            "terminal_hit": int(terminal_hit),
                        }
                    )
                    if gate_survivor or terminal_hit:
                        event_handle.write(
                            _json(
                                {
                                    "event": "gate_survivor",
                                    "n": n,
                                    "u": u,
                                    "ordinal": legal_count,
                                    "bridge": bridge,
                                    "top_rank": top_rank,
                                    "a2_count": a2_count,
                                    "low_rank_pass": low_pass,
                                    "terminal_hit": terminal_hit,
                                }
                            )
                            + "\n"
                        )
                        event_handle.flush()
                    if positive_count % checkpoint_every == 0:
                        bridge_handle.flush()
                        metadata["current"] = {
                            "row": [n, u],
                            "legal": legal_count,
                            "positive": positive_count,
                            "survivors": survivor_count,
                        }
                        _checkpoint(metadata, summary_path, checkpoint_path)
                    now = time.time()
                    if now - last_heartbeat >= heartbeat_seconds:
                        bridge_handle.flush()
                        if out is not None:
                            print(
                                f"[heartbeat] row=({n},{u}) legal={legal_count} "
                                f"positive={positive_count} survivors={survivor_count}",
                                file=out,
                                flush=True,
                            )
                        last_heartbeat = now

                expected = math.comb(n, u) // n
                if legal_count != expected:
                    raise ArithmeticError("legal population disagrees with rational-Catalan count")
                row_writer.writerow(
                    {
                        "n": n,
                        "u": u,
                        "z": z,
                        "denominator": denominator,
                        "legal_bridges": legal_count,
                        "positive_height_bridges": positive_count,
                        "gate_survivors": survivor_count,
                        "proper_rank_bridges": proper_count,
                        "proper_rank_survivors": proper_survivors,
                        "low_rank_bridges": low_count,
                        "low_rank_integral_cap_passes": low_passes,
                        "terminal_hits": terminal_count,
                        "top_rank_histogram": _counter_json(top_ranks),
                        "rejection_histogram": _counter_json(rejections),
                        "crt_a1_count_histogram": _counter_json(a1_histogram),
                        "crt_a2_count_histogram": _counter_json(a2_histogram),
                    }
                )
                row_handle.flush()
                bridge_handle.flush()
                metadata["completed_rows"] = int(metadata["completed_rows"]) + 1
                metadata["current"] = {"row": [n, u], "stage": "complete"}
                _checkpoint(metadata, summary_path, checkpoint_path)
                if out is not None:
                    print(
                        f"[progress] row=({n},{u}) complete legal={legal_count} "
                        f"positive={positive_count} survivors={survivor_count} "
                        f"terminal={terminal_count} elapsed={time.time() - started:.2f}s",
                        file=out,
                        flush=True,
                    )
        except KeyboardInterrupt:
            interrupted = True
            metadata["status"] = "partial_interrupted"
            bridge_handle.flush()
            row_handle.flush()
            cap_handle.flush()
            event_handle.flush()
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
            f"[complete] rows={metadata['completed_rows']} positive={metadata['positive_bridges']} "
            f"survivors={metadata['gate_survivors']}",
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
    parser.add_argument("--row", action="append", type=parse_row, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument("--checkpoint-every", type=int, default=1000)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    parser.add_argument("--command", required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.heartbeat_seconds <= 0 or args.checkpoint_every < 1:
        raise SystemExit("heartbeat seconds and checkpoint interval must be positive")
    _install_signal_handlers()
    run_probe(
        rows=args.row,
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
