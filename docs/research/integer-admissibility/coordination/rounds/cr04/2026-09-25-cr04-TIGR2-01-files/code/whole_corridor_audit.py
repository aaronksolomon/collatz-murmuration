#!/usr/bin/env python3
"""Whole H=1 corridor prefix rejection for unchanged CR03-R1.

The local intervals discard global count/correlation constraints. Empty is a
sound rejection; a passing local trace is NOT a common-source witness.
"""
from __future__ import annotations
import argparse
from datetime import datetime
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import platform
import time
from zoneinfo import ZoneInfo
from root_prefix_audit import ALPHA, mechanical, row_check

MAX_CORRIDORS = 32
MAX_ROOT = 1 << 40
MAX_VISITS = 2_500_000
ROOT_RESIDUES = (55, 103, 199)
ROOT_MODULUS = 216


def v2(n: int) -> int:
    assert n > 0
    return (n & -n).bit_length()-1


def first_height(x: int, next_a: int) -> int:
    return 3+next_a-v2(9*x+5)


def make_template(p: int, q: int, m: list[int], a: list[int]) -> dict:
    Cs = []
    for K in range(1,q-p):
        Cs.append(sum((1 << (m[i]-m[p]))*3**(q-1-i)*
                      (1 if p+1 <= i <= p+K else 2) for i in range(p,q)))
    assert all(Cs[k] > Cs[k+1] for k in range(len(Cs)-1))
    result = dict(p=p,q=q,P=2*3**(q-p),Q=1 << (m[q]-m[p]+1),Cs=Cs,
                  maxK=q-p-1,first_a=a[p+1],next_a=a[q+1],pre_a=a[q-1])
    # With first hidden height one, K ranges 2..maxK.
    assert Cs[1]-Cs[-1] < 2*result['Q']
    return result


def advance(x: int, t: dict) -> int | None:
    if x <= 0 or x % 4 != 3:
        return None
    f = first_height(x,t['first_a'])
    if f not in (0,1):
        return None
    klo, khi = (1,1) if f == 0 else (2,t['maxK'])
    P,Q,Cs = t['P'],t['Q'],t['Cs']
    first = (P*x+Cs[khi-1]+Q-1)//Q
    z = first+(3-first)%4
    if z <= 0 or Q*z > P*x+Cs[klo-1]:
        return None
    allowed_last = [h for h in (0,1) if ((1 << (1+t['pre_a']+h))*z)%9 in (4,7)]
    assert len(allowed_last) <= 1
    if not allowed_last:
        return None
    if allowed_last[0] == 1:
        klo = max(klo,t['maxK'])
    else:
        khi = min(khi,t['maxK']-1)
    if klo > khi or not (P*x+Cs[khi-1] <= Q*z <= P*x+Cs[klo-1]):
        return None
    if first_height(z,t['next_a']) not in (0,1):
        return None
    return z


