#!/usr/bin/env python3
"""ORCA14 bounded two-seam product-divisor pilot; preregistered in run.md."""
from itertools import combinations
from math import isqrt
from collections import Counter
from time import monotonic

U_MIN,U_MAX=5,8
MAX_WITNESSES=15
TIME_CAP=30

def compositions(n,k):
    # positive compositions of n into k parts
    for bars in combinations(range(1,n),k-1):
        p=(0,)+bars+(n,)
        yield tuple(p[i+1]-p[i] for i in range(k))

def rho(e):
    n=len(e)
    acc=0
    E=0
    for j,a in enumerate(e):
        acc += (1<<E)*3**(n-j-1)
        E += a
    return acc

def divisors(v):
    small=[]
    large=[]
    for q in range(1,isqrt(v)+1,2):  # N is odd
        if v%q==0:
            small.append(q)
            if q*q != v: large.append(v//q)
    return small+large[::-1]

def block_states(y,e):
    xs=[]
    for exponent in e:
        if y<=0 or y%2!=1: return None
        xs.append(y)
        value=3*y+1
        q,r=divmod(value,1<<exponent)
        if r or q%2!=1: return None
        y=q
    return xs,y

def main():
    start=monotonic()
    counters=Counter()
    by_u=Counter()
    witnesses=[]
    samples=[]
    stopped=False
    for u in range(U_MIN,U_MAX+1):
        for n in range(u+1,2*u):
            D=(1<<n)-3**u
            if D<=0: continue
            for e in compositions(n,u):
                E=[0]
                for a in e:E.append(E[-1]+a)
                m=[t*n//u for t in range(u+1)]
                if any(E[t]>m[t] for t in range(u+1)): continue
                counters["canonical_words"]+=1
                by_u[(u,"canonical_words")]+=1
                for p in range(1,u):
                    NA,NB=E[p],n-E[p]
                    q=u-p
                    A,B=rho(e[:p]),rho(e[p:])
                    product=A*B
                    rho_mech=sum((1<<m[t])*3**(u-1-t) for t in range(u))
                    height=[m[t]-E[t] for t in range(u)]
                    counters["tested_splits"]+=1
                    by_u[(u,"tested_splits")]+=1
                    for ka in divisors(product):
                        kb=product//ka
                        n_y=(1<<NA)*ka+3**q*A
                        n_z=(1<<NB)*kb+3**p*B
                        if n_y%D or n_z%D: continue
                        counters["integral_divisor_pairs"]+=1
                        by_u[(u,"integral_divisor_pairs")]+=1
                        y,z=n_y//D,n_z//D
                        outcomeA=block_states(y,e[:p])
                        outcomeB=block_states(z,e[p:])
                        if outcomeA is None or outcomeB is None:
                            counters["bad_block_or_valuation"]+=1
                            samples.append(("badblock",u,n,e,p,ka,kb,y,z))
                            continue
                        xa,oa=outcomeA
                        xb,ob=outcomeB
                        xs=xa+xb
                        assert xs[0]==y and xs[p]==z and len(xs)==u
                        assert all(xx>0 and xx%2 for xx in xs)
                        # Product equality follows from divisor formula; verify independent.
                        prod_num=1
                        prod_den=(1<<n)
                        for xx in xs:prod_num*=3*xx+1;prod_den*=xx
                        assert prod_num==prod_den
                        assert all(xx%3 for xx in xs)
                        matched=(oa==z and ob==y)
                        assert (oa==z)==(ob==y)
                        if matched:
                            counters["closing_pairs"]+=1
                            continue
                        counters["nonclosing_two_seam"]+=1
                        by_u[(u,"nonclosing_two_seam")]+=1
                        distinct=(len(set(xs))==u and all(xx>1 for xx in xs))
                        cap=all(D*xs[t] < (1<<(height[t]+1))*rho_mech for t in range(u))
                        counters["distinct_nonclosing"]+=int(distinct)
                        counters["cap_nonclosing"]+=int(cap)
                        counters["both_distinct_cap"]+=int(distinct and cap)
                        by_u[(u,"both_distinct_cap")]+=int(distinct and cap)
                        if len(witnesses)<MAX_WITNESSES:
                            witnesses.append(dict(u=u,n=n,D=D,e=e,p=p,ka=ka,kb=kb,A=A,B=B,states=xs,seams=(oa-z,ob-y),matched=matched,distinct=distinct,cap=cap,height=height,cap_fails=[t for t in range(u) if not (D*xs[t] < (1<<(height[t]+1))*rho_mech)]))
                        if len(witnesses)==MAX_WITNESSES and counters["both_distinct_cap"]>0:
                            stopped=True
                            break
                    if stopped or monotonic()-start>TIME_CAP: stopped=True;break
                if stopped:break
            if stopped:break
        if stopped:break
    print("TIME_SECONDS",round(monotonic()-start,3))
    print("SCAN_COMPLETE",not stopped)
    for k,v in sorted(counters.items()):print("COUNT",k,v)
    for k,v in sorted(by_u.items()):print("BY_U",*k,v)
    for w in witnesses: print("WITNESS",w)
    if samples:print("FAILURES",samples[:3])

if __name__=="__main__":
    main()
