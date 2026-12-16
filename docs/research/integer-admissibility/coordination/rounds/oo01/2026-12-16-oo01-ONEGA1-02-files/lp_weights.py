"""ONEGA1/02 run W: is there a ranking function for E that is linear in the digits?

Usage: python3 lp_weights.py DMIN DMAX OUT_JSON

System: base 35, six states. A run from an entry (S_0, mC), C odd, deg mC = d,
is sampled every two blocks (states S_0, S_2, S_4) until it reaches (S_0, even).
Template:  rho(S, A) = c_S + sum_{i<d} w_{S,i} A_i   (real coefficients; the
leading coefficient A_d = 1 is absorbed in c_S).
Wanted: rho(source) - rho(target) >= 1 on every sampled transition.

A function of this form on all six states and all blocks restricts to one of
this form on the sampled pairs, so infeasibility here excludes the block-level
template too.

Feasible: the weights are written out as rationals. Infeasible: a positive
integer combination of transitions whose feature differences sum to zero
(Gordan's alternative) is written out. Either is checked by check_weights.py.
"""
import json
import math
import sys
from fractions import Fraction

import numpy as np
from scipy.optimize import linprog

M = 0b111
TABLE = {(0, 0): (0, 1, 0), (0, 1): (1, 1, 2), (1, 0): (0, 0, 0), (1, 1): (2, 0, 0),
         (2, 0): (1, 1, 1), (2, 1): (3, 1, 2), (3, 0): (4, 0, 0), (3, 1): (0, 0, 0),
         (4, 0): (3, 1, 0), (4, 1): (5, 0, 0), (5, 0): (2, 1, 1), (5, 1): (0, 1, 2)}
SECT = {0: 0, 2: 1, 4: 2}


def mulm(a):
    return a ^ (a << 1) ^ (a << 2)


def block(S, A):
    S2, e, B = TABLE[(S, A & 1)]
    return S2, (mulm(A >> 1) if e else A >> 1) ^ B


def feat(S, A, d):
    v = [0] * (3 * (d + 1))
    base = SECT[S] * (d + 1)
    v[base] = 1
    for i in range(d):
        if A >> i & 1:
            v[base + 1 + i] = 1
    return v


def transitions(d):
    out = []
    for C in range((1 << (d - 2)) | 1, 1 << (d - 1), 2):
        S, A, j = 0, mulm(C), 0
        while not (S == 0 and A & 1 == 0):
            S2, A2 = block(*block(S, A))
            out.append((mulm(C), j, S, A, S2, A2))
            S, A, j = S2, A2, j + 1
    return out


def exact_null(cols):
    """A positive rational vector y with sum_j y_j cols[j] = 0, or None."""
    m, n = len(cols[0]), len(cols)
    A = [[Fraction(cols[j][i]) for j in range(n)] for i in range(m)]
    piv, r = [], 0
    for c in range(n):
        p = next((i for i in range(r, m) if A[i][c] != 0), None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        A[r] = [v / A[r][c] for v in A[r]]
        for i in range(m):
            if i != r and A[i][c] != 0:
                f = A[i][c]
                A[i] = [a - f * b for a, b in zip(A[i], A[r])]
        piv.append(c)
        r += 1
    free = [c for c in range(n) if c not in piv]
    if len(free) != 1:
        return None
    y = [Fraction(0)] * n
    y[free[0]] = Fraction(1)
    for i, c in enumerate(piv):
        y[c] = -A[i][free[0]]
    if all(v > 0 for v in y):
        return y
    if all(v < 0 for v in y):
        return [-v for v in y]
    return None


def main():
    dmin, dmax, out = int(sys.argv[1]), int(sys.argv[2]), {}
    for d in range(dmin, dmax + 1):
        tr = transitions(d)
        D = np.array([[a - b for a, b in zip(feat(S, A, d), feat(S2, A2, d))] for (_, _, S, A, S2, A2) in tr], dtype=float)
        nv = D.shape[1]
        # maximise t subject to D w >= t, -1 <= w <= 1
        res = linprog(c=[0] * nv + [-1], A_ub=np.hstack([-D, np.ones((len(tr), 1))]), b_ub=np.zeros(len(tr)),
                      bounds=[(-1, 1)] * nv + [(0, 1)], method="highs")
        t = res.x[-1] if res.status == 0 else None
        entry = {"degree": d, "transitions": len(tr), "margin": t}
        if t is not None and t > 1e-7:
            w = [Fraction(float(v) / t).limit_denominator(10 ** 6) for v in res.x[:-1]]
            entry["feasible"] = True
            entry["weights"] = [[v.numerator, v.denominator] for v in w]
            print(f"d={d}: {len(tr)} transitions: FEASIBLE, margin {t:.4g} with |w| <= 1")
        else:
            # Gordan: y >= 0, sum y = 1, D^T y = 0, as a vertex of the feasible set
            res2 = linprog(c=np.zeros(len(tr)), A_eq=np.vstack([D.T, np.ones((1, len(tr)))]),
                           b_eq=[0] * nv + [1], bounds=[(0, None)] * len(tr), method="highs-ds")
            y = None
            if res2.status == 0:
                supp = [j for j, v in enumerate(res2.x) if v > 1e-9]
                y = exact_null([[int(v) for v in D[j]] for j in supp])
            if y is None:
                entry["feasible"] = None
                print(f"d={d}: {len(tr)} transitions: margin 0 but no exact witness was extracted")
            else:
                den = 1
                for v in y:
                    den = den * v.denominator // math.gcd(den, v.denominator)
                mult = [int(v * den) for v in y]
                entry["feasible"] = False
                entry["witness"] = [[tr[j][0], tr[j][1], mm] for j, mm in zip(supp, mult)]
                print(f"d={d}: {len(tr)} transitions: INFEASIBLE; witness of {len(supp)} transitions,"
                      f" total multiplicity {sum(mult)}")
        out[str(d)] = entry
    json.dump(out, open(sys.argv[3], "w"), indent=1)


if __name__ == "__main__":
    main()
