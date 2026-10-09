#!/usr/bin/env python3
"""ASH03 PWC1 exact first-stopping-prefix weighted capacity, genuine ARR cone."""
import argparse
from collections import defaultdict
from fractions import Fraction
from math import comb

U=137528045312
Z=80448749305
MASS=Fraction(583575000,68)
LIMIT=100000

def ceildiv(a,b):
    return -(-a//b)

def N(L,Q):
    if Q<0:
        return 0
    return sum(comb(min(Q,L-2*j+1)+j-1,j-1)
               for j in range(ceildiv(L-Q,2),(L+1)//2+1))

def calculate(ell):
    total=Fraction(0)
    old=Fraction(0)
    units=0
    codes=0
    terms=0
    by_r=defaultdict(Fraction)
    largest=[]
    r0=max(1,ceildiv(2*ell-29,3))
    for r in range(r0,48):
        q=(3*r+29-2*ell)//5
        if q<0: continue
        L=85-r
        C=ceildiv((r+ell)*Z,U)
        count=0
        for j in range(ceildiv(L-q,2),(L+1)//2+1):
            assert 2 <= j <= ell
            high=min(q,L-2*j+1)
            for s in range(high+1):
                terms+=1
                assert terms<=LIMIT
                n=comb(s+j-2,j-2)
                count+=n
                Qmin=max(s,L-2*j)
                assert 0<=Qmin<=q
                h=max(0,ell+Qmin-C)
                if h<=9:
                    val=Fraction(n,1<<h)
                    total+=val
                    by_r[r]+=val
                    largest.append((val,r,j,s,n,h,Qmin,C))
        assert count==N(L,q),(ell,r,q,count,N(L,q))
        codes+=count
        for Q in range(q+1):
            h=max(0,ell+Q-C)
            old+=Fraction(N(L,Q),1<<h)
    print('ell=%d P=%s P_decimal=%.8f P_below_mass=%s prior_GCW=%s B_decimal=%.8f count=%d terms=%d' %
          (ell,str(total),float(total),total<MASS,str(old),float(old),codes,terms),flush=True)
    print('  by_r='+str([(r,str(v)) for r,v in sorted(by_r.items())]),flush=True)
    print('  top_terms='+str([(str(v),r,j,s,n,h,Qmin,C) for v,r,j,s,n,h,Qmin,C in sorted(largest,reverse=True)[:5]]),flush=True)
    return total,old

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--ell-min',type=int,required=True)
    parser.add_argument('--ell-max',type=int,required=True)
    a=parser.parse_args()
    assert 45<=a.ell_min<=a.ell_max<=52
    print('compulsory_floor='+str(MASS))
    out={e:calculate(e) for e in range(a.ell_min,a.ell_max+1)}
    assert out[49][1]==Fraction(190107935,16),(out[49][1],Fraction(190107935,16))
    assert out[50][1]==Fraction(1073201355,128),(out[50][1],Fraction(1073201355,128))
    print('prior B49/B50 checked; threshold comparisons exact',flush=True)

if __name__=='__main__':
    main()
