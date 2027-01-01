"""Run 28 (wave 7, live; run 26 with |a1|, |a2|, |a3| <= 5): critical multipliers in power orders of quartic fields.

For every monic irreducible quartic f = x^4 + a3 x^3 + a2 x^2 + a1 x + a0 with a0 = +-2 and |a1|, |a2|, |a3| <= 3, R = Z[beta]:
find every mu = c0 + c1 beta + c2 beta^2 + c3 beta^3 in R with c0 odd (mu = 1 mod beta, since R/beta R = F_2 by c0 mod 2)
and |mu| = |beta|^2 at every complex embedding ("zero drift at every infinite place").
Enumeration: the coordinates are bounded by |c_j| <= sum_i |V^-1_{ji}| |beta_i|^2 (V the Vandermonde matrix); candidates are
tested in floating point (relative tolerance 1e-9) and then exactly, by P(T) = det(T B^2 - M) = 4 (g/a)^d (GCR6/02 section 4):
the run factors P over Z, records d, a, g, and checks that every root of g has modulus 1 (to 1e-9).
Orders whose box has more than 2*10^6 points are skipped and counted.
Printed: every order with at least one critical multiplier, its multipliers, d, g and whether f has a real root;
and totals.
"""
import itertools
import numpy as np
import sympy as sp

T, x = sp.symbols("T x")
CAP = 2 * 10 ** 6


def mult_matrix(coeffs, f):  # matrix of multiplication by element with power-basis coeffs, in basis 1, b, b^2, b^3
    a0, a1, a2, a3 = f
    def times_beta(v):
        top = v[3]
        return [-a0 * top, v[0] - a1 * top, v[1] - a2 * top, v[2] - a3 * top]
    cols = []
    e = list(coeffs)
    for _ in range(4):
        cols.append(e); e = times_beta(e)
    return sp.Matrix(4, 4, lambda i, j: cols[j][i])


hits_total = 0; orders_with = 0; skipped = 0; tested = 0; bad_pred = 0
for a3, a2, a1 in itertools.product(range(-5, 6), repeat=3):
    for a0 in (2, -2):
        f = (a0, a1, a2, a3)
        poly = sp.Poly(x ** 4 + a3 * x ** 3 + a2 * x ** 2 + a1 * x + a0, x)
        if not poly.is_irreducible:
            continue
        tested += 1
        roots = np.roots([1, a3, a2, a1, a0])
        V = np.vander(roots, 4, increasing=True)
        Vi = np.linalg.inv(V)
        target = np.abs(roots) ** 2
        bound = [int(np.floor(sum(abs(Vi[j, i]) * target[i] for i in range(4)) + 1e-9)) for j in range(4)]
        size = np.prod([2 * b + 1 for b in bound])
        if size > CAP:
            skipped += 1; continue
        found = []
        for c in itertools.product(*[range(-b, b + 1) for b in bound]):
            if c[0] % 2 == 0:
                continue
            mu = V @ np.array(c, dtype=complex)
            if np.all(np.abs(np.abs(mu) - target) <= 1e-9 * target):
                found.append(c)
        if not found:
            continue
        orders_with += 1
        B = mult_matrix([0, 1, 0, 0], f); B2 = B * B
        desc = []
        for c in found:
            M = mult_matrix(list(c), f)
            P = sp.Poly((T * B2 - M).det(), T)
            fl = sp.factor_list(P.as_expr())
            facs = [(sp.Poly(g, T), e) for g, e in fl[1]]
            if len(facs) != 1 or abs(fl[0]) != 1:
                bad_pred += 1; desc.append((c, "P not (const)*g^d", str(P.as_expr()))); continue
            g, d = facs[0]
            a = abs(g.LC())
            groots = np.roots([float(v) for v in g.all_coeffs()])
            ok = (a ** d == 4) and np.all(np.abs(np.abs(groots) - 1) < 1e-9)
            if not ok:
                bad_pred += 1
            desc.append((c, d, str(g.as_expr()), "ok" if ok else "FAILS"))
        hits_total += len(found)
        real = any(abs(r.imag) < 1e-12 for r in roots)
        print(f"f = x^4{a3:+d}x^3{a2:+d}x^2{a1:+d}x{a0:+d} (real root: {real}): {len(found)} critical: {desc}", flush=True)
print(f"irreducible quartics tested {tested}, skipped (box > {CAP}) {skipped}, orders with a critical multiplier {orders_with}, "
      f"multipliers {hits_total}, failures of P = 4(g/a)^d with a^d = 4 and |roots g| = 1: {bad_pred}")
