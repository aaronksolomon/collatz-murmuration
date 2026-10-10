#!/usr/bin/env python3
"""PINE03/19: independent exact audit of TCH26/EX26 terminal-height H-capture.

Prerecord: 2026-10-09-fr03-PINE03-19-files/run.md.
The two independent calculations are by (ell,r,Q,h) sum versus an
analytically reduced borderline-height formula. No physical orbit generation.
"""
from fractions import Fraction
from math import comb

U=137528045312
Z=80448749305
F=Fraction(145893750,17)
MIN_ELL,MAX_ELL=20,44
TERMS=0

def ceil_div(a,b):
    return -(-a//b)

def inv_full(ell, r, q):
    """Return (Hmiss constraints, E, true endpoint height lower)."""
    E=r+2*ell+q
    hmin=max(0,ell+q-ceil_div((r+ell)*Z,U))
    return E,hmin

def full_word_lifts(h,E):
    return 1 << max(0,h+73-E)

def direct(ell):
    """A: enumerate every feasible r,Q,h and charge one physical word."""
    global TERMS
    total=Fraction(0)
    for r in range(1,48):
        qmax=(3*r+29-2*ell)//5
        for q in range(max(0,qmax+1)):
            E,hmin=inv_full(ell,r,q)
            stock=comb(ell+q-1,q)
            for h in range(hmin,10):
                TERMS+=1
                if E>=h+75:
                    continue
                total+=Fraction(stock*full_word_lifts(h,E),1<<h)
    return total

def compact(ell):
    """B: independent sum using the captured/excess borderline bit.

    For h >= max(hmin,E-74,0), every h>E-74 costs 2^(73-E).
    The unique h=E-74 costs twice as much, if present.
    """
    total=Fraction(0)
    for q in range(35):
        stock=comb(ell+q-1,q)
        for r in range(1,48):
            if 2*ell+5*q>3*r+29:
                continue
            E,hmin=inv_full(ell,r,q)
            start=max(hmin,E-74,0)
            if start>9:
                continue
            n=10-start
            unit=Fraction(1 << max(0,73-E),1 << max(0,E-73))
            marginal=n*unit
            if start<=E-74<=9:
                marginal+=unit
            total+=stock*marginal
    return total

def cap27_closed(ell):
    """Independent already-reviewed non-height-restricted CAP27 expression."""
    val=Fraction(0)
    for q in range(35):
        rmin=max(1,ceil_div(2*ell+5*q-29,3))
        hmin=rmin+q+2*ell-74
        if hmin>9:
            continue
        val+=comb(ell+q-1,q)*(10-max(0,hmin))*Fraction(
            1 << max(0,-hmin),1 << max(0,hmin))
    return val

expected={
25:Fraction(1105820001,32),
26:Fraction(191899329,32),
27:Fraction(3952293,4),
28:Fraction(602147,4),
29:Fraction(328891,16),
30:Fraction(38691,16),
31:Fraction(234),32:Fraction(35,2),
33:Fraction(115,128),34:Fraction(3,128)
}
for ell in range(MIN_ELL,MAX_ELL+1):
    a=direct(ell)
    b=compact(ell)
    assert a==b,(ell,a,b)
    if ell in expected:
        assert a==expected[ell],(ell,a,expected[ell])
    if ell>=35:
        assert a==0,(ell,a)
    cap=cap27_closed(ell) if ell>=27 else None
    if cap is not None:
        assert a<=cap,(ell,a,cap)
    print(f"ell={ell:2} terminal={a} cap27={cap} strict_Hmass={F-a-1>0}",flush=True)
assert cap27_closed(27)==Fraction(14580805,8)
assert cap27_closed(31)==Fraction(2299,8)
assert cap27_closed(32)==Fraction(155,8)
assert cap27_closed(33)==Fraction(119,128)
assert cap27_closed(34)==Fraction(3,128)
assert F-expected[26]-1==Fraction(1406310863,544)
print("PASS independent A/B, CAP27 checks, exact ell25/26 boundary")
print("A_direct_terms",TERMS,"F",F,
      "first_positive_capture_length",26,
      "H_capture_lower_ell26",F-expected[26]-1)
