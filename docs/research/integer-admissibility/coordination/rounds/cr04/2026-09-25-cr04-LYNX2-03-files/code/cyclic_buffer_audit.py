#!/usr/bin/env python3
"""LYNX2/03 exact two-buffer audit; this is NOT full R1 admission.

Run with assertions enabled from the parent directory:
 python code/cyclic_buffer_audit.py --output data/cyclic-buffer-audit.json
"""
from __future__ import annotations
import argparse
from fractions import Fraction as F
import hashlib
import itertools
import json
from pathlib import Path
import platform
import time

N, U = 24727, 15601
DEMANDS = (9, 9, 9, -9, -9, -6, -6)
START = time.monotonic()
REPORT: dict = {"python": platform.python_version(), "status": "running",
 "scope": "cyclic positive weak source plus specified prefix ports, NOT full R1"}
OUT: Path


def checkpoint(name: str, data: dict) -> None:
    REPORT[name] = data
    REPORT['elapsed_seconds'] = time.monotonic()-START
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(REPORT, indent=2)+'\n', encoding='utf-8')
    assert REPORT['elapsed_seconds'] < 40, 'registered time limit exceeded'


def main_audit() -> None:
    m = [t*N//U for t in range(U+1)]
    a = [m[t+1]-m[t]-1 for t in range(U)]
    R = (U-9)//8
    active = 3*((R-1)//3)
    rises = [next(t for t in (8*j+1, 8*j+2) if a[t] == 1) for j in range(R)]
    windows = [j for j in range(min(128, active))
               if tuple(a[rises[j]+2:rises[j]+6]) == (1,1,0,1)]
    assert len(windows) >= 9
    chosen = windows[:9]
    ts = [rises[j] for j in chosen]
    assert ts[:7] == [49,73,97,114,121,138,145]
    assert ts[7] > 155 and ts[8] > 155
    end = ts[-1]+6
    assert end <= 1024
    assert all((1 << m[t]) < 3**t < (1 << (m[t]+1)) for t in range(1,end+1))
    kappas = [F(1 << (m[t+3]-1), 3**(t+6)) for t in ts]
    width = 21*abs(kappas[8]-kappas[7])
    assert width > 0
    old = json.loads((OUT.parent/'port-visible-audit.json').read_text())
    root_modulus = int(old['open_root']['root_modulus'])
    enough_u = root_modulus*width.denominator//width.numerator+1
    checkpoint('finite_prefix_and_buffer_width', {
      'row': [N,U], 'selected_corridor_indices': chosen, 'rise_starts': ts,
      'last_buffer_right_port': end, 'exact_irrational_prefix_checks': end,
      'root_weights_kappa': [str(k) for k in kappas],
      'root_width_coefficient': str(width),
      'prefix_entrance_modulus': str(root_modulus),
      'sufficient_u_for_width_gt_modulus_given_delta_lt_1_over_u': str(enough_u),
      'warning': 'This huge threshold is symbolic, not a computed row or root.'})
    legal7 = []
    for s in itertools.product((0,1,3), repeat=7):
        if sum(s) == 7:
            ds = tuple({0:9,1:0,3:-20}[k] for k in s)
            legal7.append((s,ds,sum(k*d for k,d in zip(kappas[:7],ds))))
    assert len(legal7) == 211
    lo = min(legal7,key=lambda x:x[2])
    hi = max(legal7,key=lambda x:x[2])
    target = sum(k*d for k,d in zip(kappas[:7],DEMANDS))
    inclusion = lo[2] < target < hi[2]
    cert = {'legal_profiles':len(legal7), 'strict_scalar_root_inclusion':inclusion,
      'scalar_target':str(target), 'minimum':str(lo[2]), 'maximum':str(hi[2]),
      'min_prefix_lengths':lo[0], 'max_prefix_lengths':hi[0]}
    if inclusion:
        high_weight = (target-lo[2])/(hi[2]-lo[2])
        assert 0 < high_weight < 1
        assert (1-high_weight)*lo[2]+high_weight*hi[2] == target
        cert['high_extreme_mixture_weight'] = str(high_weight)
    checkpoint('scalar_root_fiber',cert)
    assert inclusion, 'keep failed scalar inclusion; do not widen the target'
    count = 0
    cut_min = None
    cut_max = None
    p_counts = set()
    for s in itertools.product((0,1,3),repeat=7):
        for b in itertools.product((0,2),repeat=2):
            if sum(s)+sum(b) != 9:
                continue
            count += 1
            p,q,z = s.count(0),s.count(3),b.count(2)
            assert p == 2*(q+z-1) and p % 2 == 0
            p_counts.add(p)
            ds = [{0:9,1:0,3:-20}[k] for k in s]
            cut = F(sum(ds[:3]),9)+F(sum(ds),2)-10*(z-1)
            assert cut <= 1
            cut_min = cut if cut_min is None else min(cut_min,cut)
            cut_max = cut if cut_max is None else max(cut_max,cut)
    weak_values=[]
    for zz in (F(0),F(1,2),F(1)):
        bd=[9-21*zz,9-21*(1-zz)]
        z=sum(F(9-d,21) for d in bd)
        cut=F(sum(DEMANDS[:3]),9)+F(sum(DEMANDS),2)-10*(z-1)
        assert z==1 and cut==F(3,2)
        weak_values.append({'zeta':str(zz),'buffer_demands':list(map(str,bd)),
                            'total_buffer_activation':str(z),'cut':str(cut)})
    checkpoint('nine_component_resource_cut', {
       'assignments': 3**7*2**2, 'legal_profiles':count,
       'even_negative_counts':sorted(p_counts),
       'cut_minimum':str(cut_min),'cut_maximum':str(cut_max),
       'weak_values':weak_values,'strict_gap':'1/2'})
    L=[0]*U
    for j,t in enumerate(rises):
        L[t+1]=1
        if j<active:
            L[t+2]=L[t+3]=1
    yc=[F(1,1 << h) for h in L]
    det=(1 << N)-3**U
    delta=F(det,3**U)
    assert 0 < U*delta <= 1
    # Integer40 scaling covers central and all three tested weak means.
    def root40(y:list[F]) -> F:
        num=0
        for t in range(U):
            q=40*y[t]
            assert q.denominator==1
            num=3*num+int(q)*(1 << m[t])
        return F(num,40*det)
    central=root40(yc)
    controls=[]
    for zz in (F(0),F(1,2),F(1)):
        y=yc.copy()
        for t,d in zip(ts[:7],DEMANDS):
            v=t+3
            if d==9:
                y[v:v+3]=[F(1)]*3
            else:
                q=F(-d,20)
                y[v:v+3]=[F(1,2),1-q/2,1-q/2]
        for t,z in zip(ts[7:],(zz,1-zz)):
            y[t+3:t+6]=[1-z/2,1-z/2,F(1)]
        # Use direct difference numerator from modified cells, plus central root.
        # This is the third and final full noncentral row evaluation at zz=1.
        actual=root40(y)
        expected=central+(target+(9-21*zz)*kappas[7]+(9-21*(1-zz))*kappas[8])/delta
        assert actual==expected
        assert all(F(1,2)<=v<=1 for v in y)
        controls.append({'zeta':str(zz),'cyclic_root_floor':actual.numerator//actual.denominator,
                         'cyclic_root_is_integer':actual.denominator==1,
                         'exact_affine_root_identity':True})
    checkpoint('fixed_row_affine_root_control', {
       'central_root_floor':central.numerator//central.denominator,
       'controls':controls, 'width_floor':(width/delta).numerator//(width/delta).denominator,
       'purpose':'formula verification only; no claimed integer cyclic hit at this fixed row',
       'conclusion':'Positive buffer width and strict exact-legal scalar root overlap certified. Infinite large-row integer-root conclusion requires the analytic proof.'})


def main() -> None:
    global OUT
    p=argparse.ArgumentParser()
    p.add_argument('--output',type=Path,required=True)
    OUT=p.parse_args().output
    assert __debug__, 'assertions must remain enabled'
    try:
        main_audit()
        REPORT['status']='completed'
    except Exception as exc:
        REPORT['status']='failed'
        REPORT['error']=f'{type(exc).__name__}: {exc}'
        raise
    finally:
        REPORT['elapsed_seconds']=time.monotonic()-START
        REPORT['source_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(REPORT,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'status':REPORT['status'],'elapsed_seconds':REPORT['elapsed_seconds'],
      'buffers':REPORT['finite_prefix_and_buffer_width']['rise_starts'][7:],
      'scalar_overlap':REPORT['scalar_root_fiber']['strict_scalar_root_inclusion'],
      'legal_nine_profiles':REPORT['nine_component_resource_cut']['legal_profiles']},indent=2))

if __name__=='__main__':
    main()
