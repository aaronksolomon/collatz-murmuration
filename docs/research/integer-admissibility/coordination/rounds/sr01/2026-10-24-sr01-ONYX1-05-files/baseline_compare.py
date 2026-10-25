#!/usr/bin/env python3
"""Preregistered Phase B: same saved histories, stronger full-cycle baseline.

No trajectory generation. Reuses the frozen author-verifier Fiber implementation.
"""
from __future__ import annotations
import hashlib, json, platform, signal, time
from pathlib import Path
from typing import Any
from verify import Fiber

N,U=10456,6597
EXPECTED_E='03565a33a5971a16c63439b92e573a8a1447da99a6a6106343eb131d0428cd69'
EXPECTED_V='d69b69e46618c290e2263c5f87ee7ddb87aedacc1dbc52a06f95b5abef968bfc'

def digest(b:bytes)->str:return hashlib.sha256(b).hexdigest()
def first(*values:int|None)->int|None:
    return min((v for v in values if v is not None),default=None)

def main()->None:
    signal.alarm(25)
    root=Path(__file__).resolve().parent
    targets=[root/'baseline-comparison.json',root/'baseline.log']
    assert not any(p.exists() for p in targets),'exclusive outputs'
    raw=(root/'evidence.json').read_bytes();assert digest(raw)==EXPECTED_E
    assert digest((root/'verify.py').read_bytes())==EXPECTED_V
    e=json.loads(raw);start=time.monotonic()
    log=targets[1].open('x')
    def report(s:str)->None:
        msg=f'{time.monotonic()-start:.6f}s {s}'
        print(msg,flush=True);log.write(msg+'\n');log.flush()
    powers=[1]
    for _ in range(U):powers.append(3*powers[-1])
    b=[N*t//U for t in range(U)]
    h=[N-powers[U-t].bit_length() for t in range(U)]
    h[0]=0
    assert all(0<=v-w<=1 for v,w in zip(h,b))
    assert [t for t in range(U) if h[t]>b[t]]==[306,971,1636,2301,2966]
    can,minroot=Fiber(N,U,b),Fiber(N,U,h)
    D=(1<<N)-powers[U]
    checks=0
    def hull_fail(rootvalue:int,states:list[int],fiber:Fiber)->dict[str,Any]|None:
        nonlocal checks
        bits=''.join(str(x%2) for x in states[:-1])
        for k in range(65):
            checks+=1
            bb=fiber.interval(bits[:k]);r=D*rootvalue
            if bb is None:return dict(k=k,reason='formal prefix geometry')
            if r<bb[0] or r>bb[1]:
                return dict(k=k,reason='lower' if r<bb[0] else 'upper',state=states[k],odd=bits[:k].count('1'))
        return None
    results=[]
    for rec in e['pairs']+e['zero_controls']:
        m,c=rec['m'],rec['c']
        cf=hull_fail(c,e['traces'][str(c)],can)
        mf=hull_fail(m,e['traces'][str(m)],minroot) if m!=c else cf
        local=rec['local_first']
        independent=first(local,None if cf is None else cf['k'],None if mf is None else mf['k'])
        segment=rec['baseline_first']
        results.append(dict(branch=rec['branch'],gap=rec['gap'],m=m,c=c,
                            local=local,canonical_full=cf,minimum_deadline_full=mf,
                            independent_full_baseline=independent,segment_union=segment,
                            segment_strict_gain=segment is not None and (independent is None or segment<independent),
                            full_strict_gain=independent is not None and (segment is None or independent<segment),
                            earlier_segment_predicates=[name for name in ('connector','return_suffix') if rec['first'][name] is not None and (independent is None or rec['first'][name]['k']<independent)]))
    report(f'Full-cycle hull comparison complete: {checks} checks; no new trajectories')
    products=[]
    for m,c,branch,k in [(14303,14311,0,4),(352027,352091,2,8)]:
        for entrance in (m,c):
            states=e['traces'][str(entrance)]
            a=sum(x%2 for x in states[:k]);v=U-a;x=states[k]
            left=x*pow(3*m+1,v)
            right=(1<<(N-k))*entrance*pow(m,v)
            products.append(dict(m=m,c=c,branch=branch,boundary=k,entrance=entrance,
                                 endpoint=x,odd_count=a,necessary_cap_passes=left>=right,
                                 sign=(left>right)-(left<right),
                                 left_bits=left.bit_length(),right_bits=right.bit_length(),
                                 operand_sha256=[digest(y.to_bytes((y.bit_length()+7)//8,'big')) for y in (left,right)]))
    paired=[r for r in results if r['branch']!='zero'];zero=[r for r in results if r['branch']=='zero']
    out=dict(status='AUTHOR_CHECKED_SAVED_DATA_COMPARISON',python=platform.python_version(),
             input_sha256={'evidence.json':EXPECTED_E,'verify.py':EXPECTED_V},
             code_sha256=digest(Path(__file__).read_bytes()),new_trajectories=0,
             full_cap_terms=2*U,hull_boundary_checks=checks,
             paired_samples=len(paired),zero_controls=len(zero),
             segment_gains_over_basic_local=sum(r['segment_union'] is not None and (r['local'] is None or r['segment_union']<r['local']) for r in paired),
             segment_gains_over_independent_full=sum(r['segment_strict_gain'] for r in paired),
             independent_full_gains_over_segments=sum(r['full_strict_gain'] for r in paired),
             equal_first_failures=sum(r['segment_union']==r['independent_full_baseline'] for r in paired),
             joint_latest=max((first(r['segment_union'],r['independent_full_baseline']) for r in paired)),
             zero_changed=sum(r['segment_union']!=r['independent_full_baseline'] for r in zero),
             product_comparisons=products,rows=results,
             independent_noncoauthor_review=False,elapsed_seconds=time.monotonic()-start)
    with targets[0].open('x') as f:json.dump(out,f,indent=2);f.write('\n')
    assert sum(p.stat().st_size for p in targets)<128*1024
    report(f"COMPLETE: {out['segment_gains_over_independent_full']} earlier segment, {out['independent_full_gains_over_segments']} earlier full, {out['equal_first_failures']} equal; {len(products)} product checks")
    print(json.dumps({k:v for k,v in out.items() if k not in ('rows','product_comparisons')},indent=2))
    log.close();signal.alarm(0)
if __name__=='__main__':main()
