#!/usr/bin/env python3
"""Solve the frozen AOP-R16 ambiguous matching band by exact arithmetic.

Input rows must come from ``probe_aop_matching_fast_fail.py``.  Only records
classified ``ambiguous`` are solved.  The candidate graph is split into
independent collision components, and each component is searched with exact
``Fraction`` products and an admissible independent-choice upper bound.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
import time
from dataclasses import dataclass
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_aop_matching_fast_fail import (  # noqa: E402
    PRECISION,
    CylinderState,
    cylinder_states,
    demand_log,
    format_decimal,
    state_multiplier,
)

FIELDS = (
    "source_ordinal",
    "phase",
    "u",
    "z",
    "n",
    "x_min",
    "rank",
    "odd_lengths",
    "even_lengths",
    "skeleton_sha256",
    "component_sizes",
    "search_nodes",
    "exact_score",
    "exact_margin",
    "exact_product_numerator_bits",
    "exact_product_denominator_bits",
    "assignment_sha256",
    "classification",
)


@dataclass
class Totals:
    source_rows: int = 0
    ambiguous_rows: int = 0
    rows_solved: int = 0
    exact_exclusions: int = 0
    exact_survivors: int = 0
    search_nodes: int = 0
    max_component_size: int = 0
    min_exact_margin: str | None = None
    max_exact_margin: str | None = None


def collision_components(states: tuple[CylinderState, ...]) -> tuple[tuple[int, ...], ...]:
    candidate_sets = tuple(set(state.candidates) for state in states)
    adjacency = [set() for _ in states]
    for left in range(len(states)):
        for right in range(left):
            if candidate_sets[left] & candidate_sets[right]:
                adjacency[left].add(right)
                adjacency[right].add(left)
    components = []
    seen: set[int] = set()
    for start in range(len(states)):
        if start in seen:
            continue
        stack = [start]
        seen.add(start)
        component = []
        while stack:
            index = stack.pop()
            component.append(index)
            for neighbor in adjacency[index]:
                if neighbor not in seen:
                    seen.add(neighbor)
                    stack.append(neighbor)
        components.append(tuple(sorted(component)))
    return tuple(components)


def component_greedy(states: tuple[CylinderState, ...], indices: tuple[int, ...]) -> tuple[Fraction, dict[int, int]]:
    used: set[int] = set()
    product = Fraction(1)
    assignment = {}
    order = sorted(indices, key=lambda index: states[index].candidates[0])
    for index in order:
        value = next(candidate for candidate in states[index].candidates if candidate not in used)
        used.add(value)
        assignment[index] = value
        product *= state_multiplier(states[index], value)
    return product, assignment


def exact_component(
    states: tuple[CylinderState, ...],
    indices: tuple[int, ...],
) -> tuple[Fraction, dict[int, int], int]:
    if len(indices) == 1:
        index = indices[0]
        value = states[index].candidates[0]
        return state_multiplier(states[index], value), {index: value}, 1

    overlaps = {
        index: sum(
            bool(set(states[index].candidates) & set(states[other].candidates)) for other in indices if other != index
        )
        for index in indices
    }
    order = tuple(sorted(indices, key=lambda index: (-overlaps[index], states[index].candidates[0])))
    best_product, best_assignment = component_greedy(states, indices)
    nodes = 0

    def search(position: int, used: set[int], product: Fraction, assignment: dict[int, int]) -> None:
        nonlocal best_product, best_assignment, nodes
        nodes += 1
        if position == len(order):
            if product > best_product:
                best_product = product
                best_assignment = assignment.copy()
            return

        upper = product
        for remaining in order[position:]:
            available = next((value for value in states[remaining].candidates if value not in used), None)
            if available is None:
                return
            upper *= state_multiplier(states[remaining], available)
        if upper <= best_product:
            return

        index = order[position]
        for value in states[index].candidates:
            if value in used:
                continue
            used.add(value)
            assignment[index] = value
            search(position + 1, used, product * state_multiplier(states[index], value), assignment)
            del assignment[index]
            used.remove(value)

    search(0, set(), Fraction(1), {})
    return best_product, best_assignment, nodes


def exact_matching(states: tuple[CylinderState, ...]) -> tuple[Fraction, tuple[int, ...], tuple[int, ...], int]:
    product = Fraction(1)
    assignment = [0] * len(states)
    components = collision_components(states)
    nodes = 0
    for component in components:
        component_product, component_assignment, component_nodes = exact_component(states, component)
        product *= component_product
        nodes += component_nodes
        for index, value in component_assignment.items():
            assignment[index] = value
    if any(value == 0 for value in assignment):
        raise RuntimeError("exact solver returned an incomplete assignment")
    return product, tuple(assignment), tuple(sorted(map(len, components), reverse=True)), nodes


def product_log(product: Fraction) -> Decimal:
    with localcontext() as context:
        context.prec = PRECISION
        return Decimal(product.numerator).ln() - Decimal(product.denominator).ln()


def fingerprint(values: tuple[int, ...]) -> str:
    return hashlib.sha256(",".join(map(str, values)).encode()).hexdigest()


def solve_row(source_ordinal: int, row: dict[str, str]) -> dict[str, object]:
    u = int(row["u"])
    z = int(row["z"])
    odd = tuple(json.loads(row["odd_lengths"]))
    even = tuple(json.loads(row["even_lengths"]))
    states = cylinder_states(odd, even, int(row["x_min"]))
    product, assignment, component_sizes, nodes = exact_matching(states)
    score = product_log(product)
    margin = score - demand_log(u, z)
    demand = Fraction(2 ** (u + z), 3**u)
    return {
        "source_ordinal": source_ordinal,
        "phase": row["phase"],
        "u": u,
        "z": z,
        "n": u + z,
        "x_min": row["x_min"],
        "rank": row["rank"],
        "odd_lengths": row["odd_lengths"],
        "even_lengths": row["even_lengths"],
        "skeleton_sha256": row["skeleton_sha256"],
        "component_sizes": json.dumps(component_sizes),
        "search_nodes": nodes,
        "exact_score": format_decimal(score),
        "exact_margin": format_decimal(margin),
        "exact_product_numerator_bits": product.numerator.bit_length(),
        "exact_product_denominator_bits": product.denominator.bit_length(),
        "assignment_sha256": fingerprint(assignment),
        "classification": "exact_survivor" if product >= demand else "exact_exclusion",
    }


def update_totals(totals: Totals, row: dict[str, object]) -> None:
    totals.rows_solved += 1
    totals.search_nodes += int(row["search_nodes"])
    sizes = tuple(json.loads(str(row["component_sizes"])))
    totals.max_component_size = max(totals.max_component_size, max(sizes))
    if row["classification"] == "exact_survivor":
        totals.exact_survivors += 1
    else:
        totals.exact_exclusions += 1
    margin = Decimal(str(row["exact_margin"]))
    if totals.min_exact_margin is None or margin < Decimal(totals.min_exact_margin):
        totals.min_exact_margin = str(row["exact_margin"])
    if totals.max_exact_margin is None or margin > Decimal(totals.max_exact_margin):
        totals.max_exact_margin = str(row["exact_margin"])


def write_checkpoint(path: Path, status: str, totals: Totals, current: dict[str, object]) -> None:
    payload = {"status": status, "totals": vars(totals), "current": current, "updated_unix": time.time()}
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def write_manifest(path: Path, status: str, source: Path, prefix: Path, totals: Totals) -> None:
    path.write_text(
        "\n".join(
            (
                "# AOP Direction-02 Exact Matching Audit Operational Manifest",
                "",
                f"Status: {status}",
                "",
                f"- Frozen B0 source: `{source}`",
                f"- Streaming exact records: `{prefix}_records.csv`",
                f"- Checkpoint: `{prefix}_checkpoint.json`",
                "- Method: exact Fraction branch-and-bound on independent candidate-collision components.",
                "- Scope: only source rows classified `ambiguous`; no new skeleton generation.",
                f"- Terminal counters: `{json.dumps(vars(totals), sort_keys=True)}`",
                "",
            )
        ),
        encoding="utf-8",
    )


def run_probe(args: argparse.Namespace, *, out: TextIO | None = None) -> Totals:
    out = out or sys.stdout
    prefix = args.output_prefix
    prefix.parent.mkdir(parents=True, exist_ok=True)
    records_path = Path(f"{prefix}_records.csv")
    checkpoint_path = Path(f"{prefix}_checkpoint.json")
    manifest_path = Path(f"{prefix}_summary.md")
    totals = Totals()
    with args.source.open(newline="", encoding="utf-8") as source_handle:
        source_rows = list(csv.DictReader(source_handle))
    totals.source_rows = len(source_rows)
    totals.ambiguous_rows = sum(row["classification"] == "ambiguous" for row in source_rows)
    with records_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        handle.flush()
        write_checkpoint(checkpoint_path, "starting", totals, {})
        write_manifest(manifest_path, "running", args.source, prefix, totals)
        last_heartbeat = time.monotonic()
        for source_ordinal, source_row in enumerate(source_rows, start=1):
            if source_row["classification"] != "ambiguous":
                continue
            row = solve_row(source_ordinal, source_row)
            update_totals(totals, row)
            writer.writerow(row)
            handle.flush()
            now = time.monotonic()
            if totals.rows_solved % args.checkpoint_interval == 0 or now - last_heartbeat >= args.heartbeat_seconds:
                write_checkpoint(
                    checkpoint_path,
                    "running",
                    totals,
                    {"source_ordinal": source_ordinal, "rows_solved": totals.rows_solved},
                )
                print(
                    f"[heartbeat] solved={totals.rows_solved}/{totals.ambiguous_rows} "
                    f"excluded={totals.exact_exclusions} survivors={totals.exact_survivors} "
                    f"nodes={totals.search_nodes}",
                    file=out,
                    flush=True,
                )
                last_heartbeat = now
    write_checkpoint(checkpoint_path, "completed", totals, {})
    write_manifest(manifest_path, "completed", args.source, prefix, totals)
    print(f"[completed] {json.dumps(vars(totals), sort_keys=True)}", file=out, flush=True)
    return totals


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-interval", type=int, default=5)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    args = parser.parse_args()
    if args.checkpoint_interval <= 0 or args.heartbeat_seconds <= 0:
        parser.error("checkpoint interval and heartbeat must be positive")
    return args


if __name__ == "__main__":
    run_probe(parse_args())
