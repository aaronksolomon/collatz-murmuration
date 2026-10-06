from fractions import Fraction
from itertools import combinations
from math import gcd, log2

def mech_a(u, z):
    return [((t + 1) * z) // u - (t * z) // u for t in range(u)]

def m_mech(u, z):
    n = u + z
    D = 2**n - 3**u
    U = [(t * z) // u for t in range(u + 1)]
    rho = sum(2**(t + U[t]) * 3**(u - 1 - t) for t in range(u))
    return Fraction(rho, D)

def factor_count(g, r):
    u = len(g)
    return len({
        tuple(g[(i + j) % u] for j in range(r))
        for i in range(u)
    })

def H2(p):
    return -p * log2(p) - (1 - p) * log2(1 - p)

legal = 0
r29_pass = 0
closest = None

for u in range(2, 21):
    for z in range(1, u):
        if gcd(u, z) != 1:
            continue
        D = 2**(u + z) - 3**u
        if D <= 1:
            continue

        a = mech_a(u, z)
        mm = m_mech(u, z)

        for ones in combinations(range(u), z):
            g = [0] * u
            for i in ones:
                g[i] = 1

            L = [0]
            for aa, gg in zip(a, g):
                L.append(L[-1] + aa - gg)
                if L[-1] < 0:
                    break
            if len(L) != u + 1 or L[-1] != 0:
                continue

            legal += 1
            M = max(L)
            S = (2**M) * mm

            r = 0
            while Fraction(3**r, 1) < S:
                r += 1
            if not (0 < r < u):
                continue
            if factor_count(g, r) != u:
                continue

            r29_pass += 1
            alpha = z / u
            margin = log2(u) - H2(alpha) * r
            item = (margin, u, z, tuple(g), tuple(L), M, mm, r)
            if closest is None or margin > closest[0]:
                closest = item

            # ENT violation would require margin > 0.
            assert margin <= 1e-12

print("legal_binary_words", legal)
print("r29_uniqueness_words", r29_pass)
print("closest_margin", closest)
