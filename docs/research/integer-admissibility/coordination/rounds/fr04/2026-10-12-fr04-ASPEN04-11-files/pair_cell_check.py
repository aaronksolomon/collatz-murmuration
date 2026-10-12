#!/usr/bin/env python3
"""ASPEN04/11 fixed five rational checks. Read owned run.md prerecord first.

This script certifies arithmetic only, not an independently realized
Collatz cycle or source predicate inclusion.
"""
from fractions import Fraction
import json
import platform

U = 137528045312
Z = 80448749305
DMAX = 2688674476
S10 = Fraction(1023, 512)
F = Fraction(145893750, 17)
H = Fraction(39975191, 1088)
M25 = Fraction(21073604627, 8704)
M26 = Fraction(32056005465, 4352)
ROWS = (
    ("all_original_1to44", F, 20, 4000000),
    ("hard_union_1to44", H, 10, 1000000000),
    ("Q3_length25_m19", M25, 19, 20000000),
    ("Q3_length25_m20", M25, 20, 20000000),
    ("Q3_length26to44_m20", M26, 20, 4000000),
)


def show(x: Fraction) -> str:
    return f"{x.numerator}/{x.denominator}"


def main() -> None:
    assert 12 * Z - 7 * U == DMAX
    assert 50 * DMAX < U
    print(json.dumps({
        "python": platform.python_version(),
        "source": "exact Fraction fixed 5-row audit",
        "u": U,
        "z": Z,
        "dmax": DMAX,
        "amplitude_log_bound": "(dmax+1/4)/u",
        "number_height_cell_parity_matchings": 1120,
        "rows": len(ROWS),
    }, sort_keys=True))
    print("label,T,m,theta,QT,mass,loss,near_later_weight_strict,one_matching_weight_strict,min_pairs,gamma_minus_Lk")
    for label, mass, m, T in ROWS:
        theta = 2 ** (m - 1) + 30
        qt = (U - 1) // T
        loss = 90 + 3 * theta + 56 * S10 * (1 + qt)
        near = mass - loss
        one_matching = near / 1120
        min_pairs = one_matching.numerator // one_matching.denominator + 1 if near > 0 else 0
        gamma = 7 * (2 ** (m - 3)) - 1
        print(",".join(map(str, (
            label, T, m, theta, qt, show(mass), show(loss), show(near),
            show(one_matching), min_pairs, gamma))))
        assert m >= 3
        assert theta < 21218888209 // 10
        assert min_pairs >= 0
    print("DONE: exact five rows, source prerequisites semantic not checked")


if __name__ == "__main__":
    main()
