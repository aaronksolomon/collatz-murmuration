"""Exact fixed arithmetic for RUTILE1's conditional correction capacity."""
from __future__ import annotations

from fractions import Fraction
from pathlib import Path
import json
import math
import platform
import sys


def log_fraction(value: Fraction) -> float:
    return math.log(value.numerator) - math.log(value.denominator)


def f2(state: int | Fraction) -> Fraction:
    return (state + 1) / (state + Fraction(1, 2))


def one_stratum(minimum: int) -> dict[str, object]:
    theta = Fraction(3**306, 2**485)
    required = (3 + theta) / (4 * theta)
    boundary = Fraction(2256664, 2256663)
    cutoff = Fraction(4 * minimum - 1, 3)
    base = Fraction(8 * minimum + 4, 8 * minimum + 1)
    first_low = minimum + (7 - minimum) % 12
    maximum_k = min(153, max(0, math.ceil((cutoff - first_low) / 12)))
    capacities: list[Fraction] = []
    capacity = boundary * base**179
    for count in range(maximum_k + 1):
        capacities.append(capacity)
        if count < maximum_k:
            capacity *= f2(first_low + 12 * count) / base
    passing = [count for count, value in enumerate(capacities) if value >= required]
    forced_pairs = 306 - math.ceil(485 / 2)
    pair_bound = (
        Fraction(3 * minimum + 1, 3 * minimum) ** (306 - 2 * forced_pairs)
        * Fraction(9 * minimum + 5, 9 * minimum) ** forced_pairs
    )
    least = passing[0] if passing else None
    return {
        "minimum": minimum,
        "status": "conditional stratum, no native witness supplied",
        "cutoff": str(cutoff),
        "first_low_7_mod_12": first_low,
        "base": str(base),
        "boundary_upper": str(boundary),
        "maximum_k": maximum_k,
        "checked_k_count": maximum_k + 1,
        "least_k_not_rejected_by_capacity": least,
        "capacity_before_least_less_than_required": (
            capacities[least - 1] < required if least is not None and least > 0 else None
        ),
        "capacity_at_least_ge_required": (
            capacities[least] >= required if least is not None else False
        ),
        "max_capacity_ge_required": max(capacities) >= required,
        "max_capacity_less_than_R5": max(capacities) < pair_bound,
        "log_required_display": log_fraction(required),
        "log_capacity_k0_display": log_fraction(capacities[0]),
        "log_capacity_max_display": log_fraction(max(capacities)),
        "log_R5_display": log_fraction(pair_bound),
        "capacity_at_least_exact": str(capacities[least]) if least is not None else None,
        "required_exact": str(required),
    }


def main() -> None:
    out = Path(__file__).with_name("correction-capacity.jsonl")
    print(json.dumps({"python": sys.version, "platform": platform.platform(),
                      "kind": "fixed exact capacity checks"}), flush=True)
    with out.open("w", encoding="utf-8") as stream:
        for minimum in (90007, 94007, 96007):
            record = one_stratum(minimum)
            stream.write(json.dumps(record, sort_keys=True) + "\n")
            stream.flush()
            print(json.dumps({key: value for key, value in record.items()
                              if not key.endswith("_exact")}), flush=True)
    print(json.dumps({"completed_strata": 3, "artifact": str(out)}), flush=True)


if __name__ == "__main__":
    main()

