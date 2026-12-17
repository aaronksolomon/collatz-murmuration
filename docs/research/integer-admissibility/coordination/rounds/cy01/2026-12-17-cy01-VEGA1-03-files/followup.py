"""VEGA1/03 Run 3: follow-up to the two deviations of Run 2."""

import random
import time
from math import gcd, sqrt

import numpy as np

from interior import find_cycles, midrank, s2, T, trits

random.seed(20261218)
T0 = time.time()


def a_exact():
    for k in range(2, 19):
        carry = digit = 0
        for x in range(1, 1 << k, 2):
            d = (3 * (x & ((1 << k) - 1)) + 1) >> k
            dp = (3 * (x & ((1 << (k - 1)) - 1)) + 1) >> (k - 1)
            if d == 1:
                assert dp in (0, 2)
                if dp == 2:
                    carry += 1
                else:
                    digit += 1
        assert carry - digit == 1, (k, carry, digit)
        # P(t_k = 2) - P(t_k = 0) = 2^-(k-1)
        two = sum(1 for x in range(1, 1 << k, 2) if (3 * x + 1) >> k == 2)
        zero = sum(1 for x in range(1, 1 << k, 2) if (3 * x + 1) >> k == 0)
        assert two - zero == 1, k
    print("A(i) PASS: for 2 <= k <= 18, among odd residues mod 2^k, carry-origin ones at cut k exceed digit-origin ones by exactly 1; and #(t_k = 2) - #(t_k = 0) = 1")


def a_orbits():
    ms = [0, 1, 2, 4, 8, 16]
    carry = {m: 0 for m in ms}
    ones = {m: 0 for m in ms}
    for _ in range(3000):
        x = random.getrandbits(255) | (1 << 255)
        for t in range(319):
            x = T(x)
        prev = x
        p_prev = prev & 1
        x = T(prev)
        tx, tp = trits(x), trits(prev)
        for j in range(len(tx) - 1):
            if tx[j] == 1:
                jj = j - p_prev
                assert jj >= 0
                d = tp[jj] if jj < len(tp) else 0
                assert d in (0, 2)
                for m in ms:
                    if j >= m:
                        ones[m] += 1
                        carry[m] += d == 2
    print("A(ii): 3000 fresh orbits; lowest m ternary digits left out: m, ones, carry-origin share, (carry - digit) per column, score against 1/2")
    for m in ms:
        z = (carry[m] - ones[m] / 2) / sqrt(ones[m] / 4)
        print(f"   {m:2d} {ones[m]:7d} {carry[m] / ones[m]:.5f} {(2 * carry[m] - ones[m]) / 3000:+.3f} {z:+.2f}")


def b_strata():
    pop = []
    for q in range(5, 500, 2):
        if q % 3 == 0:
            continue
        cyc, _ = find_cycles(q)
        for states in cyc:
            if gcd(states[0], q) == 1:
                pop.append((q, states))
    rows = []
    for q, states in pop:
        odd = [x for x in states if x & 1 and x.bit_length() >= 8]
        if not odd:
            continue
        n, u = len(states), sum(x & 1 for x in states)
        D = (1 << n) - 3**u
        k = abs(D) // gcd(abs(D), q)
        x = random.choice(odd)
        L = x.bit_length()
        top, bot, F = x >> (L - 2), x & 3, L - 4
        mids = range(1 << F) if F <= 14 else [random.getrandbits(F) for _ in range(8192)]
        comp = [s2((top << (L - 2)) | (m << 2) | bot) for m in mids]
        uu, var = midrank(s2(x), comp)
        rows.append((u, k, uu, var))
    def report(label, sel):
        if not sel:
            print(f"   {label:28s} N=    0")
            return
        us = np.array([r[2] for r in sel])
        vs = np.array([r[3] for r in sel])
        z = (us.sum() - 0.5 * len(us)) / sqrt(vs.sum())
        print(f"   {label:28s} N={len(us):5d} mean mid-rank of weight {us.mean():.4f}  score {z:+.2f}")
    print(f"B: weight mid-rank, one state per cycle, fresh choice; cycles used {len(rows)}")
    report("all", rows)
    report("u <= 3", [r for r in rows if r[0] <= 3])
    report("4 <= u <= 8", [r for r in rows if 4 <= r[0] <= 8])
    report("u >= 9", [r for r in rows if r[0] >= 9])
    report("k = 1", [r for r in rows if r[1] == 1])
    report("2 <= k <= 15", [r for r in rows if 2 <= r[1] <= 15])
    report("k >= 16", [r for r in rows if r[1] >= 16])
    report("u >= 9 and k >= 16", [r for r in rows if r[0] >= 9 and r[1] >= 16])
    report("u <= 8 or k <= 15", [r for r in rows if not (r[0] >= 9 and r[1] >= 16)])


if __name__ == "__main__":
    a_exact()
    a_orbits()
    b_strata()
    print(f"wall time {time.time() - T0:.1f} s")
