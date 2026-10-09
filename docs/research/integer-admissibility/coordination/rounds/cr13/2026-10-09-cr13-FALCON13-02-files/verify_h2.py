"""Exact finite FALCON13 height-two connector certificate.

Mathematical status: same-word local-integer/word-language *relaxation*, not
a positive integer Collatz cycle. No external dependencies. Python 3.12+.
The word was found by a bounded random legal-height walk plus single-site
legal swaps (fixed seed 20261313); this verifier independently checks it.
"""
from __future__ import annotations

from hashlib import sha256
from math import gcd

U, N = 306, 485
K = N - U
BITS_HEX = (
    "55eada939ba979cd7caa9cad77ad1d2b9eaabf44dbae8d7353cb66ce7e2f1cdb1b4d765ae57f"
)
b = [int(c) for c in f"{int(BITS_HEX, 16):0{U}b}"]
assert len(b) == U and sum(b) == K and gcd(U, K) == 1
assert sha256("".join(map(str, b)).encode()).hexdigest() == (
    "be7b7015adebf89eacef9a0e3f4c3579bb6d1c152b9f2bba75ae2985be43f627"
)

q = [t * K // U for t in range(U + 1)]
c = [q[t + 1] - q[t] for t in range(U)]
H = [0]
e = []
E = [0]
for t in range(U):
    hnext = q[t + 1] - sum(b[:t + 1])
    H.append(hnext)
    e.append(1 + b[t])
    E.append(E[-1] + e[-1])
    assert b[t] == c[t] + H[t] - H[t + 1]
assert H[0] == H[U] == 0 and min(H) == 0 and max(H) == 2
assert E[-1] == N
assert all(E[t] <= t * N // U for t in range(U))
assert gcd(*(v - 1 for v in e)) == 1
assert sum(H[t] != H[t + 1] for t in range(U)) == 138

D = 2**N - 3**U
assert D > 0
m = [t * N // U for t in range(U)]
mech = sum(2**m[t] * 3**(U - 1 - t) for t in range(U))
assert 3**12 * D < 8 * mech <= 3**13 * D
assert len({tuple(b[(i + j) % U] for j in range(13)) for i in range(U)}) == U
rho = sum(2**E[t] * 3**(U - 1 - t) for t in range(U))
assert rho % D == int(
    "52724811582941429045029799108489889058715103433440498903976927180541416868820647266932827408612419434792149690664510067662117088544178163451791"
)
assert rho % D != 0  # It is *not* a genuine integral endpoint.

# First three exponents and last four exponent choices share one root.
d = 3
A = sum(2**E[j] * 3**(d - 1 - j) for j in range(d))
mod2 = 2**(E[d] + 1)
r2 = (2**E[d] - A) * pow(3**d, -1, mod2) % mod2
F = B = 0
for j in range(1, d + 2):
    f = e[U - j]
    F += f
    B = 2**f * B + 3**(j - 1)
mod3 = 3**(d + 1)
r3 = B * pow(2**F, -1, mod3) % mod3
J = mod2 * mod3
r = (r2 + mod2 * ((r3 - r2) * pow(mod2, -1, mod3) % mod3)) % J
assert (mod2, r2, mod3, r3, J, r) == (16, 15, 81, 1, 1296, 1135)

x = 19279
assert x % J == r and 4 * D * x >= mech and 2 * D * x <= mech
observed: dict[int, int] = {0: x}
y = x
for t in range(d):
    assert (3 * y + 1) % (2**e[t]) == 0
    y = (3 * y + 1) // (2**e[t])
    assert y > 0 and y % 2
    observed[t + 1] = y

y = x
for j in range(1, d + 2):
    f = e[U - j]
    assert (2**f * y - 1) % 3 == 0
    y = (2**f * y - 1) // 3
    assert y > 0 and y % 2
    observed[-j] = y
retained = {i: y for i, y in observed.items() if i >= -d}
assert len(set(retained.values())) == len(retained)
assert all(y > 1 and y % 3 for y in retained.values())
assert all(y * D < 2**(H[i % U] + 1) * mech for i, y in retained.items())
assert [retained[i] for i in range(-3, 4)] == [
    45697, 34273, 25705, 19279, 28919, 43379, 65069
]

print("Verified: canonical H<=2, full factor injection at s_h=13, C_q=138")
print("Verified: common x=19279, CRT r=1135 mod 1296, 7 distinct local odd integer states")
print("Verified: distinguished full endpoint is NOT attained; rho mod D is nonzero")
