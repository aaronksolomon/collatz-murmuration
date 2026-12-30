"""Exact independent word benchmark with height averaged uniformly."""
from collections import defaultdict
from functools import lru_cache

def mul(z,w):
    a,b = z
    c,d = w
    return a*c+2*b*d,a*d+b*c

def scale(c,z):
    return c*z[0],c*z[1]

def add(z,w):
    return z[0]+w[0],z[1]+w[1]

def pos(z):
    a,b = z
    if a>=0 and b>=0:
        return bool(a or b)
    if a<=0 and b<=0:
        return False
    return a*a>2*b*b if a>0 else a*a<2*b*b

def powers(z,t):
    out=[(1,0)]
    for i in range(t):
        out.append(mul(out[-1],z))
    return out

def reference(m,t):
    tower=m=='tower'
    p=powers((0,1) if tower else (2,0),t)
    q=powers((1,1) if tower else (int(m),0),t)
    # (weight, time of record, weight at record) -> number of words
    states={(0,0,0):1}
    result={}
    for i in range(1,t+1):
        new=defaultdict(int)
        for (j,k,w),count in states.items():
            for u in (j,j+1):
                if pos(add(q[u-w],scale(-1,p[i-k]))):
                    new[(u,i,u)]+=count
                else:
                    new[(u,k,w)]+=count
        states=new
        assert sum(states.values())==2**i
        # Common denominator q^i * 2^i, numerator sum of p^k q^(i-w)
        top=(0,0)
        for (_,k,w),count in states.items():
            top=add(top,scale(count,mul(p[k],q[i-w])))
        bottom=scale(2**i,q[i])
        assert pos(top) and not pos(add(top,scale(-1,bottom)))
        result[i]=(top,bottom)
    return result

def floor_ppm(u,v):
    lo,hi=0,2000000
    def high(x):
        return pos(add(scale(x,v),scale(-1000000,u)))
    while not high(hi):
        hi*=2
    while hi-lo>1:
        mid=(hi+lo)//2
        if high(mid):
            hi=mid
        else:
            lo=mid
    return lo

ref={m:reference(m,52) for m in ('tower','3','5')}
print('map n actual_over_model_n_ppm actual_over_model_2n_ppm within5pct F2nF0_gt_Fn2')
with open('counts.txt') as stream:
    next(stream)
    for line in stream:
        m,*items=line.split()
        n,all0,f,g=map(int,items[:4])
        ratios=[]
        passed=True
        for t,x in ((n,f),(2*n,g)):
            top,bot=ref[m][t]
            u,v=scale(x,bot),scale(all0,top)
            ratios.append(floor_ppm(u,v))
            passed &= not pos(add(scale(20,u),scale(-21,v)))
            passed &= not pos(add(scale(19,v),scale(-20,u)))
        print(m,n,*ratios,passed,g*all0>f*f,flush=True)
