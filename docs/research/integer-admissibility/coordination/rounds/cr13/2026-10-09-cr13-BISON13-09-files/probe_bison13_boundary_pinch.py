#!/usr/bin/env python3
"""BISON13/09 preregistered one-word boundary-root pinch and proper swap.

Uses exactly ORCA13/05's sample-2 word via the companion BISON checker.
No full-cycle integer search; all interval/modular arithmetic is exact.
"""
from __future__ import annotations
from hashlib import sha256
import probe_bison13_absorbed_nearreturn as base

U,N,K,A,D=base.U,base.N,base.K,base.A,base.D
HSTAR=9
START,STOP=459,1377

def data(b):
    L,E,rho,mech=base.full_word(b)
    H=[0];prefix=0
    for t,bit in enumerate(b,1):
        prefix+=bit;H.append(t*K//U-prefix)
    return H,L,E,rho,mech

def pinch(b,rotation,interior):
    H,L,E,rho,mech=data(b)
    P=UI=0;pow3=3**(U-1)
    for t in range(U):
        if t in interior:
            assert H[t]>=HSTAR,(t,H[t])
            m=t*N//U
            q=t*K//U
            r=(t*A*K)//U-A*q
            exponent=m-r-A*HSTAR
            assert exponent>=0,(t,exponent)
            UI+=(1<<exponent)*pow3
        else:
            P+=(1<<E[t])*pow3
        pow3//=3
    assert 0<rho-P<=UI and UI>0
    xpartial=P//D+1
    residual=D*xpartial-P
    return P,UI,xpartial,residual,H,L,E,rho,mech

def main():
    b,H,rotation=base.word_two()
    interior={(t-rotation)%U for t in range(START,STOP)}
    assert len(interior)==STOP-START
    assert all(H[t]>=HSTAR for t in interior)
    P,UI,xpartial,residual,H,L,E,rho,mech=pinch(b,rotation,interior)
    assert UI<D,"finite row did not activate unique root"
    root,r,J,obs=base.crt_root(b,rho,2)
    print("row",(A,U,K,N),"rotation",rotation,"word SHA256",
          sha256(bytes(b)).hexdigest())
    print("interior size",len(interior),"boundary size",U-len(interior),
          "min interior H",min(H[t] for t in interior),
          "Hstar",HSTAR)
    print("exact cap UI<D",UI<D,"UI bits",UI.bit_length(),
          "D bits",D.bit_length(),
          "UI/D approximation",UI/D)
    print("partial floor",P//D,"candidate root xpartial",xpartial,
          "residual positive",residual>0,
          "residual<=UI",residual<=UI,
          "residual/D approximation",residual/D)
    print("same boundary CRT depth2",r,J,
          "candidate root mod J",xpartial%J,
          "residue match",xpartial%J==r,
          "prior near-root witness",root)
    # Fully determine the source word's no-zero certificate without
    # recomputing the unknown interior when selecting xpartial.
    assert residual>UI or xpartial%J!=r
    # First prescribed legal alternative with exactly the same
    # high corridor, boundary heights, and row/quotas.
    pair=next(i for i in range(U-1)
              if i in interior and i+1 in interior and b[i]==1 and b[i+1]==0)
    b2=b.copy();b2[pair],b2[pair+1]=0,1
    P2,UI2,xpartial2,residual2,H2,L2,E2,rho2,mech2=pinch(
        b2,rotation,interior)
    assert P2==P and UI2==UI and xpartial2==xpartial
    assert residual2==residual
    assert all(H2[t]==H[t] and E2[t]==E[t] for t in range(U)
               if t not in interior)
    assert sum(b)==sum(b2)==K and min(H2)>=0
    assert rho2!=rho
    assert rho2-rho==-(7*(1<<(E[pair+1]-3))*3**(U-2-pair))
    try:
        bands=base.factor_band_check(b2,L2,mech2)
        bandmsg=f"passed {bands}/{bands}"
    except AssertionError as err:
        bandmsg=f"first band failure {str(err)[:200]}"
    print("proper interior-only adjacent swap",pair,
          "old/new b",([b[pair],b[pair+1]],[b2[pair],b2[pair+1]]),
          "old/new word SHA256",sha256(bytes(b)).hexdigest(),
          sha256(bytes(b2)).hexdigest(),
          "same boundary+cap",P2==P and UI2==UI,
          "same nonattainment certificate",residual>UI,
          "new full-band check",bandmsg)

if __name__=="__main__":
    main()
