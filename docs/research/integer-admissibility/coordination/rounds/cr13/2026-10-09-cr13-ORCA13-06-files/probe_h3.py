#!/usr/bin/env python3
"""Bounded exact common lower-subeigenvector search for height-three transfers.

Prerecord: ORCA13/06-files/run.md Phase B.
"""
from __future__ import annotations

import math


def mm(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    n = len(a)
    return [[sum(a[i][k] * b[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def mv(a: list[list[int]], b: list[int]) -> list[int]:
    return [sum(x * y for x, y in zip(row, b)) for row in a]


def powm(a: list[list[int]], k: int) -> list[list[int]]:
    n = len(a)
    out = [[int(i == j) for j in range(n)] for i in range(n)]
    for _ in range(k):
        out = mm(out, a)
    return out


def ratio(a: list[list[int]], w: list[int]) -> tuple[float, float]:
    av = mv(a, w)
    return (min(av[i] / w[i] for i in range(len(w))),
            max(av[i] / w[i] for i in range(len(w))))


def main() -> None:
    h = 3
    t0 = [[int(j <= i) for j in range(h + 1)] for i in range(h + 1)]
    t1 = [[int(j <= i + 1) for j in range(h + 1)] for i in range(h + 1)]
    a4 = mm(t1, powm(t0, 4))
    a5 = mm(t1, powm(t0, 5))
    print("A4=", a4)
    print("A5=", a5)
    print("exact a4^2 trace=", sum(mm(a4, a4)[i][i] for i in range(h + 1)))
    w = [1] * (h + 1)
    tested = 0
    found: tuple[int, list[int]] | None = None
    best = (-1.0, [1] * 4)
    for iteration in range(1, 201):
        w = mv(a4, w)
        low = min(w)
        wf = [x / low for x in w]
        for scale in (1, 10, 100, 1000, 10_000, 100_000, 1_000_000):
            cand = [max(1, round(v * scale)) for v in wf]
            tested += 1
            r4min, _ = ratio(a4, cand)
            r5min, _ = ratio(a5, cand)
            metric = min(r4min / 16, r5min / 28)
            if metric > best[0]:
                best = (metric, cand)
            if r4min >= 16 and r5min >= 28:
                found = (iteration, cand)
                break
        if found:
            break
        # avoid huge integer growth; exact rational direction up to current iteration;
        # replace with a bounded proportional integer direction every 10 rounds.
        if iteration % 10 == 0:
            w = [max(1, round(v * 1_000_000)) for v in wf]
        if iteration in (1, 2, 5, 10, 20, 50, 100, 200):
            print("iteration", iteration, "A4 min/max", ratio(a4, w),
                  "A5 min/max", ratio(a5, w), flush=True)
    print("candidates_tested=", tested, "best_normalized_metric=", best)
    if found:
        t, w = found
        print("CERTIFIED_COMMON_SUBEIGENVECTOR iter=", t, "w=", w,
              "A4*w=", mv(a4, w), "A5*w=", mv(a5, w),
              "A4 ratios=", ratio(a4, w), "A5 ratios=", ratio(a5, w))
    else:
        print("NO_CERTIFICATE_AT_THRESHOLDS_16_28")
        w = best[1]
        print("BEST witness", w, "A4*w=", mv(a4, w), "A5*w=", mv(a5, w),
              "A4 ratios=", ratio(a4, w), "A5 ratios=", ratio(a5, w))
    print("RESULT=COMPLETE_BOUNDED_SEARCH, not a global legal factor theorem")


if __name__ == "__main__":
    main()
