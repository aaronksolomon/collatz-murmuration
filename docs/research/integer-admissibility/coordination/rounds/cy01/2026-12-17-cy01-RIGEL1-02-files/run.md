# RIGEL1/02 · Exact checks

2026-12-17 Pacific. CY01, [active note](../2026-12-17-cy01-RIGEL1-02-work.md). Candidate evidence only. No external jobs.

## Run A · preregistration

Local sandbox, macOS, Python 3.9.6 standard library. One process, 900 s alarm and 1 GiB data limit, no large outputs. Command `/usr/bin/python3 -u - <<'PY'` followed by this block and `PY`. Print checkpoint counts. Exact integer arithmetic, timing only for resource use.

- Positive shortcut $3x+1$, ordinary binary inputs. Odd $3\le v<2^{16}$ for the signed rule. Valid odd $S_0$ parameters of degrees 1 through 13 in the $x^2+x+1$ encoding for eight actual steps, checking separation and seeking an affine-square failure.
- Section 3 construction, all $2^{2m}$ joint prescriptions at $1\le m\le5$ and opposite leading indicators at $m=8,16,32$. Length $n=l+m$ from the stopping rule. The header bounds $l\le5(\lceil\log_3 X\rceil+1)$, with $X$ as in (24).
- All starts $3\le x<2^{15}$ and all horizons $1\le n\le192$, stopping at the first state below three. Check the two balance formulas on sources. Count above-two contracting positive-odd-count parents with a nonempty tail and $R\ge1/K$ for $K=2,10,100$. Among tails with no odd carry column maximize mismatch count and separately duration, keeping the tuple ties specified by the code. A positive example rules out a finite implication only. A zero count proves no general assertion.

