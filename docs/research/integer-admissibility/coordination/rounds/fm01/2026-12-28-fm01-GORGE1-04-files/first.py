"""Fair first returns. All input masses are raw counts at the stated depth."""
import time,resource
from collections import defaultdict
from csv import writer
from fractions import Fraction
start=time.monotonic()
def mul(p):
    return p^(p<<1)^(p<<2)
powers=[1]
for i in range(20):powers.append(mul(powers[-1]))
def children(h,p):
    for e in (0,1):
        f=e^(p&1)
        if h==0 and f<e:e,f=f,e
        j=h+f-e
        z=(mul(p) if f else p)^f^(powers[j] if e else 0)
        assert not z&1
        yield j,z>>1
def height(h,p):
    return max(h,p.bit_length()-1-h)
def direct(n):
    def iterate(x):
        v=0
        for _ in range(n):
            if x&1:
                v+=1
                x=mul(x)^1
            x>>=1
        return v,x
    total=0
    for x in range(1<<n):
        a,u=iterate(x);b,v=iterate(x^1)
        total+=int(a==b and u^v==1)
    return total
def show(a,n):return round(Fraction(10**9*a,2**n))
with open("first.csv","w") as f:
    out=writer(f,lineterminator='\n')
    out.writerow('D n new_return new_exit alive all_visits_at_n cumulative_return_ppb cumulative_exit_ppb max_states'.split())
    for d in range(3,9):
        loc={(0,1):0}
        nxt=[]
        states=[(0,1)]
        for h,p in states:
            assert (bin(p).count('1')+h)%2==1
            kids=[]
            for s in children(h,p):
                if height(*s)>d:kids.append(-1)
                else:
                    if s not in loc:
                        loc[s]=len(states);states.append(s)
                    kids.append(loc[s])
            nxt.append(kids)
        size=len(states)
        mass=[1]+[0]*(size-1)
        total=exits=0
        hits=[0];renew=[1]
        for n in range(1,513):
            a=[0]*(size+1)
            for i,c in enumerate(mass):
                if c:
                    u,v=nxt[i]
                    a[u]+=c;a[v]+=c
            exit_n=a.pop()
            r=a[0];a[0]=0
            total=2*total+r
            exits=2*exits+exit_n
            live=sum(a)
            assert live+total+exits==1<<n
            hits.append(r)
            renew.append(sum(hits[i]*renew[n-i] for i in range(1,n+1)))
            if d==8 and n<=8:assert renew[n]==direct(n)
            mass=a
            if n<=32 or n in (40,48,56,64,80,96,112,128,160,192,224,256,320,384,448,512):
                out.writerow([d,n,r,exit_n,live,renew[n],show(total,n),show(exits,n),size])
            if time.monotonic()-start>1550:raise SystemExit(2)
        f.flush()
        print(d,size,show(total,n),show(exits,n),show(live,n),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,round(time.monotonic()-start),flush=True)
