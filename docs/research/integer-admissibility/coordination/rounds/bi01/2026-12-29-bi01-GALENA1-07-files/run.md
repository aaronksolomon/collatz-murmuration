# BI01 · GALENA1/07 · Exact checks

2026-12-29, Pacific. [Review](../2026-12-29-bi01-GALENA1-07-rev.md). Independent reader on a Mac, Python 3.9.6, standard library, integer or rational arithmetic only. Per attempt one process, 120 s wall, 8 GB cap, planned working set below 100 MiB. No search expansion or external jobs. Full source below each registration. Save its code block at the named path to reproduce. No cases dropped on failure.

## Run 1 · the two cubic orbits and the restricted box

Whole orders as in COBALT1/06 at 22:15. Compare [COBALT1’s run 2](../../fm01/2026-12-28-fm01-COBALT1-06-files/run.md). Root brackets have dyadic width $2^{-512}$. A sign test with unresolved bounds is a failure. Require correct residues, in-strip images and inverse checks at every orbit step. Predict strict modulus growth, 97 odd steps in 200 forward steps for $B-3$, 38 points in the projected window with $|c_2|\le40$, only 0 and 1 returning through step 60. The box uses the necessary difference bound and then exact filters. For $1+B$ predict strict growth for 40 steps in each direction at the corresponding two places. The latter is a same-system comparison. Report counts as found, including any discrepancy.

Command: `timeout 120 python3 /tmp/galena1_bi01_w8_r1.py`

```python
# Python 3.9+, cubic order coordinates (constant first).
import resource
D = 1 << 512
one = (1,0,0)
def comb(u,k,v): return tuple(a+k*b for a,b in zip(u,v))
def B(u):
    a,b,c = u
    return -d*c, a-h*c, b-g*c
def F(u):
    v = comb(comb(B(u),e,u),1,one) if u[0]%2 else u
    assert v[0] % d == 0
    c = -v[0]//d
    w = v[1]+h*c, v[2]+g*c, c
    assert B(w)==v
    return w
def P(x): return ((x+g*D)*x+h*D**2)*x+d*D**3
def root(left,right):
    a,b = left*D,right*D
    assert P(a)*P(b)<0
    while b-a>1:
        m = (a+b)//2
        if P(m)*P(a)<0: b=m
        else: a=m
    assert P(a)*P(b)<0
    return a
def bounds(u,x):
    a,b,c=u
    x2=[x*x,(x+1)**2]
    assert x*(x+1)>=0
    v=[b*x*D,b*(x+1)*D]
    w=[c*i for i in x2]
    return (a*D**2+min(v)+min(w),a*D**2+max(v)+max(w))
def sign(u,x):
    if not any(u): return 0
    l,r=bounds(u,x)
    assert l*r>0,(u,x)
    return 1 if l>0 else -1
def absolute(u,x):
    l,r=bounds(u,x)
    assert l*r>0
    return min(abs(l),abs(r)),max(abs(l),abs(r))
def strip(u):
    if e<0: return sign(u,b)>=0 and sign(comb(one,-1,u),b)>=0
    return sign(comb(one,1,u),b)>=0 and sign(comb(one,1,B(u)),b)>=0
def back(y):
    by=B(y)
    even = sign(comb(one,1,B(by)),b)>0 if e>0 else sign(comb(one,-1,by),b)>0
    if even: w=by
    else:
        u=comb(by,-1,one)
        m=g-e
        n=h-e*m
        rem=d-e*n
        assert abs(rem)==1
        q=comb(comb(B(B(u)),m,B(u)),n,u)
        w=tuple(-rem*i for i in q)
    assert F(w)==y and strip(w)
    return w
def path(u,n,x,reverse=False):
    assert strip(u)
    count=0
    start=u
    for _ in range(n):
        v = back(u) if reverse else F(u)
        assert strip(v)
        if not reverse: assert back(v)==u
        count+=(v if reverse else u)[0]%2
        assert absolute(v,x)[0]>absolute(u,x)[1]
        u=v
    a,c=absolute(u,x)
    assert a//D**2==c//D**2
    print(start,'back' if reverse else 'forward',n,'odd',count,'floor abs',a//D**2)
g,h,d,e = -4,0,2,-1
b,r,t=root(3,4),root(-1,0),root(0,1)
assert 2*t>D and abs(P(D))==D**3 and abs(d)==2
path((-3,1,0),200,r)
# A candidate satisfies |c1+(b+r)c2|<=2/3 and |value at r|<=1.
# b+r = 4-t. Use strict overbounds of one extra integer on each side.
count=0
cycles=[]
for j in range(-40,41):
    i0 = (j*(t-4*D))//D
    for i in range(i0-2,i0+3):
        a0 = -(bounds((0,i,j),r)[0]//D**2)
        for a in range(a0-2,a0+3):
            u=(a,i,j)
            if not strip(u): continue
            if sign(comb(u,1,one),r)<0 or sign(comb(u,-1,one),r)>0: continue
            count+=1
            v=u
            for k in range(1,61):
                v=F(v)
                if v==u:
                    cycles.append((u,k))
                    break
print('B candidates',count,'periodic',cycles)
g,h,d,e = 4,2,-2,1
b,r,t=root(-2,-1),root(-4,-3),root(0,1)
assert abs(P(-D))==D**3 and abs(d)==2
path((1,1,0),40,t)
path((1,1,0),40,r,True)
print('native ru_maxrss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
```

