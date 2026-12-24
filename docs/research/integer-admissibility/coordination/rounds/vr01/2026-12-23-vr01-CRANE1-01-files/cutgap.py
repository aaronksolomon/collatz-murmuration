"""Least circular distance among the cut points {q^k / p^s}, 0 <= s <= B (VR01 CRANE1).

Written from GALENA1/02 section 5 (conjecture V, ledger C21) only; the author's code was not read.
B = floor(log_p q^k).  Points are the integers x_s = (q^k * p^(B-s)) mod p^B over the common
denominator p^B; sorting and taking adjacent gaps, with the circular boundary, gives Delta_k.
Statistic reported per orientation: min over k of p^4 k^7 Delta_k^2 (exact), its earliest k and
one minimizing pair (s, t), the number of k with Delta_k < 1/(p^2 k^(7/2)), and point/pair totals.

Usage: python3 cutgap.py Q P KMAX
"""

import sys
from fractions import Fraction


def ilog(n: int, p: int) -> int:
    b, v = 0, p
    while v <= n:
        v *= p
        b += 1
    return b


def main() -> None:
    q, p, kmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    points = pairs = viol = 0
    best = None
    for k in range(2, kmax + 1):
        n = q**k
        big = ilog(n, p)
        mod = p**big
        x = n % mod
        xs = [0] * (big + 1)
        xs[big] = x
        for s in range(big - 1, -1, -1):
            x = (x * p) % mod
            xs[s] = x
        points += big + 1
        pairs += (big + 1) * big // 2
        order = sorted(range(big + 1), key=lambda s: xs[s])
        g, pair = mod, None
        for a, b in zip(order, order[1:]):
            d = xs[b] - xs[a]
            if d < g:
                g, pair = d, (a, b)
        wrap = mod - xs[order[-1]] + xs[order[0]]
        if wrap < g:
            g, pair = wrap, (order[-1], order[0])
        delta = Fraction(g, mod)
        if delta * delta * p**4 * k**7 < 1:
            viol += 1
        stat = p**4 * k**7 * delta * delta
        if best is None or stat < best[0]:
            best = (stat, k, tuple(sorted(pair)))
    stat, k, (s, t) = best
    floor6 = (stat.numerator * 10**6 // stat.denominator) / 10**6
    print(f"q={q} p={p} k=2..{kmax}: points {points}, pairs {pairs}, violating exponents {viol}, "
          f"min p^4k^7Delta^2 = {floor6:.6f} at (k,s,t)=({k},{s},{t})")


if __name__ == "__main__":
    main()
