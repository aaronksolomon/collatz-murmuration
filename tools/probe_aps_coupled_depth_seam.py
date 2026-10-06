#!/usr/bin/env python3
"""Solve prescribed APS seams directly on the coupled parent-depth domain.

Unlike the earlier staged gate probe, this tool asks the exact inverse-top
problem first and splits the finite search by child height.  This enforces one
parent path throughout while turning a monolithic timeout into auditable
SAT/UNSAT/UNKNOWN height slices.  Every slice is flushed before the next one.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any, Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import z3

from tools.probe_aps_prescribed_unit_seam import (
    build_gate_problem,
    primitive_seam_templates,
    solve_gate_with_heartbeat,
    validate_model,
)
from tools.probe_oac_variational_bottom_shapes import row_denominator

OUTCOME_FIELDS = [
    "u",
    "z",
    "n",
    "denominator",
    "template_index",
    "rotation",
    "sign",
    "delta",
    "child_height",
    "parent_height",
    "status",
    "elapsed_seconds",
    "reason_unknown",
    "q",
    "top_mask",
    "top_set",
    "child_bridge",
]


@dataclass(frozen=True)
class HeightOutcome:
    """One exact or explicitly inconclusive coupled height slice."""

    status: str
    elapsed: float
    reason: str
    model_data: dict[str, object]


def evaluate_coupled_height(
    *,
    u: int,
    z: int,
    delta: Sequence[int],
    child_height: int,
    timeout_seconds: float,
    heartbeat_seconds: float,
    heartbeat: Any,
) -> HeightOutcome:
    """Check one fixed-height slice of the exact coupled inverse-top problem."""
    if not 0 <= child_height <= z:
        raise ValueError("child height must lie in [0,z]")
    problem = build_gate_problem(
        u=u,
        z=z,
        delta=delta,
        gate="inverse_top",
        timeout_seconds=timeout_seconds,
    )
    if problem.height is None:
        raise AssertionError("inverse-top problem did not expose child height")
    problem.solver.add(problem.height == child_height)
    result, elapsed, reason = solve_gate_with_heartbeat(
        problem,
        heartbeat_seconds=heartbeat_seconds,
        heartbeat=heartbeat,
    )
    model_data: dict[str, object] = {"q": (), "top_mask": (), "top_set": (), "bridge": (), "height": ""}
    if result == z3.sat:
        model_data = validate_model(
            problem=problem,
            model=problem.solver.model(),
            u=u,
            z=z,
            delta=delta,
            gate="inverse_top",
        )
        if model_data["height"] != child_height:
            raise ArithmeticError("validated model escaped its fixed-height slice")
    return HeightOutcome(status=str(result), elapsed=elapsed, reason=reason, model_data=model_data)


def _write_checkpoint(path: Path, payload: dict[str, object]) -> None:
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def _write_summary(path: Path, status: str, counters: dict[str, int], args: argparse.Namespace) -> None:
    lines = [
        "# APS Direct Coupled Parent-Depth Seam Probe",
        "",
        f"Status: {status}",
        "",
        "Each row is an exact fixed-height inverse-top SMT check. `UNKNOWN` is inconclusive.",
        "",
        f"- target row: `{args.row}`",
        f"- template indices: `{args.template_indices or 'all'}`",
        f"- child heights: `{args.child_heights or 'all 0..z'}`",
        f"- timeout per height: `{args.solver_timeout_seconds}` seconds",
        f"- templates completed: `{counters['templates']}`",
        f"- height slices completed: `{counters['slices']}`",
        f"- SAT slices: `{counters['sat']}`",
        f"- UNSAT slices: `{counters['unsat']}`",
        f"- UNKNOWN slices: `{counters['unknown']}`",
        f"- coupled adversaries found: `{counters['adversaries']}`",
        f"- outcomes: `{args.output_prefix}_outcomes.csv`",
        f"- events: `{args.output_prefix}_events.jsonl`",
        f"- checkpoint: `{args.output_prefix}_checkpoint.json`",
        f"- session: `{args.session_name or 'not supplied'}`",
        f"- log: `{args.log_path or 'not supplied'}`",
    ]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _selected_templates(u: int, indices: Sequence[int]) -> tuple[tuple[int, object], ...]:
    templates = primitive_seam_templates(u)
    if not indices:
        return tuple(enumerate(templates, start=1))
    selected = []
    for index in indices:
        if not 1 <= index <= len(templates):
            raise ValueError(f"template index {index} outside 1..{len(templates)}")
        selected.append((index, templates[index - 1]))
    return tuple(selected)


def run_probe(args: argparse.Namespace, *, out: TextIO | None = sys.stdout) -> dict[str, int]:  # noqa: C901
    """Run selected template/height slices with durable progress artifacts."""
    u, z = args.row
    denominator = row_denominator(u, z)
    selected = _selected_templates(u, args.template_indices)
    heights = tuple(args.child_heights) if args.child_heights else tuple(range(z + 1))
    if any(not 0 <= height <= z for height in heights):
        raise ValueError("every child height must lie in [0,z]")
    prefix = Path(args.output_prefix)
    prefix.parent.mkdir(parents=True, exist_ok=True)
    outcomes_path = Path(f"{prefix}_outcomes.csv")
    events_path = Path(f"{prefix}_events.jsonl")
    checkpoint_path = Path(f"{prefix}_checkpoint.json")
    summary_path = Path(f"{prefix}_summary.md")
    counters = {"templates": 0, "slices": 0, "sat": 0, "unsat": 0, "unknown": 0, "adversaries": 0}
    metadata: dict[str, object] = {
        "status": "running",
        "date": date.today().isoformat(),
        "row": args.row,
        "template_indices": [index for index, _ in selected],
        "child_heights": heights,
        "solver_timeout_seconds": args.solver_timeout_seconds,
        "counters": counters,
        "current": None,
    }
    _write_checkpoint(checkpoint_path, metadata)
    _write_summary(summary_path, "running", counters, args)

    with (
        outcomes_path.open("w", newline="", encoding="utf-8") as outcome_handle,
        events_path.open("w", encoding="utf-8") as event_handle,
    ):
        writer = csv.DictWriter(outcome_handle, fieldnames=OUTCOME_FIELDS)
        writer.writeheader()
        outcome_handle.flush()
        event_handle.write(json.dumps({"event": "start", "date": date.today().isoformat()}) + "\n")
        event_handle.flush()
        for template_index, template in selected:
            template_sat = False
            for child_height in heights:
                metadata["current"] = {
                    "template_index": template_index,
                    "rotation": template.rotation,
                    "sign": template.sign,
                    "child_height": child_height,
                }
                _write_checkpoint(checkpoint_path, metadata)

                def heartbeat(elapsed: float) -> None:
                    metadata["elapsed_current_slice"] = elapsed
                    _write_checkpoint(checkpoint_path, metadata)
                    if out is not None:
                        print(
                            f"[heartbeat] row=({u},{z}) template={template_index} "
                            f"height={child_height} elapsed={elapsed:.1f}s",
                            file=out,
                            flush=True,
                        )

                evaluation = evaluate_coupled_height(
                    u=u,
                    z=z,
                    delta=template.delta,
                    child_height=child_height,
                    timeout_seconds=args.solver_timeout_seconds,
                    heartbeat_seconds=args.heartbeat_seconds,
                    heartbeat=heartbeat,
                )
                counters["slices"] += 1
                counters[evaluation.status] += 1
                template_sat = evaluation.status == "sat"
                counters["adversaries"] += int(template_sat)
                record = {
                    "u": u,
                    "z": z,
                    "n": u + z,
                    "denominator": denominator,
                    "template_index": template_index,
                    "rotation": template.rotation,
                    "sign": template.sign,
                    "delta": json.dumps(template.delta),
                    "child_height": child_height,
                    "parent_height": child_height + 1,
                    "status": evaluation.status,
                    "elapsed_seconds": f"{evaluation.elapsed:.6f}",
                    "reason_unknown": evaluation.reason,
                    "q": json.dumps(evaluation.model_data["q"]),
                    "top_mask": json.dumps(evaluation.model_data["top_mask"]),
                    "top_set": json.dumps(evaluation.model_data["top_set"]),
                    "child_bridge": json.dumps(evaluation.model_data["bridge"]),
                }
                writer.writerow(record)
                outcome_handle.flush()
                event_handle.write(json.dumps({"event": "height_outcome", **record}) + "\n")
                event_handle.flush()
                metadata["counters"] = counters
                _write_checkpoint(checkpoint_path, metadata)
                _write_summary(summary_path, "running", counters, args)
                if out is not None:
                    print(
                        f"[slice] row=({u},{z}) template={template_index} height={child_height} "
                        f"status={evaluation.status} elapsed={evaluation.elapsed:.3f}s",
                        file=out,
                        flush=True,
                    )
                if template_sat and not args.continue_after_sat:
                    break
            counters["templates"] += 1
            event_handle.write(
                json.dumps(
                    {
                        "event": "template_complete",
                        "template_index": template_index,
                        "rotation": template.rotation,
                        "sign": template.sign,
                        "adversary_found": template_sat,
                    }
                )
                + "\n"
            )
            event_handle.flush()

    metadata["status"] = "completed"
    metadata["current"] = None
    metadata["counters"] = counters
    _write_checkpoint(checkpoint_path, metadata)
    _write_summary(summary_path, "completed", counters, args)
    if out is not None:
        print(f"[done] counters={counters}", file=out, flush=True)
    return counters


def parse_row(value: str) -> tuple[int, int]:
    try:
        u_text, z_text = value.split(",", maxsplit=1)
        u, z = int(u_text), int(z_text)
    except (TypeError, ValueError) as error:
        raise argparse.ArgumentTypeError("row must have form u,z") from error
    if u < 6 or not 0 < z < u or math.gcd(u, z) != 1 or row_denominator(u, z) <= 1:
        raise argparse.ArgumentTypeError("row must be coprime with u>=6, 0<z<u, and D>1")
    return u, z


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, required=True)
    parser.add_argument("--template-index", dest="template_indices", action="append", type=int, default=[])
    parser.add_argument("--child-height", dest="child_heights", action="append", type=int, default=[])
    parser.add_argument("--solver-timeout-seconds", type=float, default=2.0)
    parser.add_argument("--heartbeat-seconds", type=float, default=1.0)
    parser.add_argument("--continue-after-sat", action="store_true")
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--session-name", default="")
    parser.add_argument("--log-path", type=Path)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if args.solver_timeout_seconds <= 0 or args.heartbeat_seconds <= 0:
        raise SystemExit("timeouts and heartbeat intervals must be positive")
    run_probe(args)


if __name__ == "__main__":
    main()
