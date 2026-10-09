#!/usr/bin/env python3
"""FIR03 / 05 Run B. Exact finite Q=3 two-sided CRT hard-face falsification.

See the preregistered second run in run.md. Stops at the earliest CRT
candidate with 0<Y<=B_r, then checks every actual local odd successor gate.
"""
import json
from itertools import combinations_with_replacement
from math import comb

U=(1<<85)+(1<<45)
STATE_FLOOR=1<<71

def ceildiv(n,d):
    return -(-n//d)

def excess_positions(ell):
    return combinations_with_replacement(range(ell),3)

def word_defect(ell, positions):
    d={}
    for i in positions:
        d[i]=d.get(i,0)+1
    # A separate full-prefix recurrence, independent of the sparse sum.
    H=0
    power=1
    for i in range(ell):
        di=d.get(i,0)
        H=3*H + 4*power*((1<<di)-1)
        power<<=2+di
    # Sparse invariant with three increments only.
    sparse=0
    previous=0
    for i in sorted(d):
        di=d[i]
        sparse+=4*3**(ell-1-i)*(1<<(2*i+previous))*((1<<di)-1)
        previous+=di
    assert H==sparse,("H disagreement",ell,positions)
    return H,d

def valuation2(n):
    assert n>0
    return (n & -n).bit_length()-1

def verify_local(ell,r,d,Y):
    """Reconstruct actual integer states; no root/ARR membership assertion."""
    source=((Y+2)//(3**r))*(1<<r)-1
    assert (Y+2)%(3**r)==0 and source%2==1
    x=source
    states=[x]
    first_failure=None
    for j in range(r):
        num=3*x+1
        if valuation2(num)!=1:
            first_failure=["zero_gap_not_exact",j,valuation2(num)]
            break
        x=num>>1
        states.append(x)
    if first_failure is None and x!=Y+1:
        first_failure=["zero_run_terminal_mismatch",x,Y+1]
    if first_failure is None:
        for j in range(ell):
            e=2+d.get(j,0)
            num=3*x+1
            if valuation2(num)!=e:
                first_failure=["positive_letter_not_exact",j,e,valuation2(num)]
                break
            x=num>>e
            states.append(x)
    if first_failure is None and (x%4!=3 or valuation2(3*x+1)!=1):
        first_failure=["outgoing_reset_letter_not_one",x]
    if first_failure is None and min(states)<STATE_FLOOR:
        first_failure=["below_global_state_floor",min(states),STATE_FLOOR]
    if first_failure is None and not (0<source<U):
        first_failure=["outside_selected_source_upper",source,U]
    return dict(
        source=str(source),
        endpoint=str(x),
        state_count=len(states),
        min_state=str(min(states)),
        max_state=str(max(states)),
        local_edges_integral_and_exact=(first_failure is None),
        first_failed_gate=first_failure,
        omitted_gates=["original ARR membership","actual start and endpoint fine phases",
                       "licensed canonical root/head","incoming multi-change genealogy",
                       "other selected blocks and shared paths","period closure"])

def main():
    checked=0
    groups=[]
    for ell in range(52,59):
        E=2*ell+3
        m=1<<(E+2)
        inv3=pow(3**ell,-1,m)
        extra=1<<(E+1)
        rmin=max(1,ceildiv(2*ell+15-29,3))
        cnt_ell=0
        for r in range(rmin,48):
            t3=3**r
            mod=m*t3
            Br=t3*U//(1<<r)-2
            assert 0<Br<mod
            inv_t3=pow(t3,-1,m)
            cnt_r=0
            for pos in excess_positions(ell):
                H,d=word_defect(ell,pos)
                b=(H+extra)*inv3%m
                t=(b+2)*inv_t3%m
                Y=(-2+t3*t)%mod
                assert Y%m==b and (Y+2)%t3==0
                checked+=1
                cnt_r+=1
                if 0<Y<=Br:
                    candidate=dict(ell=ell,Q=3,r=r,positions=list(pos),
                                   integer_upper_bound=str(Br),
                                   CRT_source_intermediate_Y=str(Y),
                                   CRT_modulus=str(mod),
                                   tests_before_first_survivor=checked)
                    candidate["actual_local_path"]=verify_local(ell,r,d,Y)
                    print(json.dumps({"outcome":"FIRST_CRT_SURVIVOR",
                                      "groups_finished":groups,
                                      "candidate":candidate},indent=2))
                    return
            assert cnt_r==comb(ell+2,3)
            cnt_ell+=cnt_r
        groups.append(dict(ell=ell,rmin=rmin,cases=cnt_ell))
    print(json.dumps({"outcome":"NO_CRT_SURVIVOR","groups":groups,
                      "total_cases":checked,
                      "scope":"ell52..58 Q=3 original ARR cone, independent finite CRT",
                      "remaining":"other Q/length, canonical head/phase/paths"},indent=2))

if __name__=="__main__":
    main()
