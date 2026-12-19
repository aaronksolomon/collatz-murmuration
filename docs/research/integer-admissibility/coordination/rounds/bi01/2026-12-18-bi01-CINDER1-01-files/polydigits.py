"""polydigits.py -- BI01 CINDER1/01, run R8.  Independent rerun of COPPER1/01 run 1, part B, for a few bases.

For a base h in F_2[x] (given as a bit mask) the number of nonzero base-h digits of x^n is computed
for every 1 <= n < 2^14 by repeated division with remainder, written from the definition.
Prints the least value over each range [2^k, 2^(k+1)) and the value at n = 2^k, k = 0..13.

Usage: python3 polydigits.py outfile MASK [MASK ...]
"""
import sys


def divmod2(a: int, h: int) -> tuple[int, int]:
    dh = h.bit_length() - 1
    q = 0
    while a.bit_length() - 1 >= dh:
        s = a.bit_length() - 1 - dh
        q ^= 1 << s
        a ^= h << s
    return q, a


def weight(a: int, h: int) -> int:
    w = 0
    while a:
        a, r = divmod2(a, h)
        w += r != 0
    return w


def name(h: int) -> str:
    terms = [("x^%d" % i if i > 1 else ("x" if i == 1 else "1")) for i in range(h.bit_length() - 1, -1, -1) if h >> i & 1]
    return "+".join(terms)


with open(sys.argv[1], "w") as out:
    for h in (int(v) for v in sys.argv[2:]):
        w = [0] + [weight(1 << n, h) for n in range(1, 1 << 14)]
        mins = [min(w[max(1, 1 << k) : 1 << (k + 1)]) for k in range(14)]
        at = [w[1 << k] for k in range(14)]
        out.write(f"  h={name(h)}: min={mins} at2^k={at}\n")
