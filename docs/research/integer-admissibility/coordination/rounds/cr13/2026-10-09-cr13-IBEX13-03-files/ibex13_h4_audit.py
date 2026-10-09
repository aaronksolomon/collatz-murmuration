#!/usr/bin/env python3
"""IBEX13 bounded exact H4 polynomial and local factor-grammar audit."""
from __future__ import annotations
from fractions import Fraction as F
from math import log, log2

N = 5
T0 = [[int(j <= i) for j in range(N)] for i in range(N)]
T1 = [[int(j <= min(i + 1, N - 1)) for j in range(N)] for i in range(N)]
w = [F(1,144), F(1,20), F(1,4), F(1), F(1)]


def mm(a,b):
    return [[sum(a[i][k] * b[k][j] for k in range(N))
             for j in range(N)] for i in range(N)]


def mv(a,v):
    return [sum((a[i][j]*v[j] for j in range(N)), F(0))
            for i in range(N)]


def mult_poly(p,q):
    r=[F(0)] * (len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):
            r[i+j]+=a*b
    return r


def prod_poly(*pairs):
    p=[F(1)]
    for const,linear in pairs:
        p=mult_poly(p,[F(const),F(linear)])
    return p


def scale_poly(p,r):
    return [a*r for a in p]


def add_poly(*args):
    n=max(map(len,args))
    return [sum((p[i] if i<len(p) else F(0) for p in args),F(0)) for i in range(n)]


def polynomial_checks():
    # h=g-4>=0; exact ratios computed from T1*T0^g w
    K=scale_poly(prod_poly(*([(8,1)]*4)),F(1,300))
    r0=[F(61,5),F(1)]
    r1=add_poly(scale_poly(prod_poly((5,1),(6,1)),F(5,72)),[F(10),F(1)])
    r2=add_poly(scale_poly(prod_poly((5,1),(6,1),(7,1)),F(1,216)),
                scale_poly(prod_poly((5,1),(6,1)),F(1,10)),
                [F(9),F(1)])
    r3=add_poly(scale_poly(prod_poly((5,1),(6,1),(7,1),(8,1)),F(1,3456)),
                scale_poly(prod_poly((5,1),(6,1),(7,1)),F(1,120)),
                scale_poly(prod_poly((5,1),(6,1)),F(1,8)),
                [F(6),F(1)])
    for i,r in enumerate([r0,r1,r2,r3,r3]):
        d=add_poly(K,scale_poly(r,F(-1)))
        if not all(c>=0 for c in d):
            raise AssertionError(("negative polynomial coefficient",i,d))
        print("H4 polynomial K-minus-r coordinate",i, "coefficients",d)
    P=[[int(i==j) for j in range(N)] for i in range(N)]
    for g in range(201):
        if g>=4:
            lhs=mv(mm(T1,P),w)
            rhs=F((g+4)**4,300)
            for i in range(N):
                if lhs[i]>rhs*w[i]:
                    raise AssertionError(("matrix fails",g,i,lhs[i],rhs*w[i]))
        P=mm(P,T0)
    print("H4 exact T1*T0^g rational inequality g=4..200: 197/197 PASS")
    assert 1024**2 < 75**2 * 3**5
    print("Rate certificate:",1024**2,"<",75**2*3**5)


def count_paths(c):
    row=[1]*N
    for bit in c:
        mat=T1 if bit else T0
        row=[sum(row[i]*mat[i][j] for i in range(N)) for j in range(N)]
    return sum(row)


def row_check(u):
    k=int((log2(3)-1)*u/3)+1
    if F(k,u)>F(1,5) or not (0<3*k<u):
        return
    n,D=u+3*k,2**(u+3*k)-3**u
    if D<=0:
        return
    rho=sum(2**(t*n//u)*3**(u-1-t) for t in range(u))
    s,pow3=0,1
    while pow3*D<2**15*rho:
        pow3*=3;s+=1
    if s>=u:
        print("ROW",u,k,"s>=u: R4 depth not admissible")
        return
    q=[t*k//u for t in range(u+1)]
    c=[q[t+1]-q[t] for t in range(u)]
    ws={tuple(c[(t+j)%u] for j in range(s)) for t in range(u)}
    mx=0
    for z in ws:
        value=count_paths(z)
        mx=max(mx,value)
        ones=sum(z)
        t=ones-1
        if t>0:
            bound=F(90000*(s+5)**8)*(
                F((s+3*t)**4,300*t**4)**t
            )
        else:
            bound=F(90000*(s+5)**8)
        if value>bound:
            raise AssertionError(("local grammar counterexample",u,k,s,z,value,bound))
    print("ROW",u,k,n,"s",s,"mechanical_factors",len(ws),
          "local_height4_paths_max",mx,"absorption7",D%7==0)


def main():
    polynomial_checks()
    for u in [30,41,60,66,90,102]:
        row_check(u)
    r=(log2(3)-1)/3
    psi=r*log((1/r+3)**4/300)
    G=(1+r)*log(1+r)-r*log(r)
    print("a3 baseline vs H4: starsbars kappa",
          log(3)/G-1,"H4 kappa",log(3)/psi-1)
    print("Completed bounded H4 audit")


if __name__=="__main__":
    main()
