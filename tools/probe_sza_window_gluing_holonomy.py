#!/usr/bin/env python3
"""Intersect all proper windows and compute rooted holonomy on one target."""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_sza_adaptive_windows import compose_block, parse_arcs
from tools.probe_sza_crt_amplitude import minimum_gate


def progression_values(gate: dict[str, object]) -> tuple[int, ...]:
    a2 = dict(gate["a2"])
    return tuple(int(a2["first"]) + offset * int(a2["step"]) for offset in range(int(a2["count"])))


def all_proper_windows(arcs, entrance_index: int, cap: int) -> tuple[dict[str, object], ...]:
    windows = []
    rank = len(arcs)
    for backward_radius in range(1, rank - 1):
        for forward_radius in range(1, rank - backward_radius):
            backward = compose_block(arcs, entrance_index - backward_radius, backward_radius, index=0)
            forward = compose_block(arcs, entrance_index, forward_radius, index=0)
            gate = minimum_gate((forward, backward), 0, cap)
            windows.append(
                {
                    "backward_radius": backward_radius,
                    "forward_radius": forward_radius,
                    "modulus": backward.ternary * forward.dyadic,
                    "status": gate["status"],
                    "candidates": progression_values(gate),
                }
            )
    return tuple(windows)


def reconstruct_and_defects(arcs, entrance_index: int, amplitude: int) -> tuple[tuple[int, ...], tuple[int, ...]]:
    rank = len(arcs)
    values: list[int | None] = [None] * rank
    values[entrance_index] = amplitude
    incoming = arcs[(entrance_index - 1) % rank]
    numerator = incoming.dyadic * amplitude - incoming.source
    backward, remainder = divmod(numerator, incoming.ternary)
    if remainder:
        raise ArithmeticError("common window amplitude failed incoming reconstruction")
    values[(entrance_index - 1) % rank] = backward
    current = amplitude
    for offset in range(rank - 2):
        arc_index = (entrance_index + offset) % rank
        arc = arcs[arc_index]
        following, remainder = divmod(arc.ternary * current + arc.source, arc.dyadic)
        if remainder:
            raise ArithmeticError("common window amplitude failed forward reconstruction")
        values[(arc_index + 1) % rank] = following
        current = following
    if any(value is None for value in values):
        raise ArithmeticError("covering windows did not reconstruct every amplitude")
    amplitudes = tuple(int(value) for value in values)
    defects = tuple(
        arc.dyadic * amplitudes[(index + 1) % rank] - arc.ternary * amplitudes[index] - arc.source
        for index, arc in enumerate(arcs)
    )
    return amplitudes, defects


