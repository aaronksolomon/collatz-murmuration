"""Independent fixed-witness verification of AGATE4's count plateau.

No producer imports and no search.  The five proposed entrances and two
immediate boundary controls are prescribed algebraic functions of one integer.
"""
from __future__ import annotations

from decimal import Decimal, localcontext
import hashlib
import json
from pathlib import Path


def valuation(integer: int, prime: int) -> int:
    if integer <= 0:
        raise ValueError("Valuation input must be positive")
    answer = 0
    while integer % prime == 0:
        integer //= prime
        answer += 1
    return answer


def replay(entrance: int) -> dict:
    state = entrance
    states = [state]
    word = []
    for _ in range(485):
        bit = state % 2
        word.append(str(bit))
        state = (3 * state + 1) // 2 if bit else state // 2
        states.append(state)
    miss = entrance - state
    with localcontext() as context:
        context.prec = 60
        quality = ((Decimal(entrance) / abs(miss)).ln() /
                   Decimal(entrance).ln()) if miss else Decimal("Infinity")
    return {
        "entrance": entrance, "endpoint": state,
        "odd_sources": word.count("1"), "word": "".join(word),
        "positive_miss": miss, "survival": min(states) > 2,
        "first_descent": next((j for j in range(1, 486)
                               if states[j] < entrance), None),
        "quality_gt_one_tenth_exact": bool(miss) and abs(miss)**10 < entrance**9,
        "quality_description": str(quality),
    }


def main() -> None:
    directory = Path(__file__).resolve().parent
    x = 3846146139368441511935
    y = 3842216467152293957969
    miss = x - y
    if (8 * x - 1) % 3:
        raise ValueError("Proposed leftmost entrance is not integral")
    entrances = [(8 * x - 1) // 3, 4 * x, 2 * x, x, (3 * x + 1) // 2]
    rows = [replay(value) for value in entrances]
    left_boundary = replay(2 * entrances[0])
    right_start = (3 * entrances[-1] + 1) // 2
    right_boundary = replay(right_start)
    determinant = (1 << 485) - 3**306
    q1 = replay(x + (1 << 485))
    prefix_weight = 0
    nonexpanding_proper_prefixes = []
    for boundary, bit in enumerate(rows[3]["word"], start=1):
        prefix_weight += int(bit)
        if boundary < 485 and 3**prefix_weight <= 1 << boundary:
            nonexpanding_proper_prefixes.append(boundary)
    checks = {
        "v2_miss_equals_one": valuation(miss, 2) == 1,
        "v3_miss_equals_one": valuation(miss, 3) == 1,
        "word_suffix_is_1100": rows[3]["word"].endswith("1100"),
        "five_connected_consecutive_entrances": all(
            ((3 * a + 1) // 2 if a % 2 else a // 2) == b
            for a, b in zip(entrances, entrances[1:])),
        "five_same_count_306": all(row["odd_sources"] == 306 for row in rows),
        "five_survive": all(row["survival"] for row in rows),
        "five_descend": all(row["positive_miss"] > 0 for row in rows),
        "five_quality_gt_one_tenth": all(row["quality_gt_one_tenth_exact"] for row in rows),
        "first_descent_485_only_for_original": [row["first_descent"] == 485
            for row in rows] == [False, False, False, True, False],
        "left_boundary_is_only_predecessor": (2 * entrances[0] - 1) % 3 != 0,
        "left_boundary_count_305": left_boundary["odd_sources"] == 305,
        "right_boundary_count_305": right_boundary["odd_sources"] == 305,
        "misses_match_exact_transport": [row["positive_miss"] for row in rows] ==
            [8 * miss // 3, 4 * miss, 2 * miss, miss, 3 * miss // 2],
        "same_word_lift_q1": q1["word"] == rows[3]["word"],
        "same_word_lift_endpoint_q1": q1["endpoint"] == y + 3**306,
        "same_word_lift_miss_q1": q1["positive_miss"] == miss + determinant,
        "base_relative_miss_gt_1_over_1024": 1024 * miss > x,
        "lift_relative_miss_increases": q1["positive_miss"] * x >
            miss * q1["entrance"],
        "q1_precision_less_than_10": 1024 * q1["positive_miss"] > q1["entrance"],
        "q1_entrance_more_than_485_bits": q1["entrance"] > 1 << 485,
        "determinant_is_two_and_three_unit": determinant % 2 != 0 and determinant % 3 != 0,
        "all_484_proper_prefix_coefficients_expand": not nonexpanding_proper_prefixes,
        "full_prefix_coefficient_contracts": 3**prefix_weight < 1 << 485,
        "q1_first_descent_485": q1["first_descent"] == 485,
        "odd_step_quality_guard_integer_inequality": 2 * 25**9 < 3 * 24**9,
    }
    for row in rows:
        row["word_sha256"] = hashlib.sha256(row.pop("word").encode()).hexdigest()
    left_boundary.pop("word")
    right_boundary.pop("word")
    q1.pop("word")
    receipt = {
        "reviewer": "/root/witness_verifier",
        "status": "PASS" if all(checks.values()) else "FAIL",
        "scope": "Five prescribed windows, immediate left/right controls, and q=1 same-word lift of W1; no search",
        "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "checks": checks,
        "plateau": rows,
        "left_boundary": left_boundary,
        "right_boundary": right_boundary,
        "same_word_lift_q1": q1,
        "nonexpanding_proper_prefixes": nonexpanding_proper_prefixes,
    }
    (directory / "plateau-verification.json").write_text(
        json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": receipt["status"], "checks": len(checks),
                      "failed": [name for name, value in checks.items() if not value],
                      "plateau": rows,
                      "left_count": left_boundary["odd_sources"],
                      "right_count": right_boundary["odd_sources"]}, indent=2))
    if not all(checks.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
