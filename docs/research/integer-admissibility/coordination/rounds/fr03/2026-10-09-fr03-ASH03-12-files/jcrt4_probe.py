#!/usr/bin/env python3
"""ASH03/12: exact original-ARR same-integer two-sided CRT at Q=4.

Finite preregistration: see adjacent run.md, published before all executions.
All output is candidate computational evidence; no unreviewed theorem promotion.
"""
import argparse
from itertools import combinations_with_replacement
from math import comb

U = (1 << 85) + (1 << 45)
FLOOR = 1 << 71
MAX_TESTS = 20_000_000
Q = 4


def ceiling(a, b):
    return -(-a // b)


def sparse_H(ell, positions, p3):
    H = 0
    prefix = 0
    i = 0
    while i < len(positions):
        j = positions[i]
        d = 1
        i += 1
        while i < len(positions) and positions[i] == j:
            d += 1
            i += 1
        H += 4 * p3[ell - 1 - j] * (1 << (2*j + prefix)) * ((1 << d) - 1)
        prefix += d
    assert prefix == Q
    return H


def independent_H(ell, positions):
    d = [0] * ell
    for j in positions:
        d[j] += 1
    p, H = 0, 0
    for j, dj in enumerate(d):
        H += 4 * 3**(ell - 1 - j) * (1 << p) * ((1 << dj) - 1)
        p += 2 + dj
    return H


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ell-min", type=int, required=True)
    ap.add_argument("--ell-max", type=int, required=True)
    ap.add_argument("--q", type=int, required=True)
    a = ap.parse_args()
    if not (42 <= a.ell_min <= a.ell_max <= 58 and a.q == Q
            and (a.ell_max - a.ell_min) <= 2):
        raise SystemExit("outside predeclared bounded domain")
    total = 0
    crt_hits = 0
    floor_hits = 0
    entrance_hits = 0
    examples = []
    for ell in range(a.ell_min, a.ell_max + 1):
        rmin = max(1, ceiling(2*ell + 5*Q - 29, 3))
        assert rmin <= 47
        E = 2*ell + Q
        m = 1 << (E + 2)
        inv3 = pow(pow(3, ell, m), -1, m)
        offset = 1 << (E + 1)
        p3 = [3**j for j in range(ell + 1)]
        controls = []
        for r in range(rmin, 48):
            t3 = 3**r
            B = t3*U // (1 << r) - 2
            assert 0 < B < m*t3 and (1 << (E+r+2)) > U
            controls.append((r, t3, pow(m, -1, t3), B))
        nwords = 0
        group_hits = 0
        group_floor = 0
        group_entrance = 0
        for pos in combinations_with_replacement(range(ell), Q):
            nwords += 1
            H = sparse_H(ell, pos, p3)
            if nwords <= 5 or nwords % 4096 == 0 or nwords == comb(ell+3, 4):
                assert H == independent_H(ell, pos), (ell, pos)
            b = ((H + offset)*inv3) % m
            for r, t3, inv2, B in controls:
                total += 1
                assert total <= MAX_TESTS, ("hard cap", total)
                y = b + m*(((-2-b)*inv2) % t3)
                if 0 < y <= B:
                    crt_hits += 1
                    group_hits += 1
                    assert (y+2) % t3 == 0
                    assert (pow(3, ell)*y-H-offset) % m == 0
                    xp = ((y+2)//t3) * (1 << r)
                    X = xp - 1
                    Vnum = pow(3, ell)*y - H
                    assert Vnum % (1 << E) == 0
                    V = Vnum // (1 << E)
                    assert 0 < X < U and V % 4 == 2
                    if X >= FLOOR and V+1 >= FLOOR:
                        floor_hits += 1
                        group_floor += 1
                    if y % 4 == 0:
                        entrance_hits += 1
                        group_entrance += 1
                    if len(examples) < 30:
                        examples.append((ell, Q, r, pos, y, X, V))
        assert nwords == comb(ell+Q-1, Q)
        assert (nwords*len(controls)) <= MAX_TESTS
        print("ell=%d Q=%d words=%d renewals=%d tests=%d crt=%d floor=%d entrance4=%d"
              % (ell, Q, nwords, len(controls), nwords*len(controls),
                 group_hits, group_floor, group_entrance), flush=True)
    print("TOTAL tests=%d crt=%d floor=%d entrance4=%d"
          % (total, crt_hits, floor_hits, entrance_hits), flush=True)
    for example in examples:
        print("SURVIVOR", example, flush=True)


if __name__ == "__main__":
    main()
