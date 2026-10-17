"""CPR1/23 guarded copy of ASH04/35 common-source compatibility control.

Source blob 352d09b3f4292d04cfea2dbfac9deb9c203dacee; enforce source/window admission.

Standard-library, analytic native-cylinder intersection; no source enumeration.
The optional small fixture is NOT an FR04 original ARR or S129-root assertion.
"""

from __future__ import annotations

import json
from math import gcd

from e1_joint_probe import cylinder, iterate


def first_in_interval(a: int, m: int, low: int, high: int) -> int | None:
    k = (low - a + m - 1) // m
    x = a + m * k
    return x if x <= high else None


def count_in_interval(a: int, m: int, low: int, high: int) -> int:
    kmin = (low - a + m - 1) // m
    kmax = (high - a) // m
    return max(0, kmax - kmin + 1)


def common_source(c1: dict, c2: dict, low: int, high: int) -> dict:
    """CRT for nested dyadic classes, with exact interval counts."""
    m1, m2 = c1["modulus"], c2["modulus"]
    a1, a2 = c1["source_residue"], c2["source_residue"]
    g = gcd(m1, m2)
    n1 = count_in_interval(a1, m1, low, high)
    n2 = count_in_interval(a2, m2, low, high)
    compatible = (a1 - a2) % g == 0
    if not compatible:
        combined = 0
        residue = None
        modulus = max(m1, m2)
    else:
        modulus = max(m1, m2)
        residue = a1 if m1 >= m2 else a2
        combined = count_in_interval(residue, modulus, low, high)
    return {
        "baseline_interval": [low, high],
        "word_A_count": n1,
        "word_B_count": n2,
        "common_source_count": combined,
        "algebraic_compatible": compatible,
        "incompatible_core_inclusion_minimal_relative_to_interval": n1 > 0 and n2 > 0 and combined == 0,
        "residue_A": [a1, m1],
        "residue_B": [a2, m2],
        "gcd_modulus": g,
        "common_residue": residue,
        "common_modulus": modulus,
    }


def nearest_source_in_class(a: int, m: int, low: int, high: int, target: int) -> int | None:
    lo = (low - a + m - 1) // m
    hi = (high - a) // m
    if lo > hi:
        return None
    floor_idx = (target - a) // m
    possible = {lo, hi, max(lo, min(hi, floor_idx)), max(lo, min(hi, floor_idx + 1))}
    return min((a + m * k for k in possible), key=lambda x: (abs(x - target), x))


def compare(word_a: list[int], word_b: list[int], low: int, high: int, known_source: int) -> dict:
    if not 1 <= low <= known_source <= high:
        raise ValueError("known source outside declared positive interval")
    a = cylinder(word_a, 3)
    b = cylinder(word_b, 3)
    result = common_source(a, b, low, high)
    repaired = nearest_source_in_class(b["source_residue"], b["modulus"], low, high, known_source)
    # Only if the known start really satisfies the original native word.
    if known_source % a["modulus"] != a["source_residue"]:
        raise ValueError("known source does not realize original complete word")
    orig = iterate(known_source, word_a)
    if repaired is None:
        repair = {"status": "NO_EDITED_SOURCE_IN_DECLARED_WINDOW"}
    else:
        new = iterate(repaired, word_b)
        repair = {
            "status": "EXACT_ALTERNATIVE_SOURCE",
            "new_source": repaired,
            "source_change": repaired - known_source,
            "changed_exponent_indices": [
                i
                for i in range(max(len(word_a), len(word_b)))
                if (word_a[i] if i < len(word_a) else None) != (word_b[i] if i < len(word_b) else None)
            ],
            "new_endpoint": new[-1],
            "old_endpoint": orig[-1],
            "endpoint_change": new[-1] - orig[-1],
            "retained_numeric_root": repaired == known_source,
            "original_word_retained": repaired % a["modulus"] == a["source_residue"],
            "new_word_odd_successor_exact": True,
            "new_terminal_marker_observed": ((3 * new[-1] + 1) % 4 == 2),
        }
    return {
        "incompatibility": result,
        "original_source": known_source,
        "original_terminal": orig[-1],
        "repair": repair,
        "scope": "small_exact_native_cylinder_control_not_FR04_selected",
    }


def regression() -> dict:
    return compare([1, 2], [1, 3], 1, 255, 27)


if __name__ == "__main__":
    print(json.dumps(regression(), sort_keys=True, indent=2))
