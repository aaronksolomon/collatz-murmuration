"""Longest native chain w_l in the level [2^(l-1), 2^l) of 3x+1 (VR01 CRANE1, peer rerun of CHALK1).

Written from VEGA1/04 section 2.1 (Proposition 2.1) and GCR1/01 section 2.2 only; neither
CHALK1's nor VEGA1's code was read.  N = 2^(l-1), I = [N, 2N), f(x) = (3x+1)/2^(1+kappa),
kappa = [3x+1 >= 4N].  A native block from an odd integer x in I is x -> f(x) with exact
division and f(x) in I.  On a piece J_w of the real map, f^m(x) = (3^m x + b_w)/2^(s_w), and the
integers starting m native blocks there are x = A_w mod 2^(s_w), A_w = -b_w 3^(-m).
w_l is the largest m with a start.  Branch append: (s, b) -> (s + 1 + kappa, 3b + 2^s).

  python3 chains.py brute LMAX      w_l by direct iteration over all odd x, distinct states
  python3 chains.py interval L1 L2  w_l by the piece list, then the class table of w_l - h
"""

import math
import sys
from fractions import Fraction


def h_of(level: int) -> int:
    n = 2 ** (level - 1)
    h, p = 0, 1
    while p < n:
        p *= 3
        h += 1
    return h


def brute(level: int) -> int:
    n = 2 ** (level - 1)
    best = 0
    for x0 in range(n + 1, 2 * n, 2):
        seen = {x0}
        x, m = x0, 0
        while True:
            y = 3 * x + 1
            d = 4 if y >= 4 * n else 2
            if y % d:
                break
            y //= d
            if not n <= y < 2 * n or y in seen:
                break
            m += 1
            seen.add(y)
            x = y
            if x % 2 == 0:
                break
        best = max(best, m)
    return best


def count_starts(lo: Fraction, hi: Fraction, a: int, mod: int) -> int:
    """Integers x with lo <= x < hi and x = a mod `mod`."""
    first = math.ceil(lo)
    last = math.ceil(hi) - 1
    if last < first:
        return 0
    return (last - a) // mod - (first - 1 - a) // mod


def interval(level: int) -> int:
    n = 2 ** (level - 1)
    cut = Fraction(4 * n - 1, 3)
    pieces = [(Fraction(n), Fraction(2 * n), 0, 0)]  # (lo, hi, s, b) at depth m
    m = 0
    while True:
        new = []
        for lo, hi, s, b in pieces:
            p3 = 3**m
            ylo, yhi = (p3 * lo + b) / 2**s, (p3 * hi + b) / 2**s
            xcut = (cut * 2**s - b) / p3
            if ylo < cut:
                new.append((lo, min(hi, xcut), s + 1, 3 * b + 2**s))
            if yhi > cut:
                new.append((max(lo, xcut), hi, s + 2, 3 * b + 2**s))
        m += 1
        smax = max(s for _, _, s, _ in new)
        inv = pow(3, -m, 2**smax)
        alive = []
        for lo, hi, s, b in new:
            mod = 2**s
            a = (-b * inv) % mod
            if count_starts(lo, hi, a, mod) > 0:
                alive.append((lo, hi, s, b))
        if not alive:
            return m - 1
        pieces = alive


def main() -> None:
    mode = sys.argv[1]
    if mode == "brute":
        vals = [brute(l) for l in range(4, int(sys.argv[2]) + 1)]
        print("brute w_l, l=4..:", vals)
        vals2 = [interval(l) for l in range(4, int(sys.argv[2]) + 1)]
        print("interval w_l, l=4..:", vals2, "agree" if vals == vals2 else "DIFFER")
        return
    l1, l2 = int(sys.argv[2]), int(sys.argv[3])
    diffs = [interval(l) - h_of(l) for l in range(l1, l2 + 1)]
    classes = [sum(d <= -2 for d in diffs), diffs.count(-1), diffs.count(0), diffs.count(1),
               sum(d >= 2 for d in diffs)]
    hist = sorted((d, diffs.count(d)) for d in set(diffs))
    print(f"levels {l1}-{l2}: {len(diffs)} levels, min {min(diffs)} max {max(diffs)} "
          f"mean {sum(diffs) / len(diffs):.4f}, classes <=-2,-1,0,1,>=2: {classes}, hist {hist}")


if __name__ == "__main__":
    main()
