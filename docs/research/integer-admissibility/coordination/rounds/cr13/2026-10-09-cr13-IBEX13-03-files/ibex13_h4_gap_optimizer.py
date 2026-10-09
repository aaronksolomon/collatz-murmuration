#!/usr/bin/env python3
"""IBEX13 bounded exact common 4/5-gap positive-vector certificate search."""
from __future__ import annotations
from fractions import Fraction as F
from math import log, log2

N=5
T0=[[int(j<=i) for j in range(N)] for i in range(N)]
T1=[[int(j<=min(N-1,i+1)) for j in range(N)] for i in range(N)]


def mm(A,B):
    return [[sum(A[i][k]*B[k][j] for k in range(N))
             for j in range(N)] for i in range(N)]


def mv(A,v):
    return [sum(A[i][j]*v[j] for j in range(N)) for i in range(N)]


def power(g):
    P=[[int(i==j) for j in range(N)] for i in range(N)]
    for _ in range(g):
        P=mm(P,T0)
    return mm(T1,P)


B4,B5=power(4),power(5)


def candidate(alpha,denom):
    A=[[alpha*B4[i][j]+(1-alpha)*B5[i][j] for j in range(N)]
       for i in range(N)]
    w=[1.0]*N
    for iteration in range(200):
        w=mv(A,w)
        w=[x/w[-1] for x in w]
    v=[F(max(1,round(w[i]*denom)),denom) for i in range(N-2)]+[F(1),F(1)]
    if min(v)<=0:
        raise AssertionError(("nonpositive vector",alpha,denom))
    def rate(B):
        z=mv(B,v)
        R=max(z[i]/v[i] for i in range(N))
        if not all(z[i]<=R*v[i] for i in range(N)):
            raise AssertionError("failed exact positive vector test")
        return R,[z[i]/v[i] for i in range(N)]
    l4,r4=rate(B4)
    l5,r5=rate(B5)
    beta=(log2(3)-1)/3
    slope=log(float(l4))-5*log(float(l5/l4))
    psi=beta*log(float(l4))+(1-5*beta)*log(float(l5/l4))
    return psi,(alpha,denom,v,l4,l5,slope,r4,r5)


def main():
    scores=[]
    for alpha in [0.,.1,.15,.25,.5,1.]:
        for denom in [50,100,250,500,1000,5000]:
            scores.append(candidate(alpha,denom))
    scores.sort(key=lambda x:x[0])
    print("Total rational certificates tested",len(scores))
    for psi,(alpha,denom,v,l4,l5,slope,r4,r5) in scores[:8]:
        print("CANDIDATE","alpha",alpha,"denom",denom,
              "w",[str(x) for x in v],
              "L4",str(l4),"L5",str(l5),
              "slope",f"{slope:.9f}",
              "psi",f"{psi:.9f}",
              "kappa",f"{log(3)/psi-1:.9f}")
        print("component L4",list(map(str,r4)),
              "component L5",list(map(str,r5)))
    if scores[0][1][5]<=0:
        raise AssertionError("monotonic m selector not justified")
    print("Best candidate exact positivity PASS")


if __name__=="__main__":
    main()
