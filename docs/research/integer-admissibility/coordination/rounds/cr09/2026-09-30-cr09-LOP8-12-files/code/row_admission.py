"""Finite catalog preflight with exact rational bounds and no state enumeration."""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from math import gcd
from pathlib import Path

from collatz.cycle_bounds import atanh_log_bounds

BITS = 192
SCALE = 1 << BITS
FLOOR = 2**71 + 1


def near_log_bounds(value: Fraction, terms: int = 16) -> tuple[Fraction, Fraction]:
    if not 1 <= value <= Fraction(101, 100):
        raise ValueError("near-one logarithm outside registered range")
    t = (value - 1) / (value + 1)
    partial = 2 * sum(t ** (2 * k + 1) / (2 * k + 1) for k in range(terms))
    tail = 2 * t ** (2 * terms + 1) / ((2 * terms + 1) * (1 - t * t))
    return partial, partial + tail


def progression_bounds(a: int, d: int, count: int) -> tuple[Fraction, Fraction]:
    if a <= 0 or d < 0 or count < 0:
        raise ValueError("invalid progression")
    first = d * count * (count - 1) // 2
    second = d * d * count * (count - 1) * (2 * count - 1) // 6
    lower = Fraction(count, 3 * a) - Fraction(6 * first + count, 18 * a * a)
    upper = lower + Fraction(27 * second + 9 * first + count, 81 * a**3)
    return lower, upper


def encode(bounds: tuple[Fraction, Fraction]) -> list[int]:
    lower, upper = bounds
    if lower > upper:
        raise ArithmeticError("reversed interval")
    return [
        lower.numerator * SCALE // lower.denominator,
        -((-upper.numerator * SCALE) // upper.denominator),
    ]


def compare(demand: list[int], cap: list[int]) -> str:
    if demand[0] >= cap[1]:
        return "above_upper_bound"
    if demand[1] <= cap[0]:
        return "below_lower_bound"
    return "unresolved_interval"


def estimate(bounds: list[int]) -> str:
    with localcontext() as context:
        context.prec = 20
        return f"{Decimal(bounds[0] + bounds[1]) / Decimal(2 * SCALE):.12E}"


def earliest_rejection(n: int, u: int, demand: list[int], epsilon: list[int], comparisons: dict) -> str | None:
    if demand[1] <= 0:
        first_rejection = "nonpositive_D"
    elif demand[0] <= 0:
        first_rejection = "unresolved_demand_sign"
    elif u <= 137_500_000_000:
        first_rejection = "CB_R11_odd_period"
    elif n <= 217_900_000_000:
        first_rejection = "CB_R11_total_period"
    elif epsilon[0] >= SCALE:
        first_rejection = "AOP_R4_closest_row"
    elif epsilon[1] >= SCALE:
        first_rejection = "unresolved_closest_row"
    else:
        first_rejection = next(
            (key for key, value in comparisons.items() if value == "above_upper_bound"),
            None,
        )
    return first_rejection


def row_certificate(row: dict, ln2: tuple, ln3: tuple) -> dict:
    n, u = row["n"], row["u"]
    z = n - u
    if not 10**10 <= u <= 10**18:
        raise ValueError("row outside preregistered range")
    demand = encode((n * ln2[0] - u * ln3[1], n * ln2[1] - u * ln3[0]))
    odd = encode(progression_bounds(FLOOR, 2, u))
    first = progression_bounds(FLOOR + 2, 6, (u + 1) // 2)
    second = progression_bounds(FLOOR + 4, 6, u // 2)
    three_free = encode((first[0] + second[0], first[1] + second[1]))
    if not 0 < z < u or gcd(u, z) != 1:
        raise ValueError("invalid catalog strip/coprimality")
    if FLOOR < 6 * u:
        raise ValueError("R15 hypothesis unavailable")
    a = near_log_bounds(1 + Fraction(3 * z, FLOOR))
    b = near_log_bounds(1 + Fraction(6 * (u - z), FLOOR))
    r15 = encode(tuple(Fraction(2, FLOOR) + a[k] / 9 + b[k] / 27 for k in (0, 1)))
    comparisons = {
        "distinct_odd_J2": compare(demand, odd),
        "three_free_J2": compare(demand, three_free),
        "AOP_R15_cycle": compare(demand, r15),
    }
    epsilon = encode((Fraction(n) - u * ln3[1] / ln2[0], Fraction(n) - u * ln3[0] / ln2[1]))
    first_rejection = earliest_rejection(n, u, demand, epsilon, comparisons)
    if first_rejection is None:
        disposition = (
            "unresolved_interval"
            if "unresolved_interval" in comparisons.values()
            else "not_rejected_by_named_scalar_gates"
        )
    else:
        disposition = "unresolved_interval" if first_rejection.startswith("unresolved") else "rejected"
    return {
        **row,
        "z": z,
        "odd_floor": FLOOR,
        "dyadic_bits": BITS,
        "log_demand": demand,
        "epsilon": epsilon,
        "log_caps": {"distinct_odd_J2": odd, "three_free_J2": three_free, "AOP_R15_cycle": r15},
        "comparisons": comparisons,
        "first_rejection": first_rejection,
        "disposition": disposition,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    rows = json.loads(args.input.read_text())["rows"]
    if len(rows) != 74 or len({(r["n"], r["u"]) for r in rows}) != 74:
        raise ValueError("unexpected input count/duplicate")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    ln2, ln3 = atanh_log_bounds(2, 128), atanh_log_bounds(3, 128)
    saved = []
    with (args.output_dir / "rows.jsonl").open("x") as stream:
        for row in rows:
            result = row_certificate(row, ln2, ln3)
            saved.append(result)
            stream.write(json.dumps(result, sort_keys=True) + "\n")
            stream.flush()
            print(f"row {len(saved)}/74 n={row['n']} u={row['u']} {result['disposition']}", flush=True)
    admitted = [r for r in saved if r["disposition"] == "not_rejected_by_named_scalar_gates"]
    with (args.output_dir / "shortlist.csv").open("x") as stream:
        writer = csv.writer(stream)
        writer.writerow(["n", "u", "z", "log_demand_estimate", "R15_cap_estimate", "scope"])
        for row in admitted:
            writer.writerow(
                [
                    row["n"],
                    row["u"],
                    row["z"],
                    estimate(row["log_demand"]),
                    estimate(row["log_caps"]["AOP_R15_cycle"]),
                    "named_scalar_gates_only",
                ]
            )
    summary = {
        "status": "complete",
        "catalog_rows": len(rows),
        "dyadic_bits": BITS,
        "dispositions": dict(Counter(r["disposition"] for r in saved)),
        "first_rejections": dict(Counter(r["first_rejection"] or "none" for r in saved)),
        "first_not_rejected": {k: admitted[0][k] for k in ("n", "u", "z")} if admitted else None,
        "scope": "fixed catalog subset; named scalar gates only; no J2 witness or skeleton",
        "states_enumerated": 0,
        "successor_moment_used": False,
    }
    (args.output_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary), flush=True)


if __name__ == "__main__":
    main()
