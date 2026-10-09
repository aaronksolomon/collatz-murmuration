#!/usr/bin/env python3
"""FIR03 Run C, preregistered: original ARR ell=58 Q=4 source-core test.

Exhausts all weak compositions of 4 into 58 actual positive exponents and
renewals 36..47, stops at the first small actual source-core residue.
No canonical root/head, phase, or full-cycle orbit is generated.
"""
import json
from itertools import combinations_with_replacement
from math import comb

ELL=58
Q=4
E=2*ELL+Q
M=1<<(E+2)
U=(1<<85)+(1<<45)
FLOOR=1<<71

def v2(n):
    assert n>0
    return (n & -n).bit_length()-1

def word_H(pos):
    d={}
    for j in pos:
        d[j]=d.get(j,0)+1
    h=0
    factor=1
    for j in range(ELL):
        dj=d.get(j,0)
        h=3*h+4*factor*((1<<dj)-1)
        factor<<=2+dj
    sparse=0
    used=0
    for j in sorted(d):
        dj=d[j]
        sparse+=4*3**(ELL-1-j)*(1<<(2*j+used))*((1<<dj)-1)
        used+=dj
    assert h==sparse,("H mismatch",pos)
    return h,d

def check_local(t,r,d,H):
    x=(1<<r)*t-1
    Y=3**r*t-2
    states=[x]
    wrong=None
    for j in range(r):
        n=3*x+1
        if v2(n)!=1:
            wrong=["zero_run_gap",j,v2(n)]
            break
        x=n>>1
        states.append(x)
    if wrong is None and x!=Y+1:
        wrong=["intermediate_postzero_mismatch",x,Y+1]
    if wrong is None:
        for j in range(ELL):
            e=2+d.get(j,0)
            n=3*x+1
            if v2(n)!=e:
                wrong=["positive_gap",j,e,v2(n)]
                break
            x=n>>e
            states.append(x)
    if wrong is None and (x%4!=3 or v2(3*x+1)!=1):
        wrong=["outgoing_reset_gap",x]
    if wrong is None and min(states)<FLOOR:
        wrong=["state_floor",str(min(states))]
    if wrong is None and states[0]>=U:
        wrong=["source_physical_ceiling",str(states[0])]
    return {"source":str(states[0]),"postzero_Y":str(Y),
            "terminal":str(x),"all_local_gates":wrong is None,
            "first_failed_gate":wrong,"num_states":len(states),
            "min_state":str(min(states)),
            "unverified":["one S129 licensed root/head","actual fine-phase clock",
                          "original ARR packet membership","incoming multi-change genealogy",
                          "shared paths across packet","cyclic endpoint closure"]}

def main():
    assert comb(ELL+Q-1,Q)==521855
    rmin=(2*ELL+5*Q-29+2)//3
    assert rmin==36
    rdata=[(r,pow(3**(r+ELL),-1,M),U//(1<<r)) for r in range(rmin,48)]
    tested=0
    words=0
    base=(1<<(E+1)) + 2*3**ELL
    for pos in combinations_with_replacement(range(ELL),Q):
        H,d=word_H(pos)
        words+=1
        rhs=(H+base)%M
        for r,inv,cap in rdata:
            t=(rhs*inv)%M
            tested+=1
            if words<=20:
                # An independent original two-CRT check of the same source.
                y=3**r*t-2
                b=(H+(1<<(E+1)))*pow(3**ELL,-1,M)%M
                assert y%M==b and (y+2)%(3**r)==0
            if 0<t<=cap:
                ans={"outcome":"FIRST_SOURCE_CORE_SURVIVOR",
                     "ell":ELL,"Q":Q,"r":r,"positions":list(pos),
                     "tests_before_survivor":tested,"source_core_t":str(t),
                     "source_core_cap":str(cap),
                     "actual_local_path":check_local(t,r,d,H)}
                print(json.dumps(ans,indent=2))
                return
    assert words==521855 and tested==6262260
    print(json.dumps({"outcome":"NO_SOURCE_CORE_SURVIVOR",
                      "ell":ELL,"Q":Q,"r_range":[rmin,47],
                      "words":words,"cases":tested,
                      "necessary_original_ARR_selected_subtype":"empty pending review",
                      "unexcluded":"ell58 Q>=5, ell<=57, heads, shared paths, cycles"},
                     indent=2))

if __name__=="__main__":
    main()
