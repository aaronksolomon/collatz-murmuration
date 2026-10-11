#!/usr/bin/env python3
"""EIGER01/03: preregistered source-consistent repayment-index audit.

Run: python3 eiger01_probe_fixed.py
No network, no dependencies, bounded 3-row DFS and 5 exact legal-family samples.
"""
import json
import math
from collections import Counter
from pathlib import Path

ROWS = [(8, 5), (13, 8), (21, 13)]
PRIMES = [11, 13, 17, 19, 23]
MAX_HEIGHT = 2
MAX_COMPLETE = 50_000
MAX_NODES = 200_000


def v3(a):
    if a == 0:
        return math.inf
    k = 0
    while a % 3 == 0:
        a //= 3
        k += 1
    return k


def height_boundary(L, u, z):
    M = max(L)
    H = [None] * u
    for t, h in enumerate(L):
        H[(t*z) % u] = h
    assert all(h is not None for h in H)
    v = [1 << (M-h) for h in H]
    q = [2*v[0]-v[-1]] + [v[r]-v[r-1] for r in range(1,u)]
    c = [0] * u
    c[0] = q[0]
    for r in range(1,u):
        c[u-r] = q[r]
    assert c[0] == q[0] and all(c[u-r] == q[r] for r in range(1,u))
    return M,H,q,c


def graded_depth(c, u, z):
    seq = [c[(t*z)%u] for t in range(u)]
    units = [t for t in range(u) if seq[t] % 3]
    if not units:
        return None
    best = 0
    for t in units:
        depth = 0
        for j in range(1,u):
            if v3(seq[(t-j)%u]) < j+1:
                break
            depth = j
        best = max(best,depth)
    return best


