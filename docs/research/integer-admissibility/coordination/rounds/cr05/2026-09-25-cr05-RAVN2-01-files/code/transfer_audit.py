#!/usr/bin/env python3
"""Exact CR05 RAVN2 checks; local paths are NOT periodic R1 witnesses."""
from __future__ import annotations
import argparse
from datetime import datetime
from fractions import Fraction
import hashlib
import json
from math import gcd
from pathlib import Path
import platform
import time
from zoneinfo import ZoneInfo


def valuation2(n: int) -> int:
    assert n > 0
    return (n & -n).bit_length() - 1


def erosion_audit() -> dict[str, int]:
    systems = comparisons = incidences = 0
    strict_nonanchor_control = False
    for u in range(3, 11):
        for mask in range(1, 1 << u):
            anchors = [t for t in range(u) if mask >> t & 1]
            if len(anchors) < 2:
                continue
            systems += 1
            for idx, p in enumerate(anchors):
                end = anchors[(idx+1) % len(anchors)]
                edges = {(p+k) % u for k in range((end-p) % u)}
                for q in range(1, u):
                    actual_hits = 0
                    for t in anchors:
                        actual = bool(edges & {(t+k) % u for k in range(q)})
                        proposed = (p-t) % u < q
                        assert actual == proposed, (u, anchors, p, end, q, t)
                        actual_hits += int(actual)
                        comparisons += 1
                    assert actual_hits <= q
                    incidences += 1
    # A long corridor supplies more than q arbitrary starts even at q=1.
    edges = {0, 1, 2, 3}
    hits = [t for t in range(6) if t in edges]
    assert len(hits) == 4 > 1
    strict_nonanchor_control = True
    return dict(anchor_systems=systems, pointwise_iff_checks=comparisons,
                corridor_scale_count_checks=incidences,
                arbitrary_start_counterexample_verified=strict_nonanchor_control)


def five_decoder_check(states: list[int], m: list[int], a: list[int], rises: tuple[int, ...]) -> list[dict]:
    rows = []
    for p, q in zip(rises, rises[1:]):
        r, s = states[p], states[q]
        d = q-p
        P, Q = 2*3**d, 2**(m[q]-m[p]+1)
        Cs = []
        for K in range(1, d):
            C = sum(2**(m[i]-m[p])*3**(q-1-i)*2**(1-int(p+1 <= i <= p+K))
                    for i in range(p, q))
            Cs.append(C)
        f = 3+a[p+1]-valuation2(9*r+5)
        assert f == 0
        assert Q*s == P*r+Cs[0]
        pre = (2**(1+a[q-1])*s) % 9
        assert pre in (4, 7)
        next_f = 3+a[q+1]-valuation2(9*s+5)
        assert next_f == 0
        assert r % 4 == s % 4 == 3 and r % 3 and s % 3
        rows.append(dict(p=p, q=q, entrance=r, exit=s, K=1, P=P, Q=Q,
                         source_numerator=Cs[0], first_relative_height=f,
                         predecessor_mod9=pre, next_relative_height=next_f,
                         residual=Q*s-P*r-Cs[0]))
    return rows


