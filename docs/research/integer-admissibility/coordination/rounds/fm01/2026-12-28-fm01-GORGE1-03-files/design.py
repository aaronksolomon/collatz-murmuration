"""Exact half-word moment recursion and odd scalar grids."""
from math import comb, isqrt
from csv import writer
from sys import argv
from fractions import Fraction as F

def norm(z):
    a,b=z
    return a*a+a*b+2*b*b
def mul(x,y):
    a,b=x;c,d=y
    return a*c-2*b*d,a*d+b*c+b*d
def moments(m,v,sign):
    A=[(1,0,0,0)]+[(0,0,0,0)]*v
    t=(1,0)
    for j in range(m):
        for i in range(min(j+1,v),0,-1):
            k,x,y,n=A[i-1]
            l,u,w,p=A[i]
            a,b=mul((-sign,-sign),(x,y))
            r,s=t
            A[i]=(k+l,u+a+k*r,w+b+k*s,p+4*n+k*norm(t)+2*a*r+a*s+b*r+4*b*s)
        t=mul(t,(0,1))
    k,x,y,n=A[v]
    assert k==comb(m,v)
    return k,x,y,n

def odd(num,den):
    # Round the square root, ties at even integers go down.
    r=isqrt(num//den)
    return max(1,r if r%2 else r-1 if r*r*den==num else r+1)

def plan(m,v,sign):
    k,x,y,n=moments(m,v,sign)
    D=2*(k*n-norm((x,y)))
    S=2*((k-2)*n+norm((x,y)))
    Q=k*(k-1)
    assert S+D==4*(k-1)*n
    targets={}
    def add(h,tag):
        targets.setdefault(h,[]).append(tag)
    for p in range(-8,3):add(odd(2**(m+p),1),'b'+str(p))
    hd=odd(D,5*Q)
    for j in range(-4,5):add(hd+2*j,'d'+str(j))
    add(odd(S,5*Q),'s0')
    assert min(targets)>1 and 16377 not in targets
    for h,tags in sorted(targets.items()):
        yield [m,v,sign,k,h,x,y,n,D,S,Q,'/'.join(tags)]

if __name__=='__main__':
    lo,hi=map(int,argv[1:3])
    with open(argv[3]+'_grid.csv','w') as f:
        o=writer(f,lineterminator='\n')
        o.writerow("m v sign K h Xa Xb T D S Q tags".split())
        for m in range(lo,hi+1):
            for v in sorted({m//2,(m+1)//2}):
                for sign in (1,-1):
                    rows=list(plan(m,v,sign))
                    o.writerows(rows)
                    c=next(r for r in rows if 'd0' in r[-1])
                    print(m,v,sign,'d0',c[4],'N(h)/2^m x 1000',round(F(c[4]**2,2**m)*1000),'mean x 1000',round(F(c[8],c[10]*c[4]**2)*1000))
