#!/usr/bin/env python3
"""Evaluate canonical-cube aggregation on Spike-G-selected seam strata."""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

FIELDS = (
    "n",
    "u",
    "denominator",
    "frequency",
    "height",
    "dual_seam",
    "dual_support",
    "zero_corridor",
    "base_cubes",
    "cube_vertices_with_multiplicity",
    "distinct_vertices",
    "mean_multiplicity",
    "maximum_multiplicity",
    "mean_cube_dimension",
    "mean_phase_energy",
    "mean_exceptions_1_16",
    "direct_magnitude",
    "raw_cube_magnitude",
    "cube_square_function",
    "inverse_multiplicity_l1",
    "owner_block_l1",
    "direct_over_square",
    "inverse_l1_over_direct",
    "owner_l1_over_direct",
    "partition_error",
)


def selected_strata(path: Path, count: int = 16) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    return sorted(rows, key=lambda row: (-float(row["target_magnitude"]), int(row["frequency"]), int(row["height"])))[
        :count
    ]


def cube_vertices(record: dict[str, str], denominator: int) -> tuple[tuple[tuple[int, ...], int], ...]:
    bridge = tuple(json.loads(record["bridge"]))
    phases = tuple(json.loads(record["upward_toggle_phases"]))
    charges = tuple(json.loads(record["upward_toggle_charges"]))
    residue = int(record["obstruction_residue"])
    vertices = []
    for mask in range(1 << len(phases)):
        edited = list(bridge)
        delta = 0
        for index, phase in enumerate(phases):
            if mask & (1 << index):
                edited[phase] += 1
                delta += charges[index]
        vertices.append((tuple(edited), (residue + delta) % denominator))
    return tuple(vertices)


def phase(frequency: int, residue: int, denominator: int) -> complex:
    angle = 2 * math.pi * frequency * residue / denominator
    return complex(math.cos(angle), math.sin(angle))


def stratum_metrics(
    records: list[dict[str, str]],
    *,
    frequency: int,
    denominator: int,
) -> dict[str, float | int]:
    cubes = [cube_vertices(record, denominator) for record in records]
    multiplicity = Counter(vertex for cube in cubes for vertex, _ in cube)
    residue_by_vertex = {vertex: residue for cube in cubes for vertex, residue in cube}
    raw_sums = []
    weighted_sums = []
    owner_sums: dict[int, complex] = defaultdict(complex)
    owner: dict[tuple[int, ...], int] = {}
    energies = []
    exceptions = []
    dimensions = []
    for base_index, (record, cube) in enumerate(zip(records, cubes, strict=True)):
        values = [phase(frequency, residue, denominator) for _, residue in cube]
        raw_sums.append(sum(values))
        weighted_sums.append(sum(value / multiplicity[vertex] for value, (vertex, _) in zip(values, cube, strict=True)))
        phases = tuple(json.loads(record["upward_toggle_charges"]))
        distances = [
            min((frequency * charge) % denominator, (-frequency * charge) % denominator) / denominator
            for charge in phases
        ]
        energies.append(sum(distance * distance for distance in distances))
        exceptions.append(sum(distance >= 1 / 16 for distance in distances))
        dimensions.append(len(phases))
        for vertex, residue in cube:
            owner.setdefault(vertex, base_index)
    for vertex, base_index in owner.items():
        owner_sums[base_index] += phase(frequency, residue_by_vertex[vertex], denominator)
    direct = sum(phase(frequency, residue, denominator) for residue in residue_by_vertex.values())
    weighted = sum(weighted_sums)
    raw = sum(raw_sums)
    square = math.sqrt(sum(abs(value) ** 2 for value in raw_sums))
    inverse_l1 = sum(abs(value) for value in weighted_sums)
    owner_l1 = sum(abs(value) for value in owner_sums.values())
    direct_magnitude = abs(direct)
    return {
        "base_cubes": len(cubes),
        "cube_vertices_with_multiplicity": sum(len(cube) for cube in cubes),
        "distinct_vertices": len(multiplicity),
        "mean_multiplicity": sum(multiplicity.values()) / len(multiplicity),
        "maximum_multiplicity": max(multiplicity.values()),
        "mean_cube_dimension": sum(dimensions) / len(dimensions),
        "mean_phase_energy": sum(energies) / len(energies),
        "mean_exceptions_1_16": sum(exceptions) / len(exceptions),
        "direct_magnitude": direct_magnitude,
        "raw_cube_magnitude": abs(raw),
        "cube_square_function": square,
        "inverse_multiplicity_l1": inverse_l1,
        "owner_block_l1": owner_l1,
        "direct_over_square": direct_magnitude / square if square else 0.0,
        "inverse_l1_over_direct": inverse_l1 / direct_magnitude if direct_magnitude else math.inf,
        "owner_l1_over_direct": owner_l1 / direct_magnitude if direct_magnitude else math.inf,
        "partition_error": abs(weighted - direct),
    }


