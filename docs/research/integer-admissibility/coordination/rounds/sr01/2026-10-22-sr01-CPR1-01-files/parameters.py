"""Certified finite continued-fraction and fixed-row preparation arithmetic."""

import json
from decimal import Decimal, localcontext
from fractions import Fraction
from math import comb, gcd
from pathlib import Path

ROWS = [(8, 5), (27, 17), (46, 29), (65, 41), (84, 53), (149, 94), (233, 147), (317, 200), (401, 253), (485, 306)]


def log_interval(value: int, terms: int = 100) -> tuple[Fraction, Fraction]:
    """Bound ln(value) by 2 atanh((value-1)/(value+1))."""
    ratio = Fraction(value - 1, value + 1)
    lower = 2 * sum((ratio ** (2 * k + 1) / (2 * k + 1) for k in range(terms)), Fraction(0))
    tail = 2 * ratio ** (2 * terms + 1) / ((2 * terms + 1) * (1 - ratio * ratio))
    return lower, lower + tail


def decimal_string(value: Fraction) -> str:
    with localcontext() as context:
        context.prec = 24
        return str(Decimal(value.numerator) / Decimal(value.denominator))


def main() -> None:
    ln2_lo, ln2_hi = log_interval(2)
    ln3_lo, ln3_hi = log_interval(3)
    alpha_lo, alpha_hi = ln3_lo / ln2_hi, ln3_hi / ln2_lo
    lower, upper = alpha_lo, alpha_hi
    coefficients = []
    convergents = []
    p0, p1, q0, q1 = 0, 1, 1, 0
    for _ in range(8):
        digit = lower.numerator // lower.denominator
        if digit != upper.numerator // upper.denominator:
            raise ValueError("Insufficient enclosure for CF digit")
        coefficients.append(digit)
        p0, p1 = p1, digit * p1 + p0
        q0, q1 = q1, digit * q1 + q0
        convergents.append([p1, q1])
        lower, upper = 1 / (upper - digit), 1 / (lower - digit)
    rows = []
    for n, u in ROWS:
        if gcd(n, u) != 1:
            raise ValueError("Necklace formula needs a coprime row")
        ratio = Fraction(2**n, 3**u)
        ceiling = None
        minima_count = None
        if ratio > 1:
            bound = 1 + Fraction(2 * u, 1) / (ratio**6 - 1)
            ceiling = (bound.numerator + bound.denominator - 1) // bound.denominator - 1
            minima_count = sum(max(0, (ceiling - residue) // 12 + 1) for residue in (7, 11))
        rows.append(
            {
                "n": n,
                "u": u,
                "z": n - u,
                "D": 2**n - 3**u,
                "positive_D": ratio > 1,
                "principal_convergent": [n, u] in convergents,
                "epsilon_lower": decimal_string(n - u * alpha_hi),
                "epsilon_upper": decimal_string(n - u * alpha_lo),
                "lambda_minus_one": decimal_string(ratio - 1),
                "raw_words": comb(n, u),
                "cyclic_necklaces": comb(n, u) // n,
                "minimum_state_max_AOP_R2": ceiling,
                "possible_minima_7_or_11_mod_12": minima_count,
            }
        )
        print(f"row ({n},{u}): positive_D={ratio > 1}, min_ceiling={ceiling}", flush=True)
    result = {
        "cf_coefficients": coefficients,
        "convergents": convergents,
        "log2_3_lower": str(alpha_lo),
        "log2_3_upper": str(alpha_hi),
        "rows": rows,
        "status": "PASS: parameter arithmetic only",
    }
    Path(__file__).with_name("parameters.json").write_text(json.dumps(result, indent=2) + "\n")
    print("PASS: eight certified CF digits and ten fixed rows; no search.", flush=True)


if __name__ == "__main__":
    main()
