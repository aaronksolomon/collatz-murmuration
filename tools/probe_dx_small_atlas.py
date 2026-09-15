"""Exact DX filter/minimality overlay and bounded-state cylinder certificates."""

from __future__ import annotations

import argparse
import csv
import json
import math
import time
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path
from typing import Any

from tools.probe_dx_family_lab import (
    Row,
    Stream,
    bridge_score,
    factor_values,
    localized_factor_test,
    thresholds,
    word_from_bridge,
)
from tools.probe_dx_prefix_cover import cylinder_step, interval_count
from tools.probe_eis_collision_circuits import iter_legal_bridges


@lru_cache(maxsize=131072)
def cylinder(length: int, pattern: int) -> tuple[int, int, int]:
    """MSB-first pattern -> entrance, endpoint, weight; bounded shared cache."""
    if length == 0:
        if pattern:
            raise ValueError("nonzero empty pattern")
        return 0, 0, 0
    if not 0 <= pattern < 1 << length:
        raise ValueError("pattern outside length")
    residue, endpoint, weight = cylinder(length - 1, pattern >> 1)
    return cylinder_step(length - 1, residue, endpoint, weight, pattern & 1)


def root_interval(row: Row) -> tuple[int, int]:
    return max(1, -(-(3**row.u - 2**row.u) // row.d)), int(row.root)


def prefix_depth(row: Row, word: tuple[int, ...], max_length: int) -> int:
    lower, upper = root_interval(row)
    pattern = 0
    for length, bit in enumerate(word[:max_length], 1):
        pattern = (pattern << 1) | bit
        if interval_count(cylinder(length, pattern)[0], 1 << length, lower, upper) == 0:
            return length
    return 0


def cylinder_filters(row: Row, bridge: tuple[int, ...], max_length: int) -> dict[str, Any]:
    """Shortest one-cylinder and nested-domain Hall certificates; no phase use."""
    word = word_from_bridge(row, bridge)
    limit = min(max_length, row.n - 1)
    # The non-root S105 bound is strict. All values are integral ceilings.
    caps = [(2 ** (h + 1) * row.rho_mech - 1) // row.d for h in bridge[:-1]]
    caps[0] = int(row.root)
    starts = [row.positions[t] - bridge[t] for t in range(row.u)]
    result: dict[str, Any] = dict(
        root_depth=prefix_depth(row, word, limit),
        cylinder_depth=0,
        cylinder_t=-1,
        cylinder_pattern=-1,
        cylinder_residue=-1,
        cylinder_cap=-1,
        capacity_depth=0,
        capacity_pattern=-1,
        capacity_demand=0,
        capacity_available=0,
        capacity_cap=-1,
        capacity_sites="[]",
    )
    for length in range(1, limit + 1):
        windows = factor_values(word, length)
        groups: dict[int, list[tuple[int, int]]] = defaultdict(list)
        for t, start in enumerate(starts):
            groups[windows[start]].append((caps[t], t))
        for pattern, members in groups.items():
            residue = cylinder(length, pattern)[0]
            members.sort()
            for demand, (cap, t) in enumerate(members, 1):
                available = interval_count(residue, 1 << length, 1, cap)
                if available == 0 and result["cylinder_depth"] == 0:
                    result.update(
                        cylinder_depth=length,
                        cylinder_t=t,
                        cylinder_pattern=pattern,
                        cylinder_residue=residue,
                        cylinder_cap=cap,
                    )
                if available < demand and result["capacity_depth"] == 0:
                    result.update(
                        capacity_depth=length,
                        capacity_pattern=pattern,
                        capacity_demand=demand,
                        capacity_available=available,
                        capacity_cap=cap,
                        capacity_sites=json.dumps([site for _, site in members[:demand]]),
                    )
        if result["cylinder_depth"]:
            break
    return result


def phase_minima(members: list[tuple[int, tuple[int, ...]]]) -> list[int]:
    """All coordinatewise inclusion minima, not bounded-rule irreducibility."""
    return [
        index
        for index, bridge in members
        if not any(
            other_index != index and all(a <= b for a, b in zip(other, bridge, strict=True))
            for other_index, other in members
        )
    ]


def write_record(handle, writer: csv.DictWriter | None, record: dict[str, Any]) -> csv.DictWriter:
    if writer is None:
        writer = csv.DictWriter(handle, fieldnames=list(record))
        if handle.tell() == 0:
            writer.writeheader()
    writer.writerow(record)
    handle.flush()
    return writer


def audit_census(row: Row, count: int, occupied: int) -> None:
    if count != math.comb(row.n, row.u) // row.n:
        raise ArithmeticError("legal enumeration cardinality mismatch")
    path = Path("working_data/tractable-row-atlas/TRA-c01-01-rows.csv")
    if path.exists():
        with path.open() as handle:
            for source in csv.DictReader(handle):
                if (int(source["n"]), int(source["u"])) == (row.n, row.u):
                    if int(source["occupied_phases"]) != occupied:
                        raise ArithmeticError("prior census occupancy mismatch")


def run_row(row: Row, args, stream: Stream, phases, summaries) -> bool:  # noqa: C901
    bounds = thresholds(row)
    groups: dict[int, list[tuple[int, tuple[int, ...]]]] = defaultdict(list)
    flags: dict[int, tuple[bool, int, int, int]] = {}
    counts: Counter[str] = Counter()
    shapes: Counter[tuple[int, int, int]] = Counter()
    count = 0
    for count, bridge in enumerate(iter_legal_bridges(row.u, row.z), 1):
        if time.monotonic() - stream.start > args.seconds:
            stream.event("partial_row", n=row.n, u=row.u, completed=count - 1)
            return False
        record = bridge_score(row, bridge, bounds)
        record.update(localized_factor_test(row, bridge))
        record.update(cylinder_filters(row, bridge, args.max_length))
        old_survive = not (record["joint_reject"] or record["local_reject"])
        record.update(index=count, old_survive=old_survive)
        if record["integral_zero"]:
            stream.emit(record)
            raise ArithmeticError("apparent integral zero; independent audit required")
        stream.emit(record)
        groups[int(record["residue"])].append((count, bridge))
        flags[count] = (old_survive, record["root_depth"], record["cylinder_depth"], record["capacity_depth"])
        counts["old_survivors"] += old_survive
        counts["zeros"] += record["integral_zero"]
        counts["capacity_only_at_first_failure"] += bool(
            record["capacity_depth"] and record["capacity_depth"] != record["cylinder_depth"]
        )
        for key in ("scalar_reject", "factor_reject", "local_reject"):
            counts[key] += bool(record[key])
        for length in (4, 8, 12, 16):
            if length <= args.max_length and length < row.n:
                for field in ("root_depth", "cylinder_depth", "capacity_depth"):
                    depth = record[field]
                    counts[f"{field}_survive_{length}"] += not depth or depth > length
        if old_survive:
            shapes[(record["height"], record["support"], record["components"])] += 1
    phase_writer = None
    max_size = 0
    for residue, members in groups.items():
        minima = phase_minima(members)
        max_size = max(max_size, len(members))
        counts["phase_minimal"] += len(minima)
        counts["old_surviving_minima"] += sum(flags[index][0] for index in minima)
        counts["old_surviving_singleton_fibers"] += len(members) == 1 and flags[members[0][0]][0]
        if len(members) > 1:
            phase_writer = write_record(
                phases,
                phase_writer,
                dict(
                    n=row.n,
                    u=row.u,
                    residue=residue,
                    members=json.dumps([i for i, _ in members]),
                    minima=json.dumps(minima),
                ),
            )
    audit_census(row, count, len(groups))
    summary = dict(
        n=row.n,
        u=row.u,
        legal=count,
        occupied=len(groups),
        max_fiber=max_size,
        A=root_interval(row)[0],
        B=root_interval(row)[1],
        counts=dict(counts),
        old_survivor_shapes={str(key): value for key, value in sorted(shapes.items())},
    )
    summaries.write(json.dumps(summary) + "\n")
    summaries.flush()
    stream.event("row_complete", **summary)
    return True


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--max-length", type=int, default=16)
    parser.add_argument("--seconds", type=int, default=1200)
    args = parser.parse_args()
    if not 1 <= args.max_length <= 16 or args.seconds < 1:
        raise ValueError("invalid resource ceiling")
    rows = [Row(*(int(x) for x in text.split(":"))) for text in args.rows.split(",")]
    if any(math.comb(row.n, row.u) // row.n > 500_000 for row in rows):
        raise ValueError("row exceeds preregistered atlas ceiling")
    stream = Stream(args.output, {**vars(args), "output": str(args.output)})
    status = "failed"
    try:
        with (
            (args.output / "collisions.csv").open("x", newline="") as phases,
            (args.output / "summary.jsonl").open("x") as summaries,
        ):
            status = "complete"
            for row in rows:
                if not run_row(row, args, stream, phases, summaries):
                    status = "partial"
                    break
    finally:
        stream.close(status)


if __name__ == "__main__":
    main()
