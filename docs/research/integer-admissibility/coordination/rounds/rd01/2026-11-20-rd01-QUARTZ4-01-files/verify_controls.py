"""Exact verification of RD01's five preregistered fixed presentations."""

from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction
from math import gcd
from pathlib import Path
from typing import Any


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def rotate(word: list[int], shift: int) -> list[int]:
    return word[shift:] + word[:shift]


def period(word: list[int]) -> int:
    return next(k for k in range(1, len(word) + 1) if rotate(word, k) == word)


def numerator(word: list[int]) -> int:
    value = 0
    for j, bit in enumerate(word):
        value = (3 if bit else 1) * value + bit * 2**j
    return value


def gaps(word: list[int]) -> list[int]:
    require(word[0] == 1, "Odd-root gap conversion requires bit zero equal to one")
    positions = [j for j, bit in enumerate(word) if bit]
    return [right - left for left, right in zip(positions, positions[1:] + [len(word)])]


def expand(exponents: list[int]) -> list[int]:
    return [bit for exponent in exponents for bit in [1] + [0] * (exponent - 1)]


def mismatch(word: list[int], shift: int) -> int:
    return sum(a != b for a, b in zip(word, rotate(word, shift)))


def exact_valuation_two(value: int) -> int:
    require(value > 0, "Valuation argument must be positive")
    return (value & -value).bit_length() - 1


