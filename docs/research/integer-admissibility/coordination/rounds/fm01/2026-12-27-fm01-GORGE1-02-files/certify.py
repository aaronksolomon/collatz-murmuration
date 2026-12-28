from totals import count,fmt
from fractions import Fraction as F
from csv import reader

def rows(name):
    with open(name) as f:
        r=reader(f);next(r)
        yield from r

def mul(x,y):
    a,b=x;c,d=y
    return a*c-2*b*d,a*d+b*c+b*d

def norm(z):a,b=z;return a*a+a*b+2*b*b
known={(s,int(m),int(v)):[int(z) for z in data[:6]] for s,m,v,*data in rows("full.csv")}
for s,m,v,*data in rows("match.csv"):
    m,v=int(m),int(v)
    f,g,total,rep,lr,rr,lp,rp,p,l,r,j,h,delh,pc=map(int,data)
    if m<26:assert known[s,m,v]==[f,g,p,l,r,j]
    assert p*2*m==count(2*m,2*v)
    print(s,m,v,'P,L,R,joint',p,l,r,j,'uniform L,R,joint and product',*[fmt(q) for q in (F(p,f),F(p,g),F(p,f*g),F(l*r,p))])
for s,m,v,h,w in rows("match_hits.csv"):
    assert s!='I'
    m,v=int(m),int(v)
    M=(-1,-1) if s=='T+' else (1,1)
    a=b=(1,0);c=(0,0)
    for e in w:
        if e=='1':
            b=mul(b,M);x,y=mul(c,M);c=x+a[0],y+a[1]
        a=mul(a,(0,1))
    d=a[0]-b[0],a[1]-b[1]
    x,y=mul(c,(sum(d),-d[1]))
    assert x%norm(d)==y%norm(d)==0
    z=x//norm(d),y//norm(d)
    seen=set();start=z
    for e in w:
        assert z not in seen and z[0]%2==int(e)
        seen.add(z)
        if e=='1':
            x,y=mul(z,M);z=x+1,y
        z=z[0]//2+z[1],-z[0]//2
    assert z==start
    eligible=[(w+w)[i:i+2*m] for i in range(2*m) if (w+w)[i:i+m].count("1")==v]
    assert w==min(eligible) and int(h)==len(eligible)
    print(s,m,v,'least',min((norm(z),z) for z in seen),'greatest',max(map(norm,seen)))