def gamma_ratio_check(L, u, z, c):
    n = u+z
    D = 2**n - 3**u
    assert D > 1 and math.gcd(u,n) == 1
    qk = pow(u, -1, n)
    kk = (qk*u-1)//n
    gamma = pow(2,qk,D)*pow(pow(3,kk,D), -1,D) % D
    assert pow(gamma,u,D) == 2 % D
    assert pow(gamma,n,D) == 3 % D
    qval = sum(c[s]*pow(gamma,s,D) for s in range(u)) % D
    j = [t + t*z//u - L[t] for t in range(u)]
    assert j[0] == 0 and all(j[t+1] >= j[t]+1 for t in range(u-1))
    rho = sum(2**j[t]*3**(u-1-t) for t in range(u))
    factor = (2**(max(L)+1)*(1-pow(gamma,-1,D))*pow(pow(3,u-1,D),-1,D))%D
    assert qval == (factor*rho)%D, (u,z,qval,(factor*rho)%D)
    return dict(D=D, gamma=gamma, qval=qval, rho_mod_D=rho%D,
                exact_ratio_factor=factor)


def inspect(L,u,z,with_phase=False):
    M,H,q,c = height_boundary(L,u,z)
    if M == 0:
        return None
    units = [r for r,x in enumerate(q) if x%3]
    nonunits = [r for r,x in enumerate(q) if x and x%3 == 0]
    assert len(units) >= 3
    assert sum(1 for r in units if 1<=r<=z) >= 2
    assert any(r==0 or r>z for r in units)
    depth = graded_depth(c,u,z)
    s = sum(x!=0 for x in q)
    hmax=max(abs(x) for x in q)
    D=2**(u+z)-3**u
    fires = 3*D*3**depth >= 2*s*hmax*2**(u+z)
    data = dict(L=L.copy(),M=M,s=s,q=q,c=c,unit_count=len(units),
                unit_positions=units, nonunit_positions=nonunits,depth=depth,
                bound_fires=fires)
    if with_phase:
        data.update(gamma_ratio_check(L,u,z,c))
    return data


def probe_row(u,z):
    a=[(t+1)*z//u-t*z//u for t in range(u)]
    assert math.gcd(u,z)==1 and 2**(u+z)>3**u+1
    L=[0]
    nodes=0
    completed=0
    stop=False
    counts=Counter()
    witnesses={}
    def dfs(t):
        nonlocal nodes, completed, stop
        if stop:
            return
        nodes+=1
        if nodes>MAX_NODES:
            stop=True
            return
        if t==u-1:
            completed+=1
            obj=inspect(L,u,z)
            if obj is None:
                counts['mechanical']+=1
            else:
                counts['nonzero']+=1
                if obj['nonunit_positions']:
                    counts['nonunit']+=1
                    counts['nonunit_grade_'+str(obj['depth'])]+=1
                    if obj['depth']==0:
                        witnesses.setdefault('nonunit_grade_zero', inspect(L,u,z,True))
                    if obj['depth']>=1:
                        witnesses.setdefault('nonunit_grade_positive', inspect(L,u,z,True))
                    if obj['bound_fires']:
                        counts['nonunit_selector_rejects']+=1
                        witnesses.setdefault('nonunit_selector_rejects', inspect(L,u,z,True))
                    if obj['unit_count']==3:
                        counts['nonunit_with_3_units']+=1
                        witnesses.setdefault('nonunit_with_3_units',inspect(L,u,z,True))
            if completed>=MAX_COMPLETE:
                stop=True
            return
        for x in range(min(MAX_HEIGHT,L[-1]+a[t])+1):
            L.append(x)
            dfs(t+1)
            L.pop()
            if stop:
                break
    dfs(0)
    return dict(u=u,z=z,D=2**(u+z)-3**u,nodes=nodes,
                completed=completed,complete=not stop,counts=dict(counts),
                witnesses=witnesses)


def dense_family_sample(ell):
    assert ell in PRIMES
    alpha=math.log2(3)-1
    m=math.ceil(alpha*ell)
    r=(-2*pow(m,-1,ell))%ell
    assert 1<=r<ell
    u=10*ell+r if (10*ell+r)%2 else 11*ell+r
    assert u%2 and (m*u+2)%ell==0
    z=(m*u+2)//ell
    n=u+z
    k=(u+ell)//2
    assert math.gcd(u,z)==1 and (k*z)%u==1
    a=[(t+1)*z//u-t*z//u for t in range(u)]
    A=next(x for x in [u//3,u//3+1] if a[x-1]==1)
    T=next(x for x in [2*u//3,2*u//3+1] if a[x-1]==1)
    L=[0 if t<A else (1 if t<T else 2) for t in range(u)]
    assert all(L[t+1]<=L[t]+a[t] for t in range(u-1))
    assert 0<=L[-1]+a[-1]
    x=inspect(L,u,z,True)
    assert x['M']==2 and x['s']==u and x['q'][0]==6
    assert x['depth']==0
    assert max(v3(c) for c in x['c'] if c)!=math.inf
    assert max(v3(c) for c in x['c'] if c)<=1
    assert len(x['nonunit_positions'])>=u/6-2
    eps=n-u*math.log2(3)
    assert 0<eps<12+2/ell
    result=dict(ell=ell,m=m,r=r,u=u,z=z,n=n,k=k,A=A,T=T,
                D=x['D'],epsilon=eps,s=x['s'],M=x['M'],
                nonunit_count=len(x['nonunit_positions']),
                all_v3_le_1=True,grade=x['depth'],
                rho_mod_D=x['rho_mod_D'],q0=x['q'][0],
                legal=True,full_target=(x['rho_mod_D']==0))
    return result


def main():
    result={'program':'EIGER01/03 source-consistent bounded audit',
            'rows':[probe_row(u,z) for u,z in ROWS],
            'prime_samples':[dense_family_sample(p) for p in PRIMES]}
    for r in result['rows']:
        print('ROW',(r['u'],r['z']),'complete',r['complete'],r['completed'],
              'nonunit',r['counts'].get('nonunit',0),
              'grade0',r['counts'].get('nonunit_grade_0',0),
              'fires',r['counts'].get('nonunit_selector_rejects',0))
    for s in result['prime_samples']:
        print('PRIME',s['ell'],'row',(s['u'],s['z']),'K',s['s'],
              'nonunit',s['nonunit_count'],'grade',s['grade'],
              'eps',round(s['epsilon'],6),'full_target',s['full_target'])
    f=Path(__file__).with_name('results_fixed.json')
    f.write_text(json.dumps(result,indent=2)+'\n')
    print('OUTPUT',f)


if __name__=='__main__':
    main()
