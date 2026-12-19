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

### A · Outcome

Exit 0. All assertions passed, including the direct comparison at every level 4 to 22. Full stdout below. `both_critical` tests $3^j\ge B$ for the new level base $B$ in both samples. `immediate` means no extra old-level blocks after reaching the designated length. `new_success` means at least one completed block in the new level.

```text
19 max 10 cuts 10 12 {10: [(424761, 382720, '1011010101', 10, 382720, 191360, 0), (486049, 437942, '1101010110', 10, 437942, 218971, 0)], 12: []}
20 max 12 cuts 11 12 {11: [(547835, 740416, '01010110101', 11, 740416, 370208, 0), (629867, 851285, '01101010110', 12, 638464, 319232, 0), (756217, 1022051, '10101101010', 11, 1022051, 1533077, 1), (944801, 638464, '11010101101', 11, 638464, 319232, 0), (1008289, 681367, '11010110101', 12, 1022051, 1533077, 1)], 12: [(629867, 638464, '011010101101', 12, 638464, 319232, 0), (1008289, 1022051, '110101101010', 12, 1022051, 1533077, 1)]}
21 max 14 cuts 11 13 {11: [(1072123, 1449004, '01010110101', 11, 1449004, 724502, 0), (1156987, 1563700, '01011010101', 11, 1563700, 781850, 0), (1189755, 1607987, '01011010110', 11, 1607987, 2411981, 1), (1285227, 1737020, '01101010110', 11, 1737020, 868510, 0), (1371243, 1853273, '01101011010', 14, 1563700, 781850, 0), (1429497, 1932005, '10101011010', 12, 1449004, 724502, 0), (1542649, 2084933, '10101101010', 12, 1563700, 781850, 0), (2056865, 1389955, '11010110101', 13, 1563700, 781850, 0)], 13: [(1371243, 2084933, '0110101101010', 14, 1563700, 781850, 0), (2056865, 1563700, '1101011010101', 13, 1563700, 781850, 0)]}
22 max 12 cuts 12 14 {12: [(3828385, 3880622, '110101011010', 12, 3880622, 1940311, 0)], 14: []}
through 32 18 20 6 0 [(('cut', 'both_critical'), 0), (('cut', 'down'), 78), (('cut', 'immediate'), 73), (('cut', 'new_max'), 4), (('cut', 'new_success'), 31), (('cut', 'starts'), 97), (('cut', 'up'), 19), (('h', 'both_critical'), 0), (('h', 'down'), 9), (('h', 'immediate'), 8), (('h', 'new_max'), 1), (('h', 'new_success'), 3), (('h', 'starts'), 10), (('h', 'up'), 1)]
through 64 38 40 4 0 [(('cut', 'both_critical'), 0), (('cut', 'down'), 255), (('cut', 'immediate'), 230), (('cut', 'new_max'), 4), (('cut', 'new_success'), 131), (('cut', 'starts'), 331), (('cut', 'up'), 76), (('h', 'both_critical'), 0), (('h', 'down'), 24), (('h', 'immediate'), 22), (('h', 'new_max'), 3), (('h', 'new_success'), 10), (('h', 'starts'), 30), (('h', 'up'), 6)]
through 96 57 60 18 0 [(('cut', 'both_critical'), 0), (('cut', 'down'), 624), (('cut', 'immediate'), 550), (('cut', 'new_max'), 5), (('cut', 'new_success'), 350), (('cut', 'starts'), 816), (('cut', 'up'), 192), (('h', 'both_critical'), 0), (('h', 'down'), 40), (('h', 'immediate'), 37), (('h', 'new_max'), 3), (('h', 'new_success'), 22), (('h', 'starts'), 52), (('h', 'up'), 12)]
through 128 77 81 26 0 [(('cut', 'both_critical'), 0), (('cut', 'down'), 1166), (('cut', 'immediate'), 1045), (('cut', 'new_max'), 6), (('cut', 'new_success'), 719), (('cut', 'starts'), 1574), (('cut', 'up'), 408), (('h', 'both_critical'), 0), (('h', 'down'), 56), (('h', 'immediate'), 49), (('h', 'new_max'), 3), (('h', 'new_success'), 34), (('h', 'starts'), 74), (('h', 'up'), 18)]
done
```

## B · Inverse and silence checks, preregistration

Same command and limits as A. Ordinary shortcut $3x+1$. Every positive start $3\le v<2^{22}$ until the first $Q=1$ or exit below three, requiring even the last endpoint above two. Abort at 512 silent steps. Verify silent reversal to $T(v)$ for each nonempty segment. Print maximum by bit length, smallest maximizing start, endpoint and count reaching the bit length. Through 17 bits also check direct ternary counts, (9) and single-step reversal using the carry count from suffix comparisons. This is a test against initial height. Repeated starts at different offsets along one trajectory are separate observations.

