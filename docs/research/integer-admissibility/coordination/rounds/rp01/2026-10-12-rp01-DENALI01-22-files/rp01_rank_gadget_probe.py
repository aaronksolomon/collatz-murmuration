#!/usr/bin/env python3
"""Exact bounded preregistered DENALI01/22 Knight rank gadget price audit."""
from decimal import Decimal, localcontext
from math import gcd
import json, platform, sys


def upper_convergents():
    with localcontext() as ctx:
        ctx.prec = 70
        target = Decimal(3).ln()/Decimal(2).ln()
        x=target
        p0,p1,q0,q1=0,1,1,0
        rows=[]
        for _ in range(40):
            a=int(x)
            p=a*p1+p0
            q=a*q1+q0
            if q>5000: break
            z=p-q
            if (5<=q and 0<z<q and 2*z>q and 3*z<2*q
                    and Decimal(p)>target*Decimal(q)):
                assert gcd(p,q)==1 and (1<<p)>3**q
                rows.append((p,q,z))
                if len(rows)>=8: break
            rem=x-Decimal(a)
            if not rem: break
            x=1/rem
            p0,p1,q0,q1=p1,p,q1,q
        return rows


def check(n,u,z):
    C=2*z-u
    inv=pow(z,-1,u)
    a=[((t+1)*z)//u-(t*z)//u for t in range(u)]
    ts={r:(r*inv)%u for r in range(1,C)}
    assert all(2<=t<u for t in ts.values())
    assert all(a[t-2]==a[t-1]==1 for t in ts.values())
    exact={t for t in range(2,u) if a[t-2]==a[t-1]==1}
    assert exact==set(ts.values())
    ordered=sorted(ts.values())
    min_cyclic_gap=(min([v-w for w,v in zip(ordered,ordered[1:])]+[ordered[0]+u-ordered[-1]])
                    if ordered else None)
    if ordered: assert min_cyclic_gap>=3, (n,u,z,min_cyclic_gap)
    assert C<u-z
    assert all(u-z<=((t-1)*z)%u<=z-1 for t in ts.values())
    W=[(1 << (t+(t*z)//u))*pow(3,u-1-t) for t in range(u)]
    prices={}
    for r,t in ts.items():
        price=W[t-1]//2 + 3*W[t]//4
        assert price*8==9*W[t], (n,u,z,r,t)
        prices[r]=price
    max_adj_gap_ppm=0
    for r in range(1,C-1):
        d=prices[r]-prices[r+1]
        assert d>0, ('nonmonotone',n,u,z,r)
        assert u*d < 2*prices[r], ('nonLipschitz',n,u,z,r)
        max_adj_gap_ppm=max(max_adj_gap_ppm,(d*1_000_000)//prices[r])
    chosen=list(range(1,min(C,2*(C//4)+1),2))
    L=[0]*(u+1)
    for r in chosen:
        t=ts[r]
        assert L[t-1]==0 and L[t]==0
        L[t-1]=1
        L[t]=2
    gaps=[a[t]+L[t]-L[t+1] for t in range(u)]
    assert min(gaps)>=0 and sum(gaps)==z and L[0]==L[u]==0
    H=[0]*u
    for t in range(u): H[(t*z)%u]=L[t]
    V=[1<<(2-h) for h in H]
    q=[2*V[0]-V[u-1]]+[V[r]-V[r-1] for r in range(1,u)]
    assert all(q[r]==-3 for r in chosen)
    loss=sum(W[t]-W[t]//(1<<L[t]) for t in range(u))
    # independent integer computation; no floating point used for equality
    rho_mech=sum(W)
    rho=sum(W[t]//(1<<L[t]) for t in range(u))
    assert loss==rho_mech-rho ==sum(prices[r] for r in chosen)
    path=None
    if C>12:
        k=max(1,C//40)
        start=[1+2*i for i in range(k)]
        end=[C-1-2*(k-1-i) for i in range(k)]
        assert start[-1]<end[0]
        ranks=start[:]
        prev_cost=sum(prices[r] for r in ranks)
        steps=0
        max_diff_ppm=0
        for i in range(k-1,-1,-1):
            while ranks[i]<end[i]:
                old=ranks[i]
                ranks[i]+=1
                assert 1<=ranks[i]<C and len(set(ranks))==k
                assert all(ranks[j+1]-ranks[j]>=2 for j in range(k-1))
                cost=sum(prices[r] for r in ranks)
                diff=prev_cost-cost
                assert 0<diff and u*diff<2*prices[old]
                max_diff_ppm=max(max_diff_ppm,(diff*1_000_000)//prices[old])
                prev_cost=cost
                steps+=1
        assert ranks==end and steps>0
        path=dict(k=k,steps=steps,max_step_relative_ppm=max_diff_ppm,
                  start_rank_min=start[0],end_rank_max=end[-1],
                  strictly_decreasing=True)
    return dict(n=n,u=u,z=z,C=C,eligible_ranks=C-1,
                min_cyclic_center_distance=min_cyclic_gap,
                sample_nonadj_rank_count=len(chosen),
                price_adjacent_monotone=True,
                max_adjacent_relative_ppm=max_adj_gap_ppm,
                exact_legal_source_and_sum=True,path=path)


def main():
    rows=upper_convergents()
    cases=[check(*row) for row in rows]
    print(json.dumps(dict(program='rp01_rank_gadget_probe.py',
                          python=sys.version.split()[0],platform=platform.platform(),
                          max_rows=8,max_u=5000,rows=rows,activated=len(cases),
                          checks=cases,status='all preregistered assertions passed',
                          limitations='No full-D or asymptotic theorem established by finite audit.'),indent=2))
if __name__=='__main__': main()
