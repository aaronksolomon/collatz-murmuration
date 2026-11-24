"""Fixed arithmetic certificate for CHERT1/02; no orbit search."""

from __future__ import annotations

import json
import math
import platform
import time
from fractions import Fraction
from pathlib import Path


def valuation_two(value: int) -> int:
    return (value & -value).bit_length() - 1


def divisors(value: int) -> list[int]:
    result: set[int] = set()
    for trial in range(1, math.isqrt(value) + 1):
        if value % trial == 0:
            result.update((trial, value // trial))
    return sorted(result)


def main() -> None:
    started = time.monotonic()
    evidence: dict[str, object] = {
        "status": "partial",
        "python": platform.python_version(),
        "domain": "1<=a<=12, q positive odd, 0<b<2^17, p<2^20, 3 does not divide b",
        "per_a": [],
        "failures": [],
    }
    output = Path(__file__).with_name("arithmetic.json")

    def checkpoint() -> None:
        output.write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")

    checkpoint()
    per_a: list[dict[str, object]] = []
    failures: list[dict[str, int]] = []
    for a in range(1, 13):
        q_cap = min((2**17) // (2**a), (2**20) // (2 * 3 ** (a - 1)))
        maximum = 0
        witnesses: list[dict[str, int]] = []
        count = 0
        for q in range(1, q_cap + 1, 2):
            b = 2**a * q - 1
            if b % 3 == 0:
                continue
            count += 1
            p = 2 * 3 ** (a - 1) * q - 1
            d = valuation_two(3**a * q - 1)
            w = (3**a * q - 1) // 2**d
            common = math.gcd(b, w)
            witness = {"a": a, "q": q, "b": b, "p": p, "d": d, "w": w, "gcd": common}
            if common != math.gcd(b, 3**a - 2**a) or common > 665:
                failures.append(witness)
            if common > maximum:
                maximum, witnesses = common, [witness]
            elif common == maximum:
                witnesses.append(witness)
        # One maximizing witness per a suffices except for the global maximum.
        per_a.append({"a": a, "q_cap": q_cap, "count": count, "maximum_gcd": maximum,
                      "maximizer_count": len(witnesses),
                      "witnesses": witnesses if maximum == 665 else witnesses[:1]})
        evidence["per_a"] = per_a
        evidence["failures"] = failures
        checkpoint()
        print(f"a={a}, count={count}, maximum_gcd={maximum}", flush=True)
        if time.monotonic() - started > 10:
            raise TimeoutError("Preregistered ten-second ceiling reached")

    proof_table: list[dict[str, object]] = []
    for a in range(7, 12):
        cap = min((2**17) // (2**a), (2**20) // (2 * 3 ** (a - 1)))
        odd_cap = cap if cap % 2 else cap - 1
        b_cap = 2**a * odd_cap - 1
        modulus = 2 ** (a + 1)
        for t in divisors(3**a - 2**a):
            if t <= 665:
                continue
            j = ((2**a - 1) * pow(t, -1, modulus)) % modulus
            first_b = t * j
            allowed: list[int] = []
            candidate = first_b
            while candidate <= b_cap:
                allowed.append(candidate)
                candidate += t * modulus
            proof_table.append({"a": a, "divisor": t, "j": j, "first_b": first_b,
                                "b_cap": b_cap, "stride": t * modulus,
                                "candidates_within_caps": allowed,
                                "all_candidates_divisible_by_3": all(b % 3 == 0 for b in allowed)})
            if any(b % 3 != 0 for b in allowed):
                failures.append({"a": a, "divisor": t, "first_b": first_b})

    power_two, power_three = 2**485, 3**306
    theta = Fraction(power_three, power_two)
    upper_minus_one = Fraction(5 * (power_two - power_three), 4 * power_three)
    lower_theta_difference = 500 * power_three - 499 * power_two
    gap_difference = 8 * power_three - 3325 * (power_two - power_three)
    order_difference = 4 * 3**359 + power_three * 2**84 - 5 * 2**569
    evidence["proof_table"] = proof_table
    evidence["row_check"] = {
        "theta_exceeds_499_over_500": lower_theta_difference > 0,
        "theta_comparison_integer_difference": str(lower_theta_difference),
        "upper_minus_one_below_2_over_665": gap_difference > 0,
        "gap_comparison_integer_difference": str(gap_difference),
        "upper_below_3_power_53_over_2_power_84": order_difference > 0,
        "order_comparison_integer_difference": str(order_difference),
        "upper_minus_one": str(upper_minus_one),
        "approx_theta": float(theta),
        "approx_upper_minus_one": float(upper_minus_one),
    }
    evidence["candidate_count"] = sum(int(row["count"]) for row in per_a)
    evidence["failures"] = failures
    evidence["status"] = "completed" if not failures and min(gap_difference, lower_theta_difference, order_difference) > 0 else "failed"
    evidence["elapsed_seconds"] = time.monotonic() - started
    checkpoint()
    print(f"status={evidence['status']}, candidates={evidence['candidate_count']}", flush=True)
    if evidence["status"] != "completed":
        raise ValueError("Fixed arithmetic obligation failed; inspect preserved evidence")


if __name__ == "__main__":
    main()
