"""VEGA1/04 Run 4: the chain law for the controls (M, c) = (3, -1), (3, 5), (3, 7), (5, 1)."""

import math
import time
from fractions import Fraction

from scipy import stats

T0 = time.time()


class LevelG:
    """Pieces of f^m on [N, 2N), f(x) = (M x + c) / 2^(e0 + kappa), e0 = floor(log2 M), kappa = [M x + c >= 2^(e0+1) N]."""

    def __init__(self, ell, M, c):
        self.N = 1 << (ell - 1)
        self.M, self.c = M, c
        self.e0 = M.bit_length() - 1
        self.m, self.pw = 0, 1
        self.pieces = [[Fraction(self.N), Fraction(2 * self.N), 0, 0]]
        self.cut = Fraction((1 << (self.e0 + 1)) * self.N - c, M)

    def step(self):
        new = []
        pw, M, c, e0 = self.pw, self.M, self.c, self.e0
        for a0, a1, s, b in self.pieces:
            lo, hi = pw * a0 + b, pw * a1 + b
            cs = self.cut * (1 << s)
            nb = M * b + c * (1 << s)
            if hi <= cs:
                new.append([a0, a1, s + e0, nb])
            elif lo >= cs:
                new.append([a0, a1, s + e0 + 1, nb])
            else:
                xc = (cs - b) / pw
                new.append([a0, xc, s + e0, nb])
                new.append([xc, a1, s + e0 + 1, nb])
        self.pieces = new
        self.m += 1
        self.pw *= M

    def starts(self):
        out = []
        for a0, a1, s, b in self.pieces:
            mod = 1 << s
            r = (-b * pow(self.pw, -1, mod)) % mod
            lo = -(-a0.numerator // a0.denominator)
            hi = -(-a1.numerator // a1.denominator)
            x = lo + ((r - lo) % mod)
            while x < hi:
                out.append(x)
                x += mod
        return out

    def count(self):
        tot = 0
        for a0, a1, s, b in self.pieces:
            mod = 1 << s
            r = (-b * pow(self.pw, -1, mod)) % mod
            lo = -(-a0.numerator // a0.denominator)
            hi = -(-a1.numerator // a1.denominator)
            x = lo + ((r - lo) % mod)
            if x < hi:
                tot += (hi - 1 - x) // mod + 1
        return tot


def block(x, N, M, c, e0):
    if not x & 1:
        return None
    v = M * x + c
    k = e0 + (1 if v >= (1 << (e0 + 1)) * N else 0)
    if v & ((1 << k) - 1):
        return None
    y = v >> k
    return y if N <= y < 2 * N else None


def ceil_logM(N, M):
    h, p = 0, 1
    while p < N:
        p *= M
        h += 1
    return h


def tail(j, M, steps=20000):
    return sum(1 - math.exp(-(1 - 1.0 / M) * M ** (-(i + 0.5) / steps - j)) for i in range(steps)) / steps


def run(M, c):
    e0 = M.bit_length() - 1
    maxpieces_excess = 0
    cells = 0
    for ell in range(4, 15):
        N = 1 << (ell - 1)
        h = ceil_logM(N, M)
        mmax = 2 * h + 2
        cnt = [0] * (mmax + 2)
        st = {m: [] for m in range(1, mmax + 1)}
        for x in range(N, 2 * N):
            k, y = 0, x
            while k <= mmax:
                z = block(y, N, M, c, e0)
                if z is None:
                    break
                k += 1
                y = z
            for m in range(1, min(k, mmax) + 1):
                cnt[m] += 1
                st[m].append(x)
        L = LevelG(ell, M, c)
        for m in range(1, mmax + 1):
            L.step()
            maxpieces_excess = max(maxpieces_excess, len(L.pieces) - (m + 1))
            assert sorted(set(L.starts())) == st[m], (M, c, ell, m)
            cells += 1
    d = []
    cyc = []
    for ell in range(30, 201):
        N = 1 << (ell - 1)
        h = ceil_logM(N, M)
        L = LevelG(ell, M, c)
        while L.m < h - 5:
            L.step()
        assert len(set(L.starts())) > 0, (M, c, ell)
        w = L.m
        while True:
            L.step()
            maxpieces_excess = max(maxpieces_excess, len(L.pieces) - (L.m + 1))
            if len(set(L.starts())) == 0:
                break
            w = L.m
            if w > 2 * h + 3:
                cyc.append(ell)
                break
        d.append(w - h)
    n = len(d)
    tails = {j: tail(j, M) for j in range(-4, 7)}
    probs = [1 - tails[-1], tails[-1] - tails[0], tails[0] - tails[1], tails[1] - tails[2], tails[2]]
    obs = [sum(1 for v in d if v <= -2), d.count(-1), d.count(0), d.count(1), sum(1 for v in d if v >= 2)]
    chi = sum((o - n * p) ** 2 / (n * p) for o, p in zip(obs, probs))
    print(f"(M, c) = ({M}, {c}): list = brute force in {cells} cells; largest (pieces - (m+1)) seen {maxpieces_excess}; levels with a native cycle: {cyc}")
    print(f"   w - h_M over ell = 30..200: min {min(d)}, max {max(d)}, mean {sum(d) / n:+.3f}; classes observed {obs}, model {[round(n * p, 1) for p in probs]}; chi-square {chi:.2f}, tail {stats.chi2.sf(chi, 4):.3f}")


if __name__ == "__main__":
    for M, c in ((3, 1), (3, -1), (3, 5), (3, 7), (5, 1)):
        run(M, c)
    print(f"wall time {time.time() - T0:.1f} s")
