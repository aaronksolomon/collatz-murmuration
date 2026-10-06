"""Independently check saved integer certificates, without importing the probe."""

from __future__ import annotations

import argparse
import json
from math import gcd, prod
from pathlib import Path


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("results_dir", type=Path)
    args = parser.parse_args()
    rows = [json.loads(line) for line in (args.results_dir / "rows.jsonl").read_text().splitlines()]
    expected = {(u, z) for u in range(5, 10) for z in range(1, u) if gcd(u, z) == 1 and 2 ** (u + z) > 3**u + 1}
    require(len(rows) == len(expected), "wrong certificate count")
    require({(r["u"], r["z"]) for r in rows} == expected, "wrong domain")
    for row in rows:
        u, z = row["u"], row["z"]
        require(row["n"] == u + z, "length mismatch")
        require(row["rank_required"] == 92, "rank requirement mismatch")
        a = [((t + 1) * z) // u - (t * z) // u for t in range(u)]
        exponent = numerator = 0
        for t, step in enumerate(a):
            numerator += 3 ** (u - 1 - t) * 2**exponent
            exponent += 1 + step
        denominator = 2**exponent - 3**u
        require(numerator == row["P_mech"] and denominator == row["D"], "row mismatch")
        require(numerator <= 4**u - 3**u, "geometric envelope fails")
        require(row["M_upper"] == row["rank_upper"] == z < 92, "rank/height mismatch")
        b_num, b_den = row["B_upper"]
        require(b_num * denominator == b_den * 2 ** (z + 1) * numerator, "ceiling mismatch")
        require(b_num < b_den * 2**27, "uniform ceiling fails")
        require(row["odd_basin_floor"] == 2**71 + 1, "floor mismatch")
        require(b_num < b_den * row["odd_basin_floor"], "nonempty basin interval")
        values = row["product_slots"]
        require(values == [2**71 + 1 + 2 * i for i in range(u)], "wrong extremal slots")
        cap_num, cap_den = prod(3 * x + 1 for x in values), prod(3 * x for x in values)
        saved_num, saved_den = row["product_cap"]
        require(cap_num * saved_den == cap_den * saved_num, "product cap mismatch")
        require(cap_num * 3**u < cap_den * 2 ** (u + z), "product non-rejection")
        require(row["row_demand"] == [2 ** (u + z), 3**u], "demand mismatch")
        require(
            set(row["rejections"])
            == {"excursion_rank", "basin_ceiling_empty", "basin_J2_product_empty"},
            "wrong rejection keys",
        )
        require(
            row["first_rejection"] == "excursion_rank"
            and all(value is True for value in row["rejections"].values()),
            "classification mismatch",
        )
    summary = json.loads((args.results_dir / "summary.json").read_text())
    require(summary["status"] == "complete" and summary["domain_rows"] == len(rows), "summary mismatch")
    require(summary["inspected_pairs"] == sum(range(4, 9)) == 30, "pair coverage mismatch")
    max_num, max_den = summary["max_B_upper"]
    require(max_den > 0, "invalid maximum denominator")
    comparisons = [max_num * r["B_upper"][1] - max_den * r["B_upper"][0] for r in rows]
    require(min(comparisons) == 0, "maximum ceiling mismatch")
    for key in (
        "first_rank_rejections",
        "independent_basin_ceiling_rejections",
        "independent_basin_product_rejections",
    ):
        require(summary[key] == len(rows), f"wrong {key}")
    require(summary["eligible_rows"] == summary["assignment_nodes"] == 0, "unsupported survivor/search")
    require(summary["successor_moment_used"] is False, "moment selection")
    print(json.dumps({
        "verified_rows": len(rows),
        "status": "accepted",
        "method": "independent integer cross-products and coverage",
    }))


if __name__ == "__main__":
    main()
