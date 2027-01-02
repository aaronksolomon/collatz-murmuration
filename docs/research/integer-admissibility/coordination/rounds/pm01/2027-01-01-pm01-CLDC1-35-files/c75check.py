"""The steward's check of the certificate in GROVE2/02 section 2 against C75.
T(N) counts the changes between adjacent digits among the lowest j binary digits of
3^t N, over ceil(16 j / 25) rows.  No input."""
import math
def T(N, j):
    J = math.ceil(16 * j / 25); m = (1 << j) - 1; x = N & m; tot = 0
    for _ in range(J):
        tot += bin((x ^ (x >> 1)) & (m >> 1)).count("1"); x = (3 * x) & m
    return tot
for j in (33, 34, 48, 63, 64):
    M = 1 << j
    row = {name: T((a * pow(b, -1, M)) % M, j) for name, a, b in
           (("1", 1, 1), ("-1", -1, 1), ("1/7", 1, 7), ("-1/7", -1, 7), ("3/7", 3, 7), ("-3/7", -3, 7), ("1/189", 1, 189))}
    print(j, row)
