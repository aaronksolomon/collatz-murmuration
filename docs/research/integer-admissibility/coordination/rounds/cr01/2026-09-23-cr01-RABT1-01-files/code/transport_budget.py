#!/usr/bin/env python3
"""Bounded exact audit of RABT-T1/T2/T3; no cycle or legal-carrier search."""
from __future__ import annotations

import argparse
from fractions import Fraction
from hashlib import sha256
from itertools import combinations_with_replacement, permutations, product
import json
from pathlib import Path
import sys
import time
from typing import Any

from inventory_gap import repayment, top_inventory, fraction_record


def assign_minimum(Q: int, residues: tuple[int, ...], caps: tuple[int, ...],
                   grid: tuple[int, ...]) -> tuple[int, ...] | None:
    """Reference greedy implementation; intentionally simple, not heap-optimized."""
    if len(residues) != len(caps) or any(not 0 < r < Q for r in residues):
        raise ValueError("Invalid entrance/cap dimensions or residues")
    top = top_inventory(grid, tuple(sorted(caps)))
    if top is None:
        return None
    available = set(range(len(caps)))
    assigned = [-1]*len(caps)
    for k in reversed(top):
        eligible = [i for i in available if caps[i] >= k]
        if not eligible:
            raise ArithmeticError("Greedy assignment lost feasibility")
        i = min(eligible, key=lambda j: (residues[j], j))
        assigned[i] = k
        available.remove(i)
    return tuple(assigned)


def cost(Q: int, residues: tuple[int, ...], assignment: tuple[int, ...]) -> Fraction:
    return repayment(tuple(r + Q*k for r, k in zip(residues, assignment)))


def second_common_cap(Q: int, residues: tuple[int, ...], cap: int,
                      grid: tuple[int, ...]) -> Fraction | None:
    """Bottom predecessor or adjacent unequal-entrance swap, RABT-T2."""
    if tuple(sorted(residues)) != residues:
        raise ValueError("This reference routine requires sorted entrances")
    top = top_inventory(grid, (cap,)*len(residues))
    if top is None:
        return None
    slots = tuple(reversed(top))
    alternatives: list[Fraction] = []
    index = grid.index(slots[-1])
    if index:
        alternatives.append(cost(Q, residues, slots[:-1] + (grid[index-1],)))
    for i in range(len(residues)-1):
        if residues[i] < residues[i+1]:
            swapped = list(slots)
            swapped[i], swapped[i+1] = swapped[i+1], swapped[i]
            alternatives.append(cost(Q, residues, tuple(swapped)))
    return min(alternatives) if alternatives else None


