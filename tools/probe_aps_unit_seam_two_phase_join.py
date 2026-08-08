#!/usr/bin/env python3
"""Two-phase exact join probe for prescribed APS unit-seam realizability.

Phase A enumerates all legal binary masks on the target row and builds a
hash map {q^par(e): (e, J)} in memory, where J = support(e).

Phase B enumerates all legal parent bridges via the rooted bridge iterator,
clips each to a child K via the top-clipping bijection, computes q^snap(K),
and for each of the 2u unit-seam templates T = +/-Rot^j(delta*) checks
whether q^snap(K) - T is in the Phase A map.

Any hit certifies a legal triple (K, e, T) with

    q^snap(K) - q^par(e) = T,

i.e., a mismatch that is exactly a prescribed unit-seam template.  Exhausting
Phase B without a hit is an exact UNSAT certificate for the stated row.

This replaces the SMT gate cascade for u>=29 where the dyadic SMT decoder
runs indefinitely.  For (u,z)=(29,17) the expected runtime is ~275s (Phase A)
plus ~33 min (Phase B), covering all 58 templates simultaneously.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
import time
from collections.abc import Callable, Sequence
from datetime import date
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_aps_global_minimax import all_transfer_characters
from tools.probe_aps_prescribed_unit_seam import SeamTemplate, primitive_seam_templates
from tools.probe_aps_snap_lift_collisions import inverse_top_pair
from tools.probe_aps_top_mask_parity_atlas import (
    iter_legal_binary_masks,
    longest_cyclic_zero_run,
    parity_quantizer,
)
from tools.probe_aps_valuation_geometry import iter_legal_bridges
from tools.probe_oac_variational_bottom_shapes import (
    legal_gap_word,
    lower_mechanical_increments,
    row_denominator,
)

WITNESS_FIELDS = [
    "u",
    "z",
    "n",
    "denominator",
    "witness_index",
    "child_enumeration_index",
    "parent_bridge",
    "parent_height",
    "child_bridge",
    "child_height",
    "top_set",
    "snap_residual",
    "top_mask",
    "parity_J",
    "parity_residual",
    "mismatch",
    "template_rotation",
    "template_sign",
    "template_zero_run",
]

ParityEntry = tuple[tuple[int, ...], tuple[int, ...]]
ParityMap = dict[tuple[int, ...], list[ParityEntry]]


def _nint(c: int, d: int) -> int:
    """Nearest integer of c/d for odd positive d (no half-integer ties possible)."""
    return (2 * c + d) // (2 * d)


def snap_residual_fast(child: Sequence[int], increments: tuple[int, ...], denominator: int) -> tuple[int, ...]:
    """Compute q^snap(K) from a clipped child bridge (length u, no terminal).

    Uses integer arithmetic to avoid Fraction overhead in the inner loop.
    Requires denominator to be odd and positive (guaranteed for cycle-facing rows).
    """
    u = len(increments)
    height = max(child)
    source = tuple(1 << (height - child[t]) for t in range(u))
    characters = all_transfer_characters(source, increments, denominator)
    shadow = tuple(_nint(c, denominator) for c in characters)
    return tuple((1 << (increments[t] + 1)) * shadow[(t + 1) % u] - 3 * shadow[t] - source[t] for t in range(u))


def build_parity_map(
    u: int,
    z: int,
    *,
    increments: tuple[int, ...],
    denominator: int,
    heartbeat_seconds: float,
    out: TextIO | None,
    progress: Callable[[int, int, float], None] | None = None,
) -> tuple[ParityMap, int]:
    """Phase A: enumerate all legal binary masks and build {q^par(e): (e, J)}.

    Returns (parity_map, masks_scanned).  Every mask is retained because masks
    with the same q^par value can differ in inverse-top compatibility with a
    particular child bridge.
    """
    parity_map: ParityMap = {}
    started = last_heartbeat = time.monotonic()
    scanned = 0
    for scanned, mask in enumerate(iter_legal_binary_masks(u, z), start=1):
        _alpha, _state, q_par = parity_quantizer(mask, increments, denominator)
        parity_J = tuple(t for t in range(u) if mask[t])
        parity_map.setdefault(q_par, []).append((mask, parity_J))
        now = time.monotonic()
        if now - last_heartbeat >= heartbeat_seconds:
            elapsed = now - started
            if progress is not None:
                progress(scanned, len(parity_map), elapsed)
            if out is not None:
                print(
                    f"[phase-A] masks={scanned} distinct_qpar={len(parity_map)} elapsed={elapsed:.1f}s",
                    file=out,
                    flush=True,
                )
            last_heartbeat = now
    elapsed = time.monotonic() - started
    if out is not None:
        print(
            f"[phase-A done] masks={scanned} distinct_qpar={len(parity_map)} elapsed={elapsed:.1f}s",
            file=out,
            flush=True,
        )
    return parity_map, scanned


def _join_single_bridge(
    parent: tuple[int, ...],
    *,
    u: int,
    increments: tuple[int, ...],
    denominator: int,
    templates: tuple[SeamTemplate, ...],
    parity_map: ParityMap,
    child_enumeration_index: int,
    witness_index: int,
    n: int,
    z: int,
) -> list[dict[str, object]]:
    """Process one parent bridge and return all witnesses found."""
    height = max(parent)
    if height == 0:
        return []
    child = tuple(min(parent[t], height - 1) for t in range(u))
    q_snap = snap_residual_fast(child, increments, denominator)
    witnesses: list[dict[str, object]] = []
    for template in templates:
        target = tuple(q_snap[t] - template.delta[t] for t in range(u))
        entries = parity_map.get(target, ())
        for mask, parity_J in entries:
            candidate_parent = tuple(child[t] + mask[t] for t in range(u)) + (0,)
            try:
                legal_gap_word(candidate_parent, increments)
                rebuilt_child, rebuilt_top_set = inverse_top_pair(candidate_parent)
            except (ArithmeticError, ValueError):
                continue
            if rebuilt_child[:-1] != child or rebuilt_top_set != parity_J:
                continue
            mismatch = tuple(q_snap[t] - target[t] for t in range(u))
            zero_run = longest_cyclic_zero_run(mismatch)
            witnesses.append(
                {
                    "u": u,
                    "z": z,
                    "n": n,
                    "denominator": denominator,
                    "witness_index": witness_index + len(witnesses),
                    "child_enumeration_index": child_enumeration_index,
                    "parent_bridge": json.dumps(candidate_parent),
                    "parent_height": max(candidate_parent),
                    "child_bridge": json.dumps(child),
                    "child_height": max(child),
                    "top_set": json.dumps(parity_J),
                    "snap_residual": json.dumps(q_snap),
                    "top_mask": json.dumps(mask),
                    "parity_J": json.dumps(parity_J),
                    "parity_residual": json.dumps(target),
                    "mismatch": json.dumps(mismatch),
                    "template_rotation": template.rotation,
                    "template_sign": template.sign,
                    "template_zero_run": zero_run,
                }
            )
    return witnesses


def _write_checkpoint(path: Path, payload: dict[str, object]) -> None:
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def _write_summary(
    path: Path,
    *,
    status: str,
    counters: dict[str, object],
    args: argparse.Namespace,
) -> None:
    u, z = args.row
    lines = [
        "# APS Unit-Seam Two-Phase Join Probe",
        "",
        f"Status: {status}",
        "",
        f"- row: `({u},{z})`",
        f"- n = `{u + z}`, D = `{row_denominator(u, z)}`",
        f"- templates: `{2 * u}` (all signed rotations of delta*)",
        f"- phase-A masks scanned: `{counters.get('phase_a_masks', 'n/a')}`",
        f"- phase-A distinct parity residuals: `{counters.get('phase_a_distinct_qpar', 'n/a')}`",
        f"- phase-A elapsed: `{counters.get('phase_a_elapsed', 'n/a')}`",
        f"- phase-B positive bridge enumerations scanned: `{counters.get('bridges', 'n/a')}`",
        f"- phase-B elapsed: `{counters.get('phase_b_elapsed', 'n/a')}`",
        f"- witnesses found: `{counters.get('witnesses', 'n/a')}`",
        f"- outcome: `{counters.get('outcome', 'n/a')}`",
        f"- witnesses CSV: `{args.output_prefix}_witnesses.csv`",
        f"- events: `{args.output_prefix}_events.jsonl`",
        f"- checkpoint: `{args.output_prefix}_checkpoint.json`",
        f"- session: `{getattr(args, 'session_name', '') or 'not supplied'}`",
        "",
        "Absence of witnesses after Phase B completion is an exact UNSAT certificate.",
        "Every reported witness is an exact SAT certificate (exact integer arithmetic).",
    ]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def run_probe(  # noqa: C901
    args: argparse.Namespace,
    *,
    out: TextIO | None = sys.stdout,
) -> dict[str, object]:
    """Execute the two-phase join probe and stream witnesses to CSV."""
    u, z = args.row
    n = u + z
    denominator = row_denominator(u, z)
    increments = lower_mechanical_increments(u, z)
    templates = primitive_seam_templates(u)

    prefix = Path(args.output_prefix)
    prefix.parent.mkdir(parents=True, exist_ok=True)
    witnesses_path = Path(f"{prefix}_witnesses.csv")
    events_path = Path(f"{prefix}_events.jsonl")
    checkpoint_path = Path(f"{prefix}_checkpoint.json")
    summary_path = Path(f"{prefix}_summary.md")

    counters: dict[str, object] = {
        "phase_a_masks": 0,
        "phase_a_elapsed": "running",
        "bridges": 0,
        "phase_b_elapsed": "running",
        "witnesses": 0,
        "outcome": "running",
    }
    _write_checkpoint(checkpoint_path, {"status": "phase-A", "counters": counters})
    _write_summary(summary_path, status="running", counters=counters, args=args)

    probe_start = time.monotonic()

    # Phase A: build parity hash map
    if out is not None:
        print(f"[phase-A start] row=({u},{z}) n={n} D={denominator}", file=out, flush=True)
    phase_a_start = time.monotonic()

    def phase_a_progress(scanned: int, distinct_qpar: int, elapsed: float) -> None:
        counters["phase_a_masks"] = scanned
        counters["phase_a_distinct_qpar"] = distinct_qpar
        counters["phase_a_elapsed"] = f"{elapsed:.1f}s"
        _write_checkpoint(checkpoint_path, {"status": "phase-A", "counters": counters})

    parity_map, masks_scanned = build_parity_map(
        u,
        z,
        increments=increments,
        denominator=denominator,
        heartbeat_seconds=args.heartbeat_seconds,
        out=out,
        progress=phase_a_progress,
    )
    phase_a_elapsed = time.monotonic() - phase_a_start
    counters["phase_a_masks"] = masks_scanned
    counters["phase_a_distinct_qpar"] = len(parity_map)
    counters["phase_a_elapsed"] = f"{phase_a_elapsed:.1f}s"
    _write_checkpoint(checkpoint_path, {"status": "phase-B", "counters": counters})
    _write_summary(summary_path, status="running", counters=counters, args=args)

    # Phase B: enumerate bridges and join
    if out is not None:
        print(
            f"[phase-B start] row=({u},{z}) templates={len(templates)} parity_map_size={len(parity_map)}",
            file=out,
            flush=True,
        )

    phase_b_start = last_heartbeat = time.monotonic()
    bridge_count = witness_index = 0

    with (
        witnesses_path.open("w", newline="", encoding="utf-8") as wit_handle,
        events_path.open("w", encoding="utf-8") as event_handle,
    ):
        writer = csv.DictWriter(wit_handle, fieldnames=WITNESS_FIELDS)
        writer.writeheader()
        wit_handle.flush()
        event_handle.write(
            json.dumps(
                {
                    "event": "start",
                    "date": date.today().isoformat(),
                    "u": u,
                    "z": z,
                    "n": n,
                    "denominator": denominator,
                    "templates": len(templates),
                    "phase_a_masks": masks_scanned,
                    "phase_a_distinct_qpar": len(parity_map),
                }
            )
            + "\n"
        )
        event_handle.flush()

        for child_enumeration_index, parent in enumerate(iter_legal_bridges(u, z), start=1):
            if max(parent) == 0:
                continue
            bridge_count += 1
            witnesses = _join_single_bridge(
                parent,
                u=u,
                increments=increments,
                denominator=denominator,
                templates=templates,
                parity_map=parity_map,
                child_enumeration_index=child_enumeration_index,
                witness_index=witness_index,
                n=n,
                z=z,
            )
            for record in witnesses:
                writer.writerow(record)
                wit_handle.flush()
                event_handle.write(json.dumps({"event": "witness", **record}) + "\n")
                event_handle.flush()
                if out is not None:
                    print(
                        f"[WITNESS] child_enumeration_index={child_enumeration_index} "
                        f"rotation={record['template_rotation']} sign={record['template_sign']}",
                        file=out,
                        flush=True,
                    )
            witness_index += len(witnesses)

            now = time.monotonic()
            if bridge_count % args.checkpoint_interval == 0 or now - last_heartbeat >= args.heartbeat_seconds:
                counters["bridges"] = bridge_count
                counters["witnesses"] = witness_index
                counters["phase_b_elapsed"] = f"{now - phase_b_start:.1f}s"
                _write_checkpoint(
                    checkpoint_path,
                    {
                        "status": "phase-B",
                        "child_enumeration_index": child_enumeration_index,
                        "counters": counters,
                    },
                )
                if out is not None:
                    print(
                        f"[phase-B] bridges={bridge_count} witnesses={witness_index} "
                        f"elapsed={now - phase_b_start:.1f}s",
                        file=out,
                        flush=True,
                    )
                last_heartbeat = now

        event_handle.write(
            json.dumps({"event": "phase-B-complete", "bridges": bridge_count, "witnesses": witness_index}) + "\n"
        )
        event_handle.flush()

    phase_b_elapsed = time.monotonic() - phase_b_start
    total_elapsed = time.monotonic() - probe_start
    outcome = "sat" if witness_index > 0 else "unsat"
    counters.update(
        {
            "bridges": bridge_count,
            "phase_b_elapsed": f"{phase_b_elapsed:.1f}s",
            "total_elapsed": f"{total_elapsed:.1f}s",
            "witnesses": witness_index,
            "outcome": outcome,
        }
    )
    _write_checkpoint(checkpoint_path, {"status": "completed", "counters": counters})
    _write_summary(summary_path, status="completed", counters=counters, args=args)
    if out is not None:
        print(
            f"[done] outcome={outcome} bridges={bridge_count} witnesses={witness_index} "
            f"phase_a={phase_a_elapsed:.1f}s phase_b={phase_b_elapsed:.1f}s",
            file=out,
            flush=True,
        )
    return counters


def parse_row(value: str) -> tuple[int, int]:
    try:
        left, right = value.split(",", maxsplit=1)
        u, z = int(left), int(right)
    except (ValueError, TypeError) as error:
        raise argparse.ArgumentTypeError("row must have form u,z") from error
    if u < 6 or not 0 < z < u or math.gcd(u, z) != 1:
        raise argparse.ArgumentTypeError("row must be coprime with u>=6 and 0<z<u")
    if row_denominator(u, z) <= 1:
        raise argparse.ArgumentTypeError("row must have D>1")
    return u, z


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", dest="row", type=parse_row, required=True, help="target row as u,z")
    parser.add_argument("--checkpoint-interval", type=int, default=100_000, help="bridges between checkpoints")
    parser.add_argument("--heartbeat-seconds", type=float, default=10.0)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--session-name", default="")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if args.checkpoint_interval < 1 or args.heartbeat_seconds <= 0:
        raise SystemExit("checkpoint-interval must be positive; heartbeat must be positive")
    run_probe(args)


if __name__ == "__main__":
    main()
