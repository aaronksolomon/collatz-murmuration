"""ffjoint.py -- BI01 CINDER1/02, run W5 (control).  One power read in two bases, in F_2[x].

For g in F_2[x] prime to x and to m = x^2+x+1, and k = 1..KMAX: the number of nonzero digits of g^k
in base x (its number of terms) and in base m.  The base-m digits are carried from k to k+1:
multiplying a digit by x gives x d = q m + r with q in {0, 1}; g^k g is a sum of such shifts.
Prints k, both weights, and the number of ones in the binary expansion of k.

Usage: python3 ffjoint.py GMASK KMAX outfile
"""
import sys

import numpy as np

G, KMAX = int(sys.argv[1]), int(sys.argv[2])
DEG = G.bit_length() - 1


def mulx(d: np.ndarray) -> np.ndarray:
    t = d << 1
    q = t >> 2
    r = (t ^ (q * 7)) & 3
    r[1:] ^= q[:-1]
    return r


digits = np.zeros(KMAX * DEG // 2 + 8, dtype=np.int64)
digits[0] = 1
poly = 1
with open(sys.argv[3], "w") as out:
    for k in range(1, KMAX + 1):
        acc = np.zeros_like(digits)
        cur = digits
        newp = 0
        for i in range(DEG + 1):
            if G >> i & 1:
                acc ^= cur
                newp ^= poly << i
            cur = mulx(cur)
        digits, poly = acc, newp
        out.write(f"{k} {bin(poly).count('1')} {int(np.count_nonzero(digits))} {bin(k).count('1')}\n")
