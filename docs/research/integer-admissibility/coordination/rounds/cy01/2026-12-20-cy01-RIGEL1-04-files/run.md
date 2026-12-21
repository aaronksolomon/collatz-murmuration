# RIGEL1/04 · Exact checks

[Work](../2026-12-20-cy01-RIGEL1-04-work.md). 2026-12-20 Pacific, CY01. Each run is a single local process, macOS Python 3.9.6 standard library, 600 seconds by alarm, 1 GiB RSS budget with bounded tables and checkpoints. Exact integer and rational arithmetic. Command `/usr/bin/python3 -u - <<'PY'` then the listed code and `PY`. Candidate author checks only.

## A · Matched critical populations

All starts of (8) with odd endpoints (including the start), $g=3,5$ with constants as in §5, $u=8,32,100,306,512$ odds, $n=\lceil u\log_2g\rceil$. Enumerate by gap classes and the preceding success flag. Count the unrestricted population, the nonempty-visit population and the charges (6)–(7), including zero reads. Cross-check the latter population for three via matching up failures to preceding successes. Bound the asymptotic stationary point of the resulting binomial sum with a rational enclosure for $\log_2(3/2)$ from integer bit length and 48 bisections on each side. RSS checks at each row. Print rates rounded down in units of $10^{-7}$ and the full counts at $u=306$.

```python
import signal,resource
from math import comb
from fractions import Fraction as F
from itertools import groupby
signal.alarm(600)
def check():
    assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss<2**30
def rate(x):
    return x.numerator*10**7//x.denominator
def rows(g,u):
    n=(g**u).bit_length()
    e=n-u
    h=[0]+[(g**i).bit_length()-i for i in range(1,u+1)]
    h=[y-x for x,y in zip(h,h[1:])]
    b={3:2,5:4}[g]
    def dp():
        d={(0,False):(1,0,0)}
        for a in h:
            nxt={}
            for (used,prev),(cnt,charge,M) in d.items():
                for s in range(a+2):
                    if used+s>e or s<a and not prev: continue
                    key=used+s,s==a
                    q,r,t=nxt.get(key,(0,0,0))
                    nxt[key]=(q+cnt,r+charge+cnt*int(g==3 and a==1 and s!=1),t+M+cnt*(1+s//b))
            d=nxt
        return [sum(v[i] for k,v in d.items() if k[0]==e) for i in range(3)]
    cnt,charge,M=dp()
    if g==3:
        assert h[:3]==[1,1,0]
        runs=[len(list(v)) for a,v in groupby(h[2:]) if a]
        assert max(runs)<=2
        A,D=runs.count(1),runs.count(2)
        count=twice=0
        for f in (0,1):
            for i in range(A+1):
                for j in range(D+1):
                    k=f+i+j
                    m=u-2*k
                    if k>m: continue
                    z=comb(A,i)*comb(D,j)*2**j
                    r=z*comb(m,k)
                    count+=r
                    twice+=2*k*r
                    if k: twice+=z*comb(m-1,k-1)*(2*(e-k-f)-j)
        assert (count,twice)==(cnt,2*charge)
    allcnt=comb(n-1,u-1)
    allM=u*sum(comb(n-1-b*j,u-1) for j in range(e//b+1))
    print('g u n, sizes in bits, M/all, M/admit, H/admit',g,u,n,(allcnt-1).bit_length(),(cnt-1).bit_length(),rate(F(allM,n*allcnt)),rate(F(M,n*cnt)),rate(F(charge,n*cnt)))
    if u==306: print('allcnt allM cnt M H',allcnt,allM,cnt,M,charge)
for g in (3,5):
    for u in (8,32,100,306,512):
        check()
        rows(g,u)
lo=F(0)
hi=F(1,3)
ml=F((3**65536).bit_length()-1,65536)-1
mh=ml+F(1,65536)
def bounds(q):
    t=(1-3*q)**3/(q*(1-2*q)**2)
    return ((2-3*mh)*t/(1+t),(2-3*ml)*t/(1+t),(2*ml-1)*2*t/(1+2*t),(2*mh-1)*2*t/(1+2*t))
def root(i):
    a,b=lo,hi
    for _ in range(48):
        q=(a+b)/2
        if sum(bounds(q)[i::2])>q: a=q
        else: b=q
    return a,b
a=root(0)[0]
b=root(1)[1]
jl,jh=bounds(b)[2],bounds(a)[3]
low=(a+a*(ml-b-jh/2)/(1-2*a))/(1+mh)
high=(b+b*(mh-a-jl/2)/(1-2*b))/(1+ml)
print('scaled enclosing endpoints, add one to upper',rate(a),rate(b),rate(low),rate(high))
```
