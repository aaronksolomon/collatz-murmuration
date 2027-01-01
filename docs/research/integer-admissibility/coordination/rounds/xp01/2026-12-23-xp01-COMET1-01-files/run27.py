"""Run 27 (wave 7, live): cycle census for the twelve critical quartic systems of run 26.

Ring Z[beta], f = x^4 + a3 x^3 + a2 x^2 + a1 x + a0; map z -> z/beta if c0 is even, else (mu z + 1)/beta.
Starts: every nonzero coordinate vector in [-2, 2]^4 (624).  Each followed at most 20000 steps; escape when a coordinate exceeds
10^30; a repeated state is a cycle, keyed by its least state.  Printed per system: |beta| at the two complex places, periodic,
escaped, undecided, distinct cycles and their lengths.
"""
import itertools
import numpy as np

SYSTEMS = [((2, -2, 3, -3), (-1, 0, -2, 1)), ((2, -2, 3, -3), (1, 0, 2, -1)),
           ((2, 0, 3, -2), (-1, 0, -1, 0)), ((2, 0, 3, -2), (1, 0, 1, 0)),
           ((2, 0, -1, 0), (-1, 0, 1, 0)), ((2, 0, -1, 0), (1, 0, -1, 0)),
           ((2, 0, 1, 0), (-1, 0, -1, 0)), ((2, 0, 1, 0), (1, 0, 1, 0)),
           ((2, 0, 3, 2), (-1, 0, -1, 0)), ((2, 0, 3, 2), (1, 0, 1, 0)),
           ((2, 2, 3, 3), (-1, 0, -2, -1)), ((2, 2, 3, 3), (1, 0, 2, 1))]   # f = (a0, a1, a2, a3), mu coords


def times_beta(v, f):
    a0, a1, a2, a3 = f; t = v[3]
    return [-a0 * t, v[0] - a1 * t, v[1] - a2 * t, v[2] - a3 * t]


def mul(u, v, f):
    r = [0, 0, 0, 0]; e = list(u)
    for k in range(4):
        r = [x + v[k] * y for x, y in zip(r, e)]
        e = times_beta(e, f)
    return r


def div_beta(z, f):  # z with even c0; 1/beta = -(beta^3 + a3 beta^2 + a2 beta + a1)/a0
    a0, a1, a2, a3 = f
    h = z[0] // a0
    return [z[1] - h * a1, z[2] - h * a2, z[3] - h * a3, -h]


for f, mu in SYSTEMS:
    a0, a1, a2, a3 = f
    roots = np.roots([1, a3, a2, a1, a0])
    places = sorted({round(abs(r), 6) for r in roots})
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
            seen.add(k)
            if z[0] % 2 == 0:
                z = div_beta(z, f)
            else:
                w = mul(mu, z, f); w[0] += 1
                z = div_beta(w, f)
        if fate == "c":
            per += 1
            cyc = [tuple(z)]; y = list(z)
            while True:
                y = div_beta(y, f) if y[0] % 2 == 0 else div_beta([a + (i == 0) for i, a in enumerate(mul(mu, y, f))], f)
                if tuple(y) == cyc[0]:
                    break
                cyc.append(tuple(y))
            cycles.setdefault(min(cyc), len(cyc))
        elif fate == "e":
            esc += 1
        else:
            und += 1
    lens = sorted(cycles.values())
    print(f"f=(a0,a1,a2,a3)={f} mu={mu} |beta| at places {places}: periodic {per}, escaped {esc}, undecided {und}, "
          f"distinct cycles {len(cycles)}, lengths {lens[:15]}{'...' if len(lens) > 15 else ''}", flush=True)
