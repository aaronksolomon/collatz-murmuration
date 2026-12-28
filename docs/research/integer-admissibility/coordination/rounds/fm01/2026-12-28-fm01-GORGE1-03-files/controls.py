from design import norm,odd,moments
from summarize import show,F,median
from csv import writer,DictReader
from math import isqrt,gcd,comb
from sys import argv
from collections import defaultdict

def ordinary(m,v):
    a=[(1,0,0)]+[(0,0,0)]*v
    for i in range(m):
        b=2**i
        for j in range(min(i+1,v),0,-1):
            k,x,t=a[j-1]
            l,y,s=a[j]
            a[j]=(k+l,y+3*x+b*k,s+9*t+6*b*x+b*b*k)
    k,x,t=a[v]
    assert k==comb(m,v)
    return k,x,0,t

def floor_scaled(u,n,d):
    q=isqrt(u*u*n//d)
    return q if u>=0 else -q-int(q*q*d!=u*u*n)

def rays(n,d):
    yield (0,0,0,0,'exact')
    seen=set()
    for u in [-13,-7,-4,-2,-1,0,2,5,11]:
        f=d*norm((u,2))
        x,y=(floor_scaled(t,n,f) for t in (u,2))
        _,_,a,b=min((norm((a-x,b-y)),abs(d*norm((a,b))-n),a,b)
                  for a in range(x-6,x+7) for b in range(y-6,y+7)
                  if a%2 and b%2==0 and gcd(a,b)==1)
        h=norm((a,b))
        t=-a*pow(b,-1,h)%h
        assert b>0 and (a,b) not in seen and (t*t-t+2)%h==0 and (a+b*t)%h==0
        seen.add((a,b))
        yield (a,b,h,t,'u'+str(u))

def scalars(n,d,m,v):
    g=2**m+3**v
    for j in (0,-1,1,-2,2):
        h=g+2*j
        yield (h,0,h,0,'g'+str(j))
    center=odd(n,d)
    for j in (0,-1,1,-2,2):
        h=center+2*j
        yield (h,0,h,0,'d'+str(j))

def grid(base):
    if base=='ring':
        rows=((m,m//2,s) for m in range(14,31,2) for s in (1,-1))
    else:
        assert base=='integer'
        rows=(((3**(2*v)).bit_length()//2,v,0) for v in range(14,20))
    with open(base+'_grid.csv','w') as f:
        w=writer(f,lineterminator='\n')
        w.writerow('m v sign K Xa Xb T D Q a b index t tag'.split())
        for m,v,s in rows:
            k,x,y,t=moments(m,v,s) if s else ordinary(m,v)
            if not s:assert 2**(2*m-1)<3**(2*v)<2**(2*m+1)
            n=2*(k*t-norm((x,y)))
            q=k*(k-1)
            moduli=rays(n,5*q) if s else scalars(n,5*q,m,v)
            for mod in moduli:w.writerow([m,v,s,k,x,y,t,n,q,*mod])

def report(base):
    groups=defaultdict(list)
    with open(base+'_grid.csv') as f,open(base+'_pairs.csv') as g:
        a,b=list(DictReader(f)),list(DictReader(g))
        assert len(a)==len(b)
        for u,w in zip(a,b):
            for key in ['m','v','sign','K','index','tag']:assert u[key]==w[key]
            col=tuple(int(u[key]) for key in ['m','v','sign'])
            k,h=int(u['K']),int(u['index'])
            if not h:
                assert int(w['minus'])==0
                print('exact sum',col,w['plus'])
                continue
            mean=F(int(u['D']),int(u['Q'])*(h if col[2] else h*h))
            x,y=(F(int(w[key])*h,k*k) for key in ['minus','plus'])
            groups[col].append((u['tag'],mean,x,y))
    with open(base+'_summary.csv','w') as f:
        o=writer(f,lineterminator='\n')
        if base=='ring':o.writerow('m v sign mean_min mean_max D_med S_med D_below_S'.split())
        else:o.writerow('m v sign mean_g D_g S_g D_g_med S_g_med mean_d D_d S_d D_d_med S_d_med'.split())
        for col,z in groups.items():
            def med(t,i):return median(r[i] for r in t)
            if base=='ring':
                assert len(z)==9
                ans=[*col,*map(show,[min(r[1] for r in z),max(r[1] for r in z),med(z,2),med(z,3)]),sum(r[2]<r[3] for r in z)]
            else:
                assert len(z)==10 and z[0][0]=='g0' and z[5][0]=='d0'
                ans=list(col)
                for t in (z[:5],z[5:]):
                    ans.extend(map(show,[*t[0][1:],med(t,2),med(t,3)]))
            o.writerow(ans)
            print(*ans)

if __name__=='__main__':
    (grid if len(argv)==2 else report)(argv[1])
