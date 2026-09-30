from fractions import Fraction
from itertools import combinations
from math import gcd

def mechanical_increments(u, z):
    return [((t + 1) * z) // u - (t * z) // u for t in range(u)]

def mechanical_multiplier(u, z):
    n = u + z
    D = 2**n - 3**u
    U = [(t * z) // u for t in range(u + 1)]
    rho = sum(2**(t + U[t]) * 3**(u - 1 - t) for t in range(u))
    return Fraction(rho, D), D

def cyclic_factor_count(word, r):
    u = len(word)
    return len({
        tuple(word[(i + j) % u] for j in range(r))
        for i in range(u)
    })

rows = words = legal = strip = 0
best = None
hit = None

for u in range(2, 23):
    for z in range(1, u):
        if gcd(u, z) != 1:
            continue
        mm, D = mechanical_multiplier(u, z)
        if D <= 1:
            continue
        a = mechanical_increments(u, z)
        mechanical = tuple(a)
        rows += 1

        forced_11 = 2 * z - u
        possible_k = [
            k for k in range(1, u - 3)
            if 2**k < forced_11
        ]
        if not possible_k:
            continue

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

            for k in possible_k:
                if not (Fraction(9 * 3**k, 1) < S <= Fraction(16 * 3**k, 1)):
                    continue
                strip += 1
                r = k + 3
                fc = cyclic_factor_count(g, r)
                item = (fc / u, fc, u, z, k, M, S, tuple(g), tuple(L))
                if best is None or item[0] > best[0]:
                    best = item
                if fc == u:
                    hit = item
                    break
            if hit:
                break
        if hit:
            break
    if hit:
        break

print("eligible_rows", rows)
print("binary_words_inspected", words)
print("nonmechanical_legal_words", legal)
print("strict_strip_evaluations", strip)
print("hit", hit)
print("best_factor_ratio", best)
