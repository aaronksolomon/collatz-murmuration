#!/usr/bin/env python3
"""ASPEN04/09 independent bounded exact arithmetic replay of FIR04-HWX.7.

Only the displayed combinatorial upper is checked. No cycle construction,
original ARR membership, root licensing or independent semantic proof follows.
The matching run.md must exist before this code is executed.
"""
from fractions import Fraction
from math import comb
import json
import platform

U = 137528045312
Z = 80448749305
F = Fraction(145893750, 17)


def ceildiv(a: int, b: int) -> int:
    assert b > 0
    return -((-a) // b)


def cap_one_length(ell: int) -> Fraction:
    result = Fraction(1)  # the single possible genuine canonical root, once
    for q in range(3):
        r_min = max(1, ceildiv(2 * ell + 5 * q - 29, 3))
        for r in range(r_min, 48):
            E = r + 2 * ell + q
            R = r + ell
            h_min = max(0, ell + q - ceildiv(R * Z, U))
            height_cap = sum(
                (Fraction(2 ** max(0, h + 73 - E), 2 ** h)
                 for h in range(h_min, 10)),
                Fraction(0),
            )
            strip_cap = Fraction(2 ** max(0, 83 - E))
            result += comb(ell + q - 1, q) * min(height_cap, strip_cap)
    return result


def as_pair(x: Fraction) -> str:
    return f"{x.numerator}/{x.denominator}"


def main() -> None:
    data = [(ell, cap_one_length(ell)) for ell in range(1, 45)]
    ref = dict(data)
    assert len(data) == 44
    first_firing = next((ell for ell, value in data if value < F), None)
    monotone25 = all(ref[e + 1] <= ref[e] for e in range(25, 44))
    uniform26 = all(ref[e] <= ref[26] for e in range(26, 45))
    printed = {str(ell): as_pair(ref[ell]) for ell in [24,25,26,27,28,29]}
    expected = {
        "24": "21189784527/512",
        "25": "3154352669/512",
        "26": "311340855/256",
        "27": "51910753/256",
        "28": "20495129/512",
        "29": "9517043/512",
    }
    predicted_match = printed == expected
    summary = {
        "python": platform.python_version(),
        "domain": "ell1..44,Q0..2,r1..47,h0..9 exact Fraction",
        "first_firing": first_firing,
        "monotone25": monotone25,
        "uniform26": uniform26,
        "firing25": ref[25] < F,
        "firing24": ref[24] < F,
        "source_fraction_spot_check": predicted_match,
        "spot_fractions": printed,
        "expected_spot_fractions": expected,
        "high_Q_lower_25": as_pair(F - ref[25]),
        "high_Q_lower_26plus": as_pair(F - ref[26]),
    }
    print("SUMMARY " + json.dumps(summary, sort_keys=True))
    print("ELL,LOW_Q_CAP_NUM,LOW_Q_CAP_DEN,F_MINUS_CAP_NUM,F_MINUS_CAP_DEN,CAP_LT_F")
    for ell, cap in data:
        deficit = F - cap
        print(f"{ell},{cap.numerator},{cap.denominator},"
              f"{deficit.numerator},{deficit.denominator},{cap < F}")
    assert first_firing == 25
    assert monotone25
    assert uniform26
    assert predicted_match


if __name__ == "__main__":
    main()
