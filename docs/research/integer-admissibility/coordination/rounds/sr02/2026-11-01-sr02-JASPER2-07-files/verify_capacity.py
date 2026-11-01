#!/usr/bin/env python3
"""One fixed, preregistered symbolic capacity panel; no native orbit updates."""
from __future__ import annotations
import hashlib
import itertools
import json
import math
from pathlib import Path
import platform
import resource
import time

ROOT = Path(__file__).resolve().parent

def digest(value: int) -> str:
    return hashlib.sha256(str(value).encode('ascii')).hexdigest()

def ceil_div(a: int, b: int) -> int:
    assert b > 0
    return -(-a // b)

def rho_of(bits: tuple[int, ...]) -> int:
    value = 0
    for j, b in enumerate(bits):
        if b:
            value = 3 * value + (1 << j)
    return value

def extrema(h: int, a: int) -> tuple[int, int]:
    return (3**a - 2**a,
            3**(a-1) + 2**(h-a+1) * (3**(a-1) - 2**(a-1)))

def odd_units_through(v: int) -> int:
    return sum(max(0, (v-r)//6 + 1) for r in (1, 5))

def envelope(m: int, upper: int, h: int) -> int:
    width = upper - m + 1
    modulus = 1 << h
    slots = ceil_div(width, modulus)
    total = 0
    for a in range(1, h+1):
        low_rho, high_rho = extrema(h, a)
        low = max(m, ceil_div(3**a * m + low_rho, modulus))
        high = (3**a * upper + high_rho) // modulus
        image_count = max(0, high - low + 1)
        source_count = math.comb(h-1, a-1) * slots
        total += min(source_count, image_count)
    return total

def main() -> None:
    resource.setrlimit(resource.RLIMIT_CPU, (20, 20))
    resource.setrlimit(resource.RLIMIT_AS, (256*1024**2, 256*1024**2))
    started = time.monotonic()
    symbolic_count = 0
    for h in range(1, 9):
        by_weight: dict[int, list[int]] = {}
        for tail in itertools.product((0, 1), repeat=h-1):
            word = (1,) + tail
            by_weight.setdefault(sum(word), []).append(rho_of(word))
            symbolic_count += 1
        for a, values in by_weight.items():
            assert len(values) == math.comb(h-1, a-1)
            assert (min(values), max(values)) == extrema(h, a)
    assert symbolic_count == 255
    n, u = 10456, 6597
    two_n, three_u = 1 << n, 3**u
    D = two_n - three_u
    assert D > 0
    H0 = ceil_div(u * two_n, 3 * D)
    cases: list[dict] = []
    group_evaluations = 0
    minima = [607, 2111, 68059, 933143, 960407]
    for m in minima:
        assert m % 2 == 1 and m % 3 != 0
        thresholds = [('width64', m+63), ('width1024', m+1023),
                      ('width65536', m+65535), ('H0', H0),
                      ('2H0', 2*H0), ('4H0', 4*H0)]
        for label, upper in thresholds:
            assert upper > m
            clocks = [envelope(m, upper, h) for h in range(1, 65)]
            group_evaluations += sum(range(1, 65))
            best = min(clocks)
            units = odd_units_through(upper) - odd_units_through(m-1)
            cap = min(u, units, best)
            num = 3*m*(upper+1)*D - u*m*two_n
            den = (upper+1-m)*two_n
            lower = max(0, num//den + 1)
            case = dict(m=m, threshold_label=label, upper=upper,
                        width=upper-m+1, capacities_h1_through_h64=clocks,
                        best_raw_capacity=best,
                        minimizing_clocks=[h for h, v in enumerate(clocks, 1) if v == best],
                        odd_three_unit_count=units, total_odd_count=u,
                        licensed_capacity=cap, required_count=lower,
                        demand_rational_floor=num//den,
                        demand_numerator_sha256=digest(num),
                        demand_denominator_sha256=digest(den),
                        raw_capacity_improves_eligible_count=best < units,
                        binds=lower > cap)
            cases.append(case)
            print(f"m={m:6d} {label:10s} H={upper:8d} "
                  f"demand>={lower:5d} cap<={cap:5d} "
                  f"raw={best:9d} clock={case['minimizing_clocks']} "
                  f"{'BINDS' if case['binds'] else 'NONBINDING'}")
    assert len(cases) == 30 and group_evaluations == 62400
    receipt = dict(status='PASS_AUTHOR_FINITE_ENVELOPE_PANEL',
                   scope='30 declared symbolic envelope cases; no orbit/root census',
                   python=platform.python_version(),
                   source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                   n=n, u=u, D_sha256=digest(D), two_n_sha256=digest(two_n),
                   H0=H0, symbolic_words=symbolic_count,
                   envelope_group_evaluations=group_evaluations,
                   native_trajectory_updates=0, binding_cases=sum(c['binds'] for c in cases),
                   elapsed_seconds=round(time.monotonic()-started, 6), cases=cases)
    (ROOT/'capacity-receipt.json').write_text(json.dumps(receipt, indent=2)+'\n')
    summary = {k: v for k, v in receipt.items() if k != 'cases'}
    summary['cases'] = [{k:v for k,v in c.items()
                         if k not in {'capacities_h1_through_h64',
                                      'demand_numerator_sha256','demand_denominator_sha256'}}
                        for c in cases]
    (ROOT/'summary.json').write_text(json.dumps(summary, indent=2)+'\n')
    print(json.dumps({k:v for k,v in receipt.items() if k != 'cases'}, indent=2))

if __name__ == '__main__':
    try:
        main()
    except BaseException as exc:
        (ROOT/'failure.json').write_text(json.dumps({'error':type(exc).__name__,
                                                    'message':str(exc)}, indent=2)+'\n')
        raise
