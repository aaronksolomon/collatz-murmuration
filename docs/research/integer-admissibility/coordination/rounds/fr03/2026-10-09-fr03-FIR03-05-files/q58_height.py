#!/usr/bin/env python3
"""FIR03 Run D: preregistered ell58 source-height/stopped-code joint bound.

Arithmetic checks only. Does not rerun earlier local Q<=4 subtype tests.
The claimed ell58 exclusion is conditional on their independent review.
"""
from math import comb
import json

U=137_528_045_312
Z=80_448_749_305
ELL=58
H=85

def ceildiv(a,b):
    return -(-a//b)

def N(L,q):
    lo=ceildiv(L-q,2)
    hi=(L+1)//2
    assert lo>=1 and lo<=hi
    return sum(comb(min(q,L-2*j+1)+j-1,j-1)
               for j in range(lo,hi+1))

def main():
    assert 61*U < 105*Z < 62*U
    assert ceildiv(105*Z,U)==62
    rmin=ceildiv(2*ELL-29,3)
    assert rmin==29
    entries=[]
    for r in range(rmin,48):
        q=(3*r+29-2*ELL)//5
        L=H-r
        assert 0<=q<=10 and ceildiv(L,2)<ELL
        v=N(L,q)
        Cmax=ceildiv((r+ELL)*Z,U)
        hmin=max(0,ELL+5-Cmax)
        assert hmin>=1
        entries.append(dict(r=r,L=L,qmax=q,N=v,Cmax=Cmax,
                            source_height_lower_for_Qge5=hmin))
    S=sum(a["N"] for a in entries)
    assert len(entries)==19 and S==11_071_526
    # W <= S/2, compulsory W>583575000/68
    assert 34*S<583575000
    print(json.dumps({"status":"STRICT_JOINT_WEIGHT_SHORTFALL_CONDITIONAL",
                      "ell":58,"rows":entries,"source_count_upper":S,
                      "height_Qge5_lower":1,
                      "weight_upper_numerator":S,"weight_upper_denominator":2,
                      "compulsory_weight_numerator":583575000,
                      "compulsory_weight_denominator":68,
                      "exact_gap_numerator":583575000-34*S,
                      "exact_gap_denominator":68,
                      "dependency":["accepted FR02 R1/R6","reviewed GC85 source injection",
                                    "separate independently reviewed SJC1 Q<=2",
                                    "FIR03 Run B Q3 pending review","FIR03 Run C Q4 pending review"],
                      "not_concluded":["whole frontier row","shorter ell<=57",
                                       "all S129 heads independently realizable","cyclic closure"]},
                     indent=2))

if __name__=="__main__":
    main()
