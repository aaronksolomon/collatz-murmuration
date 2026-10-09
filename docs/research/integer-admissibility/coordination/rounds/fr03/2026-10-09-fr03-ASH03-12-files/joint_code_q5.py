#!/usr/bin/env python3
"""ASH03: conditional genuine original-ARR selected Q>=5 code/phase union.

Preregistered domain: sibling joint-code-q5-run.md. Requires previously
published joint_code_phase.py, checked exact. No trajectories or invented roots.
"""
from fractions import Fraction as F
from joint_code_phase import U,Z,FLOOR,N,beta_upper,certificate

EXACT_J44 = F(
    29270876936048760200314656812998228691897905067839241,
    2854495385411919762116571938898990272765493248
)


def capacity_q5(ell):
    assert 42 <= ell <= 44
    ans=F(0)
    classes=[]
    for r in range(1,48):
        R=r+ell
        k,rem=divmod(R*Z,U)
        assert 0<rem<U
        beta=beta_upper(U-rem)
        qcone=(3*r+29-2*ell)//5
        if qcone<0:continue
        for h in range(10):
            low=min(qcone,h+k-ell)
            high=min(qcone,h+k+1-ell)
            if high<0:continue
            H=h+75
            assert r+2*ell>H
            L=H-r
            last=0
            for b in range(high+1):
                count=N(L,b)-last
                last=N(L,b)
                assert count>=0
                required=max(b,5)
                alpha=F(3**R,1<<(r+2*ell+required))
                if required<=low:
                    weight=min(F(1,1<<h),alpha)
                    side="low-compatible"
                elif required<=high:
                    weight=min(beta*F(1,1<<h),alpha)
                    side="high-only"
                else:
                    weight=F(0)
                    side="empty-Q5"
                part=count*weight
                ans+=part
                if ell==44 and part>0:
                    classes.append((part,r,h,b,required,count,side))
            assert last==N(L,high)
    return ans,classes


def main():
    print("ell,J_Q5_exact,J_min_only_exact,PC75_exact,compulsory_minus_J_Q5_plus_root,decision")
    for ell in range(42,45):
        tighter,classes=capacity_q5(ell)
        prior,pc75,slots,_,_=certificate(ell)
        assert tighter>=0 and tighter<=prior<=pc75
        if ell==44:
            assert prior==EXACT_J44
        margin=FLOOR-(tighter+1)
        print(f"{ell},{tighter},{prior},{pc75},{margin},{'CONTRADICTION' if margin>0 else 'NONFIRING'}",flush=True)
        if ell==44:
            for amount,r,h,b,m,count,side in sorted(classes,reverse=True)[:12]:
                print(f"TOP ell44 r={r} h={h} intrinsic_b={b} actual_min_Q={m} "
                      f"code_count={count} allowed={side} capacity={amount}",flush=True)
    print("Conditional on independent audit of ASH Q0..4 original-ARR actual subtype exclusion.",flush=True)


if __name__=="__main__":
    main()
