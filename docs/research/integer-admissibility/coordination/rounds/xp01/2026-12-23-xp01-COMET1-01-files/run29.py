"""Run 29 (wave 7, live): the two quartic power orders of run 28 with four critical multipliers.

f1 = x^4 - 4x^3 + 3x^2 + 2x + 2 and f2 = x^4 + 4x^3 + 3x^2 - 2x + 2.
(1) Quadratic subfields: for m in {-1, -2, -3, -7, -14, 2, 7, 14}, does f factor over Q(sqrt m)? (sympy, exact.)
(2) Cycle census of each of the four critical systems of each order (multipliers from run28.out), with the rules of run 27:
    every nonzero start in [-2,2]^4, at most 20000 steps, escape above 10^30.
"""
import itertools
import sympy as sp
import numpy as np

x = sp.symbols("x")
ORDERS = {(2, 2, 3, -4): [(-1, -2, -2, 1), (-1, -1, -1, 1), (1, 1, 1, -1), (1, 2, 2, -1)],
          (2, -2, 3, 4): [(-1, 1, -1, -1), (-1, 2, -2, -1), (1, -2, 2, 1), (1, -1, 1, 1)]}


def times_beta(v, f):
    a0, a1, a2, a3 = f; t = v[3]
    return [-a0 * t, v[0] - a1 * t, v[1] - a2 * t, v[2] - a3 * t]


def mul(u, v, f):
    r = [0, 0, 0, 0]; e = list(u)
    for k in range(4):
        r = [p + v[k] * q for p, q in zip(r, e)]
        e = times_beta(e, f)
    return r


def div_beta(z, f):
    a0, a1, a2, a3 = f; h = z[0] // a0
    return [z[1] - h * a1, z[2] - h * a2, z[3] - h * a3, -h]


def step(z, mu, f):
    if z[0] % 2 == 0:
        return div_beta(z, f)
    w = mul(mu, z, f); w[0] += 1
    return div_beta(w, f)


for f, mus in ORDERS.items():
    a0, a1, a2, a3 = f
    expr = x ** 4 + a3 * x ** 3 + a2 * x ** 2 + a1 * x + a0
    sub = [m for m in (-1, -2, -3, -7, -14, 2, 7, 14) if len(sp.factor_list(expr, extension=sp.sqrt(m))[1]) > 1]
    places = sorted({round(abs(r), 6) for r in np.roots([1, a3, a2, a1, a0])})
    print(f"f = {sp.expand(expr)}: factors over Q(sqrt m) for m in {sub}; |beta| at places {places}", flush=True)
    for mu in mus:
        cycles = {}; per = esc = und = 0
        for z0 in itertools.product(range(-2, 3), repeat=4):
            if not any(z0):
                continue
            z = list(z0); seen = set(); fate = "u"
            for _ in range(20000):
                k = tuple(z)
                if k in seen:
                    fate = "c"; break
                if max(abs(v) for v in z) > 10 ** 30:
                    fate = "e"; break
                seen.add(k); z = step(z, mu, f)
            if fate == "c":
                per += 1; cyc = [tuple(z)]; y = step(list(z), mu, f)
                while tuple(y) != cyc[0]:
                    cyc.append(tuple(y)); y = step(y, mu, f)
                cycles.setdefault(min(cyc), len(cyc))
            elif fate == "e":
                esc += 1
            else:
                und += 1
        print(f"  mu={mu}: periodic {per}, escaped {esc}, undecided {und}, distinct cycles {len(cycles)}, "
              f"lengths {sorted(cycles.values())[:12]}", flush=True)
