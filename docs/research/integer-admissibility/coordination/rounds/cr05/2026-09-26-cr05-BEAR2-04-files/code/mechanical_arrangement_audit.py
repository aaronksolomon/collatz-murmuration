#!/usr/bin/env python3
"""Exact bounded MA1-MA4 checks. No root search or R1 feasibility claim."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
import hashlib
from itertools import product
import json
from math import gcd
from pathlib import Path
import platform
import time
from typing import Iterator


class BudgetStop(RuntimeError):
    """A preregistered resource bound has been reached."""


def binary_bridges(a: list[int]) -> Iterator[tuple[int, ...]]:
    """Enumerate rooted legal binary heights; the final zero is implicit."""
    values = [0]
    def visit() -> Iterator[tuple[int, ...]]:
        i = len(values)
        if i == len(a):
            yield tuple(values)
            return
        for h in range(min(1, values[-1] + a[i - 1]) + 1):
            values.append(h)
            yield from visit()
            values.pop()
    yield from visit()


def shield(spacings: tuple[int, ...], q: int) -> tuple[int, list[int]]:
    """Count starts reaching their FIRST long link before q, exactly once."""
    count = len(spacings)
    sigmas = []
    for j, e in enumerate(spacings):
        if e <= 5:
            continue
        sigma, distance = 1, 0
        for back in range(1, count):
            prev = spacings[(j - back) % count]
            if prev >= 6:
                break
            distance += prev
            if distance >= q:
                break
            sigma += 1
        sigmas.append(sigma)
    return count - sum(sigmas), sigmas


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-u', type=int, default=80)
    parser.add_argument('--profile-max-u', type=int, default=14)
    parser.add_argument('--max-q', type=int, default=24)
    parser.add_argument('--seconds', type=float, default=40)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    if not (3 <= args.max_u <= 80 and 3 <= args.profile_max_u <= 14
            and 2 <= args.max_q <= 24 and 0 < args.seconds <= 40):
        raise ValueError('Requested bounds exceed the registered domain')
    started = time.monotonic()
    counters: Counter[str] = Counter()
    checkpoints = []
    details: dict[str, object] = {}
    status, failure = 'complete', None

    def budget() -> None:
        if (counters['binary_profiles'] > 25000
                or counters['covering_dp_checks'] > 2000000
                or counters['window_checks'] > 5000000
                or time.monotonic() - started > args.seconds):
            raise BudgetStop('A registered profile/check/time limit was reached')

    def checkpoint(phase: str) -> None:
        budget()
        item = {'phase': phase, 'counters': dict(sorted(counters.items()))}
        checkpoints.append(item)
        print(json.dumps(item), flush=True)

    try:
        r = Fraction(19, 11)
        pressure = 2/r**3 + 3/r**4 + 4/r**5
        assert pressure == Fraction(2439723, 2476099) < 1
        assert r*r < 3 and r < 2
        assert 1/r**2 <= 2/r**3 and 1/r**2 <= 3/r**4
        totals = []
        for bits in product((0, 1), repeat=4):
            value = sum(Fraction(e-1) * bit / r**e
                        for e, bit in zip(range(2, 6), bits))
            if not all(bits[:3]):
                assert value <= pressure, (bits, value)
                totals.append(value)
                counters['child_patterns'] += 1
        unrestricted = sum(Fraction(e-1)/r**e for e in range(2, 6))
        assert unrestricted > 1
        assert max(totals) == pressure
        assert Fraction(1, 4) + Fraction(3, 16) + Fraction(9, 32) == Fraction(23, 32)
        assert Fraction(23, 32)/(1-Fraction(27, 32)) == Fraction(23, 5)
        # x=3 -> original x_1=5; its exact 2-adic exponent is four.
        assert (3*3+1)//2 == 5 and 3*5+1 == 16 and 2-4 == -2
        details['pressure'] = {'r': str(r), 'maximum_child_weight': str(pressure),
                               'unrestricted_child_weight': str(unrestricted),
                               'slope_5_over_3_root': '23/5'}
        checkpoint('A: rational pressure and root-three control')

        rows = []
        for u in range(3, args.max_u+1):
            for n in range(u+1, 2*u):
                D = 2**n - 3**u
                if gcd(n, u) != 1 or D <= 1:
                    continue
                a = [(t+1)*n//u - t*n//u - 1 for t in range(u)]
                rho = sum(2**(t*n//u)*3**(u-1-t) for t in range(u))
                root = Fraction(rho, D)
                reversed_block = sum(Fraction(3**(s-1), 2**((n*s+u-1)//u))
                                     for s in range(1, u+1))
                reverse_root = reversed_block / (1 - Fraction(3**u, 2**n))
                assert root == reverse_root, (n, u, root, reverse_root)
                counters['mechanical_root_identities'] += 1
                assert a[0] == 0 and a[1] == 1
                if 3*n >= 5*u:
                    assert root <= Fraction(23, 5), (n, u, root)
                    counters['excluded_slope_rows'] += 1
                else:
                    for t in range(u):
                        assert sum(a[(t+j)%u] for j in range(3)) <= 2, (n, u, t)
                        counters['cyclic_no111_checks'] += 1
                    rows.append((n, u, a))
                counters['core_rows'] += 1
            budget()
        details['admissible_slope_row_count'] = len(rows)
        checkpoint('B: reversed mechanical series and slope words')

        def tree_count(a: list[int], t: int, q: int, offset: int = 0) -> int:
            if offset >= q:
                return 1
            total = 0
            for e in range(2, 6):
                if a[(t+offset+e)%len(a)] == 1:
                    # Individual decorations are enumerated, not multiplied here.
                    for _fall in range(1, e):
                        total += tree_count(a, t, q, offset+e)
            return total

        for n, u, a in rows:
            for t in range(u):
                if a[t] == 0:
                    continue
                for q in range(2, min(args.max_q, u-6)+1):
                    dp = [1]*(q+5)
                    for off in range(q-1, -1, -1):
                        dp[off] = sum((e-1)*dp[off+e]
                                      for e in range(2, 6) if a[(t+off+e)%u])
                    assert dp[0]*11**(q+4) <= 19**(q+4), (n, u, t, q, dp[0])
                    counters['covering_dp_checks'] += 1
                    if q <= 6:
                        assert dp[0] == tree_count(a, t, q)
                        counters['independent_covering_tree_checks'] += 1
                if t % 16 == 0:
                    budget()
        checkpoint('C: mechanically conditioned coverings')

        union_words: dict[tuple[object, ...], set[tuple[int, ...]]] = defaultdict(set)
        for n, u, a in rows:
            if u > args.profile_max_u:
                continue
            for heights in binary_bridges(a):
                counters['binary_profiles'] += 1
                budget()
                gaps = tuple(a[i]+heights[i]-heights[(i+1)%u] for i in range(u))
                assert min(gaps) >= 0 and sum(gaps)+u == n
                rises = tuple(i for i in range(u) if heights[(i+1)%u]>heights[i])
                if not rises:
                    counters['mechanical_profiles'] += 1
                    continue
                R = len(rises)
                spacings = tuple((rises[(j+1)%R]-rises[j])%u or u for j in range(R))
                assert min(spacings) >= 2
                good = [False]*u
                for t, e in zip(rises, spacings):
                    if e <= 5:
                        for k in range(e):
                            good[(t+k)%u] = True
                anchors = tuple(sorted({0, 1, u-1}.union(rises).union(
                    {(i+1)%u for i in rises})))
                residual = 0
                for j, p in enumerate(anchors):
                    right = anchors[(j+1)%len(anchors)]
                    d = (right-p)%u or u
                    if heights[p] > heights[right] and d >= 5:
                        residual += 1
                rank = max(residual-1, 0)
                L6 = sum(e >= 6 for e in spacings)
                assert L6 <= rank+4, (n, u, heights, L6, rank)
                counters['rank_transfers'] += 1
                record = (n, u, rises, sum(heights), tuple(heights[t] for t in anchors), heights[-1])
                for q in range(2, u):
                    eligible = [t for t in rises if all(good[(t+k)%u] for k in range(q))]
                    predicted, sigmas = shield(spacings, q)
                    assert predicted == len(eligible), (n, u, heights, q, predicted, eligible)
                    assert all(s <= (q+1)//2 for s in sigmas)
                    # Independent direct next-long-start distance computation.
                    long_starts = [t for t, e in zip(rises, spacings) if e >= 6]
                    far = [t for t in rises if not long_starts
                           or min((j-t)%u for j in long_starts) >= q]
                    assert eligible == far
                    counters['window_checks'] += R
                    counters['forward_partition_checks'] += 1
                    for t in eligible:
                        word = tuple(gaps[(t+k)%u] for k in range(q))
                        assert q+sum(word) >= q*n//u-1
                        counters['physical_length_checks'] += 1
                        if q+5 < u:
                            union_words[(record, q)].add(word)
                    if q+5 < u:
                        words = union_words[(record, q)]
                        assert len(words)*11**(q+4) <= (q+6)*19**(q+4)
                        counters['record_union_checks'] += 1
                budget()
        details['distinct_record_window_unions'] = len(union_words)
        checkpoint('D: exact binary records and cyclic forward arrangement')

        arrangements = [(6, 2, 2, 2, 2, 2, 6, 2, 2, 2, 2, 2),
                        (6, 6, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2)]
        assert Counter(arrangements[0]) == Counter(arrangements[1])
        controls = []
        for q in (4, 8, 12):
            entries = []
            for s in arrangements:
                N, sigmas = shield(s, q)
                starts = [0]
                for e in s[:-1]:
                    starts.append(starts[-1]+e)
                bad = [p for p, e in zip(starts, s) if e >= 6]
                direct = sum(min((p-t)%sum(s) for p in bad) >= q for t in starts)
                assert N == direct
                entries.append({'eligible': N, 'sigmas': sigmas})
                counters['arrangement_checks'] += 1
            controls.append({'q': q, 'separated': entries[0], 'clustered': entries[1]})
        assert controls[1]['separated']['eligible'] != controls[1]['clustered']['eligible']
        details['abstract_arrangement_control'] = {
            'spacings': [list(s) for s in arrangements], 'total_length': sum(arrangements[0]),
            'rise_count': len(arrangements[0]), 'long_link_count': 2, 'tests': controls,
            'scope': 'abstract same-multiset control, not a mechanically legal or R1 witness'}
        checkpoint('E: forward arrangement cannot be replaced by counts')
    except BudgetStop as exc:
        status, failure = 'stopped', str(exc)
    except Exception as exc:
        status, failure = 'failed', repr(exc)
    result = {
        'status': status, 'failure': failure, 'python': platform.python_version(),
        'elapsed_seconds': round(time.monotonic()-started, 6),
        'source_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'limits': {'max_u': args.max_u, 'profile_max_u': args.profile_max_u,
                   'max_q': args.max_q, 'seconds': args.seconds,
                   'profiles': 25000, 'dp_checks': 2000000, 'window_checks': 5000000},
        'counters': dict(sorted(counters.items())), 'checkpoints': checkpoints, 'details': details,
        'not_tested': ['full R1 feasibility', 'integer roots or cycle existence',
                       'asymptotic MA4 onset', 'independent semantic review'],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n', encoding='utf-8')
    print(json.dumps({'status': status, 'counters': result['counters'], 'failure': failure}), flush=True)
    if status == 'failed':
        raise SystemExit(1)


if __name__ == '__main__':
    main()
