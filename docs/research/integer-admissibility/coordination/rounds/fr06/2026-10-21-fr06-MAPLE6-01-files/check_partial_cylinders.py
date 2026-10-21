"""Three preregistered exact CRT checks; no trajectory or root enumeration."""

from __future__ import annotations

import json
import platform
from pathlib import Path


def partial_cylinder(incoming_twos: int, outgoing_ones: int) -> dict[str, int | bool]:
    ternary = 3**incoming_twos
    binary = 2 ** (outgoing_ones + 1)
    multiplier = pow(2, -outgoing_ones, ternary)
    least_weak = binary * multiplier - 1
    exact_multiplier = multiplier if multiplier % 2 else multiplier + ternary
    least_exact = binary * exact_multiplier - 1
    weak_modulus = binary * ternary
    exact_modulus = 2 * weak_modulus
    checks = (
        (2**outgoing_ones * multiplier) % ternary == 1,
        0 < least_weak < weak_modulus,
        (least_weak - 1) % ternary == 0,
        (least_weak + 1) % binary == 0,
        0 < least_exact < exact_modulus,
        (least_exact - 1) % ternary == 0,
        (least_exact + 1) % (2 * binary) == binary,
    )
    if not all(checks):
        raise ArithmeticError("CRT certificate consistency failure")
    return {
        "incoming_twos": incoming_twos,
        "outgoing_ones": outgoing_ones,
        "ternary_modulus": ternary,
        "binary_modulus_weak": binary,
        "least_multiplier_weak": multiplier,
        "least_source_weak": least_weak,
        "least_multiplier_exact": exact_multiplier,
        "least_source_exact": least_exact,
        "combined_modulus_weak": weak_modulus,
        "combined_modulus_exact": exact_modulus,
        "weak_below_2pow76": least_weak < 2**76,
        "exact_below_2pow76": least_exact < 2**76,
        "weak_below_2pow85": least_weak < 2**85,
        "exact_below_2pow85": least_exact < 2**85,
        "all_checks_passed": True,
    }


def main() -> None:
    destination = Path(__file__).resolve().parent
    stream_path = destination / "cylinder_check.jsonl"
    final_path = destination / "cylinder_check.json"
    if stream_path.exists() or final_path.exists():
        raise FileExistsError("Preserve existing evidence; no implicit rerun")
    rows: list[dict[str, int | bool]] = []
    with stream_path.open("x", encoding="utf-8") as stream:
        for incoming_twos, outgoing_ones in ((1, 1), (1, 2), (29, 47)):
            row = partial_cylinder(incoming_twos, outgoing_ones)
            stream.write(json.dumps(row, sort_keys=True) + "\n")
            stream.flush()
            rows.append(row)
            print(json.dumps(row, sort_keys=True), flush=True)
    if rows[0]["least_source_weak"] != 7 or rows[0]["least_source_exact"] != 19:
        raise ArithmeticError("First analytic control failed")
    if rows[1]["least_source_weak"] != 7 or rows[1]["least_source_exact"] != 7:
        raise ArithmeticError("Second analytic control failed")
    final_path.write_text(
        json.dumps(
            {"python": platform.python_version(), "status": "completed", "cases": rows},
            indent=2,
            sort_keys=True,
        ) + "\n",
        encoding="utf-8",
    )
    print("Completed all three preregistered cases.", flush=True)


if __name__ == "__main__":
    main()
