#!/usr/bin/env python3
"""Bounded exact audit of CR04 BEAR2/01; standard library only."""
from __future__ import annotations
import argparse
from collections import Counter, defaultdict
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import platform
import time


def legal_profiles(a: tuple[int, ...]):
    u = len(a)
    current = [0] * u
    def visit(t: int):
        if t == u:
            yield tuple(current)
            return
        for h in range(current[t-1] + a[t-1] + 1):
            current[t] = h
            yield from visit(t+1)
    yield from visit(1)


def rotated(v: tuple, t: int, q: int) -> tuple:
    u = len(v)
    return tuple(v[(t+i) % u] for i in range(q))


def audit(args: argparse.Namespace) -> dict:
    started = time.monotonic()
    counts = Counter()
    rows = []
    report = {
        'status': 'running', 'parameters': vars(args).copy(),
        'python': platform.python_version(),
        'code_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'rows': rows,
    }
    report['parameters']['output'] = str(args.output)

    def guard():
        if counts['profiles'] > args.max_profiles:
            raise TimeoutError('registered profile limit')
        if counts['low_window_conditions'] > args.max_checks:
            raise TimeoutError('registered condition limit')
        if time.monotonic() - started > args.seconds:
            raise TimeoutError('registered elapsed-time limit')

    try:
        for u in range(2, args.max_u+1):
            for n in range(u+1, 2*u):
                D = 2**n - 3**u
                if math.gcd(n, u) != 1 or D <= 1:
                    continue
                guard()
                before = counts.copy()
                m = tuple(t*n//u for t in range(u+1))
                a = tuple(m[t+1]-m[t]-1 for t in range(u))
                mechanical = Fraction(sum(2**m[t]*3**(u-1-t) for t in range(u)), D)
                Lambda = Fraction(2**n, 3**u)
                # Each entry is [context bound, union of low-start gap words].
                unions: dict[tuple, list] = {}
                record_keys = set()
                for L in legal_profiles(a):
                    counts['profiles'] += 1
                    guard()
                    H = max(L)
                    s = tuple(int(L[(t+1)%u] == L[t]+1) for t in range(u))
                    d = tuple(max(0, L[t]-L[(t+1)%u]) for t in range(u))
                    g = tuple(a[t]-s[t]+d[t] for t in range(u))
                    assert sum(g) == n-u and min(g) >= 0
                    assert all(g[t] == a[t]+L[t]-L[(t+1)%u] for t in range(u))
                    j = tuple(m[t]-L[t] for t in range(u))
                    assert j[0] == 0 and all(j[t+1] > j[t] for t in range(u-1))
                    numerator = sum(2**j[t]*3**(u-1-t) for t in range(u))
                    root = Fraction(numerator, D)
                    X = root
                    for t in range(u):
                        assert 0 < X < 2**(L[t]+1)*mechanical
                        assert X < 2**(L[t]+1)*Lambda*root
                        counts['rational_state_ceiling_checks'] += 2
                        X = (3*X+1) / 2**(1+g[t])
                    assert X == root
                    is_zero = numerator % D == 0
                    counts['integer_zero_profiles'] += int(is_zero)
                    rises = tuple(t for t in range(u) if s[t])
                    A = sorted({0, 1, u-1, *rises, *(t+1 for t in rises)})
                    hist = tuple(L.count(h) for h in range(H+1))
                    record = (s, hist, tuple((t, L[t]) for t in A), g[-1])
                    record_keys.add(record)
                    pair = tuple(zip(a,s))
                    for q in range(1, u):
                        gap_words = [rotated(g,t,q) for t in range(u)]
                        contexts = {rotated(pair,t,q) for t in range(u)}
                        rise_hist = Counter(sum(v[1] for v in C) for C in contexts)
                        rmax = max(rise_hist)
                        ell = q*n//u-rmax
                        for t in range(u):
                            r = sum(s[(t+i)%u] for i in range(q))
                            drop = sum(d[(t+i)%u] for i in range(q))
                            assert drop == L[t]+r-L[(t+q)%u]
                            length = q+sum(gap_words[t])
                            assert length >= q*n//u-r >= ell
                            counts['cyclic_length_and_conservation_checks'] += 1
                        low_words: set[tuple] = set()
                        Nh = 0
                        for h in range(H+1):
                            low_words.update(gap_words[t] for t in range(u) if L[t] == h)
                            Nh += hist[h]
                            B = sum(p*math.comb(q+h,h+r) for r,p in rise_hist.items())
                            assert len(low_words) <= B
                            if h+2*rmax <= q:
                                assert B <= len(contexts)*math.comb(q+h,h+rmax)
                                counts['monotone_binomial_checks'] += 1
                            if ell >= 1 and 2**ell >= 2**(h+1)*mechanical:
                                counts['mechanical_threshold_cases'] += 1
                                if is_zero:
                                    assert Nh <= B
                            if ell >= 1 and 2**ell >= 2**(h+1)*Lambda*root:
                                counts['root_threshold_cases'] += 1
                                if is_zero:
                                    assert Nh <= B
                            key = (record, q, h)
                            if key not in unions:
                                unions[key] = [B, set()]
                            assert unions[key][0] == B
                            unions[key][1].update(low_words)
                            counts['low_window_conditions'] += 1
                    guard()
                for B, union in unions.values():
                    assert len(union) <= B
                    counts['whole_record_union_checks'] += 1
                counts['records'] += len(record_keys)
                row = {'n': n, 'u': u, 'D': D,
                       'counters': {k: counts[k]-before[k] for k in counts if counts[k]!=before[k]}}
                expected = math.comb(n,u)//n
                assert row['counters']['profiles'] == expected
                row['rational_catalan_profile_count'] = expected
                rows.append(row)
                print(json.dumps({'checkpoint': 'row-complete', **row}), flush=True)
        entropy = []
        lam = math.log2(3)
        for den in (8,16,80):
            alpha = 1/den
            hb = -alpha*math.log2(alpha)-(1-alpha)*math.log2(1-alpha)
            power = (lam-alpha)/hb
            for B in (2,4,14.3):
                entropy.append({'alpha': f'1/{den}', 'root_exponent_B': B,
                                'binary_entropy': hb,
                                'allocation_exponent': B*hb/(lam-alpha),
                                'required_context_exponent_beta1': 1-B*hb/(lam-alpha),
                                'root_floor_exponent_beta1': power})
        report['entropy_illustrations_not_proofs'] = entropy
        report['status'] = 'complete'
    except Exception as exc:
        report['status'] = 'partial-stop' if isinstance(exc, TimeoutError) else 'failed'
        report['failure'] = {'type': type(exc).__name__, 'message': str(exc),
                             'row': [locals().get('n'), locals().get('u')],
                             'profile': locals().get('L'),
                             'q': locals().get('q'), 'h': locals().get('h')}
        raise
    finally:
        report['counters'] = dict(counts)
        report['elapsed_seconds'] = round(time.monotonic()-started, 6)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, indent=2, sort_keys=True)+'\n', encoding='utf-8')
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-u', type=int, default=10)
    parser.add_argument('--max-profiles', type=int, default=25000)
    parser.add_argument('--max-checks', type=int, default=10000000)
    parser.add_argument('--seconds', type=float, default=40)
    parser.add_argument('--output', type=Path, default=Path('data/rise-context-audit.json'))
    args = parser.parse_args()
    if not 2 <= args.max_u <= 10 or args.max_profiles > 25000 or args.max_checks > 10000000 or args.seconds > 40:
        parser.error('requested domain exceeds the preregistered bounds')
    result = audit(args)
    print(json.dumps({'status': result['status'], 'counters': result['counters'],
                      'elapsed_seconds': result['elapsed_seconds']}), flush=True)


if __name__ == '__main__':
    main()
