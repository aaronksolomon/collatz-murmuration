#!/usr/bin/env python3
"""RP01 DENALI01/06: preregistered exact full-DNI peak-envelope checks."""
from decimal import Decimal, ROUND_CEILING, localcontext
from math import gcd
import json, platform, sys


def v3(x):
    assert x != 0
    ans=0
    while x%3==0:
        ans+=1
        x//=3
    return ans


def envelope_from_q(q, u, z):
    inv=pow(z,-1,u)
    ph=[-1]*u
    for r in range(1,u):
        qr=q[r]
        if qr==0:
            continue
        nu=v3(qr)
        h=(2*3**(nu-1)) if nu else 1
        t=((r if qr<0 else r-1)*inv)%u
        ph[t]=max(ph[t],h)
    if q[0]%3==0:
        nu=v3(q[0])
        t=((u-1)*inv)%u
        ph[t]=max(ph[t],2*3**(nu-1)-1)
    hat=[0]*(u+1)
    best=None
    for s in range(u-1,-1,-1):
        if ph[s]>=0:
            cur=ph[s]-(s*z)//u
            best=cur if best is None else max(cur,best)
        if best is not None:
            hat[s]=max(0,(s*z)//u+best)
    return hat


def case(n,u,k):
    z=n-u
    a=[((t+1)*z)//u-(t*z)//u for t in range(u)]
    inv=pow(z,-1,u)
    M=2*3**(k-1)
    T=(M*u+z-1)//z
    if M>=z or T*2>=u:
        return {'n':n,'u':u,'k':k,'skipped':'height or half-row condition'}
    L=[(t*z)//u if t<=T else 0 for t in range(u)]+[0]
    assert L[T]==M
    protected_prev=(T-inv)%u
    protected_next=(T+inv)%u
    side='negative' if protected_prev>T else 'positive'
    protected=protected_prev if side=='negative' else protected_next
    assert protected>T
    ramp={t for t in range(u) if L[t]>0}
    assert protected not in ramp
    selected=[]
    occupied=set(ramp)
    target=u//200
    for t in range(T+3,u-1):
        if len(selected)==target:
            break
        if a[t-2]!=1 or a[t-1]!=1:
            continue
        support={t-1,t}
        if support & occupied or protected in support:
            continue
        neigh={(t-inv)%u,(t+inv)%u}
        if neigh & (occupied|support):
            continue
        if any(({(v-inv)%u,(v+inv)%u} & support) for v in selected):
            continue
        selected.append(t)
        occupied |= support
        L[t-1]=1
        L[t]=2
    assert len(selected)==target, f'only {len(selected)}/{target} gadgets at u={u},k={k}'
    assert L[0]==0 and L[u]==0 and max(L)==M
    gaps=[a[t]+L[t]-L[t+1] for t in range(u)]
    assert min(gaps)>=0 and sum(gaps)==z
    assert gcd(n,u)==1

    H=[0]*u
    for t in range(u):
        H[(t*z)%u]=L[t]
    V=[1<<(M-h) for h in H]
    q=[2*V[0]-V[-1]]+[V[r]-V[r-1] for r in range(1,u)]
    rt=(T*z)%u
    assert 1<=rt<=z-1
    high_rank=rt if side=='negative' else rt+1
    assert 1<=high_rank<u and q[high_rank] == ((1-(1<<M)) if side=='negative' else ((1<<M)-1))
    assert v3(q[high_rank])==k
    for t in selected:
        r=(t*z)%u
        assert H[r]==2 and H[r-1]==0 and q[r]==-3*(1<<(M-2)) and v3(q[r])==1
    hat=envelope_from_q(q,u,z)
    bad=next(((t,hat[t],L[t]) for t in range(u+1) if hat[t]!=L[t]),None)
    assert bad is None, f'envelope mismatch u={u},k={k},site(hat,L)={bad}'

    weights=[(1<<(t+(t*z)//u))*pow(3,u-1-t) for t in range(u)]
    rhomech=sum(weights)
    rho=sum(weights[t]//(1<<L[t]) for t in range(u))
    delta=rhomech-rho
    D=(1<<n)-pow(3,u)
    assert D>1 and rho>0
    support=sum(h>0 for h in L[:u])
    assert delta*u*pow(3,u)<2*(1<<n)*support*rhomech
    with localcontext() as ctx:
        ctx.prec=24
        ratio=str(Decimal(delta)/Decimal(rhomech))
    return {
        'n':n,'u':u,'z':z,'k':k,'M':M,'T':T,'high_sign':side,
        'gadgets':len(selected),'support':support,
        'nonunit_count':sum(int(x!=0 and x%3==0) for x in q),
        'max_gap':max(gaps),'loss_ratio':ratio,
        'full_envelope_equality':True,'full_D_divides_rho':rho%D==0,
    }


def main():
    with localcontext() as ctx:
        ctx.prec=70
        lam=Decimal(3).ln()/Decimal(2).ln()
        rows=[]
        for u in (1009,2017,3001):
            n=int((lam*Decimal(u)).to_integral_value(rounding=ROUND_CEILING))
            if gcd(n,u)==1:
                rows.append((n,u))
    checked=[case(n,u,k) for n,u in rows for k in (2,3,4,5)]
    print(json.dumps({'program':'rp01_envelope_probe.py','python':sys.version.split()[0],
                      'platform':platform.platform(),'rows':rows,'case_count':len(checked),
                      'checked':checked,'status':'all activated checks passed',
                      'gate':'formal rational/legal only; no full-D integrality'},indent=2))


if __name__=='__main__':
    main()
