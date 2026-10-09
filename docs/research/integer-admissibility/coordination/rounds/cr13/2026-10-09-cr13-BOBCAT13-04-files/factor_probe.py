#!/usr/bin/env python3
"""BOBCAT13/04 Run 2: bounded exact same-word factor/endpoint probe."""
from math import gcd
from pathlib import Path
from random import Random
import json

ROWS = [(41, 24), (306, 179)]  # (u,k)
SEED = 1313004
DRAWS = 400
HEIGHT = 2

def successors(c, h):
    return tuple(j for j in (h, h+(1 if c else -1)) if 0 <= j <= HEIGHT)

def draw(c, suffix, rng):
    out=[0]
    for t in range(len(c)):
        opts=successors(c[t],out[-1])
        total=sum(suffix[t+1][j] for j in opts)
        assert total == suffix[t][out[-1]] and total>0
        n=rng.randrange(total)
        for j in opts:
            if n < suffix[t+1][j]:
                out.append(j)
                break
            n -= suffix[t+1][j]
    assert out[0] == out[-1] == 0 and len(out)==len(c)+1
    return out

def factors(b,s):
    return len({tuple(b[(t+j)%len(b)] for j in range(s))
                for t in range(len(b))})

def run(u,k,rng):
    assert gcd(u,k)==1 and 2*k>u and 5*k<3*u and u<=306
    n=u+k
    c=[((t+1)*k)//u-(t*k)//u for t in range(u)]
    m=[(t*n)//u for t in range(u)]
    weights=[2**m[t]*3**(u-1-t) for t in range(u)]
    rho0=sum(weights)
    d=2**n-3**u
    assert d>0
    s=1
    while 3**s*d < 8*rho0:
        s+=1
    assert s<u
    suffix=[[0]*3 for _ in range(u+1)]
    suffix[u][0]=1
    for t in range(u-1,-1,-1):
        for h in range(3):
            suffix[t][h]=sum(suffix[t+1][v] for v in successors(c[t],h))
    assert suffix[0][0]>1
    counts={}
    first=None
    best=None
    zeros=0
    for index in range(DRAWS):
        H=draw(c,suffix,rng)
        b=[c[t]+H[t]-H[t+1] for t in range(u)]
        assert all(v in (0,1) for v in b) and sum(b)==k
        f=factors(b,s)
        counts[f]=counts.get(f,0)+1
        changes=sum(H[t]!=H[t+1] for t in range(u))
        support=sum(H[t]>0 for t in range(u))
        rho=sum(weights[t]>>H[t] for t in range(u))
        residue=rho%d
        zeros+=(residue==0)
        item={'sample_index':index,'factor_count':f,
              'Hmax':max(H),'changes':changes,'support':support,
              'rho':str(rho),'D':str(d),
              'endpoint_remainder':str(residue),
              'b':''.join(map(str,b)), 'H':''.join(map(str,H[:-1]))}
        if best is None or (f,changes,support)>(best['factor_count'],best['changes'],best['support']):
            best=item
        if f==u and first is None:
            first=item
    return {'u':u,'k':k,'n':n,'s':s,'samples':DRAWS,
            'rho_mech':str(rho0),'D':str(d),
            'rooted_path_count':str(suffix[0][0]),
            'histogram':{str(f):cnt for f,cnt in sorted(counts.items())},
            'max_factor_count':best['factor_count'],
            'endpoint_zero_count':zeros,
            'first_full_factor':first,'best':best}

def main():
    rng=Random(SEED)
    results=[run(u,k,rng) for u,k in ROWS]
    assert sum(x['samples'] for x in results)<=800
    out={'seed':SEED,'height':HEIGHT,
         'method':'exact suffix DP and uniform legal rooted path draws',
         'results':results}
    path=Path(__file__).parent/'factor-summary.json'
    path.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    for r in results:
        print(r['u'],r['k'],'s',r['s'],
              'best',r['max_factor_count'],'/',r['u'],
              'first',r['first_full_factor'] and r['first_full_factor']['sample_index'],
              'endpoint zeros',r['endpoint_zero_count'])

if __name__=='__main__':
    main()
