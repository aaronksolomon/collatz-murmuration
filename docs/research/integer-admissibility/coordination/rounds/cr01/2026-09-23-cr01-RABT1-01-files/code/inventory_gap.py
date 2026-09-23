#!/usr/bin/env python3
"""Exact, bounded audit for CR-01 RABT1-B/C; Python standard library only.

Run from the files directory: python3 -u code/inventory_gap.py --output data
The domains and limits are fixed by ../run.md. This is not a cycle search.
"""
from __future__ import annotations

import argparse
from bisect import bisect_left, bisect_right
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, combinations_with_replacement, product
import json
from math import gcd, prod
from pathlib import Path
import sys
import time
from typing import Any


def repayment(values: tuple[int, ...]) -> Fraction:
    """Return the exact odd-state product, with no logarithmic rounding."""
    if any(x <= 0 for x in values):
        raise ValueError("States must be positive")
    return Fraction(prod(3*x + 1 for x in values), 3**len(values)*prod(values))


def grid_members(Q: int, r: int, count: int, units3: bool) -> tuple[int, ...]:
    if Q not in (2, 4, 8) or not 0 < r < Q or r % 2 != 1 or count < 1:
        raise ValueError("Invalid grid specification")
    out: list[int] = []
    x = r
    while len(out) < count:
        if not units3 or x % 3:
            out.append(x)
        x += Q
    return tuple(out)


def top_inventory(grid: tuple[int, ...], caps: tuple[int, ...]) -> tuple[int, ...] | None:
    """Backward greedy maximum for nested caps on one ordered grid."""
    if tuple(sorted(caps)) != caps or tuple(sorted(set(grid))) != grid:
        raise ValueError("Grid must increase strictly; caps must not decrease")
    indices: list[int] = []
    following = len(grid)
    for cap in reversed(caps):
        index = min(bisect_right(grid, cap) - 1, following - 1)
        if index < 0:
            return None
        indices.append(index)
        following = index
    return tuple(grid[i] for i in reversed(indices))


def first_gap(grid: tuple[int, ...], top: tuple[int, ...]) -> Fraction | None:
    """Exact predicted second product via any unoccupied grid predecessor."""
    occupied = set(top)
    ratios: list[Fraction] = []
    for a in top:
        index = bisect_left(grid, a)
        if index and grid[index - 1] not in occupied:
            b = grid[index - 1]
            ratios.append(Fraction(a*(3*b+1), b*(3*a+1)))
    return repayment(top)*min(ratios) if ratios else None


def inventories(grid: tuple[int, ...], caps: tuple[int, ...]) -> list[tuple[int, ...]]:
    return [xs for xs in combinations(grid, len(caps))
            if all(x <= cap for x, cap in zip(xs, caps))]


def row_top(B: int, u: int, units3: bool) -> tuple[int, ...] | None:
    x = B if B % 2 else B - 1
    out: list[int] = []
    while x > 0 and len(out) < u:
        if not units3 or x % 3:
            out.append(x)
        x -= 2
    return tuple(reversed(out)) if len(out) == u else None


def row_second(top: tuple[int, ...], units3: bool) -> Fraction | None:
    b = top[0] - 2
    while b > 0 and units3 and b % 3 == 0:
        b -= 2
    return repayment((b,) + top[1:]) if b > 0 else None


def fraction_record(value: Fraction | None) -> list[int] | None:
    return [value.numerator, value.denominator] if value is not None else None


