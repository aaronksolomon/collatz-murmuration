from fractions import Fraction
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

rows = profiles = strip = 0
hit = None
best = None

for u in range(3, 19):
    for z in range(1, u):
        if gcd(u, z) != 1:
            continue
        mm, D = mechanical_multiplier(u, z)
        if D <= 1:
            continue

        w = 2 * z - u
        admissible = []
        for k in range(0, u - 3):
            if w > 2**k:
                emax = (w - 2**k - 1) // (k + 4)
                if emax >= 0:
                    admissible.append((k, emax))
        if not admissible:
            continue

        emax_global = max(emax for _, emax in admissible)
        a = mechanical_increments(u, z)
        rows += 1
        g = [0] * u
        Ls = [0] * (u + 1)

        def rec(t, L, eacc, M, support):
            global profiles, strip, hit, best
            if hit is not None or eacc > emax_global:
                return
            if t == u:
                if L != 0:
                    return
                profiles += 1
                if M == 0 and tuple(g) == tuple(a):
                    return
                assert z - support == eacc
                S = (2**M) * mm
                for k, emax in admissible:
                    if eacc > emax:
                        continue
                    if not (w - (k + 4) * eacc > 2**k):
                        continue
                    if not (Fraction(9 * 3**k, 1) < S <= Fraction(16 * 3**k, 1)):
                        continue
                    strip += 1
                    r = k + 3
                    fc = cyclic_factor_count(tuple(g), r)
                    item = (fc/u, fc, u, z, k, eacc, M, S, tuple(g), tuple(Ls))
                    if best is None or item[0] > best[0]:
                        best = item
                    if fc == u:
                        hit = item
                        return
                return

            aa = a[t]
            for Ln in range(L + aa + 1):
                gg = aa + L - Ln
                einc = max(gg - 1, 0)
                if eacc + einc > emax_global:
                    continue
                g[t] = gg
                Ls[t + 1] = Ln
                rec(
                    t + 1,
                    Ln,
                    eacc + einc,
                    max(M, Ln),
                    support + (1 if gg > 0 else 0),
                )
                if hit is not None:
                    return

        rec(0, 0, 0, 0, 0)
        if hit is not None:
            break
    if hit is not None:
        break

print("eligible_rows", rows)
print("low_excess_legal_profiles", profiles)
print("strict_strip_evaluations", strip)
print("hit", hit)
print("best_factor_ratio", best)
