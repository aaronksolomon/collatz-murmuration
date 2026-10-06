#!/usr/bin/env python3
"""Run the finite AOP Direction-03 transition/critical-scale audit.

The probe implements items 7.1--7.3 of the 2026-08-13 theory return.  It
audits optimizer transition collapse, finds integer critical matching scales,
and exhausts the balanced connected transition matrices at (u,z)=(29,17).
It is a finite independent-cylinder calculation, not a cycle search.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from dataclasses import dataclass
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path
from typing import Iterator, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_aop_matching_fast_fail import (  # noqa: E402
    PRECISION,
    assignment_product,
    cylinder_states,
    demand_log,
)
from tools.verify_aop_dir02 import build_states, certified_assignment  # noqa: E402

FIELDS = (
    "phase",
    "u",
    "z",
    "x_min",
    "transition_blocks",
    "odd_multiplicities",
    "transition_matrix",
    "odd_lengths",
    "collision_free_product",
    "feasible_product",
    "feasible_margin",
    "certified_upper_margin",
    "critical_x",
    "critical_margin",
    "next_margin",
    "theta",
    "search_nodes",
)


@dataclass
class Totals:
    optimizer_classes: int = 0
    critical_scales: int = 0
    profiles: int = 0
    transition_matrices: int = 0
    certified_assignments: int = 0
    search_nodes: int = 0
    best_profile: str | None = None
    best_transition_matrix: str | None = None
    best_margin: str | None = None


def optimizer_word(u: int, z: int, blocks: int) -> tuple[int, ...]:
    """Return one cyclic optimizer word with the requested transition count."""
    ones = 2 * z - u
    twos = u - z
    if not 1 <= blocks <= min(ones, twos):
        raise ValueError("invalid optimizer transition count")
    one_parts = (ones - blocks + 1, *(1 for _ in range(blocks - 1)))
    two_parts = (twos - blocks + 1, *(1 for _ in range(blocks - 1)))
    word: list[int] = []
    for one_count, two_count in zip(one_parts, two_parts, strict=True):
        word.extend((1,) * one_count)
        word.extend((2,) * two_count)
    return tuple(word)


def transition_matrix(word: tuple[int, ...]) -> tuple[tuple[int, int, int], ...]:
    counts: dict[tuple[int, int], int] = {}
    for index, current in enumerate(word):
        edge = (word[index - 1], current)
        counts[edge] = counts.get(edge, 0) + 1
    return tuple((left, right, count) for (left, right), count in sorted(counts.items()))


def fraction_text(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def decimal_log(value: Fraction) -> Decimal:
    with localcontext() as context:
        context.prec = PRECISION
        return Decimal(value.numerator).ln() - Decimal(value.denominator).ln()


def certified_bounds(word: tuple[int, ...], u: int, z: int, x_min: int) -> tuple[Fraction, Decimal]:
    chosen, _assignment, certified_upper = certified_assignment(build_states(word, (1,) * len(word), x_min))
    return chosen, certified_upper - demand_log(u, z)


def integer_critical_scale(word: tuple[int, ...], u: int, z: int) -> tuple[int, Decimal, Decimal]:
    """Return the largest integer X whose exact matching product meets demand."""
    required = Fraction(2 ** (u + z), 3**u)
    cache: dict[int, tuple[Fraction, Decimal]] = {}

    def evaluate(x_min: int) -> tuple[Fraction, Decimal]:
        if x_min not in cache:
            cache[x_min] = certified_bounds(word, u, z, x_min)
        return cache[x_min]

    def meets(x_min: int) -> bool:
        chosen, upper_margin = evaluate(x_min)
        if chosen >= required:
            return True
        if upper_margin < 0:
            return False
        raise RuntimeError(f"critical-scale assignment unresolved at X={x_min}")

    if not meets(1):
        product_one, _ = evaluate(1)
        return 0, Decimal("-Infinity"), decimal_log(product_one) - demand_log(u, z)
    high = 6 * u
    while meets(high):
        high *= 2
    low = 1
    while low + 1 < high:
        middle = (low + high) // 2
        if meets(middle):
            low = middle
        else:
            high = middle
    at_product, _ = evaluate(low)
    next_product, _ = evaluate(low + 1)
    return (
        low,
        decimal_log(at_product) - demand_log(u, z),
        decimal_log(next_product) - demand_log(u, z),
    )


def multiplicity_profiles(total: int, rank: int) -> Iterator[tuple[int, ...]]:
    """Yield m_k vectors with sum m_k=rank and sum k*m_k=total."""
    excess = total - rank

    def visit(level: int, remaining_count: int, remaining_excess: int, values: list[int]) -> Iterator[tuple[int, ...]]:
        if level > excess + 1:
            if remaining_count == 0 and remaining_excess == 0:
                frozen = tuple(values)
                while frozen and frozen[-1] == 0:
                    frozen = frozen[:-1]
                yield frozen
            return
        weight = level - 1
        maximum = remaining_count if weight == 0 else min(remaining_count, remaining_excess // weight)
        for count in range(maximum + 1):
            values.append(count)
            yield from visit(level + 1, remaining_count - count, remaining_excess - weight * count, values)
            values.pop()

    yield from visit(1, rank, excess, [])


def bounded_compositions(total: int, bounds: tuple[int, ...]) -> Iterator[tuple[int, ...]]:
    if len(bounds) == 1:
        if 0 <= total <= bounds[0]:
            yield (total,)
        return
    for value in range(min(total, bounds[0]) + 1):
        for tail in bounded_compositions(total - value, bounds[1:]):
            yield (value, *tail)


def is_connected(matrix: tuple[tuple[int, ...], ...], active: tuple[int, ...]) -> bool:
    seen = {active[0]}
    stack = [active[0]]
    while stack:
        left = stack.pop()
        for right in active:
            if right not in seen and (matrix[left][right] or matrix[right][left]):
                seen.add(right)
                stack.append(right)
    return len(seen) == len(active)


def balanced_matrices(profile: tuple[int, ...]) -> Iterator[tuple[tuple[int, ...], ...]]:
    active = tuple(index for index, count in enumerate(profile) if count)
    size = len(profile)
    rows = [[0] * size for _ in range(size)]

    def visit(position: int, remaining_columns: tuple[int, ...]) -> Iterator[tuple[tuple[int, ...], ...]]:
        if position == len(active):
            if all(value == 0 for value in remaining_columns):
                frozen = tuple(tuple(row) for row in rows)
                if is_connected(frozen, active):
                    yield frozen
            return
        left = active[position]
        bounds = tuple(remaining_columns[right] for right in active)
        for values in bounded_compositions(profile[left], bounds):
            next_columns = list(remaining_columns)
            for right, value in zip(active, values, strict=True):
                rows[left][right] = value
                next_columns[right] -= value
            yield from visit(position + 1, tuple(next_columns))
            for right in active:
                rows[left][right] = 0

    yield from visit(0, profile)


def euler_word(matrix: tuple[tuple[int, ...], ...]) -> tuple[int, ...]:
    """Construct a cyclic word realizing a balanced connected matrix."""
    edges = [list(row) for row in matrix]
    start = next(index for index, row in enumerate(edges) if sum(row))
    stack = [start]
    circuit: list[int] = []
    while stack:
        left = stack[-1]
        right = next((index for index, count in enumerate(edges[left]) if count), None)
        if right is None:
            circuit.append(stack.pop())
        else:
            edges[left][right] -= 1
            stack.append(right)
    vertices = tuple(reversed(circuit))
    word = tuple(index + 1 for index in vertices[:-1])
    if transition_matrix(word) != matrix_signature(matrix):
        raise RuntimeError("Euler reconstruction failed")
    return word


def matrix_signature(matrix: tuple[tuple[int, ...], ...]) -> tuple[tuple[int, int, int], ...]:
    return tuple(
        (left + 1, right + 1, count) for left, row in enumerate(matrix) for right, count in enumerate(row) if count
    )


def update_best(totals: Totals, profile: tuple[int, ...], matrix: tuple[tuple[int, ...], ...], margin: Decimal) -> None:
    if totals.best_margin is None or margin > Decimal(totals.best_margin):
        totals.best_margin = f"{margin:.40E}"
        totals.best_profile = json.dumps(profile)
        totals.best_transition_matrix = json.dumps(matrix_signature(matrix))


def write_checkpoint(path: Path, status: str, totals: Totals, current: dict[str, object]) -> None:
    payload = {"status": status, "totals": vars(totals), "current": current, "updated_unix": time.time()}
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def write_manifest(path: Path, status: str, prefix: Path, totals: Totals) -> None:
    path.write_text(
        "\n".join(
            (
                "# AOP Direction-03 Transition/Scale Operational Manifest",
                "",
                f"Status: {status}",
                "",
                "- Exact domain: optimizer transition counts on `(17,10)` and `(29,17)`; "
                "all balanced connected transition matrices with `sum m_k=17` and `sum k*m_k=29`.",
                "- Declared joint-optimization scale: integer `X=174=6u`.",
                "- Critical scale: largest integer `X` whose exact independent matching product meets row demand.",
                f"- Streaming records: `{prefix}_records.csv`",
                f"- Checkpoint: `{prefix}_checkpoint.json`",
                f"- Combined stdout/stderr log: `{prefix.parent / 'probe.log'}`",
                "- Detached launch: `screen -dmS aop_trans_scale_01 /bin/zsh "
                "working_data/actual-orbit-packing/transition-scale-01/run.zsh`",
                "- Status check: `screen -ls | rg aop_trans_scale_01; tail -n 20 "
                "working_data/actual-orbit-packing/transition-scale-01/probe.log`",
                "- Complementary-return filter: deliberately not applied; this is the AOP-R25 independent "
                "matching relaxation only.",
                "- Stop rule: complete the finite compressed domain; any reconstruction failure or "
                "non-monotone critical bracket is fatal.",
                "- Scope boundary: no arbitrary-word panel, first-hit census, completion claim, or theorem promotion.",
                f"- Terminal counters: `{json.dumps(vars(totals), sort_keys=True)}`",
                "",
            )
        ),
        encoding="utf-8",
    )


def run_probe(args: argparse.Namespace, *, out: TextIO | None = None) -> Totals:  # noqa: C901
    out = out or sys.stdout
    prefix = args.output_prefix
    prefix.parent.mkdir(parents=True, exist_ok=True)
    records_path = Path(f"{prefix}_records.csv")
    checkpoint_path = Path(f"{prefix}_checkpoint.json")
    manifest_path = Path(f"{prefix}_summary.md")
    totals = Totals()
    write_checkpoint(checkpoint_path, "starting", totals, {})
    write_manifest(manifest_path, "running", prefix, totals)
    with records_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        handle.flush()
        for u, z in ((17, 10), (29, 17)):
            for blocks in range(1, min(2 * z - u, u - z) + 1):
                word = optimizer_word(u, z, blocks)
                fixed_product, fixed_upper_margin = certified_bounds(word, u, z, 6 * u)
                fixed_margin = decimal_log(fixed_product) - demand_log(u, z)
                nodes = 0
                critical_x, critical_margin, next_margin = integer_critical_scale(word, u, z)
                epsilon = demand_log(u, z) / Decimal(2).ln()
                theta = epsilon * Decimal(critical_x) / Decimal(u)
                states = cylinder_states(word, (1,) * z, 6 * u)
                upper_values = tuple(state.candidates[0] for state in states)
                writer.writerow(
                    {
                        "phase": "optimizer",
                        "u": u,
                        "z": z,
                        "x_min": 6 * u,
                        "transition_blocks": blocks,
                        "odd_multiplicities": json.dumps((2 * z - u, u - z)),
                        "transition_matrix": json.dumps(transition_matrix(word)),
                        "odd_lengths": json.dumps(word),
                        "collision_free_product": fraction_text(assignment_product(states, upper_values)),
                        "feasible_product": fraction_text(fixed_product),
                        "feasible_margin": f"{fixed_margin:.40E}",
                        "certified_upper_margin": f"{fixed_upper_margin:.40E}",
                        "critical_x": critical_x,
                        "critical_margin": f"{critical_margin:.40E}",
                        "next_margin": f"{next_margin:.40E}",
                        "theta": f"{theta:.40E}",
                        "search_nodes": nodes,
                    }
                )
                handle.flush()
                totals.optimizer_classes += 1
                totals.critical_scales += 1
                totals.certified_assignments += 1
                totals.search_nodes += nodes
                print(
                    f"[optimizer] u={u} z={z} t={blocks} critical_x={critical_x} theta={theta:.12f}",
                    file=out,
                    flush=True,
                )

        last_heartbeat = time.monotonic()
        for profile_index, profile in enumerate(multiplicity_profiles(29, 17), start=1):
            totals.profiles += 1
            for matrix in balanced_matrices(profile):
                word = euler_word(matrix)
                product, _assignment, certified_upper = certified_assignment(build_states(word, (1,) * 17, 174))
                margin = decimal_log(product) - demand_log(29, 17)
                upper_margin = certified_upper - demand_log(29, 17)
                nodes = 0
                states = cylinder_states(word, (1,) * 17, 174)
                upper_values = tuple(state.candidates[0] for state in states)
                writer.writerow(
                    {
                        "phase": "joint",
                        "u": 29,
                        "z": 17,
                        "x_min": 174,
                        "transition_blocks": "",
                        "odd_multiplicities": json.dumps(profile),
                        "transition_matrix": json.dumps(matrix_signature(matrix)),
                        "odd_lengths": json.dumps(word),
                        "collision_free_product": fraction_text(assignment_product(states, upper_values)),
                        "feasible_product": fraction_text(product),
                        "feasible_margin": f"{margin:.40E}",
                        "certified_upper_margin": f"{upper_margin:.40E}",
                        "critical_x": "",
                        "critical_margin": "",
                        "next_margin": "",
                        "theta": "",
                        "search_nodes": nodes,
                    }
                )
                handle.flush()
                totals.transition_matrices += 1
                totals.certified_assignments += 1
                totals.search_nodes += nodes
                update_best(totals, profile, matrix, margin)
                now = time.monotonic()
                if now - last_heartbeat >= args.heartbeat_seconds:
                    write_checkpoint(
                        checkpoint_path,
                        "running",
                        totals,
                        {"profile_index": profile_index, "profile": profile},
                    )
                    write_manifest(manifest_path, "running", prefix, totals)
                    print(
                        f"[heartbeat] profiles={totals.profiles} matrices={totals.transition_matrices} "
                        f"best_margin={totals.best_margin}",
                        file=out,
                        flush=True,
                    )
                    last_heartbeat = now
    write_checkpoint(checkpoint_path, "completed", totals, {})
    write_manifest(manifest_path, "completed", prefix, totals)
    print(f"[completed] {json.dumps(vars(totals), sort_keys=True)}", file=out, flush=True)
    return totals


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    return parser.parse_args()


if __name__ == "__main__":
    run_probe(parse_args())
