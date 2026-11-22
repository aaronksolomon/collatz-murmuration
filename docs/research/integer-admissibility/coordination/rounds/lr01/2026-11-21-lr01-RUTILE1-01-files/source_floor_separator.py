"""One preregistered exact separator; no trajectories or parameter census."""

from fractions import Fraction
import json
from pathlib import Path


def correction(source: int) -> Fraction:
    return Fraction(3 * source + 1, 3 * source)


def exact(value: Fraction) -> dict:
    return {
        "numerator": str(value.numerator),
        "denominator": str(value.denominator),
        "display_float": float(value),
    }


def main() -> None:
    minimum = 80000
    floor_a = 191069
    floor_b = 2256663
    theta = Fraction(3**306, 2**485)
    required = (3 + theta) / (4 * theta)
    source_floor_bound = (
        correction(floor_b) ** 87
        * correction(floor_a) ** 73
        * correction(minimum) ** 146
    )
    zero_center_capacity = (
        Fraction(floor_b + 1, floor_b)
        * Fraction(8 * minimum + 4, 8 * minimum + 1) ** 179
    )
    comparisons = {
        "source_floor_bound_below_required": source_floor_bound < required,
        "required_below_zero_center_capacity": required < zero_center_capacity,
        "first_floor_count_power_inequality": 2**349 < 3**221,
        "second_floor_count_power_inequality": 2**241 < 3**153,
        "imported_minimum_floor_exceeds_3_power_6": Fraction(4 * 977, 5) > 3**6,
    }
    if not all(comparisons.values()):
        raise AssertionError(comparisons)
    evidence = {
        "row": [485, 306],
        "minimum_separator": minimum,
        "source_floors": [floor_b, floor_a, minimum],
        "disjoint_counts": [87, 73, 146],
        "source_floor_bound": exact(source_floor_bound),
        "required_correction": exact(required),
        "zero_center_capacity": exact(zero_center_capacity),
        "exact_comparisons": comparisons,
        "interpretation": (
            "Monotonicity excludes every m>=80000 using source floors. "
            "For m<=80000 the K=0 capacity remains above required correction. "
            "All positive-K firing of RU1.19 is therefore absorbed."
        ),
        "coverage": "One exact analytic separator; no native paths sampled.",
    }
    output = Path(__file__).with_name("source-floor-separator.json")
    output.write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "comparisons": comparisons,
        "displays": [float(source_floor_bound), float(required), float(zero_center_capacity)],
        "output": output.name,
    }), flush=True)


if __name__ == "__main__":
    main()
