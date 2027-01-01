# BI01 COPPER1/11 run 4: window totals for seeds that are 2-adically rational, N = a/b modulo 2^j, against a formula.
# T(N) = digit changes among the lowest j binary digits of 3^t N, t < D = ceil(0.64 j)  (internal interfaces only).
# Formula: row t is the 2-adic number c/d = 3^t a / b in lowest terms. Below height h = log2(|c|/d) the digits are
# taken as fair (share 1/2); above it they repeat with the period of r/d, r = c mod d, whose share of changes s is
# computed exactly (s = 0 when d = 1).  P = sum over rows of  h'/2 + s (j-1-h'),  h' = h cut to [0, j-1].
# Usage: python3 run4.py
from fractions import Fraction
from math import log2

def share(r, d):
    """changes per digit in the binary period of r/d, d odd > 1, 0 < r < d"""
    digs = []; x = r
    while True:
        x *= 2; digs.append(x // d); x %= d
        if x == r: break
    p = len(digs)
    return Fraction(sum(digs[k] != digs[(k + 1) % p] for k in range(p)), p), p

def run(j, a, b):
    D = (16 * j + 24) // 25
    mod = 1 << j; cm = (1 << (j - 1)) - 1
    x = (a * pow(b, -1, mod)) % mod
    T = 0; P = Fraction(0); shares = []
    q = Fraction(a, b)
    for t in range(D):
        T += bin((x ^ (x >> 1)) & cm).count("1")
        c, d = q.numerator, q.denominator
        h = log2(abs(c) / d)
        hh = min(j - 1, max(0.0, h))
        s = Fraction(0) if d == 1 else share(c % d, d)[0]
        shares.append(s)
        P += Fraction(hh).limit_denominator(1000) / 2 + s * (j - 1 - Fraction(hh).limit_denominator(1000))
        x = (3 * x) % mod; q *= 3
    return D, T, float(P), float(sum(shares) / len(shares))

cases = [(1, 1), (-1, 1), (5, 1), (1, 5), (-1, 5), (1, 7), (-1, 7), (3, 7), (1, 9), (1, 11), (1, 13), (1, 17), (-1, 17),
         (1, 21), (1, 31), (-1, 31), (1, 43), (1, 73), (1, 85), (1, 127), (1, 341), (1, 1023), (1, 8191)]
for j in (64, 128, 256):
    D = (16 * j + 24) // 25; cells = (j - 1) * D
    print(f"j={j} D={D} cells={cells} | half the cells {cells/2:.1f}")
    worst = 0
    for a, b in cases:
        D, T, P, sbar = run(j, a, b)
        worst = max(worst, abs(T - P) / D)
        print(f"  N = {a:>2}/{b:<5} | T = {T:6d} (share {T/cells:.4f}) | formula {P:9.1f} | T - formula {T-P:+8.1f} = {(T-P)/D:+.2f} per row | mean share above the line {sbar:.4f}")
    print(f"  largest |T - formula| per row: {worst:.2f}")
