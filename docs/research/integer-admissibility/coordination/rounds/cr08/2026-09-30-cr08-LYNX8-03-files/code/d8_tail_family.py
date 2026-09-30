#!/usr/bin/env python3
"""Reproduce LYNX8/03 D8 fixed-prefix tail-family control."""

from __future__ import annotations
from time import perf_counter
import json

u,z,n,b=56,33,89,2
D=2**n-3**u
G=1
Q=2**n
q=Q//D
assert q==6

saved=[0,0,1,1,2,0,1,1,0,0,0,0,1,0,1,1,1,1,0,1,1,1,1,1,2,0,1,1,2,1,1,2,0,1,2,1,1,1,1,0,1,1,1,2,0,1,1,1,1,1,1,1,1,2,0,1,0]
prefix=saved[:48]
prefix[5]=2  # reviewed RR62 P2 projection: L5=U5=2

a=[((t+1)*z)//u-(t*z)//u for t in range(u)]
U=[t*z//u for t in range(u)]
r=[(t*z)%u for t in range(u)]
Dinv32=pow(D,-1,32)
target_P2=2*D+Q

def mass_exposure(L):
    labels=set(); weights={}; S=0
    for t in range(1,u):
        for h in range(1,L[t]+1):
            lab=r[t]+u*(h-1)
            w=2**(t+U[t]-h-2)*3**(u-1-t)
            labels.add(lab); weights[lab]=w; S+=w
    mins=[weights[x] for x in labels if x-u not in labels and x-z not in labels]
    return S,S-min(mins),min(mins)

def decodes(L,W):
    j=[t+U[t]-L[t] for t in range(u)]
    def rec(t,C,Knext):
        if t==0:
            return C==0 and Knext<=a[0]
        for k in range(L[t]+1):
            Kt=L[t]-k
            if Knext>Kt+a[t]:
                continue
            term=2**(j[t]-2)*(2**k-1)
            if term>C:
                continue
            d=C-term
            if d%3==0 and rec(t-1,d//3,Kt):
                return True
        return False
    return rec(u-1,W,0)

L=prefix+[0]*(u+1-len(prefix))
counts={"legal_tail":0,"scalar_P2":0,"source2_decodes":0}
start=perf_counter()

def walk(t):
    if perf_counter()-start>20:
        raise TimeoutError("registered 20-second loop cap")
    if t==56:
        L[56]=0
        if L[56]>L[55]+a[55]:
            return
        counts["legal_tail"]+=1
        S,E,_=mass_exposure(L)
        if E//D!=8 or (E-Q)//D!=2:
            return
        if (S*Dinv32)%32!=15:
            return
        counts["scalar_P2"]+=1
        if decodes(L,target_P2):
            counts["source2_decodes"]+=1
        return
    top=min(3,L[t-1]+a[t-1])
    for v in range(top+1):
        L[t]=v
        walk(t+1)

walk(48)
assert counts=={"legal_tail":1324,"scalar_P2":470,"source2_decodes":0}
print(json.dumps({
    "row":[u,z,n,b],
    "D":D,"Q":Q,"q":q,
    "fixed_prefix_through":47,
    "tail_coordinates":[48,55],
    "tail_height_cap":3,
    "counts":counts,
    "outcome":"INDIVIDUAL_SOURCE_REJECTION",
    "generated_lattice_instantiated":False,
    "elapsed_seconds":perf_counter()-start
},indent=2))