### Run 1 result

Registration 829b9bfe1a84, exit 0.

```text
(-3, 1, 0) forward 200 odd 97 floor abs 33955594747638877004818708101815947286808223294161615622170
B candidates 38 periodic [((0, 0, 0), 1), ((1, 0, 0), 1)]
(1, 1, 0) forward 40 odd 20 floor abs 30040610014987213
(1, 1, 0) back 40 odd 16 floor abs 987758890118161
native ru_maxrss 10862592
```

All the predictions hold. The first line gives the floor of the absolute value at the negative root. For the second cubic the last two trajectory lines refer to the positive and far negative roots respectively. These are finite checks of the branch arithmetic. Infinite escape follows separately by inequalities.

## Run 2 · exact root counts for the corrected family

For $P_n$ of 06 at 22:22–25, $3\le n\le64$, count the roots with real part above $1/2$ and those inside the unit circle via signed polynomial remainders on the imaginary axis after two rational substitutions. The difference less one counts simultaneously contracting embeddings off the tiling root, as proved in the review. No approximate zeros. Abort on a nonconstant common factor, a failed half-plane control or parity check. Six known half-plane counts, including a conjugate pair on either side. Check the drift bracket $10^{-7}<\Delta_{12}<1.2\cdot10^{-7}$ by dyadic isolation and elementary log bounds. Predict one contracting pair at degrees 7 and 8 and none at the other degrees through 12 as corrected. Beyond that range test when the pair first persists, without fitting a cutoff to the data. Report every count. Additional prediction for the test, some pair at each degree 32 through 64.

Command: `timeout 120 python3 /tmp/galena1_bi01_w8_r2.py`

