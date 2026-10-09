#!/usr/bin/env python3
"""Bounded, preregistered exact-integer falsification of FIR03-RA7 depth inequalities.

No orbit search. The loop over selected aggregate labels overapproximates all phases.
See run.md for intended scope and conditional claims.
"""
import json
from math import gcd

U = 137_528_045_312
Z = 80_448_749_305


def ceil_div(num, den):
    return (num + den - 1) // den


def min_crt_suffix(height_envelope):
    for k in range(1, 121):
        if 4 * 3**k > 2 ** (height_envelope + 36):
            return k
    raise AssertionError(("suffix search bound reached", height_envelope))


def main():
    assert gcd(U, Z) == 1
    assert 7 * U < 12 * Z and 5 * Z < 3 * U
    count = 0
    discarded_negative = 0
    rows = []
    global_worst = {"gap": -1}

    for ell in range(39, 64):
        k_published = (4332 - 24 * ell) // 95 + 1
        h_sharp = 9 + ceil_div((47 + ell) * Z, U) - ell
        k_sharp = min_crt_suffix(h_sharp)
        assert k_sharp <= k_published <= ell - 3

        n = 0
        k_worst = -1
        worst_label = None
        for r in range(1, 48):
            q_max = (3 * r + 29 - 2 * ell) // 5
            for q in range(max(0, q_max + 1)):
                c_max = ceil_div((r + ell) * Z, U)
                h = 9 + c_max - ell - q
                if h < 0:
                    discarded_negative += 1
                    continue
                count += 1
                n += 1
                k_actual = min_crt_suffix(h)
                if not (4 * 3**k_published > 2 ** (h + 36)):
                    raise AssertionError(("FALSIFIER", ell, r, q, h, k_published))
                assert k_actual <= k_sharp
                if k_actual > k_worst:
                    k_worst = k_actual
                    worst_label = [r, q, c_max, h]

        assert n > 0
        assert k_worst == k_sharp, ("closed envelope not attained", ell)
        margin_num = 4 * 3**k_sharp
        margin_den = 2 ** (h_sharp + 36)
        assert margin_num > margin_den
        row = {
            "ell": ell, "labels_checked": n,
            "k_published": k_published, "k_sharp": k_sharp,
            "suffix_gain": k_published - k_sharp,
            "omitted_positive_letters": ell - k_sharp,
            "max_endpoint_height_bound": h_sharp,
            "worst_r_Q_C_height": worst_label,
        }
        rows.append(row)
        if row["suffix_gain"] > global_worst["gap"]:
            global_worst = {"gap": row["suffix_gain"], "ell": ell}

    print(json.dumps({
        "status": "PASS: no RA7 bound counterexample",
        "rows": len(rows), "aggregate_labels_checked": count,
        "negative_terminal_height_envelopes_skipped": discarded_negative,
        "sharpened_depth_range": [min(r["k_sharp"] for r in rows),
                                  max(r["k_sharp"] for r in rows)],
        "maximum_gain": global_worst,
        "per_length": rows,
        "limits": "finite (39<=ell<=63, 1<=r<=47, cone Q); no source, phase, word or orbit witnesses",
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
