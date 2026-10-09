#!/usr/bin/env python3
"""ASH03 JCP1: same-stop-code intrinsic excess and mechanical phase union.

Prerecorded domain/results rules: sibling joint-code-phase-run.md, published
before this script and before numerical execution. This is a necessary capacity
for one hypothetical genuine original ARR selected population, NOT trajectories.
"""
from fractions import Fraction as F
from math import comb

U, Z = 137528045312, 80448749305
FLOOR = F(583575000, 68)
assert 0 < Z < U


def N(L, q):
    if q < 0:
        return 0
    assert 0 < L < 85
    return sum(comb(min(q,L-2*j+1)+j-1, j-1)
               for j in range(max(2,-(-(L-q)//2)),(L+1)//2+1)
               if min(q,L-2*j+1)>=0)


def beta_upper(tau):
    v=F(tau,U)
    assert 0<v<1
    return (1-F(4,7)*v if 2*v<=1 else F(13,14)-F(3,7)*v)


def certificate(ell):
    assert 36<=ell<=44
    joint, pc75 = F(0), F(0)
    slots = 0
    topped = []
    strata = []
    for r in range(1,48):
        R = r+ell
        k,t = divmod(R*Z,U)
        assert 0<t<U
        beta=beta_upper(U-t)
        qcone=(3*r+29-2*ell)//5
        if qcone<0:
            continue
        for h in range(10):
            low=min(qcone,h+k-ell)
            high=min(qcone,h+k+1-ell)
            if high<0:
                continue
            H=h+75
            assert r+2*ell>H, ("missing source capture",ell,r,h)
            L=H-r
            nlo=N(L,low)
            nhi=N(L,high)
            pc_val=F(1,1<<h)*(beta*nhi+(1-beta)*nlo)
            pc75+=pc_val
            prior=0
            local=F(0)
            assert (nhi>=nlo>=0)
            for b in range(high+1):
                now=N(L,b)
                d=now-prior
                prior=now
                assert d>=0
                alpha=F(3**R,1 << (r+2*ell+b))
                if b<=low:
                    candidate=min(F(1,1<<h),alpha)
                    side="low-compatible"
                else:
                    candidate=min(beta*F(1,1<<h),alpha)
                    side="high-only"
                amount=candidate*d
                local+=amount
                if ell==44 and amount>0:
                    topped.append((amount,r,h,b,d,side))
                slots+=d
            assert prior==nhi
            assert local<=pc_val,(ell,r,h,local,pc_val)
            joint+=local
            if ell==44:
                strata.append((local,r,h,low,high,nhi))
    assert joint<=pc75, (ell,joint,pc75)
    return joint,pc75,slots,topped,strata


def main():
    assert N(41,8)==843944 and N(40,9)==1580345
    print("ell,J_exact,PC75_exact,improvement,compulsory_minus_J_plus_root,selected_face",flush=True)
    for ell in range(36,45):
        J,B,slots,topped,strata=certificate(ell)
        margin=FLOOR-(J+1)
        print(f"{ell},{J},{B},{B-J},{margin},{'CONTRADICTION' if margin>0 else 'NONFIRING'}",flush=True)
        if ell==44:
            print("ell44 formal-code slots",slots,flush=True)
            for amount,r,h,b,d,side in sorted(topped,reverse=True)[:12]:
                print(f"  TOP-CODE r={r} h={h} forced_b={b} codes={d} side={side} weighted_upper={amount}",flush=True)
            for val,r,h,lo,hi,sz in sorted(strata,reverse=True)[:12]:
                print(f"  TOP-(r,h) r={r} h={h} Qcaps=({lo},{hi}) Nhi={sz} weighted_upper={val}",flush=True)


if __name__=="__main__":
    main()
