#!/usr/bin/env python3
"""Exhaust legal inverse-top lifts for the APS global phase minimax score.

For each legal pair ``(K,J)`` this probe forms the actual nearest residual
``q^snap(K)`` and collision source ``c=e^J+2q^snap(K)``.  Its objective is

    max_t |cent_D Char_{a,t}(c)| / D.

This is the phase-uniform objective selected after the rooted-defect proxy
failed on the ``u<=12`` panel.  The scan is exact.  It transports all phase
characters from one rooted character using the transfer recurrence, reducing
each lift from quadratic to linear work in ``u``.

Improving candidates, per-row top lists, counters, arguments, and checkpoints
are flushed throughout.  An interrupted run remains interpretable.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from datetime import date
from fractions import Fraction
from pathlib import Path
from typing import Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_aps_pseudocycles import nearest_integer, transfer_character
from tools.probe_aps_snap_lift_collisions import (
    centered_residue,
    coprime_positive_rows,
    iter_legal_inverse_top_pairs,
)
from tools.probe_oac_variational_bottom_shapes import lower_mechanical_increments

TARGET_SCORE = Fraction(150688, 871429)

CANDIDATE_FIELDS = [
    "n",
    "u",
    "z",
    "denominator",
    "lift_index",
    "parent_bridge",
    "child_bridge",
    "top_set",
    "snap_residual",
    "snap_residual_rank",
    "collision_source",
    "collision_source_rank",
    "phase_centered_defects",
    "root_absolute_defect",
    "maximum_phase_absolute_defect",
    "global_minimax_score",
    "beats_u12_floor",
    "exact_collision",
]

ROW_FIELDS = [
    "n",
    "u",
    "z",
    "denominator",
    "legal_bridges",
    "legal_inverse_top_lifts",
    "exact_collisions",
    "beats_u12_floor",
    "minimum_global_minimax_score",
    "minimum_maximum_phase_absolute_defect",
    "minimizer_parent_bridge",
    "minimizer_top_set",
    "minimizer_snap_residual_rank",
    "minimizer_collision_source_rank",
]


def parse_fraction(value: str) -> Fraction:
    try:
        result = Fraction(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise argparse.ArgumentTypeError("expected an integer or rational fraction") from exc
    if result < 0:
        raise argparse.ArgumentTypeError("score threshold must be nonnegative")
    return result


def all_transfer_characters(source: Sequence[int], increments: Sequence[int], denominator: int) -> tuple[int, ...]:
    """Compute every rooted transfer character by exact recurrence."""
    if len(source) != len(increments) or not source:
        raise ValueError("source and increments must have equal positive length")
    values = [transfer_character(source, increments, 0)]
    for phase in range(len(source) - 1):
        numerator = 3 * values[-1] + denominator * source[phase]
        divisor = 1 << (increments[phase] + 1)
        quotient, remainder = divmod(numerator, divisor)
        if remainder:
            raise ArithmeticError("phase-character transport lost integrality")
        values.append(quotient)
    closing_numerator = 3 * values[-1] + denominator * source[-1]
    closing_divisor = 1 << (increments[-1] + 1)
    if closing_numerator != closing_divisor * values[0]:
        raise ArithmeticError("phase-character transport failed cyclic closure")
    return tuple(values)


def snap_residual(child: tuple[int, ...], *, increments: Sequence[int], denominator: int) -> tuple[int, ...]:
    """Return the actual APS-R1 nearest residual in linear phase time."""
    u = len(increments)
    height = max(child)
    source = tuple(1 << (height - child[phase]) for phase in range(u))
    characters = all_transfer_characters(source, increments, denominator)
    shadow = tuple(nearest_integer(Fraction(value, denominator)) for value in characters)
    return tuple(
        (1 << (increments[phase] + 1)) * shadow[(phase + 1) % u] - 3 * shadow[phase] - source[phase]
        for phase in range(u)
    )


def candidate_record(
    parent: tuple[int, ...],
    child: tuple[int, ...],
    top_set: tuple[int, ...],
    *,
    u: int,
    z: int,
    denominator: int,
    lift_index: int,
    target_score: Fraction,
) -> dict[str, object]:
    increments = lower_mechanical_increments(u, z)
    residual = snap_residual(child, increments=increments, denominator=denominator)
    indicator = tuple(int(phase in top_set) for phase in range(u))
    source = tuple(indicator[phase] + 2 * residual[phase] for phase in range(u))
    characters = all_transfer_characters(source, increments, denominator)
    centered = tuple(centered_residue(value, denominator) for value in characters)
    maximum_abs = max(abs(value) for value in centered)
    score = Fraction(maximum_abs, denominator)
    return {
        "n": u + z,
        "u": u,
        "z": z,
        "denominator": denominator,
        "lift_index": lift_index,
        "parent_bridge": json.dumps(parent),
        "child_bridge": json.dumps(child),
        "top_set": json.dumps(top_set),
        "snap_residual": json.dumps(residual),
        "snap_residual_rank": sum(value != 0 for value in residual),
        "collision_source": json.dumps(source),
        "collision_source_rank": sum(value != 0 for value in source),
        "phase_centered_defects": json.dumps(centered),
        "root_absolute_defect": abs(centered[0]),
        "maximum_phase_absolute_defect": maximum_abs,
        "global_minimax_score": str(score),
        "beats_u12_floor": int(score < target_score),
        "exact_collision": int(maximum_abs == 0),
    }


def candidate_key(record: dict[str, object]) -> tuple[Fraction, int, int, int, str]:
    """Minimize phase score, then prefer dense adversarial candidates."""
    return (
        Fraction(str(record["global_minimax_score"])),
        int(record["maximum_phase_absolute_defect"]),
        -int(record["collision_source_rank"]),
        -int(record["snap_residual_rank"]),
        str(record["parent_bridge"]),
    )


def update_top(candidates: list[dict[str, object]], record: dict[str, object], maximum_size: int) -> bool:
    """Insert a record into an exact bounded top list; return membership."""
    candidates.append(record)
    candidates.sort(key=candidate_key)
    del candidates[maximum_size:]
    return record in candidates


def _write_checkpoint(
    path: Path,
    *,
    status: str,
    row: tuple[int, int] | None,
    counters: dict[str, int],
    row_top: Sequence[dict[str, object]],
    global_best: dict[str, object] | None,
) -> None:
    path.write_text(
        json.dumps(
            {
                "status": status,
                "row": row,
                "counters": counters,
                "row_top": row_top,
                "global_best": global_best,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )


def scan_row(
    *,
    u: int,
    z: int,
    denominator: int,
    target_score: Fraction,
    top_k: int,
    candidate_writer: csv.DictWriter,
    candidate_handle: TextIO,
    event_handle: TextIO,
    checkpoint_path: Path,
    checkpoint_interval: int,
    heartbeat_seconds: float,
    totals: dict[str, int],
    global_best: dict[str, object] | None,
    out: TextIO | None,
) -> tuple[dict[str, object], dict[str, object] | None]:
    lifts = exact = beats = 0
    row_top: list[dict[str, object]] = []
    row_best: dict[str, object] | None = None
    last_heartbeat = time.monotonic()
    for lift_index, (parent, child, top_set) in enumerate(iter_legal_inverse_top_pairs(u, z), start=1):
        record = candidate_record(
            parent,
            child,
            top_set,
            u=u,
            z=z,
            denominator=denominator,
            lift_index=lift_index,
            target_score=target_score,
        )
        lifts += 1
        exact += int(record["exact_collision"])
        beats += int(record["beats_u12_floor"])
        entered_top = update_top(row_top, record, top_k)
        if row_best is None or candidate_key(record) < candidate_key(row_best):
            row_best = record
            event_handle.write(json.dumps({"event": "row_best", **record}) + "\n")
            event_handle.flush()
        if global_best is None or candidate_key(record) < candidate_key(global_best):
            global_best = record
            event_handle.write(json.dumps({"event": "global_best", **record}) + "\n")
            event_handle.flush()
        if int(record["exact_collision"]):
            event_handle.write(json.dumps({"event": "exact_collision", **record}) + "\n")
            event_handle.flush()
        elif entered_top and int(record["beats_u12_floor"]):
            event_handle.write(json.dumps({"event": "threshold_candidate", **record}) + "\n")
            event_handle.flush()
        if lifts % checkpoint_interval == 0:
            _write_checkpoint(
                checkpoint_path,
                status="running",
                row=(u, z),
                counters={**totals, "current_row_lifts": lifts, "current_row_beats": beats},
                row_top=row_top,
                global_best=global_best,
            )
        now = time.monotonic()
        if out is not None and now - last_heartbeat >= heartbeat_seconds:
            print(
                f"[heartbeat] row=({u},{z}) lifts={lifts} beats={beats} exact={exact} "
                f"best={'' if row_best is None else row_best['global_minimax_score']}",
                file=out,
                flush=True,
            )
            last_heartbeat = now
    for rank, record in enumerate(row_top, start=1):
        candidate_writer.writerow({**record, "lift_index": record["lift_index"]})
        event_handle.write(json.dumps({"event": "row_top", "rank": rank, **record}) + "\n")
    candidate_handle.flush()
    event_handle.flush()
    if row_best is None:
        raise ArithmeticError("positive row unexpectedly had no nonzero legal bridges")
    return (
        {
            "n": u + z,
            "u": u,
            "z": z,
            "denominator": denominator,
            "legal_bridges": lifts + 1,
            "legal_inverse_top_lifts": lifts,
            "exact_collisions": exact,
            "beats_u12_floor": beats,
            "minimum_global_minimax_score": row_best["global_minimax_score"],
            "minimum_maximum_phase_absolute_defect": row_best["maximum_phase_absolute_defect"],
            "minimizer_parent_bridge": row_best["parent_bridge"],
            "minimizer_top_set": row_best["top_set"],
            "minimizer_snap_residual_rank": row_best["snap_residual_rank"],
            "minimizer_collision_source_rank": row_best["collision_source_rank"],
        },
        global_best,
    )


def _write_summary(
    path: Path,
    *,
    args: argparse.Namespace,
    totals: dict[str, int],
    status: str,
    global_best: dict[str, object] | None,
) -> None:
    session_name = args.session_name or "not supplied"
    log_path = str(args.log_path) if args.log_path else "not supplied"
    lines = [
        "# APS Global Phase Minimax Probe",
        "",
        f"Status: {status}",
        "",
        f"- exact coprime positive rows with $u$ in `[{args.min_u}, {args.max_u}]`",
        f"- comparison floor: `{args.target_score}`",
        f"- rows completed: `{totals['rows']}`",
        f"- legal bridges counted: `{totals['bridges']}`",
        f"- legal inverse-top lifts checked: `{totals['lifts']}`",
        f"- candidates beating comparison floor: `{totals['beats']}`",
        f"- exact collisions: `{totals['exact']}`",
        f"- per-row top candidates: `{args.output_prefix}_candidates.csv`",
        f"- row summaries: `{args.output_prefix}_rows.csv`",
        f"- streaming events: `{args.output_prefix}_events.jsonl`",
        f"- live checkpoint: `{args.output_prefix}_checkpoint.json`",
        f"- detached session: `{session_name}`",
        f"- combined log: `{log_path}`",
        f"- status check: `screen -ls | rg {session_name}`",
        "",
        "The objective is the maximum normalized centered character defect",
        "over every temporal root. The scan is exact on the displayed panel.",
    ]
    if global_best is not None:
        lines.extend(
            [
                "",
                "## Current Global Minimizer",
                "",
                f"- row/lift: `({global_best['u']},{global_best['z']})/{global_best['lift_index']}`",
                f"- score: `{global_best['global_minimax_score']}`",
                f"- maximum absolute phase defect: `{global_best['maximum_phase_absolute_defect']}`",
                f"- parent: `{global_best['parent_bridge']}`",
                f"- top set: `{global_best['top_set']}`",
            ]
        )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def build_arg_parser() -> argparse.ArgumentParser:
    today = date.today().isoformat().replace("-", "")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-u", type=int, default=13)
    parser.add_argument("--max-u", type=int, default=14)
    parser.add_argument("--target-score", type=parse_fraction, default=TARGET_SCORE)
    parser.add_argument("--top-k", type=int, default=20)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--checkpoint-interval", type=int, default=1000)
    parser.add_argument("--session-name", default="")
    parser.add_argument("--log-path", type=Path)
    parser.add_argument(
        "--output-prefix",
        type=Path,
        default=Path(f"working_data/adversarial_pseudocycle/aps_global_minimax_{today}_u13_u14"),
    )
    return parser


def run_probe(args: argparse.Namespace, out: TextIO | None) -> dict[str, int]:
    if args.min_u < 2 or args.min_u > args.max_u:
        raise ValueError("require 2 <= min-u <= max-u")
    if args.top_k < 1 or args.checkpoint_interval < 1:
        raise ValueError("top-k and checkpoint interval must be positive")
    prefix = args.output_prefix
    prefix.parent.mkdir(parents=True, exist_ok=True)
    paths = {
        "candidates": Path(f"{prefix}_candidates.csv"),
        "rows": Path(f"{prefix}_rows.csv"),
        "events": Path(f"{prefix}_events.jsonl"),
        "checkpoint": Path(f"{prefix}_checkpoint.json"),
        "summary": Path(f"{prefix}_summary.md"),
    }
    totals = {"rows": 0, "bridges": 0, "lifts": 0, "beats": 0, "exact": 0}
    global_best: dict[str, object] | None = None
    _write_summary(paths["summary"], args=args, totals=totals, status="running", global_best=global_best)
    _write_checkpoint(
        paths["checkpoint"],
        status="running",
        row=None,
        counters=totals,
        row_top=(),
        global_best=global_best,
    )
    with (
        paths["candidates"].open("w", newline="", encoding="utf-8") as candidate_handle,
        paths["rows"].open("w", newline="", encoding="utf-8") as row_handle,
        paths["events"].open("w", encoding="utf-8") as event_handle,
    ):
        candidate_writer = csv.DictWriter(candidate_handle, fieldnames=CANDIDATE_FIELDS)
        row_writer = csv.DictWriter(row_handle, fieldnames=ROW_FIELDS)
        candidate_writer.writeheader()
        row_writer.writeheader()
        event_handle.write(json.dumps({"event": "start", "arguments": vars(args)}, default=str) + "\n")
        for handle in (candidate_handle, row_handle, event_handle):
            handle.flush()
        for u, z, denominator in coprime_positive_rows(args.min_u, args.max_u):
            row, global_best = scan_row(
                u=u,
                z=z,
                denominator=denominator,
                target_score=args.target_score,
                top_k=args.top_k,
                candidate_writer=candidate_writer,
                candidate_handle=candidate_handle,
                event_handle=event_handle,
                checkpoint_path=paths["checkpoint"],
                checkpoint_interval=args.checkpoint_interval,
                heartbeat_seconds=args.heartbeat_seconds,
                totals=totals,
                global_best=global_best,
                out=out,
            )
            row_writer.writerow(row)
            row_handle.flush()
            totals["rows"] += 1
            totals["bridges"] += int(row["legal_bridges"])
            totals["lifts"] += int(row["legal_inverse_top_lifts"])
            totals["beats"] += int(row["beats_u12_floor"])
            totals["exact"] += int(row["exact_collisions"])
            event_handle.write(json.dumps({"event": "row_complete", **row}) + "\n")
            event_handle.flush()
            _write_checkpoint(
                paths["checkpoint"],
                status="running",
                row=(u, z),
                counters=totals,
                row_top=(),
                global_best=global_best,
            )
            _write_summary(paths["summary"], args=args, totals=totals, status="running", global_best=global_best)
            if out is not None:
                print(
                    f"[row] ({u},{z}) lifts={row['legal_inverse_top_lifts']} "
                    f"beats={row['beats_u12_floor']} best={row['minimum_global_minimax_score']}",
                    file=out,
                    flush=True,
                )
    _write_checkpoint(
        paths["checkpoint"],
        status="completed",
        row=None,
        counters=totals,
        row_top=(),
        global_best=global_best,
    )
    _write_summary(paths["summary"], args=args, totals=totals, status="completed", global_best=global_best)
    if out is not None:
        print(f"[completed] {totals}", file=out, flush=True)
    return totals


def main() -> None:
    run_probe(build_arg_parser().parse_args(), out=sys.stdout)


if __name__ == "__main__":
    main()
