#!/usr/bin/env python3
"""FR03 SPRUCE03/15: single-use stopped-code minimal-excess bound."""
import argparse
import json
from math import comb
from fractions import Fraction
U=137528045312
Z=80448749305
H=85
TARGET=Fraction(583575000,68)
def ceildiv(a,b): return -(-a//b)
def N(L,q):
    if q<0: return 0
    s=0
    for j in range(max(1,ceildiv(L-q,2)), (L+1)//2+1):
        a=min(q,L-2*j+1)+j-1
        if a>=j-1: s+=comb(a,j-1)
    return s
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--ell-min",type=int,default=36)
    p.add_argument("--ell-max",type=int,default=63)
    x=p.parse_args()
    assert 36<=x.ell_min<=x.ell_max<=63
    assert N(41,8)==843944
    assert N(38,10)==2153308
    rows=[]
    for ell in range(x.ell_min,x.ell_max+1):
        sharp=Fraction(0)
        gcw=Fraction(0)
        terms=0
        uncovered=[]
        for r in range(max(1,ceildiv(2*ell-29,3)),48):
            qcap=(3*r+29-2*ell)//5
            if qcap<0: continue
            if r+2*ell < H or (H-r+1)//2>ell: 
                uncovered.append([r,qcap]); continue
            C=ceildiv((r+ell)*Z,U)
            previous=0
            for q in range(qcap+1):
                v=N(H-r,q)
                dn=v-previous
                assert dn>=0, (ell,r,q,dn)
                previous=v
                w=Fraction(1,1<<max(0,ell+q-C))
                sharp+=dn*w
                gcw+=v*w
                terms+=1
            assert sum(N(H-r,q)-N(H-r,q-1) for q in range(qcap+1))==N(H-r,qcap)
        assert sharp<=gcw
        rows.append({"ell":ell,"terms":terms,"uncovered":uncovered,
          "single_use":[sharp.numerator,sharp.denominator],
          "existing_GCW":[gcw.numerator,gcw.denominator],
          "single_use_below":not uncovered and sharp<TARGET,
          "existing_GCW_below":not uncovered and gcw<TARGET})
    result={"baseline":"FR02-R6 + BIRCH GCW85-r1 (independent review pending)",
       "threshold":[TARGET.numerator,TARGET.denominator],
       "rows":rows,
       "single_use_exclusions":[v["ell"] for v in rows if v["single_use_below"]],
       "GCW_exclusions":[v["ell"] for v in rows if v["existing_GCW_below"]],
       "first_nonfiring_sharp":next((v["ell"] for v in rows if not v["single_use_below"]),None)}
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=="__main__": main()
