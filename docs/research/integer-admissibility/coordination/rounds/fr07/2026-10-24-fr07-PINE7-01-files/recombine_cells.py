#!/usr/bin/env python3
"""Exact formula recombination of saved, independently checked CF uppers.

No source enumeration, continued-fraction calculation, or new panel is run.
"""
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
SOURCE_HASH = "31a7a7b6f55c49d2e3a2d0cb086e66c803dfe95f3a8bc2b4bbdce01625bb4919"
data = (HERE / "adjacent-runs.jsonl").read_bytes()
assert sha256(data).hexdigest() == SOURCE_HASH
rows = [json.loads(line) for line in data.splitlines()]
expected = {(ell, h, pair) for ell in range(6, 22)
            for h in range(10) for pair in ("AA", "AB", "BA")}
values = {(row["ell"], row["h"], row["pair"]): row["greedy_upper"]
          for row in rows}
assert len(rows) == len(values) == 480 and set(values) == expected
assert all(isinstance(v, int) and v >= 0 for v in values.values())

def exact(value):
    value = Fraction(value)
    return {"numerator": value.numerator, "denominator": value.denominator}

F = Fraction(145839979, 17)
alpha = Fraction(3**53, 2**84)
a, b = 414308493, 2274365983
d = a + b
assert 3*a + 15*b + 38*d == 137528045312
assert a < 2*a < b < d

results = []
for ell in range(6, 22):
    weighted_pair_sums = {
        pair: sum((Fraction(values[ell, h, pair], 2**h)
                   for h in range(10)), Fraction(0))
        for pair in ("AA", "AB", "BA")}
    charge_before_no_ba = (53*weighted_pair_sums["AA"]
                          + 38*weighted_pair_sums["AB"]
                          + 38*weighted_pair_sums["BA"])
    charge = charge_before_no_ba
    if ell == 20:
        charge -= 38*weighted_pair_sums["BA"]
    lower = (F-charge)/(1+alpha)
    results.append({
        "ell": ell,
        "weighted_pair_sums": {k: exact(v) for k, v in weighted_pair_sums.items()},
        "charge_before_no_ba": exact(charge_before_no_ba),
        "no_ba20_applied": ell == 20,
        "charge": exact(charge),
        "strict_exit_weight_lower": exact(lower),
        "strict_integer_lower": lower.numerator//lower.denominator,
    })

def unpack(value):
    return Fraction(value["numerator"], value["denominator"])

mixed_min = min(results, key=lambda row: unpack(row["strict_exit_weight_lower"]))
drift_lower = Fraction(50, 51)*(a*F-d*560*253)/(a+d)
case_bounds = {
    "1-5": F/2,
    "6-21": unpack(mixed_min["strict_exit_weight_lower"]),
    "22-24": drift_lower,
    "25-31": F/8,
    "32-40": F,
}
report = {
    "scope": "Saved main greedy_upper fields only; no new panel or enumeration",
    "source_sha256": SOURCE_HASH,
    "source_records": len(rows),
    "cell_counts": {"width_a": 3, "width_b": 15, "width_a_plus_b": 38},
    "pattern_cell_caps": {"AA": 53, "AB": 38, "BA": 38},
    "no_ba20_source_blob": "eecf8525cef356e16273afd98414cdf54068a1e1",
    "trim_mass_strict_lower": exact(F),
    "alpha_A": exact(alpha),
    "lengths": results,
    "mixed_minimum_length": mixed_min["ell"],
    "mixed_minimum_lower": mixed_min["strict_exit_weight_lower"],
    "all_length_case_strict_lowers": {k: exact(v) for k, v in case_bounds.items()},
    "all_length_case_integer_lowers": {k: v.numerator//v.denominator for k, v in case_bounds.items()},
    "uniform_strict_lower_1000000_verified": all(v > 1000000 for v in case_bounds.values()),
    "review_status": "Author formula evaluation; separate independent receipt required",
}
assert report["uniform_strict_lower_1000000_verified"]
(HERE / "cell-recombination.json").write_text(json.dumps(report, indent=2)+"\n")
print(json.dumps({"records": len(rows), "mixed_minimum_length": mixed_min["ell"],
                  "mixed_minimum_integer_lower": mixed_min["strict_integer_lower"],
                  "case_integer_lowers": report["all_length_case_integer_lowers"]}))
