"""VEGA1/03 Run 2: the interior test. Exact integer statistics; numpy/scipy only for means and tails."""

import random
import time
from math import gcd, sqrt

import numpy as np
from scipy.stats import norm

random.seed(20261217)
T0 = time.time()


def s2(x):
    return bin(x).count("1")


# ---------------- I1: control cycles ----------------
def find_cycles(q, bound_mult=64, cap=10**5):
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


def i1():
    pop = []
    capped = 0
    nq = 0
    for q in range(5, 500, 2):
        if q % 3 == 0:
            continue
        nq += 1
        cyc, cp = find_cycles(q)
        capped += cp
        for states in cyc:
            if gcd(states[0], q) == 1:
                pop.append((q, states))
    E = [x.bit_length() - q.bit_length() for q, st in pop for x in st if x & 1]
    Ls = [x.bit_length() for q, st in pop for x in st if x & 1]
    Ea = np.array(E)
    print(f"I1: {nq} maps, {len(pop)} primitive cycles, {len(E)} odd states, starts capped: {capped}")
    print("   excess E = len(x) - len(q): min %d, quartiles %s, max %d; share with E <= 4: %.3f, E <= 8: %.3f" % (Ea.min(), np.percentile(Ea, [25, 50, 75]).tolist(), Ea.max(), (Ea <= 4).mean(), (Ea <= 8).mean()))
    print("   bit length of odd cycle states: min %d, median %d, max %d" % (min(Ls), int(np.median(Ls)), max(Ls)))
    big = sorted(((x.bit_length() - q.bit_length(), q, st[0], len(st)) for q, st in pop for x in st[:1]), reverse=True)[:5]
    print("   largest excess at the least element (E, q, least element, cycle length):", big)
    return pop


# ---------------- I2 ----------------
def stats_q(y, q, L):
    lq = q.bit_length()
    v = 3 * y + q
    a = 2 * s2(y) + s2(q) - s2(v)
    c1 = c2 = 0
    for k in range(lq, L + 1):
        d = (3 * (y & ((1 << k) - 1)) + q) >> k
        if d == 1:
            c1 += 1
        elif d == 2:
            c2 += 1
    return (a, s2(y), c1, c2)


def midrank(val, arr):
    arr = np.asarray(arr)
    n = len(arr)
    u = ((arr < val).sum() + 0.5 * (arr == val).sum()) / n
    _, counts = np.unique(arr, return_counts=True)
    p = counts / n
    var = (1 - (p**3).sum()) / 12
    return u, var


def i2(pop):
    names = ["carries", "weight", "cuts=1", "cuts=2"]
    one, allst = [[] for _ in names], [[] for _ in names]
    used = 0
    for q, states in pop:
        odd = [x for x in states if x & 1 and x.bit_length() >= 8]
        if not odd:
            continue
        used += 1
        pick = random.choice(odd)
        for x in odd:
            L = x.bit_length()
            top = x >> (L - 2)
            bot = x & 3
            F = L - 4
            if F <= 14:
                mids = range(1 << F)
            else:
                mids = [random.getrandbits(F) for _ in range(8192)]
            comp = [stats_q((top << (L - 2)) | (m << 2) | bot, q, L) for m in mids]
            sx = stats_q(x, q, L)
            for j in range(len(names)):
                u, var = midrank(sx[j], [c[j] for c in comp])
                allst[j].append((u, var))
                if x == pick:
                    one[j].append((u, var))
    print(f"I2: cycles used {used}; one state per cycle: {len(one[0])}; all odd states: {len(allst[0])}")
    for j, nm in enumerate(names):
        for label, data in (("one per cycle", one[j]), ("all states (dependent)", allst[j])):
            u = np.array([d[0] for d in data])
            v = np.array([d[1] for d in data])
            z = (u.sum() - 0.5 * len(u)) / sqrt(v.sum())
            print(f"   {nm:8s} {label:24s} N={len(u):5d} mean mid-rank {u.mean():.4f}  score {z:+.2f}")


