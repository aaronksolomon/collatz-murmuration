#!/usr/bin/env python3
"""ELM03/12: exact rational source-q-tail/terminal-height capacity for original ARR.
Prerecord: 2026-10-09-fr03-ELM03-12-files/run.md, published before execution.
"""
from fractions import Fraction
from math import comb, factorial
from pathlib import Path
import json

U = 137528045312
Z = 80448749305
ALPHA = Fraction(693147, 1000000)
SCALE = 10**9
MASS = Fraction(583575000, 68)
PUBLISHED = {
  53: Fraction(84354235387,3200),
  54: Fraction(130855945679,6400),
  55: Fraction(98110196031,6400),
  56: Fraction(2981508463,256),
  57: Fraction(26754285183,3200),
  58: Fraction(38578452233,6400),
  59: Fraction(14699988719,3200),
}
CUTS = sorted({(-Z) % U} | {(j*Z) % U for j in range(55)})
assert len(CUTS) == 56 and CUTS[0] == 0
CELLS = list(zip(CUTS, CUTS[1:]+[U]))
assert max(b-a for a,b in CELLS) == 2688674476

def ceil_frac(x):
    return -(-x.numerator // x.denominator)

def p6(q):
    assert 0 <= q <= U
    y = -ALPHA * Fraction(q, U)
    return sum((y**k/factorial(k) for k in range(7)), Fraction())

FACTORS = {a:ceil_frac(SCALE*p6(a)) for a,b in CELLS}
assert all(0 < v <= SCALE for v in FACTORS.values())
S_ALL = sum(FACTORS.values())
S_HIGH = {}
for R in range(1,111):
    f,m=divmod(R*Z,U)
    if m == 0:
        S_HIGH[R]=0
        continue
    qstar=U-m
    pstar=ceil_frac(SCALE*p6(qstar))
    S_HIGH[R]=sum(FACTORS[a] if a>=qstar else pstar
                  for a,b in CELLS if b>qstar)

def N(L,Q):
    if L<=0 or Q<0:
        return 0
    lo=max(1,(L-Q+1)//2)
    hi=(L+1)//2
    return sum(comb(min(Q,L-2*j+1)+j-1,j-1)
               for j in range(lo,hi+1) if min(Q,L-2*j+1)>=0)

assert N(41,8)==843944

def evaluate(ell):
    total=0
    coarse=Fraction()
    cases={"all":0,"high":0,"none":0}
    contributions={"all":0,"high":0}
    per_r=[]
    first_cross_max=0
    for r in range(1,48):
        qmax=(3*r+29-2*ell)//5
        if qmax<0:
            continue
        R=r+ell
        f,m=divmod(R*Z,U)
        part=0
        for Q in range(qmax+1):
            H=max(0,ell+Q-(f+(1 if m else 0)))
            for h in range(H,10):
                L=h+70-r
                first_cross_max=max(first_cross_max,(L+1)//2)
                cnt=N(L,Q)
                if not cnt:
                    continue
                coarse+=Fraction(1046*cnt,25*2**h)
                if ell+Q<=h+f:
                    S=S_ALL
                    tag="all"
                elif m and ell+Q==h+f+1:
                    S=S_HIGH[R]
                    tag="high"
                else:
                    S=0
                    tag="none"
                cases[tag]+=1
                x=cnt*S*(2**(9-h))
                total+=x
                part+=x
                if tag in contributions:
                    contributions[tag]+=x
        per_r.append({"r":r,"upper":str(Fraction(part,512*SCALE))})
    val=Fraction(total,512*SCALE)
    return {
        "ell":ell,
        "joint_upper":str(val),
        "coarse_upper":str(coarse),
        "coarse_regression":coarse==PUBLISHED[ell],
        "strict_exclusion":val<MASS,
        "mass_minus_upper":str(MASS-val),
        "first_crossing_index_upper":first_cross_max,
        "cases":cases,
        "contributions":{k:str(Fraction(v,512*SCALE)) for k,v in contributions.items()},
        "per_r":per_r
    }

results=[evaluate(e) for e in range(53,60)]
assert all(t["coarse_regression"] for t in results), "WILLOW baseline regression mismatch"
assert all(Fraction(t["joint_upper"])<=PUBLISHED[t["ell"]] for t in results)
assert all(t["first_crossing_index_upper"]<t["ell"] for t in results)
data={
  "identity":"ELM03/12 JTH-r1",
  "scope":"original genuine ARR selection; fixed row all roots/heads, ell 53..59",
  "method":"same-source source-cell q tail and completed reset terminal height intersected before R6 stopped-code count",
  "bound":"P6 even Taylor alpha=693147/1000000 < ln2; ceil 1e9",
  "scale":SCALE,
  "source_cell_count":len(CELLS),
  "source_factor_all_upper":str(Fraction(S_ALL,SCALE)),
  "required_compulsory_mass":str(MASS),
  "results":results
}
dest=Path(__file__).with_name("result.json")
dest.write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
print("CUTS",len(CUTS),"S_ALL",data["source_factor_all_upper"])
for t in results:
    print("ELL",t["ell"],"COARSE",t["coarse_upper"],
          "JOINT",t["joint_upper"],"MARGIN",t["mass_minus_upper"],
          "EXCLUSION",t["strict_exclusion"])
print("OUTPUT",dest)
