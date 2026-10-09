#!/usr/bin/env python3
"""OAK03: exact independent NC85 audit; Python 3 standard library only."""
from fractions import Fraction as F
from functools import lru_cache
from math import comb
import json
U,Z,H=137528045312,80448749305,85
T=F(145893750,17)
@lru_cache(None)
def N(L,q):
    if q<0: return 0
    lo=max(1,(L-q+1)//2)
    return sum(comb(min(q,L-2*j+1)+j-1,j-1)
               for j in range(lo,(L+1)//2+1))
def rr(e): return range(max(1,(2*e-29+2)//3),48)
def qm(r,e): return (3*r+29-2*e)//5
def f(r,e,q): return min(F(1),F(3**(r+e),2**(r+2*e+q)))
def old(e):
    return sum((F(N(H-r,q),2**max(0,e+q-((r+e)*Z+U-1)//U))
                for r in rr(e) for q in range(qm(r,e)+1)),F(0))
def nc(e):
    total=F(0); sectors=[]
    for r in rr(e):
        v=F(0); qtop=qm(r,e)
        for q in range(qtop+1):
            inc=N(H-r,q)-N(H-r,q-1)
            assert inc>=0
            a=inc*f(r,e,q); v+=a
            sectors.append((a,r,q,inc))
        alt=N(H-r,qtop)*f(r,e,qtop)+sum(
             (N(H-r,q)*(f(r,e,q)-f(r,e,q+1))
              for q in range(qtop)),F(0))
        assert v==alt,('NC5!=NC6',e,r)
        total+=v
    return total,sorted(sectors,reverse=True)
def up(x):return (x.numerator+x.denominator-1)//x.denominator
assert N(41,7)==353630 and N(41,8)==843944
assert old(49)==F(190107935,16) and old(50)==F(1073201355,128)
cap={e:nc(e) for e in range(36,64)}
assert all(cap[e+1][0]<=cap[e][0] for e in range(36,63))
fail=[e for e in cap if cap[e][0]>=T]
front=max(fail) if fail else 35
samples=sorted({e for e in [front-1,front,front+1,47,48,49,50] if e in cap})
print(json.dumps({'status':'exact independent NC85 audit','row':[217976794617,U,Z],
 'H':H,'lower_mass':str(T),'old49':str(old(49)),'old50':str(old(50)),
 'ceil_cap_and_firing':[[e,up(cap[e][0]),cap[e][0]<T] for e in cap],
 'frontier_nonfiring':max(fail) if fail else None,
 'all_firing_from':front+1 if front<63 else None,
 'exact_at_samples':{str(e):str(cap[e][0]) for e in samples},
 'top_at_samples':{str(e):[[r,q,inc,up(a)] for a,r,q,inc in cap[e][1][:8]] for e in samples},
 'NC5_eq_NC6':True,'monotone':True,
 'scope':'formal upper capacity only; no true source realizability or cycle exclusion'},indent=2))
