#!/usr/bin/env python3
"""SPRUCE03/12: exact bounded two-sided seam test for original ARR Q=3.

Requires published run.md prerecord. Works only on stated (ell,r,Q=3)
subpopulation; no claim of full actual ARR membership or a Collatz cycle.
"""
import argparse
import hashlib
import itertools
import platform
import time
from math import comb

U = (1 << 85) + (1 << 45)
SOURCE_FLOOR = 1 << 71
MAX_CASES = 10_000_000
MAX_SECONDS = 90.0


def ceil_div(a, b):
    return -(-a // b)


def sparse_H(ell, indices, powers3):
    # indices is a sorted 3-multiset; group multiplicities
    total = 0
    past = 0
    for j, it in itertools.groupby(indices):
        q = sum(1 for _ in it)
        total += 4 * powers3[ell - 1 - j] * (1 << (2 * j + past)) * ((1 << q) - 1)
        past += q
    assert past == 3
    return total


def expanded_H(ell, indices, powers3):
    d = [0] * ell
    for j in indices:
        d[j] += 1
    carry = 0
    total = 0
    for j, dj in enumerate(d):
        total += 4 * powers3[ell - 1 - j] * (1 << (2 * j + carry)) * ((1 << dj) - 1)
        carry += dj
    assert carry == 3
    return total


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ell-min", type=int, default=52)
    ap.add_argument("--ell-max", type=int, default=59)
    ap.add_argument("--q", type=int, default=3)
    args = ap.parse_args()
    if not (args.ell_min == 52 and args.ell_max == 59 and args.q == 3):
        raise SystemExit("Out of prerecord domain. No widened test permitted.")
    t0 = time.monotonic()
    q = 3
    total_cases = 0
    total_crt = 0
    total_floor = 0
    total_full_word = 0
    samples = []
    print("SPRUCE03/12 bounded genuine ARR Q=3 source/word/reset test", flush=True)
    print("python=%s implementation=%s upper_U=%s" %
          (platform.python_version(), platform.python_implementation(), U),
          flush=True)

    for ell in range(args.ell_min, args.ell_max + 1):
        rmin = max(1, ceil_div(2 * ell + 5 * q - 29, 3))
        E = 2 * ell + q
        mod2 = 1 << (E + 2)
        mod2_inv3 = pow(pow(3, ell, mod2), -1, mod2)
        marker = 1 << (E + 1)
        pow3 = [3**k for k in range(ell + 1)]
        controls = []
        for r in range(rmin, 48):
            mod3 = 3**r
            inv2 = pow(mod2, -1, mod3)
            bound = (mod3 * U // (1 << r)) - 2
            assert 0 < bound < mod3 * mod2
            controls.append((r, mod3, inv2, bound))
        words = 0
        crt = 0
        floor = 0
        full_word = 0

        for indices in itertools.combinations_with_replacement(range(ell), 3):
            H = sparse_H(ell, indices, pow3)
            assert H == expanded_H(ell, indices, pow3), (ell, indices)
            words += 1
            b = ((H + marker) * mod2_inv3) % mod2
            for r, mod3, inv2, bound in controls:
                total_cases += 1
                if total_cases > MAX_CASES:
                    raise RuntimeError("MAX_CASES hit; partial evidence only")
                if (total_cases & 16383) == 0 and time.monotonic() - t0 > MAX_SECONDS:
                    raise RuntimeError("MAX_SECONDS hit; partial evidence only")
                y = b + mod2 * (((-2 - b) * inv2) % mod3)
                if not (0 < y <= bound):
                    continue

                crt += 1
                assert (y + 2) % mod3 == 0 and y % mod2 == b
                assert (pow3[ell] * y - H - marker) % mod2 == 0
                sourceplus = ((y + 2) // mod3) * (1 << r)
                X = sourceplus - 1
                assert 0 < X < U and X % 2 == 1, (ell, indices, r, X)
                if X < SOURCE_FLOOR:
                    continue
                floor += 1
                vn = pow3[ell] * y - H
                if vn <= 0 or vn % (1 << E) != 0:
                    continue
                V = vn >> E
                if V <= 0 or V % 4 != 2:
                    continue

                # Full positive word is uniquely determined by the same source.
                # Verify each intermediate actual integral odd state, from zero-run.
                Z = X
                exact = True
                for _ in range(r):
                    temp = 3 * Z + 1
                    if temp % 2 != 0:
                        exact = False
                        break
                    Z = temp // 2
                    if Z % 2 != 1:
                        exact = False
                        break
                if exact:
                    d = [0] * ell
                    for j in indices:
                        d[j] += 1
                    for dj in d:
                        e = 2 + dj
                        temp = 3 * Z + 1
                        if temp % (1 << e) != 0:
                            exact = False
                            break
                        Z = temp >> e
                        if Z % 2 != 1 or Z <= 0:
                            exact = False
                            break
                if exact and Z == V + 1 and Z % 4 == 3:
                    full_word += 1
                if len(samples) < 20:
                    samples.append({
                        "ell": ell, "q": 3, "r": r, "indices": indices,
                        "postzero_minus_one": str(y), "source": str(X),
                        "terminal": str(V + 1), "verified_word": exact,
                    })

        assert words == comb(ell + 2, 3), (ell, words)
        assert len(controls) == 48 - rmin
        assert total_cases <= MAX_CASES
        ell_cases = words * len(controls)
        total_crt += crt
        total_floor += floor
        total_full_word += full_word
        print("ell=%d Q=3 r=[%d,47] words=%d tests=%d CRT+upper=%d "
              "source-floor=%d full-word+reset=%d" %
              (ell, rmin, words, ell_cases, crt, floor, full_word), flush=True)

    print("TOTAL tests=%d CRT+upper=%d source-floor=%d "
          "full-word+reset=%d time_sec=%.3f" %
          (total_cases, total_crt, total_floor, total_full_word,
           time.monotonic() - t0), flush=True)
    for sample in samples:
        print("CANDIDATE %s" % sample, flush=True)


if __name__ == "__main__":
    main()
