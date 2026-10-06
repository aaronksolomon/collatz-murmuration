#!/usr/bin/env python3
"""Stream exact finite diagnostics for APS nearest-lattice pseudocycles.

The probe keeps two evidence layers separate:

1. ``bridge`` exhaustively enumerates legal bridges on bounded coprime
   positive rows and computes the canonical APS-R1 nearest shadow.  Only an
   actually valuation-coherent nonzero residual is promoted to an APS-R5
   circuit candidate.
2. ``circuit`` exhaustively enumerates bounded excursion compositions and
   solves the APS-R5.6 cyclic linear system over ``Fraction``.  It records the
   successive positivity, centered-defect, integrality, and coprimality gates.

An abstract circuit survivor is not a legal bridge.  Repeated-state and
proper-period fields are exact bounded-witness diagnostics, not neutral-filter
or cycle claims.  CSV and JSONL artifacts are flushed throughout the run.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
import time
from dataclasses import asdict, dataclass
from datetime import date
from fractions import Fraction
from itertools import combinations
from pathlib import Path
from typing import Iterator, Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_oac_variational_bottom_shapes import (
    enumerate_legal_bridges,
    legal_gap_word,
    lower_mechanical_increments,
    row_denominator,
)

BRIDGE_FIELDS = [
    "n",
    "u",
    "z",
    "denominator",
    "bridge",
    "height",
    "shadow",
    "residual",
    "correction_rank",
    "correction_phases",
    "ell",
    "G",
    "M",
    "seam_residue",
    "max_rounding_error",
    "shortest_closed_residual_window",
    "shortest_repeated_state_window",
    "proper_signature_period",
]

CIRCUIT_FIELDS = [
    "n",
    "u",
    "z",
    "denominator",
    "rank",
    "ell",
    "G",
    "M",
    "R",
    "max_defect_ratio",
    "top_return_realizable",
    "positive_height_top_return_realizable",
    "shortest_repeated_state_window",
    "proper_signature_period",
]

SUMMARY_FIELDS = [
    "source",
    "n",
    "u",
    "z",
    "denominator",
    "rank",
    "configurations",
    "positive",
    "centered",
    "integral",
    "coprime",
    "top_return_realizable",
    "positive_height_top_return_realizable",
    "survivors",
    "truncated",
]


@dataclass(frozen=True)
class CircuitGateCounts:
    configurations: int = 0
    positive: int = 0
    centered: int = 0
    integral: int = 0
    coprime: int = 0
    top_return_realizable: int = 0
    positive_height_top_return_realizable: int = 0
    survivors: int = 0


def coprime_positive_rows(min_u: int, max_u: int) -> list[tuple[int, int, int]]:
    """Return ``(u,z,D)`` for the bounded coprime positive panel."""
    return [
        (u, z, denominator)
        for u in range(min_u, max_u + 1)
        for z in range(1, u)
        if (denominator := row_denominator(u, z)) > 1 and math.gcd(u, z) == 1
    ]


def compositions(total: int, parts: int, *, positive: bool) -> Iterator[tuple[int, ...]]:
    """Yield ordered positive or nonnegative compositions exactly once."""
    if parts < 1 or total < (parts if positive else 0):
        return
    shifted_total = total if positive else total + parts
    for cuts in combinations(range(1, shifted_total), parts - 1):
        points = (0, *cuts, shifted_total)
        values = tuple(points[index + 1] - points[index] for index in range(parts))
        yield values if positive else tuple(value - 1 for value in values)


def solve_defect_quotient_circuit(denominator: int, ell: Sequence[int], gaps: Sequence[int]) -> tuple[Fraction, ...]:
    """Solve APS-R5.6 for its unique cyclic rational tuple ``M``."""
    if len(ell) != len(gaps) or not ell:
        raise ValueError("ell and G must have the same positive length")
    affine_a = Fraction(1)
    affine_b = Fraction(0)
    states: list[tuple[Fraction, Fraction]] = []
    for index, (length, gap_sum) in enumerate(zip(ell, gaps, strict=True)):
        states.append((affine_a, affine_b))
        power_two = 1 << (length + gap_sum)
        power_three = 3 ** ell[index - 1]
        affine_a = -Fraction(power_three, power_two) * affine_a
        affine_b = Fraction(denominator, power_two) - Fraction(power_three, power_two) * affine_b
    initial = affine_b / (1 - affine_a)
    result = tuple(a * initial + b for a, b in states)
    for index, value in enumerate(result):
        next_value = result[(index + 1) % len(result)]
        lhs = (1 << (ell[index] + gaps[index])) * next_value + 3 ** ell[index - 1] * value
        if lhs != denominator:
            raise ArithmeticError("APS-R5.6 circuit solve failed")
    return result


def defect_magnitudes(ell: Sequence[int], values: Sequence[int | Fraction]) -> tuple[Fraction, ...]:
    """Return the APS-R5.5 defect magnitudes ``R_i``."""
    return tuple(2 * 3 ** (ell[index - 1] - 1) * value for index, value in enumerate(values))


def shortest_repeated_state_window(values: Sequence[int | Fraction]) -> int | None:
    """Return the shortest proper cyclic distance between equal circuit states."""
    size = len(values)
    for width in range(1, size):
        if any(values[start] == values[(start + width) % size] for start in range(size)):
            return width
    return None


def proper_signature_period(ell: Sequence[int], gaps: Sequence[int]) -> int | None:
    """Return the least proper cyclic period of the excursion signature."""
    signature = tuple(zip(ell, gaps, strict=True))
    size = len(signature)
    for period in range(1, size):
        if size % period == 0 and all(signature[index] == signature[index % period] for index in range(size)):
            return period
    return None


def transfer_character(source: Sequence[int], increments: Sequence[int], start: int = 0) -> int:
    """Evaluate the canonical cyclic transfer character exactly."""
    size = len(increments)
    total = 0
    multiplier = 1
    for offset in range(size):
        phase = (start + offset) % size
        total += multiplier * 3 ** (size - 1 - offset) * source[phase]
        multiplier *= 1 << (increments[phase] + 1)
    return total


def nearest_integer(value: Fraction) -> int:
    """Return the unique nearest integer for a non-half-integral value."""
    doubled_numerator = 2 * value.numerator
    denominator = value.denominator
    if doubled_numerator % denominator == 0 and (doubled_numerator // denominator) % 2:
        raise ValueError("nearest integer is not unique")
    return (doubled_numerator + denominator) // (2 * denominator)


def two_adic_valuation(value: int) -> int:
    if value == 0:
        raise ValueError("zero has no finite 2-adic valuation")
    return (abs(value) & -abs(value)).bit_length() - 1


def correction_signature(phases: Sequence[int], gaps: Sequence[int]) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Contract a coherent residual into APS-R5 excursion compositions."""
    size = len(gaps)
    ell: list[int] = []
    gap_sums: list[int] = []
    for index, phase in enumerate(phases):
        following = phases[(index + 1) % len(phases)]
        width = (following - phase) % size
        ell.append(width)
        gap_sums.append(sum(gaps[(phase + offset) % size] for offset in range(width)))
    return tuple(ell), tuple(gap_sums)


