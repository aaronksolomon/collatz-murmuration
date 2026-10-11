#!/usr/bin/env python3
"""KITE14 / CR14/07: exact fixed BISON14-C1 and physical PIN audit; stdlib."""
import json
import math
import platform
import time
from pathlib import Path
from functools import reduce

START = time.perf_counter()
X0 = (175,263,395,593,445,167,251,377,283,221,83,125,47,71,107,161,121)
E0 = (1,1,1,2,3,1,1,2,1,3,1,3,1,1,1,2,2)
assert len(X0)==len(E0)==17
CUT = 9
ROTATE = 12

def valu2(v):
    assert v>0
    c = 0
    while v%2==0:
        c+=1
        v//=2
    return c

def reduced_map(v):
    return (3*v+1)//(2**valu2(3*v+1))

def numerator(word):
    r = 0
    prefix = 0
    length = len(word)
    for j, ej in enumerate(word):
        r += 2**prefix * 3**(length-1-j)
        prefix += ej
    return r

def block(word):
    return 2**sum(word), 3**len(word), numerator(word)

def exact_pin(eword,t,s):
    u=len(eword)
    past=tuple(eword[(t-s+j)%u] for j in range(s))
    exp=sum(past)
    mod=3**s
    return (numerator(past)*pow(2**exp,-1,mod))%mod

def depth_from_cap(cap_num,mod_base):
    s=1
    while mod_base*3**s<cap_num:
        s+=1
    return s

def check():
    x=X0[ROTATE:]+X0[:ROTATE]
    e=E0[ROTATE:]+E0[:ROTATE]
    u=len(x); n=sum(e); z=n-u
    D=2**n-3**u
    assert (u,n,z,D)==(17,27,10,5077565)
    assert math.gcd(u,z)==1
    assert reduce(math.gcd,(ei-1 for ei in e))==1
    assert len(set(x))==u and min(x)==x[0]==47 and all(v>1 and v%2==1 and v%3!=0 for v in x)
    expect=(1,1,1,2,2,1,1,1,2,3,1,1,2,1,3,1,3)
    assert e==expect,(e,expect)
    L=[];prefix=0
    for t in range(u):
        L.append((t*n)//u-prefix)
        prefix+=e[t]
    assert prefix==n and min(L)>=0 and L==[0,0,1,1,1,0,1,2,2,2,0,1,2,1,2,0,1]
    mechanical=sum(2**((t*n)//u)*3**(u-1-t) for t in range(u))
    assert mechanical==548440271
    caps=[2**(h+1)*mechanical for h in L]
    margins=[cap-D*v for cap,v in zip(caps,x)]
    assert min(margins)==208306667 and all(v>0 for v in margins)
    rho=numerator(e)
    assert rho==300148531 and rho-D*x[0]==61502976
    T=[reduced_map(v) for v in X0]
    assert all(valu2(3*state+1)==exp for state,exp in zip(X0,E0))
    true_edges=[i for i in range(u) if T[i]==X0[(i+1)%u]]
    assert len(true_edges)==15 and [i for i in range(u) if i not in true_edges]==[8,16]
    assert T[8]==425 and T[16]==91
    assert math.prod(T)==math.prod(X0)
    P1,A1,B1=block(E0[:CUT]);P2,A2,B2=block(E0[CUT:])
    assert (P1,A1,B1,P2,A2,B2)==(8192,19683,37075,16384,6561,40963)
    first_start=X0[0];second_start=X0[CUT];first_end=T[CUT-1];second_end=T[-1]
    d=P2*first_start-A2*first_end
    dp=P1*second_start-A1*second_end
    assert (d,dp)==(78775,19279) and d*dp==B1*B2
    assert (P1*d+A2*B1)%D==0 and (P2*dp+A1*B2)%D==0
    ratio_num=first_end//math.gcd(first_end,second_start)
    ratio_den=second_start//math.gcd(first_end,second_start)
    assert (ratio_num,ratio_den)==(25,13)
    assert (P1*first_end==A1*first_start+B1 and P2*second_end==A2*second_start+B2)
    depths=[depth_from_cap(cap,D) for cap in caps]
    assert max(depths)<u and all(depths[(i+1)%u]<=depths[i]+1 for i in range(u))
    pins=[exact_pin(e,t,depths[t]) for t in range(u)]
    assert all(pins[t]==(numerator(e[t:]+e[:t])*pow(D,-1,3**depths[t]))%(3**depths[t]) for t in range(u))
    occupied=[x[t]==pins[t] for t in range(u)]
    canonical_block_starts=( (0-ROTATE)%u, (CUT-ROTATE)%u )
    assert canonical_block_starts==(5,14)
    anchors=[dict(original_phase=ph,canonical_phase=cph,state=x[cph],depth=depths[cph],pin=pins[cph],occupied=occupied[cph]) for ph,cph in zip((0,CUT),canonical_block_starts)]
    deeper=max(anchors,key=lambda q:q['depth'])
    assert not deeper['occupied'], ('FALCON PP1 contradiction if other gates valid',deeper)
    upgrade=[depth_from_cap(max(caps[t],2*caps[(t-1)%u]),D) for t in range(u)]
    assert max(upgrade)<u and all(upgrade[(i+1)%u]<=upgrade[i]+1 for i in range(u))
    up_pins=[exact_pin(e,t,upgrade[t]) for t in range(u)]
    up_occupied=[x[t]==up_pins[t] for t in range(u)]
    return dict(status='complete',python=platform.python_version(),elapsed_sec=round(time.perf_counter()-START,5),
                u=u,n=n,z=z,D=D,canonical_state=list(x),canonical_e=list(e),ordinary_L=L,
                rho_mechanical=mechanical,rho_word=rho,root=x[0],root_is_strict_minimum=True,
                endpoint_defect=rho-D*x[0],cap_margin_min=min(margins),cap_margins=margins,
                all_val_correct=True,indexed_true_count=len(true_edges),broken_indices=[8,16],
                product_equal=True,original_block_constants=[[P1,A1,B1],[P2,A2,B2]],
                divisor_pair=[d,dp],transfer_reduced=[ratio_num,ratio_den],
                original_seam_inputs_outputs=[first_start,second_start,first_end,second_end],
                min_seam_value=min(first_start,second_start,first_end,second_end),
                seam_span=max(first_start,second_start,first_end,second_end)-min(first_start,second_start,first_end,second_end),
                depths=depths,pins=pins,occupied=occupied,canonical_block_start_PINs=anchors,
                deep_anchor_occupied=deeper['occupied'],upgrade_depths=upgrade,upgrade_pin_occupied=up_occupied,
                K_basin=min(x)>2**71)

if __name__=='__main__':
    result=check()
    path=Path('/mnt/data/kite14_bison_output.json')
    path.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n',encoding='utf-8')
    print(json.dumps(result,indent=2,sort_keys=True))