def run_probe(
    *,
    bridge_path: Path,
    strata_path: Path,
    output_prefix: Path,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO | None = sys.stdout,
) -> dict[str, object]:
    output_path = output_prefix.with_name(output_prefix.name + "_strata.csv")
    event_path = output_prefix.with_name(output_prefix.name + "_events.jsonl")
    checkpoint_path = output_prefix.with_name(output_prefix.name + "_checkpoint.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (output_path, event_path, checkpoint_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")
    frozen = selected_strata(strata_path)
    with bridge_path.open(newline="") as handle:
        all_records = list(csv.DictReader(handle))
    metadata: dict[str, object] = {
        "status": "running / partial",
        "strata": len(frozen),
        "completed_strata": 0,
        "partition_failures": 0,
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
    }
    checkpoint_path.write_text(json.dumps(metadata, indent=2, sort_keys=True) + "\n")
    with output_path.open("x", newline="") as output_handle, event_path.open("x") as event_handle:
        writer = csv.DictWriter(output_handle, fieldnames=FIELDS)
        writer.writeheader()
        output_handle.flush()
        for frozen_row in frozen:
            n, u = int(frozen_row["n"]), int(frozen_row["u"])
            denominator = int(frozen_row["denominator"])
            height = int(frozen_row["height"])
            frequency = int(frozen_row["frequency"])
            records = [
                row for row in all_records if int(row["n"]) == n and int(row["u"]) == u and int(row["height"]) == height
            ]
            metrics = stratum_metrics(records, frequency=frequency, denominator=denominator)
            failed = float(metrics["partition_error"]) > 1e-8 * max(1, int(metrics["distinct_vertices"]))
            metadata["partition_failures"] = int(metadata["partition_failures"]) + int(failed)
            writer.writerow(
                {
                    "n": n,
                    "u": u,
                    "denominator": denominator,
                    "frequency": frequency,
                    "height": height,
                    "dual_seam": frozen_row["dual_seam"],
                    "dual_support": frozen_row["dual_support"],
                    "zero_corridor": frozen_row["longest_zero_length"],
                    **{key: f"{value:.17g}" if isinstance(value, float) else value for key, value in metrics.items()},
                }
            )
            output_handle.flush()
            metadata["completed_strata"] = int(metadata["completed_strata"]) + 1
            checkpoint_path.write_text(json.dumps(metadata, indent=2, sort_keys=True) + "\n")
            event_handle.write(
                json.dumps(
                    {
                        "event": "stratum_complete",
                        "n": n,
                        "u": u,
                        "frequency": frequency,
                        "height": height,
                        "dual_seam": frozen_row["dual_seam"],
                        "distinct_vertices": metrics["distinct_vertices"],
                        "partition_error": metrics["partition_error"],
                    }
                )
                + "\n"
            )
            event_handle.flush()
            if out is not None:
                print(
                    f"[progress] row=({n},{u}) k={frequency} H={height} seam={frozen_row['dual_seam']}",
                    file=out,
                    flush=True,
                )
    metadata["status"] = "complete"
    checkpoint_path.write_text(json.dumps(metadata, indent=2, sort_keys=True) + "\n")
    summary_path.write_text(
        "\n".join(
            [
                "# SZA Seam-Conditioned Canonical-Cube Aggregation",
                "",
                "Date: 2026-08-09  ",
                "Status: completed finite probe outcome; no interpretation",
                "",
                f"- frozen strata: `{metadata['strata']}`",
                f"- completed strata: `{metadata['completed_strata']}`",
                f"- partition failures: `{metadata['partition_failures']}`",
                f"- records: `{output_path}`",
                f"- events: `{event_path}`",
                f"- checkpoint: `{checkpoint_path}`",
                f"- log: `{log_path}`",
                f"- command: `{command}`",
                f"- detached session: `{session_name}`",
            ]
        )
        + "\n"
    )
    if out is not None:
        print(
            f"[done] strata={metadata['completed_strata']} failures={metadata['partition_failures']}",
            file=out,
            flush=True,
        )
    return metadata


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--bridges", type=Path, required=True)
    parser.add_argument("--strata", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    args = parser.parse_args()
    run_probe(
        bridge_path=args.bridges,
        strata_path=args.strata,
        output_prefix=args.output_prefix,
        session_name=args.session_name,
        log_path=args.log_path,
        command=" ".join(sys.argv),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
