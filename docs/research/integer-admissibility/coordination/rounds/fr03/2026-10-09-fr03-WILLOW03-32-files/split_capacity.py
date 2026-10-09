"""WILLOW03/32: exact one-split-cell weighted synchronization test.

Approved scientific goal and bounded command preregistered on main in /32-files/run.md.
"""
from __future__ import annotations
from fractions import Fraction
from math import comb
import json

U=137_528_045_312
Z=80_448_749_305
MASS=Fraction(145_893_750,17)
COARSE=Fraction(535_029,3_200)
SPLIT=Fraction(1_095_633,12_800)


def ceildiv(a,b):return -(-a//b)


def phases():
    cuts=sorted({(-Z)%U,0,*((j*Z)%U for j in range(1,55))})
    assert len(cuts)==56
    assert cuts[0]==0
    return cuts

CUTS=phases()


def split_count(R):
    q0=(-R*Z)%U
    return int(q0 not in CUTS)


def row(ell):
    permitted=[]
    for r in range(max(1,ceildiv(2*ell-29,3)),48):
        qmax=(3*r+29-2*ell)//5
        assert qmax>=0
        permitted.append((r,qmax))
    p=sum(qmax+1 for _,qmax in permitted)
    t0=int(MASS//(COARSE*p))+1
    t=int(MASS//(SPLIT*p))+1
    assert t>=t0
    allowed=[]; rejected_height=0; rejected_source=0
    possible_by_q={}
    for r,qmax in permitted:
        R=r+ell
        cmin=(R*Z)//U
        cmax=ceildiv(R*Z,U)
        assert cmax in (cmin,cmin+1)
        for q in range(qmax+1):
            e=r+2*ell+q
            fullwords=comb(ell+q-1,q)
            for h in range(10):
                valid_C=[c for c in {cmin,cmax} if h+c-ell-q>=0]
                if not valid_C:
                    rejected_height+=1
                    continue
                perword=1<<max(0,h+68-e)
                capacity=fullwords*perword
                if capacity<t:
                    rejected_source+=1
                else:
                    allowed.append([r,h,q,capacity,len(valid_C),valid_C])
                    possible_by_q[q]=possible_by_q.get(q,0)+1
    allowed.sort(key=lambda a:(a[2],a[3],a[0],a[1]))
    return dict(ell=ell, rQ_count=p, base_required=t0, split_required=t,
                minQ=allowed[0][2] if allowed else None,
                first_relaxed_survivor=allowed[0] if allowed else None,
                possible_labels=len(allowed), rejected_height=rejected_height,
                rejected_parity_capacity=rejected_source,
                q_distribution=possible_by_q if ell in (1,20,29,30,31,32,33,35,44) else None)


def main():
    actual_split = {R:split_count(R) for R in range(2,92)}
    assert all(v==1 for v in actual_split.values())
    rows=[row(ell) for ell in range(1,45)]
    assert rows[0]['rQ_count']==959 and rows[-1]['rQ_count']==249
    assert rows[0]['base_required']==54 and rows[-1]['base_required']==207
    assert all(r['split_required']>=r['base_required'] for r in rows)
    print(json.dumps(dict(mass=str(MASS),coarse_factor=str(COARSE),split_factor=str(SPLIT),
                          source='original genuine selected ARR, length 1..44; no integer cycle created',
                          first_R=2,last_R=91,number_exact_split_cut_R=sum(actual_split.values()),
                          rows=rows),sort_keys=True,indent=2))

if __name__=='__main__':main()
