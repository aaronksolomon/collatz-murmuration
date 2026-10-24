"""Evaluate MAPLE7's fixed-domain conditional exit bounds exactly.

This file evaluates formulas; it searches no Collatz trajectories or words.
"""
from __future__ import annotations

import csv
import json
import sys
from fractions import Fraction
from math import comb
from pathlib import Path

A = 414_308_493
B = 2_274_365_983
D = A + B
W_LOWER = Fraction(145_839_979, 9520)
RATIO = Fraction(50, 51)


def minimum_run(length: int) -> int:
    return max(1, (2 * length - 29 + 2) // 3)


def calculate(length: int, height: int) -> dict[str, int | Fraction]:
    r_min = minimum_run(length)
    multiplicity = 2 ** max(0, height + 4 - r_min)
    words = comb(23, length - 1)
    inverse_height = Fraction(1, 2**height)
    selected_prefix = (
        RATIO * (A * W_LOWER - D * inverse_height * multiplicity * words)
        / (A + D)
    )
    forced_a = (
        RATIO * (A * W_LOWER - D * inverse_height * words) / (D + 2 * A)
    )
    combined = (
        RATIO * (A * W_LOWER - (B + A * multiplicity) * inverse_height * words)
        / (A + D)
    )
    prior_expression = RATIO * (A * 15319 - 8 * D * words) / (A + D)
    return {
        "ell": length,
        "h": height,
        "J": 75,
        "r_min": r_min,
        "M": multiplicity,
        "C_B": words,
        "selected_prefix": selected_prefix,
        "forced_a": forced_a,
        "combined_candidate": combined,
        "prior_expression": prior_expression,
        "best": max(selected_prefix, forced_a, combined, prior_expression),
    }


def main() -> None:
    output_dir = Path(__file__).resolve().parent
    all_rows: list[dict[str, int | Fraction]] = []
    summary: list[dict[str, object]] = []
    print(f"Interpreter: {sys.version.split()[0]}; fixed domain: 190 rows", flush=True)
    with (output_dir / "bounds.csv").open("w", encoding="utf-8", newline="") as handle:
        fields = list(calculate(6, 0))
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        handle.flush()
        for length in range(6, 25):
            rows = []
            for height in range(10):
                row = calculate(length, height)
                writer.writerow({key: str(value) for key, value in row.items()})
                handle.flush()
                rows.append(row)
                all_rows.append(row)
            positives = [int(row["h"]) for row in rows if row["best"] > 0]
            minimum = min(row["best"] for row in rows)
            uniform = max(Fraction(0), minimum)
            item = {
                "ell": length,
                "first_positive_height": min(positives) if positives else None,
                "positive_heights": positives,
                "uniform_strict_threshold": str(uniform),
                "uniform_floor": uniform.numerator // uniform.denominator,
                "worst_height": int(min(rows, key=lambda row: row["best"])["h"]),
                "uniform_without_combination": str(
                    max(Fraction(0), min(
                        max(row["selected_prefix"], row["forced_a"], row["prior_expression"])
                        for row in rows
                    ))
                ),
            }
            summary.append(item)
            print(
                f"ell={length}: complete; first_positive_h={item['first_positive_height']}; "
                f"uniform_floor={item['uniform_floor']}",
                flush=True,
            )
    payload = {
        "status": "completed",
        "rows": len(all_rows),
        "domain": {"ell": [6, 24], "h": [0, 9], "J": 75},
        "positive_rows": sum(row["best"] > 0 for row in all_rows),
        "nonpositive_rows": sum(row["best"] <= 0 for row in all_rows),
        "source_scope": "Exact rational evaluation of conditional analytic bounds only",
        "combined_charge_review": "candidate; proof review recorded in owning work",
        "summary": summary,
    }
    (output_dir / "summary.json").write_text(
        json.dumps(payload, indent=2) + "\n", encoding="utf-8"
    )
    print(
        f"Completed {len(all_rows)} rows; positive={payload['positive_rows']}; "
        f"nonpositive={payload['nonpositive_rows']}",
        flush=True,
    )


if __name__ == "__main__":
    main()
