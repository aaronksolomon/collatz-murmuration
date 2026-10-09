#!/usr/bin/env python3
"""ASPEN03 independently checks ELM03-S59 exact 18 R6 closed inventories.

Pure binomial arithmetic only; no trajectories; prerecord in ./run.md.
"""
from math import comb
expected=[1,1,27,351,326,2625,2601,14974,66057,55177,187980,178893,489787,1116785,843944,1580345,1388293,2153308]
def N(L,q):
    return sum(comb(min(q,L-2*j+1)+j-1,j-1)
               for j in range((L-q+1)//2,(L+1)//2+1))
print("r,L,q,N,source_printed,pass")
vals=[]
for r,old in zip(range(30,48),expected):
    L=85-r
    q=(3*r-89)//5
    a=N(L,q)
    assert a==old
    vals.append(a)
    print(r,L,q,a,old,1,sep=",")
assert sum(vals[:12])==509013 and sum(vals[12:])==7572462
assert sum(vals)==8081475
assert 8081475*68 < 583575000
print("total",sum(vals),"threshold_numerator",583575000,"denominator",68)
