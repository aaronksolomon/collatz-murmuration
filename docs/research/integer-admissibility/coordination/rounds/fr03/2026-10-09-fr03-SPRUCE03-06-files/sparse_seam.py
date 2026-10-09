#!/usr/bin/env python3
"""SPRUCE03 FR03/06: bounded exact two-sided reset-seam enumeration.

No floating point, randomness, external modules, or network.
The inputs are necessary consequences of the genuine original ARR selection.
The test does NOT construct a cycle or certify ARR membership.
"""
import argparse
from collections import defaultdict

U = (1 << 85) + (1 << 45)  # conservative strict bound for actual reset source
SOURCE_FLOOR = 1 << 71
MAX_CASES = 12 * 47 * (1 + 63 + (63 * 64 // 2))


def ceil_div(a, b):
    return (a + b - 1) // b


def excess_words(ell, q):
    """Yield ((index, excess),...), H with exactly q excess units."""
    pow3 = [3**j for j in range(ell + 1)]
    if q == 0:
        yield (), 0
    elif q == 1:
        for j in range(ell):
            yield ((j, 1),), 4 * pow3[ell - 1 - j] * (1 << (2 * j))
    elif q == 2:
        for j in range(ell):
            yield ((j, 2),), 12 * pow3[ell - 1 - j] * (1 << (2 * j))
        for j in range(ell):
            for k in range(j + 1, ell):
                yield ((j, 1), (k, 1)), (
                    4 * pow3[ell - 1 - j] * (1 << (2 * j))
                    + 4 * pow3[ell - 1 - k] * (1 << (2 * k + 1))
                )
    else:
        raise ValueError("q outside prerecord")


def independent_H(ell, word):
    d = [0] * ell
    for j, excess in word:
        d[j] = excess
    p = 0
    H = 0
    for j in range(ell):
        H += 4 * 3 ** (ell - 1 - j) * (1 << p) * ((1 << d[j]) - 1)
        p += 2 + d[j]
    return H


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ell-min", type=int, default=52)
    ap.add_argument("--ell-max", type=int, default=63)
    ap.add_argument("--q-max", type=int, default=2)
    args = ap.parse_args()
    if not (52 <= args.ell_min <= args.ell_max <= 63 and 0 <= args.q_max <= 2):
        raise SystemExit("outside prerecord domain")

    grand = 0
    survivors = 0
    floor_survivors = 0
    samples = []
    for ell in range(args.ell_min, args.ell_max + 1):
        for q in range(args.q_max + 1):
            rmin = max(1, ceil_div(2 * ell + 5 * q - 29, 3))
            rr = range(rmin, 48)
            E = 2 * ell + q
            mod2 = 1 << (E + 2)
            inv3 = pow(pow(3, ell, mod2), -1, mod2)
            add = 1 << (E + 1)
            controls = []
            for r in rr:
                t3 = 3**r
                inv2 = pow(mod2, -1, t3)
                bound = (t3 * U // (1 << r)) - 2
                assert 0 < bound < mod2 * t3, (ell, q, r, bound)
                controls.append((r, t3, inv2, bound))
            cnt = 0
            cy = 0
            cf = 0
            numwords = 0
            for word, H in excess_words(ell, q):
                numwords += 1
                assert H == independent_H(ell, word), (ell, q, word)
                b = ((H + add) * inv3) % mod2
                for r, t3, inv2, bound in controls:
                    cnt += 1
                    k = ((-2 - b) * inv2) % t3
                    y = b + mod2 * k
                    if 0 < y <= bound:
                        cy += 1
                        assert y % mod2 == b and (y + 2) % t3 == 0
                        assert (pow(3, ell) * y - H - add) % mod2 == 0
                        sourceplus = ((y + 2) // t3) * (1 << r)
                        source = sourceplus - 1
                        assert 0 < source < U, (ell, q, r, source)
                        yw_num = 3**ell * y - H
                        assert yw_num % (1 << E) == 0
                        end_minus_one = yw_num // (1 << E)
                        assert end_minus_one % 4 == 2
                        if source >= SOURCE_FLOOR and end_minus_one > 0:
                            cf += 1
                        if len(samples) < 100:
                            samples.append((ell, q, r, word, y, source,
                                            end_minus_one))
            if q == 0:
                assert numwords == 1
            elif q == 1:
                assert numwords == ell
            else:
                assert numwords == ell * (ell + 1) // 2
            assert cnt == numwords * len(controls)
            grand += cnt
            survivors += cy
            floor_survivors += cf
            assert grand <= MAX_CASES, grand
            print("ell=%d Q=%d r=[%d,47] words=%d tests=%d CRT+bound=%d "
                  "sourcefloor+positive-end=%d" %
                  (ell, q, rmin, numwords, cnt, cy, cf), flush=True)
    print("TOTAL tests=%d CRT+bound=%d floor+positive-end=%d" %
          (grand, survivors, floor_survivors), flush=True)
    for sample in samples:
        print("SURVIVOR %s" % (sample,), flush=True)


if __name__ == "__main__":
    main()
