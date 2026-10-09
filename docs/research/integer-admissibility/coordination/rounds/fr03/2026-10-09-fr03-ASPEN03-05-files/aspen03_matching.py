#!/usr/bin/env python3
"""ASPEN03/05: finite exact mechanical-phase legality and matching certificate.

Requires sibling aspen03_capacity.py, Python standard library only.
Original prerecord is ../2026-10-09-fr03-ASPEN03-03-files/run.md.
This counts formal labels and rational weight bounds, NOT trajectories.
"""
from fractions import Fraction as F
from aspen03_capacity import U, Z, X0, THRESHOLD, cap

CUTS=sorted({(k*Z)%U for k in range(-1,55)})
assert len(CUTS)==56 and CUTS[0]==0
CELLS=list(zip(CUTS,CUTS[1:]+[U]))
assert max(b-a for a,b in CELLS)==2688674476
assert {g:sum(b-a==g for a,b in CELLS) for g in set(b-a for a,b in CELLS)}=={
 414308493:3,2274365983:15,2688674476:38}
assert 190537*Z-111457*U==-12799
assert 16524*U-(190537*2688674476+12799*(U-1))==166387

def evaluate(ell):
    t,parts,n,a,b=cap(ell,4,True)
    labels=0
    for r in range(1,48):
        qmax=(3*r+29-2*ell)//5
        if qmax<5:continue
        R=r+ell
        for q in range(5,qmax+1):
            for h in range(10):
                cut=U*(ell+q-h)-R*Z
                for left,right in CELLS:
                    low=max(0,left,cut)
                    if low>=right:continue
                    c0=(low+R*Z)//U
                    c1=(right-1+R*Z)//U
                    assert c1-c0 in (0,1)
                    labels+=1+c1-c0
    mono=F(0)
    for h in range(10):
        cut=U*(ell+5-h)-(47+ell)*Z
        for left,right in CELLS:
            low=max(0,left,cut)
            if low>=right:continue
            mono+=F(16524,2**h)*(1-F(low,2*U))
    rawlabels=10*56*2*sum(max(0,(3*r+29-2*ell)//5-4) for r in range(1,48))
    rawmono=F(56*16524*1023,512)
    assert 0<labels<=rawlabels and mono<=rawmono
    numerator=(THRESHOLD-t-mono)/(2*labels)
    k=max(0,numerator.numerator//numerator.denominator+1)
    return t,rawlabels,labels,mono,k,n

if __name__=="__main__":
    print("ell,lowQ_upper_ceil,raw_labels,joint_labels,unmatched_ceil,forced_matching_pairs,terms")
    for ell in range(24,64):
        t,raw,labels,mono,k,n=evaluate(ell)
        ceil_t=(t.numerator-1)//t.denominator+1
        ceil_m=(mono.numerator-1)//mono.denominator+1
        print(f"{ell},{ceil_t},{raw},{labels},{ceil_m},{k},{n}")
