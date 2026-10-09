#!/usr/bin/env python3
"""ASH03: independent exact-rational audit of MAPLE03-NC85 nested codes."""
from argparse import ArgumentParser
from collections import defaultdict
from fractions import Fraction
from math import comb

U = 137528045312
Z = 80448749305
MASS = Fraction(583575000, 68)
MAX_TERMS = 100_000

def ceildiv(a, b):
    return -(-a // b)

def N(L, q):
    if q < 0:
        return 0
    lo = max(1, ceildiv(L-q, 2))
    hi = (L+1)//2
    return sum(comb(min(q, L-2*j+1)+j-1, j-1)
               for j in range(lo, hi+1))

def f(r, ell, q):
    return min(Fraction(1,1), Fraction(3**(r+ell), 1 << (r+2*ell+q)))

def audit_ell(ell, counter):
    nc = Fraction(0, 1)
    direct = Fraction(0, 1)
    p = Fraction(0, 1)
    code_total = 0
    by_r = []
    for r in range(max(1, ceildiv(2*ell-29, 3)), 48):
        qmax = (3*r+29-2*ell)//5
        if qmax < 0:
            continue
        L = 85-r
        C = ceildiv((r+ell)*Z, U)
        diffs = sum((N(L, q)-N(L, q-1))*f(r,ell,q)
                    for q in range(qmax+1))
        telescoping = N(L,qmax)*f(r,ell,qmax) + sum(
            N(L,q)*(f(r,ell,q)-f(r,ell,q+1))
            for q in range(qmax))
        assert diffs == telescoping, ("nested/telescope",ell,r,diffs,telescoping)
        codes = 0
        grp = Fraction(0,1)
        grp_p = Fraction(0,1)
        for j in range(max(1,ceildiv(L-qmax,2)), (L+1)//2+1):
            assert 2 <= j < ell, ("first crossing range",ell,r,j)
            for S in range(min(qmax,L-2*j+1)+1):
                counter[0] += 1
                assert counter[0] <= MAX_TERMS, ("term limit",counter[0])
                b = max(S,L-2*j)
                assert 0 <= b <= qmax
                n = comb(S+j-2,j-2)
                codes += n
                grp += n*f(r,ell,b)
                h = max(0,ell+b-C)
                grp_p += Fraction(n,1<<h)
        assert codes == N(L,qmax),("code count",ell,r,codes,N(L,qmax))
        assert grp == diffs, ("direct/nested",ell,r,grp,diffs)
        assert grp <= grp_p, ("NC/PWC comparison",ell,r,grp,grp_p)
        code_total += codes
        nc += grp
        direct += telescoping
        p += grp_p
        by_r.append((r,grp))
    assert nc == direct and nc <= p
    print("ell=%d NC=%s (%.9f) P=%s (%.9f) NC_below_mass=%s codes=%d" %
          (ell,nc,float(nc),p,float(p),nc<MASS,code_total),flush=True)
    print("  top_r=" + repr([(r,str(v)) for r,v in sorted(by_r,key=lambda kv:kv[1],reverse=True)[:7]]),flush=True)
    return nc,p

def main():
    pa = ArgumentParser()
    pa.add_argument("--ell-min",type=int,required=True)
    pa.add_argument("--ell-max",type=int,required=True)
    a = pa.parse_args()
    assert 36<=a.ell_min<=a.ell_max<=49
    counter=[0]
    print("source_mass_floor="+str(MASS))
    results={}
    for ell in range(a.ell_min,a.ell_max+1):
        results[ell]=audit_ell(ell,counter)
    if 48 in results:
        assert results[48][1]==Fraction(1084698905,128)
    if 49 in results:
        assert results[49][1]==Fraction(834105329,128)
    print("all three NC5/NC6/direct source-code formulations EXACTLY MATCH",flush=True)
    firing=[ell for ell,(nc,p) in results.items() if nc<MASS]
    print("first_excluding_length=%s; exact bounded terms=%d" %
          (min(firing) if firing else "none",counter[0]),flush=True)

if __name__=="__main__":
    main()
