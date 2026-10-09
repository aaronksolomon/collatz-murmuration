"""KITE13/09 preregistered deterministic legal height-two residue placement panel.
No external libraries. Run: python3 placement_probe.py.
"""
from random import Random
import json
SEED=20261009
ROWS=((41,65,2000),(306,485,150))
def step(h,c):
    out=[h]
    if c==1 and h<2:out.append(h+1)
    if c==0 and h>0:out.append(h-1)
    return out
def count_tails(c):
    u=len(c)
    N=[[0]*3 for _ in range(u+1)]
    N[u][0]=1
    for t in range(u-1,-1,-1):
        for h in range(3):
            N[t][h]=sum(N[t+1][j] for j in step(h,c[t]))
    return N
def sample(c,N,rng):
    H=[0]
    for t,bit in enumerate(c):
        opts=step(H[-1],bit)
        r=rng.randrange(sum(N[t+1][j] for j in opts))
        for j in opts:
            if r<N[t+1][j]:
                H.append(j)
                break
            r-=N[t+1][j]
    assert H[-1]==0
    return H
def depth(mult,mech,D):
    s,q=0,1
    while q*D<mult*mech:
        s+=1
        q*=3
    return s,q
def residue(t,e,r,q):
    weight=0
    count=0
    u=len(e)
    for j in range(r):
        weight+=(1<<count)*3**(r-1-j)
        count+=e[(t-r+j)%u]
    return (weight*pow(2,-count,q))%q
def main():
    rng=Random(SEED)
    out=[]
    for u,n,limit in ROWS:
        k=n-u
        q=[t*k//u for t in range(u+1)]
        c=[q[t+1]-q[t] for t in range(u)]
        D=2**n-3**u
        assert D>0
        mech=sum((1<<(t+q[t]))*3**(u-1-t) for t in range(u))
        r,mod=depth(4,mech,D)
        s2,_=depth(8,mech,D)
        assert r<=40 and s2<=40
        N=count_tails(c)
        eligible=0
        failures=0
        survivors=0
        incidence=0
        least_distinct=u
        first_fail=None
        first_survivor=None
        for trial in range(limit):
            H=sample(c,N,rng)
            b=[c[t]+H[t]-H[t+1] for t in range(u)]
            assert all(z in (0,1) for z in b) and sum(b)==k
            word=''.join(map(str,b))
            nf=len({''.join(word[(t-s2+j)%u] for j in range(s2))
                    for t in range(u)})
            least_distinct=min(least_distinct,nf)
            if nf!=u:continue
            eligible+=1
            e=[1+z for z in b]
            bad=[]
            for t in range(u):
                if H[t]>1:continue
                rem=residue(t,e,r,mod)
                minimum=rem if rem else mod
                if minimum*D >= (1<<(H[t]+1))*mech:
                    bad.append([t,H[t],minimum,(1<<(H[t]+1))*mech,D])
            if bad:
                failures+=1
                incidence+=len(bad)
                if first_fail is None:
                    first_fail=dict(trial=trial,b_word=word,max_h=max(H),
                                    violations=len(bad),first=bad[0])
            else:
                survivors+=1
                if first_survivor is None:
                    first_survivor=dict(trial=trial,b_word=word,max_h=max(H))
        out.append(dict(u=u,n=n,k=k,D=D,M=f'{mech}/{D}',r=r,
              three_to_r=mod,s2=s2,trials=limit,full_R4_factor_distinct=eligible,
              rejected_by_height_le_1_residue=failures,residue_survivors=survivors,
              total_failing_phase_incidences=incidence,
              min_factor_distinct_seen=least_distinct,
              initial_complete_path_count=N[0][0],
              first_fail=first_fail,first_survivor=first_survivor))
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
