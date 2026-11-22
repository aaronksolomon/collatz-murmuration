"""Fixed consumer of CHERT1 CH1.18; no channel or trajectory enumeration."""

from fractions import Fraction
import json
from math import log1p
from pathlib import Path


def correction(source: int) -> Fraction:
    return Fraction(3 * source + 1, 3 * source)


def exact(value: Fraction) -> dict:
    return {
        "numerator": str(value.numerator),
        "denominator": str(value.denominator),
        "display_float": float(value),
        "display_log": log1p(float(value - 1)),
    }


def main() -> None:
    floor_a, floor_b = 191069, 2256663
    low_threshold, high_threshold = 2**17, 2**20
    pairs = [
        (8191, 12), (20479, 10), (24575, 10), (26623, 10),
        (29695, 9), (32767, 9), (33791, 9), (35839, 9), (41983, 8),
    ]
    run_product = Fraction(1)
    for start, length in pairs:
        run_product *= 1 + (1 - Fraction(2, 3) ** length) / start
    base = (
        correction(floor_b) ** 87
        * correction(low_threshold) ** 124
        * correction(high_threshold) ** 9
        * run_product
    )
    strengthened = (
        correction(floor_b) ** 87
        * correction(floor_a) ** 73
        * correction(low_threshold) ** 51
        * correction(high_threshold) ** 9
        * run_product
    )
    theta = Fraction(3**306, 2**485)
    required = (3 + theta) / (4 * theta)
    comparisons = {
        "nine_group_source_cost_is_95": sum(length + 1 for _, length in pairs) == 95,
        "source_floor_replacement_identity": strengthened == base * (
            correction(floor_a) / correction(low_threshold)
        ) ** 73,
        "thirteen_percent_certificate": strengthened - 1 < Fraction(87, 100) * (
            required - 1
        ) / required,
    }
    if not all(comparisons.values()):
        raise AssertionError(comparisons)
    evidence = {
        "source_work_blob": "c19219c9ce6275f2b4c0ea295e7e692f59dfa68d",
        "row": [485, 306],
        "floors": {"M_A": floor_a, "M_B": floor_b},
        "thresholds": {"T": low_threshold, "H": high_threshold},
        "nine_packet_representatives": pairs,
        "U": exact(base),
        "U_star": exact(strengthened),
        "required_correction": exact(required),
        "exact_comparisons": comparisons,
        "certified_mass_fraction": {"numerator": 13, "denominator": 100},
        "scope": (
            "Direct fixed arithmetic consumer of CHERT1 packet coverage and "
            "nine-group maximization, with both imported finite source floors. "
            "No new packet enumeration, target witness or exclusion."
        ),
    }
    output = Path(__file__).with_name("reset-mass-consumer.json")
    output.write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "comparisons": comparisons,
        "display_log_U_star": evidence["U_star"]["display_log"],
        "display_log_required": evidence["required_correction"]["display_log"],
        "output": output.name,
    }), flush=True)


if __name__ == "__main__":
    main()
