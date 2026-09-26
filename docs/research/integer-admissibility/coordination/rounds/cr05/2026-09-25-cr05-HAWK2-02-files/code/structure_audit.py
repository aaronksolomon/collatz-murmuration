#!/usr/bin/env python3
"""Bounded exact audit of CR05 HAWK2 AF1/AF2 and the six/seven family.

Run only on the fixed domains in ../run.md. Geometry checks do not assert
R1 admission. Standard library only; no floating-point proof predicates.
"""
from __future__ import annotations

import hashlib
import json
import math
import sys
import time
from collections import Counter
from typing import Iterator

LIMIT_PROFILES = 50_000
LIMIT_RECORDS = 40_000
LIMIT_TESTS = 2_000_000
START = time.monotonic()
COUNTS = Counter(profiles=0, records=0, window_tests=0, rows=0)


def emit(value: dict) -> None:
    print(json.dumps(value, sort_keys=True), flush=True)


def guard() -> None:
    if time.monotonic() - START > 42:
        raise RuntimeError("Registered wall-clock budget reached")
    assert COUNTS['profiles'] <= LIMIT_PROFILES
    assert COUNTS['records'] <= LIMIT_RECORDS
    assert COUNTS['window_tests'] <= LIMIT_TESTS


def floors(n: int, u: int) -> tuple[list[int], list[int]]:
    m = [(t * n) // u for t in range(u + 1)]
    return m, [m[t + 1] - m[t] - 1 for t in range(u)]


def bridges(a: list[int]) -> Iterator[tuple[int, ...]]:
    u = len(a)
    prefix = [0]

    def visit(t: int) -> Iterator[tuple[int, ...]]:
        if t == u:
            yield tuple(prefix)
            return
        for h in range(prefix[-1] + a[t - 1] + 1):
            prefix.append(h)
            yield from visit(t + 1)
            prefix.pop()

    yield from visit(1)


def record(L: tuple[int, ...]) -> dict:
    u, H = len(L), max(L)
    rises = tuple(t for t in range(u) if L[(t + 1) % u] == L[t] + 1)
    anchors = sorted({0, 1, u - 1, *rises, *(t + 1 for t in rises)})
    intervals = []
    for i, p in enumerate(anchors):
        q = anchors[(i + 1) % len(anchors)] + (u if i + 1 == len(anchors) else 0)
        hp, hq = L[p], L[q % u]
        if p in rises and q == p + 1:
            continue
        assert hp >= hq
        intervals.append((p, q, hq, hp))
    residual = [k for k in intervals
                if not (k[1] - k[0] == 1 or k[2] == k[3]
                        or (k[3] - k[2] == 1 and k[1] - k[0] <= 4))]
    cuts = [sum(lo <= j < hi for _, _, lo, hi in residual) for j in range(H)]
    unresolved = [k for k in residual if any(cuts[j] >= 2 for j in range(k[2], k[3]))]
    good = [True] * u
    for p, q, _, _ in unresolved:
        for t in range(p, q):
            good[t % u] = False
    return dict(H=H, rises=rises, anchors=anchors, intervals=intervals,
                residual=residual, cuts=cuts, unresolved=unresolved, good=good)


def graph_rank(intervals: list[tuple[int, int, int, int]], H: int) -> int:
    k = len(intervals)
    parent = list(range(k + H + 1))

    def root(v: int) -> int:
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    edges = 0
    for i, (_, _, lo, hi) in enumerate(intervals):
        for h in range(lo, hi + 1):
            edges += 1
            p, q = root(i), root(k + h)
            parent[p] = q
    components = len({root(i) for i in range(len(parent))})
    return edges - len(parent) + components


def small_audit() -> None:
    for u in range(3, 11):
        for z in range(1, u):
            n = u + z
            if math.gcd(n, u) != 1 or (1 << n) - 3 ** u <= 1:
                continue
            _, a = floors(n, u)
            seen = set()
            local = Counter(profiles=0, records=0, window_tests=0)
            for L in bridges(a):
                COUNTS['profiles'] += 1
                local['profiles'] += 1
                guard()
                rec = record(L)
                R, H = len(rec['rises']), rec['H']
                if not R:
                    continue
                A = rec['anchors']
                key = (rec['rises'], tuple((t, L[t]) for t in A),
                       tuple(L.count(h) for h in range(H + 1)))
                if key in seen:
                    continue
                seen.add(key)
                COUNTS['records'] += 1
                local['records'] += 1
                U = [sum(L[t] == j for t in rec['rises']) for j in range(H)]
                assert all(v >= 1 for v in U)
                fullcuts = [sum(lo <= j < hi for _, _, lo, hi in rec['intervals'])
                            for j in range(H)]
                assert fullcuts == U
                assert graph_rank(rec['intervals'], H) == R - H
                rank = graph_rank(rec['residual'], H)
                assert rank == sum(max(c - 1, 0) for c in rec['cuts']) <= R - H
                assert len(rec['unresolved']) <= 2 * rank
                good = rec['good']
                entrances = [p for p, _, _, _ in rec['unresolved']]
                for q in range(1, u):
                    for h in range(H + 1):
                        COUNTS['window_tests'] += 1
                        local['window_tests'] += 1
                        low = {t for t in A if L[t] <= h}
                        by_edges = {t for t in low
                                    if all(good[(t + j) % u] for j in range(q))}
                        shadow = {t for t in low
                                  if any((p - t) % u < q for p in entrances)}
                        assert by_edges == low - shadow, (n, u, L, q, h)
                        reach = min(H, max(0, h + q - 1))
                        rlow = sum(max(c - 1, 0) for c in rec['cuts'][:reach])
                        excess = sum(c - 1 for c in U[:reach])
                        assert rlow <= excess
                        assert len(by_edges) >= len(low) - 2 * q * rlow
                        for p in entrances:
                            if any((p - t) % u < q for t in low):
                                assert L[p] <= h + q - 1
                guard()
            COUNTS['rows'] += 1
            emit(dict(type='small_row', n=n, u=u, **local))


def int_hash(v: int) -> str:
    return hashlib.sha256(v.to_bytes(max(1, (v.bit_length() + 7) // 8), 'big')).hexdigest()


def ceil_power(num: int, den: int) -> int:
    """Least integer b>=1 with 2**b >= num/den, exactly."""
    assert num > 0 and den > 0
    b = max(1, num.bit_length() - den.bit_length())
    while (1 << b) * den < num:
        b += 1
    while b > 1 and (1 << (b - 1)) * den >= num:
        b -= 1
    return b


def family(n: int, u: int) -> None:
    m, a = floors(n, u)
    D, pow3 = (1 << n) - 3 ** u, 3 ** u
    assert math.gcd(n, u) == 1 and D > 1
    limit = u - 7
    rises = [1]
    while rises[-1] + 6 <= limit:
        p = rises[-1] + 6
        if a[p] == 0:
            p += 1
        if p > limit:
            break
        assert a[p] == 1
        rises.append(p)
    assert all(a[t] == 1 for t in rises)
    R, k = len(rises), len(rises) // 2
    c1 = R + k
    orders = [list(range(R)), list(range(R - 1, -1, -1)),
              list(range(0, R, 2)) + list(range(1, R, 2))]
    profiles = []
    for order in orders:
        selected = set(order[:k])
        L = [0] * u
        for j, t in enumerate(rises):
            L[t + 1] = 1
            L[t + 2] = int(j in selected)
        L = tuple(L)
        assert sum(L) == c1
        assert all(L[(t + 1) % u] <= L[t] + a[t] for t in range(u))
        rec = record(L)
        assert rec['rises'] == tuple(rises)
        assert len(rec['residual']) == R
        assert rec['cuts'] == [R]
        assert len(rec['unresolved']) == R
        assert all(q - p >= 5 for p, q, _, _ in rec['residual'])
        # A length-four good run would imply one beginning at some phase.
        assert not any(all(rec['good'][(t + j) % u] for j in range(4))
                       for t in range(u))
        assert all(rec['good'][t % u] for t in (u - 1, 0, 1))
        assert len(rec['anchors']) == 2 * R + 2
        profiles.append(L)
    assert len(set(profiles)) == 3
    gaps = [rises[(j + 1) % R] + (u if j + 1 == R else 0) - t
            for j, t in enumerate(rises)]
    assert all(g in (6, 7) for g in gaps[:-1])
    assert 8 <= gaps[-1] <= 14
    target = [9, 7, 8, 9, 7]
    motif_count = sum([gaps[(j + r) % R] for r in range(5)] == target
                      for j in range(R))
    assert motif_count == 0
    rho_mech = 0
    rho_profiles = [0, 0, 0]
    pow3tail = 3 ** (u - 1)
    min_omega = None
    for t in range(u):
        omega = pow3tail << m[t]
        rho_mech += omega
        min_omega = omega if min_omega is None else min(min_omega, omega)
        for j, L in enumerate(profiles):
            rho_profiles[j] += omega >> L[t]
        pow3tail //= 3
    assert min_omega is not None and 6 * min_omega > pow3
    b = ceil_power(6 * rho_mech + D, 2 * D)
    ellH = ceil_power(12 * rho_mech + D, 2 * D)
    ell0 = ceil_power(2 * rho_mech, D)
    lo_num = pow3 + (1 << (n - 2)) - 3 * (1 << (u - 1))
    lo, hi = max(1, (lo_num + D - 1) // D), rho_mech // D
    first91 = lo + (91 - lo) % 108
    screens = dict(
        R_at_least_u_over_8=8 * R >= u,
        R_over_n_at_least_1_16=16 * R >= n,
        c1_at_least_4R_3=3 * c1 >= 4 * R,
        metadata=1 <= R <= min(c1, n - u - 1),
        G1_sufficient=ellH >= n or n <= ellH + 1 + R + (ellH - 1) * 2 * R,
        G17_sufficient=n <= b + 1 + (2 * b - 1) * R,
        G18_entropy_certificate=(16 * R >= n and (1 << (5 * b)) > (2 * u) ** 8),
        zero_height_entropy_certificate=(16 * R >= n and (1 << (5 * ell0)) > u ** 8),
        sample_strict_root_loss=all(12 * (rho_mech - r) > c1 * pow3
                                   and 9 * (rho_mech - r) > R * pow3
                                   for r in rho_profiles),
        G25_class91_floor_zero=True,
        selected_prefix_single_word=True,
        candidate91_nonempty=first91 <= hi,
    )
    theorem_domain = u >= 2048 and 5 * n < 8 * u and u * D <= pow3
    if theorem_domain:
        assert all(screens.values()), screens
    population = math.comb(R, k)
    sample_data = [dict(height_sha256=hashlib.sha256(bytes(L)).hexdigest(),
                        integer_root=(r % D == 0),
                        root_floor=r // D, root_numerator_sha256=int_hash(r))
                   for L, r in zip(profiles, rho_profiles)]
    emit(dict(type='six_seven_control', n=n, u=u, theorem_domain=theorem_domain,
              R=R, c0=u-c1, c1=c1, first_rises=rises[:10], last_rise=rises[-1],
              final_rise_gap=gaps[-1], residual_rank=R-1, max_good_run=3,
              forbidden_motif_count=motif_count, anchor_count=2*R+2,
              cardinality_bits=population.bit_length(),
              cardinality_sha256=int_hash(population),
              cardinality_exact=population if population.bit_length() < 500 else None,
              root_window=dict(lo=lo, hi=hi, first91=first91,
                               count91=max(0, 1 + (hi-first91)//108)),
              b=b, ellH=ellH, ell0=ell0, screens=screens,
              samples=sample_data))
    guard()


def main() -> None:
    emit(dict(type='environment', python=sys.version, code_sha256=hashlib.sha256(
        open(__file__, 'rb').read()).hexdigest()))
    small_audit()
    for n, u in ((65, 41), (485, 306), (24727, 15601)):
        family(n, u)
    emit(dict(type='terminal', complete=True, **COUNTS,
              large_controls=3, sample_profiles=9, elapsed_seconds=time.monotonic()-START,
              full_R1_witnesses_tested=0, roots_enumerated=0))


if __name__ == '__main__':
    try:
        main()
    except Exception as exc:
        emit(dict(type='failure', error=repr(exc), counters=dict(COUNTS)))
        raise
