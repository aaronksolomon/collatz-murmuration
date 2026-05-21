"""Compare a realized 3x+1 prefix with the same word as a 3x+d cycle."""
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

from collatz.cycles import cycle_coordinate_vector, cycle_denominator, cyclic_numerator, rho_vector


def parse_word(text: str) -> tuple[int, ...]:
    bits = tuple(int(char) for char in text.strip().replace(" ", ""))
    if not bits or any(bit not in {0, 1} for bit in bits):
        raise argparse.ArgumentTypeError("word must be a nonempty binary string")
    return bits


def parity_word_from_orbit(seed: int, length: int) -> tuple[int, ...]:
    """Return the first `length` accelerated 3x+1 parity bits from seed."""
    if length <= 0:
        raise ValueError("length must be positive")
    x = seed
    bits = []
    for _ in range(length):
        bit = x & 1
        bits.append(bit)
        x = (3 * x + 1) // 2 if bit else x // 2
    return tuple(bits)


def orbit_endpoint(seed: int, word: tuple[int, ...]) -> int:
    """Apply the accelerated 3x+1 map along a known parity word."""
    x = seed
    for bit in word:
        if (x & 1) != bit:
            raise ValueError("seed does not realize the supplied word")
        x = (3 * x + 1) // 2 if bit else x // 2
    return x


def minimal_offset_for_integral_cycle(word: tuple[int, ...]) -> int:
    """Return the least positive odd d making the 3x+d cycle coordinate integral."""
    denominator = abs(cycle_denominator(word))
    rho = cyclic_numerator(word)
    return denominator // gcd(denominator, rho)


def sign_summary(values: tuple[Fraction, ...]) -> str:
    if all(value > 0 for value in values):
        return "positive"
    if all(value < 0 for value in values):
        return "negative"
    if all(value == 0 for value in values):
        return "zero"
    return "mixed"


def compare(word: tuple[int, ...], *, seed: int | None) -> None:
    n = len(word)
    u = sum(word)
    denominator = cycle_denominator(word)
    rho = cyclic_numerator(word)
    obstruction_gcd = gcd(abs(denominator), rho)
    missing = abs(denominator) // obstruction_gcd
    one_coords = cycle_coordinate_vector(word)
    d_coords = cycle_coordinate_vector(word, offset=missing)

    print("word", "".join(map(str, word)))
    print("length", n, "odd_steps", u)
    print("D", denominator)
    print("rho", rho)
    print("gcd(|D|, rho)", obstruction_gcd)
    print("missing denominator / minimal d", missing)
    print("3x+1 fixed coordinate", one_coords[0], "sign", sign_summary(one_coords))
    print("3x+d fixed coordinate", d_coords[0], "sign", sign_summary(d_coords))
    print("3x+d all integral", all(value.denominator == 1 for value in d_coords))
    print("3x+d parity-correct", all(int(value) % 2 == bit for value, bit in zip(d_coords, word)))
    print("3x+d first coordinates", tuple(int(value) for value in d_coords[: min(12, n)]))

    rhos = rho_vector(word)
    print("rotation gcd invariant", len({gcd(abs(denominator), value) for value in rhos}) == 1)

    if seed is not None:
        endpoint = orbit_endpoint(seed, word)
        print("3x+1 seed", seed)
        print("3x+1 endpoint after word", endpoint)


def main() -> None:
    parser = argparse.ArgumentParser()
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--word", type=parse_word)
    source.add_argument("--seed", type=int)
    parser.add_argument("--length", type=int)
    args = parser.parse_args()

    if args.seed is not None:
        if args.length is None:
            raise SystemExit("--length is required with --seed")
        word = parity_word_from_orbit(args.seed, args.length)
        compare(word, seed=args.seed)
    else:
        compare(args.word, seed=None)


if __name__ == "__main__":
    main()
