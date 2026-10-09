#!/usr/bin/env python3
"""FR03 SPRUCE03/22: one H85 code, its minimal Q, and actual C phase split."""
import argparse
import json
from fractions import Fraction
from math import comb

U=137528045312
Z=80448749305
H=85
TARGET=Fraction(145893750,17)

def ceildiv(x,y): return -(-x//y)

def N(L,q):
    if q<0: return 0
    s=0
    for j in range(max(1,ceildiv(L-q,2)),(L+1)//2+1):
        v=min(q,L-2*j+1)+j-1
        if v>=j-1: s+=comb(v,j-1)
    return s

def beta_chord(t):
    assert 0<t<1
    return (1-Fraction(4,7)*t) if t<=Fraction(1,2) else (Fraction(13,14)-Fraction(3,7)*t)

def run(ell_min,ell_max):
    assert 41<=ell_min<=ell_max<=47
    assert N(41,8)==843944 and N(38,10)==2153308
    rows=[]
    for ell in range(ell_min,ell_max+1):
        actual=Fraction(0)
        base=Fraction(0)
        terms=0
        uncovered=[]
        contrib=[]
        for r in range(ceildiv(2*ell-29,3),48):
            R=r+ell
            if r+2*ell<=H or (H-r+1)//2>=ell:
                uncovered.append(r)
                continue
            qcap=(3*r+29-2*ell)//5
            k,rem=divmod(R*Z,U)
            tau=U-rem
            assert 0<tau<U
            t=Fraction(tau,U)
            beta=beta_chord(t)
            assert Fraction(1,2)<=beta<=1
            cprev=0
            rowval=Fraction(0)
            for q in range(qcap+1):
                now=N(H-r,q)
                dn=now-cprev
                assert dn>=0
                cprev=now
                hlo=max(0,ell+q-k)
                hhi=max(0,ell+q-k-1)
                low=Fraction(1,1<<hlo)
                high=beta/(1<<hhi)
                chosen=max(low,high)
                rowval+=dn*chosen
                base+=Fraction(dn,1<<hhi)
                terms+=1
            assert sum(N(H-r,q)-N(H-r,q-1) for q in range(qcap+1))==N(H-r,qcap)
            actual+=rowval
            if ell==47:
                contrib.append({"r":r,"k":k,"tau":tau,"qcap":qcap,"fraction":[rowval.numerator,rowval.denominator]})
        assert not uncovered, uncovered
        assert actual<=base
        rows.append({"ell":ell,"candidate":[actual.numerator,actual.denominator],
                     "LC1":[base.numerator,base.denominator],
                     "candidate_below":actual<TARGET,"LC1_below":base<TARGET,
                     "terms":terms,"r_contributions":contrib})
    return {"meta":{"root":"one hypothetical genuine licensed root",
                    "target":[TARGET.numerator,TARGET.denominator],
                    "experimental_domain":[ell_min,ell_max],
                    "code":"H85 minimal-excess disjoint layers + actual C split"},
            "rows":rows}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--ell-min",type=int,default=41)
    p.add_argument("--ell-max",type=int,default=47)
    a=p.parse_args()
    print(json.dumps(run(a.ell_min,a.ell_max),indent=2,sort_keys=True))

if __name__=="__main__":main()
