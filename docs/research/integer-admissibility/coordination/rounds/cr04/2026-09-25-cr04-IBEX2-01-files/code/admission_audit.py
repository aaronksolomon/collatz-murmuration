#!/usr/bin/env python3
"""Bounded exact-arithmetic audit of IBEX2's homogeneous innovation theorem.

The reference layer supports are computed from enumerated legal ternary states.
No LP library, floating-point acceptance, or original-root search is used.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as F
from itertools import combinations, product
import hashlib
import json
import math
from pathlib import Path
import random
import sys
import time

PAIRS = ((1, 1), (1, 2), (2, 1), (1, 3), (3, 1), (2, 3), (3, 2))
LABELS = ((9, 20), (3, 2), (2, 4), (4, 2))
COUNTS: dict[str, int] = {}


def inc(key: str, amount: int = 1) -> None:
    COUNTS[key] = COUNTS.get(key, 0) + amount


def require(condition: bool, context: object) -> None:
    if not condition:
        raise AssertionError(context)


def subsets(levels: tuple[int, ...]):
    for mask in range(1, 1 << len(levels)):
        yield tuple(t for i, t in enumerate(levels) if mask & (1 << i))


def means(levels: tuple[int, ...]) -> tuple[F, ...]:
    values = {F(t) for t in levels}
    for a, b in combinations(levels, 2):
        for lam in (F(1, 3), F(1, 2), F(2, 3)):
            values.add(a + lam * (b - a))
    return tuple(sorted(values))


def directions(m: int):
    if m <= 4:
        return tuple(product((-1, 0, 1), repeat=m))
    rng = random.Random(42000 + m)
    result = {tuple([1] * m), tuple([-1] * m), tuple(range(m)),
              tuple((-1) ** i for i in range(m))}
    while len(result) < 24:
        result.add(tuple(rng.randrange(-4, 5) for _ in range(m)))
    return tuple(sorted(result))


def vertices(alpha: int, beta: int, m: int):
    layers: dict[int, list[tuple[int, ...]]] = {}
    for state in product((-1, 0, 1), repeat=m):
        inc('assignments_enumerated')
        p, q = state.count(-1), state.count(1)
        if alpha * p != beta * q:
            continue
        require(p % beta == 0 and q % alpha == 0, ('divisibility', state))
        t = p // beta
        layers.setdefault(t, []).append(state)
        inc('legal_profiles')
    return layers


def vector(m: int, alpha: int, beta: int, eta: int, xi: int, t: int):
    return (eta,) * (beta * t) + (0,) * (m - (alpha + beta) * t) + (-xi,) * (alpha * t)


def reference_support(levels: tuple[int, ...], layer_h: dict[int, int], tau: F) -> F:
    # Extreme laws for a one-dimensional mean constraint use at most two levels.
    candidates = [F(layer_h[t]) for t in levels if tau == t]
    for a, b in combinations(levels, 2):
        if a <= tau <= b:
            lam = (tau - a) / (b - a)
            candidates.append((1 - lam) * layer_h[a] + lam * layer_h[b])
    require(bool(candidates), ('empty conditional reference', levels, tau))
    return max(candidates)


def adjacent_support(levels, tau, weights, m, alpha, beta, eta, xi):
    a = max(t for t in levels if t <= tau)
    b = min(t for t in levels if t >= tau)
    va = vector(m, alpha, beta, eta, xi, a)
    lam = F(0) if a == b else (tau - a) / (b - a)
    vb = vector(m, alpha, beta, eta, xi, b)
    return sum(w * ((1 - lam) * x + lam * y)
               for w, x, y in zip(sorted(weights, reverse=True), va, vb))


def audit_images(checkpoint) -> None:
    for alpha, beta in PAIRS:
        for m in range(3, 9):
            layers = vertices(alpha, beta, m)
            all_levels = tuple(sorted(layers))
            layer_sets = tuple((s, means(s)) for s in subsets(all_levels))
            for eta, xi in LABELS:
                delta = beta * eta - alpha * xi
                for weights in directions(m):
                    inc('direction_systems')
                    layer_h = {
                        t: max(sum(w * (eta if v == -1 else -xi if v == 1 else 0)
                                   for w, v in zip(weights, state))
                               for state in states)
                        for t, states in layers.items()
                    }
                    # Verify the permutahedron support calculation against raw states.
                    for t, h in layer_h.items():
                        calc = sum(w * v for w, v in zip(sorted(weights, reverse=True),
                                   vector(m, alpha, beta, eta, xi, t)))
                        require(calc == h, ('layer', alpha, beta, m, eta, xi, weights, t))
                        inc('layer_support_checks')
                    for allowed, taus in layer_sets:
                        if delta == 0:
                            require(max(layer_h[t] for t in allowed) == layer_h[max(allowed)],
                                    ('zero delta', alpha, beta, m, eta, xi, allowed, weights))
                            inc('degenerate_image_checks')
                            continue
                        for tau in taus:
                            ref = reference_support(allowed, layer_h, tau)
                            claimed = adjacent_support(allowed, tau, weights, m, alpha, beta, eta, xi)
                            require(ref == claimed, ('conditional image', alpha, beta, m,
                                    eta, xi, allowed, str(tau), weights, str(ref), str(claimed)))
                            inc('conditional_image_checks')
        checkpoint({'stage': 'pair_complete', 'alpha': alpha, 'beta': beta, 'counters': dict(COUNTS)})


def audit_ht3_cut():
    legal = []
    for state in product((-1, 0, 1), repeat=6):
        if state.count(-1) != 2 * state.count(1):
            continue
        d = tuple(9 if v == -1 else -20 if v == 1 else 0 for v in state)
        legal.append(d)
        for subset in combinations(range(6), 3):
            lhs = F(sum(d[j] for j in subset), 9) + F(sum(d), 2)
            require(lhs <= 1, ('ht3 valid cut', state, subset, str(lhs)))
            inc('ht3_vertex_cut_checks')
    target = (9, 9, 9, -10, -10, -10)
    lhs = F(sum(target[:3]), 9) + F(sum(target), 2)
    require(lhs == F(3, 2), ('ht3 deficit', lhs))
    tau = F(sum(target), -2)
    bound = adjacent_support((0, 1, 2), tau, (1, 1, 1, 0, 0, 0), 6, 1, 2, 9, 20)
    require(bound == F(45, 2), ('ht3 top-three bound', bound))
    return {'legal_vertices': len(legal), 'target': target, 'tau': str(tau),
            'cut_lhs': str(lhs), 'cut_rhs': '1', 'normalized_gap': str(lhs - 1),
            'target_top_three': sum(target[:3]), 'exact_top_three_bound': str(bound),
            'top_three_gap': str(sum(target[:3]) - bound)}


def audit_green() -> None:
    initial_values = (F(-2), F(0), F(1), F(3), F(1, 2), F(5, 3))
    for c in product((2, 4), repeat=3):
        for s in product((1, 2), repeat=3):
            for w0 in initial_values:
                w = w0
                for ci, si in zip(c, s):
                    w = (3 * w + si) / ci
                numerator = 9 * s[0] + 3 * c[0] * s[1] + c[0] * c[1] * s[2]
                require(math.prod(c) * w == 27 * w0 + numerator,
                        ('green', c, s, str(w0)))
                inc('green_identity_checks')
    require([sum(a*b for a, b in zip((9, 12, 8), s))
             for s in ((2, 2, 2), (1, 2, 2), (1, 1, 1))] == [58, 49, 29], 'HT3 labels')


def audit_physical() -> None:
    for u in range(2, 11):
        for z in range(1, u):
            n = u + z
            if math.gcd(u, z) != 1 or 2**n - 3**u <= 1:
                continue
            a = tuple(((t+1)*n)//u - (t*n)//u - 1 for t in range(u))
            inc('physical_rows')
            for inner in product((0, 1), repeat=u-1):
                L = (0,) + inner + (0,)
                if any(L[t+1] > L[t] + a[t] for t in range(u)):
                    continue
                heights = []
                for t in range(u):
                    gap = a[t] + L[t] - L[t+1]
                    heights.extend([L[t]] + [L[t]+1-k for k in range(1, gap+1)])
                c1 = sum(L[:-1])
                A1 = sum(L[t] == 1 and a[t] == 1 for t in range(u))
                F0 = sum(L[t] == 1 and L[t+1] == 0 and a[t] == 0 for t in range(u))
                require(len(heights) == n, ('physical length', u, z, L))
                require(sum(h <= 0 for h in heights) == n - c1 - A1 - F0,
                        ('physical N0', u, z, L))
                require(sum(h <= 1 for h in heights) == n, ('physical N1', u, z, L))
                inc('physical_profile_checks')


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    log_path = args.out.with_suffix('.jsonl')
    start = time.monotonic()
    meta = {'python': sys.version, 'code_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'method': 'integer/Fraction; enumerated legal layer supports; no root search',
            'limits': {'pairs': PAIRS, 'm': [3, 8], 'labels': LABELS, 'max_assignments_per_system': 6561}}
    with log_path.open('w', encoding='utf-8') as log:
        def checkpoint(record):
            log.write(json.dumps(record, sort_keys=True) + '\n')
            log.flush()
        checkpoint({'stage': 'started', **meta})
        try:
            audit_images(checkpoint)
            ht3 = audit_ht3_cut()
            audit_green()
            audit_physical()
        except BaseException as exc:
            result = {**meta, 'status': 'failed', 'counters': COUNTS, 'error': repr(exc),
                      'elapsed_seconds': time.monotonic() - start}
            args.out.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n', encoding='utf-8')
            checkpoint(result)
            raise
        result = {**meta, 'status': 'passed', 'counters': COUNTS, 'ht3': ht3,
                  'elapsed_seconds': time.monotonic() - start, 'discrepancies': 0}
        args.out.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n', encoding='utf-8')
        checkpoint({'stage': 'completed', 'status': 'passed', 'counters': COUNTS, 'discrepancies': 0})
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
