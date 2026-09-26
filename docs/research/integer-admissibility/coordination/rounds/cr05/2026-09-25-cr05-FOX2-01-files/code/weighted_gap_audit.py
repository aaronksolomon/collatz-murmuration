#!/usr/bin/env python3
"""Preregistered FOX2 CR05 W1/W2 combinatorial audit, standard library only."""
from __future__ import annotations

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, gcd, log2
from pathlib import Path
import hashlib
import json
import platform
import sys
import time

if not __debug__:
    raise RuntimeError("Run without -O; assertions are part of this audit.")


def rises(word: tuple[int, ...], cyclic: bool = False) -> list[int]:
    stop = len(word) if cyclic else len(word) - 1
    return [i for i in range(stop) if word[(i + 1) % len(word)] == word[i] + 1]


def short_count(word: tuple[int, ...]) -> int:
    rr = rises(word)
    return sum(2 <= b - a <= 5 for a, b in zip(rr, rr[1:]))


def record_counts(word: tuple[int, ...]) -> Counter[int]:
    """Equal-base consecutive cyclic rises, including the wrap pair."""
    u = len(word)
    rr = rises(word, cyclic=True)
    answer: Counter[int] = Counter()
    if not rr:
        return answer
    for j, a in enumerate(rr):
        b = rr[(j + 1) % len(rr)]
        d = (b - a) % u or u
        if 2 <= d <= 5 and word[a] == word[b]:
            answer[d] += 1
    return answer


def binary_polynomials(qmax: int) -> tuple[list[Counter[int]], int]:
    direct: list[Counter[int]] = []
    total = 0
    for q in range(qmax + 1):
        hist: Counter[int] = Counter()
        for w in product((0, 1), repeat=q + 1):
            hist[short_count(w)] += 1
            total += 1
        direct.append(hist)
    # Coefficients of 1/(1-F); integer polynomials in the short-link weight.
    renewal: list[Counter[int]] = [Counter({0: 1})]
    for n in range(1, qmax + 1):
        cur: Counter[int] = Counter()
        for d in range(2, n + 1):
            for s, count in renewal[n - d].items():
                cur[s + int(d <= 5)] += (d - 1) * count
        renewal.append(cur)
    for q, actual in enumerate(direct):
        expected: Counter[int] = Counter({0: q + 2})
        for n in range(q):
            for s, count in renewal[n].items():
                expected[s] += comb(q + 2 - n, 3) * count
        assert actual == expected, (q, actual, expected)
    return direct, total


def constant_audit(histograms: list[Counter[int]]) -> dict[str, object]:
    z, tau = F(3, 5), F(1, 8)
    short = sum((d - 1) * z**d for d in range(2, 6))
    f = z**2 / (1-z)**2 - (1-tau)*short
    g = (2-z)/(1-z)**2 + z/(1-z)**4/(1-f)
    assert f == F(2952, 3125)
    assert g == F(1196095, 2768) < 512
    values = []
    for q, hist in enumerate(histograms):
        h = sum(F(count) * tau**s for s, count in hist.items())
        assert h * z**q <= g < 512
        values.append(str(h))
    return {"F": str(f), "G": str(g), "G_below_512": True,
            "Hq_at_one_eighth": values,
            "density_illustration_only": log2(27/25)/6}


def cyclic_binary_audit() -> dict[str, int]:
    words = pairs = tested_windows = 0
    for u in range(2, 13):
        for w in product((0, 1), repeat=u):
            words += 1
            sd = record_counts(w)
            for q in range(1, u):
                pairs += 1
                observed = 0
                for t in range(u):
                    window = tuple(w[(t+i) % u] for i in range(q+1))
                    observed += short_count(window)
                    tested_windows += 1
                expected = sum(max(q-d, 0)*count for d, count in sd.items())
                assert observed == expected, (u, q, w, observed, expected)
    return {"words": words, "word_horizons": pairs,
            "windows": tested_windows, "discrepancies": 0}


def mixed_height_audit() -> dict[str, int]:
    candidates = legal = tested = eligible = 0
    for u in range(3, 8):
        for w in product((0, 1, 2), repeat=u):
            candidates += 1
            if any(w[(i+1) % u] - w[i] > 1 for i in range(u)):
                continue
            legal += 1
            sd = record_counts(w)
            for q in range(1, u):
                observed = 0
                for t in range(u):
                    win = tuple(w[(t+i) % u] for i in range(q+1))
                    tested += 1
                    if max(win) - min(win) <= 1:
                        normalized = tuple(x-min(win) for x in win)
                        observed += short_count(normalized)
                        eligible += 1
                expected = sum(max(q-d, 0)*count for d, count in sd.items())
                assert observed <= expected, (u, q, w, observed, expected)
    return {"candidates": candidates, "upward_step_legal": legal,
            "windows": tested, "eligible_unit_slab_windows": eligible,
            "discrepancies": 0}


def geometric_controls() -> list[dict[str, object]]:
    output = []
    target = (9, 7, 8, 9, 7)
    for n, u in ((65, 41), (485, 306), (24727, 15601)):
        assert u < n < 2*u and gcd(n, u) == 1 and 2**n - 3**u > 1
        m = [t*n//u for t in range(u+1)]
        a = [m[t+1]-m[t]-1 for t in range(u)]
        rr = []
        candidate = 1
        while candidate <= u-10:
            while candidate <= u-10 and a[candidate] == 0:
                candidate += 1
            if candidate > u-10:
                break
            rr.append(candidate)
            candidate += 8
        w = [0]*u
        for r in rr:
            w[r+1] = w[r+2] = 1
        ww = tuple(w)
        assert rises(ww, cyclic=True) == rr
        assert all(w[(t+1) % u] <= w[t]+a[t] for t in range(u))
        gaps = [(rr[(j+1) % len(rr)]-r) % u or u for j, r in enumerate(rr)]
        assert all(d >= 8 for d in gaps)
        assert sum(record_counts(ww).values()) == 0
        motifs = sum(tuple(gaps[(j+k) % len(gaps)] for k in range(5)) == target
                     for j in range(len(gaps)))
        assert motifs == 0
        output.append({"n": n, "u": u, "rise_count": len(rr),
                       "short_equal_base_pairs": 0, "five_gap_motifs": motifs,
                       "minimum_gap": min(gaps), "maximum_gap": max(gaps),
                       "legal": True, "global_screens_tested": False,
                       "integer_admission_tested": False,
                       "full_R1_survivor": False})
    return output


def main() -> None:
    started = time.perf_counter()
    h, count = binary_polynomials(15)
    print("binary polynomial comparison completed", file=sys.stderr)
    constants = constant_audit(h)
    cyc = cyclic_binary_audit()
    print("cyclic binary incidence completed", file=sys.stderr)
    mixed = mixed_height_audit()
    controls = geometric_controls()
    result = {"environment": platform.python_version(),
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "binary_words": count, "q_range": [0, 15],
              "binary_polynomials": [dict(sorted(x.items())) for x in h],
              "constants": constants, "cyclic_binary": cyc,
              "mixed_height": mixed, "geometric_controls": controls,
              "discrepancies": 0, "full_R1_survivor": False,
              "elapsed_seconds": time.perf_counter()-started}
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
