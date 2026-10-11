#!/usr/bin/env python3
"""BOBCAT14/19 reproducibility source; two fixed OTTER14/06 vectors only."""
from collections import Counter
from functools import reduce
from operator import mul
from math import gcd
import json

cases = {
 "Q27":[7,11,47,71,107,161,121,175,263,395,593,445,167,251,377,283,481,361,271,143,215,323,485,221,83,125,17],
 "Q27-P1":[7,11,47,71,107,161,121,175,263,395,593,445,167,251,377,283,83,143,215,323,485,481,361,271,221,125,17]
}
def valuation2(n): return (n & -n).bit_length()-1
def rho(e):
    r=0; p=0
    for j,ee in enumerate(e):
        r+=2**p*3**(len(e)-1-j)
        p+=ee
    return r
def audit(name,x):
    u=len(x); e=[valuation2(3*z+1) for z in x]
    n=sum(e); D=2**n-3**u
    y=[(3*z+1)//2**ee for z,ee in zip(x,e)]
    E=[0]
    for ee in e:E.append(E[-1]+ee)
    m=[t*n//u for t in range(u+1)]
    L=[m[t]-E[t] for t in range(u+1)]
    mech=sum(2**m[t]*3**(u-1-t) for t in range(u))
    refs=[rho(e[t:]+e[:t]) for t in range(u)]
    cap=[2**(L[t]+1)*mech-D*x[t] for t in range(u)]
    bad=[t for t in range(u) if y[t]!=x[(t+1)%u]]
    gaps=[y[t]-x[(t+1)%u] for t in bad]
    res=[2**e[t]*x[(t+1)%u]-3*x[t]-1 for t in bad]
    depth=[];pins=[];occ=[];bad3=[]
    for t in range(u):
        s=1
        while s<u and 3**s*D < 2**(L[t]+1)*mech:s+=1
        assert s<u
        pin=(refs[t]*pow(D,-1,3**s))%(3**s)
        depth.append(s);pins.append(pin)
        if pin==x[t]:occ.append(t)
        if x[t]%3 != (refs[t]*pow(D,-1,3))%3:bad3.append(t)
    assert len(x)==27 and len(set(x))==27 and all(z>0 and z%2 and z%3 for z in x)
    assert gcd(u,n)==1 and D>0 and min(L)>=0 and L[-1]==0
    assert min(cap)>0 and x[0]*D<mech and all(x[0]<z for z in x[1:])
    assert reduce(mul,x,1)==reduce(mul,y,1) and sum(x)==sum(y)
    assert all(depth[(i+1)%u]<=depth[i]+1 for i in range(u))
    return dict(name=name,x=x,e=e,y=y,u=u,n=n,D=str(D),L=L,rho_mech=str(mech),
       rho0=str(refs[0]),endpoint_defect=str(D*x[0]-refs[0]),
       product_state=str(reduce(mul,x,1)),product_successors=str(reduce(mul,y,1)),
       sum_states=sum(x),sum_successors=sum(y),true_edges=u-len(bad),
       false_edge_phases=bad,outgoing_minus_receiver=gaps,scaled_residuals=res,
       all_capped=True,min_cap_margin=str(min(cap)),root_cap=x[0]*D<mech,
       strict_min_root=all(x[0]<z for z in x[1:]),
       successor_multiset_equal=Counter(x)==Counter(y),
       depth_one_attached=u-len(bad3),depth_one_failed_phases=bad3,
       physical_pin_minimal_depths=depth,physical_pin_least_representatives=pins,
       physical_pin_occupied_phases=occ,physical_pin_occupied_count=len(occ),
       legal_depth_compatibility=True)
results=[audit(name,x) for name,x in cases.items()]
assert [z['true_edges'] for z in results]==[20,18]
assert [z['depth_one_attached'] for z in results]==[25,27]
assert [z['physical_pin_occupied_count'] for z in results]==[4,4]
print(json.dumps({'cases':results},indent=2,sort_keys=True))
