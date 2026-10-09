#!/usr/bin/env python3
"""SPRUCE03/18: mechanical phase-quantized height-specific H=h+75."""
from math import comb
from fractions import Fraction

U=137528045312
Z=80448749305
N=217976794617
MASS=Fraction(583575000,68)
assert U+Z==N

def celldiv(a,b):
    return -((-a)//b)

def codes(L,q):
    if q<0: return 0
    assert L>0 and q>=0
    jlo=max(1,celldiv(L-q,2))
    jhi=(L+1)//2
    return sum(comb(min(q,L-2*j+1)+j-1,j-1)
               for j in range(jlo,jhi+1)
               if min(q,L-2*j+1)>=0)

assert codes(41,8)==843944
assert codes(40,9)==1580345
assert codes(38,10)==2153308

def capacity(ell,shift):
    total=Fraction(0)
    eligible=0
    noncapture=[]
    strata=[]
    for r in range(1,48):
        ceiling=(r+ell)*Z
        Cmax=(ceiling+U-1)//U
        qcone=(3*r+29-2*ell)//5
        for h in range(10):
            q=min(qcone,h+Cmax-ell)
            if q<0: continue
            H=85 if shift is None else h+shift
            if r+2*ell<=H:
                noncapture.append((r,h,q,H))
                continue
            n=codes(H-r,q)
            total+=Fraction(n,1<<h)
            eligible+=1
            strata.append((r,h,q,n))
    return total,eligible,noncapture,strata

def main():
    print("SPRUCE03/18, n,u,z=",N,U,Z)
    print("One genuine selected population. compulsory mass >",str(MASS))
    print("H=h+75 uses nonroot q in [1,u-1]; root-at-zero allowance <1 extra.")
    first_open=None
    for ell in range(36,52):
        val,n,bad,rows=capacity(ell,75)
        v76,n76,bad76,_=capacity(ell,76)
        v85,n85,bad85,_=capacity(ell,None)
        assert n==n76==n85
        assert not bad and not bad76 and not bad85,(ell,bad,bad76,bad85)
        assert val<=v76<=v85,(ell,val,v76,v85)
        status="EXCLUDED" if val+1<MASS else "NONFIRING"
        if status=="NONFIRING" and first_open is None:
            first_open=ell
        print(f"ell={ell} eligible={n} V75={val} {float(val):.6f} "
              f"V75+1={val+1} V76={v76} V85={v85} "
              f"margin=MASS-(V75+1)={MASS-(val+1)} STATUS={status}")
        if ell in (43,44,45,46):
            by_r={}
            for r,h,q,count in rows:
                by_r[r]=by_r.get(r,Fraction(0))+Fraction(count,1<<h)
            for r,part in sorted(by_r.items()):
                print(f"  ell={ell} r={r} weighted={part} digits={float(part):.6f}")
    print("first nonfiring observed:", first_open)
    print("done: exact closed inventory; no trajectories or uncertified heads.")
if __name__=="__main__":
    main()
