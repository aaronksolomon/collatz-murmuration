#!/usr/bin/env python3
"""SPRUCE03/17: exact height-specific global-prefix capacity, preregistered."""
from math import comb
from fractions import Fraction

U = 137528045312
Z = 80448749305
N = 217976794617
LOW = Fraction(583575000, 68)
ELLS = range(45, 52)

assert N == U+Z

def ceildiv(a,b):
    return -((-a)//b)

def inventory(L,q):
    if q < 0:
        return 0
    assert L >= 1
    lo = ceildiv(L-q, 2)
    hi = (L+1)//2
    out = 0
    for j in range(max(1, lo), hi+1):
        t = min(q, L-2*j+1)
        if t<0:
            continue
        out += comb(t+j-1, j-1)
    return out

assert inventory(41,8)==843944
assert inventory(40,9)==1580345
assert inventory(38,10)==2153308

def compute(ell,height_local):
    total=Fraction(0)
    strata=0
    noncapture=[]
    rows=[]
    for r in range(1, 48):
        Cmax=( (r+ell)*Z + U - 1)//U
        cone=(3*r+29-2*ell)//5
        for h in range(10):
            Q=min(cone, h+Cmax-ell)
            if Q<0: continue
            H=(76+h) if height_local else 85
            if r+2*ell <= H:
                noncapture.append((r,h,H,Q))
                continue
            codes=inventory(H-r,Q)
            total+=Fraction(codes,1<<h)
            strata+=1
            rows.append((r,h,Q,H-r,codes))
    return total,strata,noncapture,rows

def main():
    print("row n,u,z:",N,U,Z)
    print("compulsory strictly greater than:", LOW, "=",float(LOW))
    print("height-local precision H_h=h+76; compare common H=85")
    for ell in ELLS:
        V,n,bad,rows=compute(ell,True)
        U85,n85,bad85,rows85=compute(ell,False)
        assert n==n85
        assert not bad and not bad85,(ell,bad,bad85)
        assert V<=U85,(ell,V,U85)
        print(f"ell={ell} eligible={n} h-local={V} decimal={float(V):.6f} "
              f"H85={U85} improvement={U85-V} "
              f"compulsory-margin={LOW-V} "
              f"status={'EXCLUDED' if V<LOW else 'NONFIRING'}")
        if ell in (49,50,51):
            for r in range(1,48):
                rrows=[v for v in rows if v[0]==r]
                if not rrows: continue
                part=sum((Fraction(c,1<<h) for _,h,_,_,c in rrows),Fraction(0))
                print(f"  r={r} stratacount={len(rrows)} weighted={part} "
                      f"minH={min(76+h for _,h,_,_,_ in rrows)} "
                      f"maxQ={max(q for _,_,q,_,_ in rrows)}")
    print("SUCCESS: all source strata eligible and captured; no excluded roots/heads")

if __name__ == "__main__":
    main()
