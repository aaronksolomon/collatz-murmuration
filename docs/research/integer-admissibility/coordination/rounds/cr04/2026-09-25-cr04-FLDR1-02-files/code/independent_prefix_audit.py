#!/usr/bin/env python3
"""Independent exact verification of TIGR2 TC/TP4 and the TP5 example.

No TIGR2 code or precomputed coefficient table is imported. This program checks
an OUTER necessary prefix test of R1, not integer trajectories at hidden cells.
"""
from __future__ import annotations

import argparse
from datetime import datetime
from fractions import Fraction
import hashlib
import json
from math import gcd
from pathlib import Path
import time
from zoneinfo import ZoneInfo

RISES = (1, 10, 17, 25, 34, 41)
SLOPE = Fraction(317, 200)
PERIOD = 3 * (1 << 20)
ROOT_CEILING = 1 << 30
MAX_LIFTED = 1_100_000


def valuation_two(n: int) -> int:
    if n <= 0:
        raise ValueError("The valuation argument must be positive")
    return (n & -n).bit_length() - 1


def build_template(p: int, q: int, m: list[int], a: list[int]) -> dict:
    assert a[p] == a[q] == 1
    d = q - p
    constants = []
    for k in range(1, d):
        total = 0
        for i in range(p, q):
            height = int(p + 1 <= i <= p + k)
            total += (1 << (m[i] - m[p])) * 3 ** (q - 1 - i) * (1 << (1 - height))
        constants.append(total)
    assert all(x > y for x, y in zip(constants, constants[1:]))
    template = dict(p=p, q=q, d=d, P=2 * 3**d, Q=1 << (m[q] - m[p] + 1),
                    C=constants, first_a=a[p + 1], next_a=a[q + 1], last_a=a[q - 1])
    assert constants[1] - constants[-1] < 2 * template['Q']
    return template


def next_rise_state(r: int, t: dict) -> int | None:
    """Test one common K interval, using directly generated integer coefficients."""
    if r <= 0 or r % 4 != 3 or r % 3 == 0:
        return None
    first_height = 3 + t['first_a'] - valuation_two(9 * r + 5)
    if first_height == 0:
        lo = hi = 1
    elif first_height == 1:
        lo, hi = 2, t['d'] - 1
    else:
        return None
    c, denominator = t['C'], t['Q']
    base = t['P'] * r
    lower_numerator = base + c[hi - 1]
    upper_numerator = base + c[lo - 1]
    ceil_lower = (lower_numerator + denominator - 1) // denominator
    s = ceil_lower + (3 - ceil_lower) % 4
    if s <= 0 or s * denominator > upper_numerator:
        return None
    last_heights = [h for h in (0, 1)
                    if (s * (1 << (1 + t['last_a'] + h))) % 9 in (4, 7)]
    assert len(last_heights) <= 1
    if not last_heights:
        return None
    if last_heights[0] == 1:
        lo = max(lo, t['d'] - 1)
        hi = min(hi, t['d'] - 1)
    else:
        hi = min(hi, t['d'] - 2)
    if lo > hi:
        return None
    if not base + c[hi - 1] <= s * denominator <= base + c[lo - 1]:
        return None
    next_height = 3 + t['next_a'] - valuation_two(9 * s + 5)
    return s if next_height in (0, 1) else None


