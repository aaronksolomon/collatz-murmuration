"""Run 16 (wave 3): a single exact row certificate at the Frobenius rate rho0.

Find y >= 0 with y <= f, y M_b >= rho0 y (componentwise, every digit b) and y . lead[a] > 0 for every leading
digit a.  Then for every n with leading base-q digit a and L further digits, s_h(x^n) = f.v(n) >= y.v(n) >=
rho0^L y.lead[a].  With Proposition H / H' this gives theta(h) = log_q rho0 exactly.
LP by scipy (HiGHS); the solution is rationalised and every inequality is rechecked in exact integer arithmetic.
"""
import sys, time
from fractions import Fraction
from math import lcm
import numpy as np
from scipy.optimize import linprog
import scipy.sparse as sp
from census import *

T0 = time.time()


def row_certificate(S, rho):
    N = S.N
    # variables: y_0..y_{N-1}, t ; maximise t
    A, bvec = [], []
    for M in S.mats:
        D = (M.T - rho * sp.identity(N)).tocsr()  # (M^T y - rho y) >= 0  ->  -(...) <= 0
        A.append(-sp.hstack([D, sp.csr_matrix((N, 1))]))
        bvec.append(np.zeros(N))
    for a, v in S.lead.items():
        A.append(sp.csr_matrix(np.concatenate([-v.astype(float), [1.0]])[None, :]))
        bvec.append(np.zeros(1))
    A = sp.vstack(A).tocsr()
    c = np.zeros(N + 1); c[-1] = -1
    res = linprog(c, A_ub=A, b_ub=np.concatenate(bvec), bounds=[(0, 1)] * N + [(0, None)], method="highs")
    if res.status != 0 or -res.fun < 1e-9:
        return None
    for den in (1, 2, 3, 4, 6, 8, 12, 16, 24, 48, 10 ** 3, 10 ** 6):
        y = [Fraction(v).limit_denominator(den) for v in res.x[:N]]
        L = lcm(*[f.denominator for f in y]) if y else 1
        Y = np.array([int(f * L) for f in y], dtype=object)
        if any(v < 0 or v > L for v in Y):
            continue
        ok = True
        for M in S.dense:
            Z = Y.dot(M.astype(object))
            if any(z < rho * yy for z, yy in zip(Z, Y)):
                ok = False; break
        if not ok:
            continue
        cst = min(Fraction(int(Y.dot(v.astype(object))), L) for v in S.lead.values())
        if cst > 0:
            return den, L, cst, -res.fun
    return ("lp-only", -res.fun)


cases = []
for q in (3, 5, 7, 11):
    for h in monics(q, 2):
        if not is_clock((0, 1), h, q):
            cases.append((q, h, (q + 1) // 2))
for c in range(1, 7):
    for d in range(1, 7):
        cases.append((7, padd(ppow((c, 1), 3, 7), ((-d) % 7,), 7), 3))
tally = {}
for q, h, rho in cases:
    if time.time() - T0 > 1500:
        print(f"F_{q} {pstr(h)} | NOT REACHED"); continue
    S = x_system(h, q)
    out = row_certificate(S, rho)
    kind = "deg2" if len(h) == 3 else "cubic family"
    exact = isinstance(out, tuple) and len(out) == 4
    tally.setdefault((q, kind), [0, 0])
    tally[(q, kind)][0] += exact; tally[(q, kind)][1] += 1
    msg = (f"EXACT row certificate, denominator {out[1]}, constant {out[2]}" if exact else
           ("LP feasible but rationalisation failed" if out else "LP infeasible (no row at rate rho0)"))
    print(f"F_{q} {pstr(h)} | {kind} | rho0 {rho} | {msg}")
    sys.stdout.flush()
for k, v in sorted(tally.items()):
    print(k, f"exact certificates {v[0]} of {v[1]}")
print(f"wall {time.time() - T0:.1f}s")
