#!/usr/bin/env python3
from fractions import Fraction
from decimal import Decimal
from math import gcd

u = 137_528_045_312
z = 80_448_749_305
S2 = 4_297_751_417
delta = Fraction(Decimal("8.9865487086219626068977559543e-13"))
mplus = Fraction(Decimal("3.67977806587550e22"))
M60 = 2 * pow(3, 60)

assert gcd(u, z) == 1

BR = (Fraction(M60) - Fraction(1, 2)) / (delta * mplus * pow(2, 61))
xsharp = (1 + delta) * (mplus - Fraction(S2) / (12 * delta))
BZ = (Fraction(M60) - Fraction(1, 2)) / (delta * xsharp * pow(2, 61))

rtest = pow(BR, 7) > 2
ztest = pow(BZ, 6) > 2
print("predicate_R_h7", rtest)
print("predicate_Z_h6", ztest)
print("BR7_minus_2_sign", 1 if pow(BR,7)>2 else (-1 if pow(BR,7)<2 else 0))
print("BZ6_minus_2_sign", 1 if pow(BZ,6)>2 else (-1 if pow(BZ,6)<2 else 0))
print("xsharp_lt_mplus", xsharp < mplus)
print("BR_num_bits", BR.numerator.bit_length(), "BR_den_bits", BR.denominator.bit_length())
print("BZ_num_bits", BZ.numerator.bit_length(), "BZ_den_bits", BZ.denominator.bit_length())

def min_hits(h, W):
    A = u // h
    diff = {}
    def evt(pos, val):
        assert 0 <= pos < u
        diff[pos] = diff.get(pos, 0) + val

    # For a starting residue r, j is favorable iff
    # (r + j*z) mod u in [0,A], equivalently
    # r in [-j*z, A-j*z] mod u.
    for j in range(W):
        start = (-j * z) % u
        end = (A - j * z) % u
        if start <= end:
            evt(start, +1)
            if end + 1 < u:
                evt(end + 1, -1)
        else:
            evt(0, +1)
            if end + 1 < u:
                evt(end + 1, -1)
            evt(start, +1)

    count = 0
    mn = W + 1
    mx = -1
    min_residue = None
    for pos in sorted(set(diff) | {0}):
        count += diff.get(pos, 0)
        if count < mn:
            mn = count
            min_residue = pos
        mx = max(mx, count)
    assert count >= 0
    return A, mn, mx, min_residue

for h in (7, 6):
    for W in (11, 12):
        A, mn, mx, witness = min_hits(h, W)
        print(f"h={h} W={W} A={A} min_hits={mn} max_hits={mx} min_witness_residue={witness}")

assert rtest
assert ztest
