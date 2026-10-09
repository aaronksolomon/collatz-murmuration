#!/usr/bin/env python3
"""IBEX13/03 H3b exact transfer falsifier; finite grammar calibration only."""
from fractions import Fraction
from math import log2

T0 = [[int(j <= i) for j in range(4)] for i in range(4)]
T1 = [[int(j <= min(3, i + 1)) for j in range(4)] for i in range(4)]


def matmul(A, B):
    return [[sum(A[i][h] * B[h][j] for h in range(4))
             for j in range(4)] for i in range(4)]


def matvec(A, v):
    return [sum((A[i][j] * v[j] for j in range(4)), Fraction())
            for i in range(4)]


def path_count(c):
    r = [1, 1, 1, 1]
    for bit in c:
        T = T1 if bit else T0
        r = [sum(r[i] * T[i][j] for i in range(4)) for j in range(4)]
    return sum(r)


def transfer_test():
    v = [Fraction(1, 24), Fraction(1, 4), Fraction(1), Fraction(1)]
    P = [[int(i == j) for j in range(4)] for i in range(4)]
    for g in range(201):
        if g >= 4:
            lhs = matvec(matmul(T1, P), v)
            K = Fraction((g + 3) ** 3, 25)
            if not all(lhs[i] <= K * v[i] for i in range(4)):
                raise AssertionError(("H3b positive vector", g, lhs, K))
        P = matmul(P, T0)
    assert 343**2 < 25**2 * 3**5
    print("H3b exact transfer inequalities: 197/197 pass (g=4..200)")
    print("Exact exponent constant: 343^2 < 25^2 * 3^5, pass")


def row_test(u):
    k = int((log2(3) - 1) * u / 3) + 1
    if not (0 < k < u and 5*k <= u and 3*k < u):
        return
    if Fraction(k, u) > Fraction(1, 5):
        return
    n, D = u + 3*k, 2 ** (u + 3*k) - 3**u
    if D <= 0:
        return
    rho = sum(2 ** (t*n//u) * 3 ** (u-1-t) for t in range(u))
    s = 0
    power = 1
    while power * D < 2**12 * rho:
        s += 1
        power *= 3
    if s >= u:
        print("ROW",u,k,"s>=u, finite R4 test nonactivated")
        return
    q = [t*k//u for t in range(u+1)]
    c = [q[t+1]-q[t] for t in range(u)]
    words = {tuple(c[(i+j)%u] for j in range(s)) for i in range(u)}
    localmax = 0
    for word in words:
        count = path_count(word)
        localmax = max(localmax,count)
        t = sum(word)-1
        if t >= 1:
            Kavg = Fraction((s+2*t)**3,25*t**3)
            bound = 32*(s+4)**6*Kavg**t
        else:
            bound = 32*(s+4)**6
        if count > bound:
            raise AssertionError(("H3b endpoint-free factor",u,k,s,word,count,bound))
    print("ROW",u,k,"n",n,"s",s,"mechanical_factors",len(words),
          "max_local_paths",localmax,"absorbed_mod7",D%7==0)


def main():
    transfer_test()
    rows=[25,30,36,41,42,48,54,60,66,72,78,84,90,96,102]
    for u in rows:
        row_test(u)
    print("Completed declared 15-row candidate list")


if __name__ == "__main__":
    main()
