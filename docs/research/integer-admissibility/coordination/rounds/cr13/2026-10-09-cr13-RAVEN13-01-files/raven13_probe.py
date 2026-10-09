"""RAVEN13/01: bounded exact service-valuation census; standard library only."""
from __future__ import annotations
import json
from typing import Iterator

ROWS = ((13,1,8),(13,1,9))
MAX_PER_ROW = 500_000
PREFIX_LENGTHS = (2,3,4)

def services(p: tuple[int,...],u:int)->Iterator[tuple[int,...]]:
    def rec(j:int,last:int,prefix:tuple[int,...])->Iterator[tuple[int,...]]:
        if j==len(p):
            yield prefix
            return
        for v in range(max(p[j],last),u+1):
            yield from rec(j+1,v,prefix+(v,))
    yield from rec(0,0,())

def vp(x:int,prime:int)->int:
    if x==0:
        raise ValueError("valuation(0)")
    n=0
    while x%prime==0:
        x//=prime
        n+=1
    return n

def run_row(u:int,a:int,k:int)->dict:
    n=u+a*k
    D=2**n-3**u
    assert D>0 and a==1
    p=tuple(((j+1)*u+k-1)//k for j in range(k))
    F=tuple(2**t*3**(u-t) for t in range(u+1))
    rho0=sum(2**(t*n//u)*3**(u-1-t) for t in range(u))
    upper=rho0//D
    first={j+p[j] for j in range(k-1)}
    roots=[x for x in range(1,upper+1) if rho0==D*x or
           (rho0>D*x and vp(rho0-D*x,2) in first)]
    prefix={j:set() for j in PREFIX_LENGTHS}
    count=odd=even=0
    exact=set()
    prev=None
    for v in services(p,u):
        count+=1
        if count>MAX_PER_ROW:
            raise RuntimeError("cap exceeded")
        S=sum(2**(a*j)*(F[p[j]]-F[v[j]]) for j in range(k))
        rho=rho0-(2**a-1)*S
        assert rho>0
        b=[0]*u
        for vj in v:
            b[vj-1]+=1
        E=0
        rho_other=0
        for t in range(u):
            rho_other+=2**E*3**(u-1-t)
            E+=1+a*b[t]
        assert E==n and rho_other==rho
        moved=[j for j in range(k) if v[j]>p[j]]
        if moved:
            j0=moved[0]
            assert vp(S,2)==a*j0+p[j0]
            vmax=max(v[j] for j in moved)
            last_batch=sum(v[j]==vmax for j in moved)
            if last_batch%2:
                assert vp(S,3)==u-vmax
                odd+=1
            else:
                assert vp(S,3)>u-vmax
                even+=1
        else:
            assert S==0 and v==p
        if prev:
            old,prevS=prev
            j0=next(j for j in range(k) if old[j]!=v[j])
            assert vp(S-prevS,2)==a*j0+min(old[j0],v[j0])
        prev=(v,S)
        if rho%D==0:
            exact.add(rho//D)
        for j in PREFIX_LENGTHS:
            prefix[j].add(v[:j])
    tests={}
    for j,P in prefix.items():
        mod=2**(a*j+p[j])
        inv=pow(D,-1,mod)
        zero=one=multiple=0
        for pre in P:
            complete=pre+(u,)*(k-j)
            SS=sum(2**(a*i)*(F[p[i]]-F[complete[i]]) for i in range(k))
            target=((rho0-(2**a-1)*SS)*inv)%mod
            cnt=sum(x%mod==target for x in range(1,upper+1))
            zero+=cnt==0
            one+=cnt==1
            multiple+=cnt>1
        tests[j]={"prefixes":len(P),"mod":mod,"zero":zero,"one":one,"multiple":multiple}
    return {"u":u,"a":a,"k":k,"D":D,"rho0":rho0,"upper":upper,
            "checked":count,"terminal_odd":odd,"terminal_even":even,
            "screened_roots":roots,"exact_roots":sorted(exact),"prefix":tests}

if __name__=="__main__":
    print(json.dumps({"rows":[run_row(*r) for r in ROWS]},indent=2,sort_keys=True))
