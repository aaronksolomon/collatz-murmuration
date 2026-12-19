# CY01 RIGEL1/03 · Reproducible checks

[Work](../2026-12-18-cy01-RIGEL1-03-work.md), 2026-12-18 Pacific. Author evidence only. macOS Python 3.9.6, standard library, one local process per run. Each uses a 600 second alarm, 1 GiB RSS budget checked at checkpoints with bounded data structures, exact arithmetic. Execute `/usr/bin/python3 -u - <<'PY'` followed by the listed code and the closing `PY`. No external jobs.

## A · Endpoint and exit tests, preregistration

Positive shortcut $3x+1$, all native level words for $4\le\ell\le128$ at the first length where every image interval has width at most $3^m$, and at $h=\lceil\log_3N\rceil$. Include all overlapping starts. Check exact reconstruction, follow the successful blocks to the first failure and through the next chain, check the entry test, and record the joint counts. Stop on a repeat or an unexpected length. Independent direct scan through level 22 for multiplicities, maxima and every exit after success. Print levels 19–22 with each survivor as (start, endpoint at length $m$, branch word, total blocks, last endpoint, entry, next block count). Further checks every 32 levels. The same exit can appear multiple times. This is an exact test of finite implications, no independence or limiting inference.

```python
import signal, resource
from fractions import Fraction as F
from collections import Counter
signal.alarm(600)
def budget():
    assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss < 2**30
def step(x,N):
    k=1+(3*x+1>=4*N)
    a,r=divmod(3*x+1,1<<k)
    return a if r==0 else None
def pred(y,N):
    x,r=divmod((4 if 2*y<3*N else 2)*y-1,3)
    return x if not r else None
def exit1(y,N):
    assert step(y,N) is None
    return ((3*y+1)//2,2*N) if y%2 else (y//2,N//2)
def path(x,N):
    p=[x]
    for _ in range(2*N.bit_length()+1):
        t=step(p[-1],N)
        if t is None:
            return p
        assert t not in p and N<=t<2*N and pred(t,N)==p[-1]
        p.append(t)
    raise AssertionError(p)
def new(pieces,N,m):
    t=3**(m+1)
    cut=F(4*N-1,3)
    for a,b,r,w in pieces:
        for k,u,v in [(1,a,min(b,cut)),(2,max(a,cut),b)]:
            if u<v:
                d=2**k
                yield (3*u+1)/d,(3*v+1)/d,(3*r+1)*pow(d,-1,t)%t,w+str(k-1)
def ceil(a):
    return -(-a.numerator//a.denominator)
def level(l):
    N=2**(l-1)
    h=0
    while 3**h<N:
        h+=1
    parts=[(F(N),F(2*N),0,'')]
    first=None
    answers={}
    for m in range(1,h+1):
        parts=list(new(parts,N,m-1))
        assert len(parts)<=m+1
        t=3**m
        if first is None and max(b-a for a,b,r,w in parts)<=t:
            first=m
        if m in (first,h):
            rows=[]
            for a,b,r,w in parts:
                y=r+t*ceil((a-r)/t)
                if y>=b:
                    continue
                assert y+t>=b
                x=y
                for bit in w[::-1]:
                    assert int(bit)==(2*x<3*N)
                    x=pred(x,N)
                    assert x is not None
                p=path(x,N)
                assert p[m]==y
                z,B=exit1(p[-1],N)
                assert pred(z,B) is None
                q=path(z,B)
                rows.append((x,y,w,len(p)-1,p[-1],z,len(q)-1))
            answers[m]=sorted(rows)
    return first,h,answers
hist=Counter()
for l in range(4,129):
    budget()
    d,h,ans=level(l)
    N=2**(l-1)
    if l<=22:
        counts=Counter()
        best=0
        for x in range(N,2*N):
            p=path(x,N)
            best=max(best,len(p)-1)
            for m in ans:
                counts[m]+=len(p)>m
            if len(p)>1:
                z,B=exit1(p[-1],N)
                assert pred(z,B) is None
        for m in ans:
            assert counts[m]==len(ans[m])
        if l>=19:
            print(l,"max",best,"cuts",d,h,ans)
    for name,m in [('cut',d),('h',h)]:
        for x,y,w,L,v,z,j in ans[m]:
            hist[name,'starts']+=1
            hist[name,'immediate']+=L==m
            hist[name,'up' if z>v else 'down']+=1
            hist[name,'new_success']+=j>0
            hist[name,'both_critical']+=3**j>=2**(z.bit_length()-1)
            hist[name,'new_max']=max(j,hist[name,'new_max'])
    if l%32==0:
        print('through',l,d,h,len(ans[d]),len(ans[h]),sorted(hist.items()))
print('done')
```
