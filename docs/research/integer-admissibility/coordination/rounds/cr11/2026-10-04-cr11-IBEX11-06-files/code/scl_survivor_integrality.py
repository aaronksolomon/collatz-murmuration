from math import gcd

u = 890
kb = 329
A = 231
bits = tuple([1]*A + [0]*kb + [1]*kb + [0])
e = tuple(1+b for b in bits)
z = sum(bits)
n = u + z

rho = 0
E = 0
for j in range(u):
    rho += (3 ** (u - 1 - j)) * (2 ** E)
    E += e[j]

D = 2 ** n - 3 ** u
g = gcd(D, rho)
delta = D // g

print("u", u)
print("kb", kb)
print("A", A)
print("z", z)
print("n", n)
print("D_bits", D.bit_length())
print("rho_bits", rho.bit_length())
print("gcd_D_rho", g)
print("reduced_denominator_bits", delta.bit_length())
print("integer_admissible", rho % D == 0)
