import math
from fractions import Fraction

import numpy as np


def changes_low_bits(Y, j):
    """Number of adjacent differing bit pairs among bits 0..j-1 of each entry of Y."""
    c = np.zeros(Y.shape, dtype=np.int64)
    for k in range(j - 1):
        c += ((Y >> k) ^ (Y >> (k + 1))) & 1
    return c


print("Part A: binary, seed 1, orbit of 3 modulo 2^j")
for j in range(8, 21):
    mod = 1 << j
    period = 1 << (j - 2)
    X = np.empty(period, dtype=np.int64)
    v = 1
    for s in range(period):
        X[s] = v
        v = (3 * v) % mod
    assert v == 1
    for J in sorted({math.ceil(0.64 * j), j, 2 * j}):
        T = np.zeros(period, dtype=np.int64)
        Y = X.copy()
        for t in range(J):
            T += changes_low_bits(Y, j)
            Y = (3 * Y) % mod
        s1, s2 = int(T.sum()), int((T * T).sum())
        ET = Fraction(s1, period)
        VT = Fraction(s2, period) - ET * ET
        V0 = Fraction(j - 1, 4) * (Fraction(J, 2) + Fraction(3, 8) * (1 - Fraction(-1, 3) ** J))
        ok = ET == Fraction(J * (j - 1), 2)
        print(f"  j={j} J={J} ET_exact={ok} VarT={float(VT):.4f} V0={float(V0):.4f} ratio={float(VT / V0):.5f} "
              f"diff={float(VT - V0):+.4f} diff/(J log^4 2J)={float(VT - V0) / (J * math.log(2 * J) ** 4):+.5f}", flush=True)

print("Part B: ternary single level, S = sum_{t<J} f(2^t X / 3^j), X uniform on units mod 3^j")
for j in range(6, 14):
    Q = 3**j
    X = np.array([x for x in range(1, Q) if x % 3], dtype=np.int64)
    phi = len(X)
    for J in (j, 4 * j):
        S2 = np.zeros(phi, dtype=np.int64)  # 2*S = (#hits) - (#misses), integer
        Y = X.copy()
        for t in range(J):
            hit = (4 * Y >= Q) & (4 * Y < 3 * Q)
            S2 += np.where(hit, 1, -1)
            Y = (2 * Y) % Q
        m1, m2 = int(S2.sum()), int((S2 * S2).sum())
        ES = Fraction(m1, 2 * phi)
        VS = Fraction(m2, 4 * phi) - ES * ES
        print(f"  j={j} J={J} E S={float(ES):+.3e} VarS={float(VS):.5f} J/4={J / 4} ratio={float(VS / Fraction(J, 4)):.6f}", flush=True)