def top_return_signatures(
    bridges: Sequence[tuple[int, ...]], *, u: int, z: int, rank: int, positive_height_only: bool = False
) -> set[tuple[tuple[int, ...], tuple[int, ...]]]:
    """Return signatures supported on the top phases of legal bridges.

    This is only a necessary support-realizability gate. It does not impose
    nearest-shadow, sign-alternation, or top-debt congruence conditions.
    """
    increments = lower_mechanical_increments(u, z)
    signatures: set[tuple[tuple[int, ...], tuple[int, ...]]] = set()
    for bridge in bridges:
        height = max(bridge)
        if positive_height_only and height == 0:
            continue
        top_phases = tuple(phase for phase in range(u) if bridge[phase] == height)
        gaps = legal_gap_word(bridge, increments)
        for chosen in combinations(top_phases, rank):
            for start in range(rank):
                phases = chosen[start:] + chosen[:start]
                signatures.add(correction_signature(phases, gaps))
    return signatures


def shortest_closed_residual_window(residual: Sequence[int], increments: Sequence[int]) -> int | None:
    """Find a proper nonzero window satisfying its own transfer divisibility.

    This is an exact local algebraic diagnostic.  It does not assert that the
    window is a legal neutral filter.
    """
    size = len(residual)
    for width in range(1, size):
        for start in range(size):
            window = tuple(residual[(start + offset) % size] for offset in range(width))
            if not any(window):
                continue
            local_increments = tuple(increments[(start + offset) % size] for offset in range(width))
            local_denominator = (1 << sum(value + 1 for value in local_increments)) - 3**width
            local_character = transfer_character(window, local_increments)
            if local_character % local_denominator == 0:
                return width
    return None


