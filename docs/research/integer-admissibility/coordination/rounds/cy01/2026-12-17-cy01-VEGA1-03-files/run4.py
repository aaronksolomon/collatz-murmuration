"""VEGA1/03 Run 4: size and place of the two effects of Runs 2-3."""

import random
import time
from math import gcd, sqrt

import numpy as np

from interior import midrank, s2, T, trits

random.seed(20261219)
T0 = time.time()


def part_a(norb=40000):
    classes = ["j=0", "j=1", "j=2", "j=3", "4<=j<8", "8<=j<16", "s=1", "s=2", "s=3", "4<=s<8", "8<=s<16", "middle", "all"]
    idx = {c: i for i, c in enumerate(classes)}
    diff = np.zeros((norb, len(classes)))
    ones = np.zeros(len(classes))

    def cls(j, s):
        out = []
        if j < 4:
            out.append(f"j={j}")
        elif j < 8:
            out.append("4<=j<8")
        elif j < 16:
            out.append("8<=j<16")
        if s < 4:
            out.append(f"s={s}")
        elif s < 8:
            out.append("4<=s<8")
        elif s < 16:
            out.append("8<=s<16")
        if j >= 16 and s >= 16:
            out.append("middle")
        out.append("all")
        return out

    for n in range(norb):
        x = random.getrandbits(255) | (1 << 255)
        for t in range(319):
            x = T(x)
        prev = x
        p_prev = prev & 1
        x = T(prev)
        tx, tp = trits(x), trits(prev)
        top = len(tx) - 1
        for j in range(top):
            if tx[j] == 1:
                jj = j - p_prev
                d = tp[jj] if jj < len(tp) else 0
                assert jj >= 0 and d in (0, 2)
                sgn = 1 if d == 2 else -1
                for c in cls(j, top - j):
                    diff[n, idx[c]] += sgn
                    ones[idx[c]] += 1
    print(f"(a) {norb} orbits. class, ones per column, carry minus digit per column, standard error, score")
    for c in classes:
        col = diff[:, idx[c]]
        m, se = col.mean(), col.std(ddof=1) / sqrt(norb)
        print(f"   {c:9s} {ones[idx[c]] / norb:7.3f} {m:+.4f} {se:.4f} {m / se:+.2f}")
    bot = diff[:, [idx[c] for c in classes[:6]]].sum(axis=1)
    tp_ = diff[:, [idx[c] for c in classes[6:11]]].sum(axis=1)
    for nm, col in (("bottom classes together", bot), ("top classes together", tp_)):
        m, se = col.mean(), col.std(ddof=1) / sqrt(norb)
        print(f"   {nm:24s} {m:+.4f} {se:.4f} {m / se:+.2f}")


def find_cycles(q, bound_mult=64, cap=3000):
    cycles, capped = [], 0
    for x0 in range(1, bound_mult * q + 1):
        x = x0
        steps = 0
        states = [x0]
        while True:
            x = (3 * x + q) // 2 if x & 1 else x // 2
            steps += 1
            if x < x0:
                break
            if x == x0:
                cycles.append(states)
                break
            if steps >= cap:
                capped += 1
                break
            states.append(x)
    return cycles, capped


def part_b():
    rows = []
    ncyc = capped = 0
    for q in range(501, 2000, 2):
        if q % 3 == 0:
            continue
        cyc, cp = find_cycles(q)
        capped += cp
        for states in cyc:
            if gcd(states[0], q) != 1:
                continue
            ncyc += 1
            odd = [x for x in states if x & 1 and x.bit_length() >= 8]
            if not odd:
                continue
            n, u = len(states), sum(x & 1 for x in states)
            D = abs((1 << n) - 3**u)
            k = D // gcd(D, q)
            x = random.choice(odd)
            L = x.bit_length()
            top, bot, F = x >> (L - 2), x & 3, L - 4
            mids = range(1 << F) if F <= 14 else [random.getrandbits(F) for _ in range(8192)]
            comp = [s2((top << (L - 2)) | (m << 2) | bot) for m in mids]
            uu, var = midrank(s2(x), comp)
            rows.append((u, k, uu, var))
    print(f"(b) q in [501, 1999]: primitive cycles {ncyc}, used {len(rows)}, starts capped {capped}")
    def report(label, sel):
        us = np.array([r[2] for r in sel])
        vs = np.array([r[3] for r in sel])
        z = (us.sum() - 0.5 * len(us)) / sqrt(vs.sum())
        print(f"   {label:24s} N={len(us):5d} mean mid-rank of weight {us.mean():.4f}  score {z:+.2f}")
    report("all", rows)
    report("u >= 9 and k >= 16", [r for r in rows if r[0] >= 9 and r[1] >= 16])
    report("the rest", [r for r in rows if not (r[0] >= 9 and r[1] >= 16)])


if __name__ == "__main__":
    part_a()
    print(f"   part (a) wall time {time.time() - T0:.1f} s")
    part_b()
    print(f"wall time {time.time() - T0:.1f} s")
