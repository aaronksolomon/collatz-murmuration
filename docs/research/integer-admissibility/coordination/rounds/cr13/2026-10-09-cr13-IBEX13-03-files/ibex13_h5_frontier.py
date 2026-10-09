#!/usr/bin/env python3
"""IBEX13 4/5-gap fixed-height Perron necessary-rate diagnostic."""
from math import log, log2

def mm(A,B):
    n=len(A)
    return [[sum(A[i][k]*B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]

def power(A,k):
    n=len(A)
    P=[[int(i==j) for j in range(n)] for i in range(n)]
    for _ in range(k):
        P=mm(P,A)
    return P

def pf_bounds(A):
    n=len(A)
    v=[1.0]*n
    for _ in range(300):
        y=[sum(A[i][j]*v[j] for j in range(n)) for i in range(n)]
        v=[x/max(y) for x in y]
    ratios=[sum(A[i][j]*v[j] for j in range(n))/v[i] for i in range(n)]
    return min(ratios),max(ratios)

def main():
    beta=(log2(3)-1)/3
    J=(1+beta)*log(1+beta)-beta*log(beta)
    print("beta3",beta,"J_unrestricted",J,"critical",log(3)/2)
    for height in [4,5,6]:
        n=height+1
        T0=[[int(j<=i) for j in range(n)] for i in range(n)]
        T1=[[int(j<=min(height,i+1)) for j in range(n)] for i in range(n)]
        B4=mm(T1,power(T0,4));B5=mm(T1,power(T0,5))
        lo4,hi4=pf_bounds(B4);lo5,hi5=pf_bounds(B5)
        low=(6*beta-1)*log(lo4)+(1-5*beta)*log(lo5)
        high=(6*beta-1)*log(hi4)+(1-5*beta)*log(hi5)
        print("height",height,"PF4_bounds",lo4,hi4,"PF5_bounds",lo5,hi5,
              "method_lower_rate",low,"method_upper_rate",high,
              "kappa_upper",log(3)/low-1)
        if low>J:
            print("CERTIFIED-NUMERIC candidate: independent per-gap PF bounds exceed all-gap entropy")
        elif low>log(3)/2:
            print("CERTIFIED-NUMERIC candidate: per-gap PF upper-bound zero-exclusion method cannot fire")
        else:
            print("Potential refinement remains under lower-rate comparison")
    print("Numerical PF approximations only; exact rational spectral bracket required for theorem.")

if __name__=="__main__":
    main()