class Audit:
    def __init__(self, output: Path) -> None:
        output.mkdir(parents=True, exist_ok=True)
        self.output = output
        self.started = time.monotonic()
        self.summary: dict[str, Any] = {
            "status": "running", "python": sys.version,
            "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
            "single_cases": 0, "single_feasible": 0, "single_inventory_visits": 0,
            "joint_cases": 0, "joint_feasible": 0, "joint_inventory_visits": 0,
            "rows": [], "witnesses": [], "mismatches": 0,
        }
        self.events = (output / "progress.jsonl").open("w", encoding="utf-8")
        self.checkpoint("start")

    def checkpoint(self, event: str, **fields: Any) -> None:
        elapsed = time.monotonic() - self.started
        record = {"event": event, "elapsed_seconds": round(elapsed, 6), **fields}
        self.events.write(json.dumps(record, sort_keys=True) + "\n")
        self.events.flush()
        self.summary["elapsed_seconds"] = round(elapsed, 6)
        temporary = self.output / "summary.tmp"
        temporary.write_text(json.dumps(self.summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        temporary.replace(self.output / "summary.json")
        print(json.dumps(record, sort_keys=True), flush=True)
        if elapsed > 60:
            raise TimeoutError("Preregistered 60-second limit reached")

    def require(self, condition: bool, payload: dict[str, Any]) -> None:
        if not condition:
            self.summary["mismatches"] += 1
            self.summary["first_mismatch"] = payload
            raise ArithmeticError("Inventory theorem prediction disagreed with enumeration")

    def singles(self) -> None:
        for Q in (2, 4, 8):
            for r in range(1, Q, 2):
                for units3 in (False, True):
                    grid = grid_members(Q, r, 8, units3)
                    for q in range(1, 5):
                        all_inventories = list(combinations(grid, q))
                        costs = {xs: repayment(xs) for xs in all_inventories}
                        for caps in combinations_with_replacement(grid, q):
                            self.summary["single_cases"] += 1
                            feasible = [xs for xs in all_inventories
                                        if all(x <= c for x, c in zip(xs, caps))]
                            self.summary["single_inventory_visits"] += len(feasible)
                            actual = sorted(set(costs[xs] for xs in feasible))
                            top = top_inventory(grid, caps)
                            payload = {"kind": "single", "grid": grid, "caps": caps}
                            self.require((top is None) == (not actual), payload)
                            if top is not None:
                                self.summary["single_feasible"] += 1
                                expected_next = actual[1] if len(actual) > 1 else None
                                self.require(repayment(top) == actual[0]
                                             and first_gap(grid, top) == expected_next, payload)
                    self.checkpoint("single_group", Q=Q, residue=r, units3=units3,
                                    cases=self.summary["single_cases"])

    def joint(self) -> None:
        for units3 in (False, True):
            grids = [grid_members(4, r, 4, units3) for r in (1, 3)]
            systems = [[(caps, inventories(grid, caps))
                        for q in (1, 2)
                        for caps in combinations_with_replacement(grid, q)]
                       for grid in grids]
            for (caps0, feasible0), (caps1, feasible1) in product(*systems):
                self.summary["joint_cases"] += 1
                actual = sorted(set(repayment(xs + ys)
                                    for xs, ys in product(feasible0, feasible1)))
                self.summary["joint_inventory_visits"] += len(feasible0)*len(feasible1)
                tops = [top_inventory(grid, caps)
                        for grid, caps in zip(grids, (caps0, caps1))]
                payload = {"kind": "joint", "grids": grids, "caps": [caps0, caps1]}
                self.require(any(t is None for t in tops) == (not actual), payload)
                if actual:
                    self.summary["joint_feasible"] += 1
                    t0, t1 = tops
                    if t0 is None or t1 is None:
                        raise ArithmeticError("Unexpected empty top")
                    minimum = repayment(t0 + t1)
                    alternatives = []
                    s0, s1 = first_gap(grids[0], t0), first_gap(grids[1], t1)
                    if s0 is not None:
                        alternatives.append(s0 * repayment(t1))
                    if s1 is not None:
                        alternatives.append(s1 * repayment(t0))
                    predicted_next = min(alternatives) if alternatives else None
                    self.require(minimum == actual[0]
                                 and predicted_next == (actual[1] if len(actual) > 1 else None), payload)
            self.checkpoint("joint_policy", units3=units3, cases=self.summary["joint_cases"])

    def rows(self) -> None:
        witness_counts = {False: 0, True: 0}
        for u in range(2, 129):
            n = (3**u).bit_length()
            if not (0 < n-u < u and gcd(n, u) == 1 and 2**n-3**u > 1):
                continue
            target = Fraction(2**n, 3**u)
            for units3 in (False, True):
                def passes(B: int) -> bool:
                    top = row_top(B, u, units3)
                    return top is not None and repayment(top) <= target

                if not passes(2_000_000):
                    row = {"n": n, "u": u, "units3": units3, "status": "cap_exhausted"}
                else:
                    low, high = 1, 2_000_000
                    while low < high:
                        middle = (low + high) // 2
                        if passes(middle):
                            high = middle
                        else:
                            low = middle + 1
                    top = row_top(low, u, units3)
                    if top is None:
                        raise ArithmeticError("Missing row top")
                    minimum, following = repayment(top), row_second(top, units3)
                    gap_hit = minimum < target and (following is None or target < following)
                    equal_min = minimum == target
                    row = {"n": n, "u": u, "units3": units3, "B": low,
                           "zmin": top[0], "zmax": top[-1], "gap_hit": gap_hit,
                           "equal_min": equal_min, "status": "completed"}
                    if (gap_hit or equal_min) and witness_counts[units3] < 3:
                        self.summary["witnesses"].append({**row, "inventory": top,
                            "target": fraction_record(target), "minimum": fraction_record(minimum),
                            "next": fraction_record(following)})
                        witness_counts[units3] += 1
                self.summary["rows"].append(row)
                self.checkpoint("row", **row)

    def run(self) -> None:
        try:
            self.singles()
            self.joint()
            self.rows()
            self.summary["status"] = "completed"
            self.checkpoint("completed", single_cases=self.summary["single_cases"],
                            joint_cases=self.summary["joint_cases"], rows=len(self.summary["rows"]))
        except Exception as exc:
            self.summary["status"] = "failed_or_partial"
            self.summary["error"] = repr(exc)
            # Persist once without retrying the elapsed-time check.
            (self.output / "summary.json").write_text(
                json.dumps(self.summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
            raise
        finally:
            self.events.close()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("data"))
    args = parser.parse_args()
    Audit(args.output).run()


if __name__ == "__main__":
    main()
