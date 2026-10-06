#!/usr/bin/env python3
"""Stream exact geometry for APS snap--lift near-collisions.

This probe consumes the exhaustive lift rows emitted by
``probe_aps_snap_lift_collisions.py``.  For every collision source ``c`` it
computes the full rational response ``x=A^{-1}c``, all centered phase
characters, the coordinatewise nearest integer response and its exact
secondary transfer residual.  It also measures cyclic factor complexity,
proper source holonomy, rational and nearest-state returns, and proper-block
contraction.

A small rooted character defect is not assumed to be a global near-collision.
All arithmetic gates are exact; floating-point values are used only in no
decision.  Rows, improving extremizers, counters, and checkpoints are flushed
throughout the run.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from collections import Counter
from dataclasses import dataclass
from datetime import date
from fractions import Fraction
from pathlib import Path
from typing import Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_aps_pseudocycles import nearest_integer, transfer_character
from tools.probe_aps_snap_lift_collisions import centered_residue
from tools.probe_oac_variational_bottom_shapes import lower_mechanical_increments

DIAGNOSTIC_FIELDS = [
    "n",
    "u",
    "z",
    "denominator",
    "lift_index",
    "parent_bridge",
    "child_bridge",
    "top_set",
    "snap_residual_rank",
    "collision_source_rank",
    "root_absolute_defect",
    "phase_centered_defects",
    "minimum_phase_absolute_defect",
    "maximum_phase_absolute_defect",
    "maximum_phase_normalized_defect",
    "root_to_maximum_amplification",
    "nearest_response_state",
    "nearest_response_secondary_residual",
    "secondary_residual_rank",
    "secondary_residual_max_abs",
    "maximum_source_free_gap",
    "base_factor_complexity",
    "augmented_factor_complexity",
    "base_separation_width",
    "augmented_separation_width",
    "shortest_proper_zero_source_holonomy",
    "shortest_rational_state_return",
    "shortest_nearest_state_return",
    "shortest_contracting_interval",
    "strongest_contraction_start",
    "strongest_contraction_length",
    "strongest_contraction_binary_exponent",
    "strongest_contraction_ratio",
    "shortest_state_scale_dominating_interval",
]


@dataclass(frozen=True)
class IntervalGeometry:
    shortest_zero_holonomy: int | None
    shortest_contracting: int | None
    strongest_start: int
    strongest_length: int
    strongest_binary_exponent: int
    strongest_ratio: Fraction
    shortest_state_scale_dominating: int | None


def parse_int_tuple(value: str) -> tuple[int, ...]:
    parsed = json.loads(value)
    if not isinstance(parsed, list) or any(not isinstance(item, int) for item in parsed):
        raise ValueError("expected a JSON integer array")
    return tuple(parsed)


def cyclic_spacings(support: Sequence[int], size: int) -> tuple[int, ...]:
    if not support:
        return (size,)
    ordered = tuple(sorted(support))
    return tuple((ordered[(index + 1) % len(ordered)] - phase) % size for index, phase in enumerate(ordered))


def factor_complexity(word: Sequence[object], maximum_width: int) -> tuple[int, ...]:
    """Return cyclic factor counts for widths ``1..maximum_width``."""
    size = len(word)
    return tuple(
        len({tuple(word[(start + offset) % size] for offset in range(width)) for start in range(size)})
        for width in range(1, maximum_width + 1)
    )


def separation_width(complexities: Sequence[int], size: int) -> int | None:
    """Return the first tested factor width that distinguishes every phase."""
    for width, count in enumerate(complexities, start=1):
        if count == size:
            return width
    return None


def shortest_state_return(values: Sequence[int]) -> int | None:
    size = len(values)
    for distance in range(1, size):
        if any(values[index] == values[(index + distance) % size] for index in range(size)):
            return distance
    return None


def interval_source_holonomy(source: Sequence[int], increments: Sequence[int], start: int, length: int) -> int:
    """Return ``Theta_[start,start+length)(source)`` exactly."""
    total = 0
    binary_prefix = 0
    for offset in range(length):
        phase = (start + offset) % len(source)
        total += (3 ** (length - 1 - offset)) * (1 << binary_prefix) * source[phase]
        binary_prefix += increments[phase] + 1
    return total


def interval_geometry(
    source: Sequence[int],
    increments: Sequence[int],
    *,
    state_scale: int,
) -> IntervalGeometry:
    size = len(source)
    shortest_zero: int | None = None
    shortest_contracting: int | None = None
    shortest_dominating: int | None = None
    strongest: tuple[Fraction, int, int, int] | None = None
    for length in range(1, size):
        for start in range(size):
            phases = tuple((start + offset) % size for offset in range(length))
            binary_exponent = sum(increments[phase] + 1 for phase in phases)
            ratio = Fraction(3**length, 1 << binary_exponent)
            if strongest is None or ratio < strongest[0]:
                strongest = (ratio, start, length, binary_exponent)
            if ratio < 1:
                if shortest_contracting is None:
                    shortest_contracting = length
                if (
                    shortest_dominating is None
                    and (1 << binary_exponent) > 2 * state_scale
                    and 3**length > 2 * state_scale
                ):
                    shortest_dominating = length
            if shortest_zero is None and any(source[phase] for phase in phases):
                if interval_source_holonomy(source, increments, start, length) == 0:
                    shortest_zero = length
    if strongest is None:
        raise ArithmeticError("nontrivial cyclic row has no proper interval")
    ratio, start, length, binary_exponent = strongest
    return IntervalGeometry(
        shortest_zero_holonomy=shortest_zero,
        shortest_contracting=shortest_contracting,
        strongest_start=start,
        strongest_length=length,
        strongest_binary_exponent=binary_exponent,
        strongest_ratio=ratio,
        shortest_state_scale_dominating=shortest_dominating,
    )


def analyze_lift(row: dict[str, str], *, maximum_factor_width: int) -> dict[str, object]:
    u = int(row["u"])
    z = int(row["z"])
    denominator = int(row["denominator"])
    increments = lower_mechanical_increments(u, z)
    source = parse_int_tuple(row["collision_source"])
    residual = parse_int_tuple(row["snap_residual"])
    top_set = parse_int_tuple(row["top_set"])
    characters = tuple(transfer_character(source, increments, phase) for phase in range(u))
    centered = tuple(centered_residue(value, denominator) for value in characters)
    nearest_state = tuple(nearest_integer(Fraction(value, denominator)) for value in characters)
    secondary_residual = tuple(
        (1 << (increments[index] + 1)) * nearest_state[(index + 1) % u] - 3 * nearest_state[index] - source[index]
        for index in range(u)
    )
    root_abs = abs(centered[0])
    if root_abs != int(row["absolute_character_defect"]):
        raise ArithmeticError("input rooted character defect mismatch")
    maximum_abs = max(abs(value) for value in centered)
    width = min(maximum_factor_width, u)
    base_word = tuple((increments[index], residual[index], int(index in top_set)) for index in range(u))
    augmented_word = tuple((*base_word[index], nearest_state[index]) for index in range(u))
    base_complexity = factor_complexity(base_word, width)
    augmented_complexity = factor_complexity(augmented_word, width)
    geometry = interval_geometry(source, increments, state_scale=max(1, *(abs(value) for value in nearest_state)))
    source_support = tuple(index for index, value in enumerate(source) if value)
    rational_return = shortest_state_return(characters)
    nearest_return = shortest_state_return(nearest_state)
    return {
        "n": int(row["n"]),
        "u": u,
        "z": z,
        "denominator": denominator,
        "lift_index": int(row["lift_index"]),
        "parent_bridge": row["parent_bridge"],
        "child_bridge": row["child_bridge"],
        "top_set": row["top_set"],
        "snap_residual_rank": int(row["snap_residual_rank"]),
        "collision_source_rank": int(row["collision_source_rank"]),
        "root_absolute_defect": root_abs,
        "phase_centered_defects": json.dumps(centered),
        "minimum_phase_absolute_defect": min(abs(value) for value in centered),
        "maximum_phase_absolute_defect": maximum_abs,
        "maximum_phase_normalized_defect": str(Fraction(maximum_abs, denominator)),
        "root_to_maximum_amplification": str(Fraction(maximum_abs, root_abs)) if root_abs else "",
        "nearest_response_state": json.dumps(nearest_state),
        "nearest_response_secondary_residual": json.dumps(secondary_residual),
        "secondary_residual_rank": sum(value != 0 for value in secondary_residual),
        "secondary_residual_max_abs": max(abs(value) for value in secondary_residual),
        "maximum_source_free_gap": max(cyclic_spacings(source_support, u)) - 1,
        "base_factor_complexity": json.dumps(base_complexity),
        "augmented_factor_complexity": json.dumps(augmented_complexity),
        "base_separation_width": separation_width(base_complexity, u) or "",
        "augmented_separation_width": separation_width(augmented_complexity, u) or "",
        "shortest_proper_zero_source_holonomy": geometry.shortest_zero_holonomy or "",
        "shortest_rational_state_return": rational_return or "",
        "shortest_nearest_state_return": nearest_return or "",
        "shortest_contracting_interval": geometry.shortest_contracting or "",
        "strongest_contraction_start": geometry.strongest_start,
        "strongest_contraction_length": geometry.strongest_length,
        "strongest_contraction_binary_exponent": geometry.strongest_binary_exponent,
        "strongest_contraction_ratio": str(geometry.strongest_ratio),
        "shortest_state_scale_dominating_interval": geometry.shortest_state_scale_dominating or "",
    }


def _event_record(record: dict[str, object]) -> dict[str, object]:
    return {field: record[field] for field in DIAGNOSTIC_FIELDS}


def _write_summary(
    path: Path,
    *,
    args: argparse.Namespace,
    counters: Counter[str],
    status: str,
    best_balanced: dict[str, object] | None,
    worst_amplification: dict[str, object] | None,
) -> None:
    session_name = args.session_name or "not supplied"
    log_path = str(args.log_path) if args.log_path else "not supplied"
    lines = [
        "# APS Near-Collision Geometry Probe",
        "",
        f"Status: {status}",
        "",
        f"- input lift census: `{args.input_lifts}`",
        f"- lift rows analyzed: `{counters['rows']}`",
        f"- rooted absolute defect $1$: `{counters['root_defect_1']}`",
        f"- rooted absolute defect at most $4$: `{counters['root_defect_le_4']}`",
        f"- proper nonzero zero-holonomy intervals: `{counters['zero_holonomy']}`",
        f"- rational proper state returns: `{counters['rational_return']}`",
        f"- nearest-state proper returns: `{counters['nearest_return']}`",
        f"- no tested base separation width: `{counters['base_unseparated']}`",
        f"- no tested augmented separation width: `{counters['augmented_unseparated']}`",
        f"- diagnostics: `{args.output_prefix}_diagnostics.csv`",
        f"- streaming events: `{args.output_prefix}_events.jsonl`",
        f"- live checkpoint: `{args.output_prefix}_checkpoint.json`",
        f"- detached session: `{session_name}`",
        f"- combined log: `{log_path}`",
        f"- status check: `screen -ls | rg {session_name}`",
        "",
        "All phase defects and interval identities are exact. A small rooted",
        "defect is not interpreted as uniform phasewise closeness.",
    ]
    if best_balanced is not None:
        best_row = f"({best_balanced['u']},{best_balanced['z']})/{best_balanced['lift_index']}"
        best_defects = f"`{best_balanced['root_absolute_defect']}` / `{best_balanced['maximum_phase_absolute_defect']}`"
        lines.extend(
            [
                "",
                "## Best Phase-Balanced Near-Collision So Far",
                "",
                f"- row/lift: `{best_row}`",
                f"- root/max absolute defects: {best_defects}",
                f"- parent: `{best_balanced['parent_bridge']}`",
            ]
        )
    if worst_amplification is not None:
        worst_row = f"({worst_amplification['u']},{worst_amplification['z']})/{worst_amplification['lift_index']}"
        lines.extend(
            [
                "",
                "## Largest Root-To-Phase Amplification So Far",
                "",
                f"- row/lift: `{worst_row}`",
                f"- amplification: `{worst_amplification['root_to_maximum_amplification']}`",
                f"- parent: `{worst_amplification['parent_bridge']}`",
            ]
        )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def build_arg_parser() -> argparse.ArgumentParser:
    today = date.today().isoformat().replace("-", "")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input-lifts",
        type=Path,
        default=Path(f"working_data/adversarial_pseudocycle/aps_snap_lift_{today}_u12_lifts.csv"),
    )
    parser.add_argument(
        "--output-prefix",
        type=Path,
        default=Path(f"working_data/adversarial_pseudocycle/aps_near_geometry_{today}_u12"),
    )
    parser.add_argument("--maximum-factor-width", type=int, default=6)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--checkpoint-interval", type=int, default=100)
    parser.add_argument("--session-name", default="")
    parser.add_argument("--log-path", type=Path)
    return parser


def run_probe(args: argparse.Namespace, out: TextIO | None) -> dict[str, int]:
    if args.maximum_factor_width < 1 or args.checkpoint_interval < 1:
        raise ValueError("factor width and checkpoint interval must be positive")
    prefix = args.output_prefix
    prefix.parent.mkdir(parents=True, exist_ok=True)
    paths = {
        "diagnostics": Path(f"{prefix}_diagnostics.csv"),
        "events": Path(f"{prefix}_events.jsonl"),
        "checkpoint": Path(f"{prefix}_checkpoint.json"),
        "summary": Path(f"{prefix}_summary.md"),
    }
    counters: Counter[str] = Counter()
    best_balanced: dict[str, object] | None = None
    worst_amplification: dict[str, object] | None = None
    _write_summary(
        paths["summary"],
        args=args,
        counters=counters,
        status="running",
        best_balanced=best_balanced,
        worst_amplification=worst_amplification,
    )
    paths["checkpoint"].write_text(
        json.dumps({"status": "running", "counters": counters}, indent=2) + "\n", encoding="utf-8"
    )
    last_heartbeat = time.monotonic()
    with (
        args.input_lifts.open(newline="", encoding="utf-8") as input_handle,
        paths["diagnostics"].open("w", newline="", encoding="utf-8") as diagnostic_handle,
        paths["events"].open("w", encoding="utf-8") as event_handle,
    ):
        reader = csv.DictReader(input_handle)
        writer = csv.DictWriter(diagnostic_handle, fieldnames=DIAGNOSTIC_FIELDS)
        writer.writeheader()
        event_handle.write(json.dumps({"event": "start", "arguments": vars(args)}, default=str) + "\n")
        diagnostic_handle.flush()
        event_handle.flush()
        for input_row in reader:
            record = analyze_lift(input_row, maximum_factor_width=args.maximum_factor_width)
            writer.writerow(record)
            counters["rows"] += 1
            root_abs = int(record["root_absolute_defect"])
            counters["root_defect_1"] += int(root_abs == 1)
            counters["root_defect_le_4"] += int(root_abs <= 4)
            counters["zero_holonomy"] += int(bool(record["shortest_proper_zero_source_holonomy"]))
            counters["rational_return"] += int(bool(record["shortest_rational_state_return"]))
            counters["nearest_return"] += int(bool(record["shortest_nearest_state_return"]))
            counters["base_unseparated"] += int(not bool(record["base_separation_width"]))
            counters["augmented_unseparated"] += int(not bool(record["augmented_separation_width"]))
            balanced_key = (
                Fraction(int(record["maximum_phase_absolute_defect"]), int(record["denominator"])),
                int(record["root_absolute_defect"]),
                -int(record["collision_source_rank"]),
            )
            if best_balanced is None:
                best_balanced = record
                event_handle.write(json.dumps({"event": "best_balanced", **_event_record(record)}) + "\n")
                event_handle.flush()
            else:
                old_key = (
                    Fraction(int(best_balanced["maximum_phase_absolute_defect"]), int(best_balanced["denominator"])),
                    int(best_balanced["root_absolute_defect"]),
                    -int(best_balanced["collision_source_rank"]),
                )
                if balanced_key < old_key:
                    best_balanced = record
                    event_handle.write(json.dumps({"event": "best_balanced", **_event_record(record)}) + "\n")
                    event_handle.flush()
            amplification = Fraction(str(record["root_to_maximum_amplification"]))
            if worst_amplification is None or amplification > Fraction(
                str(worst_amplification["root_to_maximum_amplification"])
            ):
                worst_amplification = record
                event_handle.write(json.dumps({"event": "worst_amplification", **_event_record(record)}) + "\n")
                event_handle.flush()
            if counters["rows"] % args.checkpoint_interval == 0:
                diagnostic_handle.flush()
                paths["checkpoint"].write_text(
                    json.dumps(
                        {
                            "status": "running",
                            "counters": counters,
                            "best_balanced": best_balanced,
                            "worst_amplification": worst_amplification,
                        },
                        indent=2,
                    )
                    + "\n",
                    encoding="utf-8",
                )
            now = time.monotonic()
            if out is not None and now - last_heartbeat >= args.heartbeat_seconds:
                print(
                    f"[heartbeat] rows={counters['rows']} root1={counters['root_defect_1']} "
                    f"zero_holonomy={counters['zero_holonomy']} nearest_returns={counters['nearest_return']}",
                    file=out,
                    flush=True,
                )
                last_heartbeat = now
    final_counters = dict(counters)
    paths["checkpoint"].write_text(
        json.dumps(
            {
                "status": "completed",
                "counters": final_counters,
                "best_balanced": best_balanced,
                "worst_amplification": worst_amplification,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    _write_summary(
        paths["summary"],
        args=args,
        counters=Counter(final_counters),
        status="completed",
        best_balanced=best_balanced,
        worst_amplification=worst_amplification,
    )
    if out is not None:
        print(f"[completed] {final_counters}", file=out, flush=True)
    return final_counters


def main() -> None:
    run_probe(build_arg_parser().parse_args(), out=sys.stdout)


if __name__ == "__main__":
    main()
