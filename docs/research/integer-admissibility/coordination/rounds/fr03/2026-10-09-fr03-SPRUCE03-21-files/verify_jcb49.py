#!/usr/bin/env python3
"""SPRUCE03/21 independently verify OAK JCB49 via exact termwise rational ceiling.
Read matching run.md before execution; does not enumerate trajectories/heads.
"""
from fractions import Fraction as F
from math import comb
import hashlib
import sys

U = 137_528_045_312
Z = 80_448_749_305
ALPHA = F(Z,U)
L0 = 2*(F(1,3)+F(1,81)+F(1,1215)+F(1,15309))
THRESH = F(145893750,17)
GRID = 4096

assert L0 == F(53056,76545), L0
assert 0 < L0 < F(7,10)

def N_closed(L,Q):
    lo=max(1,-(-(L-Q)//2))
    hi=(L+1)//2
    ans=0
    for j in range(lo,hi+1):
        m=min(Q,L-2*j+1)
        if m>=0:
            ans+=comb(m+j-1,j-1)
    return ans

def N_prefix(L,Q):
    total=0
    lo=max(1,-(-(L-Q)//2))
    hi=(L+1)//2
    for j in range(lo,hi+1):
        m=min(Q,L-2*j+1)
        if m<0:continue
        # count all EXACT pre-crossing excess s<=m for j-1 letters
        if j==1:
            total+=1
        else:
            for s in range(m+1):
                total+=comb(j+s-2,s)
    return total

def ceil_rat(x):
    return (x.numerator+x.denominator-1)//x.denominator

def upper_4096(n,exponent):
    """Upper ceiling for n*2^(-max(0,exponent)) in 1/4096 units."""
    if exponent <= 0:
        return n*GRID
    whole=exponent.numerator//exponent.denominator
    frac=exponent-F(whole)
    if frac == 0:
        return ceil_rat(F(GRID*n,1<<whole))
    t=frac*L0
    poly=1+t+t*t/2+t*t*t/6
    assert 1 < poly
    exact_upper=F(GRID*n,1<<whole)/poly
    return ceil_rat(exact_upper)

def run():
    assert N_closed(41,7)==N_prefix(41,7)==353630
    assert N_closed(41,8)==N_prefix(41,8)==843944
    assert N_closed(38,10)==N_prefix(38,10)==2153308
    B49_prior=F(190107935,16)
    assert B49_prior > THRESH
    print("Python",sys.version.split()[0],"l0",L0,"mass",THRESH,flush=True)
    for ell in (48,49,50):
        rmin=max(1,-((29-2*ell)//3)) # equals ceil((2ell-29)/3)
        # Explicit integer ceil to avoid signed division traps:
        rmin=max(1,(2*ell-29+2)//3)
        pairs=0
        count_codes=0
        sum_upper=0
        largest=[]
        for r in range(rmin,48):
            Qmax=(3*r+29-2*ell)//5
            for q in range(Qmax+1):
                pairs+=1
                assert pairs<200
                L=85-r
                count=N_closed(L,q)
                assert count==N_prefix(L,q),(ell,r,q,count,N_prefix(L,q))
                d=F(ell+q)-(r+ell)*ALPHA
                bound_units=upper_4096(count,d)
                sum_upper+=bound_units
                count_codes+=count
                largest.append((bound_units,r,q,count,d))
        upper=F(sum_upper,GRID)
        largest.sort(reverse=True)
        print("ell",ell,"pairs",pairs,"code-total",count_codes,"strict-upper",upper,
              "ceil",ceil_rat(upper),"margin",THRESH-upper,
              "fires",upper<THRESH,flush=True)
        for units,r,q,count,d in largest[:7]:
            print("  heavy",r,q,"N",count,"drift",d,"bound",F(units,GRID),flush=True)
        if ell==49:
            assert upper < F(8510887,1), (upper,"comparison against OAK degree-3 reported ceiling")
            assert upper < THRESH
        if ell==48:
            assert upper > THRESH
        if ell==50:
            assert upper < THRESH
    print("ALL_ASSERTIONS_PASS",flush=True)

if __name__=="__main__":
    run()
