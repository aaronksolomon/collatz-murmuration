import numpy as np
from fractions import Fraction as F
from scipy.optimize import linprog
from digitsub import matrices
from qlam import Q, LAM, INV, MU

WORDS = ["", "1", "10", "11", "100", "101", "110", "1001", "1010", "10100"]  # low bit first
M = matrices(0b1011)
u = [Q(0), Q(1), Q(1), LAM, LAM, MU, MU]

def times(y, b):
    """row y times N_b = M_b / lambda, exactly"""
    out = []
    for c in range(7):
        s = Q(0)
        for d in range(7):
            if M[b][d][c]:
                s = s + y[d] * M[b][d][c]
        out.append(s * INV)
    return out

# u is a left eigenvector of M_0 for lambda
assert all(a == b for a, b in zip(times(u, 0), u))
rows = {}
for w in WORDS:
    y = u
    for ch in w:
        y = times(y, int(ch))
    rows[w] = y
Y = [rows[w] for w in WORDS]
Yf = np.array([[float(q) for q in y] for y in Y])

def propose(z):
    zf = np.array([float(q) for q in z])
    k = len(Y)
    pos = zf > 1e-12
    # maximise the least slack on coordinates where z > 0; force exact zeros elsewhere through the bounds
    bounds = []
    for j in range(k):
        bounds.append((0, 0) if np.any(Yf[j][~pos] > 1e-12) else (0, None))
    A = np.hstack([Yf.T[pos], np.ones((pos.sum(), 1))])
    res = linprog(np.r_[np.zeros(k), -1.0], A_ub=A, b_ub=zf[pos], A_eq=np.r_[np.ones(k), 0.0].reshape(1, -1), b_eq=[1.0],
                  bounds=bounds + [(None, None)], method="highs")
    return res.x[:k], res.x[k]

ok_all = True
print("rows (digits 1, x, x+1, x^2, x^2+1, x^2+x, x^2+x+1), as floats:")
for w in WORDS:
    print(f"  {w or '-':6s} {[round(float(q), 6) for q in rows[w]]}")
for i, w in enumerate(WORDS):
    for b in (0, 1):
        z = times(Y[i], b)
        hit = [j for j in range(len(Y)) if all(z[c] == Y[j][c] for c in range(7))]
        if hit:
            print(f"{w or '-':6s} b={b}: image is the node {WORDS[hit[0]] or '-'}")
            continue
        t, slack = propose(z)
        tr = [F(round(x * 10 ** 6), 10 ** 6) for x in t]
        tr = [x if x > 0 else F(0) for x in tr]
        jmax = max(range(len(tr)), key=lambda j: tr[j])
        tr[jmax] += 1 - sum(tr)
        good = all(x >= 0 for x in tr) and sum(tr) == 1
        least = None
        for c in range(7):
            comb = Q(0)
            for j in range(len(Y)):
                if tr[j]:
                    comb = comb + Y[j][c] * tr[j]
            diff = z[c] - comb
            good = good and diff.sign() >= 0
            least = float(diff) if least is None else min(least, float(diff))
        if not good:
            # zero margin: two-node combination with weights (lambda^-e, 1 - lambda^-e)
            supp_idx = [j for j in range(len(Y)) if t[j] > 1e-7]
            good = False
            if len(supp_idx) == 2:
                for e in range(1, 7):
                    p = Q(1)
                    for _ in range(e):
                        p = p * INV
                    for j1, j2 in (supp_idx, supp_idx[::-1]):
                        if abs(float(p) - t[j1]) < 1e-5:
                            w1, w2 = p, Q(1) - p
                            diffs = [z[c] - (Y[j1][c] * w1 + Y[j2][c] * w2) for c in range(7)]
                            if w1.sign() >= 0 and w2.sign() >= 0 and all(d.sign() >= 0 for d in diffs):
                                good = True
                                zeros = [c for c in range(7) if diffs[c].is_zero()]
                                print(f"{w or '-':6s} b={b}: weights lambda^-{e} on {WORDS[j1] or '-'}, 1-lambda^-{e} on {WORDS[j2] or '-'}; "
                                      f"exact; coordinates with equality: {zeros}; least positive margin "
                                      f"{min([float(d) for d in diffs if not d.is_zero()] or [0.0]):.6f}")
            ok_all = ok_all and good
            if not good:
                print(f"{w or '-':6s} b={b}: NOT VERIFIED")
            continue
        ok_all = ok_all and good
        supp = {WORDS[j] or '-': str(tr[j]) for j in range(len(Y)) if tr[j]}
        print(f"{w or '-':6s} b={b}: weights {supp}; least exact margin {least:.6f}; verified={good}")
xs = [rows[w][1] for w in WORDS]
m = min(range(len(WORDS)), key=lambda j: float(xs[j]))
print("least coordinate on the digit x:", WORDS[m], xs[m], "equals lambda^-2:", xs[m] == INV * INV)
print("all coordinates of every node on x at least lambda^-2:", all(q >= INV * INV for q in xs))
print("ALL TWENTY INCLUSIONS VERIFIED EXACTLY:", ok_all)
