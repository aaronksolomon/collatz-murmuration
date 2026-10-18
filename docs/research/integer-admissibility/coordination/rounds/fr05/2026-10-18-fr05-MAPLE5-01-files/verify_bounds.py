"""Fixed exact arithmetic for MAPLE5's analytic suffix-image bounds."""

from fractions import Fraction
from math import comb
import sys


def ceil_div(a: int, b: int) -> int:
    return -(-a // b)


def image_bound(ell: int, surplus: int) -> tuple[int, int, int, int]:
    u, z = 137528045312, 80448749305
    initial = max(1, 47 - ell, ceil_div(2 * ell + 5 * surplus - 29, 3))
    suffix = ell + initial
    height = 9 + ceil_div((47 + ell) * z, u) - ell - surplus
    multiplicity = min(48 - initial, ceil_div(2 ** (height + 76), 4 * 3**suffix))
    return initial, suffix, height, multiplicity


def main() -> None:
    print(f"Python {sys.version.split()[0]}; fixed integer formulas only")
    print("ell r3 m3 H3 mult3 cap3 r4 m4 H4 mult4 cap4 combined")
    for ell in range(27, 45):
        first = image_bound(ell, 3)
        second = image_bound(ell, 4)
        cap3 = first[3] * comb(ell + 2, 3)
        cap4 = second[3] * comb(ell + 3, 4)
        print(ell, *first, cap3, *second, cap4, cap3 + cap4)
        if ell >= 38:
            assert first[3] == second[3] == 1
        if ell >= 37:
            assert cap3 + cap4 <= 193545
    assert image_bound(37, 3) == (20, 57, 19, 7)
    assert image_bound(37, 4) == (22, 59, 18, 1)
    assert 2**94 < 4 * 3**59
    assert 2**95 < 28 * 3**57
    lower = (Fraction(7795489819, 2176) - 193545 - 1528090) / 2
    assert lower == Fraction(4049212059, 4352)
    assert lower > 870510
    assert lower.numerator // lower.denominator == 930425
    assert (137528045312 - 1) // 196608 == 699503
    assert 930425 - 699503 == 230922
    print("later-weight lower:", lower, "; minimum edges: 930426")
    print("forced interedge joins <196608: 230922")
    print("PASS: 36 formula rows and all stated arithmetic checks")


if __name__ == "__main__":
    main()
