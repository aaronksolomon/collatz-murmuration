from fractions import Fraction
from math import ceil

u, z = 8, 5
a = (0, 1, 0, 1, 1, 0, 1, 1)
g = (0, 0, 0, 1, 1, 1, 1, 1)

# Legality and height.
L = [0]
for aa, gg in zip(a, g):
    L.append(L[-1] + aa - gg)
assert L == [0, 0, 1, 1, 1, 1, 0, 0, 0]
assert min(L) >= 0 and L[-1] == 0
M = max(L)

# Row and mechanical multiplier.
n = u + z
D = 2**n - 3**u
U = [(t*z)//u for t in range(u+1)]
rho_mech = sum(2**(t+U[t]) * 3**(u-1-t) for t in range(u))
m_mech = Fraction(rho_mech, D)
B = ceil((2**(M+1)) * m_mech)
assert D == 1631
assert m_mech == Fraction(14501, 1631)
assert B == 36

# Candidate bridge is not asserted to be a zero.
j = []
s = 0
for gg in g:
    j.append(s)
    s += gg + 1
rho = sum(2**j[t] * 3**(u-1-t) for t in range(u))
assert rho == 10865 and rho > D and rho % D != 0

# CBR-R32 repair capacity for g=1: m(1)=0, K_1=3.
Q = (5, 2, 1)
assert sum(Q) == u
assert min(Q[0], u//1) + min(Q[1], u//2) + min(Q[2], u//3) == u

# P4 exact successor/next-gap refinement.
# Five g=1 sites: four followed by h=1, one followed by h=0.
cap_h1 = ceil(B / (2**3 * 3))
cap_h0 = ceil(B / (2**2 * 3))
Qhat1 = min(Q[0], min(4, cap_h1) + min(1, cap_h0))
Qhat = (Qhat1, 2, 1)
assert (cap_h1, cap_h0) == (2, 3)
assert Qhat == (3, 2, 1)
assert sum(Qhat) == 6 < u

# CBR-R29 strongest-prior check: length-3 factors must be unique.
def cyclic_factors(word, k):
    return {
        tuple(word[(i+j) % len(word)] for j in range(k))
        for i in range(len(word))
    }

assert 3**3 >= 2**M * m_mech
assert len(cyclic_factors(g, 3)) < u

print("P4 strict over CBR-R32 on this carrier, but CBR-R29 already excludes it.")
