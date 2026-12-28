"""Ledger C32: inverse exponent strings with capped exponents (VR01 CRANE1, item 17).

Written from GROVE1/01 sections 2 and 9 and the ledger row only; no author's code read.
From y = 1 take inverse odd steps x = (2^a y - r)/q, 1 <= a <= B = q*ord_q(2) - 1, keeping x
when it is a positive (odd) integer; A_d counts strings of length d whose final x lies in the
accessible class r<2> mod q.  Prints A_d per depth and the window check against (B/q)^d.

  python3 inverse.py Q R DMAX
"""

import sys
from fractions import Fraction


def order2(q: int) -> int:
    t, v = 1, 2 % q
    while v != 1:
        v = v * 2 % q
        t += 1
    return t


def main() -> None:
    q, r, dmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    t = order2(q)
    B = q * t - 1
    acc = {(r * pow(2, i, q)) % q for i in range(t)}
    level = {1: 1}  # value -> multiplicity of strings reaching it
    out, ok = [], True
    for d in range(1, dmax + 1):
        nxt: dict[int, int] = {}
        for y, c in level.items():
            for a in range(1, B + 1):
                num = (y << a) - r
                if num > 0 and num % q == 0:
                    x = num // q
                    nxt[x] = nxt.get(x, 0) + c
        level = nxt
        A = sum(c for x, c in level.items() if x % q in acc)
        ratio = Fraction(A * q**d, B**d)
        ok = ok and (Fraction(1, 2) <= ratio <= 2)
        out.append((d, A, float(ratio)))
    print(f"q={q} r={r:+d} B={B}: window held at every depth: {ok}; last A_d {out[-1][1]}; "
          f"ratios min {min(o[2] for o in out):.3f} max {max(o[2] for o in out):.3f}")
    print("  A_d:", [o[1] for o in out])


if __name__ == "__main__":
    main()
