#!/usr/bin/env python3
"""SPRUCE03 / 08-files: source-first independent-implementation SJC1 parity check.

See run.md prerecord; not an independent noncoauthor audit.
Enumerates full ordered positive words Q=0,1,2 and licensed r, ell52..63.
No sparse defect numerator or 3-adic inverse/CRT routines are imported.
"""
import hashlib
from itertools import combinations_with_replacement
from pathlib import Path

U_BOUND=(1<<85)+(1<<45)
MAX_CASES=400_000
assert 0<U_BOUND<(1<<86)

def positive_word_numerator(ell,positions,powers3):
    d=[0]*ell
    for j in positions:
        d[j]+=1
    prefix=0
    rho=0
    for j in range(ell):
        rho += powers3[ell-1-j] << prefix
        prefix += 2+d[j]
    return rho,prefix

def main():
    cases=0; found=0; per_group=[]
    for ell in range(52,64):
        p3=[3**j for j in range(ell+1)]
        for Q in range(3):
            E=2*ell+Q
            m=1<<(E+2)
            rhs_const=3*(1<<E)+p3[ell]
            rmin=max(1,(2*ell+5*Q-29+2)//3)
            rs=list(range(rmin,48))
            # Source-first mod-2 inverse; not SJC1's mod-3 lifting.
            inv={r:pow(pow(3,r+ell,m),-1,m) for r in rs}
            bound={r:U_BOUND>>r for r in rs}
            assert all(m > bound[r] for r in rs)
            wc=0; survivors=0
            for positions in combinations_with_replacement(range(ell),Q):
                wc+=1
                rho,exp_sum=positive_word_numerator(ell,positions,p3)
                assert exp_sum==E
                rhs=(rhs_const-rho)%m
                for r in rs:
                    cases+=1
                    assert cases<=MAX_CASES
                    j=(rhs*inv[r])%m
                    if 1<=j<=bound[r]:
                        survivors+=1
                        found+=1
                        xv=(j<<r)-1
                        yp=p3[r] *j-1 if r<=ell else 3**r*j-1
                        assert 0<xv<U_BOUND
                        total=p3[ell]*yp+rho
                        assert total%(1<<E)==0
                        xend=total>>E
                        assert xend%4==3
                        print("SURVIVOR",ell,Q,r,positions,
                              "j",j,"source",xv,"after_zero",yp,
                              "end",xend,flush=True)
            expected=(1 if Q==0 else ell if Q==1 else ell*(ell+1)//2)
            assert wc==expected
            per_group.append((ell,Q,rmin,wc,len(rs),wc*len(rs),survivors))
            print(f"ell={ell} Q={Q} r={rmin}..47 words={wc} tests={wc*len(rs)} survivors={survivors}",flush=True)
    assert len(per_group)==36
    print("TOTAL",cases,"survivors",found,flush=True)
    # A 0 survivor result is not proof of correct implementation; independent audit pending.

if __name__=="__main__":
    main()
