"""Independent verifier for the fixed AGATE1/01 SR01 evidence.

This verifier imports no producer code. It groups odd-accelerated transitions
and independently accumulates exact products at the actual integer states.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import signal
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path


def demand(statement: bool, message: str) -> None:
    if not statement:
        raise RuntimeError(message)


def valuation2(k: int) -> int:
    demand(k > 0, "valuation needs a positive integer")
    return (k & -k).bit_length() - 1


def odd_accelerated_states(start: int, limit: int) -> list[int]:
    demand(start % 2 == 1, "all carrier starts must be odd")
    states = [start]
    while len(states) <= limit:
        odd = states[-1]
        demand(odd % 2 == 1, "block entrance must be odd")
        expanded = 3 * odd + 1
        exponent = valuation2(expanded)
        for shift in range(1, exponent + 1):
            states.append(expanded >> shift)
            if len(states) == limit + 1:
                return states
    return states


def first(predicate: list[bool]) -> int | None:
    return next((j for j, value in enumerate(predicate) if value), None)


def pair(x: Q) -> list[int]:
    return [x.numerator, x.denominator]


def verify(base: Path) -> dict:
    signal.alarm(30)
    n, u, z = 65, 41, 24
    det = (1 << n) - 3**u
    ratio = Q(1 << n, 3**u)
    ceiling = 1 + 2 * u / (ratio**6 - 1)
    demand(1152 < ceiling < 1153, "strict carrier ceiling")
    expected = sorted([12 * k + r for k in range(96) for r in (7, 11)])
    rows = [json.loads(line) for line in (base / "prefixes.jsonl").read_text().splitlines()]
    summary = json.loads((base / "summary.json").read_text())
    demand([r["m"] for r in rows] == expected, "carrier completeness/order")
    failure_types = Counter()
    no_descent = []
    same_row = []
    max_first_product = 0
    overshoot_latest = 0
    strictly_first = []
    reconstructed = []
    for index, record in enumerate(rows, 1):
        m = record["m"]
        states = odd_accelerated_states(m, n)
        demand(states == record["states"], f"trace mismatch {m}")
        word = [x & 1 for x in states[:-1]]
        demand("".join(map(str, word)) == record["word"], f"word mismatch {m}")
        counts = [sum(word[:j]) for j in range(n + 1)]
        demand(counts == record["odd_counts"], f"counts mismatch {m}")
        products = [Q(1)]
        for x in states[:-1]:
            products.append(products[-1] * (1 + Q(1, 3 * x)) if x & 1 else products[-1])
        product_failure = [False]
        for j in range(1, n + 1):
            if counts[j] < u:
                product_failure.append(products[j] >= ratio)
            elif counts[j] == u:
                product_failure.append(products[j] != ratio)
            else:
                product_failure.append(False)
        fp = first(product_failure)
        fd = first([False] + [x < m for x in states[1:]])
        fb = first([counts[j] > u or j - counts[j] > z for j in range(n + 1)])
        early = first([False] + [states[j] == m for j in range(1, n)] + [False])
        demand(fp == record["first_product_budget_failure"], f"product failure index {m}")
        demand(fd == record["first_descent"], f"descent index {m}")
        demand(fb == record["first_parity_budget_failure"], f"parity index {m}")
        demand(early == record["first_early_return"], f"early return {m}")
        demand(record["endpoint"] == states[-1], f"endpoint {m}")
        demand(record["return_defect"] == states[-1] - m, f"return defect {m}")
        demand(record["odd_count"] == counts[-1], f"odd count {m}")
        demand(fp is not None and 1 <= fp <= 60, f"missing short certificate {m}")
        witness = record["product_failure_data"]
        demand(witness["j"] == fp and witness["s_j"] == counts[fp]
               and witness["x_j"] == states[fp], f"witness state {m}")
        demand(witness["left"] == 2**fp * 3 ** (u-counts[fp]) * states[fp]
               and witness["right"] == 2**n * m, f"witness arithmetic {m}")
        expected_relation = "strictly_less" if counts[fp] < u else "equal"
        demand(witness["requirement"] == expected_relation, f"witness relation {m}")
        if counts[fp] < u:
            demand(products[fp] > ratio, f"overshoot not strict {m}")
            failure_types["strict_overshoot_before_41_odds"] += 1
            overshoot_latest = max(overshoot_latest, fp)
        else:
            demand(products[fp] < ratio, f"undershoot not strict {m}")
            failure_types["undershoot_after_41_odds"] += 1
            demand(m in (703, 1055) and fp == 60, "unexpected exhausted-budget witness")
        max_first_product = max(max_first_product, fp)
        if fd is None:
            no_descent.append(m)
        if fp < (fd or n + 1) and fp < (fb or n + 1):
            strictly_first.append(m)
        accepted = (states[-1] == m and counts[-1] == u and
                    len(set(states[:-1])) == n and min(states[:-1]) == m)
        demand(record["target_accepted"] == accepted, f"acceptance predicate {m}")
        demand(not accepted, f"unexpected actual target {m}")
        if counts[-1] == u:
            # Independent direct summation from one positions, rather than
            # producer's iterated affine-coefficient recurrence.
            one_positions = [j for j, b in enumerate(word) if b]
            translation = sum(2**j * 3 ** (u - k - 1)
                              for k, j in enumerate(one_positions))
            fixed = Q(translation, det)
            defect = states[-1] - m
            demand(fixed - m == Q(2**n * defect, det), f"P2 offset {m}")
            demand(fixed.denominator == det // math.gcd(det, defect), f"P2 gcd {m}")
            demand(record["rho"] == translation, f"translation {m}")
            demand(record["same_row_fixed_point"] == pair(fixed), f"root {m}")
            demand(record["same_row_fixed_point_offset"] == pair(fixed - m), f"offset {m}")
            same_row.append(m)
        reconstructed.append((m, fd, fb, fp, counts[-1]))
        if index % 16 == 0:
            print(f"verified {index}/192 carrier records", flush=True)
    demand(failure_types == {"strict_overshoot_before_41_odds": 190,
                            "undershoot_after_41_odds": 2}, "mechanism counts")
    demand(summary["never_descended_within_65"] == no_descent == [703, 1055], "no-descent summary")
    demand(summary["product_budget_survivors"] == [], "product summary")
    demand(summary["product_strictly_first"] == strictly_first, "first-failure summary")
    demand(summary["parity_budget_survivors"] == same_row, "parity-survivor summary")
    demand([r["m"] for r in summary["same_row_itineraries"]] == same_row, "same-row summary")
    demand(summary["odd_count_distribution"] ==
           {str(k): v for k, v in sorted(Counter(t[-1] for t in reconstructed).items())},
           "odd-count distribution")
    demand(summary["accepted_targets"] == [], "target summary")
    for item in summary["checkpoints"]:
        j = item["j"]
        minimum = [t for t in reconstructed if t[1] is None or t[1] > j]
        min_parity = [t for t in minimum if t[2] is None or t[2] > j]
        all_three = [t for t in min_parity if t[3] > j]
        demand(item["minimum_survivors"] == len(minimum), f"minimum checkpoint {j}")
        demand(item["minimum_parity_survivors"] == len(min_parity), f"parity checkpoint {j}")
        demand(item["all_three_survivors"] == len(all_three), f"joint checkpoint {j}")
        demand(item["product_additional_rejections"] ==
               [t[0] for t in min_parity if t[3] <= j], f"gain checkpoint {j}")
    # Fixed rational control from explicit closed-form states.
    root = Q(3**u - 2**u, det)
    odd_states = [Q(3, 2)**t * (root + 1) - 1 for t in range(u)]
    even_states = [2 ** (z - j) * root for j in range(z)]
    control_states = odd_states + even_states + [root]
    control = summary["rational_control"]
    demand(pair(root) == control["root"], "control root")
    demand([pair(x) for x in control_states] == control["states"], "control states")
    demand(root.denominator == det, "control reduced denominator")
    demand(86 < root < 87, "control interval")
    demand(len(set(control_states[:-1])) == 65, "control least period")
    demand(min(control_states[:-1]) == root, "control minimum")
    demand(all(x.denominator % 2 == 1 and x.numerator % 2 == 1 for x in odd_states),
           "control odd parities")
    demand(all(x.denominator % 2 == 1 and x.numerator % 2 == 0 for x in even_states),
           "control even parities")
    demand(math.prod(1 + Q(1, 3) / x for x in odd_states) == ratio, "control product")
    demand(all(odd_states[t] >= root + 2 * t for t in range(u)), "control spacing")
    demand(min(odd_states[t + 1] - odd_states[t] for t in range(u - 1)) > 43,
           "control stronger spacing")
    demand((root.numerator * pow(root.denominator, -1, 12)) % 12 == 11, "control mod12")
    demand(2**11 - 1 > 1152 and det > 2**24 - 1, "control integer-entry obstruction")
    digest_names = ("prefix_compare.py", "prefixes.jsonl", "summary.json")
    result = {
        "status": "PASS", "reviewer": "/root/independent_review",
        "implementation": "odd-accelerated blocks plus direct Fraction products and closed-form rational states",
        "carrier_records": len(rows), "shortcut_steps": len(rows)*n,
        "fixed_controls": 1, "max_first_product_failure": max_first_product,
        "latest_overshoot_failure": overshoot_latest,
        "failure_mechanisms": dict(failure_types), "no_descent_starts": no_descent,
        "same_row_itinerary_count": len(same_row), "product_strictly_first_count": len(strictly_first),
        "control_root": pair(root), "control_reduced_denominator": root.denominator,
        "sha256": {name: hashlib.sha256((base/name).read_bytes()).hexdigest() for name in digest_names},
    }
    signal.alarm(0)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("artifact_dir", type=Path)
    parser.add_argument("--output", type=Path, default=Path("/tmp/sr01_agate_verification.json"))
    args = parser.parse_args()
    outcome = verify(args.artifact_dir)
    args.output.write_text(json.dumps(outcome, indent=2) + "\n")
    print(json.dumps(outcome, indent=2), flush=True)
