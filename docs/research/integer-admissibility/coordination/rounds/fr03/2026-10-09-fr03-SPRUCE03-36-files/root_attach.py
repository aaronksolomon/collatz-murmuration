#!/usr/bin/env python3
"""SPRUCE03/36 preregistered exact scalar-root-to-G3 integer path test.
Only three unchanged published BIRCH roots and SPRUCE G3 oldest states.
No S129 certification or original ARR selected membership is asserted."""
import sys

u,z=137528045312,80448749305
roots=[
 ("A",16098196493149089077939,
 2657048030578135196031744482758769227834813751052272825177271499064667812905681003396582138340483454268164938437,
 16061598777924485457641471),
 ("B",28792157307465274138629,
 135066169258164811621371813702260631994950327898846396727779381270771500067806519855056857060192177,
 28726701082335394589048831),
 ("C",8604359057155670349563,
 1489157452865968765984255097019306770964244374082112474014558207191954209841992865980790222017836163242135110810107693,
 8584797867018748235350015)
]
def v2(x):
    assert x>0
    return (x&-x).bit_length()-1
def m(t):
    return t + t*z//u
def root_check(name,x,oldest,source):
    t=0;X=x;B=0
    assert X%2 and 2**71+3<=X<2**75
    assert m(1)==1
    for t in range(1000):
        assert X>0 and X%2
        val=3*X+1
        e=v2(val)
        nxt=val>>e
        Lnext=m(t+1)-(B+e)
        if Lnext<0:
            return dict(id=name,status="FAIL",first_failure="negative_canonical_height",
                        edge_phase=t,current_state=str(X),forced_exponent=e,
                        max_allowed_exponent=m(t+1)-B,proposed_next_height=Lnext,
                        next_state=str(nxt))
        if nxt<2**71:
            return dict(id=name,status="FAIL",first_failure="physical_state_floor",
                edge_phase=t,current_state=str(X),forced_exponent=e,
                next_state=str(nxt),next_height=Lnext)
        B+=e;X=nxt
        if t+1==946 and X!=oldest:
            return dict(id=name,status="FAIL",first_failure="root_to_fixed_oldest_state_mismatch",
                phase=946,actual_root_trajectory_state=str(X),
                required_G3_oldest_state=str(oldest),height=Lnext)
        if t+1==1000 and X!=source:
            return dict(id=name,status="FAIL",first_failure="root_to_fixed_JH1_source_mismatch",
                phase=1000,actual_root_trajectory_state=str(X),
                required_JH1_source=str(source),height=Lnext)
    return dict(id=name,status="PASS",final_state=str(X),canonical_height=m(1000)-B)
if __name__=="__main__":
    print("Python",sys.version.split()[0],"exact integer root path; zero alternative roots")
    for args in roots:print(root_check(*args),flush=True)
    print("COMPLETE: precisely 3 unchanged candidate scalar roots",flush=True)
