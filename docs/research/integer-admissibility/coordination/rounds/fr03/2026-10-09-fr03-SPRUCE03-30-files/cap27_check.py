#!/usr/bin/env python3
"""CAP27: independent direct-vs-closed exact uncaptured mass certificate.
No trajectory, head or phase generation; stdlib only."""
from fractions import Fraction as F
from math import comb
def rmin(l,q): return max(1,(2*l+5*q-29+2)//3)
def hmin(l,q): return rmin(l,q)+q+2*l-74
def fac(j):
    if j>9: return F(0)
    n=10-max(0,j)
    return F(n,2**j) if j>=0 else F(n*2**(-j))
def closed(l):
    return sum((comb(l+q-1,q)*fac(hmin(l,q)) for q in range(13)),F(0))
def direct(l):
    val=F(0); strata=0
    for q in range(13):
        ways=comb(l+q-1,q)
        for h in range(10):
            for r in range(rmin(l,q),48):
                E=r+2*l+q; H=h+75
                if E>=H: break
                strata+=1
                assert strata<=50000
                val+=ways*F(2**max(0,H-E-2),2**h)
    return val,strata
def main():
    print('ell,closed,direct,uncaptured_strata',flush=True)
    for l in range(27,36):
        v=closed(l);w,n=direct(l)
        assert v==w,(l,v,w)
        print(l,v,w,n,sep=',',flush=True)
        if l==27:
            print('Q,hmin,wordcount,contribution',flush=True)
            for q in range(13):
                f=fac(hmin(l,q))
                if f: print(q,hmin(l,q),comb(l+q-1,q),comb(l+q-1,q)*f,sep=',',flush=True)
    for l,num,den in [(27,14580805,8),(31,2299,8),(32,155,8),(33,119,128),(34,3,128),(35,0,1)]:
        assert closed(l)==F(num,den),(l,closed(l))
    assert all(closed(l+1)<closed(l) for l in range(27,35))
    print('PASS all exact arithmetic and monotonicity',flush=True)
if __name__=='__main__': main()
