#!/usr/bin/env python3
"""ORCA13/07: bounded exact finite-word and absorbed-row falsification."""
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from itertools import combinations
from math import comb, gcd
import sys


def heights(u, k, b):
    result = [0]
    prefix = 0
    for t, x in enumerate(b):
        prefix += x
        h = (t + 1) * k // u - prefix
        if h < 0:
            return None
        result.append(h)
    assert result[-1] == 0
    return result


def check_windows():
    rows = words = windows = 0
    for u in range(6, 19):
        count = 0
        for k in range(1, u // 5 + 1):
            rows += 1
            for ones in combinations(range(u), k):
                b = tuple(int(t in ones) for t in range(u))
                H = heights(u, k, b)
                if H is None:
                    continue
                count += 1
                words += 1
                B = max(H)
                circular = b + b
                for s in range(1, u):
                    factors = [circular[t:t+s] for t in range(u)]
                    N = max(sum(f) for f in factors)
                    assert u*N <= k*s + u*(B+1), (u, k, b, H, s, N)
                    bound = sum(
                        comb(s, j) for j in range(min(s, k*s//u + B+1)+1)
                    )
                    assert len(set(factors)) <= bound, (u, k, b, H, s)
                    windows += 1
        print(f"WINDOW u={u} legal_words={count}", flush=True)
    return rows, words, windows


def convergents(alpha, count):
    p0, p1, q0, q1 = 0, 1, 1, 0
    output = []
    for _ in range(count):
        a = int(alpha.to_integral_value(rounding=ROUND_FLOOR))
        p, q = a*p1+p0, a*q1+q0
        output.append((p, q))
        p0, p1, q0, q1 = p1, p, q1, q
        rem = alpha - a
        if rem == 0:
            break
        alpha = 1/rem
    return output


def check_rows():
    seen = set()
    with localcontext() as ctx:
        ctx.prec = 90
        lam = Decimal(3).ln()/Decimal(2).ln()
        alpha = 2*(lam-1)
        cf = convergents(alpha, 16)
        for first, second in zip(cf, cf[1:]):
            if Decimal(first[0])/first[1] > alpha:
                P, Q = first
                Pp, Qp = second
            else:
                P, Q = second
                Pp, Qp = first
            dp = Decimal(P)-alpha*Q
            dm = alpha*Qp-Decimal(Pp)
            assert dp > 0 and dm > 0 and P*Qp-Pp*Q == 1
            A0 = int((dm/dp).to_integral_value(rounding=ROUND_CEILING))+1
            valid = [
                (A, A*P+Pp, A*Q+Qp) for A in range(A0, A0+6)
                if gcd(A*P+Pp, 6) == 1
            ]
            assert valid
            A, k, m = valid[0]
            u, n = 6*m, 6*m+3*k
            eps = Decimal(n)-u*lam
            assert 18 <= u*eps < 1008, (u, n, eps)
            assert gcd(u, k) == 1 and 0 < 3*k < u
            if u > 1800 or (u, n) in seen:
                continue
            seen.add((u, n))
            D = (1 << n)-pow(3, u)
            assert D > 0 and D % 7 == 0
            c = [((t+1)*k//u)-(t*k//u) for t in range(u)]
            assert heights(u, k, tuple(c)) == [0]*(u+1)
            pos = next(t for t in range(u-1) if c[t] == 1 and c[t+1] == 0)
            b = c.copy()
            b[pos], b[pos+1] = 0, 1
            H = heights(u, k, tuple(b))
            assert H is not None and max(H) == 1
            E = rho = 0
            for t, bit in enumerate(b):
                rho += (1 << E)*pow(3, u-1-t)
                E += 1+3*bit
            assert E == n and rho % D != 0
            mechnum = sum((1 << (t*n//u))*pow(3,u-1-t) for t in range(u))
            certificates = []
            for B in (0, 1, 2):
                s = 0
                while D*pow(3,s) < (1 << (3*B+3))*mechnum:
                    s += 1
                assert 1 <= s < u
                binom = sum(
                    comb(s,j) for j in range(min(s,k*s//u+B+1)+1)
                )
                certificates.append((B,s,binom,binom < u))
            print(
                f"ABSORBER u={u} n={n} k={k} "
                f"u_eps={float(u*eps):.6f} D_mod_7=0 "
                f"nonzero_endpoint_residue=True "
                f"certificates_B_s_bound_fires={certificates}", flush=True
            )
    return len(seen)


if __name__ == "__main__":
    print("Python",sys.version.split()[0],flush=True)
    pairs, words, windows = check_windows()
    rows = check_rows()
    print(
        f"TERMINAL parameter_pairs={pairs} legal_words={words} "
        f"factor_windows={windows} absorbed_rows={rows}",flush=True
    )
