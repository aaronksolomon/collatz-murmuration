#!/usr/bin/env python3
"""Bounded exact-integer audit of OAK03 LG1/LE1. No global cycle search."""
from __future__ import annotations

import argparse
from itertools import product
import json
from pathlib import Path


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError("v2 needs a positive integer")
    return (n & -n).bit_length() - 1


def reference_core(r: int, word: tuple[int, ...]) -> int:
    exps = (1,) * r + word
    E = sum(exps)
    R = len(exps)
    rho = 0
    partial = 0
    for j, e in enumerate(exps):
        rho += 3 ** (R - j - 1) * (1 << partial)
        partial += e
    modulus = 1 << (E + 2)
    source = ((3 * (1 << E) - rho) * pow(3, -R, modulus)) % modulus
    assert (source + 1) % (1 << (r + 1)) == 0
    core = ((source + 1) >> (r + 1)) % (1 << (sum(word) + 1))
    assert core % 2 == 1
    return core


def actual_prefix(r: int, word: tuple[int, ...], b: int) -> int | None:
    x = (1 << (r + 1)) * b - 1
    for e in (1,) * r + word[:-1]:
        y = 3 * x + 1
        if v2(y) != e:
            return None
        x = y >> e
        if x <= 0 or x % 2 == 0:
            return None
    return x


def candidate_image(r: int, word: tuple[int, ...], b: int) -> int:
    R = r + len(word)
    K = sum(word)
    numerator = 3 ** R * b
    return 2 * ((numerator + (1 << K) - 1) // (1 << K)) - 1


def run(max_r: int, max_ell: int, max_q: int, max_e: int) -> dict:
    counts = dict(words=0, le1_escapes=0, le1_failures=0, 
                  exponent_two_prefixes=0, exponent_two_accepted=0,
                  exponent_two_failures=0)
    falsifiers: list[dict] = []
    first_escape = None
    for r in range(1, max_r + 1):
        for ell in range(1, max_ell + 1):
            for word in product(range(2, max_e + 1), repeat=ell):
                if sum(e - 2 for e in word) > max_q:
                    continue
                counts["words"] += 1
                K = sum(word)
                R = r + ell
                b0 = reference_core(r, word)
                modulus = 1 << (K + 1)
                k0 = (3 ** R * b0) % (1 << K)
                if (3 ** R * b0) % modulus != (1 << K) + k0:
                    falsifiers.append(dict(kind="reference-reset", r=r, word=word, b0=b0))
                e = word[-1]
                S = 1 << (K - e)
                if e >= 3:
                    residue = ((1 << K) + k0 - 2 * S) % modulus
                    b = residue * pow(3, -R, modulus) % modulus
                    v = actual_prefix(r, word, b)
                    y = candidate_image(r, word, b)
                    defect = (1 << e) * y - 3 * v if v is not None else None
                    ok = (v is not None and b % 2 == 1 and
                          y % 4 == 3 and y % 3 != 0 and
                          defect == 5 and v2(3 * v + 1) == 2)
                    counts["le1_escapes"] += int(ok)
                    if not ok:
                        counts["le1_failures"] += 1
                        falsifiers.append(dict(kind="le1", r=r, word=word,
                                               b=b, v=v, y=y, defect=defect))
                    if ok and first_escape is None:
                        first_escape = dict(r=r, word=word, b=b, source=(1 << (r + 1))*b-1,
                                            prelast=v, rounded=y, residual=defect)
                elif ell >= 3:
                    for b in range(1, modulus, 2):
                        v = actual_prefix(r, word, b)
                        if v is None:
                            continue
                        counts["exponent_two_prefixes"] += 1
                        y = candidate_image(r, word, b)
                        defect = (1 << e) * y - 3 * v
                        if y % 4 == 3 and y % 3 != 0 and defect > 0:
                            counts["exponent_two_accepted"] += 1
                            if defect != 1:
                                counts["exponent_two_failures"] += 1
                                falsifiers.append(dict(kind="lg1",r=r,word=word,b=b,
                                                       prelast=v,rounded=y,residual=defect))
    return dict(domain=dict(max_r=max_r,max_ell=max_ell,max_q=max_q,max_e=max_e),
                counts=counts, first_escape=first_escape,
                smallest_falsifiers=falsifiers[:5],total_falsifiers=len(falsifiers))


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--max-r", type=int, default=3)
    p.add_argument("--max-ell", type=int, default=4)
    p.add_argument("--max-q", type=int, default=3)
    p.add_argument("--max-e", type=int, default=5)
    p.add_argument("--output", default="summary.json")
    args = p.parse_args()
    if not (1 <= args.max_r <= 4 and 1 <= args.max_ell <= 4 and
            0 <= args.max_q <= 4 and 3 <= args.max_e <= 5):
        raise SystemExit("outside preregistered bounded domain")
    summary = run(args.max_r, args.max_ell, args.max_q, args.max_e)
    Path(args.output).write_text(json.dumps(summary, indent=2) + "\n", encoding="utf8")
    print(json.dumps(summary, indent=2))
    if summary["total_falsifiers"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
