from fractions import Fraction
from itertools import combinations
from math import gcd, log2, comb

def mechanical_increments(u, z):
    return [((t + 1) * z) // u - (t * z) // u for t in range(u)]

def mechanical_multiplier(u, z):
    n = u + z
    D = 2**n - 3**u
    U = [(t * z) // u for t in range(u + 1)]
    rho = sum(2**(t + U[t]) * 3**(u - 1 - t) for t in range(u))
    return Fraction(rho, D), D

def factor_count(g, r):
    u = len(g)
    return len({
        tuple(g[(i + j) % u] for j in range(r))
        for i in range(u)
    })

def high_future_count(g, ell, m):
    u = len(g)
    return sum(
        sum(g[(i + j) % u] for j in range(ell)) >= m
        for i in range(u)
    )

def ceil_log3(S):
    r = 0
    p = Fraction(1, 1)
    while p < S:
        p *= 3
        r += 1
    return r

alpha0 = log2(1.5)
params = []
for ell in range(2, 7):
    m = int(ell * alpha0) + 1
    A = sum(comb(ell, j) for j in range(m, ell + 1))
    params.append((ell, m, A))

rows = words = legal = evaluations = 0
hit = None
best = None
best_by_ell = {}

for u in range(3, 23):
    for z in range(1, u):
        if gcd(u, z) != 1:
            continue
        mm, D = mechanical_multiplier(u, z)
        if D <= 1:
            continue
        a = mechanical_increments(u, z)
        mechanical = tuple(a)
        rows += 1

        for ones in combinations(range(u), z):
            words += 1
            g = [0] * u
            for i in ones:
                g[i] = 1
            if tuple(g) == mechanical:
                continue

            L = [0]
            ok = True
            for aa, gg in zip(a, g):
                L.append(L[-1] + aa - gg)
                if L[-1] < 0:
                    ok = False
                    break
            if not ok or len(L) != u + 1 or L[-1] != 0:
                continue
            legal += 1

            M = max(L)
            S = (2**M) * mm

            for ell, m, A in params:
                if ell >= u:
                    continue
                N = high_future_count(g, ell, m)
                for k in range(0, u - ell - 1):
                    if N <= A * 2**k:
                        continue
                    lower = Fraction(3**(ell + k), 1)
                    upper = Fraction(2**(ell + m) * 3**k, 1)
                    if not (lower < S <= upper):
                        continue

                    r0 = ceil_log3(S)
                    if not (1 <= r0 < u):
                        continue
                    evaluations += 1
                    fc = factor_count(g, r0)
                    item = (
                        fc / u, fc, u, z, ell, m, A, k, N, M,
                        S, r0, tuple(g), tuple(L)
                    )
                    if best is None or item[0] > best[0]:
                        best = item
                    old = best_by_ell.get(ell)
                    if old is None or item[0] > old[0]:
                        best_by_ell[ell] = item

                    if fc == u:
                        hit = item
                        break
                if hit:
                    break
            if hit:
                break
        if hit:
            break
    if hit:
        break

print("eligible_rows", rows)
print("binary_words", words)
print("nonmechanical_legal", legal)
print("strict_strip_evaluations", evaluations)
print("hit", hit)
print("best", best)
print("best_by_ell", best_by_ell)
