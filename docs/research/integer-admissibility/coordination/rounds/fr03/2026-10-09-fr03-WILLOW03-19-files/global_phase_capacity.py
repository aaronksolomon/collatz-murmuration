#!/usr/bin/env python3
"""Finite exact-rational audit of global stopped codes and one phase threshold."""
from __future__ import annotations

import argparse
from fractions import Fraction
from functools import lru_cache
from math import comb, factorial
import json
from pathlib import Path

U, Z = 137528045312, 80448749305
MASS = Fraction(583575000, 68)
LN2LO = 2 * sum((Fraction(1, (2*j+1)*3**(2*j+1)) for j in range(5)), Fraction())
P = 10**7


def ceil(a:int, b:int)->int:
    return -((-a)//b)


@lru_cache(None)
def weight(q:int)->Fraction:
    assert 0<q<U
    y=LN2LO*Fraction(q,U)
    t=sum(((-y)**j/factorial(j) for j in range(7)),Fraction())
    v=t*P
    return Fraction(ceil(v.numerator,v.denominator),P)


@lru_cache(None)
def count(L:int, Q:int)->int:
    if Q<0: return 0
    res=0
    for j in range(ceil(L-Q,2),(L+1)//2+1):
        if j<1: continue
        cap=min(Q,L-2*j+1)
        if cap>=0: res+=comb(cap+j-1,j-1)
    return res


def fmt(v:Fraction)->dict:
    return {"numerator":str(v.numerator),"denominator":str(v.denominator),
            "approximate":float(v)}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',required=True,type=Path)
    args=parser.parse_args()
    out=[]
    for ell in range(46,52):
        old=Fraction(); new=Fraction(); largest_j=0; rows=[]
        for r in range(1,48):
            R=r+ell
            f=(R*Z)//U
            qcut=U-(R*Z)%U
            w=weight(qcut)
            cone=(3*r+29-2*ell)//5
            for h in range(10):
                qlow=min(cone,h+f-ell)
                qhi=min(cone,h+f+1-ell)
                if qhi<0: continue
                L=85-r
                largest_j=max(largest_j,(L+1)//2)
                n_hi=count(L,qhi)
                n_low=count(L,qlow)
                assert n_hi>=n_low
                baseline=Fraction(n_hi,2**h)
                refined=(Fraction(n_low) + w*(n_hi-n_low))/2**h
                if qhi==qlow: assert refined==baseline
                old+=baseline;new+=refined
                if ell==50 and baseline>refined:
                    rows.append({"r":r,"h":h,"Qlo":qlow,"Qhi":qhi,
                                 "cut":qcut,"weight":fmt(w),
                                 "reduction":fmt(baseline-refined)})
        print(ell,float(old),float(new),float(MASS-new),largest_j,new<MASS)
        out.append({"ell":ell,"HC85_baseline":fmt(old),"phase_bound":fmt(new),
                    "improvement":fmt(old-new),"margin_floor_minus_phase":fmt(MASS-new),
                    "max_capture_index":largest_j,"candidate_excluded":new<MASS,
                    "ell50_affected_strata":rows if ell==50 else []})
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps({"u":U,"z":Z,"compulsory_floor":"583575000/68",
          "rows":out,"candidate_excluded":[r['ell'] for r in out if r['candidate_excluded']]},
          indent=2)+'\n',encoding='utf8')


if __name__=='__main__': main()