def check_row(n: int, u: int, lower: Fraction, upper: Fraction) -> dict:
    three_u = 3**u
    determinant = (1 << n) - three_u
    rho = 0
    for t in range(u):
        rho = 3 * rho + (1 << (n * t // u))
    root_floor = rho // determinant
    actual_rises = [next(t for t in (8 * j + 1, 8 * j + 2)
                         if ((t + 1) * n // u) - (t * n // u) - 1 == 1)
                    for j in range(6)]
    core = 0 < n - u < u and gcd(n, u) == 1 and determinant > 1
    sg3 = core and u >= 1024 and 5 * n < 8 * u and determinant * u <= three_u
    cell = lower <= Fraction(n, u) < upper
    assert core and sg3 and cell and tuple(actual_rises) == RISES
    assert root_floor == 206178386 and root_floor < ROOT_CEILING
    rise_count = (u - 9) // 8
    return dict(n=n, u=u, core_verified=core, sg3_hypotheses_verified=sg3,
                prefix_cell_verified=cell, first_sg3_rises=actual_rises,
                floor_mechanical_root=root_floor, rise_count=rise_count,
                active_corridor_count=3 * ((rise_count - 1) // 3),
                all_sg3_record_roots_below_certified_ceiling=True)


def audit() -> dict:
    start = datetime.now(ZoneInfo('America/Los_Angeles')).isoformat()
    clock = time.monotonic()
    assert (1 << 317) > 3**200 and SLOPE < Fraction(65, 41)
    m = [i * SLOPE.numerator // SLOPE.denominator for i in range(44)]
    a = [m[i + 1] - m[i] - 1 for i in range(43)]
    templates = [build_template(p, q, m, a) for p, q in zip(RISES, RISES[1:])]
    lower = max(Fraction(m[i], i) for i in range(1, 44))
    upper = min(Fraction(m[i] + 1, i) for i in range(1, 44))
    assert lower == Fraction(19, 12) and upper == Fraction(65, 41)
    assert (1 << 19) < 3**12
    delta_entrance = 3 * PERIOD // 2
    assert PERIOD % 24 == 0 and delta_entrance % (1 << 5) == 0
    t0 = templates[0]
    assert t0['P'] * delta_entrance % t0['Q'] == 0
    increment = t0['P'] * delta_entrance // t0['Q']
    assert increment == 5668704 and increment % (32 * 9) == 0

    residues = []
    inputs = 0
    for residue in (7, 23):
        for root in range(residue, PERIOD + 1, 24):
            inputs += 1
            endpoint = next_rise_state((3 * root + 1) // 2, t0)
            if endpoint is not None:
                residues.append((root, endpoint))
    residues.sort()
    assert inputs == 262144 and len(residues) == 2952
    counts = [0] * 5
    late_stage_roots = []
    survivors = []
    for representative, first_endpoint in residues:
        for k in range(1 + (ROOT_CEILING - representative) // PERIOD):
            root = representative + k * PERIOD
            endpoint = first_endpoint + k * increment
            counts[0] += 1
            assert counts[0] <= MAX_LIFTED
            for stage in range(1, 5):
                endpoint = next_rise_state(endpoint, templates[stage])
                if endpoint is None:
                    break
                counts[stage] += 1
                if stage == 3:
                    late_stage_roots.append(dict(root=root, state_at_rise34=endpoint))
            else:
                survivors.append(root)
    assert counts == [1007616, 10848, 214, 5, 0], counts
    assert not survivors
    row = check_row(24727, 15601, lower, upper)
    return dict(status='independently_verified_empty_prefix', started=start,
                completed=datetime.now(ZoneInfo('America/Los_Angeles')).isoformat(),
                elapsed_seconds=round(time.monotonic() - clock, 3),
                implementation='independent integer Green coefficients and common-K interval test; no TIGR2 imports',
                code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                scope='TP4 terminal-free initial prefix, arbitrary heights elsewhere; not every row record',
                representative_slope=str(SLOPE), mechanical_m=m,
                slope_cell=dict(lower_inclusive=str(lower), upper_exclusive=str(upper)),
                rise_positions=list(RISES), templates=templates, root_classes=[7, 23],
                root_modulus=24, root_ceiling=ROOT_CEILING, first_period=PERIOD,
                period_endpoint_increment=increment, first_period_inputs=inputs,
                first_period_accepted=len(residues),
                first_period_residues_sha256=hashlib.sha256(json.dumps(residues,separators=(',', ':')).encode()).hexdigest(),
                stage_survivor_counts=counts, stage4_surviving_roots=late_stage_roots,
                final_survivor_count=len(survivors), row_calibration=row,
                failed_assertions=0, tested_larger_TP1_TP3_ceiling=False)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = audit()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({k: result[k] for k in ('status', 'elapsed_seconds', 'first_period_inputs',
          'first_period_accepted', 'stage_survivor_counts', 'first_period_residues_sha256',
          'row_calibration', 'failed_assertions')}, indent=2))


if __name__ == '__main__':
    main()
