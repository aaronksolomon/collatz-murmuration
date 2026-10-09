"""Bounded H4 ratio and corrected Dyck-prefix checks (stdlib-only).
Supporting finite calibration; not an asymptotic proof.
"""
from fractions import Fraction as F


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(a))) for j in range(len(a))] for i in range(len(a))]


def checks():
    h = 4
    z = [[int(j <= i) for j in range(5)] for i in range(5)]
    o = [[int(j <= min(i+1, 4)) for j in range(5)] for i in range(5)]
    w = [F(1,144), F(1,20), F(1,4), F(1), F(1)]
    p = [[int(i == j) for j in range(5)] for i in range(5)]
    for g in range(101):
        if 4 <= g:
            a = mul(o, p)
            y = [sum(a[i][j]*w[j] for j in range(5)) for i in range(5)]
            assert all(y[i] <= F((g+4)**4, 300)*w[i] for i in range(5))
        p = mul(p, z)
    for start in (0,1,2):
        dp = {start: 1}
        for m in range(1,8):
            q = {}
            for a, count in dp.items():
                for nxt in range(a+2):
                    q[nxt] = q.get(nxt,0)+count
            dp = q
            assert sum(dp.values()) < 2*4**(m+start)
    print("H4 g=4..100; corrected prefix path m<=7: PASS")


if __name__ == "__main__":
    checks()
