#!/usr/bin/env python3
"""ASH6/01 exact preregistered mixed-attained-stop capacity audit.

Fixed domain: ell=31..40, J=72..75, r=1..47, h=0..9.
No root enumeration, random data, floating-point decisions, or external packages.
"""
from functools import lru_cache
from fractions import Fraction as F
from math import comb
from decimal import Decimal, localcontext
import json

U = 137528045312
Z = 80448749305
C0 = F(23343 * 1036078, 5440000 * (2**20) * (2**40 + 1))
DYADIC = 2**32


def ceil_fraction(v):
    return -(-v.numerator // v.denominator)


def round_up_dyadic(v):
    return F(ceil_fraction(v * DYADIC), DYADIC)


def rational_decimal(v, places=9):
    with localcontext() as ctx:
        ctx.prec = 40
        q = Decimal(v.numerator) / Decimal(v.denominator)
        return format(q, f'.{places}f')


@lru_cache(maxsize=None)
def N(L, q):
    if q < 0:
        return 0
    lo = max(1, (L - q + 1) // 2)
    hi = (L + 1) // 2
    total = 0
    for j in range(lo, hi + 1):
        t = min(q, L - 2 * j + 1)
        total += comb(t + j - 1, j - 1)
    return total


def majorant(v):
    if v <= F(1, 2):
        return 1 - F(4, 7) * v
    return F(13, 14) - F(3, 7) * v


@lru_cache(maxsize=None)
def G_out(K):
    return sum((round_up_dyadic(F(K, K + j)) for j in range(K)), F(0))


@lru_cache(maxsize=None)
def H_out(K, v):
    gamma = (1 + F(2, 3) * v) / (1 + F(1, 2**40))
    assert 1 < gamma < 2
    k_hi = ceil_fraction(K * (2 - gamma))
    assert 1 <= k_hi <= K
    geometric = sum(
        (round_up_dyadic(1 / (gamma + F(j, K))) for j in range(k_hi)),
        F(0)
    )
    return min(K * majorant(v), geometric), k_hi


def one_row(ell, J):
    B_adaptive = F(0)
    B_positional = F(0) if ell >= 34 else None
    B_old = F(0) if ell >= 34 else None
    K_max = 1
    exceptions = []
    for r in range(1, 48):
        R = r + ell
        k, t = divmod(R * Z, U)
        assert 0 < t < U
        tau = U - t
        v = F(tau, U)
        b = majorant(v)
        qc = (3 * r + 29 - 2 * ell) // 5
        for h in range(10):
            H = min(h + J, r + 2 * ell)
            L = H - r
            K = 2**(h + J - H)
            assert r < H <= r + 2 * ell
            q_minus = min(qc, h + k - ell)
            q_plus = min(qc, h + k + 1 - ell)
            a = N(L, q_minus)
            c = N(L, q_plus) - a
            assert a >= 0 and c >= 0
            if ell >= 34:
                H72 = h + 72 if ell == 34 else h + J
                L72 = H72 - r
                k72 = 2**(J - 72) if ell == 34 else 1
                old_a = N(L72, q_minus)
                old_c = N(L72, q_plus) - old_a
                assert old_c >= 0
                B_old += k72 * (old_a + b * old_c) / 2**h
            # Only genuinely viable source-code strata need the uniform-stop
            # assertion. Empty strata can have r+2ell < h+J but contribute 0.
            if a + c == 0:
                continue
            K_max = max(K, K_max)
            if ell >= 35:
                assert H == h + J and K == 1
            if ell == 34 and J == 72:
                assert H == h + 72 and K == 1
            if K > 1:
                exceptions.append([r, h, H, K, a, c])
            old_stratum = K * (a + b * c)
            B_adaptive += old_stratum / 2**h
            if ell >= 34:
                g = G_out(K)
                hi, k_hi = H_out(K, v)
                pos_stratum = g * a + hi * c
                assert pos_stratum <= old_stratum  # outward round cannot break sound comparison
                B_positional += pos_stratum / 2**h
    if ell == 34 and J == 72:
        assert B_old == B_adaptive
    if ell >= 35:
        assert B_old == B_adaptive
    weak_lower = C0 * 2**(J - 1)
    result = {
        'ell': ell,
        'J': J,
        'strata': 470,
        'max_K': K_max,
        'nonuniform_stop_strata': len(exceptions),
        'first_nonuniform_examples': exceptions[:8],
        'B_adaptive': str(B_adaptive),
        'B_adaptive_decimal': rational_decimal(B_adaptive, 6),
        'full_band_excluded_by_adaptive': 1 + B_adaptive < weak_lower,
        'cutoff_adaptive_over_2pow71': rational_decimal((1 + B_adaptive) / (C0 * 2**71)),
    }
    if ell >= 34:
        result.update({
            'B_positional_outer': str(B_positional),
            'B_positional_decimal': rational_decimal(B_positional, 6),
            'B_FR05_best_valid': str(B_old),
            'B_FR05_best_valid_decimal': rational_decimal(B_old, 6),
            'strict_gain_adaptive': B_adaptive < B_old,
            'strict_gain_positional': B_positional < B_old,
            'full_band_excluded_by_positional': 1 + B_positional < weak_lower,
            'cutoff_positional_over_2pow71': rational_decimal((1 + B_positional) / (C0 * 2**71)),
        })
    return result


def main():
    rows = [one_row(ell, J) for ell in range(31, 41) for J in range(72, 76)]
    evidence = {
        'status': 'candidate author arithmetic, independent review required',
        'source': 'ASH6/01 A.4/B.6',
        'settings': {
            'ell_range': [31, 40], 'J_bands': [72, 73, 74, 75],
            'run_range': [1, 47], 'height_range': [0, 9],
            'outward_rounding_denominator': DYADIC,
            'c0': str(C0),
        },
        'rows': rows,
    }
    with open('mixed_capacity_output.json', 'w', encoding='utf-8') as f:
        json.dump(evidence, f, indent=2)
        f.write('\n')
    for r in rows:
        print(
            f"{r['ell']:2d} J{r['J']} Kmax={r['max_K']:<4} "
            f"adaptive={r['B_adaptive_decimal']:>17} "
            + (f"position={r['B_positional_decimal']:>17} "
               f"FR05={r['B_FR05_best_valid_decimal']:>17} "
               if r['ell'] >= 34 else '')
            + f"cutoff/2^71={r.get('cutoff_positional_over_2pow71',r['cutoff_adaptive_over_2pow71'])} "
            f"fullband={r.get('full_band_excluded_by_positional',r['full_band_excluded_by_adaptive'])}"
        )
    print('Wrote mixed_capacity_output.json; all comparisons exact.')


if __name__ == '__main__':
    main()