# ---------------- I3 ----------------
def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def trits(x):
    out = []
    while x:
        x, r = divmod(x, 3)
        out.append(r)
    return out


def longest_run(seq, val):
    best = cur = 0
    for s in seq:
        if s == val:
            cur += 1
            best = max(best, cur)
        else:
            cur = 0
    return best


def number_stats(x):
    L = x.bit_length()
    bits = [(x >> i) & 1 for i in range(L)]
    inner = bits[8 : L - 8]
    n = len(inner)
    ones = sum(inner) / n
    p11 = sum(1 for i in range(n - 1) if inner[i] and inner[i + 1]) / (n - 1)
    run1 = longest_run(inner, 1)
    t = 1
    ts = []
    for i in range(L):
        ts.append(t)
        t = (3 * bits[i] + t) // 2
    ti = ts[8 : L - 8]
    t0 = ti.count(0) / n
    t1 = ti.count(1) / n
    run2 = longest_run(ti, 2)
    tr = trits(x)[6:-6]
    m = len(tr)
    z0 = tr.count(0) / m
    z1 = tr.count(1) / m
    eq = sum(1 for i in range(m - 1) if tr[i] == tr[i + 1]) / (m - 1)
    v = 3 * x + 1
    w = s2(v) / v.bit_length()
    return [ones, p11, run1, t0, t1, run2, z0, z1, eq, w]


def i3():
    names = ["ones density", "pair 11", "longest run of ones", "state t=0", "state t=1", "longest run t=2", "trit 0", "trit 1", "equal adjacent trits", "weight of 3x+1"]
    orb, fresh = [], []
    carry = ones = odd_cols = cols = 0
    lens = []
    for _ in range(3000):
        x = random.getrandbits(255) | (1 << 255)
        r = 0
        for t in range(319):
            x = T(x)
        prev = x
        p_prev = prev & 1
        x = T(prev)
        lens.append(x.bit_length())
        orb.append(number_stats(x))
        y = random.getrandbits(x.bit_length() - 1) | (1 << (x.bit_length() - 1))
        fresh.append(number_stats(y))
        # I3b: classify interior ones of x by the digit of prev at position j - p_prev
        tx, tp = trits(x), trits(prev)
        c = n1 = 0
        for j in range(len(tx) - 1):  # below the leading digit
            if tx[j] == 1:
                jj = j - p_prev
                assert jj >= 0, "position shift below zero"
                d = tp[jj] if jj < len(tp) else 0
                assert d in (0, 2), ("(18) violated", d)
                n1 += 1
                c += d == 2
        carry += c
        ones += n1
        cols += 1
        odd_cols += c & 1
    A, B = np.array(orb, dtype=float), np.array(fresh, dtype=float)
    print(f"I3: 3000 orbit states at time 320; bit lengths min {min(lens)}, median {int(np.median(lens))}, max {max(lens)}")
    worst = 0
    for j, nm in enumerate(names):
        a, b = A[:, j], B[:, j]
        z = (a.mean() - b.mean()) / sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))
        worst = max(worst, abs(z))
        print(f"   {nm:22s} orbit {a.mean():.5f}  fresh {b.mean():.5f}  score {z:+.2f}")
    print(f"   largest |score| {worst:.2f}; two-sided tail for one score {2 * norm.sf(worst):.3f}; threshold 3.3")
    z = (carry - ones / 2) / sqrt(ones / 4)
    print(f"I3b: interior ternary ones {ones}; carry-origin {carry} ({carry / ones:.5f}); score against 1/2: {z:+.2f}; columns with an odd number of carry-origin ones: {odd_cols}/{cols} ({odd_cols / cols:.4f}, score {(odd_cols - cols / 2) / sqrt(cols / 4):+.2f}); (18) held at every one of them")


if __name__ == "__main__":
    pop = i1()
    i2(pop)
    i3()
    print(f"wall time {time.time() - T0:.1f} s")
