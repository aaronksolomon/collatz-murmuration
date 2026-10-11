#!/usr/bin/env python3
"""Bounded, preregistered RP01 DENALI01/02 construction checks.

Scope: at most 8 upper convergents with 100 <= u <= 5000;
k in {1,2,3}; number of added 2-height gadgets <= floor(u/1000).
No claim of D-divisibility or actual Collatz cycles.
"""
from decimal import Decimal, localcontext
from fractions import Fraction
from math import gcd
import json
import platform
import sys


def upper_rows():
    with localcontext() as ctx:
        ctx.prec = 70
        target = Decimal(3).ln() / Decimal(2).ln()
        x = target
        p0, p1, q0, q1 = 0, 1, 1, 0
        out = []
        for _ in range(35):
            a = int(x)
            p = a*p1+p0
            q = a*q1+q0
            if q > 5000:
                break
            if 100 <= q and Decimal(p) > target*Decimal(q):
                assert gcd(p,q)==1
                out.append((p,q))
                if len(out)>=8:
                    break
            rem = x - Decimal(a)
            if rem==0:
                break
            x = Decimal(1)/rem
            p0,p1,q0,q1 = p1,p,q1,q
        return out


def v3(q):
    assert q != 0
    k=0
    while q%3 == 0:
        k+=1; q//=3
    return k


def one_case(n,u,k):
    z=n-u
    a=[((t+1)*z)//u-(t*z)//u for t in range(u)]
    inv=pow(z,-1,u)
    d=min(inv,u-inv)
    M=2*3**(k-1)
    T=(M*u+z-1)//z
    if T+2>=d or T+2>=u:
        return None
    L=[0]*u
    for t in range(1,T+1):
        L[t]=(t*z)//u
    assert L[T]==M and L[0]==0
    ramp={t for t in range(u) if L[t]>0}
    high_neigh={(T+inv)%u,(T-inv)%u}
    assert not (high_neigh & ramp)
    target=u//1000
    occ=set(ramp)
    chosen=[]
    for t in range(T+3,u-1):
        if len(chosen)>=target:
            break
        if a[t-2]!=1 or a[t-1]!=1:
            continue
        support={t-1,t}
        if support & occ or support & high_neigh:
            continue
        neigh={(t+inv)%u,(t-inv)%u}
        if neigh & (occ|support):
            continue
        if any({(s+inv)%u,(s-inv)%u}&support for s in chosen):
            continue
        chosen.append(t)
        occ |= support
        L[t-1]=1
        L[t]=2
    assert len(chosen)==target
    gaps=[a[t]+L[t]-L[(t+1)%u] for t in range(u)]
    assert min(gaps)>=0 and sum(gaps)==z
    assert gcd(n,u)==1 and max(L)==M
    assert all(L[(t+1)%u]<=L[t]+a[t] for t in range(u))

    H=[0]*u
    for t,h in enumerate(L):
        H[(t*z)%u]=h
    V=[1<<(M-h) for h in H]
    q=[2*V[0]-V[-1]]+[V[r]-V[r-1] for r in range(1,u)]
    high_rank=(T*z)%u
    assert high_rank!=0 and H[high_rank]==M and H[high_rank-1]==0
    assert q[high_rank]==1-(1<<M) and v3(q[high_rank])==k
    for t in chosen:
        r=(t*z)%u
        assert r!=0 and H[r]==2 and H[r-1]==0
        assert q[r]==-3*(1<<(M-2)) and v3(q[r])==1
    nonunit=sum(1 for q0 in q if q0 and q0%3==0)
    assert nonunit>=len(chosen)+1

    weights=[(1<<(t+(t*z)//u))*pow(3,u-1-t) for t in range(u)]
    rho_mech=sum(weights)
    rho=sum(weights[t]//(1<<L[t]) for t in range(u))
    loss=rho_mech-rho
    D=(1<<n)-pow(3,u)
    assert D>1 and rho>0
    support=sum(h>0 for h in L)
    assert loss*u*pow(3,u)<4*(1<<n)*support*rho_mech
    if u<=500:
        x=Fraction(rho,D)
        for g in gaps:
            assert x>0
            x=(3*x+1)/(1<<(g+1))
        assert x==Fraction(rho,D)
    with localcontext() as ctx:
        ctx.prec=30
        ratio=str(Decimal(loss)/Decimal(rho_mech))
        bound=str(Decimal(4)*Decimal(1<<n)*Decimal(support)/(Decimal(3**u)*Decimal(u)))
    return {
        'n':n,'u':u,'z':z,'k':k,'M':M,'T':T,'inv_distance':d,
        'gadgets':len(chosen),'support':support,'K_nonunit_min':len(chosen)+1,
        'K_nonunit_actual':nonunit,'max_gap':max(gaps),'loss_ratio':ratio,
        'loss_ratio_upper_bound':bound,'D_divides_rho':rho%D==0,
        'legal':True,'high_v3':v3(q[high_rank]),
        'rational_closed_exact': u<=500,
    }


def main():
    rows=upper_rows()
    outputs=[]
    for n,u in rows:
        for k in (1,2,3):
            result=one_case(n,u,k)
            if result is not None:
                outputs.append(result)
    result={
        'program':'rp01_dense_nonunit_probe.py',
        'python':sys.version.split()[0],
        'platform':platform.platform(),
        'upper_convergent_rows':rows,
        'bounded_cases':outputs,
        'case_count':len(outputs),
        'status':'all checks passed',
        'scope_warning':'rational cycles and legal words; full-D integrality not guaranteed'
    }
    print(json.dumps(result,indent=2))

if __name__=='__main__':
    main()
