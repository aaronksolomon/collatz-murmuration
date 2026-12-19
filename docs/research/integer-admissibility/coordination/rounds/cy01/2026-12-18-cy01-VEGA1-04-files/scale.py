"""VEGA1/04 Run 2: longest native chain for 30 <= ell <= 400 and occupancy of the pieces."""

import math
import time
from fractions import Fraction

from scipy import stats

from levels import Level, ceil_log3

T0 = time.time()


def model_tail(j, steps=20000):
    # P(w >= h + j) = int_0^1 (1 - exp(-3^(-u - j))) du
    return sum(1 - math.exp(-(3.0 ** (-(i + 0.5) / steps - j))) for i in range(steps)) / steps


def piece_stats(L):
    """Per piece: expected count |piece| / 2^s under a uniform shift, observed count, positions."""
    exp_tot = Fraction(0)
    var_tot = Fraction(0)
    obs = 0
    pos = []
    for a0, a1, s, b, w in L.pieces:
        mod = 1 << s
        lam = (a1 - a0) / mod
        exp_tot += lam
        fr = lam - (lam.numerator // lam.denominator)
        var_tot += fr * (1 - fr)
        r = (-b * pow(L.pw, -1, mod)) % mod
        lo = -(-a0.numerator // a0.denominator)
        hi = -(-a1.numerator // a1.denominator)
        x = lo + ((r - lo) % mod)
        while x < hi:
            obs += 1
            pos.append(float((x - a0) / (a1 - a0)))
            x += mod
    return exp_tot, var_tot, obs, pos


def main():
    offs = list(range(-3, 4))
    E = {j: Fraction(0) for j in offs}
    V = {j: Fraction(0) for j in offs}
    O = {j: 0 for j in offs}
    positions = []
    diffs = {}
    extremes = []
    for ell in range(30, 401):
        N = 1 << (ell - 1)
        h = ceil_log3(N)
        L = Level(ell)
        while L.m < h - 4:
            L.step()
        assert L.count() > 0, ("no start with h - 4 blocks", ell)
        w = L.m
        while True:
            L.step()
            j = L.m - h
            if j in E:
                e, v, o, pos = piece_stats(L)
                E[j] += e
                V[j] += v
                O[j] += o
                if j >= 0:
                    positions.extend(pos)
                c = o
            else:
                c = L.count()
            if c > 0:
                w = L.m
            if c == 0 and L.m - h > 3:
                break
            if c == 0 and L.m - h <= 3:
                # keep stepping to offset 3 for the occupancy totals, but w is settled
                if L.m - h == 3:
                    break
                continue
            assert L.m <= 2 * h + 3, ("chain beyond the horizon", ell)
        diffs[ell] = w - h
        if w - h >= 3 or w - h <= -3:
            extremes.append((ell, w, h))
    vals = sorted(diffs.values())
    n = len(vals)
    print(f"levels 30..400: {n}; w - h: min {vals[0]}, max {vals[-1]}, mean {sum(vals) / n:+.3f}")
    hist = {}
    for v in vals:
        hist[v] = hist.get(v, 0) + 1
    print("   histogram of w - h:", dict(sorted(hist.items())))
    print("   levels with |w - h| >= 3 (ell, w, h):", extremes)
    tails = {j: model_tail(j) for j in range(-3, 6)}
    print("   model P(w - h >= j), j = -3..5:", [round(tails[j], 4) for j in range(-3, 6)])
    probs = [1 - tails[-1], tails[-1] - tails[0], tails[0] - tails[1], tails[1] - tails[2], tails[2]]
    obs = [sum(c for v, c in hist.items() if v <= -2), hist.get(-1, 0), hist.get(0, 0), hist.get(1, 0), sum(c for v, c in hist.items() if v >= 2)]
    chi = sum((o - n * p) ** 2 / (n * p) for o, p in zip(obs, probs))
    print(f"   classes <=-2, -1, 0, 1, >=2: observed {obs}, model {[round(n * p, 1) for p in probs]}; chi-square {chi:.2f}, 4 d.f., tail {stats.chi2.sf(chi, 4):.3f}")
    print(f"   model mean of w - h: {sum(tails[j] for j in range(1, 6)) - sum(1 - tails[j] for j in range(-3, 1)):+.3f}")
    ratios = [(diffs[e] + ceil_log3(1 << (e - 1))) / ((e - 1) * math.log(2) / math.log(3)) for e in diffs]
    print(f"   w / log3 N over the levels: min {min(ratios):.4f}, max {max(ratios):.4f}; for ell >= 200: min {min(r for e, r in zip(diffs, ratios) if e >= 200):.4f}, max {max(r for e, r in zip(diffs, ratios) if e >= 200):.4f}")
    print("occupancy by offset j = m - h: observed starts, expected under uniform shifts, standard deviation, score")
    for j in offs:
        sd = math.sqrt(float(V[j]))
        print(f"   {j:+d} {O[j]:6d} {float(E[j]):10.2f} {sd:7.2f} {(O[j] - float(E[j])) / sd:+.2f}")
    ks = stats.kstest(positions, "uniform")
    print(f"positions of occupied starts in their pieces, m >= h: {len(positions)} points, KS statistic {ks.statistic:.4f}, tail {ks.pvalue:.3f}")
    print(f"wall time {time.time() - T0:.1f} s")


if __name__ == "__main__":
    main()
