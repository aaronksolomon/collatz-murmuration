#!/usr/bin/env python3
"""Exhaust direct APS child/top quantizer mismatch on cycle-facing rows.

For every legal inverse-top lift ``(K,J)``, compute

    Delta q = q^snap(K) - q^par(e^J).

The exact parent condition is ``Delta q = 0``.  The probe searches
adversarially for minimum mismatch support, longest cyclic zero interval,
small coefficient norm, and mismatch localization at top walls while writing
every lift, improving candidates, row totals, and checkpoints durably.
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

from tools.probe_aps_global_minimax import all_transfer_characters
from tools.probe_aps_pseudocycles import nearest_integer, two_adic_valuation
from tools.probe_aps_snap_lift_collisions import iter_legal_inverse_top_pairs
from tools.probe_aps_top_mask_parity_atlas import (
    cycle_facing_rows,
    cyclic_components,
    longest_cyclic_zero_run,
    parity_quantizer,
)
from tools.probe_oac_variational_bottom_shapes import legal_gap_word, lower_mechanical_increments

LIFT_FIELDS = [
    "n",
    "u",
    "z",
    "denominator",
    "lift_index",
    "parent_bridge",
    "parent_height",
    "child_bridge",
    "child_height",
    "top_set",
    "top_size",
    "top_entrances",
    "top_exits",
    "snap_shadow",
    "snap_residual",
    "parity_state",
    "parity_state_component_count",
    "parity_state_positive_everywhere",
    "parity_residual",
    "quantizer_mismatch",
    "mismatch_support",
    "mismatch_support_size",
    "mismatch_norm_infinity",
    "longest_mismatch_zero_run",
    "mismatches_at_top_entrances",
    "mismatches_at_top_exits",
    "mismatch_context",
    "exact_quantizer_collision",
]

ROW_FIELDS = [
    "n",
    "u",
    "z",
    "denominator",
    "legal_inverse_top_lifts",
    "exact_quantizer_collisions",
    "minimum_mismatch_support",
    "maximum_zero_run_at_minimum_support",
    "minimum_mismatch_norm",
    "minimum_support_parent",
    "minimum_support_top_set",
    "minimum_support_mismatch",
]


def child_snap_data(
    child: Sequence[int], increments: Sequence[int], denominator: int
) -> tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]]:
    height = max(child)
    source = tuple(1 << (height - child[phase]) for phase in range(len(child)))
    characters = all_transfer_characters(source, increments, denominator)
    shadow = tuple(nearest_integer(Fraction(value, denominator)) for value in characters)
    residual = tuple(
        (1 << (increments[phase] + 1)) * shadow[(phase + 1) % len(child)] - 3 * shadow[phase] - source[phase]
        for phase in range(len(child))
    )
    valuation_gaps = tuple(
        two_adic_valuation(shadow[phase]) - (height - child[phase]) if shadow[phase] else None
        for phase in range(len(child))
    )
    return shadow, residual, valuation_gaps


def _wall_phases(mask: Sequence[int]) -> tuple[tuple[int, ...], tuple[int, ...]]:
    entrances = tuple(phase for phase in range(len(mask)) if mask[phase] == 0 and mask[(phase + 1) % len(mask)] == 1)
    exits = tuple(phase for phase in range(len(mask)) if mask[phase] == 1 and mask[(phase + 1) % len(mask)] == 0)
    return entrances, exits


def mismatch_record(
    parent: tuple[int, ...],
    child: tuple[int, ...],
    top_set: tuple[int, ...],
    *,
    u: int,
    z: int,
    denominator: int,
    lift_index: int,
    parity_cache: dict[tuple[int, ...], tuple[tuple[int, ...], tuple[int, ...]]],
) -> dict[str, object]:
    increments = lower_mechanical_increments(u, z)
    child_values = child[:-1]
    gaps = legal_gap_word(child, increments)
    shadow, snap_residual, valuation_gaps = child_snap_data(child_values, increments, denominator)
    mask = tuple(int(phase in top_set) for phase in range(u))
    cached = parity_cache.get(mask)
    if cached is None:
        _, parity_state, parity_residual = parity_quantizer(mask, increments, denominator)
        cached = (parity_state, parity_residual)
        parity_cache[mask] = cached
    parity_state, parity_residual = cached
    mismatch = tuple(snap_residual[phase] - parity_residual[phase] for phase in range(u))
    support = tuple(phase for phase, value in enumerate(mismatch) if value)
    entrances, exits = _wall_phases(mask)
    entrance_set = set(entrances)
    exit_set = set(exits)
    context = tuple(
        {
            "t": phase,
            "delta_q": mismatch[phase],
            "a": increments[phase],
            "g": gaps[phase],
            "depth": max(child_values) - child_values[phase],
            "valuation_gap": valuation_gaps[phase],
            "top": mask[phase],
            "top_entrance": int(phase in entrance_set),
            "top_exit": int(phase in exit_set),
        }
        for phase in support
    )
    return {
        "n": u + z,
        "u": u,
        "z": z,
        "denominator": denominator,
        "lift_index": lift_index,
        "parent_bridge": json.dumps(parent),
        "parent_height": max(parent),
        "child_bridge": json.dumps(child),
        "child_height": max(child_values),
        "top_set": json.dumps(top_set),
        "top_size": len(top_set),
        "top_entrances": json.dumps(entrances),
        "top_exits": json.dumps(exits),
        "snap_shadow": json.dumps(shadow),
        "snap_residual": json.dumps(snap_residual),
        "parity_state": json.dumps(parity_state),
        "parity_state_component_count": len(cyclic_components(parity_state)),
        "parity_state_positive_everywhere": int(all(value > 0 for value in parity_state)),
        "parity_residual": json.dumps(parity_residual),
        "quantizer_mismatch": json.dumps(mismatch),
        "mismatch_support": json.dumps(support),
        "mismatch_support_size": len(support),
        "mismatch_norm_infinity": max((abs(value) for value in mismatch), default=0),
        "longest_mismatch_zero_run": longest_cyclic_zero_run(mismatch),
        "mismatches_at_top_entrances": sum(phase in entrance_set for phase in support),
        "mismatches_at_top_exits": sum(phase in exit_set for phase in support),
        "mismatch_context": json.dumps(context),
        "exact_quantizer_collision": int(not support),
    }


def candidate_key(record: dict[str, object]) -> tuple[int, int, int, int, int, str]:
    """Prefer exact, sparse, seam-local, small-amplitude mismatch."""
    support = int(record["mismatch_support_size"])
    wall_mismatches = int(record["mismatches_at_top_entrances"]) + int(record["mismatches_at_top_exits"])
    return (
        int(not int(record["exact_quantizer_collision"])),
        support,
        -int(record["longest_mismatch_zero_run"]),
        int(record["mismatch_norm_infinity"]),
        -wall_mismatches,
        str(record["parent_bridge"]),
    )


def _write_checkpoint(
    path: Path,
    *,
    status: str,
    row: tuple[int, int] | None,
    counters: dict[str, int],
    global_top: Sequence[dict[str, object]],
) -> None:
    path.write_text(
        json.dumps({"status": status, "row": row, "counters": counters, "global_top": global_top}, indent=2) + "\n",
        encoding="utf-8",
    )


def _write_summary(
    path: Path,
    *,
    args: argparse.Namespace,
    status: str,
    counters: dict[str, int],
    global_top: Sequence[dict[str, object]],
) -> None:
    lines = [
        "# APS Direct Quantizer-Mismatch Census",
        "",
        f"Status: {status}",
        "",
        f"- exact row range: `$u\\in[{args.min_u},{args.max_u}]$`",
        "- row filter: `gcd(u,z)=1`, `D>1`, and `1/2<z/u<2/3`",
        f"- rows completed: `{counters['rows']}`",
        f"- legal inverse-top lifts: `{counters['lifts']}`",
        f"- exact quantizer collisions: `{counters['exact']}`",
        f"- minimum mismatch support: `{counters['minimum_support'] if counters['lifts'] else 'n/a'}`",
        f"- lifts CSV: `{args.output_prefix}_lifts.csv`",
        f"- adversarial candidates: `{args.output_prefix}_candidates.csv`",
        f"- rows CSV: `{args.output_prefix}_rows.csv`",
        f"- events: `{args.output_prefix}_events.jsonl`",
        f"- checkpoint: `{args.output_prefix}_checkpoint.json`",
        f"- session: `{args.session_name or 'not supplied'}`",
        f"- log: `{args.log_path or 'not supplied'}`",
        "",
        "## Global Adversarial Candidates",
        "",
        "```json",
        json.dumps(global_top, indent=2),
        "```",
        "",
        "This is an exact finite census on the stated rows.",
    ]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _bounded_top(
    records: Sequence[dict[str, object]], record: dict[str, object], maximum_size: int
) -> list[dict[str, object]]:
    by_parent = {str(item["parent_bridge"]): item for item in records}
    old = by_parent.get(str(record["parent_bridge"]))
    if old is None or candidate_key(record) < candidate_key(old):
        by_parent[str(record["parent_bridge"])] = record
    return sorted(by_parent.values(), key=candidate_key)[:maximum_size]


def _scan_row(
    *,
    u: int,
    z: int,
    denominator: int,
    args: argparse.Namespace,
    counters: dict[str, int],
    global_top: list[dict[str, object]],
    lift_writer: csv.DictWriter,
    lift_handle: TextIO,
    candidate_writer: csv.DictWriter,
    candidate_handle: TextIO,
    event_handle: TextIO,
    checkpoint_path: Path,
    out: TextIO | None,
) -> tuple[dict[str, object], list[dict[str, object]]]:
    parity_cache: dict[tuple[int, ...], tuple[tuple[int, ...], tuple[int, ...]]] = {}
    row_top: list[dict[str, object]] = []
    row_lifts = row_exact = 0
    row_minimum_norm: int | None = None
    last_heartbeat = time.monotonic()
    for lift_index, (parent, child, top_set) in enumerate(iter_legal_inverse_top_pairs(u, z), start=1):
        record = mismatch_record(
            parent,
            child,
            top_set,
            u=u,
            z=z,
            denominator=denominator,
            lift_index=lift_index,
            parity_cache=parity_cache,
        )
        lift_writer.writerow(record)
        row_lifts += 1
        counters["lifts"] += 1
        exact = int(record["exact_quantizer_collision"])
        row_exact += exact
        counters["exact"] += exact
        support = int(record["mismatch_support_size"])
        norm = int(record["mismatch_norm_infinity"])
        counters["minimum_support"] = min(counters["minimum_support"], support)
        row_minimum_norm = norm if row_minimum_norm is None else min(row_minimum_norm, norm)
        previous_row_best = row_top[0] if row_top else None
        previous_global_best = global_top[0] if global_top else None
        row_top = _bounded_top(row_top, record, args.top_k)
        global_top = _bounded_top(global_top, record, args.top_k)
        if row_top and (previous_row_best is None or candidate_key(row_top[0]) < candidate_key(previous_row_best)):
            event_handle.write(json.dumps({"event": "row_best", **record}) + "\n")
            event_handle.flush()
        if global_top and (
            previous_global_best is None or candidate_key(global_top[0]) < candidate_key(previous_global_best)
        ):
            event_handle.write(json.dumps({"event": "global_best", **record}) + "\n")
            event_handle.flush()
        if exact:
            event_handle.write(json.dumps({"event": "exact_quantizer_collision", **record}) + "\n")
            event_handle.flush()
        now = time.monotonic()
        if lift_index % args.checkpoint_interval == 0 or now - last_heartbeat >= args.heartbeat_seconds:
            lift_handle.flush()
            _write_checkpoint(
                checkpoint_path,
                status="running",
                row=(u, z),
                counters=counters,
                global_top=global_top,
            )
            if out is not None:
                print(
                    f"[heartbeat] row=({u},{z}) lifts={lift_index} total={counters['lifts']} "
                    f"min_support={counters['minimum_support']} exact={counters['exact']}",
                    file=out,
                    flush=True,
                )
            last_heartbeat = now
    for record in row_top:
        candidate_writer.writerow(record)
    candidate_handle.flush()
    best = row_top[0]
    row_record = {
        "n": u + z,
        "u": u,
        "z": z,
        "denominator": denominator,
        "legal_inverse_top_lifts": row_lifts,
        "exact_quantizer_collisions": row_exact,
        "minimum_mismatch_support": best["mismatch_support_size"],
        "maximum_zero_run_at_minimum_support": best["longest_mismatch_zero_run"],
        "minimum_mismatch_norm": row_minimum_norm,
        "minimum_support_parent": best["parent_bridge"],
        "minimum_support_top_set": best["top_set"],
        "minimum_support_mismatch": best["quantizer_mismatch"],
    }
    event_handle.write(
        json.dumps({"event": "row_complete", "u": u, "z": z, "lifts": row_lifts, "exact": row_exact, "best": best})
        + "\n"
    )
    event_handle.flush()
    if out is not None:
        print(
            f"[row] u={u} z={z} lifts={row_lifts} exact={row_exact} "
            f"min_support={best['mismatch_support_size']} zero_run={best['longest_mismatch_zero_run']}",
            file=out,
            flush=True,
        )
    return row_record, global_top


def run_probe(args: argparse.Namespace, *, out: TextIO | None = sys.stdout) -> dict[str, int]:
    rows = cycle_facing_rows(args.min_u, args.max_u)
    prefix = Path(args.output_prefix)
    prefix.parent.mkdir(parents=True, exist_ok=True)
    paths = {
        "lifts": Path(f"{prefix}_lifts.csv"),
        "candidates": Path(f"{prefix}_candidates.csv"),
        "rows": Path(f"{prefix}_rows.csv"),
        "events": Path(f"{prefix}_events.jsonl"),
        "checkpoint": Path(f"{prefix}_checkpoint.json"),
        "summary": Path(f"{prefix}_summary.md"),
    }
    counters = {"rows": 0, "lifts": 0, "exact": 0, "minimum_support": 10**9}
    global_top: list[dict[str, object]] = []
    with (
        paths["lifts"].open("w", newline="", encoding="utf-8") as lift_handle,
        paths["candidates"].open("w", newline="", encoding="utf-8") as candidate_handle,
        paths["rows"].open("w", newline="", encoding="utf-8") as row_handle,
        paths["events"].open("w", encoding="utf-8") as event_handle,
    ):
        lift_writer = csv.DictWriter(lift_handle, fieldnames=LIFT_FIELDS)
        candidate_writer = csv.DictWriter(candidate_handle, fieldnames=LIFT_FIELDS)
        row_writer = csv.DictWriter(row_handle, fieldnames=ROW_FIELDS)
        lift_writer.writeheader()
        candidate_writer.writeheader()
        row_writer.writeheader()
        lift_handle.flush()
        candidate_handle.flush()
        row_handle.flush()
        event_handle.write(
            json.dumps(
                {
                    "event": "start",
                    "date": date.today().isoformat(),
                    "arguments": vars(args),
                    "rows": rows,
                },
                default=str,
            )
            + "\n"
        )
        event_handle.flush()
        _write_checkpoint(paths["checkpoint"], status="running", row=None, counters=counters, global_top=global_top)
        _write_summary(paths["summary"], args=args, status="running", counters=counters, global_top=global_top)
        for u, z, denominator in rows:
            row_record, global_top = _scan_row(
                u=u,
                z=z,
                denominator=denominator,
                args=args,
                counters=counters,
                global_top=global_top,
                lift_writer=lift_writer,
                lift_handle=lift_handle,
                candidate_writer=candidate_writer,
                candidate_handle=candidate_handle,
                event_handle=event_handle,
                checkpoint_path=paths["checkpoint"],
                out=out,
            )
            row_writer.writerow(row_record)
            row_handle.flush()
            counters["rows"] += 1
        for record in global_top:
            candidate_writer.writerow(record)
        candidate_handle.flush()
        event_handle.write(json.dumps({"event": "complete", "counters": counters}) + "\n")
        event_handle.flush()
    _write_checkpoint(paths["checkpoint"], status="completed", row=None, counters=counters, global_top=global_top)
    _write_summary(paths["summary"], args=args, status="completed", counters=counters, global_top=global_top)
    return counters


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-u", type=int, default=3)
    parser.add_argument("--max-u", type=int, default=14)
    parser.add_argument("--top-k", type=int, default=20)
    parser.add_argument("--checkpoint-interval", type=int, default=100)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--session-name")
    parser.add_argument("--log-path", type=Path)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if args.min_u < 2 or args.max_u < args.min_u:
        raise SystemExit("invalid u range")
    if args.top_k < 1 or args.checkpoint_interval < 1 or args.heartbeat_seconds <= 0:
        raise SystemExit("top-k, checkpoint interval, and heartbeat must be positive")
    run_probe(args)


if __name__ == "__main__":
    main()
