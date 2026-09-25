#!/usr/bin/env python3
"""Bounded exact checks for CR04/WOLF2 local corridor factor/root bounds.

All predicates use integers/Fraction. This is author evidence, not independent
review and not a search for or claim of a positive nontrivial cycle.
"""
from __future__ import annotations
import argparse
from fractions import Fraction
import hashlib
import json
from math import gcd
from pathlib import Path
import platform
from datetime import datetime
from zoneinfo import ZoneInfo


def inc(n: int, u: int, t: int) -> int:
    return ((t + 1) * n) // u - (t * n) // u - 1


def mechanical_phase() -> dict:
    rows = factors = windows = 0
    for u in range(2, 33):
        for n in range(u + 1, 2 * u):
            if gcd(n, u) != 1 or 2**n <= 3**u + 1:
                continue
            rows += 1
            a = [inc(n, u, t) for t in range(u)]
            for q in range(1, u):
                words = {tuple(a[(t+i) % u] for i in range(q)) for t in range(u)}
                assert len(words) <= q + 1, (n, u, q, 'factor count')
                for w in words:
                    assert q + sum(w) >= (q*n)//u
                factors += len(words)
                windows += u
    return {'rows': rows, 'distinct_factors_checked': factors,
            'cyclic_windows': windows, 'failures': 0}


def compositions(n: int):
    for mask in range(1 << (n-1)):
        blocks, length = [], 1
        for i in range(n-1):
            if (mask >> i) & 1:
                blocks.append(length)
                length = 1
            else:
                length += 1
        yield blocks + [length]


def packing_phase() -> dict:
    count = tests = triggers = 0
    for d in range(1, 13):
        for blocks in compositions(d+1):
            count += 1
            for q in range(1, d+1):
                tests += 1
                if d > (len(blocks)+1)*q:
                    triggers += 1
                    assert sum(max(b-q, 0) for b in blocks) > q+1
    return {'compositions': count, 'tests': tests,
            'collision_triggers': triggers, 'failures': 0}


def odd_step(x: int) -> tuple[int, int]:
    v = 3*x + 1
    exponent = (v & -v).bit_length() - 1
    return v >> exponent, exponent - 1


