#!/usr/bin/env python3
"""ASH03 independent exact Fraction audit of SPRUCE03 PC75 original ARR bound."""
from argparse import ArgumentParser
from collections import defaultdict
from fractions import Fraction
from math import comb

U=137528045312
Z=80448749305
FLOOR=Fraction(583575000,68)
OPS_LIMIT=100000
ops=[0]

def ceildiv(a,b):
    return -(-a//b)

def N1(L,q):
    if q<0: return 0
    j0=max(1,ceildiv(L-q,2))
    return sum(comb(min(q,L-2*j+1)+j-1,j-1)
               for j in range(j0,(L+1)//2+1))

def N2(L,q):
    if q<0: return 0
    ans=0
    for j in range(max(1,ceildiv(L-q,2)),(L+1)//2+1):
        m=min(q,L-2*j+1)
        assert j>=2
        for s in range(m+1):
            ops[0]+=1
            assert ops[0]<=OPS_LIMIT
            ans+=comb(s+j-2,j-2)
    return ans

def N(L,q):
    x=N1(L,q)
    y=N2(L,q)
    assert x==y,("R6/N discrepancy",L,q,x,y)
    return x

def b_upper(v):
    if v<=Fraction(1,2):
        return 1-Fraction(4,7)*v
    return Fraction(13,14)-Fraction(3,7)*v

def eval_ell(ell):
    B=Fraction(0)
    V=Fraction(0)
    sections=defaultdict(Fraction)
    active=0
    for r in range(1,48):
        R=r+ell
        k,t=divmod(R*Z,U)
        assert 0<t<U
        tau=U-t
        v=Fraction(tau,U)
        beta=b_upper(v)
        assert 0<beta<=1
        qcone=(3*r+29-2*ell)//5
        for h in range(10):
            H=h+75
            L=H-r
            assert L>0
            qlo=min(qcone,h+k-ell)
            qhi=min(qcone,h+k+1-ell)
            nlo=N(L,qlo)
            nhi=N(L,qhi)
            assert 0<=nlo<=nhi
            part=Fraction(1,1<<h)*(beta*nhi+(1-beta)*nlo)
            B+=part
            if part>0:
                active+=1
                sections[r]+=part
            V+=Fraction(nhi,1<<h)
    print("ell=%d B=%s (%.8f) B_plus_one_below_floor=%s V=%s (%.8f) active=%d" %
          (ell,B,float(B), B+1<FLOOR,V,float(V),active),flush=True)
    print("  top_r="+repr([(r,str(f)) for r,f in sorted(sections.items(),key=lambda x:x[1],reverse=True)[:7]]),flush=True)
    return B,V

def main():
    p=ArgumentParser()
    p.add_argument("--ell-min",type=int,required=True)
    p.add_argument("--ell-max",type=int,required=True)
    a=p.parse_args()
    assert 44<=a.ell_min<=a.ell_max<=47
    out={}
    for ell in range(a.ell_min,a.ell_max+1):
        out[ell]=eval_ell(ell)
    expected={
       44:Fraction(634391158453785979889,61612564299776),
       45:Fraction(125292584731082421473,15403141074944),
       46:Fraction(49363946710860102891,7701570537472),
       47:Fraction(308713505614028614579,61612564299776)
    }
    for ell in out:
        assert out[ell][0]==expected[ell],("published fraction mismatch",ell,out[ell][0],expected[ell])
    if 47 in out:
        assert out[47][1]==Fraction(1419368893,256)
    if 45 in out:
        delta=FLOOR-(out[45][0]+1)
        assert delta==Fraction(117247810920811760911,261853398274048)
        print("ell45 margin exact="+str(delta),flush=True)
    print("exact published 44–47 and unsplit V47 fractions checked; operations="+str(ops[0]),flush=True)

if __name__=="__main__":
    main()
