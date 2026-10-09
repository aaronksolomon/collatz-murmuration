#!/usr/bin/env python3
"""SPRUCE03/16: independent first-crossing transcript count, exact integers only."""
import argparse, json
from fractions import Fraction
from math import comb
U, Z, H = 137528045312, 80448749305, 85
TARGET=Fraction(583575000, 68)
def ceildiv(a,b): return -(-a//b)
def N(L,q):
    if q<0:return 0
    return sum(comb(min(q,L-2*j+1)+j-1,j-1)
        for j in range(max(1,ceildiv(L-q,2)), (L+1)//2+1)
        if min(q,L-2*j+1)>=0)
def dynamic_layers(L,qmax):
    dp=[[0]*(qmax+1) for _ in range(L)]
    dp[0][0]=1
    layers=[0]*(qmax+1)
    for s in range(L):
        for spent, count in enumerate(dp[s]):
            if not count: continue
            required=max(0,L-s-2)
            if spent+required<=qmax:
                layers[spent+required]+=count
            for d in range(min(qmax-spent, L-s-3)+1):
                dp[s+2+d][spent+d]+=count
    return layers
def slow_small(L,qmax):
    layers=[0]*(qmax+1)
    def walk(s,k):
        needed=max(0,L-s-2)
        if k+needed<=qmax:
            layers[k+needed]+=1
        for d in range(min(qmax-k,L-s-3)+1):
            walk(s+2+d,k+d)
    walk(0,0)
    return layers
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--ell-min",type=int,default=36)
    ap.add_argument("--ell-max",type=int,default=63)
    a=ap.parse_args()
    assert 36<=a.ell_min<=a.ell_max<=63
    for L in range(3,10):
        assert dynamic_layers(L,3)==slow_small(L,3)
    assert N(41,7)==353630 and N(41,8)==843944 and N(38,10)==2153308
    cache={}
    rows=[]
    maxq=0
    for ell in range(a.ell_min, a.ell_max+1):
        total=Fraction(0)
        strata=0
        for r in range(max(1,ceildiv(2*ell-29,3)),48):
            qcap=(3*r+29-2*ell)//5
            if qcap<0: continue
            L=H-r
            if r+2*ell<H or (L+1)//2>ell:
                raise AssertionError(("capture",ell,r))
            key=(L,qcap)
            if key not in cache:
                v=dynamic_layers(L,qcap)
                for q in range(qcap+1):
                    if sum(v[:q+1])!=N(L,q):
                        raise AssertionError(("count",L,q,sum(v[:q+1]),N(L,q)))
                cache[key]=v
            layers=cache[key]
            C=ceildiv((r+ell)*Z,U)
            for q,n in enumerate(layers):
                total+=Fraction(n,2**max(0,ell+q-C))
                strata+=1
            maxq=max(maxq,qcap)
        rows.append({"ell":ell,"upper":[total.numerator,total.denominator],
                     "below":total<TARGET,"strata":strata})
    result={"engine":"independent acyclic DP; no binomial formula used for capacity",
            "target":[TARGET.numerator,TARGET.denominator],
            "max_q":maxq,"cache_size":len(cache),"rows":rows}
    print(json.dumps(result,sort_keys=True,indent=2))
if __name__=="__main__": main()
