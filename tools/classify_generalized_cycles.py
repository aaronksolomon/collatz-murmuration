"""Classify primitive cycles in accelerated mx+d maps by parity necklace."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
from fractions import Fraction
from math import gcd

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import cycle_coordinate_vector, cycle_denominator, cyclic_numerator
from tools.classify_primitive_cycles import binary_necklaces, is_primitive_word


def minimal_offset_factor(word: tuple[int, ...], *, multiplier: int) -> int:
    """Return least positive odd offset factor that makes the rooted cycle integral."""
    denominator = abs(cycle_denominator(word, multiplier=multiplier))
    rho = cyclic_numerator(word, multiplier=multiplier)
    return denominator // gcd(denominator, rho)


def sign_kind(values: tuple[Fraction, ...]) -> str:
    if all(value > 0 for value in values):
        return "positive"
    if all(value < 0 for value in values):
        return "negative"
    if all(value == 0 for value in values):
        return "zero"
    return "mixed"


def parity_correct(values: tuple[Fraction, ...], word: tuple[int, ...]) -> bool:
    """Return whether integral coordinates match the requested parity word."""
    return all(value.denominator == 1 and int(value) % 2 == bit for value, bit in zip(values, word))


def classify(max_length: int, *, multiplier: int, offset: int) -> None:
    """Print primitive admissible cycles and obstruction-theorem checks."""
    if multiplier <= 0 or multiplier % 2 == 0:
        raise ValueError("multiplier must be positive and odd")
    if offset % 2 == 0:
        raise ValueError("offset must be odd")

    total = 0
    theorem_failures = 0
    admissible = []

    for length in range(1, max_length + 1):
        length_admissible = []
        for word in binary_necklaces(length):
            if not is_primitive_word(word):
                continue
            total += 1

            d_min = minimal_offset_factor(word, multiplier=multiplier)
            coordinates = cycle_coordinate_vector(word, multiplier=multiplier, offset=offset)
            direct_integral = all(value.denominator == 1 for value in coordinates)
            divisor_integral = offset % d_min == 0
            if direct_integral != divisor_integral:
                theorem_failures += 1

            if divisor_integral and parity_correct(coordinates, word):
                row = (
                    word,
                    d_min,
                    sign_kind(coordinates),
                    tuple(int(value) for value in coordinates),
                )
                admissible.append(row)
                length_admissible.append(row)

        if length_admissible:
            print(f"n {length} admissible {len(length_admissible)}")
            for word, d_min, kind, coordinates in length_admissible:
                print(
                    " ",
                    "".join(map(str, word)),
                    "d_min",
                    d_min,
                    kind,
                    coordinates,
                )

    print("tested primitive necklaces", total)
    print("d_min divisibility theorem failures", theorem_failures)
    print("total admissible", len(admissible))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-length", type=int, default=20)
    parser.add_argument("--multiplier", type=int, default=3)
    parser.add_argument("--offset", type=int, default=1)
    args = parser.parse_args()
    classify(args.max_length, multiplier=args.multiplier, offset=args.offset)


if __name__ == "__main__":
    main()
