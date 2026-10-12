#!/usr/bin/env python3
"""DENALI01/14 bounded, preregistered two-sheet legal/nonunit factor probe."""
from decimal import Decimal, localcontext
from math import gcd
import json, platform, sys
PRIMES = (11, 13, 17, 19, 23, 29, 31, 37)
LENGTHS = (1, 2, 3, 4, 5, 8, 12, 16, 20)

def v3(x):
    assert x
    k=0
    while x % 3 == 0:
        k += 1
        x //= 3
    return k

def egcd(a,b):
    old_r,r=a,b
    old_s,s=1,0
    old_t,t=0,1
    while r:
        q=old_r//r
        old_r,r=r,old_r-q*r
        old_s,s=s,old_s-q*s
        old_t,t=old_t-q*t
    return old_r,old_s,old_t

def one(p, alpha):
    u=2*p
    z=next(k for k in range(1,u,2) if Decimal(k)>alpha*Decimal(u))
    n=u+z
    assert gcd(u,z)==1 and u//2<z and 3*z<2*u
    C=2*z-u
    assert C>0 and C%2==0
    H=[2 if (r%2==1 and 1<=r<=C-1) else
       1 if (r%2==0 and u-z+1<=r<=z-1) else 0 for r in range(u)]
    L=[H[(t*z)%u] for t in range(u)] + [0]
    assert L[0]==L[-1]==0 and max(L)==2
    a=[((t+1)*z)//u-(t*z)//u for t in range(u)]
    gaps=[a[t]+L[t]-L[t+1] for t in range(u)]
    assert all(0<=g<=2 for g in gaps) and sum(gaps)==z
    bits=tuple(bit for g in gaps for bit in (1,)+(0,)*g)
    assert len(bits)==n and sum(bits)==u
    V=sum(abs(L[t+1]-L[t]) for t in range(u))
    assert V==2*C, (p,u,z,C,V)
    vals=[1<<(2-h) for h in H]
    q=[2*vals[0]-vals[u-1]]+[vals[r]-vals[r-1] for r in range(1,u)]
    tops=list(range(1,C,2))
    assert len(tops)==C//2
    assert all(q[r]==-3 and v3(q[r])==1 for r in tops)
    nonunit=sum(x!=0 and x%3==0 for x in q)
    assert nonunit>=C//2
    weight=[(1<<(t+(t*z)//u))*pow(3,u-1-t) for t in range(u)]
    rho=sum(weight[t]//(1<<L[t]) for t in range(u))
    D=(1<<n)-pow(3,u)
    assert D>1 and rho>0
    G,A,B=egcd(u,n)
    assert G==1
    gamma=(pow(2,A,D)*pow(3,B,D))%D
    assert pow(gamma,u,D)==2%D and pow(gamma,n,D)==3%D
    qgamma=(q[0]+sum(q[r]*pow(gamma,u-r,D) for r in range(1,u)))%D
    assert (qgamma==0)==(rho%D==0)
    pcounts={}
    for b in LENGTHS:
        if b>n: continue
        pcount=len({tuple(bits[(i+j)%n] for j in range(b)) for i in range(n)})
        assert pcount<=6*(8*(b+1)+1),(p,b,pcount)
        pcounts[str(b)]=pcount
    return dict(p=p,u=u,z=z,n=n,C=C,gcd=gcd(u,z),height=max(L),gmax=max(gaps),
        max_zero_gap_run=None,V=V,nonunit=nonunit,declared_nonunit=C//2,
        factor_counts=pcounts,Q_gamma_mod_D=qgamma,rho_mod_D=rho%D,
        D_divides_rho=(rho%D==0),legality=True,
        ones_u=sum(bits),positions_length_n=len(bits))

def main():
    with localcontext() as c:
        c.prec=70
        alpha=Decimal(3).ln()/Decimal(2).ln()-1
        rows=[one(p,alpha) for p in PRIMES]
    print(json.dumps(dict(program="rp01_two_sheet_probe.py",
        environment=dict(python=sys.version.split()[0],platform=platform.platform()),
        primes=list(PRIMES),probes=len(rows),cases=rows,
        disclaimer="All cases exact legal rational profile; full-D nonattainment and infinite proof are separate."),indent=2))

if __name__=='__main__': main()
