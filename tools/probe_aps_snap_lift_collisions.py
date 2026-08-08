#!/usr/bin/env python3
"""Stream an exact census of APS-R11 inverse-top snap collisions.

Every nonzero legal parent bridge ``L`` has a unique inverse-top description:
``J`` is its top set and ``K=min(L, ht(L)-1)`` is its clipped child.  Thus
enumerating nonzero legal parents exhausts every legal pair ``(K,J)`` without
subset duplication.  For each pair this probe computes the actual APS-R1
nearest residual of ``K`` and tests

    e^J + 2 q^snap(K) in A_a^br Z^u

by the exact rooted transfer character modulo ``D``.  Every lift is streamed
to CSV.  Exact collisions, improving row extremizers, counters, arguments,
and checkpoints are flushed during the run, so an interrupted run remains
interpretable.

The centered rooted character is also recorded as a near-collision diagnostic.
Finite absence of collisions is not a uniform exclusion theorem, and no
profile in the bounded panel is labeled cycle-facing.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from dataclasses import dataclass
from datetime import date
from fractions import Fraction
from pathlib import Path
from typing import Iterator, Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_aps_pseudocycles import nearest_integer, transfer_character
from tools.probe_aps_valuation_geometry import coprime_positive_rows, iter_legal_bridges
from tools.probe_oac_variational_bottom_shapes import legal_gap_word, lower_mechanical_increments

HERCHER_ODD_MEMBER_FLOOR = 137_500_000_000

LIFT_FIELDS = [
    "n",
    "u",
    "z",
    "denominator",
    "lift_index",
    "parent_bridge",
    "parent_height",
    "top_set",
    "top_size",
    "top_component_count",
    "child_bridge",
    "child_height",
    "child_area",
    "child_descent_rank",
    "child_combined_period",
    "shadow",
    "snap_residual",
    "snap_residual_support",
    "snap_residual_rank",
    "collision_source",
    "collision_source_support",
    "collision_source_rank",
    "root_character",
    "centered_character_defect",
    "absolute_character_defect",
    "normalized_character_defect",
    "exact_collision",
    "nonzero_residual_collision",
    "collision_state",
    "collision_state_min",
    "collision_state_max",
    "collision_state_zero_count",
    "maximum_top_predecessor_distance",
    "cycle_facing_size_gate",
]

COLLISION_FIELDS = LIFT_FIELDS

ROW_FIELDS = [
    "n",
    "u",
    "z",
    "denominator",
    "legal_bridges",
    "legal_inverse_top_lifts",
    "unique_children",
    "exact_collisions",
    "nonzero_residual_collisions",
    "minimum_absolute_character_defect",
    "minimum_normalized_character_defect",
    "minimizer_parent_bridge",
    "minimizer_child_bridge",
    "minimizer_top_set",
    "minimizer_snap_residual_rank",
    "minimizer_collision_source_rank",
]


@dataclass(frozen=True)
class ChildData:
    bridge: tuple[int, ...]
    height: int
    area: int
    descent_rank: int
    combined_period: int
    shadow: tuple[int, ...]
    residual: tuple[int, ...]
    residual_support: tuple[int, ...]


def centered_residue(value: int, modulus: int) -> int:
    """Return the unique representative in ``(-modulus/2, modulus/2)``."""
    if modulus <= 0 or modulus % 2 == 0:
        raise ValueError("centered residue requires a positive odd modulus")
    residue = value % modulus
    return residue - modulus if 2 * residue > modulus else residue


def cyclic_component_count(phases: Sequence[int], size: int) -> int:
    """Count cyclic connected components of a phase subset."""
    support = set(phases)
    if not support:
        return 0
    if len(support) == size:
        return 1
    return sum(phase in support and (phase - 1) % size not in support for phase in range(size))


def combined_period(increments: Sequence[int], bridge: Sequence[int]) -> int:
    """Return the least cyclic period of the mechanical/bridge phase word."""
    size = len(increments)
    values = tuple((increments[index], bridge[index]) for index in range(size))
    for period in range(1, size + 1):
        if size % period == 0 and all(values[index] == values[index % period] for index in range(size)):
            return period
    raise ArithmeticError("finite phase word has no period")


def inverse_top_pair(parent: tuple[int, ...]) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Return the unique clipped child and top set of a nonzero parent."""
    height = max(parent)
    if height <= 0:
        raise ValueError("inverse top pair requires a positive-height parent")
    size = len(parent) - 1
    top_set = tuple(index for index in range(size) if parent[index] == height)
    child = tuple(min(value, height - 1) for value in parent)
    if not top_set or 0 in top_set:
        raise ArithmeticError("rooted positive-height top set must be nonempty and omit phase zero")
    return child, top_set