```python
from math import comb, gcd
from fractions import Fraction as F
import resource
def norm(a):
    while a and not a[-1]: a.pop()
    if not a: return []
    h=gcd(*a)
    return [v//h for v in a]
def negrem(a,b):
    # Multiply dividends only by POSITIVE scalars.
    while len(a)>=len(b):
        t=abs(b[-1])
        c=a[-1]*(1 if b[-1]>0 else -1)
        a=[t*v for v in a]
        for i,v in enumerate(b): a[len(a)-len(b)+i]-=c*v
        a=norm(a)
    return [-v for v in a]
def count_right(p):
    n=len(p)-1
    assert p[n]
    # i^(-n) P(i t), in ascending order
    u=norm([c*(1,0,-1,0)[(j-n)%4] for j,c in enumerate(p)])
    v=norm([c*(0,1,0,-1)[(j-n)%4] for j,c in enumerate(p)])
    seq=[u]
    while v:
        seq.append(v)
        u,v=v,negrem(u[:],v)
    assert len(seq[-1])==1
    def var(x):
        a=[f[-1]*x**(len(f)-1) for f in seq]
        return sum(s*t<0 for s,t in zip(a,a[1:]))
    r=n-var(1)+var(-1)
    assert 0<=r<=2*n and r%2==0
    return r//2
def transform(p,cayley):
    # z = (u-1)/(u+1), or z = (1+u)/2.
    n=len(p)-1
    a=[0]*(n+1)
    for j,c in enumerate(p):
        if not c: continue
        for i in range(j+1):
            if cayley:
                for k in range(n-j+1):
                    a[i+k]+=c*comb(j,i)*(-1)**(j-i)*comb(n-j,k)
            else:
                a[i]+=c*comb(j,i)*2**(n-j)
    return a
for a,r in [([-1,1],1),([1,1],0),([2,-3,1],2),([-2,1,1],1),([2,2,1],0),([2,-2,1],2)]:
    assert count_right(a)==r
print('six controls OK')
def drift12():
    l,h=F(2),F(3)
    for _ in range(90):
        t=(l+h)/2
        if (t-2)*t**11>2*(t-1): h=t
        else: l=t
    # x/(1+x) <= log(1+x) <= x
    a,b=[(t-2)**2/(4*(t-1)) for t in (l,h)]
    L=a/(2+2*a)
    H=b/2
    print('n=12 scaled drift bounds times 10^14',L*10**14//1,-((-H*10**14)//1))
    assert F(1,10**7)<L<H<F(12,10**8)
drift12()
pairs=[]
for n in range(3,65):
    p=[2,-2]+[0]*(n-3)+[-2,1]
    assert len(p)==n+1 and sum(p)==-1 and p[0]==2
    r=count_right(transform(p,False))
    d=count_right(transform(p,True))
    j=r-d-1
    assert j>=0 and j%2==0
    pairs.append(j//2)
    if n<=12: print('n, right, disk, both outside tiling (embeddings)',n,r,d,j)
print('contracting conjugate pairs in order n=3..64',*pairs)
print('no pair at',*[i+3 for i,m in enumerate(pairs) if not m])
print('native ru_maxrss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
```

### Run 2 result

Registration 1776ef21b858, exit 0.

```text
six controls OK
n=12 scaled drift bounds times 10^14 11805605 11805609
n, right, disk, both outside tiling (embeddings) 3 2 1 0
n, right, disk, both outside tiling (embeddings) 4 2 1 0
n, right, disk, both outside tiling (embeddings) 5 2 1 0
n, right, disk, both outside tiling (embeddings) 6 2 1 0
n, right, disk, both outside tiling (embeddings) 7 4 1 2
n, right, disk, both outside tiling (embeddings) 8 4 1 2
n, right, disk, both outside tiling (embeddings) 9 4 3 0
n, right, disk, both outside tiling (embeddings) 10 4 3 0
n, right, disk, both outside tiling (embeddings) 11 4 3 0
n, right, disk, both outside tiling (embeddings) 12 4 3 0
contracting conjugate pairs in order n=3..64 0 0 0 0 1 1 0 0 0 0 1 1 1 1 1 0 1 1 1 1 1 1 2 2 1 1 1 1 2 2 2 2 1 1 2 2 2 2 2 2 3 2 2 2 2 2 3 3 3 3 2 2 3 3 3 3 3 3 3 3 3 3
no pair at 3 4 5 6 9 10 11 12 18
native ru_maxrss 12238848
```

Both predictions hold. There is a contracting pair at 7 and 8, again at 13 through 17, none at 18, and at least one at each degree 19 through 64. The last observation is finite here. The review supplies a separate argument from 65 on. The drift at degree 12 exceeds $10^{-7}$, although it rounds to that order of magnitude.
