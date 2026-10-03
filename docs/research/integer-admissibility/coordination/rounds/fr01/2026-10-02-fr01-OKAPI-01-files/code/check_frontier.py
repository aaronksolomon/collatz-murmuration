#!/usr/bin/env python3
from math import comb

u = 137_528_045_312
S = u // 34
N = u - S

P = comb(78, 49)
lhs = pow(N, 33) * pow(31, 2356)
rhs = pow(153, 33) * pow(33, 2508)

print(f"u={u}")
print(f"S=floor(u/34)={S}")
print(f"N=u-S={N}")
print(f"support_bound_candidate={S+1}")
print(f"binom(78,49)={P}")
print(f"binom_gt_u={P > u}")
print(f"dx_exact_inequality={lhs > rhs}")
print(f"lhs_bits={lhs.bit_length()}")
print(f"rhs_bits={rhs.bit_length()}")
print(f"difference_bits={(lhs-rhs).bit_length() if lhs > rhs else -(rhs-lhs).bit_length()}")

assert P > u
assert lhs > rhs
