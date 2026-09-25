#!/usr/bin/env python3
"""Exact, bounded ORCA2/02 checks. See ../run.md before executing.

This does not replay TP4 or search for integer cycles. The negative-D auxiliary
row (19,12) tests algebra only, never the positive-source ceiling.
"""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timezone
from fractions import Fraction as F
import hashlib
import json
from math import comb, gcd
from pathlib import Path
import sys

KS = (32, 128, 400, 5243)
T = (1, 10, 17, 25, 34, 41)
LOW, HIGH = F(317, 200), F(233, 147)


def ceil_log2(n: int) -> int:
    return (n - 1).bit_length()


def constant_checks() -> dict:
    assert 2**3517 > 196611**200
    assert 2**8 * 10**5 < 31**5
    floors = [(317*j)//200 for j in range(46)]
    margins = []
    for j, f in enumerate(floors):
        assert F(f) <= LOW*j
        margin = F(f+1) - HIGH*j - F(1, 100)
        assert margin > 0
        margins.append(margin)
    assert floors[44]-floors[43]-1 == 0
    assert floors[45]-floors[44]-1 == 1
    return {"prefix_floors": floors, "minimum_upper_margin": str(min(margins)),
            "power_certificates": [True, True],
            "base14_ceiling": str(F(2**15 * 65536, 3)),
            "positive_root_floor": str(sum(F(3**(j-1), 2**((8*j+4)//5))
                                               for j in range(1, 6)))}


def construct(n: int, u: int, a: bytearray, p: int, base: int,
              variant: int) -> tuple[bytearray, list[tuple[int, int]], list[int]]:
    H = ceil_log2(n)
    assert 1 <= base <= min(14, H-3)
    q = bytearray(u+1)
    for t in range(u):
        q[t+1] = q[t]+1 if a[t] else 0
    assert max(q) <= 2
    L = bytearray(H+x for x in q)

    def ramp(start: int, height: int) -> int:
        t = start
        L[t] = height
        while L[t] < H:
            L[t+1] = L[t] + a[t]
            t += 1
        while a[t-1] != 0:
            L[t+1] = H
            t += 1
        assert L[t] == H and q[t] == 0
        return t

    join0 = ramp(0, 0)
    L[p-1] = base-1
    L[p:p+46] = bytes([base])*46
    ks = (2, 3, 2, 2, 2, 1) if variant == 0 else (3, 2, 2, 2, 2, 1)
    for t, k in zip(T, ks):
        L[p+t+1:p+t+k+1] = bytes([base+1])*k
    L[p+45] = base+1
    join1 = ramp(p+45, base+1)
    L[u-64:u+1] = bytes(65)
    bad = ((0, join0), (p-2, join1), (u-64, u))
    patches = []
    for c in range(0, u-199, 200):
        if any(c <= hi and c+199 >= lo for lo, hi in bad):
            continue
        r = next(t for t in range(c+10, c+14) if a[t-1] == 0)
        s = next(t for t in range(r+4, r+7) if a[t-1] == 0)
        assert a[r] == a[s] == 1 and 4 <= s-r <= 6
        assert q[r] == q[s] == 0
        patches.append((r, s))
    M = len(patches)
    high = set(range(M//2)) if variant == 0 else set(range(M-M//2, M))
    for j, (r, s) in enumerate(patches):
        L[r:s+1] = bytes([H])*(s-r+1)
        L[r+1] = H+1
        L[r+2] = H + (j in high)
    assert join0 <= 2*H+4 and join1 <= p+2*H+48
    return L, patches, [join0, join1]


def profile_checks(n: int, u: int, a: bytearray, p: int, base: int,
                   L: bytearray, patches: list[tuple[int, int]]) -> tuple[dict, bytes]:
    H = ceil_log2(n)
    heights = Counter()
    weighted = [0]*(H+3)
    rises = bytearray(u)
    anchors = bytearray(u)
    anchors[0] = anchors[1] = anchors[u-1] = 1
    chi = 0
    gap_sum = 0
    for t in range(u):
        h, hp = L[t], L[t+1]
        assert hp <= h+a[t], (n, u, p, base, t, h, hp, a[t])
        assert h <= H+2
        heights[h] += 1
        weighted[h] += 1+a[t-1]
        chi += (h != hp)
        gap_sum += a[t]+h-hp
        if hp > h:
            assert hp == h+1
            rises[t] = 1
            anchors[t] = anchors[(t+1) % u] = 1
    R = sum(rises)
    assert L[0] == L[u] == 0 and gap_sum == n-u
    assert 3*R >= n, ("rise density", n, u, R)
    assert chi >= R
    assert rises[1] and rises[3]  # excludes the old canonical TP4 prefix
    assert rises[p-1] and rises[p+44]
    assert L[p] == L[p+1] == base and L[p+44] == base
    assert L[p+43] in (base, base+1)
    assert tuple(j for j in range(43) if rises[p+j]) == T
    for t in T:
        assert L[p+t] == base and L[p+t+1] == base+1
    assert a[-1]+L[u-1] == 1  # terminal g=1; G25 passes at root 91 mod 108
    N, s = [], 0
    for value in weighted:
        s += value
        N.append(s)
    assert N[-1] == n
    assert all(N[h] <= 8*h+260 for h in range(H))
    assert 4*R > n  # sufficient for G1/G17 since b>=4 and chi>=R
    assert all(N[h] <= (2*(h+4)+1)*3**(h+4) for h in range(H+3))
    M = len(patches)
    if u >= 2**20:
        assert 400*M >= u
    exponent = max(0, M-ceil_log2(M+1))
    assert comb(M, M//2) >= 2**exponent
    digest = hashlib.sha256(rises)
    digest.update(bytes(h if anchors[t] else 0 for t, h in enumerate(L[:-1])))
    digest.update(json.dumps(sorted(heights.items())).encode())
    digest.update(b"terminal-gap=1")
    summary = {"R": R, "chi": chi, "histogram": dict(sorted(heights.items())),
               "physical_low_counts": N, "R_minus_n_over_3": str(F(3*R-n, 3)),
               "G1_G17_margin_lower": 4*R-n,
               "source_hash": hashlib.sha256(L).hexdigest(),
               "record_hash": digest.hexdigest(), "patches": M,
               "family_count_bit_length": comb(M, M//2).bit_length(),
               "family_lower_power_of_two": exponent,
               "final_guard": [L[p+42], L[p+43], L[p+44]],
               "old_canonical_TP4_prefix": False}
    return summary, digest.digest()


def row_checks(k: int, floors: list[int]) -> dict:
    n, u = 317*k+233, 200*k+147
    assert 200*n-317*u == 1 and gcd(n, u) == 1
    assert LOW < F(n, u) <= HIGH < F(65, 41)
    H, B = ceil_log2(n), 4*ceil_log2(n)+100
    a = bytearray(((t+1)*n)//u - (t*n)//u - 1 for t in range(u))
    eligible = []
    comparisons = 0
    for p in range(u):
        if 100*((p*n) % u) >= u:
            continue
        eligible.append(p)
        mp = (p*n)//u
        for j, f in enumerate(floors):
            assert ((p+j)*n)//u-mp == f
            comparisons += 1
    assert len(eligible) == (u+99)//100
    p = next(p for p in eligible if B <= p <= u-B)
    assert a[p-1] == 1 and a[p] == 0 and a[p+43] == 0 and a[p+44] == 1
    all_profiles = []
    for base in (1, min(14, H-3)):
        previous = None
        for variant in (0, 1):
            L, patches, joins = construct(n, u, a, p, base, variant)
            summary, record = profile_checks(n, u, a, p, base, L, patches)
            if previous is not None:
                assert record == previous[0] and summary["source_hash"] != previous[1]
            previous = (record, summary["source_hash"])
            summary.update(base=base, variant=variant, ramp_joins=joins)
            all_profiles.append(summary)
    return {"k": k, "n": n, "u": u, "H": H, "p": p,
            "eligible_phases": len(eligible), "coefficient_comparisons": comparisons,
            "uniform_onset": u >= 2**20, "profiles": all_profiles}


def green_checks() -> dict:
    rows = {(19, 12), (27, 17), (65, 41)}
    rows |= {(n, u) for u in range(5, 31) for n in range(u+1, 2*u)
             if gcd(n, u) == 1 and LOW <= F(n, u) < F(8, 5)}
    counts = dict(rows=len(rows), positive_rows=0, algebra_coordinates=0,
                  positive_ceiling_coordinates=0, negative_controls=[])
    for n, u in sorted(rows):
        m = [(t*n)//u for t in range(2*u+1)]
        D = 2**n-3**u
        y = [F(1, 2+(t % 5)) for t in range(u)]
        root = sum(F(2**m[t]*3**(u-1-t), D)*y[t] for t in range(u))
        M0 = sum(F(2**m[t]*3**(u-1-t), D) for t in range(u))
        for p in range(u):
            v = sum(F(2**(m[p+j]-m[p])*3**(u-1-j), D)*y[(p+j) % u]
                    for j in range(u))
            prefix = sum(F(2**m[j]*3**(u-1-j), D)*y[j] for j in range(p))
            A = F(3**p, 2**m[p])
            assert v == A*(root+F(D, 3**u)*prefix)
            counts["algebra_coordinates"] += 1
            if D > 0:
                Mp = sum(F(2**(m[p+j]-m[p])*3**(u-1-j), D) for j in range(u))
                assert 0 < v <= Mp < 2*M0
                counts["positive_ceiling_coordinates"] += 1
        if D > 0:
            counts["positive_rows"] += 1
        else:
            counts["negative_controls"].append([n, u, "algebra only; ceiling inapplicable"])
    return counts


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    out = {"source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
           "python": sys.version, "started_utc": datetime.now(timezone.utc).isoformat(),
           "rows": [], "failures": 0}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    def checkpoint() -> None:
        args.output.write_text(json.dumps(out, indent=2, sort_keys=True)+"\n")
    try:
        out["constants"] = constant_checks()
        checkpoint()
        for k in KS:
            result = row_checks(k, out["constants"]["prefix_floors"])
            out["rows"].append(result)
            checkpoint()
            print(f"k={k}: u={result['u']} p={result['p']} phases={result['eligible_phases']}", flush=True)
        out["green"] = green_checks()
        out["finished_utc"] = datetime.now(timezone.utc).isoformat()
        out["total_profiles"] = sum(len(r["profiles"]) for r in out["rows"])
        out["total_temporal_vertices"] = sum(r["u"]*len(r["profiles"]) for r in out["rows"])
        checkpoint()
    except Exception as exc:
        out["failures"] += 1
        out["failure"] = repr(exc)
        checkpoint()
        raise


if __name__ == "__main__":
    main()