def run_probe(
    *,
    input_path: Path,
    ordinal: int,
    entrance: int,
    output_prefix: Path,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO | None = sys.stdout,
) -> dict[str, object]:
    window_path = output_prefix.with_name(output_prefix.name + "_windows.csv")
    candidate_path = output_prefix.with_name(output_prefix.name + "_candidates.csv")
    checkpoint_path = output_prefix.with_name(output_prefix.name + "_checkpoint.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (window_path, candidate_path, checkpoint_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")
    with input_path.open(newline="") as handle:
        record = next(row for row in csv.DictReader(handle) if int(row["ordinal"]) == ordinal)
    arcs = parse_arcs(record["arcs"])
    entrance_index = next(index for index, arc in enumerate(arcs) if arc.start == entrance)
    windows = all_proper_windows(arcs, entrance_index, int(record["cap_floor"]))
    metadata: dict[str, object] = {
        "status": "running / partial",
        "ordinal": ordinal,
        "entrance": entrance,
        "windows": 0,
        "common_candidates": 0,
        "nonzero_holonomies": 0,
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
    }
    checkpoint_path.write_text(json.dumps(metadata, indent=2, sort_keys=True) + "\n")
    with window_path.open("x", newline="") as handle:
        writer = csv.DictWriter(
            handle, fieldnames=("backward_radius", "forward_radius", "modulus", "status", "candidates")
        )
        writer.writeheader()
        for window in windows:
            writer.writerow({**window, "candidates": json.dumps(window["candidates"])})
            handle.flush()
            metadata["windows"] = int(metadata["windows"]) + 1
            checkpoint_path.write_text(json.dumps(metadata, indent=2, sort_keys=True) + "\n")
            if out is not None:
                print(
                    f"[progress] window={metadata['windows']} candidates={len(window['candidates'])}",
                    file=out,
                    flush=True,
                )
    common = set(windows[0]["candidates"])
    for window in windows[1:]:
        common.intersection_update(window["candidates"])
    denominator = int(record["denominator"])
    full = compose_block(arcs, entrance_index, len(arcs), index=entrance_index)
    with candidate_path.open("x", newline="") as handle:
        fields = (
            "amplitude",
            "reconstructed_amplitudes",
            "arc_defects",
            "nonzero_arc",
            "normalized_defect",
            "full_holonomy",
            "unit_ratio",
            "unit_gcd_denominator",
            "holonomy_gcd_denominator",
        )
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for amplitude in sorted(common):
            amplitudes, defects = reconstruct_and_defects(arcs, entrance_index, amplitude)
            nonzero = [index for index, defect in enumerate(defects) if defect]
            full_holonomy = denominator * amplitude - full.source
            normalized = defects[nonzero[0]] if len(nonzero) == 1 else 0
            ratio, remainder = divmod(full_holonomy, normalized) if normalized else (0, full_holonomy)
            writer.writerow(
                {
                    "amplitude": amplitude,
                    "reconstructed_amplitudes": json.dumps(amplitudes),
                    "arc_defects": json.dumps(defects),
                    "nonzero_arc": json.dumps(nonzero),
                    "normalized_defect": normalized,
                    "full_holonomy": full_holonomy,
                    "unit_ratio": ratio if remainder == 0 else "",
                    "unit_gcd_denominator": math.gcd(ratio, denominator) if remainder == 0 else "",
                    "holonomy_gcd_denominator": math.gcd(full_holonomy, denominator),
                }
            )
            handle.flush()
            metadata["common_candidates"] = int(metadata["common_candidates"]) + 1
            metadata["nonzero_holonomies"] = int(metadata["nonzero_holonomies"]) + int(full_holonomy != 0)
            checkpoint_path.write_text(json.dumps(metadata, indent=2, sort_keys=True) + "\n")
    metadata["status"] = "complete"
    checkpoint_path.write_text(json.dumps(metadata, indent=2, sort_keys=True) + "\n")
    summary_path.write_text(
        "\n".join(
            [
                "# SZA All-Window Gluing And Holonomy",
                "",
                "Date: 2026-08-09  ",
                "Status: completed finite probe outcome; no interpretation",
                "",
                f"- ordinal / entrance: `{ordinal}` / `{entrance}`",
                f"- proper windows: `{len(windows)}`",
                f"- common candidates: `{len(common)}`",
                f"- nonzero holonomies: `{metadata['nonzero_holonomies']}`",
                f"- windows: `{window_path}`",
                f"- candidates: `{candidate_path}`",
                f"- checkpoint: `{checkpoint_path}`",
                f"- log: `{log_path}`",
                f"- command: `{command}`",
                f"- detached session: `{session_name}`",
            ]
        )
        + "\n"
    )
    if out is not None:
        print(f"[done] common={len(common)} nonzero={metadata['nonzero_holonomies']}", file=out, flush=True)
    return metadata


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--ordinal", type=int, required=True)
    parser.add_argument("--entrance", type=int, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    args = parser.parse_args()
    run_probe(
        input_path=args.input,
        ordinal=args.ordinal,
        entrance=args.entrance,
        output_prefix=args.output_prefix,
        session_name=args.session_name,
        log_path=args.log_path,
        command=" ".join(sys.argv),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
