#!/usr/bin/env python3
"""WILLOW03/20 independent exact rational source/phase JCB49 reviewer."""
from fractions import Fraction as F
from math import comb
u,z,H=137528045312,80448749305,85
threshold=F(145893750,17)
loglower=2*(F(1,3)+F(1,81)+F(1,1215)+F(1,15309))
def n_independent(L,Q):
    ans=0
    for j in range(1,(L+1)//2+1):
        if 2*j+Q<L: continue
        cap=min(Q,L-2*j+1)
        for s in range(max(0,cap+1)):
            ans+=int(s==0) if j==1 else comb(s+j-2,j-2)
    return ans
def n_closed(L,Q):
    jmin=max(1,(L-Q+1)//2)
    return sum(comb(min(Q,L-2*j+1)+j-1,j-1)
      for j in range(jmin,(L+1)//2+1) if min(Q,L-2*j+1)>=0)
def denom(a):
    t=a*loglower
    return 1+t+t*t/2+t*t*t/6
def run(ell):
    total=F(0); terms=[]
    rmin=max(1,-(-(2*ell-29)//3))
    for r in range(rmin,48):
        integer,rem=divmod((r+ell)*z,u)
        assert rem>0
        f=F(rem,u)
        for Q in range((3*r+29-2*ell)//5+1):
            N=n_independent(H-r,Q)
            assert N==n_closed(H-r,Q)
            G=ell+Q
            if G<=integer:
                weight=F(1)
            else:
                h=G-integer-1
                weight=F(1,1<<h)/denom(1-f)
            charge=N*weight
            total+=charge
            terms.append((charge,r,Q,N))
    return total,sorted(terms,reverse=True)
def ceil(x):
    return (x.numerator+x.denominator-1)//x.denominator
def main():
    assert loglower==F(53056,76545)
    assert n_independent(41,7)==353630
    assert n_independent(41,8)==843944
    assert n_independent(38,10)==2153308
    print("source_ratio",z,u,"H",H,"ln2_lower",loglower,"threshold",threshold)
    for ell in [48,49,50]:
        s,terms=run(ell)
        print("ell",ell,"termcount",len(terms),"taylor3_upperceil",ceil(s),"fires",s<threshold)
        if ell==49:
            assert ceil(s)==8510887 and s<threshold
            print("ell49_exact_upper",s,"strict_margin",threshold-s)
        if ell==48:
            assert ceil(s)==11711610
            print("ell48_top5_rQ_N",[(r,Q,N) for _,r,Q,N in terms[:5]])
    print("PASS independent code count and rational J certificate")
if __name__=="__main__":main()
