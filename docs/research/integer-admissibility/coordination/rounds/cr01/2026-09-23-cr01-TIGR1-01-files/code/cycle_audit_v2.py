#!/usr/bin/env python3
"""Bounded exact checks of TIGR1-J/V; formal affine cycles, not Collatz cycles."""
from __future__ import annotations

import argparse
import itertools
import json
import platform
import sys
from pathlib import Path
from typing import TextIO

PAIRS = ((1, 2), (2, 3), (7, 8), (27, 32), (243, 256), (99, 100))
LIMIT = 300_000


def emit(stream: TextIO, event: dict) -> None:
    line = json.dumps(event, sort_keys=True, separators=(",", ":"))
    stream.write(line + "\n")
    stream.flush()
    print(line, flush=True)


def check(order: tuple[int, ...], a: int, b: int) -> tuple[int, int, int]:
    """Check formulas with h=1 using integer-cleared variances."""
    d = len(order)
    delta = b - a
    nxt = order[1:] + order[:1]
    labels = tuple(b * y - a * x for x, y in zip(order, nxt))
    jumps = tuple(y - x for x, y in zip(order, nxt))
    width = max(labels) - min(labels)
    energy = sum(j * j for j in jumps)
    span = max(order) - min(order)
    var_x_num = d * sum(x * x for x in order) - sum(order) ** 2
    var_r_num = d * sum(r * r for r in labels) - sum(labels) ** 2
    predicates = {
        "J1": width >= delta * span + 2 * a,
        "J2": all(width >= b * abs(j) + a for j in jumps),
        "J3": d == 2 or width >= 2 * b + a,
        "K4": d < 4 or width >= b + 3 * a,
        "K5": d < 5 or width >= 3 * b + a,
        "V1": var_r_num == delta * delta * var_x_num + a * b * d * energy,
        "rank_energy": energy >= 4 * d - 6,
        "state_variance": 12 * var_x_num >= d * d * (d * d - 1),
        "V2": 12 * var_r_num >= delta * delta * d * d * (d * d - 1)
        + 12 * a * b * d * (4 * d - 6),
    }
    failures = [name for name, passed in predicates.items() if not passed]
    if failures:
        raise ValueError(json.dumps({"failures": failures, "order": order,
                                     "A": a, "B": b, "labels": labels}))
    if width < 3 * b + a:
        ranks = tuple(x - min(order) for x in order)
        allowed = {(0, 1), (0, 2), (0, 1, 2), (0, 2, 1), (0, 2, 3, 1)}
        if ranks not in allowed:
            raise ValueError(json.dumps({"failure": "six_motif_kernel",
                                         "order": order, "A": a, "B": b,
                                         "width": width}))
    return width, energy, var_r_num


def batch(stream: TextIO, states: tuple[int, ...], a: int, b: int,
          family: str, total: int) -> int:
    d = len(states)
    count = 0
    min_width = None
    min_energy = None
    min_var = None
    width_order: tuple[int, ...] = ()
    for tail in itertools.permutations(states[1:]):
        if total + count >= LIMIT:
            raise RuntimeError("Preregistered cycle/coefficient ceiling reached")
        order = (states[0],) + tail
        width, energy, var_num = check(order, a, b)
        if min_width is None or width < min_width:
            min_width, width_order = width, order
        min_energy = energy if min_energy is None else min(min_energy, energy)
        min_var = var_num if min_var is None else min(min_var, var_num)
        count += 1
    emit(stream, {"event": "batch", "family": family, "states": states,
                  "A": a, "B": b, "count": count, "total": total + count,
                  "min_width": min_width, "width_order": width_order,
                  "min_energy": min_energy, "min_var_numerator": min_var})
    return total + count


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    total = 0
    with args.output.open("x", encoding="utf-8") as stream:
        emit(stream, {"event": "start", "python": sys.version,
                      "platform": platform.platform(), "limit": LIMIT})
        try:
            for a, b in PAIRS:
                for d in range(2, 9):
                    total = batch(stream, tuple(range(d)), a, b, "consecutive", total)
            for d in range(2, 7):
                for tail in itertools.combinations(range(1, 9), d - 1):
                    total = batch(stream, (0,) + tail, 7, 8, "gapped", total)
        except Exception as exc:
            emit(stream, {"event": "failure", "completed_checks": total,
                          "error": str(exc)})
            raise
        emit(stream, {"event": "complete", "checks": total,
                      "predicate_discrepancies": 0,
                      "scope": "formal affine cycles; no legal-block realization"})


if __name__ == "__main__":
    main()