def direct_advance(x: int, t: dict, a: list[int]) -> int | None:
    if x <= 0 or x%4 != 3:
        return None
    rise_end = (3*x+1)//2
    predicted = 2+a[t['p']+1]-v2(3*rise_end+1)
    if predicted not in (0,1):
        return None
    initial = []
    for K in range(1,t['q']-t['p']):
        if int(K >= 2) != predicted:
            continue
        v = Fraction(x)
        for i in range(t['p'],t['q']):
            h = int(t['p']+1 <= i <= t['p']+K)
            v = (3*v+Fraction(1,1 << h))/(1 << (1+a[i]))
        initial.append((K,v))
    lo,hi = min(v for _,v in initial), max(v for _,v in initial)
    first = -((-lo.numerator)//lo.denominator)
    last = hi.numerator//hi.denominator
    accepted = []
    for z in range(max(1,first),last+1):
        if z%4 != 3 or z%3 == 0:
            continue
        valid = []
        for K,value in initial:
            hlast = int(K == t['q']-t['p']-1)
            numerator = (1 << (1+a[t['q']-1]+hlast))*z-1
            if numerator % 3:
                continue
            predecessor = numerator//3
            if predecessor <= 0 or predecessor%2 != 1 or predecessor%3 == 0:
                continue
            valid.append(value)
        if not valid or not min(valid) <= z <= max(valid):
            continue
        endpoint = (3*z+1)//2
        next_h = 2+a[t['q']+1]-v2(3*endpoint+1)
        if next_h not in (0,1):
            continue
        accepted.append(z)
    assert len(accepted) <= 1
    return accepted[0] if accepted else None


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,required=True)
    args = parser.parse_args()
    started = datetime.now(ZoneInfo('America/Los_Angeles')).isoformat()
    clock = time.monotonic()
    m,a = mechanical(ALPHA,512)
    rises = [next(t for t in (8*j+1,8*j+2) if a[t] == 1)
             for j in range(MAX_CORRIDORS+1)]
    ts = [make_template(rises[j],rises[j+1],m,a) for j in range(MAX_CORRIDORS)]
    period = (1 << (m[rises[1]]+5))*27
    assert period <= (1 << 22)*27 and period%ROOT_MODULUS == 0
    increment = 3**rises[1]*period//(1 << m[rises[1]])
    assert increment%(32*9) == 0
    residues = []
    inputs = 0
    for r0 in ROOT_RESIDUES:
        for root in range(r0,period+1,ROOT_MODULUS):
            inputs += 1
            z = advance((3*root+1)//2,ts[0])
            if z is not None:
                residues.append((root,z))
    residues.sort()
    def lift_count(cap: int) -> int:
        return sum(1+(cap-r)//period for r,_ in residues if r <= cap)
    cap = MAX_ROOT
    while lift_count(cap) > MAX_VISITS:
        cap //= 2
    expected = lift_count(cap)
    reference_checks = 0
    samples = [r0+ROOT_MODULUS*k for r0 in ROOT_RESIDUES for k in range(64)]
    samples += [r for r,_ in residues[::max(1,len(residues)//192)][:192]]
    samples += [r+17*period for r,_ in residues[:96] if r+17*period <= cap]
    for root in samples:
        x = (3*root+1)//2
        for t in ts[:12]:
            z = advance(x,t)
            assert z == direct_advance(x,t,a), (root,t['p'],z)
            reference_checks += 1
            if z is None:
                break
            x = z
    counts = [expected]+[0]*(MAX_CORRIDORS-1)
    visited = 0
    survivors = []
    late_roots: dict[int,list[int]] = {}
    for r,x0 in residues:
        if r > cap:
            continue
        for k in range(1+(cap-r)//period):
            root,x = r+k*period,x0+k*increment
            visited += 1
            assert visited <= MAX_VISITS
            for j in range(1,MAX_CORRIDORS):
                z = advance(x,ts[j])
                if z is None:
                    break
                counts[j] += 1
                if j >= 5:
                    late_roots.setdefault(j+1,[]).append(root)
                x = z
            else:
                survivors.append(root)
    assert visited == expected
    first_zero = next((j+1 for j,c in enumerate(counts) if c == 0),None)
    used = first_zero or MAX_CORRIDORS
    last = rises[used]+2
    lower = max(Fraction(m[i],i) for i in range(1,last+1))
    upper = min(Fraction(m[i]+1,i) for i in range(1,last+1))
    rows = [row_check(n,u,(lower,upper),cap,used)
            for n,u in [(2024,1277),(24727,15601),(1054,665)]]
    for row in rows:
        row['all_record_roots_covered'] = row.pop('all_face_roots_covered')
    result = dict(status='complete_empty_prefix' if first_zero else 'complete_with_local_survivors',
        started=started,completed=datetime.now(ZoneInfo('America/Los_Angeles')).isoformat(),
        python=platform.python_version(),elapsed_seconds=round(time.monotonic()-clock,3),
        code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        imported_code_sha256=hashlib.sha256(Path(__file__).with_name('root_prefix_audit.py').read_bytes()).hexdigest(),
        numeric_limits=dict(max_root=MAX_ROOT,max_visits=MAX_VISITS,max_corridors=MAX_CORRIDORS),
        alpha=str(ALPHA),root_classes=dict(residues=ROOT_RESIDUES,modulus=ROOT_MODULUS),
        first_period=period,period_endpoint_increment=increment,first_period_input_count=inputs,
        first_period_accepted_count=len(residues),
        first_period_residues_sha256=hashlib.sha256(json.dumps(residues,separators=(',',':')).encode()).hexdigest(),
        certified_root_ceiling=cap,visited_roots_after_first_sieve=visited,
        stage_survivor_counts=counts,first_empty_stage=first_zero,
        fraction_reference_checks=reference_checks,last_mechanical_index=last,
        prefix_slope_interval=dict(lower_inclusive=str(lower),upper_exclusive=str(upper)),
        rise_positions=rises[:used+1],mechanical_m=m[:last+1],templates=ts[:used],
        late_stage_roots=late_roots,row_calibrations=rows,
        final_survivor_count=len(survivors),survivors=survivors,
        caveat='Whole H=1 corridors, not SG4 face. Empty rejects R1 on declared records; passing is only local. Independent review pending.')
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k not in
          ('templates','mechanical_m','late_stage_roots','survivors')},indent=2))

if __name__ == '__main__':
    main()
