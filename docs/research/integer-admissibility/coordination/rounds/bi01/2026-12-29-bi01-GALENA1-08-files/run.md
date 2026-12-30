# BI01 · GALENA1/08 · Exact checks

2026-12-29 Pacific. [Live file](../2026-12-29-bi01-GALENA1-08-work.md). Mac arm64, Python 3.9.6. One enumeration at a time, integer arithmetic only. Cap 8 GB and at most 30 min per attempt. No external jobs. Complete source below each registration unless an earlier version is explicitly reused. No dropped cases.

## Run 1 · C52 two-halves baseline

Direct comparison of the modular join against all start numerators up to reflection through depth 12 for half budgets up to four (two at depth one). Require set equality, all recovered change positions and the known full minima in GALENA1/06 run 7. Then use budget $\lfloor(B-1)/8\rfloor$ at depths 1–32 for the first half or second half, with the same unit and exact shift. Report half-candidate count, smallest full count on that restricted population if nonempty and violations including both orientations. Predict no violation and equality on the exhaustive comparison. Any failed assertion blocks extension. 120 s, working set below 100 MiB.

Command (save the Python block to the named path)

`timeout 120 python3 /tmp/galena1_bi01_w9_r1.py`

```python
from itertools import combinations
from bisect import bisect_left, bisect_right
from math import comb
import resource
def hits(r,q,n):
    v=0
    for _ in range(n):
        v+=q<4*r<3*q
        r=2*r%q
    return v
def short(B,k):
    s=2*B
    Q=3**B
    D=1<<(s+1)
    def side(t,offset):
        for a in combinations(range(s),t):
            z=sum((-1)**(offset+i)*(1<<(s-j)) for i,j in enumerate(a))
            yield (-Q*z)%D,a
    seen=set()
    for j in range(1,k+1):
        a=j//2
        y=sorted(side(j-a,a))
        keys=[u for u,v in y]
        for x,first in side(a,0):
            lo=(-x-(j%2)*Q)%D
            for start in (lo,lo-D):
                for idx in range(bisect_right(keys,start),bisect_left(keys,start+Q)):
                    z,last=y[idx]
                    if first and first[-1]>=last[0]: continue
                    c=z-start
                    assert 0<c<Q
                    if c%3==0: continue
                    v=c*pow(D,-1,Q)%Q
                    L=(v*D)//Q
                    assert (v*D)%Q==c and 0<2*v<Q
                    assert tuple(i for i in range(s) if ((L>>(s-i))^(L>>(s-1-i)))&1)==first+last
                    assert v not in seen
                    seen.add(v)
    return seen
mins=[4,2,5,5,7,6,8,8,10,7,8,9]
for B in range(1,13):
    Q=3**B
    k=min(4,2*B)
    A=short(B,k)
    ref={r for r in range(1,(Q+1)//2) if r%3 and hits(r,Q,2*B)<=k}
    assert A==ref
    m=min(hits(r,Q,4*B) for r in range(1,(Q+1)//2) if r%3)
    assert m==mins[B-1]
    print('cross',B,len(A),m)
for B in range(1,33):
    s=2*B
    Q=3**B
    U=pow(2,s,Q)
    V=pow(U,-1,Q)
    A=short(B,(B-1)//8)
    values=[]
    for r in A:
        assert hits(r,Q,s)<=(B-1)//8
        values.extend(hits(y,Q,2*s) for y in (r,r*V%Q))
    print('target',B,len(A),min(values,default='-'),sum(4*z<B for z in values))
print('maxrss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
```
