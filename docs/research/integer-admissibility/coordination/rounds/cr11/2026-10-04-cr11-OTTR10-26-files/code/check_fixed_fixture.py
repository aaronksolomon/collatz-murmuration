"""Fixed, preregistered OTTR10/26 checks. No search or external dependencies."""
from __future__ import annotations

import json
import math
import platform
import sys
from fractions import Fraction
from pathlib import Path

COUNTS = {"block_numerators": 0, "modular_inversions": 0, "assertions": 0}


def check(condition: bool, message: str) -> None:
    COUNTS["assertions"] += 1
    if not condition:
        raise AssertionError(message)


def inverse(value: int, modulus: int) -> int:
    COUNTS["modular_inversions"] += 1
    return pow(value, -1, modulus)


def numerator(word: tuple[int, ...]) -> int:
    COUNTS["block_numerators"] += 1
    if not word or any(e < 1 for e in word):
        raise ValueError("An exponent word must be nonempty and positive.")
    c, exponent = 0, 0
    for e in word:
        c = 3 * c + (1 << exponent)
        exponent += e
    check(c.bit_length() <= 4096, "Integer-size cap exceeded")
    return c


def profile(word: tuple[int, ...]) -> tuple[int, list[int]]:
    determinant = (1 << sum(word)) - 3 ** len(word)
    if determinant <= 0:
        raise ValueError("This fixed validation uses positive determinants.")
    first = numerator(word)
    states = [first]
    for e in word:
        quotient, remainder = divmod(3 * states[-1] + determinant, 1 << e)
        check(remainder == 0, "Full numerator rotation was not exact")
        states.append(quotient)
    check(states[-1] == first, "Full numerator rotation failed to close")
    return determinant, states[:-1]


def exact(q: Fraction) -> dict[str, int]:
    return {"numerator": q.numerator, "denominator": q.denominator}


def main(destination: Path) -> None:
    fixtures = ((2,), (1, 1, 2, 2, 2), (1, 1, 2, 3), (3, 1, 1, 1, 3, 2, 1))
    identities = []
    primary_numerators: list[int] = []
    for word in fixtures:
        d, rho = profile(word)
        reverse_d, reverse_rho = profile(word[::-1])
        check(d == reverse_d, "Reversal changed determinant")
        n, exponent, slope_sum = sum(word), 0, Fraction(0)
        for t, e in enumerate(word):
            slope_sum += Fraction(3 ** t, 1 << exponent)
            exponent += e
        check((1 << n) * slope_sum == d + 3 * reverse_rho[0], "REV1 failed")
        forward_sum = sum(Fraction(r, d) for r in rho)
        reverse_sum = sum(Fraction(r, d) for r in reverse_rho)
        check(forward_sum == reverse_sum, "REV8 failed")
        second = sum((Fraction(r, d) ** 2 for r in rho), Fraction(0))
        reverse_second = sum((Fraction(r, d) ** 2 for r in reverse_rho), Fraction(0))
        identities.append({
            "word": word, "D": d, "rho0": rho[0], "reverse_rho0": reverse_rho[0],
            "prefix_slope_sum": exact(slope_sum), "state_sum": exact(forward_sum),
            "reverse_state_sum": exact(reverse_sum), "second_moment": exact(second),
            "reverse_second_moment": exact(reverse_second),
        })
        if word == fixtures[-1]:
            primary_numerators = rho

    word = fixtures[-1]
    u, n, p, d = len(word), sum(word), 23, 1909
    check(d == 23 * 83 and d == (1 << n) - 3 ** u, "Fixture determinant mismatch")
    check(primary_numerators[0] == 8993, "Fixture root numerator mismatch")
    check(primary_numerators[0] % 23 == 0, "Fixture is not 23-locally integral")
    check(primary_numerators[0] % 83 != 0, "Fixture unexpectedly globally integral")
    block_table = [[numerator(tuple(word[(t + j) % u] for j in range(k)))
                    for t in range(u)] for k in range(1, u)]
    check(all(c % p != 0 for row in block_table for c in row), "A proper block is 23-saturated")

    a, b = 1, 0
    slopes, translations = [], []
    for e in word:
        slopes.append(a)
        translations.append(b)
        inv_power = inverse(1 << e, p)
        a = 3 * a * inv_power % p
        b = (3 * b + 1) * inv_power % p
    check((a, b) == (1, 0), "23-local affine return is not identity")

    r = u - 1
    A = (-3 ** r) ** u
    B = (1 << n) * math.prod(block_table[-1])
    cis_residual = B - A
    local_ratio = B * inverse(A, p ** 2) % (p ** 2)
    check(local_ratio % p == 1, "Local CIS failed")
    theta = ((local_ratio - 1) // p) % p
    scale = -(d // p) * inverse(3 ** r, p)
    S = scale * sum(slopes) % p
    T = scale * sum(translations) % p
    local_root = (primary_numerators[0] // p) * inverse(d // p, p) % p
    check(S != 0, "Fixture coefficient unexpectedly singular")
    decoded_root = (theta - T) * inverse(S, p) % p
    check(local_root == decoded_root == 0, "Local root mismatch")
    check((S * local_root + T) % p == theta, "Local checksum equation failed")

    z = n - u
    max_numerator = 3 ** (u - 1) + (1 << (z + 1)) * (3 ** (u - 1) - 2 ** (u - 1))
    bound = Fraction(max_numerator, d)
    check(max_numerator == 43289, "Envelope numerator mismatch")
    check(0 < bound < p, "Fixture envelope does not fit below 23")
    check(S == 14, "Shortest coefficient hand calculation mismatch")
    global_cis = (cis_residual % d == 0)

    record = {
        "object": "OTTR10/26 fixed-fixture validation R0",
        "environment": {"python": platform.python_version(), "implementation": platform.python_implementation()},
        "identity_checks": identities,
        "primary": {
            "word": word, "u": u, "n": n, "z": z, "D": d,
            "rotated_full_numerators": primary_numerators,
            "proper_block_residues_mod23": [[c % p for c in row] for row in block_table],
            "prefix_slopes_mod23": slopes, "prefix_translations_mod23": translations,
            "S": S, "T": T, "Theta": theta, "unique_root_mod23": decoded_root,
            "B_odd": exact(bound), "empty_positive_root_window": True,
            "k1_CIS_residual_mod_D": cis_residual % d,
            "k1_CIS_residual_mod23": cis_residual % 23,
            "k1_CIS_residual_mod83": cis_residual % 83,
            "global_CIS_passes": global_cis,
            "two_moment_gate": "not_reached" if not global_cis else "not_evaluated_this_run",
        },
        "counts": COUNTS,
        "research_search_nodes": 0,
        "status": "fixed checks passed; no general theorem certified by execution",
    }
    check(COUNTS["block_numerators"] <= 100, "Numerator-call cap exceeded")
    check(COUNTS["modular_inversions"] <= 100, "Inverse cap exceeded")
    check(COUNTS["assertions"] < 200, "Assertion cap exceeded")
    text = json.dumps(record, indent=2, sort_keys=True) + "\n"
    check(len(text.encode()) <= 50 * 1024, "Output cap exceeded")
    # Refresh after the final assertions so the recorded terminal counter is exact.
    text = json.dumps(record, indent=2, sort_keys=True) + "\n"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8")
    print(json.dumps({"counts": COUNTS, "primary": record["primary"], "output": str(destination)}, indent=2))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: check_fixed_fixture.py OUTPUT.json")
    main(Path(sys.argv[1]))