def iter_legal_inverse_top_pairs(u: int, z: int) -> Iterator[tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]]]:
    """Exhaust legal ``(parent, child, J)`` pairs via the top-clipping bijection."""
    increments = lower_mechanical_increments(u, z)
    for parent in iter_legal_bridges(u, z):
        if max(parent) == 0:
            continue
        legal_gap_word(parent, increments)
        child, top_set = inverse_top_pair(parent)
        child_gaps = legal_gap_word(child, increments)
        indicator = tuple(int(index in top_set) for index in range(u))
        if any(child_gaps[index] + indicator[index] - indicator[(index + 1) % u] < 0 for index in range(u)):
            raise ArithmeticError("top-clipping bijection produced an illegal inverse lift")
        yield parent, child, top_set


def child_data(bridge: tuple[int, ...], *, u: int, z: int, denominator: int) -> ChildData:
    """Compute the exact APS-R1 nearest shadow and residual of one child."""
    increments = lower_mechanical_increments(u, z)
    gaps = legal_gap_word(bridge, increments)
    height = max(bridge)
    source = tuple(1 << (height - bridge[index]) for index in range(u))
    shadow = tuple(
        nearest_integer(Fraction(transfer_character(source, increments, index), denominator)) for index in range(u)
    )
    residual = tuple(
        (1 << (increments[index] + 1)) * shadow[(index + 1) % u] - 3 * shadow[index] - source[index]
        for index in range(u)
    )
    residual_support = tuple(index for index, value in enumerate(residual) if value)
    return ChildData(
        bridge=bridge,
        height=height,
        area=sum(bridge),
        descent_rank=sum(value > 0 for value in gaps),
        combined_period=combined_period(increments, bridge),
        shadow=shadow,
        residual=residual,
        residual_support=residual_support,
    )


def top_predecessor_distances(source: Sequence[int], top_set: Sequence[int]) -> tuple[int, ...]:
    """Return APS-R14 predecessor distances for all selected top phases."""
    size = len(source)
    support = {index for index, value in enumerate(source) if value}
    distances: list[int] = []
    for phase in top_set:
        for distance in range(1, size + 1):
            if (phase - distance) % size in support:
                distances.append(distance)
                break
        else:
            raise ArithmeticError("nonempty top set must lie in nonempty collision-source support")
    return tuple(distances)


