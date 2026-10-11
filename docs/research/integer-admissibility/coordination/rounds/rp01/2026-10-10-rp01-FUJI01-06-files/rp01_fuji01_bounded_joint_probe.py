"""FUJI01/06 bounded pilot, see owned run.md preregistration."""
import json
from decimal import Decimal, getcontext
from pathlib import Path
getcontext().prec = 16

ROWS = [(485,306,179), (1600,1009,591), (3197,2017,1180), (4757,3001,1756)]
POLICIES = ('ascending','descending')


def v3(x):
    if x == 0:
        return None
    x=abs(x)
    count=0
    while x%3==0:
        x//=3
        count+=1
    return count


def zero_run(g):
    run=top=0
    for x in g+g:
        if x==0:
            run+=1
            top=max(top,run)
        else:
            run=0
    return min(top,len(g))


def conflict(t,t2,s,u):
    supp={t-1,t}
    supp2={t2-1,t2}
    if supp & supp2:
        return True
    return (any((t+e*s)%u in supp2 for e in (-1,1)) or
            any((t2+e*s)%u in supp for e in (-1,1)))


def cylinder(word,D,M,F):
    B=0
    while (1<<B)*D<=M:
        B+=1
    assert B>0
    bound=min(len(word),4*B)
    R=0
    rho_prefix=0
    p3=1
    RB=None
    failing=None
    for b,bit in enumerate(word[:bound]):
        q,rem=divmod(p3*R+rho_prefix,1<<b)
        if rem:
            raise AssertionError('prefix state noninteger')
        lifted=(bit-q)&1
        R+=lifted<<b
        if bit:
            rho_prefix=3*rho_prefix+(1<<b)
            p3*=3
        if b+1==B:
            RB=R
        if b+1>=B and failing is None and R*D>M:
            failing={'b':b+1,'residue':R}
    assert RB is not None
    identity=RB==((F*pow(D,-1,1<<B))%(1<<B))
    return {'B':B,'R_B':RB,'m_floor':M//D,'first_fail':failing,
            'identity_ok':identity,'prefix_bound':bound}


def probe(n,u,z,policy):
    assert u+z==n and z>0 and z<u
    assert (1<<n) > pow(3,u)
    a=[((t+1)*z)//u-(t*z)//u for t in range(u)]
    assert set(a)<={0,1} and sum(a)==z
    s=pow(z,-1,u)
    d=min(s,u-s)
    m=0
    while 3**(2*(m+1))<=d:
        m+=1
    H=2*3**m
    p=[t for t in range(u) if a[t]==1]
    N=u//250
    record={'n':n,'u':u,'z':z,'policy':policy,'s':s,'d':d,'H':H,'k':m+1,'N_requested':N}
    if len(p)<2*H-1:
        return {**record,'status':'not_enough_ones'}
    selected_rises=set(p[0:2*H-1:2])
    T=p[2*H-2]+1
    U=T+H
    record.update(T=T,U=U)
    if U>=d or U>=u:
        return {**record,'status':'peak_neighbor_guard_fail'}
    L=[0]*(u+1)
    for t in range(T):
        L[t+1]=L[t]+int(t in selected_rises)
    assert L[T]==H
    for t in range(T,U):
        L[t+1]=L[t]-1
    assert L[U]==0
    assert all(x==0 for x in L[U:])
    high_neighbors={(T+s)%u,(T-s)%u}
    assert all(x>U for x in high_neighbors)
    eligible=[]
    for t in range(2,u-1):
        if not (a[t-2]==a[t-1]==1):
            continue
        supp={t-1,t}
        if any(x<=U for x in supp):
            continue
        if any((t+e*s)%u<=U for e in (-1,1)):
            continue
        if high_neighbors & supp:
            continue
        if any((t+e*s)%u in supp for e in (-1,1)):
            continue
        eligible.append(t)
    gadget=[]
    for t in (eligible if policy=='ascending' else list(reversed(eligible))):
        if all(not conflict(t,v,s,u) for v in gadget):
            gadget.append(t)
            if len(gadget)>=N:
                break
    record.update(eligible=len(eligible),chosen=len(gadget))
    if len(gadget)<N:
        return {**record,'status':'insufficient_gadgets'}
    for t in gadget:
        assert L[t-1]==L[t]==0
        L[t-1]=1
        L[t]=2
    g=[a[t]+L[t]-L[t+1] for t in range(u)]
    assert sum(g)==z
    gaps_ok= min(g)>=0 and max(g)<=3 and zero_run(g)<=3
    legal_ok= all(0<=L[t+1]<=L[t]+a[t] for t in range(u)) and L[0]==L[u]==0
    Knight=[0]*u
    for t in range(u):
        Knight[t*z%u]=L[t]
    assert max(Knight)==H
    q=[2**(H+1)-2**(H-Knight[-1])]
    for r in range(1,u):
        q.append(2**(H-Knight[r])-2**(H-Knight[r-1]))
    rtop=T*z%u
    high_ok=(1<=rtop<=z-1 and q[rtop]==1-2**H and q[rtop+1]==2**H-1
             and v3(q[rtop])==m+1 and v3(q[rtop+1])==m+1)
    gadget_ok=all(q[t*z%u] == -(3*2**(H-2)) and v3(q[t*z%u])==1 for t in gadget)
    depth1=sum(x!=0 and v3(x)==1 for x in q[1:])
    word=[]
    for gap in g:
        word.append(1)
        word.extend([0]*gap)
    assert len(word)==n and sum(word)==u
    D=(1<<n)-pow(3,u)
    F=0
    M=0
    for t in range(u):
        base=(t+(t*z)//u)
        term3=pow(3,u-1-t)
        M+=(1<<base)*term3
        F+=(1<<(base-L[t]))*term3
    loss=M-F
    assert loss>=0
    assert len([x for x in L[:-1] if x>0])<=U+2*N
    assert loss*u < 2*(1<<n)*len([x for x in L[:-1] if x>0])*M//pow(3,u) + M  # generous sanity, not proof
    prefix=cylinder(word,D,M,F)
    record.update(status='ok',gapmax=max(g),max_zero_gap_run=zero_run(g),
                  support=sum(x>0 for x in L[:-1]),legal_ok=legal_ok,gaps_ok=gaps_ok,
                  high_edges_ok=high_ok,gadgets_ok=gadget_ok,
                  actual_nonunit_v1=depth1,
                  max_val=max((v3(x) for x in q[1:] if x), default=0),
                  loss_fraction=str(Decimal(loss)/Decimal(M)),
                  D_divides_F=(F%D==0),
                  rho_mod_D_zero=(F%D==0),
                  prefix=prefix)
    assert legal_ok and gaps_ok and high_ok and gadget_ok and depth1>=N and prefix['identity_ok']
    return record


def main():
    results=[]
    for row in ROWS:
        for policy in POLICIES:
            results.append(probe(*row,policy))
    print(json.dumps(results,indent=2))
    with open(Path(__file__).with_name('results.json'),'w') as f:
        json.dump(results,f,indent=2)

if __name__=='__main__':
    main()