def check_path(n: int, u: int, p: int, x: int, gaps: list[int],
               states: list[int]) -> int:
    """Check a prescribed distinct, nonincreasing actual odd-state path."""
    assert len(states) == len(gaps) + 1 and len(set(states)) == len(states)
    envelope = Fraction(x)
    falls = 0
    triggers = 0
    for d, g in enumerate(gaps, 1):
        a = inc(n, u, p+d-1)
        assert g >= a
        falls += (g > a)
        envelope = (3*envelope + 1) / (2**(1+a))
        assert states[d] <= envelope
        assert 3*states[d] < 6*x + 2*d
        q = (d-1)//(falls+2)
        if q >= 1:
            triggers += 1
            # d > (falls+2)q. Colliding flat windows require B > 2^floor(q*n/u).
            modulus = 2**((q*n)//u)
            assert 6*x + 2*d > 3*modulus, (n, u, p, x, d, falls, q)
    return triggers


def trajectory_phase() -> dict:
    rows = [(5,3), (8,5), (13,8), (27,17), (65,41)]
    starts = prefixes = triggers = rise_stops = repeat_stops = capped = 0
    max_depth = 0
    longest = None
    # Check incrementally to avoid repeated work and retain exact endpoints.
    for n, u in rows:
        for p in range(u):
            for x in range(1, 2048, 2):
                starts += 1
                current, seen = x, {x}
                envelope = Fraction(x)
                falls = 0
                for d in range(1, min(40,u-1)+1):
                    nxt, g = odd_step(current)
                    a = inc(n,u,p+d-1)
                    if g < a:
                        rise_stops += 1
                        break
                    if nxt in seen:
                        repeat_stops += 1
                        break
                    falls += (g > a)
                    seen.add(nxt)
                    envelope = (3*envelope+1)/(2**(1+a))
                    assert nxt <= envelope
                    assert 3*nxt < 6*x + 2*d
                    q = (d-1)//(falls+2)
                    if q >= 1:
                        triggers += 1
                        assert 6*x+2*d > 3*2**((q*n)//u)
                    prefixes += 1
                    current = nxt
                    if d > max_depth:
                        max_depth = d
                        longest = {'n':n, 'u':u, 'p':p, 'entrance':x, 'depth':d,
                                   'strict_falls':falls, 'endpoint':nxt}
                else:
                    capped += 1
    return {'entrances':starts, 'prefixes':prefixes, 'collision_bound_tests':triggers,
            'rise_stops':rise_stops, 'repeat_stops':repeat_stops,
            'horizon_stops':capped, 'longest':longest, 'failures':0}


def cylinder_phase() -> dict:
    controls = repeated = triggers = 0
    examples = []
    for n, u in [(65,41), (485,306)]:
        for p in [0,1,2,7,13]:
            for d in [8,16,32,64,128]:
                if d >= u:
                    continue
                schedules = [{}, {d//2:1}, {d//4:1,d//2:2,3*d//4:1}]
                for mode, drop in enumerate(schedules):
                    gaps = [inc(n,u,p+i)+drop.get(i,0) for i in range(d)]
                    length, rho = 0, 0
                    for g in gaps:
                        rho = 3*rho + 2**length
                        length += 1+g
                    modulus = 2**(length+1)
                    x = ((2**length-rho)*pow(3**d,-1,modulus)) % modulus
                    assert x > 0 and x % 2 == 1
                    states = [x]
                    for g in gaps:
                        nxt, actual_g = odd_step(states[-1])
                        assert actual_g == g
                        states.append(nxt)
                    controls += 1
                    if len(set(states)) != len(states):
                        repeated += 1
                        continue
                    triggers += check_path(n,u,p,x,gaps,states)
                    if p == 0 and d == 32:
                        examples.append({'n':n,'u':u,'mode':mode,'d':d,
                                         'entrance':str(x),'endpoint':str(states[-1])})
    return {'controls':controls, 'repeated_controls_excluded':repeated,
            'collision_bound_tests':triggers, 'examples':examples, 'failures':0}


def entropy_gate(N: int, R: int, k: int) -> bool:
    """N <= (2k+1) 2^(k EditEnt(R/N)), by an exact integer comparison."""
    if 3*R >= N:
        return N <= (2*k+1)*3**k
    # Raise to N and cancel N**N. The 0**0 convention is the continuous limit.
    return R**(2*R*k)*(N-2*R)**((N-2*R)*k) <= (2*k+1)**N*N**(N*(k-1))


def least_power_ceiling(x: Fraction) -> int:
    k = 1
    while 2**k < x:
        k += 1
    return k


def fixed_profile_phase() -> dict:
    n, u = 2024, 1277
    a = [inc(n,u,t) for t in range(u)]
    long_start = next(i for i in range(650,751) if a[i-1] == 1)
    starts = []
    for i in range(2,long_start-1):
        if a[i-1] == 1 and (not starts or i > starts[-1]+1):
            starts.append(i)
            if len(starts) == 147:
                break
    assert len(starts) == 147
    L = [0]*u
    for i in starts:
        L[i] = 1
    for i in range(long_start,long_start+490):
        L[i] = 1
    assert sum(L) == 637 and L[0] == L[1] == L[-1] == 0
    gaps = [a[t]+L[t]-L[(t+1)%u] for t in range(u)]
    assert min(gaps) >= 0 and gaps[-1] == 1
    R = sum(max(L[(t+1)%u]-L[t],0) for t in range(u))
    chi = sum(L[t] != L[(t+1)%u] for t in range(u))
    assert (R,chi) == (148,296)
    D = 2**n - 3**u
    rho_mech = sum(2**((t*n)//u)*3**(u-1-t) for t in range(u))
    mech = Fraction(rho_mech,D)
    b = least_power_ceiling(3*mech+Fraction(1,2))
    ell_H = least_power_ceiling(6*mech+Fraction(1,2))
    N = []
    for h in [0,1]:
        count = 0
        for t,g in enumerate(gaps):
            count += (L[t] <= h)
            count += sum(L[t]+1-k <= h for k in range(1,g+1))
        assert count == sum(1+a[(t-1)%u] for t in range(u) if L[t] <= h)
        N.append(count)
    G1 = ell_H >= n or n <= ell_H+1+R+(ell_H-1)*chi
    G17 = [N[h] <= h+b+1+R+(h+b-1)*chi for h in [0,1]]
    G18 = [2*(h+b) >= n or entropy_gate(N[h],R,h+b) for h in [0,1]]
    assert G1 and all(G17) and all(G18)
    assert Fraction(n,u) < Fraction(5,3)
    G25 = max(L[-3],L[-2]) >= 0  # f(91 mod 108)=0.
    q = 1
    while 2**((q*n)//u) < 4*mech:
        q += 1
    flat_starts = sum(all(L[(t+j)%u] == L[t] for j in range(q+1))
                      for t in range(u))
    assert flat_starts > q+1
    assert 489 > 2*q  # long-run closed vertex interval has 489 edges.
    return {'n':n,'u':u,'long_start':long_start,'long_plateau_vertices':490,
            'singletons':starts,'histogram':[u-sum(L),sum(L)],'R':R,'chi':chi,
            'mechanical_root_exact':{'numerator':str(mech.numerator),
                                     'denominator':str(mech.denominator)},
            'mechanical_root_floor':mech.numerator//mech.denominator,
            'base_length':b,'ell_H':ell_H,'physical_counts':N,
            'G1':G1,'G17':G17,'G18':G18,'G25_at_91mod108':G25,
            'W1_q_at_height_1':q,'W1_flat_start_count':flat_starts,
            'W1_capacity':q+1,'W2_long_interval_edges':489,'W2_bound':2*q,
            'scope':'Named per-profile screens only; not full R1 or J-root feasibility.',
            'failures':0}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    result = {'python':platform.python_version(),
              'started':datetime.now(ZoneInfo('America/Los_Angeles')).isoformat(),
              'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'status':'running','phases':{}}
    def save() -> None:
        temp = args.output.with_suffix('.tmp')
        temp.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
        temp.replace(args.output)
    save()
    for name, phase in [('mechanical',mechanical_phase),('packing',packing_phase),
                        ('trajectories',trajectory_phase),('cylinders',cylinder_phase),
                        ('fixed_profile',fixed_profile_phase)]:
        result['phases'][name] = phase()
        save()
        print(name, 'complete', flush=True)
    result['status'] = 'complete'
    result['completed'] = datetime.now(ZoneInfo('America/Los_Angeles')).isoformat()
    save()
    print(args.output, flush=True)


if __name__ == '__main__':
    main()
