#!/usr/bin/env python3
"""Bounded exact OTTR3 CR-05 audit; see ../run.md for scope.
No R1 witness search or claimed deterministic realization is performed.
"""
from __future__ import annotations
import argparse
import json
import math
import platform
import sys
import time
from fractions import Fraction
from pathlib import Path


def core_rows(limit: int):
    for u in range(3, limit + 1):
        three_u = 3 ** u
        for n in range(u + 1, 2 * u):
            if math.gcd(n, u) == 1 and (1 << n) - three_u > 1:
                yield u, n


def bridges(u: int, a: list[int]):
    heights = [0] * u
    def extend(i: int):
        if i == u:
            yield tuple(heights)
            return
        for value in range(heights[i - 1] + a[i - 1] + 1):
            heights[i] = value
            yield from extend(i + 1)
    yield from extend(1)


def geometry_block():
    counts = dict(rows=0, positive_rise_profiles=0, anchor_height_tests=0,
                  raw_budget_tests=0, localized_footprint_tests=0,
                  savings_cut_tests=0)
    for u, n in core_rows(10):
        counts['rows'] += 1
        m = [n * t // u for t in range(u + 1)]
        a = [m[t + 1] - m[t] - 1 for t in range(u)]
        for L in bridges(u, a):
            rises = [t for t in range(u) if L[(t + 1) % u] == L[t] + 1]
            if not rises:
                continue
            counts['positive_rise_profiles'] += 1
            H = max(L)
            U = [sum(L[t] == j for t in rises) for j in range(H)]
            assert all(v >= 1 for v in U)
            assert L[min(rises)] == 0 and a[min(rises)] == 1
            anchors = sorted({0, 1, u - 1, *rises, *((t + 1) % u for t in rises)})
            corridors = []
            cut = [0] * H
            for i, p in enumerate(anchors):
                end = anchors[(i + 1) % len(anchors)]
                length = (end - p) % u
                drop = L[p] - L[end]
                if length == 1 or drop == 0 or (drop == 1 and length <= 4):
                    continue
                assert drop > 0
                corridors.append((p, end, length, L[end], L[p]))
                for j in range(L[end], L[p]):
                    cut[j] += 1
            assert all(c <= v for c, v in zip(cut, U))
            ep = [0]
            rp = [0]
            sp = [0]
            for c, v in zip(cut, U):
                ep.append(ep[-1] + v - 1)
                rp.append(rp[-1] + max(c - 1, 0))
                sp.append(sp[-1] + min(v - c, v - 1))
                assert rp[-1] == ep[-1] - sp[-1]
                counts['savings_cut_tests'] += 1
            bad = [k for k in corridors if any(cut[j] >= 2 for j in range(k[3], k[4]))]
            assert len(bad) <= 2 * rp[-1]
            for h in range(H + 3):
                low = {t for t in anchors if L[t] <= h}
                ah = len(low)
                uh = U[h] if h < H else 0
                mh = min(H, h + 1)
                C = 3 + 2 * mh - uh
                assert ah <= 3 + 2 * sum(U[:h]) + uh
                assert ah <= 2 * ep[mh] + C
                assert C <= 2 * h + 4
                counts['anchor_height_tests'] += 1
                for q in range(1, u):
                    reachable = min(H, h + q - 1)
                    footprint = {t for t in low if any((k[0] - t) % u < q for k in bad)}
                    direct = {t for t in low if any(
                        any(((t + step - k[0]) % u) < k[2] for step in range(q))
                        for k in bad)}
                    assert footprint == direct
                    assert len(footprint) <= 2 * q * rp[reachable]
                    counts['localized_footprint_tests'] += 1
                    if q < 2:
                        continue
                    er = ep[reachable]
                    assert 2 * q * er >= q * (ah - C)
                    if (q - 1) * ah >= q * C:
                        assert 2 * q * er >= ah
                    if ah >= 4 * h + 8:
                        assert 2 * q * er >= ah
                    # OT2-b is tested exactly without floating division.
                    for B in (0, max(0, ah - 1), ah):
                        if ah > B + 2 * q * rp[reachable]:
                            assert 2 * q * sp[reachable] > 2 * q * er - ah + B
                            assert 2 * q * sp[reachable] > (q - 1) * ah - q * C + B
                    counts['raw_budget_tests'] += 1
    print('GEOMETRY ' + json.dumps(counts, sort_keys=True), flush=True)
    return counts


def composition_block():
    counts = dict(rows=0, monotonicity_pairs=0, scale_and_entropy_tests=0,
                  automatic_test_instances=0)
    for u, n in core_rows(100):
        counts['rows'] += 1
        capacities = [0] + [math.comb((n * q + u - 1) // u, q) for q in range(1, u)]
        for q in range(1, u - 1):
            assert capacities[q + 1] >= capacities[q]
            counts['monotonicity_pairs'] += 1
        for b in range(1, 65):
            q0 = (b * u + n - 1) // n
            N = (n * q0 + u - 1) // u
            C0 = math.comb(N, q0)
            assert n * q0 // u >= b
            assert q0 == 1 or n * (q0 - 1) // u < b
            assert b <= N <= b + 2
            assert N <= 2 * q0 and 2 * N >= 3 * q0
            # Cube OT3-b for lambda_* = 3/2; exact integer comparison.
            assert (C0 * (b + 3)) ** 3 * (1 << (2 * b)) >= 3 ** (3 * b)
            counts['scale_and_entropy_tests'] += 1
            if q0 >= u or C0 < u:
                continue
            for q in sorted({q0, min(q0 + 1, u - 1), u - 1}):
                for h in (0, 1, 3):
                    for H in (0, 1, 3):
                        if n * q // u - H >= b:
                            assert math.comb((n * q + u - 1) // u + h, q) >= u
                            counts['automatic_test_instances'] += 1
    print('COMPOSITION ' + json.dumps(counts, sort_keys=True), flush=True)
    return counts


def mechanical_examples():
    rows = []
    for u, n in ((5, 8), (17, 27), (41, 65), (306, 485)):
        D = (1 << n) - 3 ** u
        assert D > 1 and math.gcd(n, u) == 1 and u < n < 2 * u
        rho = 0
        for i in range(u):
            rho = 3 * rho + (1 << (i * n // u))
        M = Fraction(rho, D)
        b = 1
        while (1 << b) * D < 2 * rho:
            b += 1
        q0 = (b * u + n - 1) // n
        C0 = math.comb((n * q0 + u - 1) // u, q0)
        rows.append(dict(u=u, n=n, mechanical_root_numerator=str(M.numerator),
                         mechanical_root_denominator=str(M.denominator),
                         b_M=b, q0=q0, C0=str(C0),
                         no_eligible_q=q0 >= u,
                         all_scale_composition_pruned=(q0 >= u or C0 >= u),
                         scope='mechanical ceiling only; not an admitted R1 root'))
    print('EXAMPLES ' + json.dumps(rows, sort_keys=True), flush=True)
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    start = time.monotonic()
    result = dict(scope='Bounded exact author audit; no R1 survivor enumeration',
                  python=platform.python_version(), implementation=platform.python_implementation(),
                  platform=sys.platform)
    result['geometry'] = geometry_block()
    result['composition'] = composition_block()
    result['mechanical_examples'] = mechanical_examples()
    result['elapsed_seconds'] = round(time.monotonic() - start, 6)
    result['all_assertions_passed'] = True
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n', encoding='utf-8')
    print('PASS ' + json.dumps({'output': str(args.output), 'elapsed_seconds': result['elapsed_seconds']}), flush=True)


if __name__ == '__main__':
    main()