class Audit:
    def __init__(self, output: Path) -> None:
        output.mkdir(parents=True, exist_ok=True)
        self.output, self.started = output, time.monotonic()
        self.summary: dict[str, Any] = {
            "status": "running", "python": sys.version,
            "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
            "dependency_sha256": sha256(Path(__file__).with_name("inventory_gap.py").read_bytes()).hexdigest(),
            "systems": 0, "feasible": 0, "assignment_visits": 0,
            "common_cap_feasible": 0, "mismatches": 0, "trajectories": [],
        }
        self.events = (output / "transport-progress.jsonl").open("w", encoding="utf-8")
        self.checkpoint("start")

    def checkpoint(self, event: str, **fields: Any) -> None:
        elapsed = time.monotonic() - self.started
        record = {"event": event, "elapsed_seconds": round(elapsed, 6), **fields}
        self.events.write(json.dumps(record, sort_keys=True) + "\n")
        self.events.flush()
        self.summary["elapsed_seconds"] = round(elapsed, 6)
        temporary = self.output / "transport-summary.tmp"
        temporary.write_text(json.dumps(self.summary, indent=2, sort_keys=True)+"\n", encoding="utf-8")
        temporary.replace(self.output / "transport-summary.json")
        print(json.dumps(record, sort_keys=True), flush=True)
        if elapsed > 60:
            raise TimeoutError("Preregistered time limit exceeded")

    def require(self, condition: bool, **payload: Any) -> None:
        if not condition:
            self.summary["mismatches"] += 1
            self.summary["first_mismatch"] = payload
            raise ArithmeticError("Transport theorem disagrees with enumeration")

    def systems(self) -> None:
        Q = 8
        for grid in ((0, 1, 2, 3), (0, 2, 3, 5)):
            for N in range(1, 5):
                possible_assignments = list(permutations(grid, N))
                for residues in combinations_with_replacement((1, 3, 5, 7), N):
                    costs = {ks: cost(Q, residues, ks) for ks in possible_assignments}
                    for caps in product(grid, repeat=N):
                        self.summary["systems"] += 1
                        feasible = [ks for ks in possible_assignments
                                    if all(k <= cap for k, cap in zip(ks, caps))]
                        self.summary["assignment_visits"] += len(feasible)
                        actual = sorted(set(costs[ks] for ks in feasible))
                        selected = assign_minimum(Q, residues, caps, grid)
                        payload = {"grid": grid, "residues": residues, "caps": caps,
                                   "selected": selected}
                        self.require((selected is None) == (not actual), **payload)
                        if selected is not None:
                            self.summary["feasible"] += 1
                            self.require(costs[selected] == actual[0], **payload)
                            if len(set(caps)) == 1:
                                self.summary["common_cap_feasible"] += 1
                                following = second_common_cap(Q, residues, caps[0], grid)
                                self.require(following == (actual[1] if len(actual) > 1 else None),
                                             **payload,
                                             predicted_next=fraction_record(following),
                                             actual_next=fraction_record(actual[1] if len(actual) > 1 else None))
                self.checkpoint("systems_group", grid=grid, N=N,
                                systems=self.summary["systems"], feasible=self.summary["feasible"])

    def cylinders(self) -> None:
        ell, Q = 20, 2**20
        rA, rB = (8*Q-5)//9, (5*Q-2)//6
        self.require(9*rA+5 == 8*Q and 9*rB+3+Q//2 == 8*Q,
                     kind="cylinder_arithmetic", rA=rA, rB=rB)
        for label, r, expected in (("A", rA, "11" + "0"*(ell-2)),
                                   ("B", rB, "1" + "0"*(ell-2) + "1")):
            for k in (1, 2):
                x, bits = r+Q*k, []
                start = x
                for _ in range(ell):
                    bit = x % 2
                    bits.append(str(bit))
                    x = (3*x+1)//2 if bit else x//2
                word = "".join(bits)
                self.require(word == expected and x == 8+9*k and start % 3 != 0,
                             kind="cylinder", label=label, k=k, start=start, endpoint=x, word=word)
                self.summary["trajectories"].append({"label": label, "k": k, "start": start,
                                                      "word": word, "endpoint": x})
        residues = (rB, rA)
        p_entrance = cost(Q, residues, (2, 2))
        p_min = cost(Q, residues, (2, 1))
        p_next = cost(Q, residues, (1, 2))
        self.require(p_entrance < p_min < p_next, kind="strict_repayment")
        self.summary["cylinder_products"] = {"ell": ell, "Q": Q, "rA": rA, "rB": rB,
            "entrance_only": fraction_record(p_entrance), "transport_min": fraction_record(p_min),
            "transport_next": fraction_record(p_next)}
        self.checkpoint("cylinders", trajectories=len(self.summary["trajectories"]))

    def run(self) -> None:
        try:
            self.systems()
            self.cylinders()
            self.summary["status"] = "completed"
            self.checkpoint("completed", systems=self.summary["systems"],
                            common_cap_feasible=self.summary["common_cap_feasible"])
        except Exception as exc:
            self.summary["status"] = "failed_or_partial"
            self.summary["error"] = repr(exc)
            (self.output / "transport-summary.json").write_text(
                json.dumps(self.summary, indent=2, sort_keys=True)+"\n", encoding="utf-8")
            raise
        finally:
            self.events.close()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("data"))
    Audit(parser.parse_args().output).run()


if __name__ == "__main__":
    main()
