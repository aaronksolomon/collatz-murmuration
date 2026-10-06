"""Bounded exact residue projection, not a full-mass or cycle search."""

from __future__ import annotations

import json
import math
import time
from pathlib import Path

ROWS = ((8, 5), (11, 7), (13, 8), (17, 10))
DEPTHS = (4, 5, 6)
OUTPUT = Path("working_data/lop8-cr08/l23-seam-lift")


def passing_cases(allowed: set[int], modulus: int) -> list[list[int]]:
    passing = []
    for r in range(2, modulus + 5):
        if r % 8 not in (2, 4):
            continue
        plus = {m % modulus for m in range(1, r + 1) if m % 8 in (0, 2, 4, 7)}
        for q in range(6, modulus, 8):
            minus = {m % modulus for m in range(q + 1, q + r + 1) if m % 8 in (0, 2, 4, 7)}
            if plus | minus <= allowed:
                passing.append([r, q])
    return passing


def case(u: int, z: int, depth: int) -> dict:
    n = u + z
    d = 2**n - 3**u
    if math.gcd(u, z) != 1 or not (u < 2 * z and 3 * z < 2 * u and d > 1):
        raise ValueError("Row outside registered domain")
    modulus = 2**depth
    cells = sorted(
        (u + a - b - 3, a, b)
        for a in range(1, z)
        for b in range(1, u)
        if a * u + b * z <= u * z and u + a - b - 3 < depth
    )
    if len(cells) > 16 or any(e < 0 for e, _, _ in cells):
        raise ValueError("Cell cap or integral-weight domain exceeded")
    predecessors = [sum(1 << j for j, (_, c, e) in enumerate(cells) if c >= a and e >= b) for _, a, b in cells]
    weights = [2**e * 3 ** (b - 1) for e, _, b in cells]
    ideals = [
        mask
        for mask in range(1 << len(cells))
        if all(not mask & (1 << i) or mask & pred == pred for i, pred in enumerate(predecessors))
    ]
    masses = {mask: sum(w for i, w in enumerate(weights) if mask & (1 << i)) % modulus for mask in ideals}
    seam = sum(1 << i for i, (e, _, _) in enumerate(cells) if e < 3)
    if seam.bit_count() != 3:
        raise ValueError("Expected the canonical three-cell seam")
    lift = {m for m in range(modulus) if m % 8 in (0, 2, 4, 7)}
    inverse = pow(d, -1, modulus)
    records = []
    for parent in ideals:
        if parent & seam != seam:
            continue
        allowed = {(masses[parent] - masses[child]) * inverse % modulus for child in ideals if child & parent == child}
        if not allowed <= lift:
            raise ValueError("Projection disagrees with RR-R61")
        passing = passing_cases(allowed, modulus)
        records.append(
            {"parent_mask": parent, "allowed": sorted(allowed), "full_lift": allowed == lift, "passing": passing}
        )
    return {
        "u": u,
        "z": z,
        "K": depth,
        "D_mod": d % modulus,
        "cells": cells,
        "weights_mod": [w % modulus for w in weights],
        "ideal_count": len(ideals),
        "parent_count": len(records),
        "full_lift_count": sum(r["full_lift"] for r in records),
        "max_allowed_count": max(len(r["allowed"]) for r in records),
        "required_full_lift_count": len(lift),
        "parents": records,
    }


def main() -> None:
    started = time.monotonic()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    summary = []
    with (OUTPUT / "cases.jsonl").open("x") as stream:
        for u, z in ROWS:
            for depth in DEPTHS:
                if time.monotonic() - started > 30:
                    raise TimeoutError("Registered 30-second cap exceeded")
                record = case(u, z, depth)
                stream.write(json.dumps(record, sort_keys=True) + "\n")
                stream.flush()
                compact = {k: v for k, v in record.items() if k not in ("cells", "weights_mod", "parents")}
                compact["full_lift_masks"] = [p["parent_mask"] for p in record["parents"] if p["full_lift"]]
                compact["some_pass_count"] = sum(bool(p["passing"]) for p in record["parents"])
                summary.append(compact)
                print(json.dumps(compact, sort_keys=True), flush=True)
    with (OUTPUT / "summary.json").open("x") as stream:
        json.dump(
            {"status": "completed", "cases": summary, "elapsed_seconds": time.monotonic() - started},
            stream,
            indent=2,
            sort_keys=True,
        )
        stream.write("\n")
    print("completed", flush=True)


if __name__ == "__main__":
    main()
