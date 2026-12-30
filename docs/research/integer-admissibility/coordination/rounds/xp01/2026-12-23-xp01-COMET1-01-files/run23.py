"""Run 23 (wave 5, line-check of CYGNUS1/05 run 15, shells 1-4): an independent implementation of the tower map.

Z[alpha], alpha^4 = alpha^2 - 2, tau = alpha^2, mu = +-(1 - tau) = +-conj(tau).
T(z) = z/alpha if z is even (alpha | z), else (mu z + 1)/alpha.
Written from the definition, not from towerlib.py: elements are length-4 coefficient lists; multiplication is generic
polynomial multiplication reduced by alpha^4 = alpha^2 - 2; division by alpha uses alpha * (alpha - alpha^3) = -alpha^4 + alpha^2 = 2.
Rules as run 15: every nonzero start with max |coordinate| = R, R = 1..4; 10^5 steps; escape when a coordinate exceeds 10^60;
a repeated state is a cycle, keyed by its least state (tuple order).  Per shell: starts, periodic, escaped, undecided, new cycles,
cumulative cycles.
"""
import itertools

N = 4


def mul(a, b):
    r = [0] * 7
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    for k in range(6, 3, -1):  # alpha^k = alpha^(k-2) - 2 alpha^(k-4)
        c = r[k]; r[k] = 0
        r[k - 2] += c; r[k - 4] -= 2 * c
    return r[:4]


TAU = [0, 0, 1, 0]
INV2 = [0, 1, 0, -1]  # alpha * INV2 = 2


def div_alpha(z):
    assert z[0] % 2 == 0
    h = z[0] // 2
    rest = [z[1], z[2], z[3], 0]
    return [x + h * y for x, y in zip(rest, INV2)]


def step_factory(sign):
    mu = [sign * x for x in (1, 0, -1, 0)]
    def step(z):
        if z[0] % 2 == 0:
            return div_alpha(z)
        w = mul(mu, z); w[0] += 1
        return div_alpha(w)
    return step


assert mul([0, 1, 0, 0], INV2) == [2, 0, 0, 0]
assert mul(TAU, TAU) == [-2, 0, 1, 0]  # tau^2 = tau - 2

for sign in (1, -1):
    step = step_factory(sign); cycles = {}
    print("## tower mu=%sconj(tau)" % ("+" if sign > 0 else "-"), flush=True)
    for R in range(1, 5):
        f = {"cycle": 0, "escape": 0, "undecided": 0}; new = 0
        for z0 in itertools.product(range(-R, R + 1), repeat=4):
            if not any(z0) or max(abs(v) for v in z0) != R:
                continue
            z = list(z0); seen = set(); fate = "undecided"
            for t in range(10 ** 5):
                k = tuple(z)
                if k in seen:
                    fate = "cycle"; break
                if max(abs(v) for v in z) > 10 ** 60:
                    fate = "escape"; break
                seen.add(k); z = step(z)
            f[fate] += 1
            if fate == "cycle":
                c = [tuple(z)]; y = step(list(z))
                while tuple(y) != c[0]:
                    c.append(tuple(y)); y = step(y)
                key = min(c)
                if key not in cycles:
                    cycles[key] = len(c); new += 1
        n = sum(f.values())
        print(f"  shell R={R}: starts {n}, periodic {f['cycle']}, escaped {f['escape']}, undecided {f['undecided']}, "
              f"new cycles {new}, cumulative {len(cycles)}", flush=True)
