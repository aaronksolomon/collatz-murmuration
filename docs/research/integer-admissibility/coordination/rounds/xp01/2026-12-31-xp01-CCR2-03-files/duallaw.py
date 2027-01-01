"""CCR2/03 run R5: the dual digit law (base 3, multiplier 2) and C71 against fair coins."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from c52search import hits, search  # noqa: E402


def ternary_doublings(count: int) -> list[np.ndarray]:
    """Ternary digits (least significant first) of 2^i for i < count, by exact doubling."""
    out = []
    d = np.array([1], dtype=np.int64)
    for _ in range(count):
        out.append(d.copy())
        d = 2 * d
        while np.any(d >= 3):
            carry = d // 3
            d = d % 3
            d = np.concatenate([d, [0]])
            d[1:] += carry
            if d[-1] == 0:
                d = d[:-1]
    return out


def deviation_index(d: np.ndarray, pattern_first: int) -> tuple[np.ndarray, np.ndarray]:
    """For parity class c in {0, 1}: nd[c][p] = largest q <= p with d[q] != pattern(c, q), else -1.

    The pattern at digit q for scale j with (j - 1) % 2 == c is pattern_first when q % 2 == c,
    and 2 - pattern_first otherwise; this is 0.0202... (first 0) or 0.2020... (first 2).
    """
    n = d.size
    q = np.arange(n)
    res = []
    for c in (0, 1):
        pat = np.where(q % 2 == c, pattern_first, 2 - pattern_first)
        dev = np.where(d != pat, q, -1)
        res.append(np.maximum.accumulate(dev))
    return res[0], res[1]


def g3_statistic(d: np.ndarray) -> float:
    """Sum over positions j = 1..len(d) of 1[{N/3^j} in [1/4, 3/4)] - 1/2, exactly."""
    n = d.size
    lo0, lo1 = deviation_index(d, 0)
    hi0, hi1 = deviation_index(d, 2)
    total = 0.0
    for j in range(1, n + 1):
        c = (j - 1) % 2
        p = j - 1
        q1 = (lo0 if c == 0 else lo1)[p]
        if q1 < 0:
            above_quarter = False
        else:
            pat1 = 0 if q1 % 2 == c else 2
            above_quarter = d[q1] > pat1
        if not above_quarter:
            total -= 0.5
            continue
        q2 = (hi0 if c == 0 else hi1)[p]
        if q2 < 0:
            below_three_quarters = True
        else:
            pat2 = 2 if q2 % 2 == c else 0
            below_three_quarters = d[q2] < pat2
        total += 0.5 if below_three_quarters else -0.5
    return total


def detrended_corr(x: np.ndarray, lags: range) -> list[float]:
    t = np.arange(x.size, dtype=float)
    coef = np.polyfit(t, x, 1)
    y = x - np.polyval(coef, t)
    out = []
    for k in lags:
        a, b = y[:-k], y[k:]
        out.append(float(np.corrcoef(a, b)[0, 1]))
    return out


def part_a() -> None:
    digits = ternary_doublings(3000)
    # exactness check of the digit test on small i against integer arithmetic
    for i in range(1, 60):
        N = 2 ** i
        d = digits[i]
        direct = 0.0
        for j in range(1, d.size + 1):
            r = N % (3 ** j)
            direct += 0.5 if (4 * r >= 3 ** j and 4 * r < 3 * 3 ** j) else -0.5
        if direct != g3_statistic(d):
            raise ValueError(f"digit test differs at i={i}")
        if int("".join(str(x) for x in d[::-1]), 3) != N:
            raise ValueError(f"digits wrong at i={i}")
    g = np.array([g3_statistic(digits[i]) for i in range(1000, 3000)])
    s = np.array([float(digits[i].sum() - digits[i].size) for i in range(1000, 3000)])
    lags = range(1, 7)
    cg = detrended_corr(g, lags)
    cs = detrended_corr(s, lags)
    print("partA G3 middle-half corr lags1-6 " + " ".join(f"{v:+.4f}" for v in cg), flush=True)
    print("partA ternary digit-sum corr lags1-6 " + " ".join(f"{v:+.4f}" for v in cs), flush=True)
    print("partA predicted digit-sum 2^-k " + " ".join(f"{2.0 ** -k:+.4f}" for k in lags), flush=True)
    print(f"partA G3 mean {g.mean():+.3f} var {g.var():.2f} rows {g.size}", flush=True)


def binom_min_prediction(n: int, draws: int) -> int:
    cdf = 0.0
    for x in range(n + 1):
        cdf += math.comb(n, x) / 2 ** n
        if draws * cdf >= 0.5:
            return x
    return n


def part_b() -> None:
    for B in range(12, 73):
        Q = 3 ** B
        s = 2 * B
        k = (B - 1) // 8
        found = search(B, k)
        if not found:
            print(f"partB {B} no poor half", flush=True)
            continue
        fwd = pow(2, s, Q)
        back = pow(2, -s, Q)
        partners = []
        windows = []
        for r0, j in found.items():
            after = hits(r0 * fwd % Q, Q, s)
            before_start = r0 * back % Q
            before = hits(before_start, Q, s)
            partners.extend([after, before])
            windows.extend([j + after, before + j])
        p = np.array(partners, dtype=float)
        pred = binom_min_prediction(s, len(partners))
        print(f"partB {B} halves={len(partners)} mean={p.mean():.2f} (B={B}) var={p.var():.2f} (B/2={B / 2}) "
              f"min_partner={int(p.min())} binom_pred_min={pred} window_min={min(windows)} "
              f"ratio={min(windows) / B:.3f}", flush=True)


def main() -> None:
    part_a()
    part_b()


if __name__ == "__main__":
    main()
