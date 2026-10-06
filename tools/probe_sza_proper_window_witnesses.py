#!/usr/bin/env python3
"""Find individual proper-window rejection witnesses for adaptive survivors."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections.abc import Sequence
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_sza_adaptive_windows import compose_block, parse_arcs
from tools.probe_sza_crt_amplitude import ReturnArc, minimum_gate

FIELDS = (
    "input_ordinal",
    "n",
    "u",
    "top_rank",
    "entrance_index",
    "entrance",
    "witness_covered",
    "backward_radius",
    "forward_radius",
    "window_arc_count",
    "modulus",
    "gate_status",
    "gate",
)


def proper_window_witnesses(arcs: Sequence[ReturnArc], cap: int) -> tuple[dict[str, object], ...]:
    """Return the frozen first empty individual proper window per entrance."""
    if len(arcs) < 4:
        raise ValueError("proper witness audit requires top rank at least four")
    audits: list[dict[str, object]] = []
    rank = len(arcs)
    for entrance_index in range(rank):
        choices: list[tuple[int, int, int, int, dict[str, object]]] = []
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
                gate = minimum_gate((forward, backward), 0, cap)
                if int(gate["a2"]["count"]) == 0:
                    choices.append(
                        (
                            backward_radius + forward_radius,
                            backward_radius,
                            forward_radius,
                            backward.ternary * forward.dyadic,
                            gate,
                        )
                    )
        if choices:
            width, backward_radius, forward_radius, modulus, gate = min(
                choices,
                key=lambda choice: (choice[0], choice[1], choice[2]),
            )
            audits.append(
                {
                    "entrance_index": entrance_index,
                    "entrance": arcs[entrance_index].start,
                    "witness_covered": True,
                    "backward_radius": backward_radius,
                    "forward_radius": forward_radius,
                    "window_arc_count": width,
                    "modulus": modulus,
                    "gate_status": gate["status"],
                    "gate": gate,
                }
            )
        else:
            audits.append(
                {
                    "entrance_index": entrance_index,
                    "entrance": arcs[entrance_index].start,
                    "witness_covered": False,
                    "backward_radius": None,
                    "forward_radius": None,
                    "window_arc_count": None,
                    "modulus": None,
                    "gate_status": "all_proper_windows_nonempty",
                    "gate": None,
                }
            )
    return tuple(audits)


def _json(value: object) -> str:
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def _write_state(metadata: dict[str, object], checkpoint_path: Path, summary_path: Path) -> None:
    """Persist current counters and a readable partial summary."""
    temporary = checkpoint_path.with_suffix(checkpoint_path.suffix + ".tmp")
    temporary.write_text(
        json.dumps(metadata, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    temporary.replace(checkpoint_path)
    status = "complete" if metadata["status"] == "complete" else "running / partial"
    summary_path.write_text(
        "\n".join(
            [
                "# SZA Targeted Proper-Window Witness Audit",
                "",
                "Date: 2026-08-09  ",
                f"Status: {status}",
                "",
                f"- target objects: `{metadata['target_objects']}`",
                f"- processed objects: `{metadata['processed_objects']}`",
                f"- witness-covered objects: `{metadata['covered_objects']}`",
                f"- uncovered possible minima: `{metadata['uncovered_entrances']}`",
                f"- witness table: `{metadata['witness_path']}`",
                f"- checkpoint: `{metadata['checkpoint_path']}`",
                f"- log: `{metadata['log_path']}`",
                f"- command: `{metadata['command']}`",
                f"- detached session: `{metadata['session_name']}`",
                "",
                "Each coverage row is one empty individual proper window;",
                "candidate classes from different windows were not intersected.",
            ]
        )
        + "\n",
        encoding="utf-8",
    )


def run_probe(  # noqa: C901
    *,
    first_stage_path: Path,
    adaptive_path: Path,
    output_prefix: Path,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO | None = None,
) -> dict[str, object]:
    """Run the targeted four-object witness audit with streamed rows."""
    witness_path = output_prefix.with_name(output_prefix.name + "_witnesses.csv")
    checkpoint_path = output_prefix.with_name(output_prefix.name + "_checkpoint.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (witness_path, checkpoint_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite existing output: {path}")
    targets: dict[int, dict[str, str]] = {}
    with adaptive_path.open(newline="", encoding="utf-8") as handle:
        for record in csv.DictReader(handle):
            if int(record["adaptive_survivor"]):
                targets[int(record["input_ordinal"])] = record
    if not targets:
        raise ValueError("adaptive table contains no survivors")
    source_records: dict[int, dict[str, str]] = {}
    with first_stage_path.open(newline="", encoding="utf-8") as handle:
        for record in csv.DictReader(handle):
            ordinal = int(record["ordinal"])
            if ordinal in targets:
                source_records[ordinal] = record
    if source_records.keys() != targets.keys():
        raise ArithmeticError("failed to join every adaptive survivor to first-stage arcs")

    metadata: dict[str, object] = {
        "date": "2026-08-09",
        "status": "running",
        "first_stage_path": str(first_stage_path),
        "adaptive_path": str(adaptive_path),
        "target_objects": len(targets),
        "processed_objects": 0,
        "covered_objects": 0,
        "uncovered_entrances": 0,
        "witness_path": str(witness_path),
        "checkpoint_path": str(checkpoint_path),
        "summary_path": str(summary_path),
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
    }
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    _write_state(metadata, checkpoint_path, summary_path)
    with witness_path.open("w", newline="", encoding="utf-8") as witness_handle:
        writer = csv.DictWriter(witness_handle, fieldnames=FIELDS)
        writer.writeheader()
        witness_handle.flush()
        for ordinal in sorted(targets):
            record = source_records[ordinal]
            arcs = parse_arcs(record["arcs"])
            audits = proper_window_witnesses(arcs, int(record["cap_floor"]))
            covered = all(bool(audit["witness_covered"]) for audit in audits)
            metadata["covered_objects"] = int(metadata["covered_objects"]) + int(covered)
            metadata["uncovered_entrances"] = int(metadata["uncovered_entrances"]) + sum(
                not bool(audit["witness_covered"]) for audit in audits
            )
            for audit in audits:
                writer.writerow(
                    {
                        "input_ordinal": ordinal,
                        "n": record["n"],
                        "u": record["u"],
                        "top_rank": len(arcs),
                        "entrance_index": audit["entrance_index"],
                        "entrance": audit["entrance"],
                        "witness_covered": int(bool(audit["witness_covered"])),
                        "backward_radius": audit["backward_radius"],
                        "forward_radius": audit["forward_radius"],
                        "window_arc_count": audit["window_arc_count"],
                        "modulus": audit["modulus"],
                        "gate_status": audit["gate_status"],
                        "gate": _json(audit["gate"]),
                    }
                )
            witness_handle.flush()
            metadata["processed_objects"] = int(metadata["processed_objects"]) + 1
            _write_state(metadata, checkpoint_path, summary_path)
            if out is not None:
                print(
                    f"[progress] ordinal={ordinal} rank={len(arcs)} "
                    f"covered={int(covered)} uncovered={sum(not bool(a['witness_covered']) for a in audits)}",
                    file=out,
                    flush=True,
                )
    metadata["status"] = "complete"
    _write_state(metadata, checkpoint_path, summary_path)
    if out is not None:
        print(
            f"[complete] objects={metadata['target_objects']} covered={metadata['covered_objects']} "
            f"uncovered_entrances={metadata['uncovered_entrances']}",
            file=out,
            flush=True,
        )
    return metadata


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--first-stage", required=True, type=Path)
    parser.add_argument("--adaptive", required=True, type=Path)
    parser.add_argument("--output-prefix", required=True, type=Path)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", required=True, type=Path)
    parser.add_argument("--command", required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    run_probe(
        first_stage_path=args.first_stage,
        adaptive_path=args.adaptive,
        output_prefix=args.output_prefix,
        session_name=args.session_name,
        log_path=args.log_path,
        command=args.command,
        out=sys.stdout,
    )


if __name__ == "__main__":
    main()
