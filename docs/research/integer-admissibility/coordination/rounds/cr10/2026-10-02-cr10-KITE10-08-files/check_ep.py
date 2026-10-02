#!/usr/bin/env python3
"""Bounded EP/R0 algebra check; domain and limits are fixed in run.md."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import platform
import time
from collections import Counter
from pathlib import Path


class BudgetError(RuntimeError):
    """The declared run budget was reached."""


def ceil_log2_ratio(num: int, den: int) -> int:
    assert num > 0 and den > 0
    r = max(0, num.bit_length() - den.bit_length())
    while (1 << r) * den < num:
        r += 1
    while r > 0 and (1 << (r - 1)) * den >= num:
        r -= 1
    return r


def profiles(a: list[int]):
    u = len(a)
    prefix = [0]

    def rec():
        t = len(prefix)
        if t == u:
            yield tuple(prefix + [0])
            return
        for height in range(prefix[-1] + a[t - 1] + 1):
            prefix.append(height)
            yield from rec()
            prefix.pop()

    yield from rec()


def run() -> dict:
    start = time.monotonic()
    counts: Counter = Counter()
    current = {}
    report = {
        'domain': {'u_min': 2, 'u_max': 7, 'coprime': True, 'D_min': 2},
        'limits': {'counted_visits': 95000, 'wall_seconds': 40},
        'source_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'python': platform.python_version(),
        'scope': 'Exact denominator-cleared controls; not asymptotic or independent review.',
        'low_endpoints_high_interior_witness': None,
    }
    visited = 0

    def tick(kind: str) -> None:
        nonlocal visited
        visited += 1
        counts[kind] += 1
        if visited > 95000 or time.monotonic() - start > 40:
            raise BudgetError('registered budget reached')

    def check(condition: bool, label: str) -> None:
        if not condition:
            raise AssertionError(label)

    try:
        for u in range(2, 8):
            for z in range(1, u):
                n = u + z
                D = 2 ** n - 3 ** u
                if math.gcd(u, z) != 1 or D <= 1:
                    continue
                tick('rows')
                U = [(t * z) // u for t in range(u + 1)]
                a = [U[t + 1] - U[t] for t in range(u)]
                m = [t + U[t] for t in range(u)]
                rho0 = sum(2 ** m[t] * 3 ** (u - 1 - t) for t in range(u))

                def rho(L) -> int:
                    return sum(2 ** (m[t] - L[t]) * 3 ** (u - 1 - t)
                               for t in range(u))

                for L in profiles(a):
                    tick('profiles')
                    current = {'n': n, 'u': u, 'L': list(L)}
                    H = max(L)
                    num = rho(L)
                    q = D // math.gcd(D, num)
                    counts['actual_zeros'] += int(q == 1)
                    g = [a[t] + L[t] - L[t + 1] for t in range(u)]
                    y = [q * num // D]
                    for t in range(u):
                        numerator = 3 * y[-1] + q
                        divisor = 2 ** (1 + g[t])
                        check(numerator % divisor == 0, 'scaled affine integrality')
                        y.append(numerator // divisor)
                    check(y[-1] == y[0], 'scaled closure')
                    y.pop()
                    check(len(set(y)) == u and min(y) > 0, 'distinct positive states')
                    for t in range(u):
                        check(y[t] * D < 2 * q * rho0 * 2 ** L[t], 'exact state ceiling')
                    R = ceil_log2_ratio(2 * q * rho0, D)

                    for h in range(H + 2):
                        sep = ((R + h) * u + n - 1) // n
                        for k in sorted(set(range(1, u + 2)) | {sep}):
                            tick('observations')
                            current.update(h=h, k=k, q=q)
                            P = math.comb((n * k + u - 1) // u + h, k)
                            T = {t for t in range(u) if L[t] > h}
                            shifted = {t for t in range(u) if (t + k) % u in T}
                            Q = [t for t in range(u)
                                 if L[t] <= h and L[(t + k) % u] <= h]
                            check(len(Q) == u - len(T | shifted), 'endpoint cover identity')
                            check(len(T | shifted) == 2 * len(T) - len(T & shifted),
                                  'endpoint intersection identity')
                            groups = {}
                            for t in Q:
                                tick('selected_starts')
                                word = tuple(g[(t + i) % u] for i in range(k))
                                check(sum(word) <= (k * z + u - 1) // u + h,
                                      'endpoint composition bound')
                                groups.setdefault(word, []).append(t)
                                if any(L[(t + i) % u] > h for i in range(1, k)):
                                    counts['low_endpoints_high_interior'] += 1
                                    if report['low_endpoints_high_interior_witness'] is None:
                                        report['low_endpoints_high_interior_witness'] = {
                                            'n': n, 'u': u, 'L': list(L),
                                            'h': h, 'k': k, 'start': t, 'gaps': list(word),
                                        }
                            check(len(groups) <= P, 'weak-composition capacity')
                            for word, starts in groups.items():
                                d = k + sum(word)
                                for t, s in itertools.combinations(starts, 2):
                                    tick('collision_pairs')
                                    b = max(L[t], L[s])
                                    check(d >= (n * k) // u + b - h,
                                          'coupled-height physical length')
                                    check((y[t] - y[s]) % (2 ** d) == 0,
                                          'binary start divisibility')
                                    check((y[(t + k) % u] - y[(s + k) % u]) % (3 ** k) == 0,
                                          'ternary terminal divisibility')
                            if (n * k) // u >= R + h:
                                counts['separated_observations'] += 1
                                check(len(groups) == len(Q), 'separated endpoint injectivity')
                                check(len(Q) <= P and 2 * len(T) >= u - P,
                                      'separated high-column quota')

                    cells = {(t, ell) for t in range(1, u)
                             for ell in range(1, L[t] + 1)}

                    def coord(cell):
                        t, ell = cell
                        return U[t] - ell + 1, u - t

                    def weight(cell):
                        t, ell = cell
                        return 2 ** (m[t] - ell - 2) * 3 ** (u - t - 1)

                    for ell in range(1, H + 1):
                        selected = {}
                        for t in range(1, u):
                            if L[t] >= ell:
                                selected.setdefault(U[t], (t, ell))
                        A = tuple(selected.values())
                        if not A:
                            continue
                        for x, ycell in itertools.combinations(A, 2):
                            ax, bx = coord(x)
                            ay, by = coord(ycell)
                            check(not ((ax <= ay and bx <= by) or
                                       (ay <= ax and by <= bx)), 'layer antichain')
                        upper = {c for c in cells if any(
                            coord(c)[0] <= coord(v)[0] and coord(c)[1] <= coord(v)[1]
                            for v in A)}
                        base = upper - set(A)
                        base_mass = sum(map(weight, base))
                        gamma = math.gcd(*(weight(v) for v in A))
                        for mask in range(1 << len(A)):
                            tick('boolean_vertices')
                            current.update(layer=ell, mask=mask)
                            F = base | {v for i, v in enumerate(A) if mask & (1 << i)}
                            K = tuple(L[t] - sum(c[0] == t for c in F)
                                      for t in range(u)) + (0,)
                            check(all(K[t + 1] <= K[t] + a[t] for t in range(u)),
                                  'complementary profile legality')
                            Kcells = {(t, j) for t in range(1, u) for j in range(1, K[t] + 1)}
                            check(Kcells == cells - F, 'complement is an ideal')
                            mass = sum(map(weight, F))
                            check(rho(K) - num == 4 * mass, 'exact filter mass')
                            if ell >= 2:
                                check(F != cells, 'proper filter interval')
                            check((mass - base_mass) % gamma == 0, 'common-content increment')
                            if mass > 0 and mass % D == 0:
                                counts['neutral_vertices'] += 1
                                j = mass // D
                                check((j * D - base_mass) % gamma == 0,
                                      'neutral target content congruence')
        report['status'] = 'complete'
        report['failure'] = None
    except BudgetError as exc:
        report['status'] = 'incomplete_budget'
        report['failure'] = str(exc)
    except Exception as exc:
        report['status'] = 'failed'
        report['failure'] = type(exc).__name__ + ': ' + str(exc)
    report.update(counts=dict(sorted(counts.items())), counted_visits=visited,
                  elapsed_seconds=round(time.monotonic() - start, 6), last_case=current)
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = run()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    print(json.dumps(result, indent=2, sort_keys=True))
    raise SystemExit(0 if result['status'] == 'complete' else 1)
