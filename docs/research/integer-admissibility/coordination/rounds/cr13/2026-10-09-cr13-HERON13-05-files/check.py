#!/usr/bin/env python3
"""Preregistered HERON13/05 finite same-root connector calibration."""
from fractions import Fraction
from math import ceil, gcd, log
from random import Random

ROWS = ((5, 8), (41, 65), (306, 485))
TRIALS = 600


def word_rho(exps):
    length = len(exps)
    E = 0
    total = 0
    for t, e in enumerate(exps):
        total += (1 << E) * pow(3, length - 1 - t)
        E += e
    return total


def canonical(b, z):
    u = len(b)
    pref = 0
    best_t = 0
    best_score = 0
    for t, bit in enumerate(b):
        score = u * pref - t * z
        if score > best_score:
            best_score, best_t = score, t
        pref += bit
    rotated = b[best_t:] + b[:best_t]
    H = [0]
    pref = 0
    for t, bit in enumerate(rotated):
        pref += bit
        H.append(((t + 1) * z) // u - pref)
    assert min(H) >= 0 and H[-1] == 0
    return rotated, H


def factors(b, s):
    u = len(b)
    return len({tuple(b[(t + j) % u] for j in range(s)) for t in range(u)})


def ceil_frac(x):
    return -(-x.numerator // x.denominator)


def crt_root(exps, d, star, J_offset=1):
    a = sum(exps[:d])
    f = sum(exps[-(d + 1):])
    m1 = 1 << (a + 1)
    m2 = pow(3, d + 1)
    p_rho = word_rho(exps[:d])
    v_rho = word_rho(exps[-(d + 1):])
    r1 = ((1 << a) - p_rho) * pow(pow(3, d, m1), -1, m1) % m1
    r2 = v_rho * pow(1 << f, -1, m2) % m2
    J = m1 * m2
    root_residue = r1 + m1 * (((r2 - r1) * pow(m1, -1, m2)) % m2)
    threshold = ceil_frac(star + J_offset * J)
    shift = -(-(threshold - root_residue) // J)
    x = root_residue + shift * J
    assert x >= threshold and x - J < threshold
    assert x % m1 == r1 and x % m2 == r2
    return x, J, (r1, r2)


def check_row(u, n):
    z = n - u
    D = (1 << n) - pow(3, u)
    assert D > 0 and gcd(u, n) == 1 and z > 0
    s = ceil(1.75 * log(u))
    rng = Random(20261009 + u)
    mechanical = [((t + 1) * z) // u - (t * z) // u for t in range(u)]
    best_b, best_H = canonical(mechanical, z)
    best_score = factors(best_b, s)
    for _ in range(TRIALS):
        arr = [1] * z + [0] * (u - z)
        rng.shuffle(arr)
        b, H = canonical(arr, z)
        score = factors(b, s)
        if score > best_score:
            best_score, best_b, best_H = score, b, H
            if best_score == u:
                break
    e = [1 + bit for bit in best_b]
    rho = word_rho(e)
    m = [t * n // u for t in range(u + 1)]
    rho_mech = sum((1 << m[t]) * pow(3, u - 1 - t) for t in range(u))
    star, M = Fraction(rho, D), Fraction(rho_mech, D)
    assert 0 < star <= M
    c_q = sum(best_H[t] != best_H[t + 1] for t in range(u))
    N = sum(h > 0 for h in best_H[1:-1])
    S = rho_mech - rho
    assert c_q <= 2 * N and 12 * S > N * pow(3, u) if N else S == 0
    assert u <= s + 1 + s * c_q
    d = max(1, int(0.4 * log(u)))
    x, J, residues = crt_root(e, d, star)
    prefix = {0: x}
    yy = Fraction(x)
    first_forward_failure = None
    for j in range(1, d + 1):
        numer = 3 * yy + 1
        yy = numer / (1 << e[j - 1])
        if yy.denominator != 1 or yy.numerator % 2 != 1:
            first_forward_failure = j
            break
        prefix[j] = yy.numerator
    backward = {}
    yy = Fraction(x)
    first_backward_failure = None
    for j in range(1, d + 2):
        yy = ((1 << e[-j]) * yy - 1) / 3
        if yy.denominator != 1 or yy.numerator % 2 != 1:
            first_backward_failure = j
            break
        backward[-j] = yy.numerator
    states = [backward.get(-j) for j in range(d, 0, -1)] + [x] + [prefix.get(j) for j in range(1, d + 1)]
    states_ok = all(y is not None and y > 0 and y % 2 == 1 and y % 3 != 0 for y in states)
    distinct = states_ok and len(set(states)) == len(states)
    min_observed = states_ok and all(y > x for y in states if y != x)
    forward_caps = True
    forward_min = True
    formal = Fraction(x)
    first_cap_failure = None
    for t in range(u + 1):
        cap = (1 << (best_H[t] + 1)) * M
        if not (0 < formal < cap):
            forward_caps = False
            if first_cap_failure is None:
                first_cap_failure = t
        if t not in (0, u) and formal <= x:
            forward_min = False
        if t < u:
            formal = (3 * formal + 1) / (1 << e[t])
    backward_caps = all(Fraction(y) < (1 << (best_H[u + idx] + 1)) * M for idx, y in backward.items() if u + idx >= 0)
    defect = rho - D * x
    assert (1 << n) * (formal - x) == defect
    assert defect < 0
    result = {
        'row': (u, n, z), 's': s, 'factor_score': best_score,
        'factor_gate': best_score == u, 'Hmax': max(best_H), 'Cq': c_q,
        'positive_height_positions': N, 'd': d, 'J': J,
        'root': x, 'Xstar_approx': round(float(star), 6),
        'M_approx': round(float(M), 6), 'headroom_approx': round(float(M - star), 6),
        'x_below_M': Fraction(x) < M,
        'x_near_star_approx': round(float(Fraction(x) - star), 6),
        'forward_valuation_failure': first_forward_failure,
        'backward_integrality_failure': first_backward_failure,
        'observed_states_ok': states_ok, 'observed_distinct': distinct,
        'observed_strict_minimum': min_observed, 'formal_strict_minimum': forward_min,
        'all_formal_caps': forward_caps, 'first_cap_failure': first_cap_failure,
        'backward_caps': backward_caps, 'exact_nonzero_defect': defect != 0,
        'defect': str(defect), 'physical_return_error': round(float(Fraction(x) - formal), 9),
        'K_basin_missing': x <= (1 << 71),
        'prefix_suffix_root_residues': residues,
        'binary_S4_omitted': True
    }
    return result


if __name__ == '__main__':
    for uu, nn in ROWS:
        print(check_row(uu, nn))
