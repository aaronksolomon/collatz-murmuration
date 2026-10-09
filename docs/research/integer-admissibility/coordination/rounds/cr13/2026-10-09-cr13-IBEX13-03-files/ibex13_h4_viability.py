#!/usr/bin/env python3
"""IBEX13 bounded height-four local spectral diagnostic; not a theorem."""
from math import log, log2

H = 4
T0 = [[int(j <= i) for j in range(H+1)] for i in range(H+1)]
T1 = [[int(j <= min(H, i+1)) for j in range(H+1)] for i in range(H+1)]


def multiply(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(H+1))
             for j in range(H+1)] for i in range(H+1)]


def power(a,g):
    v=[[int(i==j) for j in range(H+1)] for i in range(H+1)]
    for _ in range(g):
        v=multiply(v,a)
    return v


def spectral_radius(a):
    v=[1.0]*(H+1)
    lam=1.0
    for iteration in range(1000):
        w=[sum(a[i][j]*v[j] for j in range(H+1)) for i in range(H+1)]
        lam=max(w)
        v=[x/lam for x in w]
    w=[sum(a[i][j]*v[j] for j in range(H+1)) for i in range(H+1)]
    ratios=[w[i]/v[i] for i in range(H+1)]
    return min(ratios),max(ratios)


def main():
    beta=(log2(3)-1)/3
    print("beta=",beta,"criterion ln3/(2 beta)=",log(3)/(2*beta))
    for g in range(4,9):
        A=multiply(T1,power(T0,g))
        lo,hi=spectral_radius(A)
        print("gap",g,"PFlo",f"{lo:.11f}","PFhi",f"{hi:.11f}",
              "predicted_exponent",f"{beta*log(hi)*2/log(3):.8f}")
    print("All outputs are finite local growth diagnostics, not all-word bounds.")


if __name__=="__main__":
    main()
