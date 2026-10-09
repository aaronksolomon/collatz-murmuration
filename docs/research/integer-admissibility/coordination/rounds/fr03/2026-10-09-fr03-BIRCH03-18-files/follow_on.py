#!/usr/bin/env python3
"""BIRCH03/18: deterministic second full reset block from *unchanged* JH1 witnesses.

Run only after this source and matching run.md are published. Stdlib; no search,
independent source selection, S129 admission, or genuine-cycle claim.
"""
from fractions import Fraction
import json,sys

n,u,z=217976794617,137528045312,80448749305
s,h,r,ell,Q=1000,9,22,33,5
MAX_EXTRA=128
FLOOR=1<<71
BSTAR=Fraction(21218888209,10)
WITNESSES=[
("A",16061598777924485457641471,16098196493149089077939,282922955215528245469111,[(0,3),(11,1),(15,1)]),
("B",28726701082335394589048831,28792157307465274138629,506017070665345645588567,[(0,2),(3,1),(19,1),(24,1)]),
("C",8584797867018748235350015,8604359057155670349563,151220088114962065134535,[(0,2),(6,1),(22,2)]),
]

def v2(a):
    assert a>0
    return (a&-a).bit_length()-1

def U(t):
    return (t*z)//u

def roundmap(Z,R,G):
    den=1<<(R+G+1)
    return 2*((3**R*Z+den-1)//den)

def test_case(label,X,x,Y_expected,entries):
    d=[0]*ell
    for pos,count in entries:d[pos]=count
    assert sum(d)==Q
    letters=[1]*r+[2+v for v in d]
    t=s; L=h; cur=X
    m=s+U(s)
    A=Fraction(3**s,1<<(m-h))
    P=Fraction(cur,1)/A-x
    assert 2<=P<4
    def advance(phase,state,height,scale,clock,e):
        ev=v2(3*state+1)
        if ev!=e:raise ValueError("invalid exact exponent")
        nxt=(3*state+1)//(1<<e)
        newL=height+1+(U(phase+1)-U(phase))-e
        newA=scale*Fraction(3,1<<e)
        newP=clock+Fraction(1,3)/scale
        assert newP==Fraction(nxt,1)/newA-x
        err = None
        if newL<0: err="negative_canonical_height"
        elif nxt<FLOOR: err="state_below_physical_floor"
        elif nxt%2==0 or nxt%3==0:err="non_odd_or_divisible_3"
        elif not (0<newP<200):err="phase_clock_outside_safe_bound"
        return phase+1,nxt,newL,newA,newP,err
    # Recompute exactly the original 55-letter block; no reparsing previous run.
    for e in letters:
        t,cur,L,A,P,err=advance(t,cur,L,A,P,e)
        if err:raise ValueError("original certificate failed: "+err)
    if cur!=Y_expected or L!=4 or v2(3*cur+1)!=1:
        raise ValueError("original reset mismatch")
    if roundmap(X+1,r+ell,ell+Q)!=cur+1:
        raise ValueError("original R5 mismatch")
    source2=cur;source2phase=t; source2height=L
    block_exps=[]
    phase_clock_max_ok=True
    r2=ell2=q2=0
    state="zeros"
    outcome=None
    while len(block_exps)<MAX_EXTRA:
        e=v2(3*cur+1)
        if state=="zeros":
            if e==1:
                r2+=1
            else:
                if r2==0:
                    outcome={"status":"not_reset_at_start","phase":t}
                    break
                state="positive"
                ell2+=1; q2+=e-2
        else:
            if e==1:
                outcome={"status":"second_complete","second_r":r2,
                         "second_ell":ell2,"second_Q":q2,
                         "second_source_phase":source2phase,
                         "second_endpoint_phase":t,
                         "second_source_integer":str(source2),
                         "second_endpoint_integer":str(cur),
                         "second_source_height":source2height,
                         "second_endpoint_height":L,
                         "second_exponents":block_exps,
                         "R5_verified":roundmap(source2+1,r2+ell2,ell2+q2)==cur+1}
                # Verify terminal outgoing e=1 on the same state and root.
                if e!=1:raise ValueError("terminal exponent not one")
                nt,nx,nL,nA,nP,err=advance(t,cur,L,A,P,e)
                outcome["following_reset_edge_actual"]=err is None
                outcome["following_state"]=str(nx)
                outcome["following_phase"]=nt
                outcome["following_height"]=nL
                if err:outcome["first_failed_gate"]=err
                break
            ell2+=1; q2+=e-2
        nt,nx,nL,nA,nP,err=advance(t,cur,L,A,P,e)
        block_exps.append(e)
        if err:
            outcome={"status":"failed_before_second_reset",
                     "first_failed_gate":err,"failed_edge_from_phase":t,
                     "failed_edge_exponent":e,
                     "before_height":L,"after_height":nL,
                     "after_integer":str(nx),
                     "second_r_so_far":r2,"second_ell_so_far":ell2,
                     "second_Q_so_far":q2,
                     "verified_exponents_so_far":block_exps}
            break
        t,cur,L,A,P=nt,nx,nL,nA,nP
    if outcome is None:
        outcome={"status":"cap_before_reset","second_r":r2,
                 "second_ell":ell2,"second_Q":q2,
                 "verified_exponents_so_far":block_exps}
    outcome.update({"witness":label,"scalar_root_x":str(x),
                    "first_packet_length":r+ell,
                    "same_actual_first_endpoint":str(source2),
                    "same_source_unchanged":True,
                    "max_additional_edges":MAX_EXTRA,
                    "not_S129_licensed":True,
                    "not_original_ARR_selected_mass":True,
                    "no_global_cycle_closure":True})
    return outcome

def main():
    ans=[test_case(*w) for w in WITNESSES]
    print(json.dumps({"run":"BIRCH03/18","python":sys.version.split()[0],
                       "fixed_inputs":len(WITNESSES),"result":ans},
                      sort_keys=True,indent=2))
if __name__=="__main__":main()