def lift_record(
    parent: tuple[int, ...],
    child: ChildData,
    top_set: tuple[int, ...],
    *,
    u: int,
    z: int,
    denominator: int,
    lift_index: int,
) -> dict[str, object]:
    """Evaluate one exact inverse-top pair."""
    increments = lower_mechanical_increments(u, z)
    indicator = tuple(int(index in top_set) for index in range(u))
    collision_source = tuple(indicator[index] + 2 * child.residual[index] for index in range(u))
    source_support = tuple(index for index, value in enumerate(collision_source) if value)
    character = transfer_character(collision_source, increments)
    defect = centered_residue(character, denominator)
    exact = defect == 0
    state: tuple[int, ...] = ()
    if exact:
        quotients = tuple(transfer_character(collision_source, increments, index) for index in range(u))
        if any(value % denominator for value in quotients):
            raise ArithmeticError("rooted character collision did not propagate to every phase")
        state = tuple(value // denominator for value in quotients)
        if any(value < 0 for value in state):
            raise ArithmeticError("APS-R11 collision state must be nonnegative")
        if any((state[index] - indicator[index]) % 2 for index in range(u)):
            raise ArithmeticError("APS-R11 collision-state parity failed")
        if any(
            (1 << (increments[index] + 1)) * state[(index + 1) % u] - 3 * state[index] != collision_source[index]
            for index in range(u)
        ):
            raise ArithmeticError("recovered collision state failed its transfer equation")
    predecessor_distances = top_predecessor_distances(collision_source, top_set)
    return {
        "n": u + z,
        "u": u,
        "z": z,
        "denominator": denominator,
        "lift_index": lift_index,
        "parent_bridge": json.dumps(parent),
        "parent_height": max(parent),
        "top_set": json.dumps(top_set),
        "top_size": len(top_set),
        "top_component_count": cyclic_component_count(top_set, u),
        "child_bridge": json.dumps(child.bridge),
        "child_height": child.height,
        "child_area": child.area,
        "child_descent_rank": child.descent_rank,
        "child_combined_period": child.combined_period,
        "shadow": json.dumps(child.shadow),
        "snap_residual": json.dumps(child.residual),
        "snap_residual_support": json.dumps(child.residual_support),
        "snap_residual_rank": len(child.residual_support),
        "collision_source": json.dumps(collision_source),
        "collision_source_support": json.dumps(source_support),
        "collision_source_rank": len(source_support),
        "root_character": character,
        "centered_character_defect": defect,
        "absolute_character_defect": abs(defect),
        "normalized_character_defect": str(Fraction(abs(defect), denominator)),
        "exact_collision": int(exact),
        "nonzero_residual_collision": int(exact and bool(child.residual_support)),
        "collision_state": json.dumps(state) if exact else "",
        "collision_state_min": min(state) if state else "",
        "collision_state_max": max(state) if state else "",
        "collision_state_zero_count": sum(value == 0 for value in state) if state else "",
        "maximum_top_predecessor_distance": max(predecessor_distances),
        "cycle_facing_size_gate": int(u > HERCHER_ODD_MEMBER_FLOOR),
    }


def extremizer_key(record: dict[str, object]) -> tuple[int, int, int, int, str]:
    """Prefer smaller character defect, then denser and more complex sources."""
    return (
        -int(record["absolute_character_defect"]),
        int(record["collision_source_rank"]),
        int(record["snap_residual_rank"]),
        int(record["child_descent_rank"]),
        str(record["parent_bridge"]),
    )


def _checkpoint(
    path: Path,
    *,
    status: str,
    row: tuple[int, int] | None,
    counters: dict[str, int],
    current_best: dict[str, object] | None,
) -> None:
    path.write_text(
        json.dumps(
            {
                "status": status,
                "row": row,
                "counters": counters,
                "current_best": current_best,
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
    lift_writer: csv.DictWriter,
    collision_writer: csv.DictWriter,
    lift_handle: TextIO,
    collision_handle: TextIO,
    event_handle: TextIO,
    checkpoint_path: Path,
    checkpoint_interval: int,
    heartbeat_seconds: float,
    out: TextIO | None,
) -> dict[str, object]:
    increments = lower_mechanical_increments(u, z)
    cache: dict[tuple[int, ...], ChildData] = {}
    lifts = collisions = nonzero_collisions = 0
    best: dict[str, object] | None = None
    last_heartbeat = time.monotonic()
    for lift_index, (parent, child_bridge, top_set) in enumerate(iter_legal_inverse_top_pairs(u, z), start=1):
        child = cache.get(child_bridge)
        if child is None:
            child = child_data(child_bridge, u=u, z=z, denominator=denominator)
            cache[child_bridge] = child
        record = lift_record(
            parent,
            child,
            top_set,
            u=u,
            z=z,
            denominator=denominator,
            lift_index=lift_index,
        )
        lift_writer.writerow(record)
        lifts += 1
        if int(record["exact_collision"]):
            collision_writer.writerow(record)
            collision_handle.flush()
            collisions += 1
            nonzero_collisions += int(record["nonzero_residual_collision"])
            event_handle.write(json.dumps({"event": "exact_collision", **record}) + "\n")
            event_handle.flush()
        if best is None or extremizer_key(record) > extremizer_key(best):
            best = record
            event_handle.write(json.dumps({"event": "row_best", **record}) + "\n")
            event_handle.flush()
        if lifts % checkpoint_interval == 0:
            lift_handle.flush()
            _checkpoint(
                checkpoint_path,
                status="running",
                row=(u, z),
                counters={"lifts": lifts, "collisions": collisions},
                current_best=best,
            )
        now = time.monotonic()
        if out is not None and now - last_heartbeat >= heartbeat_seconds:
            print(
                f"[heartbeat] row=({u},{z}) lifts={lifts} collisions={collisions} "
                f"best_defect={'' if best is None else best['absolute_character_defect']}",
                file=out,
                flush=True,
            )
            last_heartbeat = now
    legal_bridges = lifts + 1
    if best is None:
        return {
            "n": u + z,
            "u": u,
            "z": z,
            "denominator": denominator,
            "legal_bridges": legal_bridges,
            "legal_inverse_top_lifts": 0,
            "unique_children": 0,
            "exact_collisions": 0,
            "nonzero_residual_collisions": 0,
            "minimum_absolute_character_defect": "",
            "minimum_normalized_character_defect": "",
            "minimizer_parent_bridge": "",
            "minimizer_child_bridge": "",
            "minimizer_top_set": "",
            "minimizer_snap_residual_rank": "",
            "minimizer_collision_source_rank": "",
        }
    # Recheck the exact transfer character at the row minimizer before return.
    if transfer_character(json.loads(str(best["collision_source"])), increments) != int(best["root_character"]):
        raise ArithmeticError("stored minimizer character mismatch")
    return {
        "n": u + z,
        "u": u,
        "z": z,
        "denominator": denominator,
        "legal_bridges": legal_bridges,
        "legal_inverse_top_lifts": lifts,
        "unique_children": len(cache),
        "exact_collisions": collisions,
        "nonzero_residual_collisions": nonzero_collisions,
        "minimum_absolute_character_defect": best["absolute_character_defect"],
        "minimum_normalized_character_defect": best["normalized_character_defect"],
        "minimizer_parent_bridge": best["parent_bridge"],
        "minimizer_child_bridge": best["child_bridge"],
        "minimizer_top_set": best["top_set"],
        "minimizer_snap_residual_rank": best["snap_residual_rank"],
        "minimizer_collision_source_rank": best["collision_source_rank"],
    }


def _write_summary(path: Path, *, args: argparse.Namespace, totals: dict[str, int], status: str) -> None:
    session_name = getattr(args, "session_name", "")
    log_path = getattr(args, "log_path", "")
    command = (
        f"uv run python tools/probe_aps_snap_lift_collisions.py --min-u {args.min_u} "
        f"--max-u {args.max_u} --heartbeat-seconds {args.heartbeat_seconds} "
        f"--checkpoint-interval {args.checkpoint_interval} --output-prefix {args.output_prefix}"
    )
    if session_name:
        command += f" --session-name {session_name}"
    if log_path:
        command += f" --log-path {log_path}"
    path.write_text(
        "\n".join(
            [
                "# APS Exact Snap--Lift Collision Census",
                "",
                f"Status: {status}",
                "",
                f"- exact coprime positive rows with $u$ in `[{args.min_u}, {args.max_u}]`",
                f"- rows completed: `{totals['rows']}`",
                f"- legal bridges counted: `{totals['bridges']}`",
                f"- legal inverse-top lifts checked: `{totals['lifts']}`",
                f"- exact collisions: `{totals['collisions']}`",
                f"- exact collisions with nonzero snap residual: `{totals['nonzero_collisions']}`",
                f"- lift rows: `{args.output_prefix}_lifts.csv`",
                f"- exact collision rows: `{args.output_prefix}_collisions.csv`",
                f"- row summaries: `{args.output_prefix}_rows.csv`",
                f"- streaming events: `{args.output_prefix}_events.jsonl`",
                f"- live checkpoint: `{args.output_prefix}_checkpoint.json`",
                f"- detached session: `{session_name or 'not supplied'}`",
                f"- combined log: `{log_path or 'not supplied'}`",
                f"- command: `{command}`",
                (
                    f"- status check: `screen -ls | rg {session_name}`"
                    if session_name
                    else "- status check: not supplied"
                ),
                "",
                "Every nonzero legal parent is counted once through its unique top-clipped",
                "child. Exactness is the APS-R11 rooted character divisibility test.",
                "Centered character defects are finite near-collision diagnostics only.",
                "The bounded panel lies below the cycle-facing odd-member floor.",
            ]
        )
        + "\n",
        encoding="utf-8",
    )


def build_arg_parser() -> argparse.ArgumentParser:
    today = date.today().isoformat().replace("-", "")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-u", type=int, default=3)
    parser.add_argument("--max-u", type=int, default=12)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--checkpoint-interval", type=int, default=100)
    parser.add_argument("--session-name", default="")
    parser.add_argument("--log-path", type=Path)
    parser.add_argument(
        "--output-prefix",
        type=Path,
        default=Path(f"working_data/adversarial_pseudocycle/aps_snap_lift_{today}"),
    )
    return parser


def run_probe(args: argparse.Namespace, out: TextIO | None) -> dict[str, int]:
    if args.min_u < 2 or args.min_u > args.max_u:
        raise ValueError("require 2 <= min-u <= max-u")
    if args.checkpoint_interval < 1:
        raise ValueError("checkpoint-interval must be positive")
    prefix = args.output_prefix
    prefix.parent.mkdir(parents=True, exist_ok=True)
    paths = {
        "lifts": Path(f"{prefix}_lifts.csv"),
        "collisions": Path(f"{prefix}_collisions.csv"),
        "rows": Path(f"{prefix}_rows.csv"),
        "events": Path(f"{prefix}_events.jsonl"),
        "checkpoint": Path(f"{prefix}_checkpoint.json"),
        "summary": Path(f"{prefix}_summary.md"),
    }
    totals = {"rows": 0, "bridges": 0, "lifts": 0, "collisions": 0, "nonzero_collisions": 0}
    _write_summary(paths["summary"], args=args, totals=totals, status="running")
    _checkpoint(paths["checkpoint"], status="running", row=None, counters=totals, current_best=None)
    with (
        paths["lifts"].open("w", newline="", encoding="utf-8") as lift_handle,
        paths["collisions"].open("w", newline="", encoding="utf-8") as collision_handle,
        paths["rows"].open("w", newline="", encoding="utf-8") as row_handle,
        paths["events"].open("w", encoding="utf-8") as event_handle,
    ):
        lift_writer = csv.DictWriter(lift_handle, fieldnames=LIFT_FIELDS)
        collision_writer = csv.DictWriter(collision_handle, fieldnames=COLLISION_FIELDS)
        row_writer = csv.DictWriter(row_handle, fieldnames=ROW_FIELDS)
        lift_writer.writeheader()
        collision_writer.writeheader()
        row_writer.writeheader()
        event_handle.write(json.dumps({"event": "start", "arguments": vars(args)}, default=str) + "\n")
        for handle in (lift_handle, collision_handle, row_handle, event_handle):
            handle.flush()
        for u, z, denominator in coprime_positive_rows(args.min_u, args.max_u):
            row = scan_row(
                u=u,
                z=z,
                denominator=denominator,
                lift_writer=lift_writer,
                collision_writer=collision_writer,
                lift_handle=lift_handle,
                collision_handle=collision_handle,
                event_handle=event_handle,
                checkpoint_path=paths["checkpoint"],
                checkpoint_interval=args.checkpoint_interval,
                heartbeat_seconds=args.heartbeat_seconds,
                out=out,
            )
            row_writer.writerow(row)
            for handle in (lift_handle, collision_handle, row_handle):
                handle.flush()
            totals["rows"] += 1
            totals["bridges"] += int(row["legal_bridges"])
            totals["lifts"] += int(row["legal_inverse_top_lifts"])
            totals["collisions"] += int(row["exact_collisions"])
            totals["nonzero_collisions"] += int(row["nonzero_residual_collisions"])
            event_handle.write(json.dumps({"event": "row_complete", **row}) + "\n")
            event_handle.flush()
            _checkpoint(paths["checkpoint"], status="running", row=(u, z), counters=totals, current_best=row)
            _write_summary(paths["summary"], args=args, totals=totals, status="running")
            if out is not None:
                print(
                    f"[row] ({u},{z}) lifts={row['legal_inverse_top_lifts']} "
                    f"collisions={row['exact_collisions']} "
                    f"min_defect={row['minimum_absolute_character_defect']}",
                    file=out,
                    flush=True,
                )
    _checkpoint(paths["checkpoint"], status="completed", row=None, counters=totals, current_best=None)
    _write_summary(paths["summary"], args=args, totals=totals, status="completed")
    if out is not None:
        print(f"[completed] {totals}", file=out, flush=True)
    return totals


def main() -> None:
    run_probe(build_arg_parser().parse_args(), out=sys.stdout)


if __name__ == "__main__":
    main()
