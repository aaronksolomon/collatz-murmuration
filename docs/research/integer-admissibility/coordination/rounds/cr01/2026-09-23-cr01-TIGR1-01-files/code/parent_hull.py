#!/usr/bin/env python3
"""Exact PS-hull witnesses for TIGR1-H1. These are NOT realized Collatz cycles."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform
import sys
from fractions import Fraction
from pathlib import Path
from typing import TextIO


def emit(stream: TextIO, event: dict) -> None:
    line = json.dumps(event, sort_keys=True, separators=(",", ":"))
    stream.write(line + "\n")
    stream.flush()
    print(line, flush=True)


def ceil_div(a: int, b: int) -> int:
    return -(-a // b)


def zigzag(d: int) -> tuple[int, ...]:
    if d < 4:
        raise ValueError("This H1 template requires d>=4")
    if d % 2 == 0:
        return tuple(range(0, d, 2)) + tuple(range(d - 1, 0, -2))
    return (0,) + tuple(range(1, d, 2)) + tuple(range(d - 1, 0, -2))


def witness(n: int, u: int, d: int) -> dict:
    if math.gcd(n, u) != 1 or not u < n < 2 * u:
        raise ValueError("Outside positive coprime row shape")
    a, b = 3**u, 2**n
    delta = b - a
    if not 0 < delta <= a // 4:
        raise ValueError("Outside the stated near-critical coefficient gate")
    positions = tuple(t * n // u for t in range(u))
    mechanical = sum(2**p * 3 ** (u - 1 - t) for t, p in enumerate(positions))
    lower = a + b // 4 - 3 * 2 ** (u - 1)
    c = 5 * 3 ** (u - 2) + 2 ** (n - 2)
    middle_min = 3 ** (u - 3) - 2 ** (u - 3)
    middle_max = (mechanical - c) // 12
    if lower != c + 12 * middle_min or (mechanical - c) % 12:
        raise ValueError("PS hull formula discrepancy")
    q = zigzag(d)
    if sorted(q) != list(range(d)):
        raise ValueError("Template is not a permutation")
    q_next = q[1:] + q[:1]
    eta = tuple(b * y - a * x for x, y in zip(q, q_next))
    width = 12 * (max(eta) - min(eta))
    fitting_slack = mechanical - lower - width - 12 * delta
    if fitting_slack <= 0:
        raise ValueError("Exact hull-fitting gate did not pass; do not extrapolate H1")
    r = 7 + 12 * ceil_div(lower - 12 * min(eta) - 7 * delta, 12 * delta)
    states = tuple(r + 12 * x for x in q)
    labels = tuple(delta * r + 12 * y for y in eta)
    for x, y, label in zip(states, states[1:] + states[:1], labels):
        if min(x, y) <= 0 or x % 12 != 7 or y % 12 != 7:
            raise ValueError("Invalid positive CRT state")
        if label != b * y - a * x or not lower <= label <= mechanical:
            raise ValueError("Invalid edge label or hull")
        if not lower <= delta * x <= mechanical:
            raise ValueError("State outside actual canonical root window")
        if (9 * x + 5) % 4 or (4 * y - 1) % 3 or (label - c) % 12:
            raise ValueError("Boundary/middle divisibility discrepancy")
        middle = (label - c) // 12
        if not middle_min <= middle <= middle_max:
            raise ValueError("Middle target outside attained hull")
    expected_width = 12 * (4 * a + (d - (3 if d % 2 == 0 else 2)) * delta)
    energy = sum((y - x) ** 2 for x, y in zip(states, states[1:] + states[:1]))
    var_num = d * sum(x * x for x in labels) - sum(labels) ** 2
    lower_var_num = (Fraction(delta * delta * (d * d - 1), 12)
                     + a * b * Fraction(4 * d - 6, d)) * 144 * d * d
    if width != expected_width or energy != 144 * (4 * d - 6) or var_num != lower_var_num:
        raise ValueError("Width/energy/variance equality discrepancy")
    # This is only one diagnostic block, not a cycle search.
    actual, bits = states[0], []
    for _ in range(n):
        bit = actual % 2
        bits.append(bit)
        actual = (3 * actual + 1) // 2 if bit else actual // 2
    actual_word = "".join(map(str, bits))
    payload = {"states": states, "labels": labels}
    payload_hash = hashlib.sha256(json.dumps(payload, sort_keys=True,
                                             separators=(",", ":")).encode()).hexdigest()
    return {
        "event": "witness", "n": n, "u": u, "d": d, "r": r, "h": 12,
        "max_state": max(states), "root_cap_floor": mechanical // delta,
        "integer_lower_root": ceil_div(lower, delta),
        "all_edge_checks": d, "positive_fitting_slack": str(fitting_slack),
        "label_min": str(min(labels)), "label_max": str(max(labels)),
        "rho_minus": str(lower), "rho_plus": str(mechanical),
        "D": str(delta), "width": str(width), "variance_numerator": str(var_num),
        "variance_denominator": d*d, "squared_jump_energy": energy,
        "exact_variance_lower_bound_attained": True,
        "passes_general_u400_gate": u >= 400,
        "passes_d_le_A_over_D_gate": d * delta <= a,
        "state_label_payload_sha256": payload_hash,
        "first_prescribed_endpoint": states[1], "actual_n_step_endpoint": actual,
        "actual_n_step_weight": sum(bits),
        "actual_first_block_matches_prescribed_endpoint": actual == states[1],
        "actual_first_block_word": actual_word,
        "scope": "shared PS hull and exact integer seams; middle occupancy not asserted",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("x", encoding="utf-8") as stream:
        emit(stream, {"event": "start", "python": sys.version,
                      "platform": platform.platform(), "row": [485,306]})
        total = 0
        try:
            for d in (4, 5, 1000):
                emit(stream, witness(485, 306, d))
                total += d
        except Exception as exc:
            emit(stream, {"event": "failure", "completed_edge_checks": total,
                          "error": str(exc)})
            raise
        emit(stream, {"event": "complete", "witnesses": 3, "edge_checks": total,
                      "discrepancies": 0, "actual_Collatz_cycles_claimed": 0})


if __name__ == "__main__":
    main()
