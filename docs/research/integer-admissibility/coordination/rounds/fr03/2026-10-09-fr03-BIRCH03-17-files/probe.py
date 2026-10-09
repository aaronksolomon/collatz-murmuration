#!/usr/bin/env python3
"""BIRCH03/17: exact bounded Q=0 reset ancestry/positive-word/next-reset screen.

Not a search for cycles. For every cone-allowed ell in [40,51] and r<=47,
uses the complete all-2 positive word, the exact incoming 1^r run,
outgoing reset parity, and the uniform same-root source size bound.
No floating point, random sampling, external data or network.
"""
import sys

ELL_MIN, ELL_MAX = 40, 51
R_MAX = 47
STATE_FLOOR = 1 << 71
SOURCE_UPPER = (1 << 85) + (1 << 45)  # strict upper: Lambda*2^85
MAX_LIFTS = 10_000

def odd_step(x):
    if x <= 0 or x % 2 != 1:
        raise AssertionError(("not positive odd", x))
    a = 3 * x + 1
    v = (a & -a).bit_length() - 1
    return a >> v, v

def check_actual(x, ell, r, m):
    assert x % 2 and STATE_FLOOR <= x < SOURCE_UPPER
    t = x
    for i in range(r + ell):
        if t < STATE_FLOOR or t % 2 != 1:
            return False, "state_floor_or_parity", i
        t, e = odd_step(t)
        if e != (1 if i < r else 2):
            return False, "wrong_exponent", i
    if t != 1 + pow(3, ell) * m:
        return False, "endpoint_mismatch", r + ell
    if t < STATE_FLOOR or t % 4 != 3 or t % 3 == 0:
        return False, "endpoint_reset_or_floor", r + ell
    tnext, e = odd_step(t)
    if e != 1 or tnext < STATE_FLOOR:
        return False, "outgoing_reset_edge", r + ell
    return True, "verified", r + ell + 1

def main():
    total_lifts = 0
    for ell in range(ELL_MIN, ELL_MAX + 1):
        allowed, lifts, parity, size_ok, physical, successes = 0, 0, 0, 0, 0, []
        rejections = []
        for r in range(max(1, (2 * ell - 29 + 2) // 3), R_MAX + 1):
            allowed += 1
            mod = pow(3, r)
            inv = pow(pow(4, ell, mod), -1, mod)
            res = (-2 * inv) % mod
            start = res if res > 0 else mod
            upper = (mod * SOURCE_UPPER - 2 * (1 << r)) // ((1 << r) * (1 << (2 * ell)))
            num = 0 if upper < start else (upper - start) // mod + 1
            if num > MAX_LIFTS:
                raise RuntimeError(("exceeded preregistered lift bound", ell, r, num))
            lifts += num
            total_lifts += num
            these = []
            for n in range(num):
                m = start + n * mod
                assert 1 <= m <= upper and (pow(4, ell, mod) * m + 2) % mod == 0
                if m % 4 != 2:
                    continue
                parity += 1
                xv = ((1 << r) * ((1 << (2 * ell)) * m + 2)) // mod - 1
                if xv < STATE_FLOOR or xv >= SOURCE_UPPER or xv % 2 != 1 or xv % 3 == 0:
                    these.append(("size_or_3", m, xv))
                    continue
                size_ok += 1
                good, reason, failed = check_actual(xv, ell, r, m)
                if good:
                    physical += 1
                    successes.append((r, m, xv, 1 + pow(3, ell)*m))
                else:
                    these.append((reason, m, failed))
            rejections.append((r, upper, res, num, these))
        print(f"ELL={ell} R={allowed} LIFTS={lifts} RESET_PARITY={parity} SOURCE_OK={size_ok} ACTUAL_SEGMENTS={physical}")
        if successes:
            print(" SURVIVORS", successes[:12], "total", len(successes))
        else:
            print(" NO_VERIFIED_SEGMENT")
        # Produce an auditable exact arithmetic certificate for each r.
        for r, upper, residue, num, rej in rejections:
            print(f"  r={r} mmax={upper} residue_mod_3^r={residue} lifts={num} reject={rej[:3]}")
    print("TOTAL_RESIDUE_LIFTS", total_lifts)

if __name__ == "__main__":
    main()
