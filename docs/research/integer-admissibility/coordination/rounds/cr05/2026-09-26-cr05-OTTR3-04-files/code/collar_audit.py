#!/usr/bin/env python3
"""Exact bounded OTTR3/04 audit. Local controls are not periodic R1 witnesses."""
from __future__ import annotations
import argparse
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path
import json
import platform
import sys
import time


def valuation(x: int, prime: int) -> int:
    if x == 0:
        raise ValueError("valuation of zero is not finite")
    x = abs(x)
    out = 0
    while x % prime == 0:
        x //= prime
        out += 1
    return out


def mechanical(n: int, u: int, t: int) -> int:
    return (t + 1) * n // u - t * n // u - 1


def plateau_data(n: int, u: int, p: int, d: int) -> tuple[int, int, list[int]]:
    """Q*s=P*r+C[K-1], K=1,...,d-1; no floats or atom-root replacement."""
    origin = p * n // u
    weights = [2 ** ((p + i) * n // u - origin) * 3 ** (d - 1 - i)
               for i in range(d)]
    first = sum(w * (1 if i == 1 else 2) for i, w in enumerate(weights))
    c = [first]
    for k in range(2, d):
        c.append(c[-1] - weights[k])
    return 2 * 3 ** d, 2 ** (((p + d) * n // u - origin) + 1), c


def core_rows():
    for u in range(3, 101):
        for n in range(u + 1, 2 * u):
            if gcd(n, u) == 1 and 2 ** n - 3 ** u > 1 and 3 * n < 5 * u:
                yield n, u


def geometry_audit() -> dict:
    out = dict(rows=0, phases=0, width_tests=0, seam_width_tests=0, maximum_burst=0)
    for n, u in core_rows():
        out['rows'] += 1
        a = [mechanical(n, u, t) for t in range(2 * u + 10)]
        for p in range(u):
            out['phases'] += 1
            assert sum(a[p:p + 3]) <= 2
            if a[p] != 1:
                continue
            k = 0
            while k < 4 and a[p + 2 * k + 1] == 0 and a[p + 2 * k + 2] == 1:
                k += 1
            assert k <= 3, (n, u, p, k)
            out['maximum_burst'] = max(out['maximum_burst'], k)
            for d in range(2, min(24, u - 1) + 1):
                if a[p + d] != 1:
                    continue
                _, qden, c = plateau_data(n, u, p, d)
                width_num = c[0] - c[-1]
                if d == 2:
                    assert width_num == 0
                else:
                    assert 0 <= 3 * width_num < (d - 2) * qden
                out['width_tests'] += 1
                out['seam_width_tests'] += int(p + d >= u)
    return out


def collar_audit() -> dict:
    out = dict(inputs=0, tested_bursts=0, legal_bursts=0, valuation_identities=0)
    for r in range(3, 65536, 4):
        if r % 3 == 0:
            continue
        out['inputs'] += 1
        for k in (1, 2, 3):
            out['tested_bursts'] += 1
            x, ok = r, True
            for _ in range(k):
                t = 3 * x + 1
                if valuation(t, 2) != 1:
                    ok = False
                    break
                high = t // 2
                t = 3 * high + 1
                if valuation(t, 2) != 2:
                    ok = False
                    break
                x = t // 4
                if x % 4 != 3 or x % 3 == 0:
                    ok = False
                    break
            residue = (r + 5) % (2 ** (3 * k + 2)) == 0
            assert ok == residue, (r, k, ok, residue)
            if ok:
                out['legal_bursts'] += 1
                assert 8 ** k * (x + 5) == 9 ** k * (r + 5)
                assert (x + 5) % (4 * 9 ** k) == 0
                assert valuation(x + 5, 2) == valuation(r + 5, 2) - 3 * k
                assert valuation(x + 5, 3) == valuation(r + 5, 3) + 2 * k
                out['valuation_identities'] += 2
    return out


def local_endpoints(n: int, u: int, p: int, d: int, r: int,
                    data: tuple[int, int, list[int]]) -> list[dict]:
    mult, den, c = data
    f = 3 + mechanical(n, u, p + 1) - valuation(9 * r + 5, 2)
    ks = [1] if f == 0 else list(range(2, d)) if f == 1 else []
    if not ks:
        return []
    low = max(1, -(-(mult * r + min(c[k - 1] for k in ks)) // den))
    high = (mult * r + max(c[k - 1] for k in ks)) // den
    first = low + (3 - low) % 4
    kept = []
    for s in range(first, high + 1, 4):
        if s % 3 == 0:
            continue
        filt = [k for k in ks if (2 ** (1 + mechanical(n, u, p + d - 1)
                                     + int(k == d - 1)) * s) % 9 in (4, 7)]
        if not filt:
            continue
        target = den * s - mult * r
        lower, upper = min(c[k - 1] for k in filt), max(c[k - 1] for k in filt)
        if lower <= target <= upper:
            data_out = dict(s=s, K=filt, centered_transfer=target,
                            deterministic=target in [c[k - 1] for k in filt])
            if lower < upper:
                data_out['weight_on_smallest_K'] = str(Fraction(target - lower, upper - lower))
                data_out['extreme_K'] = [min(filt), max(filt)]
            kept.append(data_out)
    return kept


def local_audit() -> dict:
    n, u = 65, 41
    out = dict(row=[n, u], position_pairs=0, input_cases=0, baseline_endpoints=0,
               collar_tests=0, nonempty_before=0, emptied_by_collar=0,
               singleton_after=0, maximum_baseline_count=0, maximum_after=0,
               local_only=True, examples=[])
    example_types = set()
    for p in range(1, u):
        if mechanical(n, u, p) != 1:
            continue
        for q in range(p + 2, u - 2):
            if mechanical(n, u, q) != 1:
                continue
            ks = [k for k in (1, 2, 3) if q + 2 * k < u
                  and all(mechanical(n, u, q + 2 * j) == 1 for j in range(k + 1))]
            if not ks:
                continue
            d = q - p
            out['position_pairs'] += 1
            data = plateau_data(n, u, p, d)
            for r in range(3, 4096, 4):
                if r % 3 == 0:
                    continue
                out['input_cases'] += 1
                old = local_endpoints(n, u, p, d, r, data)
                out['baseline_endpoints'] += len(old)
                out['maximum_baseline_count'] = max(out['maximum_baseline_count'], len(old))
                for k in ks:
                    out['collar_tests'] += 1
                    out['nonempty_before'] += bool(old)
                    modulus = 2 ** (3 * k + 2)
                    new = [e for e in old if (e['s'] + 5) % modulus == 0]
                    cap = max(1, -(-(d - 2) // (3 * modulus)))
                    assert len(new) <= cap, (p, q, r, k, old, new)
                    out['maximum_after'] = max(out['maximum_after'], len(new))
                    out['emptied_by_collar'] += bool(old) and not new
                    out['singleton_after'] += len(new) == 1
                    typ = None
                    if len(old) >= 2 and not new:
                        typ = 'multiple_outer_endpoints_deleted'
                    elif len(old) >= 2 and len(new) == 1 and not new[0]['deterministic']:
                        typ = 'multiple_to_singleton_with_mixed_source'
                    if typ and typ not in example_types:
                        example_types.add(typ)
                        out['examples'].append(dict(type=typ, p=p, q=q, d=d, r=r, k=k,
                                                   before=old, after=new,
                                                   P=data[0], Q=data[1], C=data[2]))
    return out


def feasible_context(word: tuple[int, ...]):
    sums = [0]
    for a in word:
        sums.append(sums[-1] + a)
    lower, upper = Fraction(4, 7), Fraction(2, 3)
    for i in range(len(sums)):
        for j in range(i + 1, len(sums)):
            lower = max(lower, Fraction(sums[j] - sums[i] - 1, j - i))
            upper = min(upper, Fraction(sums[j] - sums[i] + 1, j - i))
    return (lower, upper) if lower < upper else None


def reset_audit() -> dict:
    rows = []
    for d in (3, 4, 5):
        for middle in product((0, 1), repeat=d - 1):
            a = (1, *middle, 1)
            interval = feasible_context(a)
            if interval is None:
                continue
            for k in range(1, d):
                heights = [0] + [1] * k + [0] * (d - k)
                exponent = [1 + a[i] + heights[i] - heights[i + 1] for i in range(d)]
                c, total = 0, 0
                for e in exponent:
                    assert e >= 1
                    c = 3 * c + 2 ** total
                    total += e
                b = c + 5 * 2 ** total - 5 * 3 ** d
                rows.append(dict(d=d, context=''.join(map(str, a)), K=k,
                                 alpha_interval=list(map(str, interval)), exponents=exponent,
                                 E=total, C=c, B=b, v3_B=None if b == 0 else valuation(b, 3)))
    values = [r['v3_B'] for r in rows if r['v3_B'] is not None]
    return dict(outer_alpha_interval=['4/7', '2/3'], cases=len(rows),
                nonzero=all(r['B'] != 0 for r in rows),
                maximum_finite_v3=max(values), table=rows)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    start = time.monotonic()
    result = dict(scope='Bounded author audit; local endpoints are not periodic R1 witnesses',
                  python=sys.version.split()[0], platform=platform.system())
    for name, fn in [('geometry', geometry_audit), ('collars', collar_audit),
                     ('local_interface', local_audit), ('short_reset', reset_audit)]:
        result[name] = fn()
        summary = {k: v for k, v in result[name].items() if k not in ('examples', 'table')}
        print(name.upper(), json.dumps(summary, sort_keys=True), flush=True)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    result['all_assertions_passed'] = True
    result['elapsed_seconds'] = round(time.monotonic() - start, 6)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    print('PASS', result['elapsed_seconds'], flush=True)


if __name__ == '__main__':
    main()
