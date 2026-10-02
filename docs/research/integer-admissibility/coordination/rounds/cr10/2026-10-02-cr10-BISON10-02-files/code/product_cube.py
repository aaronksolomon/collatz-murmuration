#!/usr/bin/env python3
"""Preregistered R2: prime-valuation boxes for the fixed R1 binary selection cube."""
from __future__ import annotations
import argparse
import hashlib
import json
import math
import time
from pathlib import Path

INPUT_SHA = '7ef43976fef4f9418defa3b395e38a8b7d7cb1fc54f167af3f571c2f15d5c960'
ROOT, U, Z = 171816095, 15601, 9126


class Budget:
    def __init__(self) -> None:
        self.start = time.monotonic()
        self.records = 0
        self.divisions = 0

    def check(self) -> None:
        if time.monotonic() - self.start >= 10:
            raise RuntimeError('wall cap')
        if self.records > 65000 or self.divisions > 5000000:
            raise RuntimeError('work cap')

    def divisible(self, n: int, d: int) -> bool:
        self.divisions += 1
        if self.divisions % 1024 == 0:
            self.check()
        return n % d == 0


def factor(n: int, budget: Budget) -> dict[int, int]:
    result: dict[int, int] = {}
    original = n
    d = 2
    while d * d <= n:
        while budget.divisible(n, d):
            result[d] = result.get(d, 0) + 1
            n //= d
        d = 3 if d == 2 else d + 2
    if n > 1:
        result[n] = result.get(n, 0) + 1
    assert math.prod(p ** e for p, e in result.items()) == original
    return result


def valuation(n: int, p: int, budget: Budget) -> int:
    e = 0
    while budget.divisible(n, p):
        n //= p
        e += 1
    return e


def atomic_write(path: Path, value: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix('.tmp')
    temp.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')
    temp.replace(path)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    budget = Budget()
    report = {'object': 'TF/R0 fixed R1 binary-choice cube', 'run': 'R2',
              'status': 'working', 'input_sha256': INPUT_SHA,
              'omitted': ['cross-window collision constraints in mixed selections',
                          'all primes not dividing the common root or its successor',
                          'all other anchors outside this fixed binary-choice cube']}
    try:
        raw = args.input.read_bytes()
        if hashlib.sha256(raw).hexdigest() != INPUT_SHA:
            raise ValueError('input hash mismatch')
        data = json.loads(raw)
        low, high = data['minus'], data['plus']
        if len(low) != U or len(high) != U or low[0] != ROOT or high[0] != ROOT:
            raise ValueError('wrong anchor arrays or root')
        if not all(isinstance(x, int) and 0 < x < (1 << 32) for x in low + high):
            raise ValueError('input integer bounds')
        a = [((t + 1) * Z) // U - (t * Z) // U for t in range(U)]
        eligible = [t for t in range(1, U) if a[t - 1] == 1]
        heights = [0] * U
        for i, t in enumerate(eligible):
            heights[t] = int(i % 2 == 0)
        exponents = [a[t] + heights[t] - heights[(t + 1) % U] + 1 for t in range(U)]
        root_image, remainder = divmod(3 * ROOT + 1, 1 << exponents[0])
        assert remainder == 0 and root_image % 2 == 1
        root_factors, image_factors = factor(ROOT, budget), factor(root_image, budget)
        primes = sorted(root_factors.keys() | image_factors.keys())
        # Pure arithmetic controls, not Collatz examples: a product permutation
        # must pass; an unavoidable denominator prime must reject.
        for p in (5, 7):
            total = sum(valuation(y, p, budget) - valuation(x, p, budget)
                        for x, y in ((5, 7), (7, 5)))
            assert total == 0
        bad = [valuation(y, 5, budget) - valuation(5, 5, budget) for y in (7, 11)]
        assert max(bad) == -1
        report.update(root=ROOT, root_successor=root_image, root_factors=root_factors,
                      root_successor_factors=image_factors, tested_primes=primes,
                      controls={'product_permutation_passed': True,
                                'unavoidable_prime_rejected': True})
        stats = {p: {'minimum_sum': 0, 'maximum_sum': 0,
                     'all_minus_sum': 0, 'all_plus_sum': 0,
                     'phases_where_choices_differ': 0} for p in primes}
        for t in range(U):
            values = [low[t], high[t]]
            for x in (low[t], high[t]):
                y, rem = divmod(3 * x + 1, 1 << exponents[t])
                if rem or y % 2 == 0:
                    raise ValueError(f'wrong gap at phase {t}')
                values.append(y)
            budget.records += 4
            val = [{p: valuation(x, p, budget) for p in primes} for x in values]
            for p in primes:
                dl, dh = val[2][p] - val[0][p], val[3][p] - val[1][p]
                s = stats[p]
                s['minimum_sum'] += min(dl, dh)
                s['maximum_sum'] += max(dl, dh)
                s['all_minus_sum'] += dl
                s['all_plus_sum'] += dh
                s['phases_where_choices_differ'] += int(dl != dh)
            if (t + 1) % 1024 == 0:
                budget.check()
                atomic_write(args.output.with_name('r2.checkpoint.json'),
                             {'status': 'working', 'processed_phases': t + 1,
                              'scalar_records': budget.records,
                              'divisibility_operations': budget.divisions})
        witnesses = [p for p, s in stats.items()
                     if s['minimum_sum'] > 0 or s['maximum_sum'] < 0]
        report.update(status='complete', scalar_records=budget.records,
                      prime_intervals=stats, obstruction_primes=witnesses,
                      cube_product_equality_ruled_out=bool(witnesses),
                      surviving_box_is_not_attainment=(not witnesses),
                      processed_phases=U)
    except Exception as error:
        report.update(status='incomplete', error_type=type(error).__name__, error=str(error))
    finally:
        report.update(scalar_records=budget.records,
                      divisibility_operations=budget.divisions,
                      elapsed_seconds=time.monotonic() - budget.start)
        atomic_write(args.output, report)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report['status'] == 'complete' else 2


if __name__ == '__main__':
    raise SystemExit(main())