def fraction_string(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def check_fixture(name: str, word: list[int], expected_odd_states: list[int] | None = None) -> dict[str, Any]:
    n, u = len(word), sum(word)
    determinant = 2**n - 3**u
    require(determinant > 0 and 0 < u < n, "Positive nonconstant row required")
    rho = numerator(word)
    support = [j for j, bit in enumerate(word) if bit]
    direct_rho = sum(2**j * 3 ** (u - i - 1) for i, j in enumerate(support))
    require(rho == direct_rho, "Affine and direct numerators disagree")
    exponents = gaps(word)
    require(expand(exponents) == word, "Gap expansion does not recover the same word")
    cancellation = gcd(determinant, rho)
    denominator = determinant // cancellation
    require(gcd(denominator, 6) == 1, "Reduced denominator is not coprime to six")
    state = Fraction(rho, determinant)
    states: list[Fraction] = []
    phase_rhos: list[int] = []
    for j, bit in enumerate(word):
        require(state.denominator == denominator, "Phase denominator changed")
        require(state.numerator % 2 == bit, "Prescribed parity is not native")
        phase_rho = numerator(rotate(word, j))
        require(state == Fraction(phase_rho, determinant), "Rotated root is a different state")
        require(gcd(determinant, phase_rho) == cancellation, "Phase gcd changed")
        states.append(state)
        phase_rhos.append(phase_rho)
        state = (3 * state + 1) / 2 if bit else state / 2
    require(state == states[0], "Cycle did not close")
    least_binary = period(word)
    least_gap = period(exponents)
    require(n // least_binary == u // least_gap, "Repetition counts disagree")
    require(least_binary == sum(exponents[:least_gap]), "Least periods use different clocks")
    require(len(set(states)) == least_binary, "State period differs from word period")
    odd_numerators = [(states[j] * denominator).numerator for j in support]
    for i, (x, exponent) in enumerate(zip(odd_numerators, exponents)):
        y = odd_numerators[(i + 1) % u]
        require(3 * x + denominator == 2**exponent * y, "Cleared odd arrow is false")
        require(exact_valuation_two(3 * x + denominator) == exponent, "Odd valuation is inexact")
    if expected_odd_states is not None:
        require(odd_numerators == expected_odd_states, "Source's odd cycle differs")
    binary_spectrum = {str(h): mismatch(word, h) for h in range(1, n)}
    gap_spectrum = {str(k): mismatch(exponents, k) for k in range(1, u)}
    unit_intervals: dict[str, int] = {}
    for h in range(1, n):
        if gcd(h, n) != 1:
            continue
        a = pow(h, -1, n)
        phase_set = {(a * j) % n for j in support}
        interval_count = sum(t in phase_set and (t - 1) % n not in phase_set for t in range(n))
        require(2 * interval_count == mismatch(word, h), "Boundary criterion failed")
        unit_intervals[str(h)] = interval_count
    factor_counts = {
        str(length): len({tuple(word[(j + k) % n] for k in range(length)) for j in range(n)})
        for length in range(1, n + 1)
    }
    base = word[:least_binary]
    base_rho, base_d = numerator(base), 2**len(base) - 3**sum(base)
    require(Fraction(base_rho, base_d) == states[0], "Shortening changed rational root")
    require(base_d // gcd(base_d, base_rho) == denominator, "Shortening changed denominator")
    if name in {"I5", "I8", "I6"}:
        require(min(unit_intervals.values()) == 1, "Named one-interval control failed")
        require(all(count <= min(n, 2 * int(length)) for length, count in factor_counts.items()),
                "One-interval factor bound failed")
        require(least_binary == n, "One-interval control is repeated")
    if name == "I5_twice":
        require(least_binary == 5 and least_gap == 3, "Repeated control period failed")
    if name == "denominator_295":
        require((rho, determinant, cancellation, denominator) == (1291961, 517135, 1753, 295),
                "Known denominator-295 arithmetic failed")
        require(cancellation**2 > 2**n, "Half-cancellation control changed")
        require(cancellation == 32**2 + 27**2, "Primitive cyclotomic cancellation failed")
    return {
        "name": name,
        "n": n,
        "u": u,
        "word": "".join(map(str, word)),
        "odd_positions": support,
        "odd_exponents": exponents,
        "rho": rho,
        "D": determinant,
        "gcd": cancellation,
        "denominator": denominator,
        "least_shortcut_period": least_binary,
        "least_odd_period": least_gap,
        "root": fraction_string(states[0]),
        "minimum": fraction_string(min(states)),
        "maximum": fraction_string(max(states)),
        "phase_numerators_over_D": phase_rhos,
        "shortcut_numerators_over_denominator": [(x * denominator).numerator for x in states],
        "odd_numerators_over_denominator": odd_numerators,
        "shortcut_mismatches": binary_spectrum,
        "odd_mismatches": gap_spectrum,
        "unit_shift_interval_counts": unit_intervals,
        "minimum_cyclic_intervals_over_units": min(unit_intervals.values()),
        "factor_counts": factor_counts,
        "all_checks_passed": True,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--events", type=Path, required=True)
    args = parser.parse_args()
    i5 = [int((2 * j) % 5 < 3) for j in range(5)]
    i8 = [int((3 * j) % 8 < 5) for j in range(8)]
    i6 = [int(j < 3) for j in range(6)]
    fixtures = [
        ("denominator_295", expand([1, 1, 3, 1, 2, 1, 1, 1, 1, 2, 1, 5]),
         [737, 1253, 2027, 797, 1343, 1081, 1769, 2801, 4349, 6671, 5077, 7763]),
        ("I5", i5, None),
        ("I8", i8, None),
        ("I6", i6, None),
        ("I5_twice", i5 * 2, None),
    ]
    records = []
    with args.events.open("x", encoding="utf-8") as events:
        for name, word, known in fixtures:
            try:
                row = check_fixture(name, word, known)
            except Exception as error:
                events.write(json.dumps({"name": name, "status": "failed", "error": str(error)}) + "\n")
                events.flush()
                raise
            records.append(row)
            events.write(json.dumps(row, sort_keys=True) + "\n")
            events.flush()
            print(f"{name}: passed; n={row['n']}, u={row['u']}, den={row['denominator']}, "
                  f"minimum interval count={row['minimum_cyclic_intervals_over_units']}", flush=True)
    receipt = {
        "scope": "Five fixed presentations, no parameter search",
        "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "completed_presentations": len(records),
        "shortcut_arrows_checked": sum(row["n"] for row in records),
        "records": records,
        "all_checks_passed": True,
    }
    with args.output.open("x", encoding="utf-8") as output:
        json.dump(receipt, output, indent=2, sort_keys=True)
        output.write("\n")
    print(f"Completed {len(records)} fixed presentations; wrote {args.output}", flush=True)


if __name__ == "__main__":
    main()
