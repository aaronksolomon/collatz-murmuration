#!/usr/bin/env python3
"""ASPEN03/05: exact rational same-root phase-cut full-word bound.

A bounded enumeration of formal (ell,Q,r,h) types, NOT Collatz trajectories.
Prerecord: ../2026-10-09-fr03-ASPEN03-03-files/run.md
"""
import argparse
from fractions import Fraction as F
from math import comb

U=137528045312
Z=80448749305
THRESHOLD=F(583575000,68)
X0=2**71+3

def cap(ell,qmax=4,root_normalized=True):
    baseline=F(0)
    slope=F(0)
    count=0
    per_q={}
    for q in range(qmax+1):
        nwords=comb(ell+q-1,q)
        r0=max(1,(2*ell+5*q-29+2)//3)
        a_sum=F(0)
        b_sum=F(0)
        for r in range(r0,48):
            E=r+2*ell+q
            R=r+ell
            for h in range(10):
                d=max(F(0),F(ell+q-h)-F(R*Z,U))
                if d>=1:
                    continue
                count+=1
                a=F(1001,1000)*F(1,2**h)*(1-d/2)
                b=F(2)**(73-E)*(F(7,10)*(1-d)+F(1,2**39))
                a_sum+=a*nwords
                b_sum+=b*nwords
        baseline+=a_sum
        slope+=b_sum
        per_q[q]=(a_sum+F(X0,2**75)*b_sum if root_normalized else a_sum+b_sum)
    total=baseline+F(X0,2**75)*slope if root_normalized else baseline+slope
    assert sum(per_q.values())==total
    return total,per_q,count,baseline,slope

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--ell-min",type=int,default=24)
    ap.add_argument("--ell-max",type=int,default=63)
    ap.add_argument("--q-max",type=int,default=4)
    ap.add_argument("--root-normalized",action="store_true")
    args=ap.parse_args()
    print("ell,q_max,cap_ceil,strict_gap_numerator,strict_gap_denominator,parameter_tuples")
    for ell in range(args.ell_min,args.ell_max+1):
        t,d,n,a,b=cap(ell,args.q_max,args.root_normalized)
        gap=THRESHOLD-t
        print(f"{ell},{args.q_max},{(t.numerator-1)//t.denominator+1 if t.denominator != 1 else t.numerator},{gap.numerator},{gap.denominator},{n}")
