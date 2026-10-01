"""Independently validate the saved panel using directed MPFR, not probe imports."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter
from fractions import Fraction
from math import gcd, prod
from pathlib import Path

import gmpy2 as g

X = 2**71 + 1
SCALE = 2**192


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def rounded(direction, function):
    context = g.get_context().copy()
    context.precision = 512
    context.round = direction
    with g.context(context):
        return function()


def log_ratio(numerator: int, denominator: int = 1):
    return tuple(rounded(mode, lambda: g.log(g.mpfr(numerator) / denominator)) for mode in (g.RoundDown, g.RoundUp))


def rational(value: Fraction, direction):
    return rounded(direction, lambda: g.mpfr(g.mpq(value.numerator, value.denominator)))


def progression(a: int, d: int, m: int) -> tuple[Fraction, Fraction]:
    # Separately expanded sums of the integrals of 1, (di+t), and (di+t)^2.
    linear = Fraction(d * m * (m - 1), 6) + Fraction(m, 18)
    quadratic = Fraction(d * d * m * (m - 1) * (2 * m - 1), 18) + Fraction(d * m * (m - 1), 18) + Fraction(m, 81)
    low = Fraction(m, 3 * a) - linear / a**2
    return low, low + quadratic / a**3


def enclosed(stored: list[int], independent: tuple, label: str) -> None:
    low = rational(Fraction(stored[0], SCALE), g.RoundDown)
    high = rational(Fraction(stored[1], SCALE), g.RoundUp)
    require(low <= independent[0] <= independent[1] <= high, f"bad enclosure: {label}")


def classify(demand: list[int], cap: list[int]) -> str:
    if demand[0] >= cap[1]:
        return "above_upper_bound"
    if demand[1] <= cap[0]:
        return "below_lower_bound"
    return "unresolved_interval"


def verify_fixtures() -> int:
    # Small fixed fixtures check the polynomial envelope against exact finite products.
    fixtures = [(1, 2, 1), (7, 2, 4), (7, 6, 3), (X + 2, 6, 5)]
    for a, d, m in fixtures:
        exact = prod((Fraction(3 * (a + d * i) + 1, 3 * (a + d * i)) for i in range(m)), start=Fraction(1))
        true = log_ratio(exact.numerator, exact.denominator)
        low, high = progression(a, d, m)
        require(rational(low, g.RoundUp) < true[0] < true[1] < rational(high, g.RoundDown), "fixture")
    return len(fixtures)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("results_dir", type=Path)
    args = parser.parse_args()
    source = Path(__file__).resolve().parents[1] / "inputs.json"
    inputs = json.loads(source.read_text())
    catalog = Path(inputs["catalog_path"])
    require(hashlib.sha256(catalog.read_bytes()).hexdigest() == inputs["catalog_sha256"], "catalog changed")
    expected = [
        {"row_type": r["row_type"], **{k: int(r[k]) for k in ("k", "j", "n", "u")}}
        for r in csv.DictReader(catalog.open())
        if 10**10 <= int(r["u"]) <= 10**18
    ]
    require(inputs["u_min"] == 10**10 and inputs["u_max"] == 10**18, "wrong input range")
    require(inputs["rows"] == expected and len(expected) == 74, "input coverage")
    require(len({(r["n"], r["u"]) for r in expected}) == 74, "duplicate input")
    rows = [json.loads(line) for line in (args.results_dir / "rows.jsonl").read_text().splitlines()]
    require(len(rows) == 74, "saved coverage")
    ln2, ln3 = log_ratio(2), log_ratio(3)
    lam_low = rounded(g.RoundDown, lambda: ln3[0] / ln2[1])
    lam_high = rounded(g.RoundUp, lambda: ln3[1] / ln2[0])
    for input_row, row in zip(expected, rows, strict=True):
        require(all(row[k] == v for k, v in input_row.items()), "metadata mismatch")
        n, u, z = row["n"], row["u"], row["z"]
        require(z == n - u and 0 < z < u and gcd(u, z) == 1, "row mismatch")
        require(row["odd_floor"] == X and row["dyadic_bits"] == 192 and X >= 6 * u, "scale mismatch")
        demand = (
            rounded(g.RoundDown, lambda: n * ln2[0] + (-u) * ln3[1]),
            rounded(g.RoundUp, lambda: n * ln2[1] + (-u) * ln3[0]),
        )
        epsilon = (
            rounded(g.RoundDown, lambda: n + (-u) * lam_high),
            rounded(g.RoundUp, lambda: n + (-u) * lam_low),
        )
        enclosed(row["log_demand"], demand, "demand")
        enclosed(row["epsilon"], epsilon, "epsilon")
        odd = progression(X, 2, u)
        p, q = progression(X + 2, 6, (u + 1) // 2), progression(X + 4, 6, u // 2)
        for name, interval in (("distinct_odd_J2", odd), ("three_free_J2", (p[0] + q[0], p[1] + q[1]))):
            enclosed(
                row["log_caps"][name], (rational(interval[0], g.RoundDown), rational(interval[1], g.RoundUp)), name
            )
        a, b = log_ratio(X + 3 * z, X), log_ratio(X + 6 * (u - z), X)
        envelope = (
            rounded(g.RoundDown, lambda: g.mpfr(2) / X + a[0] / 9 + b[0] / 27),
            rounded(g.RoundUp, lambda: g.mpfr(2) / X + a[1] / 9 + b[1] / 27),
        )
        enclosed(row["log_caps"]["AOP_R15_cycle"], envelope, "R15")
        require(set(row["comparisons"]) == set(row["log_caps"]), "comparison keys")
        for name, cap in row["log_caps"].items():
            require(row["comparisons"][name] == classify(row["log_demand"], cap), "wrong cap decision")
        if row["log_demand"][1] <= 0:
            first = "nonpositive_D"
        elif row["log_demand"][0] <= 0:
            first = "unresolved_demand_sign"
        elif u <= 137_500_000_000:
            first = "CB_R11_odd_period"
        elif n <= 217_900_000_000:
            first = "CB_R11_total_period"
        elif row["epsilon"][0] >= SCALE:
            first = "AOP_R4_closest_row"
        elif row["epsilon"][1] >= SCALE:
            first = "unresolved_closest_row"
        else:
            first = next(
                (
                    k
                    for k in ("distinct_odd_J2", "three_free_J2", "AOP_R15_cycle")
                    if row["comparisons"][k] == "above_upper_bound"
                ),
                None,
            )
        require(row["first_rejection"] == first, "first rejection mismatch")
        disposition = (
            ("unresolved_interval" if first.startswith("unresolved") else "rejected")
            if first
            else (
                "unresolved_interval"
                if "unresolved_interval" in row["comparisons"].values()
                else "not_rejected_by_named_scalar_gates"
            )
        )
        require(row["disposition"] == disposition, "disposition mismatch")
    fixture_count = verify_fixtures()
    summary = json.loads((args.results_dir / "summary.json").read_text())
    require(summary["dispositions"] == dict(Counter(r["disposition"] for r in rows)), "summary dispositions")
    require(summary["first_rejections"] == dict(Counter(r["first_rejection"] or "none" for r in rows)), "summary gates")
    accepted = [r for r in rows if r["disposition"] == "not_rejected_by_named_scalar_gates"]
    first = {k: accepted[0][k] for k in ("n", "u", "z")} if accepted else None
    require(summary["first_not_rejected"] == first, "first row mismatch")
    require(summary["status"] == "complete" and summary["catalog_rows"] == 74, "summary coverage")
    require(summary["dyadic_bits"] == 192 and summary["states_enumerated"] == 0, "summary limits")
    require(summary["successor_moment_used"] is False, "moment selection")
    shortlist = list(csv.DictReader((args.results_dir / "shortlist.csv").open()))
    require([(int(r["n"]), int(r["u"])) for r in shortlist] == [(r["n"], r["u"]) for r in accepted], "shortlist")
    require([int(r["z"]) for r in shortlist] == [r["z"] for r in accepted], "shortlist z")
    require(all(r["scope"] == "named_scalar_gates_only" for r in shortlist), "shortlist scope")
    status = json.loads((args.results_dir / "process_status.json").read_text())
    require(status == {"status": "finished", "exit_code": 0}, "process did not complete")
    print(
        json.dumps(
            {
                "status": "accepted",
                "verified_rows": len(rows),
                "fixtures": fixture_count,
                "method": "independent MPFR512 intervals, integer coverage, finite product controls",
            }
        )
    )


if __name__ == "__main__":
    main()
