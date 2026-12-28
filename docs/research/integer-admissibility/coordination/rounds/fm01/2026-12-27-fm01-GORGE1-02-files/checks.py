from collections import Counter,defaultdict
from csv import reader,writer
from fractions import Fraction as F
from math import isqrt
from base64 import b64decode
from zlib import decompress

def rows(f):
    with open(f) as d:
        r=reader(d);next(r)
        yield from r

def atan(q):
    # atan(1/sqrt(q))*sqrt(q)
    v=sum(F((-1)**j,(2*j+1)*q**j) for j in range(50))
    return v,v+F(1,101*q**50)

a,b=atan(25);c,d=atan(239**2)
p=16*a/5-4*d/239
q=16*b/5-4*c/239
t=isqrt(7*10**72)
l,h=atan(7)
lo=1-2*h*10**36/(p*t)
hi=1-2*l*10**36/(q*(t+1))
assert 0<hi-lo<F(1,10**32)
def cf(s):
    x=lo+F(s,2);y=hi+F(s,2)
    prev,now=1,0
    prev_p,now_p=0,1
    while now<10**10:
        a=x//1;assert a==y//1
        prev,now=now,a*now+prev
        prev_p,now_p=now_p,a*now_p+prev_p
        x,y=1/(y-a),1/(x-a)
        yield now,prev,now_p,x,y

def digits(a,b):
    assert a<=b
    x=a*10**9//1
    assert x==b*10**9//1
    return f"{x//10**9}.{x%10**9:09d}"

def replay(s,a,b,u,n,maximum,t):
    z0=a,b;seen=0;mx=-1;at=-1
    sg=1 if s[0]=='p' or s=='lo' else -1
    mult=1 if s[1]=='p' else -1
    for j in range(n):
        norm=a*a+a*b+2*b*b
        if norm>mx:mx=norm;at=j
        if j:assert (a,b)!=z0
        if a%2:
            seen+=1
            if s=='lo':a,b=a+2*b+1,-a
            else:a,b=1+mult*(2*b-a),-mult*(a+2*b)
        a,b=sg*(a//2+b),-sg*(a//2)
    assert (a,b)==z0 and seen==u and (mx,at)==(maximum,t)

def audit():
    cyc=defaultdict(Counter)
    data={}
    for s,k,a,b,m,n,u,t,x,i,j,l in rows("cycles.csv"):
        if a=='open':continue
        k,a,b,m,n,u,t,x,i,j,l=map(int,(k,a,b,m,n,u,t,x,i,j,l))
        if not k:continue
        assert m==a*a+a*b+2*b*b
        data[s,k]=(a,b,m,n,u,t,x,i,j,l)
        if n<=10000000:replay(s,a,b,u,n,x,t)
        assert (s,a,b) not in cyc
        cyc[s,a,b]=n,u,m,i,j,l
    for s,k,a,b,m,n,u,t,x,i,j,l in rows("extended.csv"):
        if a=='open' or k=='0':continue
        n,u,m,i,j,l=map(int,(n,u,m,i,j,l))
        z=cyc[s[1:],int(a),int(b)]
        assert z[:3]==(n,u,m) and all(y>=x for x,y in zip((i,j,l),z[3:]))
    for s,b,a,n,enc in rows("atlas.csv"):
        b,a,n=map(int,(b,a,n))
        v=decompress(b64decode(enc))
        assert len(v)==n
        for r,key in enumerate(v):
            if (s,key) in data:
                aa,bb,m,*_=data[s,key]
                if (aa,bb)==(a+r,b):assert key
            if (s,a+r,b) in cyc:assert data[s,key][:2]==(a+r,b)
            if a+r==b==0:assert key==0
    seen=Counter()
    conv={s:{z[0]:z[1:] for z in cf(s)} for s in [0,1]}
    for (s,k),(_,_,_,n,u,*_) in data.items():seen[s,n,u]+=1
    with open('phase.csv','w') as o:
        w=writer(o,lineterminator='\n')
        w.writerow("map n u found Pbits Dbits E_lower prev_den numer complete_quotient phase_recip_over_u".split())
        for s,n,u,pb,db,e in rows('cost.csv'):
            n,u,e=map(int,(n,u,e));hits=seen.pop((s,n,u))
            extra=['']*4
            if n==2*u and s not in ('hi','lo'):
                j=int(s[1]=='m')
                if u in conv[j]:
                    v,r,x,y=conv[j][u]
                    aa=abs(u*(lo+F(j,2))-r);bb=abs(u*(hi+F(j,2))-r)
                    assert min(aa,bb)>0 and max(aa,bb)<F(1,2)
                    assert sorted([1/(u*aa),1/(u*bb)])==[x+F(v,u),y+F(v,u)]
                    extra=[v,r,digits(x,y),digits(x+F(v,u),y+F(v,u))]
            w.writerow([s,n,u,hits,pb,db,f"{e//10**12}.{e%10**12:012d}",*extra])
    assert not seen
    print(len(data),"cycles, checks passed")
if __name__=='__main__':audit()
