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
