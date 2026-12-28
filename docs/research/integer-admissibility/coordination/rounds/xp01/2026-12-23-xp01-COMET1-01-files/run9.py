"""Run 9: power exponents of every power base of degree 3-6 over F_2 (COMET1 wave 2, item 3).

Upper side (proved): the least count over [2^k, 2^(k+1)) is at most s_h(x^(2^k)) = f M_0^k e_x =: a_k.  The exact integer
sequence a_k satisfies its minimal linear recurrence (Berlekamp-Massey over Q on 2N+4 terms, N the state count, which by
Cayley-Hamilton determines it), so a_k = O(k^m rho0^k) with rho0 the largest modulus of a root of that recurrence.
Lower side (proved): a capped-row certificate at a rational rate r gives least count >= c r^k for every k.
"""
import sys, time
from fractions import Fraction
import numpy as np
import sympy as sp_
from census import *

T0 = time.time()
x_ = sp_.symbols("t")


def berlekamp_massey(seq):
    """Minimal recurrence over Q: returns c with seq[n] = sum_{i>=1} c[i] seq[n-i]."""
    s = [Fraction(v) for v in seq]
    C, B = [Fraction(1)], [Fraction(1)]
    L, m, b = 0, 1, Fraction(1)
    for n in range(len(s)):
        d = s[n] + sum(C[i] * s[n - i] for i in range(1, L + 1))
        if d == 0:
            m += 1
            continue
        T = list(C)
        coef = d / b
        C = C + [Fraction(0)] * (len(B) + m - len(C))
        for i in range(len(B)):
            C[i + m] -= coef * B[i]
        if 2 * L <= n:
            L, B, b, m = n + 1 - L, T, d, 1
        else:
            m += 1
    return C[:L + 1], L


import re
POWER = set()
for f in ("run1.out", "run2.out"):
    for line in open(f):
        m = re.match(r"(x\^\d\S*) \| power", line)
        if m:
            POWER.add(m.group(1))
words = list(primitive_words(2, 5))
ladder = (0.995, 0.985, 0.97, 0.95, 0.92, 0.88, 0.83)
for D in (3, 4, 5, 6):
    for h in monics(2, D):
        if pstr(h) not in POWER:
            continue  # clocks and slow bases of runs 1-2 are skipped
        S = x_system(h, 2)
        if time.time() - T0 > 1620:
            print(pstr(h), "| NOT REACHED"); continue
        t = time.time()
        N = S.N
        # exact Python integers (the counts exceed int64 for degree 6)
        M0 = S.mats[0].tocoo()
        v = [int(u) for u in S.v1]
        a = [sum(v)]
        for _ in range(2 * N + 4):
            w = [0] * N
            for r_, c_, val in zip(M0.row, M0.col, M0.data):
                w[r_] += int(val) * v[c_]
            v = w
            a.append(sum(v))
        C, L = berlekamp_massey(a)
        # BM convention: s[n] + sum_{i>=1} C[i] s[n-i] = 0, so the characteristic polynomial is t^L + sum C[i] t^(L-i)
        poly = sp_.Poly(sum(C[i] * x_ ** (L - i) for i in range(L + 1)), x_)
        rho0 = max(abs(r) for r in np.roots([float(c) for c in poly.all_coeffs()]))
        fac = [f for f, _ in sp_.factor_list(poly.as_expr())[1]]

        def fmod(f):
            co = [float(c) for c in sp_.Poly(f, x_).all_coeffs()]
            return max(abs(r) for r in np.roots(co)) if len(co) > 1 else 0.0

        rhofac = min((f for f in fac if abs(fmod(f) - rho0) < 1e-7), key=lambda f: sp_.degree(f, x_))
        best = min((growth_rate(S, 1, w, iters=300), "".join(map(str, w))) for w in words)
        lc = [u[0] for u in least_counts(S, 16)]
        meas = (lc[16] / lc[12]) ** 0.25
        cert = None
        target = min(rho0, best[0])
        for fr in ladder:
            if time.time() - t > 40:
                break
            r = Fraction(target * fr).limit_denominator(40)
            if r <= 1:
                break
            res = power_certificate(S, r.numerator, r.denominator, scale=36, cap=2, max_rows=8000)
            if res is not None and res[1] > 0:
                cert = (r, len(res[0]), res[1])
                break
        cs = f"{cert[0]} ({float(cert[0]):.4f}), rows {cert[1]}, const {cert[2]}" if cert else "none in ladder"
        print(f"{pstr(h)} | rho0 {rho0:.5f} root of {sp_.sstr(rhofac)} (recurrence order {L}) | best word {best[1]} {best[0]:.5f} | "
              f"measured {meas:.4f} | certified {cs} | {time.time()-t:.1f}s")
        sys.stdout.flush()
print(f"wall {time.time() - T0:.1f}s")
