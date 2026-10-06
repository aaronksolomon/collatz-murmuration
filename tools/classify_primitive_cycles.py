"""Classify primitive integral cycles by parity necklace."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
from collections.abc import Iterator
from time import perf_counter

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import cycle_denominator, cyclic_numerator


def binary_necklaces(length: int) -> Iterator[tuple[int, ...]]:
    """Yield one lexicographic representative for each binary necklace."""
    if length <= 0:
        raise ValueError("length must be positive")

    word = [0] * (length + 1)

    def generate(position: int, period: int) -> Iterator[tuple[int, ...]]:
        if position > length:
            if length % period == 0:
                yield tuple(word[1 : period + 1] * (length // period))
            return

        word[position] = word[position - period]
        yield from generate(position + 1, period)

        for value in range(word[position - period] + 1, 2):
            word[position] = value
            yield from generate(position + 1, position)

    yield from generate(1, 1)


def is_primitive_word(word: tuple[int, ...]) -> bool:
    """Return whether a parity word is not a repetition of a shorter word."""
    length = len(word)
    for period in range(1, length):
        if length % period == 0 and word == word[:period] * (length // period):
            return False
    return True


def integral_parity_correct_coordinates(word: tuple[int, ...]) -> tuple[int, ...] | None:
    """Return integer coordinates if the word is integral and parity-correct."""
    denominator = cycle_denominator(word)
    rho = cyclic_numerator(word)
    coordinates: list[int] = []

    for bit in word:
        if rho % denominator != 0:
            return None

        coordinate = rho // denominator
        if coordinate % 2 != bit:
            return None

        coordinates.append(coordinate)
        diagonal = -2 * bit - 1
        rho = (bit * denominator - diagonal * rho) // 2

    return tuple(coordinates)


def sign_kind(coordinates: tuple[int, ...]) -> str:
    """Return the coordinate sign class."""
    if all(value > 0 for value in coordinates):
        return "positive"
    if all(value < 0 for value in coordinates):
        return "negative"
    if all(value == 0 for value in coordinates):
        return "zero"
    return "mixed"


def classify(max_length: int) -> None:
    """Print primitive integral parity-correct cycles through max_length."""
    start = perf_counter()
    for length in range(1, max_length + 1):
        length_start = perf_counter()
        necklace_count = 0
        primitive_count = 0
        integral: list[tuple[tuple[int, ...], str, tuple[int, ...]]] = []

        for word in binary_necklaces(length):
            necklace_count += 1
            if not is_primitive_word(word):
                continue
            primitive_count += 1

            coordinates = integral_parity_correct_coordinates(word)
            if coordinates is not None:
                integral.append((word, sign_kind(coordinates), coordinates))

        print(
            "n",
            length,
            "necklaces",
            necklace_count,
            "primitive",
            primitive_count,
            "integral",
            len(integral),
            "time",
            round(perf_counter() - length_start, 3),
        )
        for word, kind, coordinates in integral:
            print(" ", "".join(map(str, word)), kind, coordinates)

    print("elapsed", round(perf_counter() - start, 3), "s")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-length", type=int, default=26)
    args = parser.parse_args()
    classify(args.max_length)


if __name__ == "__main__":
    main()
