from fractions import Fraction
from math import gcd, comb
import json

UMAX = 128
HMAX = 3

def ceil_frac(q):
    return -(-q.numerator // q.denominator)

def row_data(u, z):
    n = u + z
    D = (1 << n) - 3**u
    if D <= 1 or gcd(u, z) != 1:
        return None
    p3 = 3**(u - 1)
    rho = 0
    for t in range(u):
        mt = t + (t*z)//u
        rho += (1 << mt) * p3
        p3 //= 3
    return n, D, Fraction(rho, D), Fraction(1 << n, 3**u)

def word_budget(u, z, k, h):
    n = u + z
    lo = max(k, (k*n)//u - h)
    hi = (k*n + u - 1)//u + h
    return sum(comb(E - 1, k - 1) for E in range(lo, hi + 1))

def datum(u, z, k, h, contracted):
    n, D, m, lam = row_data(u, z)
    W = word_budget(u, z, k, h)
    c = ceil_frac(Fraction(1 << h, 3**k) * m)
    P = 1 << (h + 2)
    cap = c - c//P if contracted else c
    G = W * cap
    d_h = Fraction((1 << (h + 1)) - 1, 1 << (h + 1)) / (12*(lam - 1))
    return W, c, cap, G, d_h*(u - G), m

eligible = nontrivial = 0
old_excluded, new_excluded = set(), set()
contracted_pairs = active_contracted = 0
cross = []
best_improved_rows = 0

for u in range(2, UMAX + 1):
    for z in range(1, u):
        rd = row_data(u, z)
        if rd is None:
            continue
        eligible += 1
        _, _, m, _ = rd
        if m < 7:
            continue
        nontrivial += 1
        best_old = best_new = None
        for h in range(HMAX + 1):
            for k in range(1, u):
                old = datum(u, z, k, h, False)
                new = datum(u, z, k, h, True)
                if old[4] >= m - 7:
                    old_excluded.add((u, z))
                if new[4] >= m - 7:
                    new_excluded.add((u, z))
                if new[2] < old[2]:
                    contracted_pairs += 1
                    if new[3] < u:
                        active_contracted += 1
                    if old[3] >= u and new[3] < u:
                        cross.append((u, z, h, k, old[0], old[1], new[2], old[3], new[3]))
                if old[3] < u and (best_old is None or old[4] > best_old):
                    best_old = old[4]
                if new[3] < u and (best_new is None or new[4] > best_new):
                    best_new = new[4]
        if best_new is not None and (best_old is None or best_new > best_old):
            best_improved_rows += 1

print(json.dumps({
    "domain": {
        "u": [2, UMAX],
        "H": [0, HMAX],
        "k": "1..u-1",
        "rows": "gcd(u,z)=1, 0<z<u, 2^(u+z)-3^u>1",
        "arithmetic": "exact Python integers and Fraction"
    },
    "eligible_rows": eligible,
    "nontrivial_rows_m_mech_ge_7": nontrivial,
    "strictly_contracted_parameter_pairs": contracted_pairs,
    "contracted_pairs_with_new_G_lt_u": active_contracted,
    "cross_activation_count": len(cross),
    "cross_activations": cross,
    "rows_with_strictly_larger_optimized_C17_demand": best_improved_rows,
    "old_C18_excluded_rows": sorted(old_excluded),
    "new_O2_C18_excluded_rows": sorted(new_excluded),
    "new_only_C18_rows": sorted(new_excluded - old_excluded),
    "scope": "same-chain O2/O3 calibration only; not a full-prior census"
}, indent=2))