Every $3\le x<2^{15}$ and $1\le n\le192$ as in 02 Run A2, all states above two, $0<u$, $3^u<2^n$, $L_0<n$ and $R\ge1/10$. Reconstruct the tail start from its smallest state and the observed support of odd carry columns. Include $R\ge1/2$ as a separate stratum. Print (tail length, minus start, length, tail start, anchor index, anchor value, endpoint, unreduced retention numerator and denominator) maximizing the displayed tuple among all-zero tails for each threshold. Memory checks per bit length and each 4096 starts in the parent test.

```python
import signal, resource
from functools import lru_cache
from collections import Counter
signal.alarm(600)
def budget():
    assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss < 2**30
def T(x):
    return (3*x+1)//2 if x%2 else x//2
def qscan(x):
    c=0
    while x>=3:
        c^=x%6==2
        x//=3
    return c
def carry(x):
    a=0
    t=1
    while x//t>=3:
        a+=x//t%3==1 and 2*(x%t)<t
        t*=3
    return a%2
q=bytearray(2**23)
for v in range(3,len(q)):
    q[v]=q[v//3]^(v%6==2)
def Q(v):
    return q[v] if v<len(q) else qscan(v)
def inv(v,e):
    if not (Q(4*v)^e):
        return 2*v
    assert v%3==2
    return (2*v-1)//3
def silent(v):
    y=v
    r=0
    while not Q(y) and T(y)>2:
        y=T(y)
        r+=1
        assert r<512
    if r:
        assert not Q(2*y)
        a=y
        for _ in range(r-1):
            a=inv(a,0)
        assert a==T(v)
    return r,y
for L in range(2,23):
    budget()
    mx=(-1,0,0)
    byL=0
    for v in range(max(3,2**(L-1)),2**L):
        if L<=17:
            assert qscan(v)==Q(v)
            assert Q(2*v)==carry(v)
            assert inv(T(v),carry(v))==v
            assert Q(v)==Q(2*T(v))
        r,y=silent(v)
        byL+=r>=L
        mx=max(mx,(r,-v,y))
    print('bits, max, start, endpoint, count>=bits',L,mx[0],-mx[1],mx[2],byL)
best={}
count=Counter()
for x in range(3,2**15):
    if not x%4096: budget()
    p=[x]
    u=0
    L=x.bit_length()
    c=[]
    for n in range(1,193):
        v=p[-1]
        if T(v)<=2: break
        u+=v%2
        p.append(T(v))
        if n<=L: continue
        c.append(carry(v))
        assert c[-1]==Q(p[-3])
        if not u or 3**u>=2**n: continue
        b=2**n*p[n]-3**u*x
        den=(2**n-3**u)*x
        if 10*b<den: continue
        a=min(range(L,n+1),key=p.__getitem__)
        y=p[a]
        for i in range(a-1,L-1,-1):
            y=inv(y,c[i-L])
        assert y==p[L]
        for k in (2,10):
            if k*b>=den:
                count[k,'tested']+=1
                if sum(c)==0:
                    count[k,'zero']+=1
                    z=(n-L,-x,n,p[L],a,p[a],p[n],b,den)
                    if k not in best or best[k]<z: best[k]=z
print('retained',sorted(count.items()),best)
```

### B · Outcome

Exit 0, all assertions passed. The 512 cap was never reached. Log-height comparison uses integer bit length. The retained parent counts concern all-zero **carry parity** in the complete tail, separately from the unrestricted $Q$ scan.

```text
bits, max, start, endpoint, count>=bits 2 2 3 8 1
bits, max, start, endpoint, count>=bits 3 5 7 20 2
bits, max, start, endpoint, count>=bits 4 4 11 20 3
bits, max, start, endpoint, count>=bits 5 16 27 233 6
bits, max, start, endpoint, count>=bits 6 17 54 233 7
bits, max, start, endpoint, count>=bits 7 18 108 233 12
bits, max, start, endpoint, count>=bits 8 18 222 1367 13
bits, max, start, endpoint, count>=bits 9 19 444 1367 21
bits, max, start, endpoint, count>=bits 10 19 891 302 27
bits, max, start, endpoint, count>=bits 11 20 1782 302 24
bits, max, start, endpoint, count>=bits 12 21 3564 302 18
bits, max, start, endpoint, count>=bits 13 22 7128 302 14
bits, max, start, endpoint, count>=bits 14 22 15095 51668 20
bits, max, start, endpoint, count>=bits 15 23 30209 1916 17
bits, max, start, endpoint, count>=bits 16 22 45286 51668 19
bits, max, start, endpoint, count>=bits 17 25 120837 1916 19
bits, max, start, endpoint, count>=bits 18 24 181256 1916 13
bits, max, start, endpoint, count>=bits 19 25 362512 1916 9
bits, max, start, endpoint, count>=bits 20 26 725024 1916 9
bits, max, start, endpoint, count>=bits 21 22 1184275 50021 7
bits, max, start, endpoint, count>=bits 22 25 3257473 1393001 7
retained [((2, 'tested'), 1313), ((2, 'zero'), 12), ((10, 'tested'), 6710), ((10, 'zero'), 133)] {10: (16, -514, 26, 41, 12, 31, 350, 1362087806, 12367941502), 2: (9, -108, 16, 71, 7, 71, 103, 372916, 700596)}
```
