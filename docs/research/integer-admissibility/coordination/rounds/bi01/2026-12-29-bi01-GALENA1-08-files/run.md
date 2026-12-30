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

### Run 1 result

Registration 8ffbedda3c9e, exit 0.

```text
cross 1 1 4
cross 2 3 2
cross 3 8 5
cross 4 15 5
cross 5 30 7
cross 6 55 6
cross 7 56 8
cross 8 90 8
cross 9 88 10
cross 10 131 7
cross 11 119 8
cross 12 141 9
target 1 0 - 0
target 2 0 - 0
target 3 0 - 0
target 4 0 - 0
target 5 0 - 0
target 6 0 - 0
target 7 0 - 0
target 8 0 - 0
target 9 0 - 0
target 10 0 - 0
target 11 0 - 0
target 12 1 13 0
target 13 0 - 0
target 14 0 - 0
target 15 0 - 0
target 16 0 - 0
target 17 0 - 0
target 18 0 - 0
target 19 0 - 0
target 20 0 - 0
target 21 0 - 0
target 22 0 - 0
target 23 0 - 0
target 24 5 21 0
target 25 8 23 0
target 26 1 26 0
target 27 0 - 0
target 28 6 32 0
target 29 0 - 0
target 30 4 31 0
target 31 0 - 0
target 32 7 29 0
maxrss 10928128
```

Both checks passed. Through 12 the complete small sets agree. Through 32 no bad full word survives the necessary poor-half test. The restricted minimum is not a global minimum. There are seven reflected half candidates at 32, none giving a count below 29 on either side.
