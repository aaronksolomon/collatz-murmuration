import itertools

import sympy as sp

STEPS = 20_000
CAP2 = 10**80  # squared-height cap, i.e. height 1e40


def q_step(z, sign):
    a, b = z
    if a % 2 == 0:
        # z * (1 - tau) / 2 ; (a + b t)(1 - t) = a + (b - a) t - b t^2 = a + (b - a) t - b (t - 2) = (a + 2b) + (-a) t
        return ((a + 2 * b) // 2, (-a) // 2)
    # mu z + 1 with mu = sign (1 + tau): (1 + t)(a + b t) = a + (a + b) t + b t^2 = (a - 2b) + (a + 2b) t
    c, d = sign * (a - 2 * b) + 1, sign * (a + 2 * b)
    # then divide by tau: c must be even
    assert c % 2 == 0
    return ((c + 2 * d) // 2, (-c) // 2)


def q_height2(z):
    a, b = z
    return a * a + a * b + 2 * b * b


def census(starts, step, height2):
    cycles = {}
    undecided = 0
    periodic_starts = 0
    for s in starts:
        seen = {}
        z = s
        t = 0
        while z not in seen and t < STEPS and height2(z) < CAP2:
            seen[z] = t
            z = step(z)
            t += 1
        if z in seen:
            t0 = seen[z]
            cyc = []
            w = z
            while True:
                cyc.append(w)
                w = step(w)
                if w == z:
                    break
            key = min(cyc, key=lambda u: (height2(u), u))
            cycles[key] = len(cyc)
            if t0 == 0:
                periodic_starts += 1
        else:
            undecided += 1
    return cycles, undecided, periodic_starts


def report(name, starts, step, height2):
    starts = list(starts)
    cycles, und, per = census(starts, step, height2)
    lengths = sorted(cycles.values())
    print(flush=True)
    print(f"{name}: starts {len(starts)}, distinct cycles {len(cycles)}, undecided {und} ({und / len(starts):.4f}), "
          f"periodic starts {per}; cycle lengths {lengths[:30]}{' ...' if len(lengths) > 30 else ''}; longest {max(lengths) if lengths else None}")
    return cycles


for sign, label in ((1, "Q+"), (-1, "Q-")):
    prev = set()
    for r in (5, 10, 20):
        starts = [(a, b) for a in range(-r, r + 1) for b in range(-r, r + 1) if (a, b) != (0, 0)]
        cyc = report(f"{label} r={r}", starts, lambda z, s=sign: q_step(z, s), q_height2)
        new = set(cyc) - prev
        print(f"   new cycles at r={r}: {len(new)}", flush=True)
        prev |= set(cyc)

# C4: beta^4 = 2 beta^3 - 3 beta^2 - 2
x = sp.symbols("x")
c0, c1, c2, c3 = 2, 0, 3, -2


def times_b(v):
    a0, a1, a2, a3 = v
    return (-a3 * c0, a0 - a3 * c1, a1 - a3 * c2, a2 - a3 * c3)


def mul(u, v):
    out = [0, 0, 0, 0]
    bp = list(v)
    for k in range(4):
        out = [o + u[k] * p for o, p in zip(out, bp)]
        bp = list(times_b(bp))
    return tuple(out)


B = sp.Matrix(4, 4, lambda i, j: [list(times_b(e)) for e in ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))][j][i])
Binv = B.inv()
den = sp.ilcm(*[sp.fraction(t)[1] for t in Binv])
BinvI = [[int(t * den) for t in Binv.row(i)] for i in range(4)]
MU = (-1, 0, -1, 0)
roots = sp.Poly(x**4 + c3 * x**3 + c2 * x**2 + c1 * x + c0, x).nroots(n=30)
r0 = complex(roots[0])


def div_b(v):
    w = [sum(BinvI[i][j] * v[j] for j in range(4)) for i in range(4)]
    assert all(t % den == 0 for t in w)
    return tuple(t // den for t in w)


def c4_step(z):
    if z[0] % 2 == 0:
        return div_b(z)
    m = mul(MU, z)
    return div_b((m[0] + 1, m[1], m[2], m[3]))


def c4_height2(z):
    val = sum(z[k] * r0**k for k in range(4))
    h = abs(val) ** 2
    return int(min(h, 1e300))


prev = set()
for r in (1, 2):
    starts = [v for v in itertools.product(range(-r, r + 1), repeat=4) if any(v)]
    cyc = report(f"C4 r={r}", starts, c4_step, c4_height2)
    print(f"   new cycles at r={r}: {len(set(cyc) - prev)}")
    prev |= set(cyc)


def z3_step(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


report("Z3 |x|<=10^4", [n for n in range(-10**4, 10**4 + 1) if n != 0], z3_step, lambda n: n * n)
