#!/usr/bin/env python3
"""Independent integer-vector and Farey-language audit of KITE13-F2."""
from math import gcd

N = 41
MU = 6948727664
W = (1, 2, 1)
Z = (1, 0, 0)

def get_factors(a, b):
    assert gcd(a, b) == 1
    assert 7 * b < 12 * a and 41 * a < 24 * b, (a, b)
    breaks = sorted({(-a * t) % b for t in range(N + 1)})
    assert len(breaks) == N + 1, (a, b, breaks)
    words = []
    for i, r in enumerate(breaks):
        h = breaks[i + 1] if i + 1 < len(breaks) else b
        # x=(r+h)/(2*b), p=a/b; evaluate floors using common 2*b.
        f = tuple((r + h + 2 * a * (j + 1)) // (2 * b) -
                  (r + h + 2 * a * j) // (2 * b) for j in range(N))
        assert set(f).issubset({0, 1})
        words.append(f)
    assert len(set(words)) == N + 1, (a, b, "duplicate factor")
    return set(words)

def apply_word(f, v):
    x, y, z = v
    for c in f:
        if c == 1:
            x, y, z = x, x + y, y + z
        else:
            x, y, z = x + y, y + z, z
    return (x, y, z)

assert 24 * 12 - 7 * 41 == 1
slopes = [(179, 306), (31, 53), (55, 94)]
groups = [get_factors(a, b) for a, b in slopes]
for g in groups[1:]:
    assert g == groups[0], ("factor sets differ", len(groups[0] ^ g))
F = sorted(groups[0])
min_weight = None
min_head = None
bad = []
for f in F:
    outw = apply_word(f, W)
    out0 = apply_word(f, Z)
    for i in range(3):
        if outw[i] < MU * W[i]:
            bad.append(("weighted", "".join(map(str, f)), i, outw[i], MU * W[i]))
        if out0[i] < W[i]:
            bad.append(("root", "".join(map(str, f)), i, out0[i], W[i]))
        witness = (outw[i], W[i], "".join(map(str, f)), i)
        if min_weight is None or witness[0] * min_weight[1] < min_weight[0] * witness[1]:
            min_weight = witness
        witness0 = (out0[i], W[i], "".join(map(str, f)), i)
        if min_head is None or witness0[0] * min_head[1] < min_head[0] * witness0[1]:
            min_head = witness0
if bad:
    print({"pass": False, "first_error": bad[0], "errors": len(bad)})
    raise SystemExit(1)

gap = MU * MU - 3**41
assert gap == 11811819771268110493, gap
assert min_weight[0] == MU * min_weight[1], min_weight
print({"pass": True,
       "slopes": slopes, "factors_per_slope": [len(x) for x in groups],
       "factor_sets_equal": True,
       "minimum_weighted_ratio": (min_weight[0], min_weight[1]),
       "weighted_minimizer": (min_weight[2], min_weight[3]),
       "minimum_root_ratio": (min_head[0], min_head[1]),
       "root_minimizer": (min_head[2], min_head[3]),
       "mu_square_minus_3pow41": gap, "inequalities": len(F) * 3 * 2})
