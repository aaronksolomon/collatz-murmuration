#!/usr/bin/env python3
"""BIRCH03/34: exact hybrid complete-reset-word and H85 stopped-code bound.

Only one actual physical selected source/word/next reset weight, no independent
population multipliers, orbit generation, root samples or external data.
"""
from fractions import Fraction
from math import comb

ELL_MIN, ELL_MAX = 25, 29
REQUIRED = Fraction(145893750, 17)

def ceildiv(a,b):
    return -(-a//b)

def stopping_N(L,q):
    assert L>q>=0
    total=0
    for j in range(max(1,ceildiv(L-q,2)),(L+1)//2+1):
        s=min(q,L-2*j+1)
        if s>=0:
            total+=comb(s+j-1,j-1)
    return total

def bounds_for(ell,q0):
    hybrid=Fraction(0)
    allword=Fraction(0)
    strata=[]
    for q in range(q0+1):
        words=comb(ell+q-1,q)
        weighted_h=Fraction(0)
        weighted_w=Fraction(0)
        rmin=max(1,ceildiv(2*ell+5*q-29,3))
        terms=0
        for r in range(rmin,48):
            E=r+2*ell+q
            mu=1<<max(0,83-E)
            full=words*mu
            count=full
            if E>=85:
                code=stopping_N(85-r,q)
                count=min(full,code)
            assert isinstance(count,int) and 0<=count<=full
            f=min(Fraction(1),Fraction(3**(r+ell),1<<E))
            weighted_h+=count*f
            weighted_w+=full*f
            terms+=1
        hybrid+=weighted_h
        allword+=weighted_w
        strata.append((q,rmin,terms,weighted_h,weighted_w))
    return hybrid,allword,strata

def main():
    print("physical same-source hybrid H85/full-word lower selected ell25..29")
    first=None
    for ell in range(ELL_MIN,ELL_MAX+1):
        q0=34-ell
        h,w,components=bounds_for(ell,q0)
        assert h<=w
        if ell==28:
            assert w==Fraction(8604998206174127154792734759364345,
                                 309485009821345068724781056)
        if ell==29:
            assert w==Fraction(3687058940854002325907030785432609,
                                 618970019642690137449562112)
        fires=h<REQUIRED
        if fires and first is None: first=ell
        print("ELL",ell,"Q_MAX",q0,"HYBRID",h,"WHOLE_WORD",w,
              "MARGIN",REQUIRED-h,"FORCED_PHYSICAL_CAPTURE",fires)
        print(" Q_DETAILS",repr(components))
    print("FIRST_FIRING_LENGTH_IN_DOMAIN",first)

if __name__=="__main__":
    main()
