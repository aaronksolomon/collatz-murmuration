"""Check saved splice certificates and small binary fixtures without probe imports."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from fractions import Fraction
from math import gcd
from pathlib import Path


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def fixtures() -> int:
    checked = 0
    for block in ((0, 1), (1, 0, 1), (0, 0, 1)):
        for defect in ((1,), (0, 1), (1, 1, 0)):
            for copies in (2, 3):
                word = block * copies + defect
                u, z = len(word), sum(word)
                if gcd(u, z) != 1:
                    continue
                prefix = [sum(word[:j]) for j in range(u)]
                root = min(range(u), key=lambda j: Fraction(j * z, u) - prefix[j])
                rotated = word[root:] + word[:root]
                heights = [(j * z) // u - sum(rotated[:j]) for j in range(u + 1)]
                require(min(heights) == 0 and max(heights) <= 2 * (len(block) + len(defect)), "height fixture")
                for k in range(1, u):
                    factors = {tuple(word[(j + t) % u] for t in range(k)) for j in range(u)}
                    require(len(factors) <= len(block) + len(defect) + k - 1, "factor fixture")
                checked += 1
    return checked


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("results_dir", type=Path)
    args = parser.parse_args()
    base = Path(__file__).resolve().parents[1]
    inputs = json.loads((base / "splice-inputs.json").read_text())
    catalog = Path("data/convergents_log2_3.csv")
    require(hashlib.sha256(catalog.read_bytes()).hexdigest() == inputs["catalog_sha256"], "catalog hash")
    expected = [
        {"ell": int(r["u"]), "s": int(r["n"]) - int(r["u"]), "catalog_k": int(r["k"])}
        for r in csv.DictReader(catalog.open())
        if r["row_type"] == "convergent" and int(r["u"]) <= 10**6 and 0 < int(r["n"]) - int(r["u"]) < int(r["u"])
    ]
    require(inputs["blocks"] == expected and len(expected) == 12, "block coverage")
    scalar_path = base / "results/rows.jsonl"
    require(hashlib.sha256(scalar_path.read_bytes()).hexdigest() == inputs["scalar_rows_sha256"], "scalar hash")
    scalar = [json.loads(line) for line in scalar_path.read_text().splitlines()]
    first = next(r for r in scalar if r["disposition"] == "not_rejected_by_named_scalar_gates")
    target = inputs["target"]
    require(target == {k: first[k] for k in ("n", "u", "z", "log_demand", "dyadic_bits")}, "target")
    u, z = target["u"], target["z"]
    e = Fraction(target["log_demand"][0], 2 ** target["dyadic_bits"])
    bound = Fraction(u * (e.numerator + e.denominator), 3 * e.numerator)
    ceil_bound = (bound.numerator + bound.denominator - 1) // bound.denominator
    bits = (ceil_bound - 1).bit_length()
    rows = [json.loads(line) for line in (args.results_dir / "rows.jsonl").read_text().splitlines()]
    require(len(rows) == 12, "saved coverage")
    intervals = 0
    for row, block in zip(rows, expected, strict=True):
        require(all(row[k] == v for k, v in block.items()), "block metadata")
        ell, s = block["ell"], block["s"]
        require(row["b"] == bits and Fraction(*row["mechanical_upper"]) == bound, "mechanical bound")
        lo, hi = row["minimum_rejected_copies"], row["maximum_feasible_copies"]
        require(lo >= 2 and 3 * lo * ell > 2 * u + 3 * ell + bits - 1, "lower threshold")
        require(lo == 2 or 3 * (lo - 1) * ell <= 2 * u + 3 * ell + bits - 1, "minimality")
        require(hi == min((u - 1) // ell, z // s, (u - z) // (ell - s)), "maximum repetition")
        if lo <= hi:
            intervals += 1
            require(row["status"] == "certified_R29_interval", "status")
            require(row["repetition_counts_excluded"] == hi - lo + 1, "interval count")
            for key, m in (("lower_endpoint", lo), ("upper_endpoint", hi)):
                c, t = u - m * ell, z - m * s
                h, k = 2 * (c + ell), 2 * (c + ell) + bits
                expected_end = {
                    "copies": m,
                    "c": c,
                    "t": t,
                    "height_upper": h,
                    "radius": k,
                    "factor_upper": ell + c + k - 1,
                    "factor_deficit": u - (ell + c + k - 1),
                }
                require(row[key] == expected_end, "endpoint arithmetic")
                require(c > 0 and 0 <= t <= c and 1 <= k < u and ell + c + k - 1 < u, "R29 criterion")
        else:
            require(row["status"] == "bound_does_not_fire" and row["repetition_counts_excluded"] == 0, "nonfire")
    summary = json.loads((args.results_dir / "summary.json").read_text())
    require(summary["status"] == "complete" and summary["families"] == 12, "summary coverage")
    require(summary["certified_intervals"] == intervals and summary["b"] == bits, "summary values")
    require(summary["words_enumerated"] == summary["states_enumerated"] == 0, "enumeration")
    require(
        json.loads((args.results_dir / "process_status.json").read_text()) == {"status": "finished", "exit_code": 0},
        "worker",
    )
    print(
        json.dumps(
            {
                "status": "accepted",
                "families": 12,
                "certified_intervals": intervals,
                "small_binary_fixtures": fixtures(),
                "method": "independent integer endpoints and direct fixture words",
            }
        )
    )


if __name__ == "__main__":
    main()