def bridge_candidate(
    bridge: tuple[int, ...], *, u: int, z: int, denominator: int
) -> tuple[dict[str, object] | None, str]:
    """Evaluate one legal bridge and return a coherent APS candidate, if any."""
    increments = lower_mechanical_increments(u, z)
    gaps = legal_gap_word(bridge, increments)
    height = max(bridge)
    source = tuple(1 << (height - bridge[phase]) for phase in range(u))
    eta = tuple(Fraction(transfer_character(source, increments, phase), denominator) for phase in range(u))
    shadow = tuple(nearest_integer(value) for value in eta)
    residual = tuple(
        (1 << (increments[phase] + 1)) * shadow[(phase + 1) % u] - 3 * shadow[phase] - source[phase]
        for phase in range(u)
    )
    if not all(shadow[phase] > 0 for phase in range(u)):
        return None, "nonpositive_shadow"
    if not all(two_adic_valuation(shadow[phase]) == height - bridge[phase] for phase in range(u)):
        return None, "valuation_failure"
    if not any(residual):
        return None, "integral_shadow"
    if any(value not in {-2, 0, 2} for value in residual):
        raise ArithmeticError("valuation-coherent residual escaped APS-R3 alphabet")
    phases = tuple(index for index, value in enumerate(residual) if value)
    ell, gap_sums = correction_signature(phases, gaps)
    seam_residues = tuple(denominator * (eta[index] - shadow[index]) for index in range(u))
    if any(value.denominator != 1 for value in seam_residues):
        raise ArithmeticError("centered character residue must be integral")
    magnitudes = tuple(abs(int(seam_residues[phase])) for phase in phases)
    quotients = tuple(magnitude // (2 * 3 ** (ell[index - 1] - 1)) for index, magnitude in enumerate(magnitudes))
    solved = solve_defect_quotient_circuit(denominator, ell, gap_sums)
    if solved != quotients:
        raise ArithmeticError("nearest-shadow circuit does not match APS-R5.6")
    return (
        {
            "n": u + z,
            "u": u,
            "z": z,
            "denominator": denominator,
            "bridge": json.dumps(bridge),
            "height": height,
            "shadow": json.dumps(shadow),
            "residual": json.dumps(residual),
            "correction_rank": len(phases),
            "correction_phases": json.dumps(phases),
            "ell": json.dumps(ell),
            "G": json.dumps(gap_sums),
            "M": json.dumps(quotients),
            "seam_residue": int(seam_residues[0]),
            "max_rounding_error": str(max(abs(eta[index] - shadow[index]) for index in range(u))),
            "shortest_closed_residual_window": shortest_closed_residual_window(residual, increments) or "",
            "shortest_repeated_state_window": shortest_repeated_state_window(quotients) or "",
            "proper_signature_period": proper_signature_period(ell, gap_sums) or "",
        },
        "candidate",
    )


def circuit_gate_counts(
    *,
    u: int,
    z: int,
    rank: int,
    maximum_configurations: int,
    realizable_signatures: set[tuple[tuple[int, ...], tuple[int, ...]]],
    positive_height_signatures: set[tuple[tuple[int, ...], tuple[int, ...]]],
    candidate_writer: csv.DictWriter,
    candidate_handle: TextIO,
    event_handle: TextIO,
    out: TextIO | None,
    heartbeat_seconds: float,
) -> tuple[CircuitGateCounts, bool]:
    """Enumerate one abstract circuit layer and stream full survivors."""
    denominator = row_denominator(u, z)
    counters = [0] * 8
    truncated = False
    last_heartbeat = time.monotonic()
    for ell in compositions(u, rank, positive=True):
        for gaps in compositions(z, rank, positive=False):
            if maximum_configurations and counters[0] >= maximum_configurations:
                truncated = True
                break
            counters[0] += 1
            values = solve_defect_quotient_circuit(denominator, ell, gaps)
            positive = all(value > 0 for value in values)
            counters[1] += int(positive)
            magnitudes = defect_magnitudes(ell, values)
            centered = positive and all(magnitude < Fraction(denominator, 2) for magnitude in magnitudes)
            counters[2] += int(centered)
            integral = centered and all(value.denominator == 1 for value in values)
            counters[3] += int(integral)
            coprime = integral and all(math.gcd(value.numerator, 6) == 1 for value in values)
            counters[4] += int(coprime)
            realizable = coprime and (ell, gaps) in realizable_signatures
            counters[5] += int(realizable)
            positive_height_realizable = coprime and (ell, gaps) in positive_height_signatures
            counters[6] += int(positive_height_realizable)
            if coprime:
                counters[7] += 1
                integers = tuple(value.numerator for value in values)
                integer_magnitudes = tuple(value.numerator for value in magnitudes)
                candidate_writer.writerow(
                    {
                        "n": u + z,
                        "u": u,
                        "z": z,
                        "denominator": denominator,
                        "rank": rank,
                        "ell": json.dumps(ell),
                        "G": json.dumps(gaps),
                        "M": json.dumps(integers),
                        "R": json.dumps(integer_magnitudes),
                        "max_defect_ratio": str(max(magnitudes) / denominator),
                        "top_return_realizable": int(realizable),
                        "positive_height_top_return_realizable": int(positive_height_realizable),
                        "shortest_repeated_state_window": shortest_repeated_state_window(integers) or "",
                        "proper_signature_period": proper_signature_period(ell, gaps) or "",
                    }
                )
                candidate_handle.flush()
                event_handle.write(
                    json.dumps(
                        {
                            "event": "circuit_survivor",
                            "u": u,
                            "z": z,
                            "rank": rank,
                            "ell": ell,
                            "G": gaps,
                            "M": integers,
                        }
                    )
                    + "\n"
                )
                event_handle.flush()
            now = time.monotonic()
            if out is not None and now - last_heartbeat >= heartbeat_seconds:
                print(
                    f"[heartbeat] circuit row=({u},{z}) rank={rank} configurations={counters[0]} "
                    f"centered={counters[2]} survivors={counters[7]}",
                    file=out,
                    flush=True,
                )
                last_heartbeat = now
        if truncated:
            break
    return CircuitGateCounts(*counters), truncated


def scan_bridge_row(
    *,
    u: int,
    z: int,
    denominator: int,
    bridge_writer: csv.DictWriter,
    bridge_handle: TextIO,
    event_handle: TextIO,
    out: TextIO | None,
    heartbeat_seconds: float,
) -> tuple[dict[str, object], int]:
    """Scan and stream one exhaustive legal-bridge row."""
    dispositions = {"nonpositive_shadow": 0, "valuation_failure": 0, "integral_shadow": 0}
    bridges = enumerate_legal_bridges(u, z)
    candidates = 0
    last_heartbeat = time.monotonic()
    for index, bridge in enumerate(bridges, start=1):
        candidate, disposition = bridge_candidate(bridge, u=u, z=z, denominator=denominator)
        if candidate is None:
            dispositions[disposition] += 1
        else:
            candidates += 1
            bridge_writer.writerow(candidate)
            bridge_handle.flush()
            event_handle.write(json.dumps({"event": "bridge_candidate", **candidate}) + "\n")
            event_handle.flush()
        now = time.monotonic()
        if out is not None and now - last_heartbeat >= heartbeat_seconds:
            print(
                f"[heartbeat] bridge row=({u},{z}) profiles={index}/{len(bridges)} candidates={candidates}",
                file=out,
                flush=True,
            )
            last_heartbeat = now
    row = {
        "source": "bridge",
        "n": u + z,
        "u": u,
        "z": z,
        "denominator": denominator,
        "rank": "",
        "configurations": len(bridges),
        "positive": len(bridges) - dispositions["nonpositive_shadow"],
        "centered": "",
        "integral": dispositions["integral_shadow"],
        "coprime": "",
        "top_return_realizable": "",
        "positive_height_top_return_realizable": "",
        "survivors": candidates,
        "truncated": 0,
    }
    event_handle.write(json.dumps({"event": "bridge_row_complete", **row, "dispositions": dispositions}) + "\n")
    event_handle.flush()
    if out is not None:
        print(
            f"[row] bridge ({u},{z}) profiles={len(bridges)} coherent_nonzero={candidates}",
            file=out,
            flush=True,
        )
    return row, candidates


def _write_summary(path: Path, *, args: argparse.Namespace, totals: dict[str, int], status: str) -> None:
    path.write_text(
        "\n".join(
            [
                "# APS Pseudocycle Probe",
                "",
                f"Status: {status}",
                "",
                f"- exact coprime positive rows with `u` in `[{args.min_u}, {args.max_u}]`",
                f"- even abstract correction ranks through `{args.max_rank}`",
                f"- per-row/rank configuration cap: `{args.max_configurations or 'none'}`",
                f"- legal bridges checked: `{totals['bridges']}`",
                f"- valuation-coherent nonzero bridge candidates: `{totals['bridge_candidates']}`",
                f"- abstract configurations checked: `{totals['circuit_configurations']}`",
                f"- positive abstract circuits: `{totals['circuit_positive']}`",
                f"- centered abstract circuits: `{totals['circuit_centered']}`",
                f"- integral centered circuits: `{totals['circuit_integral']}`",
                f"- coprime APS-R5 survivors: `{totals['circuit_survivors']}`",
                f"- top-return-realizable APS-R5 survivors: `{totals['circuit_top_realizable']}`",
                "- positive-height top-return-realizable APS-R5 survivors: "
                f"`{totals['circuit_positive_height_top_realizable']}`",
                f"- truncated row/rank layers: `{totals['truncated_layers']}`",
                f"- row summaries: `{args.output_prefix}_rows.csv`",
                f"- legal candidates: `{args.output_prefix}_bridges.csv`",
                f"- abstract survivors: `{args.output_prefix}_circuits.csv`",
                f"- streaming events: `{args.output_prefix}_events.jsonl`",
                "",
                "The bridge layer is an exhaustive finite legal-profile census on the stated panel.",
                "The circuit layer concerns APS-R5.6 compositions only; its survivors are not",
                "claimed to be realizable by legal bridges. Repeated-state, closed-residual-window,",
                "and proper-period fields are bounded-witness diagnostics, not cycle or neutral-filter claims.",
            ]
        )
        + "\n",
        encoding="utf-8",
    )


def build_arg_parser() -> argparse.ArgumentParser:
    today = date.today().isoformat().replace("-", "")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-u", type=int, default=3)
    parser.add_argument("--max-u", type=int, default=10)
    parser.add_argument("--max-rank", type=int, default=6)
    parser.add_argument("--max-configurations", type=int, default=0)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--output-prefix", type=Path, default=Path(f"working_data/adversarial_pseudocycle/aps_{today}"))
    return parser


def run_probe(args: argparse.Namespace, out: TextIO | None) -> dict[str, int]:
    if args.min_u < 2 or args.min_u > args.max_u:
        raise ValueError("require 2 <= min_u <= max_u")
    if args.max_rank < 2:
        raise ValueError("max-rank must be at least 2")
    prefix = args.output_prefix
    prefix.parent.mkdir(parents=True, exist_ok=True)
    paths = {
        "rows": Path(f"{prefix}_rows.csv"),
        "bridges": Path(f"{prefix}_bridges.csv"),
        "circuits": Path(f"{prefix}_circuits.csv"),
        "events": Path(f"{prefix}_events.jsonl"),
        "checkpoint": Path(f"{prefix}_checkpoint.json"),
        "summary": Path(f"{prefix}_summary.md"),
    }
    totals = {
        "bridges": 0,
        "bridge_candidates": 0,
        "circuit_configurations": 0,
        "circuit_positive": 0,
        "circuit_centered": 0,
        "circuit_integral": 0,
        "circuit_survivors": 0,
        "circuit_top_realizable": 0,
        "circuit_positive_height_top_realizable": 0,
        "truncated_layers": 0,
    }
    _write_summary(paths["summary"], args=args, totals=totals, status="running")
    with (
        paths["rows"].open("w", newline="", encoding="utf-8") as row_handle,
        paths["bridges"].open("w", newline="", encoding="utf-8") as bridge_handle,
        paths["circuits"].open("w", newline="", encoding="utf-8") as circuit_handle,
        paths["events"].open("w", encoding="utf-8") as event_handle,
    ):
        row_writer = csv.DictWriter(row_handle, fieldnames=SUMMARY_FIELDS)
        bridge_writer = csv.DictWriter(bridge_handle, fieldnames=BRIDGE_FIELDS)
        circuit_writer = csv.DictWriter(circuit_handle, fieldnames=CIRCUIT_FIELDS)
        row_writer.writeheader()
        bridge_writer.writeheader()
        circuit_writer.writeheader()
        event_handle.write(json.dumps({"event": "start", "arguments": vars(args)}, default=str) + "\n")
        for handle in (row_handle, bridge_handle, circuit_handle, event_handle):
            handle.flush()

        for u, z, denominator in coprime_positive_rows(args.min_u, args.max_u):
            bridge_row, bridge_candidates = scan_bridge_row(
                u=u,
                z=z,
                denominator=denominator,
                bridge_writer=bridge_writer,
                bridge_handle=bridge_handle,
                event_handle=event_handle,
                out=out,
                heartbeat_seconds=args.heartbeat_seconds,
            )
            totals["bridges"] += int(bridge_row["configurations"])
            totals["bridge_candidates"] += bridge_candidates
            row_writer.writerow(bridge_row)
            row_handle.flush()

            bridges = enumerate_legal_bridges(u, z)
            for rank in range(2, min(args.max_rank, u) + 1, 2):
                realizable_signatures = top_return_signatures(bridges, u=u, z=z, rank=rank)
                positive_height_signatures = top_return_signatures(
                    bridges, u=u, z=z, rank=rank, positive_height_only=True
                )
                counts, truncated = circuit_gate_counts(
                    u=u,
                    z=z,
                    rank=rank,
                    maximum_configurations=args.max_configurations,
                    realizable_signatures=realizable_signatures,
                    positive_height_signatures=positive_height_signatures,
                    candidate_writer=circuit_writer,
                    candidate_handle=circuit_handle,
                    event_handle=event_handle,
                    out=out,
                    heartbeat_seconds=args.heartbeat_seconds,
                )
                totals["circuit_configurations"] += counts.configurations
                totals["circuit_positive"] += counts.positive
                totals["circuit_centered"] += counts.centered
                totals["circuit_integral"] += counts.integral
                totals["circuit_survivors"] += counts.survivors
                totals["circuit_top_realizable"] += counts.top_return_realizable
                totals["circuit_positive_height_top_realizable"] += counts.positive_height_top_return_realizable
                totals["truncated_layers"] += int(truncated)
                circuit_row = {
                    "source": "circuit",
                    "n": u + z,
                    "u": u,
                    "z": z,
                    "denominator": denominator,
                    "rank": rank,
                    **asdict(counts),
                    "truncated": int(truncated),
                }
                row_writer.writerow(circuit_row)
                row_handle.flush()
                event_handle.write(json.dumps({"event": "circuit_layer_complete", **circuit_row}) + "\n")
                event_handle.flush()
                paths["checkpoint"].write_text(
                    json.dumps({"status": "running", "last_row": [u, z], "last_rank": rank, "totals": totals}, indent=2)
                    + "\n",
                    encoding="utf-8",
                )
                _write_summary(paths["summary"], args=args, totals=totals, status="running")
                if out is not None:
                    print(
                        f"[layer] circuit ({u},{z}) rank={rank} configurations={counts.configurations} "
                        f"positive={counts.positive} centered={counts.centered} survivors={counts.survivors}",
                        file=out,
                        flush=True,
                    )

    paths["checkpoint"].write_text(
        json.dumps({"status": "completed", "totals": totals}, indent=2) + "\n", encoding="utf-8"
    )
    _write_summary(paths["summary"], args=args, totals=totals, status="completed")
    return totals


def main() -> None:
    run_probe(build_arg_parser().parse_args(), out=sys.stdout)


if __name__ == "__main__":
    main()