```python
import signal,resource,time
from functools import lru_cache
from collections import Counter
signal.alarm(900)
resource.setrlimit(resource.RLIMIT_CPU,(850,870))
resource.setrlimit(resource.RLIMIT_DATA,(2**30,2**30))
start=time.monotonic()
def step(v): return (3*v+1)//2 if v%2 else v//2
def tr(v):
    a=[]
    while v:
        v,r=divmod(v,3)
        a.append(r)
    return a
def split(a):
    c=d=0
    side=0
    for t in a:
        if t==1:
            c+=side==0
            d+=side==2
        else: side=t
    return c,d
def F(x): return split(tr(x))[0]%2
@lru_cache(120000)
def chk(v):
    a=tr(v); w=a.count(1); ell=int(a[-1]==1)
    c,d=split(a[:-1])
    assert (v-ell-c-d)%2==0
    y=step(v); b=tr(y)
    C,D=split(b[:-1])
    assert C==w//2+2*ell-1+b.count(0)+b.count(1)-a.count(0)-w
    Z=0
    for j,t in enumerate(a):
        if t!=1: continue
        prev=2 if 2*(v%3**j)<3**j else 0
        nxt=b[j+v%2] if j+v%2<len(b) else 0
        Z+=(nxt==prev==2)-(nxt==prev==0)
    assert c==(w+1)//2+Z-(ell and (2*(v%3**(len(a)-1))<3**(len(a)-1)))
    return c,d,ell
def add(v):
    j=0; a=[1]; z=carry=mask=0
    while j<v.bit_length()+4:
        x=(v>>j)&1
        y=(v>>(j-1))&1 if j else 0
        h=(v>>(j-2))&1 if j>=2 else 0
        carry=(x+(y if j else 1)+carry)//2
        a.append(x+carry)
        z=(x-y+h+(j==0)+z)//2
        mask|=(z%2)<<j
        if j:
            assert z==carry-y
            assert z==(a[-3:]==[2,1,2])-(a[-3:]==[0,1,0])
    assert step(v)==((v<<1)^v^(v>>1)^mask)
for v in range(3,65536,2): add(v)
def lift(v):
    # input v interpreted as bits of A on S0
    h=0
    for i in range(v.bit_length()):
        if v>>i&1: h^=35<<(4*i)
    z=h^1; f=0
    while z.bit_length()>2:
        i=z.bit_length()-3; z^=5<<i; f^=1<<i
    assert z==0
    return f
seen=set(); outside=0; affine=None
for v in range(3,2**14,2):
    if bin(v).count('1')%2==0: continue
    f=lift(v); y=f
    for _ in range(8): y=step(y)
    key=(v.bit_length(),y)
    assert key not in seen
    seen.add(key)
    outside+=y.bit_length()%2==1 and y.bit_length()>4
    if v>=16 and not (v&14) and affine is None:
        vals=[v^i for i in (0,6,10,12)]
        out=[lift(i) for i in vals]
        for _ in range(8): out=list(map(step,out))
        if out[0]^out[1]^out[2]^out[3]: affine=vals,out
print('adder,valid odd levels,even degree h above five,nonlinear',32767,len(seen),outside,affine,flush=True)
def construct(m,bits,target):
    Q=3**(m+2); b=4*m+8
    v=0
    for s in range(m):
        y=v
        for _ in range(s): y=step(y)
        if y%2!=bits[s]: v+=1<<s
    if v%3==0: v+=1<<m
    def scan(x):
        c=[]; d=[]
        for s in range(m):
            assert x%2==bits[s]
            a=tr(x)
            assert a[-1]==tr(1<<(m-s))[-1]
            u,w=split(a[:-1]); c.append(u%2); d.append(w%2)
            x=step(x)
        return c,d
    x=v+(1<<m)*3**((4*m+1)*b)
    c,_=scan(x)
    for k in range(1,m+1):
        if c[-k]==target[-k]: continue
        z=Q//(1<<(k+1)); H=pow(2**k,-1,9)
        for i,t in enumerate((H*Q+z,z,H*Q+z+1,z+1)):
            x+=t*(1<<m)*3**((4*k-3+i)*b)
            for j in range(1,m+1): c[-j]^=F(t<<j)
        assert c[-k]==target[-k]
    c,d=scan(x)
    assert c==target
    h=l=0; w=x
    while w>=1<<l:
        a=next(i for i in range(1,5) if (w<<(i+1))%9 in (4,7))
        w=((w<<(a+1))-1)//3; l+=a+1; h+=1
    assert l-w.bit_length() in (0,1)
    assert 3**(h+sum(bits))<2**(l+m)
    y=w
    for _ in range(l): y=step(y)
    assert y==x
    return l,h,w.bit_length(),sum(d)
count=0
for m in range(1,6):
    for q in range(1<<(2*m)):
        construct(m,[(q>>i)&1 for i in range(m)],[(q>>(m+i))&1 for i in range(m)])
        count+=1
print('prescriptions',count,flush=True)
for m in (8,16,32):
    bits=[int(tr(1<<j)[-1]==2) for j in range(m,0,-1)]
    print('opposite',m,construct(m,bits,[0]*m),flush=True)
stats=Counter(); best={}; emax={}; paths=0
for x in range(3,2**15):
    v=x; u=0; C=D=H=S=O=0; L=x.bit_length()
    for t in range(192):
        c,d,ell=chk(v)
        if t>=L:
            S+=c; O+=c>0; C+=c%2; D+=d%2; H+=(c^d)%2
        u+=v%2; v=step(v)
        if v<=2: break
        n=t+1
        if n<=L or not u or (1<<n)<=3**u: continue
        paths+=1
        rho=(v<<n)-3**u*x; denom=((1<<n)-3**u)*x
        for K in (2,10,100):
            if K*rho<denom: continue
            stats[K]+=1
            if C==0:
                stats[(K,'zero')]+=1
                rec=(H,n-L,S,O,x,n,u,v,rho,denom)
                if rec>best.get(K,()): best[K]=rec
                row=(n-L,H,S,O,x,n,u,v,rho,denom)
                if row>emax.get(K,()): emax[K]=row
print('parents',paths,stats)
print('best H',best,'best duration',emax)
print('cache',chk.cache_info(),'elapsed',round(time.monotonic()-start,2))
```

### Run A outcome and A1 preregistration

The macOS Python runtime refused the data-segment limit on line 6 with `ValueError: current limit exceeds maximum limit` before executing the mathematics. No results. Retry A1 with identical command, scope, checkpoints, CPU and wall limits, replacing line 6 with the following and adding `budget()` immediately after `for x in range(3,2**15):` at loop indentation. Use the same 1 GiB memory budget. Fixed arrays and the bounded cache are much smaller.

