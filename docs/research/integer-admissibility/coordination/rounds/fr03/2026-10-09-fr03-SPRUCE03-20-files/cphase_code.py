#!/usr/bin/env python3
"""SPRUCE03/20: proper phase-split, same absolute stopped-source capacity."""
from math import comb
from fractions import Fraction
U=137528045312
Z=80448749305
MASS=Fraction(583575000,68)
def ceildiv(a,b): return -((-a)//b)
def codes(L,q):
    if q<0: return 0
    assert L>0
    return sum(comb(min(q,L-2*j+1)+j-1,j-1)
               for j in range(max(1,ceildiv(L-q,2)),(L+1)//2+1)
               if min(q,L-2*j+1)>=0)
assert codes(41,8)==843944
assert codes(40,9)==1580345
assert codes(38,10)==2153308
def phase_beta(t):
    assert 0<t<1
    return 1-Fraction(4,7)*t if t<=Fraction(1,2) else Fraction(13,14)-Fraction(3,7)*t
def calc(ell):
    phase=plain=gcw=Fraction(0)
    elig=0;bad=[];rows=[]
    for r in range(1,48):
        R=r+ell; k=R*Z//U; tau=U-R*Z%U
        assert 0<tau<U
        beta=phase_beta(Fraction(tau,U))
        qcone=(3*r+29-2*ell)//5
        for Q in range(qcone+1):
            hmin=max(0,ell+Q-k-1)
            gcw+=Fraction(codes(85-r,Q),1<<hmin)
        for h in range(10):
            qlo=min(qcone,h+k-ell)
            qhi=min(qcone,h+k+1-ell)
            if qhi<0: continue
            H=h+75
            if r+2*ell<=H:
                bad.append((r,h,qhi,H));continue
            nhi=codes(H-r,qhi);nlo=codes(H-r,qlo)
            assert nhi>=nlo>=0
            val=Fraction(1,1<<h)*(beta*nhi+(1-beta)*nlo)
            assert val<=Fraction(nhi,1<<h)
            plain+=Fraction(nhi,1<<h);phase+=val
            elig+=1;rows.append((r,h,qlo,qhi,tau,beta,nhi,nlo,val))
    return phase,plain,gcw,elig,bad,rows
def main():
    print("SPRUCE03/20 row u,z",U,Z,"genuine compulsory mass >",MASS)
    for ell in range(41,48):
        phase,plain,gcw,elig,bad,rows=calc(ell)
        assert not bad,(ell,bad)
        assert phase<=plain
        pred=phase+1
        print(f"ell={ell} eligible={elig} phase-bound={phase} (+root1={pred}) "
              f"plain-h75={plain} GCW85-exact-Q={gcw} margin={MASS-pred} "
              f"status={'EXCLUDED' if pred<MASS else 'NONFIRING'}")
        if ell in (44,45):
            by_r={}
            for r,h,qlo,qhi,tau,beta,nhi,nlo,val in rows:
                by_r[r]=by_r.get(r,Fraction(0))+val
            for r,v in sorted(by_r.items()):
                print(f"  ell={ell} r={r} phase-weight-upper={v}")
    print("done; no noncaptured strata")
if __name__=="__main__":main()
