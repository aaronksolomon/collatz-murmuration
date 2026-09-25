#!/usr/bin/env python3
"""Exact, preregistered FOX2/01 local sharpness audit. No full R1 search."""
from fractions import Fraction as F
import hashlib
import json
import platform
from pathlib import Path


def text(q):
    return str(q)


def v2(n):
    assert isinstance(n, int) and n > 0
    return (n & -n).bit_length() - 1


def odd_unit(q):
    return q.denominator == 1 and q.numerator > 0 and q.numerator % 2 == 1 and q.numerator % 3 != 0


def audit_c1():
    tested = feasible = 0
    for X in range(1, 256, 2):
        for Y in range(1, 256, 2):
            if Y % 3 == 0:
                continue
            for c in (2, 4):
                for d in (2, 4):
                    tested += 1
                    sigma = F(2*c*d*Y-9*X-3, c)
                    if 1 <= sigma <= 2:
                        feasible += 1
                        assert sigma in (1, 2)
                        w = F(3*X+1, c)
                        state = w if sigma == 1 else w/2
                        assert odd_unit(state)
    adverse = F(2*4*2*27-9*47-3, 4)
    assert adverse == F(3, 2)
    return dict(tested=tested, feasible=feasible, discrepancies=0,
                omitted_unit_control=dict(X=47, Y=27, c=4, d=2, sigma=text(adverse)))


A = [1, 1, 0, 1, 0, 1, 1]
FIXED = {0: 0, 1: 1, 2: 1, 5: 0, 6: 0, 7: 1}


def window(root, s):
    sigmas = [F(2), F(1), F(1), s, s, F(2), F(2)]
    w = [F(2*root)]
    for a, sigma in zip(A, sigmas):
        w.append((3*w[-1]+sigma)/(2**(1+a)))
    x = {i: w[i]/(2**(1-h)) for i, h in FIXED.items()}
    assert all(odd_unit(val) for val in x.values())
    for i, j, exponent in [(0, 1, 1), (1, 2, 2), (5, 6, 2), (6, 7, 1)]:
        xi, xj = int(x[i]), int(x[j])
        assert 3*xi+1 == 2**exponent*xj
        assert v2(3*xi+1) == exponent
    assert (4*int(x[6])) % 9 in (4, 7)
    assert 1+1+A[1]-v2(3*int(x[1])+1) == 1
    assert w[3].denominator == 1 and w[5].denominator == 1
    assert w[4].denominator == 7
    return dict(root=root, sigma=text(s), normalized_states=list(map(text, w)),
                actual_fixed_states={str(i): text(xi) for i, xi in x.items()},
                hidden_state_fraction=text(w[4] % 1),
                transfer_constant=int(1024*x[6]-729*x[0]))


def audit_windows():
    records = []
    for base, s in [(1643, F(10, 7)), (4795, F(11, 7))]:
        for k in range(32):
            rec = window(base + 3*2**12*k, s)
            if k == 0:
                records.append(rec)
    # One common count-exact two-profile distribution, not two unrelated marginals.
    patterns = [([0, 0], [1, 1]), ([1, 1], [0, 0])]
    weights = [F(3, 7), F(4, 7)]
    assert sum(weights) == 1
    for pattern in patterns:
        assert sum(sum(block) for block in pattern) == 2
    for j, s in enumerate([F(10, 7), F(11, 7)]):
        for t in range(2):
            assert sum(weight*(2-pattern[j][t]) for pattern, weight in zip(patterns, weights)) == s
    wa, wb = [[F(q) for q in rec['normalized_states']] for rec in records]
    eta1 = 2*wb[5]-3*wa[3]-3
    eta2 = 2*wa[5]-3*wb[3]-3
    assert eta1.denominator == eta2.denominator == 1
    assert (-4*eta1-3*eta2)/7 == wa[4]
    assert (-3*eta1-4*eta2)/7 == wb[4]
    assert (4*eta1+3*eta2) % 7 != 0
    return dict(translated_windows=64, base_windows=records, weights=list(map(text, weights)),
                exact_high_count_per_profile=2, determinant=7,
                hidden_integer_gate_residue=text((4*eta1+3*eta2) % 7), discrepancies=0)


def periodic_green(y, a):
    # v_{t+1}=(3 v_t+y_t)/c_t. Compute the affine return, then its fixed point.
    alpha, beta = F(1), F(0)
    for yt, at in zip(y, a):
        c = 2**(1+at)
        alpha, beta = 3*alpha/c, (3*beta+yt)/c
    root = beta/(1-alpha)
    values = [root]
    for yt, at in zip(y, a):
        values.append((3*values[-1]+yt)/(2**(1+at)))
    assert values[-1] == root
    return values[:-1]


def audit_profiles():
    n, u = 65, 41
    a = [((t+1)*n)//u-(t*n)//u-1 for t in range(u)]
    occurrences = [r for r in range(u) if [a[(r+i) % u] for i in range(7)] == A]
    assert 5 in occurrences and 17 in occurrences
    fixed = {6, 7, 12, 18, 19, 24}
    profiles = [[int(t in fixed | extra) for t in range(u)] for extra in ({20, 21}, {8, 9})]
    stats = []
    for L in profiles:
        assert L[0] == L[-1] == 0
        assert all(L[(t+1) % u] <= L[t]+a[t] for t in range(u))
        rises = [t for t in range(u) if L[(t+1) % u] == L[t]+1]
        assert rises == [5, 11, 17, 23]
        assert sum(L) == 8
        gap_last = a[-1]+L[-1]-L[0]
        assert gap_last == 1
        stats.append(dict(histogram=[u-sum(L), sum(L)], rises=rises, terminal_gap=gap_last))
    weights = [F(3, 7), F(4, 7)]
    y = [sum(weight*F(1, 2**L[t]) for weight, L in zip(weights, profiles)) for t in range(u)]
    assert y[8] == y[9] == F(5, 7)
    assert y[20] == y[21] == F(11, 14)
    v = periodic_green(y, a)
    discrepancy = {str(r): text(v[r]-base) for r, base in [(5, 1643), (17, 4795)]}
    return dict(row=[n, u], mechanical_occurrences=occurrences, profiles=profiles,
                profile_statistics=stats, actual_periodic_root=text(v[0]),
                actual_periodic_root_is_integer=(v[0].denominator == 1),
                prescribed_open_port_differences=discrepancy,
                same_periodic_green_ports=(v[5] == 1643 and v[17] == 4795),
                full_R1_survivor=False,
                omitted='No cyclic gluing or remaining full R1 root/tuple gates claimed.')


def main():
    result = dict(environment=platform.python_version(),
                  source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  c1=audit_c1(), windows=audit_windows(), profiles=audit_profiles())
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
