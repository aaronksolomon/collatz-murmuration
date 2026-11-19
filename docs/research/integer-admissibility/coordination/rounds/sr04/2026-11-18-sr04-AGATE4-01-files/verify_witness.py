"""Independent replay of the fixed AGATE4 SR04 witness.

This checker imports no producer code.  The witness entrance is a fixed integer;
every state, parity, affine coefficient, and proof predicate is reconstructed.
"""
from __future__ import annotations

from decimal import Decimal, localcontext
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import platform
import sys


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> None:
    directory = Path(__file__).resolve().parent
    input_path = directory / "result.json"
    input_bytes = input_path.read_bytes()
    saved = json.loads(input_bytes)["witness"]
    entrance = 3846146139368441511935
    length = 485
    expected_weight = 306
    state = entrance
    states = [state]
    parity: list[int] = []
    numerator = 0
    coefficient = 1
    denominator = 1
    for _ in range(length):
        bit = state & 1
        parity.append(bit)
        if bit:
            state = (state * 3 + 1) >> 1
            numerator = 3 * numerator + denominator
            coefficient *= 3
        else:
            state >>= 1
        denominator <<= 1
        states.append(state)

    word = "".join(map(str, parity))
    endpoint = states[-1]
    weight = sum(parity)
    error = abs(endpoint - entrance)
    determinant = denominator - coefficient
    residue = (-numerator * pow(coefficient, -1, denominator)) % denominator
    root = Fraction(numerator, determinant)
    seed = 139 * (1 << 64) - 1
    first_descent = next((j for j in range(1, length + 1)
                          if states[j] < entrance), None)
    minimum = min(states)
    maximum = max(states)
    checks = {
        "fixed_entrance_matches_saved": saved["start"] == entrance,
        "native_replay_has_486_states": len(states) == 486,
        "all_states_survive": minimum > 2,
        "exact_odd_source_count": weight == expected_weight,
        "endpoint_matches_claim": endpoint == 3842216467152293957969,
        "saved_endpoint_matches_replay": saved["end"] == endpoint,
        "saved_all_states_match_replay": saved["states"] == states,
        "saved_word_matches_replay": saved["word"] == word,
        "all_proper_states_at_least_entrance": all(v >= entrance for v in states[:-1]),
        "first_descent_exactly_485": first_descent == 485,
        "nonzero_error": error > 0,
        "descending_endpoint": endpoint < entrance,
        "exact_quality_gt_one_tenth": error**10 < entrance**9,
        "exact_automatic_quality_scale": determinant**10 * entrance <= denominator**10,
        "affine_coefficient_is_3_to_weight": coefficient == 3**weight,
        "affine_identity": denominator * endpoint == coefficient * entrance + numerator,
        "determinant_positive": determinant > 0,
        "rational_fixed_point_positive_below_entrance": 0 < root < entrance,
        "native_least_residue_equals_entrance": residue == entrance,
        "seed_parameter_matches_saved": saved["seed"] == seed,
        "seed_offset_one_reaches_entrance": ((3 * seed + 1) >> 1) == entrance,
        "seed_and_offset_flags": saved["offset"] == 1 and saved["a"] == 64 and saved["c"] == 139,
        "minimum_matches_saved": minimum == saved["minimum"],
        "maximum_matches_saved": maximum == saved["maximum"],
        "extremum_positions_match_saved": states.index(minimum) == saved["minimum_at"]
            and states.index(maximum) == saved["maximum_at"],
        "initial_63_odd_sources": parity[:63] == [1] * 63 and parity[63] == 0,
        "initial_run_endpoint": states[63] == 139 * 3**64 - 1,
    }
    with localcontext() as context:
        context.prec = 80
        decimal_x = Decimal(entrance)
        decimal_error = Decimal(error)
        precision = (decimal_x / decimal_error).ln() / Decimal(2).ln()
        quality = (decimal_x / decimal_error).ln() / decimal_x.ln()
        numeric = {
            "entrance_log2": str(decimal_x.ln() / Decimal(2).ln()),
            "endpoint_precision": str(precision),
            "endpoint_quality": str(quality),
            "root_approximation": str(Decimal(root.numerator) / Decimal(root.denominator)),
            "root_to_entrance_ratio": str(Decimal(root.numerator) /
                                          (Decimal(root.denominator) * decimal_x)),
        }
    receipt = {
        "status": "PASS" if all(checks.values()) else "FAIL",
        "reviewer": "/root/witness_verifier",
        "operation": "Independent replay of one fixed saved witness; no search",
        "dependency_scope": "Integer shortcut recurrence and exact integer inequalities only; no finite recovery envelope or basin premise",
        "source_sha256": sha256(input_bytes),
        "checker_sha256": sha256(Path(__file__).read_bytes()),
        "python": sys.version,
        "platform": platform.platform(),
        "checks": checks,
        "start": entrance, "end": endpoint, "length": length, "odd_sources": weight,
        "error": error, "error_to_tenth": error**10, "entrance_to_ninth": entrance**9,
        "first_descent": first_descent,
        "minimum": minimum, "minimum_at": states.index(minimum),
        "maximum": maximum, "maximum_at": states.index(maximum),
        "native_residue": residue, "affine_numerator": numerator,
        "determinant": determinant,
        "fixed_point_numerator": root.numerator, "fixed_point_denominator": root.denominator,
        "word_sha256": sha256(word.encode("ascii")),
        "states_sha256": sha256(json.dumps(states, separators=(",", ":")).encode("ascii")),
        "numeric_descriptions_only": numeric,
    }
    (directory / "verification.json").write_text(
        json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": receipt["status"], "checks": len(checks),
                      "failed": [key for key, value in checks.items() if not value],
                      "start": entrance, "end": endpoint, "u": weight,
                      "first_descent": first_descent, **numeric}, indent=2))
    if not all(checks.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
