"""RAVEN13/21: exact finite parity-PIN graph certificate (s=1,...,12).
Run: python3 raven13_pin_language_certificate.py
No external dependencies, randomness, or floating-point comparisons.
"""
from __future__ import annotations
from fractions import Fraction
from itertools import product
import json
import sys

sys.setrecursionlimit(10000)

def rho(w):
    num=0;ex=0;u=len(w)
    for i,e in enumerate(w):
        num += 2**ex*3**(u-1-i)
        ex+=e
    return num

def odd_residue(w):
    mod=3**len(w)
    return (rho(w)*pow(2**sum(w),-1,mod)%mod)%2==1

def graph(s):
    g={};allowed=[]
    for w in product((1,2),repeat=s):
        if odd_residue(w):
            allowed.append(w)
            g.setdefault(w[:-1],[]).append((w[1:],w[-1]))
            g.setdefault(w[1:],[])
    return g,allowed

def components(g):
    idx={};low={};stack=[];active=set();ans=[];count=0
    def dfs(v):
        nonlocal count
        idx[v]=low[v]=count;count+=1;stack.append(v);active.add(v)
        for to,_ in g[v]:
            if to not in idx:
                dfs(to);low[v]=min(low[v],low[to])
            elif to in active:low[v]=min(low[v],idx[to])
        if idx[v]==low[v]:
            cc=[]
            while True:
                w=stack.pop();active.remove(w);cc.append(w)
                if w==v:break
            ans.append(cc)
    for v in g:
        if v not in idx:dfs(v)
    return ans

def exact_max_cycle_mean(g,cc):
    ix={v:i for i,v in enumerate(cc)}
    n=len(cc);inc=[[] for _ in cc];edges=0
    for v in cc:
        for dst,label in g[v]:
            if dst in ix:
                inc[ix[dst]].append((ix[v],label));edges+=1
    old=[0]*n;dp=[old]
    for _ in range(n):
        old=[max(dp[-1][u]+w for u,w in inbound) for inbound in inc]
        dp.append(old)
    return max(min(Fraction(dp[n][v]-dp[k][v],n-k) for k in range(n)) for v in range(n)),edges

def scan():
    results=[]
    for s in range(1,13):
        g,good=graph(s)
        comps=components(g)
        cyclic=[]
        for cc in comps:
            if len(cc)==1 and not any(v==cc[0] for v,_ in g[cc[0]]):continue
            mean,edges=exact_max_cycle_mean(g,cc)
            positive=2**mean.numerator>3**mean.denominator
            cyclic.append({"size":len(cc),"edges":edges,"max_mean":[mean.numerator,mean.denominator],
                           "positive":positive,"simple_cycle":edges==len(cc),
                           "fixed_constant_2":len(cc)==1 and cc[0]==(2,)*(s-1)})
        nonconstant=[x for x in cyclic if not x["fixed_constant_2"]]
        for c in nonconstant:
            if c["positive"]:
                assert c["simple_cycle"] and c["size"]<s,(s,c)
        results.append({"s":s,"allowed":len(good),"nonconstant_SCC":len(nonconstant),
                        "positive_nonconstant_SCC":[x for x in nonconstant if x["positive"]],
                        "max_nonconstant_mean":(max(nonconstant,key=lambda x:Fraction(*x["max_mean"]))["max_mean"]
                          if nonconstant else None)})
    examples=[]
    for e in ((2,2,1,2,1,2),(2,2,2,1,2,2,2)):
        u=len(e);n=sum(e);s=7 if u==6 else 12
        vals=[rho(tuple(e[(t+j)%u] for j in range(s))) *
              pow(2**sum(e[(t+j)%u] for j in range(s)),-1,3**s)%(3**s)
              for t in range(u)]
        assert all(v%2 for v in vals)
        examples.append({"s":s,"word":"".join(map(str,e)),"u":u,"n":n,
                         "D":2**n-3**u,"residues":vals})
    return {"exact_finite_claim":"all nonconstant positive SCCs for 1<=s<=12 are simple cycles of primitive period <s",
            "scope":"fixed uniform PIN depth s; does not apply automatically to varying physical s_t, nor establish integer cycles",
            "rows":results,"examples":examples}

if __name__=='__main__':
    print(json.dumps(scan(),indent=2,sort_keys=True))
