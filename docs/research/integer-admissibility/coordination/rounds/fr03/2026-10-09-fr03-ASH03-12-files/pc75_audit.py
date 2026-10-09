#!/usr/bin/env python3
"""ASH03: independent exact-Fraction semantic-numeric check of SPRUCE03 PC75.

Domain, source, checks, and environment were published BEFORE this script
and any execution in the sibling pc75-audit-run.md. Noncoauthor independent
audit of an existing necessary-bound method, not an orbit generator.
"""
from fractions import Fraction as F
from math import comb

U, Z = 137528045312, 80448749305
MASS = F(583575000, 68)
assert 0 < Z < U


def N_direct(L, q):
    if q < 0:
        return 0
    if not (0 < L < 85):
        raise AssertionError(("invalid L", L))
    value = 0
    for j in range(max(2, -(-(L - q) // 2)), (L+1)//2+1):
        high = min(q, L - 2*j + 1)
        if high < 0:
            continue
        for s in range(high+1):
            value += comb(s+j-2, j-2)
    return value


def N_closed(L, q):
    if q < 0:
        return 0
    value = 0
    for j in range(max(2, -(-(L-q)//2)), (L+1)//2+1):
        high = min(q,L-2*j+1)
        if high>=0:
            value+=comb(high+j-1,j-1)
    return value


def beta_upper(tau):
    t=F(tau,U)
    assert 0<t<1
    if 2*t<=1:
        return 1-F(4,7)*t
    return F(13,14)-F(3,7)*t


def capacity(ell):
    assert 44<=ell<=49
    capacity=F(0)
    ntests=0
    crossed=0
    low_only=0
    for r in range(1,48):
        R=r+ell
        k,rem=divmod(R*Z,U)
        assert 0<rem<U
        beta=beta_upper(U-rem)
        cone=(3*r+29-2*ell)//5
        for h in range(10):
            lo=min(cone,h+k-ell)
            hi=min(cone,h+k+1-ell)
            if hi<0:continue
            H=h+75
            if r+2*ell<=H:
                raise AssertionError(("crossing missing",ell,r,h))
            L=H-r
            n_hi=N_closed(L,hi)
            n_lo=N_closed(L,lo)
            assert n_hi==N_direct(L,hi)
            assert n_lo==N_direct(L,lo)
            assert n_hi>=n_lo>=0
            capacity+=F(beta*n_hi + (1-beta)*n_lo,1<<h)
            crossed+=1
            if lo<0:low_only+=1
            ntests+=2
    return capacity, crossed, ntests, low_only


def main():
    assert N_direct(41,8)==843944==N_closed(41,8)
    assert N_direct(40,9)==1580345==N_closed(40,9)
    assert N_direct(38,10)==2153308==N_closed(38,10)
    expected={
      44: F(634391158453785979889,61612564299776),
      45: F(125292584731082421473,15403141074944),
      46: F(49363946710860102891,7701570537472),
      47: F(308713505614028614579,61612564299776),
    }
    print("ell,eligible_rh,code_crosschecks,only_high_region,B_exact,B_plus_root1,margin_to_compulsory,decision",flush=True)
    prev=None
    for ell in range(44,50):
        B, crossed, tests, low_only=capacity(ell)
        if ell in expected:
            assert B==expected[ell], ("published discrepancy",ell,B,expected[ell])
        if prev is not None:
            assert B<prev, ("not decreasing",ell,B,prev)
        margin=MASS-(B+1)
        print(f"{ell},{crossed},{tests},{low_only},{B},{B+1},{margin},{'EXCLUDED' if margin>0 else 'NONFIRING'}",flush=True)
        prev=B
    print("Semantic hypotheses NOT inferred: original ARR membership, actual finite code realization, head/root existence, full shared reset path and cycle.",flush=True)


if __name__=="__main__":
    main()
