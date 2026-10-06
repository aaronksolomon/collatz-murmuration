#!/usr/bin/env python3
"""PUMA10 R0: bounded deterministic checks; see the published run.md."""
from __future__ import annotations
import hashlib
import itertools
import json
import math
from collections import defaultdict
from decimal import Decimal, localcontext
from pathlib import Path
from time import process_time

START = process_time()
MAX_RECORDS = 100_000
MAX_N = 20_000
records = 0


def tick() -> None:
    global records
    records += 1
    if records > MAX_RECORDS or process_time() - START > 35:
        raise RuntimeError('Registered candidate/process-time cap reached')


def windows(word: tuple[int, ...], k: int) -> tuple[int, ...]:
    n = len(word)
    assert 1 <= k <= n
    count = sum(word[:k])
    result = []
    for i in range(n):
        result.append(count)
        count += word[(i + k) % n] - word[i]
    return tuple(result)


def rho(word: tuple[int, ...]) -> int:
    numerator = 0
    power_two = 1
    for bit in word:
        if bit:
            numerator = 3 * numerator + power_two
        power_two <<= 1
    return numerator


def profile(word: tuple[int, ...]) -> list[int]:
    n = len(word)
    u = sum(word)
    z = n - u
    one_positions = [i for i, bit in enumerate(word) if bit]
    heights = [t + t * z // u - j for t, j in enumerate(one_positions)] + [0]
    assert heights[0] == heights[-1] == 0
    assert min(heights) >= 0
    for t in range(u):
        a_t = (t + 1) * z // u - t * z // u
        gap = a_t + heights[t] - heights[t + 1]
        next_j = one_positions[t + 1] if t + 1 < u else n
        assert gap >= 0 and gap == next_j - one_positions[t] - 1
    count = 0
    for j, bit in enumerate(word, start=1):
        count += bit
        assert n * count - u * j >= 0
    return heights


def family(d: int, r: int, m: int) -> dict[str, object]:
    n, u = m * d, m * r + 1
    assert n <= MAX_N and math.gcd(n, u) == 1
    A, B, a = 3 ** r, 2 ** d, 2 ** (r - 1)
    D = B ** m - 3 * A ** m
    assert D > 1 and 0 < n - u < u
    v = (1,) * r + (0,) * (d - r)
    vp = (1,) * (r - 1) + (0, 1) + (0,) * (d - r - 1)
    word = v[:-1] + (1,) + v * (m - 1)
    child = vp[:-1] + (1,) + vp * (m - 1)
    assert len(word) == len(child) == n and sum(word) == sum(child) == u
    L, K = profile(word), profile(child)
    assert all(k <= l for k, l in zip(K, L)) and K != L
    assert all(l - k in (0, 1) for k, l in zip(K, L))
    assert windows(word, d) == windows(child, d)
    assert windows(word, 2 * d) == windows(child, 2 * d)
    p, q = rho(word), rho(child)
    S = (B ** (m - 1) - A ** (m - 1)) // (B - A)
    C = 3 * A ** (m - 1) + B * S
    assert p == (A - 2 ** r) * C + (B // 2) * A ** (m - 1)
    assert q == (A - 2 ** r + a) * C + (B // 2) * A ** (m - 1)
    Delta = q - p
    assert Delta == a * C > 0 and Delta % 4 == 0
    assert (B - A) * Delta == a * D + 2 * a * B * A ** (m - 1)
    assert math.gcd(D, Delta) == math.gcd(D, Delta // 4) == 1
    R = B + 3 * A - 4 * 2 ** r
    Rp = B + 3 * A - 2 * 2 ** r
    assert (B - A) * p == (A - 2 ** r) * D + (B // 2) * A ** (m - 1) * R
    assert (B - A) * q == (A - 2 ** r + a) * D + (B // 2) * A ** (m - 1) * Rp
    assert math.gcd(D, p) == math.gcd(D, R)
    assert math.gcd(D, q) == math.gcd(D, Rp)
    with localcontext() as ctx:
        ctx.prec = 60
        log_lambda = Decimal(n) * Decimal(2).ln() - Decimal(u) * Decimal(3).ln()
        crit = log_lambda.exp() - 1
        roots = [str(Decimal(p) / Decimal(D)), str(Decimal(q) / Decimal(D))]
    return {
        'd': d, 'r': r, 'm': m, 'n': n, 'u': u, 'z': n - u,
        'D_bits': D.bit_length(), 'Lambda_minus_one': str(crit),
        'max_height_parent': max(L), 'max_height_child': max(K),
        'moved_ones': sum(l - k for k, l in zip(K, L)),
        'removed_mass_gcd_D': math.gcd(D, Delta // 4),
        'root_gcds': [math.gcd(D, p), math.gcd(D, q)],
        'parent_zero': p % D == 0, 'child_zero': q % D == 0,
        'canonical_rational_roots': roots,
        'word_sha256': hashlib.sha256(bytes(word)).hexdigest(),
        'child_sha256': hashlib.sha256(bytes(child)).hexdigest(),
    }


def main() -> None:
    fiber_summary = []
    for n in range(1, 10):
        all_words = list(itertools.product((0, 1), repeat=n))
        for k in range(1, n + 1):
            groups: dict[tuple[int, ...], list[tuple[int, ...]]] = defaultdict(list)
            for word in all_words:
                tick()
                groups[windows(word, k)].append(word)
            g = math.gcd(n, k)
            for group in groups.values():
                word = group[0]
                p = q = 0
                for r in range(g):
                    strand = word[r::g]
                    p += all(strand)
                    q += not any(strand)
                assert len(group) == math.comb(p + q, p)
                if g == 1:
                    assert len(group) == 1
                for other in group:
                    delta = tuple(b - a for a, b in zip(word, other))
                    assert sum(delta[:g]) == 0
                    assert all(delta[i] == delta[i % g] for i in range(n))
            fiber_summary.append({'n': n, 'k': k, 'fibers': len(groups), 'max_fiber': max(map(len, groups.values()))})
    checked_pairs = []
    for r in range(3, 11):
        for d in range(r + 2, 2 * r):
            for m in range(3, 13):
                tick()
                n, u = d * m, r * m + 1
                if math.gcd(n, u) == 1 and 2 ** n - 3 ** u > 1:
                    checked_pairs.append(family(d, r, m))
    named = []
    with localcontext() as ctx:
        ctx.prec = 90
        ln2, ln3 = Decimal(2).ln(), Decimal(3).ln()
        for d, r in [(8, 5), (65, 41), (485, 306)]:
            tick()
            delta = d * ln2 - r * ln3
            assert delta > 0
            first = int((ln3 / delta).to_integral_value(rounding='ROUND_CEILING')) + 1
            m = first
            while math.gcd(d, m * r + 1) != 1:
                tick()
                m += 1
            if d * m > MAX_N:
                named.append({'d': d, 'r': r, 'm': m, 'n': d * m, 'status': 'skipped: registered n cap'})
                continue
            named.append({'status': 'checked', **family(d, r, m), 'delta_block': str(delta)})
    result = {
        'status': 'all asserted checks passed', 'registration_commit': '3b84169ae94c8b024a587b08d89a31fe5ae87efa',
        'candidate_records': records, 'cpu_seconds': process_time() - START,
        'fiber_word_length_max': 9, 'fiber_cases': len(fiber_summary),
        'constructed_positive_coprime_pairs': len(checked_pairs),
        'constructed_zero_parents': sum(bool(x['parent_zero']) for x in checked_pairs),
        'constructed_zero_children': sum(bool(x['child_zero']) for x in checked_pairs),
        'fiber_summary': fiber_summary, 'small_pair_examples': checked_pairs[:3], 'named_prototypes': named,
        'scope': 'Exact finite formula checks only. No zero-parent, integer-cycle, cycle-ceiling or uniform-exclusion claim.'
    }
    out = Path(__file__).with_name('output.json')
    data = json.dumps(result, indent=2) + '\n'
    assert len(data.encode()) <= 200_000
    out.write_text(data)
    print(data)

if __name__ == '__main__':
    main()
