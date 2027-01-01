import itertools
from fractions import Fraction

import mpmath as mp
import numpy as np
import sympy as sp

mp.mp.dps = 50
x, T = sp.symbols("x T")
CAP = 4_000_000
UNITY = (1, 2, 3, 4, 5, 6, 8, 10, 12)


def mult_matrix(coeffs, elem):
    """Integer matrix of multiplication by elem (vector in basis 1,b,b^2,b^3) on Z[b]; f monic with coeffs c0..c3."""
    c0, c1, c2, c3 = coeffs

    def times_b(v):
        a0, a1, a2, a3 = v
        # b * (a0 + a1 b + a2 b^2 + a3 b^3) = a0 b + a1 b^2 + a2 b^3 + a3 b^4, b^4 = -(c3 b^3 + c2 b^2 + c1 b + c0)
        return [-a3 * c0, a0 - a3 * c1, a1 - a3 * c2, a2 - a3 * c3]

    cols = []
    basis_img = list(elem)
    for k in range(4):
        cols.append(basis_img)
        basis_img = times_b(basis_img)
    return sp.Matrix(4, 4, lambda i, j: cols[j][i])


def main():
    survivors_total = 0
    rows = []
    skipped = []
    for c0 in (2, -2):
        for c1, c2, c3 in itertools.product(range(-3, 4), repeat=3):
            f = x**4 + c3 * x**3 + c2 * x**2 + c1 * x + c0
            if not sp.Poly(f, x).is_irreducible:
                continue
            coeffs = (c0, c1, c2, c3)
            roots = mp.polyroots([1, c3, c2, c1, c0], maxsteps=200, extraprec=200)
            real_roots = sum(1 for r in roots if abs(mp.im(r)) < mp.mpf(10) ** -30)
            V = mp.matrix([[r**k for k in range(4)] for r in roots])
            W = V**-1
            target = [abs(r) ** 2 for r in roots]
            bounds = [int(mp.floor(sum(abs(W[k, s]) * target[s] for s in range(4)))) + 1 for k in range(4)]
            size = 1
            for b in bounds:
                size *= 2 * b + 1
            # conjugation stability: q with V q = conj(roots)
            q = W * mp.matrix([mp.conj(r) for r in roots])
            qrat = []
            stable = real_roots == 0
            for k in range(4):
                re, im = mp.re(q[k]), mp.im(q[k])
                fr = Fraction(float(re)).limit_denominator(64)
                if abs(im) > 1e-20 or abs(re - mp.mpf(fr.numerator) / fr.denominator) > 1e-20:
                    stable = False
                qrat.append(fr)
            bar_in_R = stable and all(fr.denominator == 1 for fr in qrat)
            if size > CAP:
                skipped.append((coeffs, size))
                continue
            Wf = np.array([[complex(W[k, s]) for s in range(4)] for k in range(4)])
            rootsf = np.array([complex(r) for r in roots])
            grids = np.meshgrid(*[np.arange(-b, b + 1) for b in bounds], indexing="ij")
            X = np.stack([g.ravel() for g in grids], axis=1).astype(np.float64)
            powers = np.stack([rootsf**k for k in range(4)], axis=0)  # 4 x 4 (k, s)
            vals = X @ powers  # (N, 4) embeddings of mu
            tgt = np.abs(rootsf) ** 2
            ok = np.all(np.abs(np.abs(vals) - tgt) < 1e-6 * tgt, axis=1)
            cand = X[ok].astype(np.int64)
            B = mult_matrix(coeffs, [0, 1, 0, 0])
            Binv = B.inv()
            found = []
            for v in cand:
                v = [int(t) for t in v]
                emb = [sum(v[k] * r**k for k in range(4)) for r in roots]
                if any(abs(abs(emb[s]) - target[s]) > mp.mpf(10) ** -30 for s in range(4)):
                    continue
                w = Binv * sp.Matrix([v[0] - 1, v[1], v[2], v[3]])
                if not all(sp.nsimplify(t).is_integer for t in w):
                    continue
                M = mult_matrix(coeffs, v)
                P = sp.expand((T * B**2 - M).det())
                fac = sp.factor_list(sp.Poly(P, T))
                factors = [(sp.Poly(g, T), e) for g, e in fac[1]]
                d = [e for g, e in factors if g.degree() > 0]
                g0 = [g for g, e in factors if g.degree() > 0]
                lead = [abs(g.LC()) for g in g0]
                zeta_unity = None
                if stable:
                    zs = [emb[s] / mp.conj(roots[s]) ** 2 for s in range(4)]
                    zeta_unity = next((n for n in UNITY if all(abs(z**n - 1) < mp.mpf(10) ** -25 for z in zs)), None)
                found.append((v, fac[0], [(str(g.as_expr()), e) for g, e in factors], zeta_unity))
            survivors_total += len(found)
            barsq = None
            if stable:
                # is bar(beta)^2 in R? coordinates of q(b)^2
                qv = [sp.Rational(fr.numerator, fr.denominator) for fr in qrat]
                Q = mult_matrix(coeffs, [0, 0, 0, 0])  # placeholder to keep types
                Qm = sp.zeros(4, 4)
                Bp = sp.eye(4)
                for k in range(4):
                    Qm += qv[k] * Bp
                    Bp = Bp * B
                sq = (Qm * Qm) * sp.Matrix([1, 0, 0, 0])
                barsq = all(t.is_integer for t in sq)
            rows.append((coeffs, real_roots, stable, bar_in_R, barsq, size, found))
    for coeffs, nreal, stable, bar_in_R, barsq, size, found in rows:
        if found or stable:
            print(f"f=(c0,c1,c2,c3)={coeffs} real_roots={nreal} conj_stable={stable} bar_beta_in_R={bar_in_R} "
                  f"bar_beta_sq_in_R={barsq} box={size} critical={len(found)}")
            for v, content, facs, zu in found:
                print(f"    mu={v} P: content {content}, factors {facs}, mu/barbeta^2 root of unity of order {zu}")
    nr = sum(1 for r in rows if r[1] > 0 and r[6])
    print(f"irreducible polys checked: {len(rows)}; skipped (box > {CAP}): {len(skipped)} {skipped}")
    print(f"total critical multipliers: {survivors_total}; polys with a real root and a critical multiplier: {nr}")
    print(f"conj-stable (CM) polys: {sum(1 for r in rows if r[2])}; with a critical multiplier: {sum(1 for r in rows if r[2] and r[6])}")
    print(f"non-stable totally complex polys with a critical multiplier: {sum(1 for r in rows if (not r[2]) and r[1] == 0 and r[6])}")


main()
