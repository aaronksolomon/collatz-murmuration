"""Bounded exact CR09 certificate; direct ideals and weights, no lift recurrence."""

from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path
import time


START = time.monotonic()
CHECKS = 0
CELLS = {
    "c0": (1, 0), "c1": (1, 1), "c2": (1, 2),
    "d": (1, 3), "e": (2, 3), "f": (1, 4), "g": (2, 4),
    "h1": (1, 5), "h2": (2, 5), "h3": (3, 5),
}
PARENTS = {
    "P1": frozenset(("c0", "c1", "c2", "e", "g")),
    "P2": frozenset(("c0", "c1", "c2", "d", "e", "g")),
}
BASE = frozenset(name for name, (_, layer) in CELLS.items() if layer < 5)


def checkpoint() -> None:
    global CHECKS
    CHECKS += 1
    if CHECKS > 100000 or time.monotonic() - START > 60:
        raise RuntimeError("Preregistered bound reached")


def below(left: str, right: str) -> bool:
    a, layer = CELLS[left]
    b, other = CELLS[right]
    return a >= b and a - layer >= b - other


def weight(name: str, modulus: int) -> int:
    a, layer = CELLS[name]
    return -(2**layer) * pow(3, a - layer - 4, modulus) % modulus


def ideals(carrier: frozenset[str]) -> list[frozenset[str]]:
    names = sorted(carrier)
    result = []
    for size in range(len(names) + 1):
        for selection in combinations(names, size):
            checkpoint()
            subset = frozenset(selection)
            if all(not below(x, y) or x in subset for y in subset for x in carrier):
                result.append(subset)
    return result


def evaluate(depth: int, slope: Fraction) -> dict:
    modulus = 2**depth
    carrier = frozenset(
        name for name, (a, layer) in CELLS.items()
        if layer < depth and a <= (layer + 3) * slope
    )
    if len(carrier) > 10:
        raise RuntimeError("Cell bound exceeded")
    cases = []
    parent_count = 0
    source_count = 0
    for parent in ideals(carrier):
        base_parent = parent & BASE
        label = next((key for key, value in PARENTS.items() if value == base_parent), None)
        if label is None:
            continue
        parent_count += 1
        images: dict[int, list[list[str]]] = {}
        for child in ideals(parent):
            removed = parent - child
            mass = sum(weight(name, modulus) for name in removed) % modulus
            images.setdefault(mass, []).append(sorted(removed))
        for quotient in range(3 * modulus):
            if quotient % 24 not in (14, 22):
                continue
            if quotient % 16 != (14 if label == "P1" else 6):
                continue
            checkpoint()
            source_count += 1
            targets = [2, 4, quotient + 1, quotient + 2, quotient + 4]
            if all(target % modulus in images for target in targets):
                choices = [images[target % modulus] for target in targets]
                cases.append({
                    "parent": label,
                    "shell": sorted(parent - BASE),
                    "q": quotient,
                    "filter_multiplicities": [len(options) for options in choices],
                    "filters": [options[0] for options in choices],
                })
    return {
        "depth": depth, "slope_representative": str(slope),
        "cells": sorted(carrier), "parent_count": parent_count,
        "parent_source_configurations": source_count,
        "survivors": cases,
    }


def main() -> None:
    certificate = {
        "weights": {name: [weight(name, 32), weight(name, 64)] for name in CELLS},
        "order_pairs": [[x, y] for x in CELLS for y in CELLS if x != y and below(x, y)],
        "runs": [evaluate(k, slope) for k in (5, 6) for slope in (Fraction(7, 20), Fraction(19, 50))],
    }
    inherited = {}
    for case in certificate["runs"][0]["survivors"]:
        key = f"{case['parent']};q={case['q'] % 32}"
        inherited[key] = [sum(weight(name, 64) for name in filt) % 64 for filt in case["filters"]]
    certificate["inherited_B5_masses_mod64"] = inherited
    certificate["checked_configurations"] = CHECKS
    certificate["elapsed_seconds"] = round(time.monotonic() - START, 6)
    target = Path(__file__).resolve().parents[1] / "evidence" / "certificate.json"
    target.parent.mkdir(exist_ok=True)
    target.write_text(json.dumps(certificate, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "checked_configurations": CHECKS,
        "elapsed_seconds": certificate["elapsed_seconds"],
        "summary": [{
            "depth": run["depth"], "slope": run["slope_representative"],
            "parents": run["parent_count"],
            "parent_source_configurations": run["parent_source_configurations"],
            "survivors": len(run["survivors"]),
        } for run in certificate["runs"]],
        "inherited": inherited,
    }, indent=2))


if __name__ == "__main__":
    main()
