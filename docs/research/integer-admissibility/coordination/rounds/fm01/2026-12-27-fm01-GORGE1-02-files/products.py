from csv import reader,writer
from math import gcd,comb
from collections import defaultdict,Counter
from itertools import product
from totals import count

def pair(a):return tuple(map(int,a.split(':')))
def mul(x,y):
    a,b=x;c,d=y
    return a*c-2*b*d,a*d+b*c+b*d
def add(x,y):return x[0]+y[0],x[1]+y[1]
def N(x):
    a,b=x
    return a*a+a*b+2*b*b
def idx(x,y):
    a,b=x;c,d=y
    return gcd(N(x),N(y),a*d-b*c,a*(c+d)+2*b*d)
def det(x,y):return x[0]*y[1]-x[1]*y[0]
def verify(x,y,g):
    if s=='I':
        assert (gcd(x[0],y[0]),0)==g
        return
    assert idx(x,y)==N(g)
    for z in (x,y):
        assert det(g,z)%N(g)==det(z,mul(g,(0,1)))%N(g)==0

def index(x):return abs(x[0]) if s=='I' else N(x)
def rows(f):
    with open(f) as a:
        r=reader(a);next(r)
        yield from r
A={(s,int(n),int(u)):int(h) for s,n,u,*_,h,b in rows("rows.csv")}
raw=defaultdict(dict)
cuts=defaultdict(Counter)
for s,m,v,k,z in rows("cuts.csv"):
    cuts[s,int(m),int(v)][int(k)]=int(z)
for s,m,v,f,g,l,r,p,t,b,w in rows("gcd.csv"):
    m,v=int(m),int(v)
    f,g,l,r=map(pair,(f,g,l,r))
    raw[s,m,v,f,g][l,r]=(int(p),int(t),int(b))
    if w=="-":assert int(p)==0;continue
    B,M=((2,0),(3,0)) if s=='I' else ((0,1),(-1,-1) if s=='T+' else (1,1))
    c=(0,0);d=(1,0);a=(1,0)
    for e in w:
        if e=='1':c=add(mul(M,c),d);a=mul(M,a)
        d=mul(d,B)
    D=mul(f,g)
    assert add(D,a)==d
    verify(f,c,l);verify(g,c,r)
    if s=='I':assert gcd(D[0],c[0])==l[0]*r[0]
    else:assert idx(D,c)==N(l)*N(r)
    assert all(w!=w[i:]+w[:i] for i in range(1,len(w)))
def label(x):return "%s:%s"%x
with open('joint.csv','w') as jf,open('full.csv','w') as ff:
    jout=writer(jf,lineterminator='\n')
    out=writer(ff,lineterminator='\n')
    jout.writerow('map m v L R joint L_count R_count expected_num expected_den'.split())
    out.writerow('map m v NF NG P L R both expected_num expected_den both_primitive_cuts both_repeat_cuts repeat_cuts TV_num TV_den'.split())
    for (s,m,v,f,g),cells in raw.items():
        P=count(2*m,2*v)//(2*m)
        U=cuts[s,m,v]
        assert sum(U.values())==sum(c[0] for c in cells.values())==P
        assert sum(k*z for k,z in U.items())==sum(c[1] for c in cells.values())
        assert sum(c[1]+c[2] for c in cells.values())==comb(m,v)**2
        assert all(2<=k<=2*m and not k%2 for k in U)
        L,R=Counter(),Counter()
        for (l,r),(p,t,b) in cells.items():L[l]+=p;R[r]+=p
        a=sum(z for k,z in L.items() if index(k)==index(f))
        b=sum(z for k,z in R.items() if index(k)==index(g))
        eq=[c for (l,r),c in cells.items() if index(l)==index(f) and index(r)==index(g)]
        h,t1,t2=[sum(c[i] for c in eq) for i in range(3)]
        if m<=15:assert h==A['I+' if s=='I' else s,2*m,2*v]
        tv=0
        for l,r in product(L,R):
            if not L[l]*R[r]:continue
            p=cells.get((l,r),(0,))[0]
            jout.writerow([s,m,v,label(l),label(r),p,L[l],R[r],L[l]*R[r],P])
            tv+=abs(p*P-L[l]*R[r])
        out.writerow([s,m,v,index(f),index(g),P,a,b,h,a*b,P,t1,t2,sum(c[2] for c in cells.values()),tv,2*P**2])
print(len(raw),'rows checked')