```python
def budget():
    assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss < 2**30
budget()
```

### A1 outcome and A2 preregistration

A1 stopped by keyboard interrupt before completing the first adder check. In `add`, the loop failed to advance its index, growing a list until interrupted. No evidence produced and no peak-memory figure recovered. Retry A2 with the exact A1 domain, command, predicates and limits. Replace `while j<v.bit_length()+4:` with `for j in range(v.bit_length()+4):` and append `budget(); print('peak bytes',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)` at the end of the program. All loops in the planned check now have a finite range, a decreasing polynomial degree, a decreasing numeral or a strictly decreasing inverse ratio at completed groups of steps.

### A2 outcome

Exit 0. All assertions passed. The scan identities were checked algebraically on the visited sources, with actual carry interpretation restricted to written positions. The signed normalization was checked separately from ordinary digit addition. The prefix counters count observations, including different horizons of the same start. The constructive test uses exact integer arithmetic and the same scan, so it is a consistency check, not independent evidence of the semantic identification in (20). The encoded source check considers degree, oddness and validity $A(1)=1$. Its outside counter counts images of even encoded degree above five. Reaching that count is sufficient to leave the six classes. The other images need not lie in those classes.

```text
adder,valid odd levels,even degree h above five,nonlinear 32767 4095 2047 ([49, 55, 59, 61], [1209602, 10889072, 10926737, 1214327])
prescriptions 1364
opposite 8 (3921, 1326, 3920, 8)
opposite 16 (14028, 4691, 14027, 16)
opposite 32 (52857, 17565, 52856, 32)
parents 1467789 Counter({100: 71162, 10: 6710, (100, 'zero'): 1783, 2: 1313, (10, 'zero'): 133, (2, 'zero'): 12})
best H {10: (4, 16, 14, 4, 1405, 27, 17, 1367, 2033705161, 7133978825), 100: (5, 13, 14, 6, 393, 22, 13, 152, 10965269, 1021792533), 2: (1, 9, 6, 2, 108, 16, 10, 103, 372916, 700596)} best duration {10: (16, 4, 14, 4, 1405, 27, 17, 1367, 2033705161, 7133978825), 100: (17, 4, 14, 4, 2810, 29, 18, 2051, 12470666422, 419955688630), 2: (9, 1, 6, 2, 108, 16, 10, 103, 372916, 700596)}
cache CacheInfo(hits=2024913, misses=52177, maxsize=120000, currsize=52177) elapsed 10.99
peak bytes 25493504
```

## Run B · preregistration

Test §7.1 on native positive shortcuts of $3x+1$ with the ordinary split. All $2^{2m}$ joint assignments for $1\le m\le3$, then $m=5,6,11,17,32,48$ with opposite-to-leading branches and each constant carry parity. Use $h=11(4m+8)+m+4$ and $2h+m\le n\le5h+m$. Check every requested bit by returning to the binary adder on each earlier odd row. Ignore $k\ge L_i$ because those trits are leading or absent by 01 (4), (9). Record $(l,h,\sum C,\sum c,\sum d,h_{\rm tail})$. Local macOS Python 3.9.6, 600 s alarm, 1 GiB RSS budget with checkpoints, standard library only. Same command wrapper as Run A with the following body.

