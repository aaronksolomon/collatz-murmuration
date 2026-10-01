"""Exact, finite eligibility certificates; no slot or successor-sum search."""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from math import gcd, prod
from pathlib import Path
from time import monotonic

BASIN_FLOOR = 2**71
ODD_FLOOR = BASIN_FLOOR + 1
MIN_EXCURSIONS = 92


def fraction_pair(value: Fraction) -> list[int]:
    return [value.numerator, value.denominator]


def mechanical_numerator(u: int, z: int) -> int:
    return sum(3 ** (u - 1 - t) * 2 ** (t + t * z // u) for t in range(u))


def certificate(u: int, z: int) -> dict[str, object]:
    denominator = 2 ** (u + z) - 3**u
    numerator = mechanical_numerator(u, z)
    ceiling = Fraction(2 ** (z + 1) * numerator, denominator)
    row_demand = Fraction(2 ** (u + z), 3**u)
    slots = [ODD_FLOOR + 2 * i for i in range(u)]
    product_cap = prod((Fraction(3 * x + 1, 3 * x) for x in slots), start=Fraction(1))
    gates = {
        "excursion_rank": z < MIN_EXCURSIONS,
        "basin_ceiling_empty": ceiling <= ODD_FLOOR,
        "basin_J2_product_empty": product_cap < row_demand,
    }
    return {
        "u": u,
        "z": z,
        "n": u + z,
        "D": denominator,
        "P_mech": numerator,
        "M_upper": z,
        "B_upper": fraction_pair(ceiling),
        "odd_basin_floor": ODD_FLOOR,
        "rank_upper": z,
        "rank_required": MIN_EXCURSIONS,
        "product_slots": slots,
        "product_cap": fraction_pair(product_cap),
        "row_demand": fraction_pair(row_demand),
        "rejections": gates,
        "first_rejection": next((name for name, rejected in gates.items() if rejected), None),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    start = monotonic()
    rows = []
    inspected = 0
    with (args.output_dir / "rows.jsonl").open("x", encoding="utf-8") as stream:
        for u in range(5, 10):
            for z in range(1, u):
                inspected += 1
                if gcd(u, z) != 1 or 2 ** (u + z) - 3**u <= 1:
                    continue
                row = certificate(u, z)
                rows.append(row)
                stream.write(json.dumps(row, sort_keys=True) + "\n")
                stream.flush()
                print(f"u={u} z={z} first={row['first_rejection']}", flush=True)
    summary = {
        "status": "complete",
        "scope": "full-prior eligibility of RUNE9's registered small-row domain only",
        "inspected_pairs": inspected,
        "domain_rows": len(rows),
        "first_rank_rejections": sum(row["first_rejection"] == "excursion_rank" for row in rows),
        "independent_basin_ceiling_rejections": sum(row["rejections"]["basin_ceiling_empty"] for row in rows),
        "independent_basin_product_rejections": sum(row["rejections"]["basin_J2_product_empty"] for row in rows),
        "eligible_rows": sum(row["first_rejection"] is None for row in rows),
        "max_B_upper": max((row["B_upper"] for row in rows), key=lambda pair: Fraction(*pair)),
        "assignment_nodes": 0,
        "successor_moment_used": False,
        "elapsed_seconds": monotonic() - start,
    }
    (args.output_dir / "summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    print(json.dumps(summary, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
