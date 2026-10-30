#!/usr/bin/env python3
"""Verify only the fixed arithmetic preregistered in run.md."""
from __future__ import annotations

import hashlib
import json
import platform
import resource
import signal
from fractions import Fraction
from math import gcd
from pathlib import Path

N = 10456
U = 6597
Z = N - U


def require(condition: bool, label: str) -> None:
    if not condition:
        raise ValueError(f"FAIL: {label}")


def main() -> None:
    resource.setrlimit(resource.RLIMIT_CPU, (30, 30))
    resource.setrlimit(resource.RLIMIT_AS, (256 * 1024**2, 256 * 1024**2))
    signal.alarm(30)
    two_n, three_u = 2**N, 3**U
    determinant = two_n - three_u
    require(gcd(N, U) == 1, "coprime row")
    require(U * 4701 - N * 2966 == 1, "declared Bezout pair")
    require(1000 * two_n > 1001 * three_u, "eta > 1/1000")
    require(determinant > 2**10446, "D > 2^10446")

    small_gcds = [1, 5, 7, 5, 11, 455, 1, 85, 133]
    seams = []
    for k, expected_small in enumerate(small_gcds, start=1):
        j, a = 1054 * k, 665 * k
        area = U * j - N * a
        small = gcd(2 ** abs(area) - 1, 3 ** abs(area) - 1)
        exact = gcd(determinant, 2**j - 3**a)
        expected = 11 if k == 5 else 1
        require(area == -2 * k, f"seam {k} area")
        require(small == expected_small, f"seam {k} small gcd")
        require(exact == expected == gcd(determinant, small), f"seam {k} full gcd")
        seams.append({"k": k, "length": j, "ones": a, "area": area,
                      "small_gcd": small, "full_gcd": exact})

    proper_cuts = []
    for i in range(10):
        j, a = 485 + 1054 * i, 306 + 665 * i
        area = U * j - N * a
        exact = gcd(determinant, 2**j - 3**a)
        require(area == 9 - 2 * i, f"proper cut {i} area")
        require(exact == 1, f"proper cut {i} full gcd")
        proper_cuts.append({"i": i, "length": j, "ones": a,
                            "area": area, "full_gcd": exact})

    expected_residues = {5: 3, 7: 3, 11: 0, 13: 2, 17: 13, 19: 6}
    residues = {p: determinant % p for p in expected_residues}
    require(residues == expected_residues, "small-prime residues")
    exceptional = 2**5270 - 3**3325
    require(determinant % 121 == 55, "D mod 121")
    require(exceptional % 121 == 66, "exceptional determinant mod 121")
    require(pow(2, 5270, 11) == 1, "exceptional dyadic label")
    require((determinant // 11) % 11 == 5, "D/11 mod 11")
    require((exceptional // 11) % 11 == 6, "D_j/11 mod 11")

    require(3**5 < 2**8, "rational logarithm bound")
    require(2200 + 1929 == 4129, "low-region block length")
    require(Fraction(8, 5) * 2200 == 3520, "low-region odd exponent")
    require(1929 + 3520 == 5449, "low-region diameter exponent")
    require(4129 + 5449 == 9578, "low-region product exponent")
    high_one = N - Fraction(2, 5) * 2201
    high_two = 1929 + Fraction(8, 5) * (U - 2201)
    require(high_one == Fraction(47878, 5) < 9576, "high-region first exponent")
    require(high_two == Fraction(44813, 5) < 8963, "high-region second exponent")
    require(max(9576, 8963) < 9578 < 10446, "uniform separation")

    maximal_span_diameter = (2**3858 - 1) * (3**6596 - 2**6596)
    require(maximal_span_diameter > determinant, "whole-region diameter is nonrejecting")
    require(N - 2 * (3298 + 1929) == 2 and U - 2 * 3298 == 1,
            "maximal-span residual counts")
    require(gcd(determinant, 2**5227 - 3**3298) == 1,
            "maximal-span common determinant factor")

    payload = {
        "status": "PASS",
        "scope": "Fixed scalar and nineteen count-pair checks only; no word or trajectory search",
        "row": {"n": N, "u": U, "z": Z},
        "python": platform.python_version(),
        "determinant_bit_length": determinant.bit_length(),
        "seams": seams,
        "proper_cut_controls": proper_cuts,
        "small_prime_residues": residues,
        "mod_121": {"D": determinant % 121, "exceptional_D_j": exceptional % 121},
        "uniform_bound_exponents": {
            "low_g": 4129, "low_H": 5449, "low_product": 9578,
            "high_first_exact": str(high_one), "high_second_exact": str(high_two),
            "D_lower": 10446,
        },
        "maximal_span": {"length": 10454, "residual_length": 2,
                         "residual_ones": 1, "full_gcd": 1,
                         "whole_region_diameter_exceeds_D": True},
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
    payload["payload_sha256"] = hashlib.sha256(canonical).hexdigest()
    output = json.dumps(payload, indent=2, sort_keys=True) + "\n"
    destination = Path(__file__).with_name("arithmetic-receipt.json")
    destination.write_text(output, encoding="utf-8")
    print(output, end="")
    signal.alarm(0)


if __name__ == "__main__":
    main()
