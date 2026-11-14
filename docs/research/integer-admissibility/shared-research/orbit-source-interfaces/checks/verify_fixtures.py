"""Replay fixed published witnesses; no gate search or domain extension.

Run from the repository root with ``uv run python PATH_TO_THIS_FILE``.
Only standard-library exact integer/Fraction arithmetic is used.
"""

import json
from fractions import Fraction
from math import gcd


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def odd_path(start: int, steps: int) -> tuple[list[int], list[int]]:
    require(start > 0 and start % 2 == 1, "positive odd start required")
    states, exponents = [start], []
    for _ in range(steps):
        value = 3 * states[-1] + 1
        exponent = (value & -value).bit_length() - 1
        exponents.append(exponent)
        states.append(value >> exponent)
    return states, exponents


def parity_affine(word: str) -> tuple[int, int, int]:
    multiplier, numerator, denominator = 1, 0, 1
    for bit in word:
        if bit == "1":
            multiplier *= 3
            numerator = 3 * numerator + denominator
        else:
            require(bit == "0", "parity must be binary")
        denominator *= 2
    return multiplier, numerator, denominator


def block_slopes(word: list[int]) -> tuple[Fraction, Fraction]:
    lower, upper = Fraction(0), Fraction(3)
    for left in range(len(word)):
        total = 0
        for right in range(left, len(word)):
            total += word[right]
            length = right - left + 1
            lower = max(lower, Fraction(total - 1, length))
            upper = min(upper, Fraction(total + 1, length))
    return lower, upper


def check_gate_potential(word: list[int], gate: int) -> None:
    delta, offset = 0, gate
    factor = Fraction(1)
    potential = Fraction(gate)
    for index, letter in enumerate(word[1:]):
        error = 3 * offset + 1 - (1 << delta)
        require(error >= 0, "published gate rejected")
        potential -= factor * (1 - Fraction(1, 1 << delta)) / 3
        factor *= Fraction(1 << letter, 3)
        if error == 0:
            require(index == len(word) - 2, "unexpected early merger")
            require(potential == 0, "potential failed to telescope")
            return
        valuation = (error & -error).bit_length() - 1
        budget = delta + letter
        require(valuation != budget, "published gate dead")
        delta = max(0, budget - valuation)
        offset = error >> min(valuation, budget)
        require(potential == factor * Fraction(offset, 1 << delta), "potential")
    raise ValueError("published gate did not merge")


def main() -> None:
    for word, constant, residue in [("11101001", 347, 7), ("11100101", 395, 247)]:
        require(parity_affine(word) == (243, constant, 256), "exchange affine")
        value = residue
        for bit in word:
            require(value % 2 == int(bit), "exchange residue parity")
            value = (3 * value + 1) // 2 if value % 2 else value // 2
        positions = [i for i, bit in enumerate(word) if bit == "1"]
        for slope in [Fraction(1), Fraction(7, 4)]:
            deviations = [position - t * slope for t, position in enumerate(positions)]
            require(min(deviations) == 2 - 2 * slope, "phase minimum")
            require(max(deviations) == 7 - 4 * slope, "phase maximum")
    require((-16 * pow(81, -1, 256)) % 256 == (247 - 7) % 256, "modular shift")

    x_path, word = odd_path(124445904889, 23)
    y_path, rival = odd_path(62222952447, 23)
    require("".join(map(str, word)) == "21212122121212212122121", "23-word")
    require(x_path[-1] == y_path[-1] == 170486354603, "23-endpoint")
    require((sum(word), sum(rival)) == (36, 35), "23-budgets")
    require(block_slopes(word) == (Fraction(11, 7), Fraction(19, 12)), "slope band")
    check_gate_potential(word, 4)

    tie_x, tie_word = odd_path(2562689529, 21)
    tie_y, tie_rival = odd_path(2562689535, 21)
    require("".join(map(str, tie_word)) == "212122121212212122121", "tie word")
    require(tie_x[-1] == tie_y[-1], "tie endpoint")
    require(sum(tie_word) == sum(tie_rival) == 33, "tie budgets")
    for left in range(len(tie_word)):
        for right in range(left + 1, len(tie_word) + 1):
            length = right - left
            floor = (3**length).bit_length() - 1
            require(sum(tie_word[left:right]) in (floor, floor + 1), "critical factor")

    states, exponents = odd_path(27, 12)
    require(len(set(states)) == len(states), "distinct fixture states")
    pairs = 0
    for left in range(len(states) - 1):
        numerator, power = 0, 1
        for right in range(left + 1, len(states)):
            numerator = 3 * numerator + power
            power <<= exponents[right - 1]
            length = right - left
            require(power * states[right] == 3**length * states[left] + numerator, "return")
            require(numerator % gcd(states[left], states[right]) == 0, "return gcd")
            require(0 < numerator <= (power >> length) * (3**length - 2**length), "envelope")
            pairs += 1
    boundary_states, boundary_exponents = odd_path(3**100, 1)
    require(boundary_exponents == [2] and boundary_states[1] % 3 != 0, "unreturned prime")

    print(
        json.dumps(
            {
                "status": "passed",
                "operation": "fixed published fixture replay",
                "exchange_words": 2,
                "merging_pairs": 2,
                "actual_return_pairs": pairs,
                "boundary_control": "3^100",
                "new_search": False,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
