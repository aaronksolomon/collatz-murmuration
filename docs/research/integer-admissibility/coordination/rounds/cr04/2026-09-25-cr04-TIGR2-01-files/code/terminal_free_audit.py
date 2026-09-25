#!/usr/bin/env python3
"""Terminal-free root-prefix rejection for unchanged CR03-R1.

Only the displayed initial rise/height prefix is required. Heights and terminal
strata elsewhere are unrestricted; a passing local trace is not admission.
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
from whole_corridor_audit import make_template, advance, direct_advance

MAX_CORRIDORS = 32
MAX_ROOT = 1 << 40
MAX_VISITS = 1_500_000
ROOT_RESIDUES = (7, 23)
ROOT_MODULUS = 24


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
    period = (1 << (m[rises[1]]+5))*3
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
        imported_code_sha256={name:hashlib.sha256(Path(__file__).with_name(name).read_bytes()).hexdigest() for name in ('root_prefix_audit.py','whole_corridor_audit.py')},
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
        caveat='Terminal-free, arbitrary global height; only initial complete rise/height prefix is prescribed. Empty rejects R1 on declared records; passing is only local. Independent review pending.')
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k not in
          ('templates','mechanical_m','late_stage_roots','survivors')},indent=2))

if __name__ == '__main__':
    main()
