"""Refine the same three conditional strata with proved residue/chain guards."""
from __future__ import annotations

from fractions import Fraction
from pathlib import Path
import json

from correction_capacity import f2, log_fraction, one_stratum


def refined_stratum(minimum: int) -> dict[str, object]:
    old = one_stratum(minimum)
    theta = Fraction(3**306, 2**485)
    required = (3 + theta) / (4 * theta)
    boundary = Fraction(2256664, 2256663)
    cutoff = Fraction(4 * minimum - 1, 3)
    base = Fraction(8 * minimum + 4, 8 * minimum + 1)
    allowed: list[int] = []
    candidate = minimum
    while len(allowed) < 130 and candidate < cutoff:
        if candidate % 48 in (7, 31, 43):
            allowed.append(candidate)
        candidate += 1
    capacity = boundary * base**179
    capacities = [capacity]
    for source in allowed:
        capacity *= f2(source) / base
        capacities.append(capacity)
    passing = [k for k, value in enumerate(capacities) if value >= required]
    least = passing[0] if passing else None
    previous_max = boundary * base**179
    first_old = minimum + (7 - minimum) % 12
    for count in range(153):
        previous_max *= f2(first_old + 12 * count) / base
    return {
        "minimum": minimum,
        "population_status": (
            "excluded by canonical-root/arrival-height corollary"
            if minimum >= 95414 else "conditional; native feasibility unproved"
        ),
        "maximum_k": len(allowed),
        "checked_k_count": len(capacities),
        "allowed_residues_mod_48": [7, 31, 43],
        "first_allowed": allowed[0],
        "last_allowed": allowed[-1],
        "least_k_not_rejected_by_capacity": least,
        "strict_rejection_at_previous_k": (
            capacities[least - 1] < required if least is not None and least else None
        ),
        "max_capacity_ge_required": max(capacities) >= required,
        "refined_max_less_than_previous_max": (
            max(capacities) < previous_max
        ),
        "log_required_display": log_fraction(required),
        "log_capacity_max_display": log_fraction(max(capacities)),
        "log_R5_display": old["log_R5_display"],
        "capacity_at_least_exact": str(capacities[least]) if least is not None else None,
        "required_exact": str(required),
    }


def main() -> None:
    out = Path(__file__).with_name("correction-capacity-refined.jsonl")
    with out.open("w", encoding="utf-8") as stream:
        for minimum in (90007, 94007, 96007):
            record = refined_stratum(minimum)
            stream.write(json.dumps(record, sort_keys=True) + "\n")
            stream.flush()
            print(json.dumps({k: v for k, v in record.items()
                              if not k.endswith("_exact")}), flush=True)
    print(json.dumps({"completed_strata": 3, "artifact": str(out)}), flush=True)


if __name__ == "__main__":
    main()

