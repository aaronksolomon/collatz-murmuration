#!/usr/bin/env python3
"""Exact fixed SP/R0 pair check; no search or integer-trajectory claim."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import time
from fractions import Fraction
from pathlib import Path

N, UWEIGHT, Z = 59, 37, 22
S_DISP = (2, 14, 26)
S_BLOCK = (2, 3, 4)
K_FLAT = 5
VISIT_CAP = 2000
WALL_CAP = 10.0

visits = 0
started = time.monotonic()

def tick(n: int = 1) -> None:
    global visits
    visits += n
    assert visits <= VISIT_CAP
    assert time.monotonic() - started <= WALL_CAP

def floors() -> tuple[int, ...]:
    return tuple((t * Z) // UWEIGHT for t in range(UWEIGHT + 1))

UF = floors()
A = tuple(UF[t + 1] - UF[t] for t in range(UWEIGHT))
D = (1 << N) - 3**UWEIGHT
LAMBDA = Fraction(1 << N, 3**UWEIGHT)

def profile(support: tuple[int, ...]) -> tuple[int, ...]:
    p = [0] * (UWEIGHT + 1)
    for t in support:
        p[t] = 1
    return tuple(p)

def legal(p: tuple[int, ...]) -> bool:
    tick(UWEIGHT)
    return (
        len(p) == UWEIGHT + 1
        and p[0] == p[-1] == 0
        and all(p[t] >= 0 and p[t + 1] <= p[t] + A[t] for t in range(UWEIGHT))
    )

def rho(p: tuple[int, ...]) -> int:
    tick(UWEIGHT)
    return sum((1 << (t + UF[t] - p[t])) * 3 ** (UWEIGHT - 1 - t)
               for t in range(UWEIGHT))

def first_cell_mass(t: int) -> int:
    tick()
    return (1 << (t + UF[t] - 3)) * 3 ** (UWEIGHT - 1 - t)

def ideal_mass_height_one(p: tuple[int, ...]) -> int:
    return sum(first_cell_mass(t) for t in range(1, UWEIGHT) if p[t])

def longest_zero_vertices(p: tuple[int, ...]) -> int:
    best = cur = 0
    for h in p:
        tick()
        if h == 0:
            cur += 1
            best = max(best, cur)
        else:
            cur = 0
    return best

def word(p: tuple[int, ...]) -> str:
    tick(UWEIGHT)
    return "".join("1" + "0" * (A[t] + p[t] - p[t + 1])
                   for t in range(UWEIGHT))

def digest_parent(parent: tuple[int, ...]) -> str:
    payload = json.dumps(
        {"n": N, "u": UWEIGHT, "z": Z, "L": list(parent)},
        sort_keys=True, separators=(",", ":")
    ).encode()
    return hashlib.sha256(payload).hexdigest()

def record(name: str, support: tuple[int, ...]) -> dict:
    p = profile(support)
    assert legal(p)
    parent = tuple(UF[:-1]) + (0,)
    assert legal(parent)
    assert all(p[t] <= parent[t] for t in range(UWEIGHT + 1))
    m = ideal_mass_height_one(p)
    r = rho(p)
    rho0 = rho((0,) * (UWEIGHT + 1))
    assert rho0 - r == 4 * m
    zverts = longest_zero_vertices(p)
    w = word(p)
    assert len(w) == N and w.count("1") == UWEIGHT
    return {
        "name": name,
        "support": list(support),
        "profile": list(p),
        "sigma": sum(1 for h in p if h > 0),
        "mass": str(m),
        "rho": str(r),
        "word": w,
        "longest_zero_vertices": zverts,
        "longest_zero_transitions": zverts - 1,
        "legal": True,
        "contained_in_common_parent": True,
    }

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    assert math.gcd(UWEIGHT, Z) == 1 and D > 1
    assert 2 * Z > UWEIGHT and 3 * Z < 2 * UWEIGHT
    assert all(A[i] + A[i + 1] >= 1 for i in range(len(A) - 1))

    disp = record("dispersed", S_DISP)
    block = record("block", S_BLOCK)
    assert disp["sigma"] == block["sigma"] == 3
    assert disp["mass"] != block["mass"]
    md, mb = int(disp["mass"]), int(block["mass"])
    assert Fraction(md, mb) < 2 * LAMBDA
    assert Fraction(mb, md) < 2 * LAMBDA
    assert disp["longest_zero_transitions"] <= 2 * K_FLAT
    assert block["longest_zero_transitions"] > 2 * K_FLAT

    parent = tuple(UF[:-1]) + (0,)
    out = {
        "schema": "cr10.heron10.sp-r0.v1",
        "status": "complete",
        "scope": "two legal rational children on one complete parent; no integer entrance or zero claim",
        "row": {"n": N, "u": UWEIGHT, "z": Z, "D": str(D),
                "lambda_num": str(1 << N), "lambda_den": str(3**UWEIGHT)},
        "k": K_FLAT,
        "common_parent_profile": list(parent),
        "common_parent_digest": digest_parent(parent),
        "profiles": [disp, block],
        "mass_ratio_disp_over_block": [md, mb],
        "mass_ratio_bound": "both directional ratios < 2*Lambda",
        "exact_mass_match": False,
        "exact_mass_match_reason": "distinct fixed-row legal profiles; mass injectivity is a theorem dependency, not re-proved by this run",
        "visits": visits,
        "search_nodes": 0,
        "elapsed_seconds": round(time.monotonic() - started, 6),
        "not_verified": [
            "ordinary_integer_entrance",
            "positive_zero_parent",
            "actual_survivor_population",
            "contiguous_original_parent_chain",
        ],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    tmp = args.output.with_suffix(".tmp")
    tmp.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    tmp.replace(args.output)
    print(json.dumps({"status": "complete", "visits": visits, "output": str(args.output)}))

if __name__ == "__main__":
    main()