def fixed_motif() -> dict:
    n, u = 24727, 15601
    count = 43
    rises = (1, 10, 17, 25, 34, 41)
    m = [t*n//u for t in range(count+1)]
    a = [m[t+1]-m[t]-1 for t in range(count)]
    L = [int(t in {p+1 for p in rises}) for t in range(count+1)]
    e = [1+a[t]+L[t]-L[t+1] for t in range(count)]
    assert min(e) >= 1
    assert [t for t in range(count) if L[t+1] > L[t]] == list(rises)
    j = [m[t]-L[t] for t in range(count+1)]
    E = sum(e)
    assert E == 68 == j[-1]
    C = sum(2**j[t]*3**(count-1-t) for t in range(count))
    C2, E2 = 0, 0
    prefix_C = [0]
    for power in e:
        C2 = 3*C2+2**E2
        E2 += power
        prefix_C.append(C2)
    assert C == C2 and E == E2
    modulus = 2**(E+1)
    r0 = ((2**E-C)*pow(3**count, -1, modulus)) % modulus
    assert r0 > 0 and r0 % 2 == 1
    roots = [r0+offset*modulus for offset in range(3) if (r0+offset*modulus) % 3]
    root = roots[0]
    period = 3*modulus
    certificates = []
    for k in range(4):
        x = root+k*period
        states = [x]
        physical = [x]
        for t, power in enumerate(e):
            X = states[-1]
            assert valuation2(3*X+1) == power
            Y = (3*X+1)//2**power
            assert Y > 0 and Y % 2 == 1 and Y % 3
            states.append(Y)
            for bit in [1]+[0]*(power-1):
                Z = physical[-1]
                assert Z % 2 == bit
                physical.append((3*Z+1)//2 if bit else Z//2)
            assert physical[-1] == Y
        assert len(set(states)) == len(states)
        assert len(set(physical)) == len(physical)
        assert states[-1] == (3**count*x+C)//2**E
        decoder = five_decoder_check(states, m, a, rises)
        certificates.append(dict(k=k, root=x, last_state=states[-1],
                                 odd_states=states, physical_states=physical,
                                 decoder=decoder, closes_locally=states[-1] == x))
    # Exact affine collision roots for all 69 physical positions.
    bits = ''.join('1'+'0'*(power-1) for power in e)
    slopes, shifts = [Fraction(1)], [Fraction(0)]
    for bit in bits:
        multiplier = 3 if bit == '1' else 1
        slopes.append(multiplier*slopes[-1]/2)
        shifts.append((multiplier*shifts[-1]+int(bit))/2)
    equality_roots = []
    for i in range(E+1):
        for k in range(i+1, E+1):
            assert slopes[i] != slopes[k]
            equality_roots.append((shifts[k]-shifts[i])/(slopes[i]-slopes[k]))
    max_collision_root = max(equality_roots)
    assert Fraction(root) > max_collision_root
    # Global necessary root gate, computed by Horner recurrence.
    numerator = 0
    for t in range(u):
        numerator = 3*numerator+2**(t*n//u)
    D = 2**n-3**u
    assert gcd(n, u) == 1 and D > 1
    root_cap = numerator//D
    assert root_cap == 206178386
    assert root > root_cap and root > 2**30
    return dict(scope='One legal finite odd-to-odd path; NOT a periodic/full R1 witness',
                slope=f'{n}/{u}', odd_edges=count, physical_edges=E,
                rises=list(rises), mechanical_m=m, heights=L, exponents=e,
                parity_word=bits, affine_numerator=C,
                root_residue_modulus=modulus, least_positive_odd_terminal_residue=r0,
                selected_root=root, unit_preserving_progression=period,
                all_roots_in_progression_have_prescribed_exact_valuations=True,
                max_physical_collision_root=str(max_collision_root),
                all_nonnegative_progression_terms_have_distinct_physical_states=True,
                finite_progression_terms_checked=len(certificates),
                certificates=certificates,
                global_comparison=dict(n=n, u=u, mechanical_root_floor=root_cap,
                    selected_root_exceeds_full_R1_bound=True,
                    first_certified_failed_global_gate='x <= m_mech',
                    periodic_green_and_remaining_global_gates_not_certified=True))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    started = datetime.now(ZoneInfo('America/Los_Angeles')).isoformat()
    clock = time.monotonic()
    result = dict(status='complete', started=started, python=platform.python_version(),
                  source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  erosion=erosion_audit(), motif=fixed_motif(), failed_assertions=0)
    result['completed'] = datetime.now(ZoneInfo('America/Los_Angeles')).isoformat()
    result['elapsed_seconds'] = round(time.monotonic()-clock, 3)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(dict(status=result['status'], erosion=result['erosion'],
         root=result['motif']['selected_root'], period=result['motif']['unit_preserving_progression'],
         numerator=result['motif']['affine_numerator'], collision_root=result['motif']['max_physical_collision_root'],
         failed_assertions=result['failed_assertions'], elapsed_seconds=result['elapsed_seconds']), indent=2))


if __name__ == '__main__':
    main()
