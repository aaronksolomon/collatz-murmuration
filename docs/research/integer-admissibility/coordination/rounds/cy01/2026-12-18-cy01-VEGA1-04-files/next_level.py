"""VEGA1/04 Run 3: corrected law of the longest chain on fresh levels; the same integer in the next level."""

import math
import random
import time

from scipy import stats

from levels import Level, ceil_log3

random.seed(20261222)
T0 = time.time()


def tail(j, steps=20000):
    return sum(1 - math.exp(-(2.0 / 3.0) * 3.0 ** (-(i + 0.5) / steps - j)) for i in range(steps)) / steps


def longest(ell):
    N = 1 << (ell - 1)
    h = ceil_log3(N)
    L = Level(ell)
    while L.m < h - 5:
        L.step()
    assert L.count() > 0, ("no start with h - 5 blocks", ell)
    w = L.m
    while True:
        L.step()
        if L.count() == 0:
            break
        w = L.m
        assert w <= 2 * h + 3
    return w - h


def part_a():
    tails = {j: tail(j) for j in range(-4, 7)}
    probs = [1 - tails[-1], tails[-1] - tails[0], tails[0] - tails[1], tails[1] - tails[2], tails[2]]
    print("(a) corrected model P(w - h >= j), j = -3..4:", [round(tails[j], 4) for j in range(-3, 5)])
    for lo, hi, label in ((401, 700, "fresh levels 401..700"), (30, 400, "levels 30..400 (not a test)")):
        d = [longest(e) for e in range(lo, hi + 1)]
        n = len(d)
        obs = [sum(1 for v in d if v <= -2), d.count(-1), d.count(0), d.count(1), sum(1 for v in d if v >= 2)]
        chi = sum((o - n * p) ** 2 / (n * p) for o, p in zip(obs, probs))
        print(f"   {label}: n = {n}, min {min(d)}, max {max(d)}, mean {sum(d) / n:+.3f}; classes observed {obs}, model {[round(n * p, 1) for p in probs]}; chi-square {chi:.2f}, tail {stats.chi2.sf(chi, 4):.3f}")
    print(f"   part (a) wall time {time.time() - T0:.1f} s")


def native_block(x, N):
    if not x & 1:
        return None
    v = 3 * x + 1
    if v >= 4 * N:
        return v >> 2 if x & 3 == 1 else None
    return v >> 1


def chain_len(z, cap=80):
    N = 1 << (z.bit_length() - 1)
    k = 0
    while k < cap:
        y = native_block(z, N)
        if y is None:
            return k
        z = y
        k += 1
    return k


def part_b():
    act = []
    fresh = []
    exits_even = 0
    exp_even = 0.0
    chains = 0
    dl = {}
    for ell in range(30, 301):
        N = 1 << (ell - 1)
        h = ceil_log3(N)
        L = Level(ell)
        while L.m < h - 3:
            L.step()
        ends = {}
        for x, _ in L.native_starts():
            y = x
            k = 0
            while True:
                nx = native_block(y, N)
                if nx is None:
                    break
                y = nx
                k += 1
            ends[y] = max(ends.get(y, 0), k)
        for y, k in ends.items():
            assert k >= h - 3
            chains += 1
            even = (y & 1) == 0
            exits_even += even
            # phase-based expectation of an even exit for a generic stop at this position:
            # lower part: stop only if even; upper part: stop if even (1/2) or odd and 3 mod 4 (1/4)
            upper = 3 * y + 1 >= 4 * N
            exp_even += (2.0 / 3.0) if upper else 1.0
            if even:
                z = y
                while not z & 1:
                    z >>= 1
            else:
                assert upper and y & 3 == 3
                z = (3 * y + 1) >> 1
                assert z & 1
            lz = z.bit_length()
            dl[lz - ell] = dl.get(lz - ell, 0) + 1
            if lz < 24:
                continue
            act.append(chain_len(z))
            top = z >> (lz - 20)
            for _ in range(20):
                zz = (top << (lz - 20)) | random.getrandbits(lz - 20) | 1
                fresh.append(chain_len(zz))
    na, nf = len(act), len(fresh)
    print(f"(b) maximal chains with at least h - 3 blocks, levels 30..300: {chains}; continuations used: {na}; fresh integers: {nf}")
    print("   change of level at the next odd state (ell' - ell: count):", dict(sorted(dl.items())))
    sd_e = math.sqrt(sum(1 for _ in range(1)) and exp_even * (1 - exp_even / chains))
    print(f"   exits by an even end: {exits_even} of {chains} ({exits_even / chains:.4f}); phase-weighted expectation {exp_even / chains:.4f}; score {(exits_even - exp_even) / sd_e:+.2f}")
    for k in (1, 2, 3):
        pa = sum(1 for v in act if v >= k) / na
        pf = sum(1 for v in fresh if v >= k) / nf
        se = math.sqrt(pf * (1 - pf) * (1 / na + 1 / nf))
        print(f"   share with m2 >= {k}: actual {pa:.4f}, fresh {pf:.4f}, score {(pa - pf) / se:+.2f}")
    ma, mf = sum(act) / na, sum(fresh) / nf
    va = sum((v - ma) ** 2 for v in act) / (na - 1)
    vf = sum((v - mf) ** 2 for v in fresh) / (nf - 1)
    print(f"   mean m2: actual {ma:.4f}, fresh {mf:.4f}, score {(ma - mf) / math.sqrt(va / na + vf / nf):+.2f}; largest m2 actual {max(act)}, fresh {max(fresh)}")


if __name__ == "__main__":
    part_a()
    part_b()
    print(f"wall time {time.time() - T0:.1f} s")
