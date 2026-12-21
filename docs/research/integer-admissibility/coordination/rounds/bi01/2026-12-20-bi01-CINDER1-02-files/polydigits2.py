"""polydigits2.py -- BI01 CINDER1/02, run W1.  Independent rerun of COPPER1/01 run 1, part B.

For every monic h in F_2[x] of degree 2 to 5 (as a bit mask) the base-h digits of x^n are carried
from n to n+1: multiplying a digit d (a polynomial of degree < deg h) by x gives x d = q h + r with
q in {0, 1}, so the new digit at place i is r_i + q_(i-1).  No division is used.  The number of
nonzero digits of x^n is recorded for every 1 <= n < 2^14; printed are the least value over each
range [2^k, 2^(k+1)) and the value at n = 2^k, k = 0..13, in the layout of COPPER1's run1.out.
Written from the definition, without reading COPPER1's run1.py.

Usage: python3 polydigits2.py outfile
"""
import sys

import numpy as np

NMAX = 1 << 14


def name(h: int) -> str:
    terms = [("x^%d" % i if i > 1 else ("x" if i == 1 else "1")) for i in range(h.bit_length() - 1, -1, -1) if h >> i & 1]
    return "+".join(terms)


def weights(h: int) -> list[int]:
    deg = h.bit_length() - 1
    mask = (1 << deg) - 1
    digits = np.zeros(NMAX // deg + 4, dtype=np.int64)
    digits[0] = 1                                   # x^0
    out = [0]
    for _ in range(1, NMAX):
        t = digits << 1
        q = t >> deg
        r = (t ^ (q * h)) & mask
        r[1:] ^= q[:-1]
        digits = r
        out.append(int(np.count_nonzero(digits)))
    return out


with open(sys.argv[1], "w") as fh:
    for deg in range(2, 6):
        for h in range(1 << deg, 1 << (deg + 1)):
            w = weights(h)
            mins = [min(w[max(1, 1 << k) : 1 << (k + 1)]) for k in range(14)]
            at = [w[1 << k] for k in range(14)]
            fh.write(f"  h={name(h)}: min={mins} at2^k={at}\n")
