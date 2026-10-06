#!/usr/bin/env python3
"""Exact, bounded QB1 audit. No imported research implementation or dependencies."""
from __future__ import annotations

from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from math import gcd
from pathlib import Path
import json
import platform
import time

ROWS = ((5, 3), (7, 4), (65, 41), (485, 306))
MAX_DISTANCE = 27
MAX_ENTRANCE = 1023


def v2(n: int) -> int:
    assert n > 0
    return (n & -n).bit_length() - 1


def ceildiv(a: int, b: int) -> int:
    return -((-a) // b)


def unit(n: int) -> bool:
    return n > 0 and n % 2 == 1 and n % 3 != 0


def coefficients(n: int, u: int, p: int, d: int):
    q = p + d
    m = [((p + i) * n) // u for i in range(d + 1)]
    a = [m[i + 1] - m[i] - 1 for i in range(d)]
    P = 2 * 3**d
    Q = 2 ** (m[-1] - m[0] + 1)
    C = {}
    for k in range(1, d):
        C[k] = sum(2 ** (m[i] - m[0]) * 3 ** (d - 1 - i)
                   * (1 if 1 <= i <= k else 2) for i in range(d))
    return P, Q, C, a


def endpoints(r: int, P: int, Q: int, C: dict[int, int], a: list[int]):
    """Literal common-PRE filtered intervals. No uniqueness assumption is used."""
    d = len(a)
    f = 3 + a[1] - v2(9 * r + 5)
    ks = [k for k in C if int(k >= 2) == f] if f in (0, 1) else []
    if not ks:
        return []
    lower = ceildiv(P * r + min(C[k] for k in ks), Q)
    upper = (P * r + max(C[k] for k in ks)) // Q
    lower += (3 - lower) % 4
    found = []
    for s in range(max(3, lower), upper + 1, 4):
        if not unit(s):
            continue
        allowed = [k for k in ks
                   if ((2 ** (1 + a[-1] + int(k == d - 1)) * s) % 9) in (4, 7)]
        if not allowed:
            continue
        target = Q * s - P * r
        if min(C[k] for k in allowed) <= target <= max(C[k] for k in allowed):
            found.append((s, tuple(allowed)))
    return found


def literal_endpoint(n: int, u: int, p: int, d: int, k: int, r: int, b: int) -> F:
    v = F(r, 2**b)
    for i in range(d):
        h = b + int(1 <= i <= k)
        a = ((p + i + 1) * n) // u - ((p + i) * n) // u - 1
        v = (3 * v + F(1, 2**h)) / (2 ** (1 + a))
    return v * 2**b


def high_fixture(P: int, Q: int, C: dict[int, int], a: list[int]):
    """One bounded congruence fixture, then actual integer trajectory validation."""
    d = len(a)
    modulus = 2 * Q
    rhs = (3 * Q - C[d - 1]) // 2
    assert (3 * Q - C[d - 1]) % 2 == 0
    residue = (rhs * pow(3**d, -1, modulus)) % modulus
    candidates = [residue + t * modulus for t in range(4)]
    r = next(z for z in candidates if unit(z) and z % 4 == 3)
    s_num = P * r + C[d - 1]
    assert s_num % Q == 0
    s = s_num // Q
    assert unit(s) and s % 4 == 3
    X = r
    for i in range(d):
        h = int(1 <= i <= d - 1)
        hn = int(1 <= i + 1 <= d - 1)
        e = 1 + a[i] + h - hn
        assert e >= 1 and v2(3 * X + 1) == e
        X = (3 * X + 1) // (2**e)
        assert unit(X)
    assert X == s
    assert 3 + a[1] - v2(9 * r + 5) == 1
    if a[-1] == 0:
        assert a[-2] == 1 and s % 36 == 19
    else:
        assert s % 36 == (11 if a[-2] == 0 else 23)
    got = endpoints(r, P, Q, C, a)
    assert got == [(s, (d - 1,))], (r, d, a, got, s)
    return r, s


def main() -> None:
    start = time.perf_counter()
    count = Counter()
    digest = sha256()
    examples = {'high': [], 'low': [], 'mixed_low': []}
    max_bits = 0
    max_width = F(0)
    for n, u in ROWS:
        assert u < n < 2 * u and gcd(n, u) == 1 and 2**n - 3**u > 1
        count['rows'] += 1
        for p in range(u):
            ap = ((p + 1) * n) // u - (p * n) // u - 1
            if ap != 1:
                continue
            for d in range(2, min(MAX_DISTANCE, u - 1) + 1):
                q = p + d
                aq = ((q + 1) * n) // u - (q * n) // u - 1
                if aq != 1:
                    continue
                P, Q, C, a = coefficients(n, u, p, d)
                count['mechanical_contexts'] += 1
                assert all(a[i] + a[i + 1] >= 1 for i in range(d - 1))
                assert all(C[k] > C[k + 1] for k in range(1, d - 1))
                if d >= 4:
                    w = F(C[2] - C[d - 1], Q)
                    assert w < F(d - 3, 3) and w < 8
                    max_width = max(max_width, w)
                    count['strict_width_checks'] += 1
                for r in range(3, MAX_ENTRANCE + 1, 4):
                    if r % 3 == 0:
                        continue
                    got = endpoints(r, P, Q, C, a)
                    count['small_entrance_context_pairs'] += 1
                    assert len(got) <= 1, (n, u, p, d, r, got)
                    if got:
                        s, ks = got[0]
                        count['nonempty_small_transitions'] += 1
                        f = 3 + a[1] - v2(9 * r + 5)
                        if ks[-1] < d - 1:
                            assert s % 36 in ((11, 35) if a[-1] == 0 else (19, 31))
                            count['nonempty_low_transitions'] += 1
                            if len(examples['low']) < 3:
                                examples['low'].append([n, u, p, d, r, s, list(ks)])
                            target = Q * s - P * r
                            if len(ks) > 1 and target not in [C[k] for k in ks]:
                                count['strictly_mixed_low_transitions'] += 1
                                if len(examples['mixed_low']) < 3:
                                    examples['mixed_low'].append([n, u, p, d, r, s, list(ks)])
                        digest.update(json.dumps([n, u, p, d, r, s, list(ks)], separators=(',', ':')).encode())
                if d >= 3:
                    r, s = high_fixture(P, Q, C, a)
                    count['nonempty_high_fixtures'] += 1
                    max_bits = max(max_bits, r.bit_length(), s.bit_length())
                    if len(examples['high']) < 3 or (d == 27 and len(examples['high']) < 6):
                        examples['high'].append([n, u, p, d, r, s, s % 36])
                    digest.update(json.dumps(['high', n, u, p, d, r, s], separators=(',', ':')).encode())
                if p < 12 and d <= 10:
                    for r in range(3, 64, 4):
                        if r % 3 == 0:
                            continue
                        for k in C:
                            reference = F(P * r + C[k], Q)
                            for b in (0, 3, 20):
                                literal = literal_endpoint(n, u, p, d, k, r, b)
                                assert literal == reference, (n, u, p, d, k, r, b)
                                count['literal_fraction_base_comparisons'] += 1
    for a in (0, 1):
        residues = [s for s in range(3, 36, 4)
                    if s % 3 and (2 ** (1 + a) * s) % 9 in (4, 7)]
        assert residues == ([11, 35] if a == 0 else [19, 31])
        gaps = [residues[1] - residues[0], residues[0] + 36 - residues[1]]
        assert min(gaps) == 12
        for high in ([19] if a == 0 else [11, 23]):
            difference = min((s - high) % 36 for s in residues)
            assert difference == (16 if a == 0 else 8)
            count['residue_separation_checks'] += 1
    out = {
        'status': 'PASS',
        'python': platform.python_version(),
        'limits': {'rows': ROWS, 'max_distance': MAX_DISTANCE, 'max_small_entrance': MAX_ENTRANCE},
        'counters': dict(sorted(count.items())),
        'maximum_width_exact': str(max_width),
        'maximum_fixture_state_bit_length': max_bits,
        'examples': examples,
        'transition_digest_sha256': digest.hexdigest(),
        'checker_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
        'elapsed_seconds': round(time.perf_counter() - start, 6),
        'scope': 'Finite exact local tests of QB1; not independent review, periodic admission, or row exclusion.'
    }
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
