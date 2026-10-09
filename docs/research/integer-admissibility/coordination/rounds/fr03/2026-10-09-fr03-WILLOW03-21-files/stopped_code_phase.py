#!/usr/bin/env python3
"""Finite exact rational QH47 same-code source-height and fine-phase audit."""
from __future__ import annotations
import argparse
from functools import lru_cache
from fractions import Fraction
from math import comb, factorial
import json
from pathlib import Path

U, Z = 137528045312, 80448749305
FLOOR=Fraction(583575000,68)
LOW_LN2=2*sum((Fraction(1,(2*k+1)*3**(2*k+1)) for k in range(5)),Fraction())
RND=10**7


def cdiv(x:int,y:int)->int:
    return -((-x)//y)

@lru_cache(None)
def phase_cap(R:int)->Fraction:
    q=U-(R*Z)%U
    assert 0<q<U
    y=LOW_LN2*Fraction(q,U)
    p=sum(((-y)**k/factorial(k) for k in range(7)),Fraction())
    a=p*RND
    bound=Fraction(cdiv(a.numerator,a.denominator),RND)
    assert Fraction(1,2)<bound<=1
    return bound


def fd(q:Fraction)->dict:
    return dict(numerator=str(q.numerator),denominator=str(q.denominator),approximate=float(q))


def main()->None:
    ap=argparse.ArgumentParser()
    ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args()
    results=[]
    for ell in range(43,49):
        old=new=Fraction()
        count_skipped=0
        count_captured=0
        max_j=0
        by_r={}
        for r in range(max(1,cdiv(2*ell-29,3)),48):
            qmax=(3*r+29-2*ell)//5
            if qmax<0: continue
            L=85-r
            R=r+ell
            f=(R*Z)//U
            w=phase_cap(R)
            part_old=part_new=Fraction()
            for j in range(cdiv(L-qmax,2),(L+1)//2+1):
                if j<2: continue
                max_j=max(max_j,j)
                amax=min(qmax,L-2*j+1)
                for a in range(amax+1):
                    mult=comb(a+j-2,j-2)
                    Qmin=max(a,L-2*j)
                    H=max(0,ell+Qmin-(f+1))
                    count_captured+=mult
                    part_old+=Fraction(mult,2**H)
                    if H>9:
                        count_skipped+=mult
                        continue
                    requires_high_phase=ell+Qmin>f
                    factor=w if requires_high_phase else Fraction(1)
                    part_new+=Fraction(mult,2**H)*factor
            old+=part_old;new+=part_new
            by_r[str(r)]={"baseline":fd(part_old),"phase":fd(part_new),"reduction":fd(part_old-part_new)}
        results.append({"ell":ell,"QH47_baseline":fd(old),"phase_refined":fd(new),
                        "reduction":fd(old-new),"compulsory_minus_refined":fd(FLOOR-new),
                        "capture_last_j_max":max_j,"infeasible_codes_H_gt_9":count_skipped,
                        "codes_total":count_captured,"candidate_excluded":new<FLOOR,
                        "renewal_breakdown":by_r if ell in (46,47) else {}})
        print(ell,float(old),float(new),float(FLOOR-new),max_j,count_skipped,new<FLOOR)
    summary={"domain":"original ARR ell43..48; full H85 stopped-code and code-specific actual exit height/phase threshold",
             "S129":"all licensed heads if genuine source exists", "compulsory_weight":"583575000/68",
             "rows":results,"candidate_excluded":[r['ell'] for r in results if r['candidate_excluded']]}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(summary,indent=2)+'\n')

if __name__=='__main__': main()