```python
import signal,resource,time
signal.alarm(600)
start=time.monotonic()
def T(x): return (3*x+1)//2 if x&1 else x//2
def trits(x):
    a=[]
    while x:
        x,d=divmod(x,3)
        a.append(d)
    return a
def F(x):
    a=0; w=False
    for d in trits(x):
        if d==1: a+=not w
        else: w=(d==2)
    return a%2
def solve(m,p,c):
    assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss < 2**30
    b=4*m+8; Q=3**(m+2); K=m+4
    P=(2*3**(K-1)+(1<<m)-1)>>m
    v=0
    for s,bit in enumerate(p):
        a=v
        for _ in range(s): a=T(a)
        if a%2!=bit: v+=1<<s
    if v%3==0: v+=1<<m
    x=v+(P<<(m))*3**(11*b)
    base=[]
    for s in range(m):
        base.append(F(x%3**(len(trits(x))-1)))
        x=T(x)
    H={r:pow(2**r,-1,9) for r in range(1,6)}
    stream={r:[0]*r for r in H}
    for j in range(1,m+1):
        active=(j-1)%5+1
        for trial in (0,1):
            d=base[-j]; stream[active]=stream[active][:j]+[trial]
            for r in H:
                assert len(stream[r])>=j+1
                z=0
                for bit in stream[r][:j+1]: z=2*z+bit
                low=(Q*z+(1<<(j+1))-1)>>(j+1)
                d^=F(((H[r]*Q+low)<<j))^F(low<<j)
            if d==c[-j]: break
        else: raise AssertionError(('no toggle',j))
        a=stream[active]
        q=0
        for bit in a: q=2*q+bit
        delta=(H[active]<<(j+5))%9
        goal=(1-delta)%9 if delta%3==1 else 1
        w=(goal-16*q)%9
        a.extend([(w>>i)&1 for i in (3,2,1,0)])
    X=v+(P<<m)*3**(11*b)
    for r in H:
        z=0
        for bit in stream[r][:m+1]: z=2*z+bit
        z=(z*Q+(1<<(m+1))-1)>>(m+1)
        X+=(H[r]*Q+z)*3**((2*r-1)*b)*(1<<m)+z*3**(2*r*b)*(1<<m)
    h=11*b+K; l=0; y=X
    for _ in range(h):
        a=next(u for u in range(1,5) if (y<<(u+1))%9 in (4,7))
        y=((y<<(a+1))-1)//3; l+=a+1
    assert y.bit_length()==l and 3**(h+sum(p))<2**(l+m)
    rows=[]; C=[]; D=[]; e=[]
    for t in range(l+m):
        assert y>2
        if t>=l:
            s=t-l
            if s==0: assert y==X
            assert y%2==p[s]
            head=trits(y)[-1]
            assert head==trits(P<<(m-s))[-1]
            A=B=0
            for i,w in rows:
                k=t-i
                if k>=w.bit_length(): continue
                mask=(1<<k)-1
                ca=((w&mask)+((2*w+1)&mask))>>k
                bi=(w>>(k-1))&1
                A+=ca and not bi
                B+=bi and not ca
            assert A%2==c[s] and (A+B+head)%2==p[s]
            C.append(A); D.append(B); e.append((A+B)%2)
        if y&1: rows.append((t,y))
        y=T(y)
    return (l,h,sum(C),sum(a%2 for a in C),sum(d%2 for d in D),sum(e))
ct=0
for m in range(1,4):
    for q in range(1<<(2*m)):
        solve(m,[(q>>j)&1 for j in range(m)],[(q>>(j+m))&1 for j in range(m)])
        ct+=1
print('all pairs',ct,flush=True)
for m in (5,6,11,17,32,48):
    P=(2*3**(m+3)+(1<<m)-1)>>m
    p=[int(trits(P<<j)[-1]==2) for j in range(m,0,-1)]
    for z in (0,1):
        print(m,z,solve(m,p,[z]*m),flush=True)
print('elapsed,peak',round(time.monotonic()-start,2),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
```

### B outcome

Exit 0, all checks passed. The first two columns in the longer cases are $m$ and target parity. At $m=48$, the same prescribed branch word and leading word gave 5,626 actual carry ones entirely paired on one path, and 5,852 carry ones with odd counts in every column on the other. In both cases the binary-row trace has 48 disagreements. The initial states differ and retention is lost in this construction.

```text
all pairs 84
5 0 (947, 317, 82, 0, 5, 5)
5 1 (956, 317, 87, 5, 0, 5)
6 0 (1089, 362, 90, 0, 6, 6)
6 1 (1107, 362, 130, 6, 0, 6)
11 0 (1756, 587, 360, 0, 11, 11)
11 1 (1742, 587, 293, 11, 0, 11)
17 0 (2532, 857, 800, 0, 17, 17)
17 1 (2546, 857, 803, 17, 0, 17)
32 0 (4572, 1532, 2690, 0, 32, 32)
32 1 (4538, 1532, 2630, 32, 0, 32)
48 0 (6744, 2252, 5626, 0, 48, 48)
48 1 (6789, 2252, 5852, 48, 0, 48)
elapsed,peak 0.83 13942784
```
