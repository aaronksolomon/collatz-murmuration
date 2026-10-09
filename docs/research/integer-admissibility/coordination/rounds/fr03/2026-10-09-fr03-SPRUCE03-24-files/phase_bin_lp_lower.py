#!/usr/bin/env python3
"""SPRUCE03/24 author-side exact local-bin precision capacity trial.

See matching run.md prerecord. No odd orbit or root enumeration.
Same physical source is constrained by global and local code bounds.
"""
from fractions import Fraction as F
from math import comb
import sys

U=137_528_045_312
Z=80_448_749_305
ALPHA=F(Z,U)
MASS=F(145893750,17)
assert F(1,2)<ALPHA<F(3,5)

def N(L,q):
    if q<0 or L<=0:return 0
    lo=max(1,-(-(L-q)//2))
    hi=(L+1)//2
    value=0
    for j in range(lo,hi+1):
        cap=min(q,L-2*j+1)
        if cap>=0:
            value+=comb(cap+j-1,j-1)
    return value

def beta_chord(x):
    assert F(0)<x<F(1)
    return 1-F(4,7)*x if x<=F(1,2) else F(13,14)-F(3,7)*x

def shifts(gamma):
    low=2 if gamma<=F(1,4) else 1 if gamma<=F(1,2) else 0
    high=2 if gamma>=F(7,8) else 1 if gamma>=F(2,3) else 0
    return low,high

def calc(ell):
    states=0
    new_total=F(0)
    lower_total=F(0)
    old_total=F(0)
    largest=[]
    phase_hist={}
    for r in range(1,48):
        R=r+ell
        k,t=divmod(R*Z,U)
        assert 0<t<U
        gamma=F(U-t,U)
        beta=beta_chord(gamma)
        shift_lo,shift_hi=shifts(gamma)
        phase_hist[(shift_lo,shift_hi)]=phase_hist.get((shift_lo,shift_hi),0)+1
        for h in range(10):
            states+=1
            assert states<=1500
            cap_cone=(3*r+29-2*ell)//5
            qlo=min(cap_cone,h+k-ell)
            qhi=min(cap_cone,h+k+1-ell)
            assert qhi>=qlo and qhi<=qlo+1
            H=h+75
            total=N(H-r,qhi)
            low_global=N(H-r,qlo)
            low=N(H-shift_lo-r,qlo)
            high=N(H-shift_hi-r,qhi)
            assert low<=low_global<=total
            assert high<=total
            mlow=min(low,total)
            mhigh=min(high,total-mlow)
            assert mlow+mhigh<=total
            bound_new=(F(mlow)+beta*mhigh)/(1<<h)
            beta_lower=1-F(7,10)*gamma
            assert F(0)<beta_lower<=beta
            bound_lower=(F(mlow)+beta_lower*mhigh)/(1<<h)
            assert bound_lower<=bound_new
            bound_old=(beta*total+(1-beta)*low_global)/(1<<h)
            assert bound_new<=bound_old
            new_total+=bound_new
            lower_total+=bound_lower
            old_total+=bound_old
            largest.append((bound_new,r,h,cap_cone,qlo,qhi,shift_lo,shift_hi,total,mlow,mhigh))
    assert states==470
    assert lower_total<=new_total
    largest.sort(reverse=True)
    print("ELL",ell,"strata",states,"old_base",old_total,"new_base",new_total,
          "gain",old_total-new_total,"new_plus_root",new_total+1,
          "mass",MASS,"fires",new_total+1<MASS,
          "formal_lp_lower",lower_total,
          "lower_gap_to_mass",lower_total-MASS,
          "lp_feasible_above_mass",lower_total>MASS,flush=True)
    print("phase bin shifts",sorted(phase_hist.items()),flush=True)
    for term in largest[:12]:
        print("  HEAVY",term,flush=True)
    return old_total,new_total,lower_total

def main():
    print("Python",sys.version.split()[0],"u",U,"z",Z,flush=True)
    results={e:calc(e) for e in (43,44,45)}
    assert results[44][0]==F(634391158453785979889,61612564299776),("PC75 baseline mismatch",results[44][0])
    assert results[45][0]==F(125292584731082421473,15403141074944),("PC75 baseline mismatch",results[45][0])
    print("ALL_ASSERTIONS_PASS",flush=True)

if __name__=="__main__":
    main()
