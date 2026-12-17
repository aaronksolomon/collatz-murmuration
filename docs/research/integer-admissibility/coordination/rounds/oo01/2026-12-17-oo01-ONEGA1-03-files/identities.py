"""ONEGA1/03 run I: three identities used in the text."""
import random

from poly import mul

M = 0b111
F = lambda A: A ^ (A >> 1) ^ (A >> 2)
N = lambda A: (A >> 1) ^ (A >> 2)


def nu(A, j):
    for _ in range(j):
        A = N(A)
    return A & 1


ok = True
for U in range(1 << 14):
    ok &= F(U << 1) == (F(U) << 1) ^ (U & 1) ^ (U >> 1 & 1)
    if U & 1 == 0:
        ok &= mul(M, U >> 1) == F(U << 1)
random.seed(3)
for _ in range(300):
    A = random.getrandbits(40)
    for j in range(8):
        s, i = 0, 1
        while j + i <= 45:
            s ^= nu(A, j + i)
            i *= 2
        ok &= nu(A >> 1, j) == s
        ok &= nu(F(A), j) == nu(A, j) ^ nu(A, j + 1)
print("identities ok:", ok)
