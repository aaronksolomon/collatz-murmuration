#!/usr/bin/env python3
"""BIRCH03/22: one-excess complete reset-word/source/future joint CRT.

This bounded exact-integer subtype check is NOT a search for periodic cycles
and does not assert any S129 root/head or ARR population membership.
"""
from collections import Counter

ELL_MIN, ELL_MAX = 34, 51
SOURCE_UPPER = (1 << 85) + (1 << 45)
FLOOR = 1 << 71
R_MAX = 47
FUTURE_STEPS = 128
CASE_MAX = 25_000

def odd_step(v):
    assert v > 0 and (v & 1)
    numerator = 3*v + 1
    e = (numerator & -numerator).bit_length()-1
    nxt = numerator >> e
    assert numerator == (1 << e)*nxt and (nxt & 1)
    return nxt, e

def test_actual_source(x, ell, r, j, postzero):
    if not (FLOOR <= x < SOURCE_UPPER and x & 1 and x % 3):
        return "source_bound_or_3", -1, None
    z = x
    for i in range(r + ell):
        if z < FLOOR:
            return "prefix_floor", i, None
        nxt, e = odd_step(z)
        expected = 1 if i < r else (3 if i == r+j else 2)
        if e != expected:
            return "wrong_letter", i, (z, e, expected)
        z = nxt
        if i == r-1 and z != postzero:
            return "postzero_mismatch", i, (z, postzero)
    if z < FLOOR or z % 4 != 3 or z % 3 == 0:
        return "terminal_reset_floor", r+ell, z
    term = z
    nxt, e = odd_step(z)
    if e != 1 or nxt < FLOOR:
        return "following_reset", r+ell, (term, e, nxt)
    z = nxt
    for i in range(1, FUTURE_STEPS+1):
        if z < FLOOR:
            return "future_floor", r+ell+i, (z, term)
        z, e = odd_step(z)
    return "future_nonfiring", r+ell+FUTURE_STEPS+1, (z, term)

def main():
    total = 0
    grand = Counter()
    for ell in range(ELL_MIN, ELL_MAX+1):
        c = Counter()
        examples = {}
        for r in range(max(1, (2*ell-24 + 2)//3), R_MAX+1):
            for j in range(ell):
                total += 1
                if total > CASE_MAX:
                    raise RuntimeError(("case cap", total))
                c["cases"] += 1
                e = 2*ell+1
                h = 4 * pow(3, ell-1-j) * (1 << (2*j))
                mod2 = 1 << (e+2)
                mod3 = pow(3, r)
                bound = (mod3*SOURCE_UPPER // (1 << r)) - 2
                period = mod2*mod3
                assert period > bound, ("period_bound_failed", ell, r, j, period, bound)
                residue2 = (h+(1 << (e+1))) * pow(pow(3,ell), -1, mod2) % mod2
                residue3 = (-2) % mod3
                k = ((residue3-residue2)*pow(mod2, -1, mod3))%mod3
                v = residue2 + mod2*k
                assert 0 <= v < period
                if not (0 < v <= bound):
                    continue
                c["crt_positive"] += 1
                examples.setdefault("crt", (r,j,v,bound))
                assert (v+2)%mod3==0
                source = ((1 << r)*(v+2))//mod3 - 1
                status, index, detail = test_actual_source(source, ell, r, j, v+1)
                c[status] += 1
                if status not in examples:
                    examples[status] = (r,j,source,index,detail)
        grand.update(c)
        print("ELL",ell,"COUNTS",dict(c),"EXAMPLES",repr(examples))
    print("TOTAL_CASES",total,"TOTAL_COUNTS",dict(grand))

if __name__ == "__main__":
    main()
