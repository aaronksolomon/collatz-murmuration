#!/usr/bin/env python3
"""Registered QUARTZ2/04 fixed-scalar check. No native trajectory execution."""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import sys
import time
import traceback


def ceil_q(q):
    q = Fraction(q)
    return -((-q.numerator) // q.denominator)


def encode_q(q):
    q = Fraction(q)
    return {"numerator": str(q.numerator), "denominator": str(q.denominator)}


def native_ceiling(strict_upper):
    top = ceil_q(strict_upper) - 1
    return max(top - ((top - residue) % 12) for residue in (7, 11))


def fingerprint(value):
    return hashlib.sha256((str(value) + "\n").encode("ascii")).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    began = time.monotonic()
    checks = {}
    values = {}
    counters = {"canonical_summands": 0, "native_updates": 0,
                "root_candidates": 0, "word_candidates": 0,
                "max_integer_bits": 0}
    error = None

    def guard(*integers):
        if time.monotonic() - began > 15:
            raise RuntimeError("registered 15-second compute limit exceeded")
        for value in integers:
            bits = abs(value).bit_length()
            counters["max_integer_bits"] = max(counters["max_integer_bits"], bits)
            if bits >= 32768:
                raise RuntimeError("registered integer bit limit exceeded")

    def check(name, predicate):
        if name in checks:
            raise RuntimeError("duplicate predicate name")
        checks[name] = bool(predicate)
        if len(checks) > 100:
            raise RuntimeError("registered predicate count exceeded")
        guard()

    try:
        n, u, z = 10456, 6597, 3859
        from math import gcd
        check("row_content", n == u + z)
        check("row_coprime", gcd(n, u) == 1)
        power2, power3 = 1 << n, 3 ** u
        determinant = power2 - power3
        guard(power2, power3, determinant)
        check("positive_determinant", determinant > 0)
        canonical = 0
        for j in range(u):
            canonical = 3 * canonical + (1 << ((n * j) // u))
            counters["canonical_summands"] += 1
            guard(canonical)
        check("canonical_envelope", canonical < 960484 * determinant)
        lower_ceiling = ceil_q(Fraction(power3 - (1 << u), determinant))
        check("lower_envelope_ceiling", lower_ceiling == 605)
        check("eta_upper", 604 * determinant < power3)
        values["row"] = {
            "n": n, "u": u, "z": z,
            "lower_envelope_ceiling": lower_ceiling,
            "C_bits": canonical.bit_length(), "D_bits": determinant.bit_length(),
            "power3_bits": power3.bit_length(),
            "C_sha256": fingerprint(canonical), "D_sha256": fingerprint(determinant),
            "power3_sha256": fingerprint(power3)}

        check("lower_short_approximant", (1 << 19) < 3 ** 12)
        check("short_expansion_bound", 80 * 3 ** 12 > 81 * (1 << 19))
        check("short_contraction_bound", 40 * (1 << 46) > 41 * 3 ** 29)
        check("short_odd_count_bound", (1 << 64) < 3 ** 41)
        check("R400_case_zero", Fraction(1160, 3) < 400)
        check("R400_case_negative", Fraction(128000, 363) < 400)
        check("anchor_determinant", 29 * n - 46 * u == -238)
        check("anchor_equality_counts", (227 * 46 + 14, 227 * 29 + 14) == (n, u))
        values["compression"] = {"R": 400, "anchor_floor": 14,
                                 "equality_short_blocks": 227,
                                 "short_counts": [46, 29]}

        q_num, q_den = 1 << 485, 3 ** 306
        check("adopted_Q_width", (q_num - q_den) * 960407 < 983 * q_den)
        old_gap_bound = Fraction(983 * 933143, 960407)
        check("old_gap_below956", old_gap_bound < 956)
        old_gap = 4 * (ceil_q(old_gap_bound / 4) - 1)
        check("old_gap_lattice", old_gap == 952)
        final_gap_bound = Fraction(983 * 915263, 960407)
        check("final_gap_below940", final_gap_bound < 940)
        final_gap = 4 * (ceil_q(final_gap_bound / 4) - 1)
        check("final_gap_lattice", final_gap == 936)
        check("proper_endpoint_cap", 915263 + final_gap == 916199)
        values["gaps"] = {"old_upper": encode_q(old_gap_bound), "old_gap": old_gap,
                          "final_upper": encode_q(final_gap_bound), "final_gap": final_gap,
                          "proper_endpoint_cap": 915263 + final_gap}

        b = 7
        modulus = 1 << ((3 ** b).bit_length())
        k = ceil_q(Fraction(933143, modulus))
        capacity = k - k // 3
        high = ceil_q(Fraction(u, b + 1)) - capacity
        check("v2_rounded_modulus", modulus == 4096)
        check("v2_capacity_and_tail", (k, capacity, high) == (228, 152, 673))
        threshold_v2 = Fraction(u * 81 * 3183, 56 * (925000 - 980))
        check("v2_exceptional_ranks", threshold_v2 < 33)
        values["v2_band"] = {"b": b, "modulus": modulus, "K": k,
                             "T": capacity, "high_min": high,
                             "rank_threshold_upper": encode_q(threshold_v2)}

        source_bound = Fraction(2 * 933143, 3 * 1024) + Fraction(28, 3)
        source_max = ceil_q(source_bound) - 1
        source_high = ceil_q(Fraction(u - source_max, 7))
        check("source_cell_fixed_b6", (source_max, source_high) == (616, 855))
        check("source_cell_display", source_bound == Fraction(1894958, 3072))
        values["source_cell_b6"] = {"upper": encode_q(source_bound),
                                    "L_max": source_max, "high_min": source_high}

        image_rows = []
        for cap, expected_L, expected_h in ((933143, 1288, 885),
                                          (915479, 1263, 889),
                                          (915263, 1263, 889)):
            bound = Fraction(cap, 729) + 8
            max_L = ceil_q(bound) - 1
            min_h = ceil_q(Fraction(u - max_L, 6))
            check("image_b5_" + str(cap), (max_L, min_h) == (expected_L, expected_h))
            image_rows.append({"cap": cap, "upper": encode_q(bound),
                               "L_max": max_L, "high_min": min_h})
        values["image_b5"] = image_rows
        threshold_v3 = Fraction(u * 81 * 3155, 56 * (914000 - 952))
        check("v3_exceptional_ranks", threshold_v3 < 33)
        values["v3_rank_threshold_upper"] = encode_q(threshold_v3)

        prices = []
        cases = ((641, 706, 33457, 1099284, 927023),
                 (853, 918, 44999, 2835162, 915479),
                 (857, 922, 45219, 3119586, 915263))
        for count, rank_end_sum, integer_price, excess_num, expected_cap in cases:
            price = Fraction(count, 12) + Fraction(7 * count * rank_end_sum, 243 * u)
            excess = 604 * price - integer_price
            upper = 960484 - 604 * price
            cap = native_ceiling(upper)
            check("price_excess_" + str(count), excess == Fraction(excess_num, 4809213))
            check("price_positive_" + str(count), excess > 0)
            check("canonical_ceiling_" + str(count), cap == expected_cap)
            prices.append({"advanced_high_count": count, "rank_endpoint_sum": rank_end_sum,
                           "price": encode_q(price), "excess": encode_q(excess),
                           "strict_c_upper": encode_q(upper), "native_c_cap": cap})
        values["canonical_prices"] = prices

        middle_count = u - z - 889
        numerator = 3 * z + 2 * middle_count
        check("companion_coefficients", middle_count == 1849 and middle_count > 0)
        check("companion_nonfiring", numerator * 604 > 9000009)
        values["nonfiring_companion"] = {"h": 889, "middle_count": middle_count,
                                         "lower_numerator": numerator,
                                         "lower_denominator": 9000009,
                                         "comparison_left": numerator * 604}
        guard()
    except Exception:
        error = traceback.format_exc()

    elapsed = time.monotonic() - began
    passed = error is None and all(checks.values())
    receipt = {"implementation": "primary-horner", "status": "PASS" if passed else "FAIL",
               "checks": checks, "values": values, "counters": counters,
               "elapsed_seconds": elapsed, "error": error,
               "python": sys.version.split()[0],
               "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    Path(args.output).write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"status": receipt["status"], "checks": len(checks),
                      "failed": [name for name, value in checks.items() if not value],
                      "counters": counters, "elapsed_seconds": elapsed,
                      "receipt": str(Path(args.output))}, sort_keys=True))
    if error:
        print(error, file=sys.stderr)
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
