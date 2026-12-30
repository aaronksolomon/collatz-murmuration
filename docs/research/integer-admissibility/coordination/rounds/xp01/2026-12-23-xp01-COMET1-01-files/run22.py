"""Run 22 (wave 5, live): the linear part of a two-place certificate in the family x^n - 2x^(n-1) - 2x + 2, 3 <= n <= 30.

At each place p other than the tiling one (largest real root), with root r: even slope e_p = 1/|r|, odd slope o_p = |r-1|/|r|.
Vector v_p = (log e_p, log o_p).  Single-place certificate (linear part): some v_p in the open positive or open negative quadrant.
Weighted log-linear potential (any number of places, linear part only): weights w >= 0 with sum w v_p in the open positive
quadrant ("expanding") or open negative quadrant ("contracting").  By the 2-D Caratheodory theorem two places suffice when any do.
Decided exactly on the finite set of vectors: positive cone meets the open quadrant iff some v_p is in it, or some pair
v_p, v_q has v_p in {x<0<y} region and v_q in {y<0<x} region with the segment crossing the quadrant (det test).
Printed per n: single-place expanding/contracting counts (places counted once per conjugate pair), and whether a two-place
weighted potential exists for expansion and for contraction, with a witness pair and weights.
"""
import numpy as np


def cone_hits(vs, sign):
    # does a nonnegative combination of vs lie strictly inside the quadrant {sign*x>0, sign*y>0}?
    V = [(sign * a, sign * b) for a, b in vs]
    for i, (a, b) in enumerate(V):
        if a > 0 and b > 0:
            return ("single", i)
    for i, (a, b) in enumerate(V):
        for j, (c, d) in enumerate(V):
            if a < 0 < b and d < 0 < c:
                # w1*(a,b) + w2*(c,d) with both coordinates > 0: need w2/w1 in (-a/c, b/(-d))
                lo, hi = -a / c, b / (-d)
                if lo < hi:
                    return ("pair", i, j, (lo + hi) / 2)
    return None


for n in range(3, 31):
    poly = [1, -2] + [0] * (n - 3) + [-2, 2]
    roots = np.roots(poly)
    b = max(r.real for r in roots if abs(r.imag) < 1e-12)
    vs = []; rs = []
    for r in roots:
        if abs(r - b) < 1e-9 or r.imag < -1e-12:
            continue
        vs.append((float(np.log(1 / abs(r))), float(np.log(abs(r - 1) / abs(r))))); rs.append(r)
    se = sum(1 for a, c in vs if a > 0 and c > 0); sc = sum(1 for a, c in vs if a < 0 and c < 0)
    ex = cone_hits(vs, 1); co = cone_hits(vs, -1)
    def show(h):
        if h is None:
            return "none"
        if h[0] == "single":
            return f"single place r={np.round(rs[h[1]], 4)}"
        return f"pair r={np.round(rs[h[1]], 4)}, r'={np.round(rs[h[2]], 4)}, weight ratio {h[3]:.4f}"
    print(f"n={n:2d}: single expanding {se}, single contracting {sc}; two-place expanding: {show(ex)}; two-place contracting: {show(co)}", flush=True)
