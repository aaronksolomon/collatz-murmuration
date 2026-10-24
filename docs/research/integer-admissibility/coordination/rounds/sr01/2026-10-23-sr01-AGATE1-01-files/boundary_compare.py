"""Preregistered incoming-minimum tests on saved SR01 traces only."""

from __future__ import annotations

import csv
import json
import signal
from fractions import Fraction as Q
from pathlib import Path

BASE = Path(__file__).resolve().parent
N, U = 65, 41
TARGET = Q(2**N, 3**U)
MIN_E = {1: 2, 2: 3, 4: 2, 5: 3, 7: 4, 8: 5}


def allowed(m: int, e: int) -> bool:
    return e >= 2 and (2**e * m) % 3 == 1 and (2**e * m) % 9 != 1


def ordinal(value: int | None) -> int:
    return N + 1 if value is None else value


def occupied_product(m: int, states: list[int], bits: list[int], j: int) -> Q:
    used = {states[k] for k in range(j) if bits[k]}
    remaining = U - len(used)
    value = Q(2**j * states[j], 3**len(used) * m)
    candidate = m
    while remaining:
        if candidate % 2 and candidate % 3 and candidate not in used:
            value *= Q(3 * candidate + 1, 3 * candidate)
            remaining -= 1
        candidate += 1
    return value


def compare(record: dict) -> dict:
    m = record["m"]
    xs = record["states"]
    bits = [int(bit) for bit in record["word"]]
    first: dict[str, int | None] = {
        name: None for name in (
            "minimum", "repeated_source", "count_with_current_parity", "generic_hull",
            "upper_product", "topaz_prefix", "trailing_mod3", "trailing_mod9",
            "incoming_union", "baseline_onyx", "baseline_topaz",
        )
    }
    witnesses = {}
    in_carrier130 = 87 <= m <= 867
    if not in_carrier130:
        first["baseline_topaz"] = 0
    for j in range(N + 1):
        s = record["odd_counts"][j]
        length, weight = N - j, U - s
        minimum_ok = min(xs[:j + 1]) >= m
        distinct_ok = len(set(xs[:j])) == j
        count_ok = 0 <= weight <= length
        current_ok = count_ok
        if length:
            after = s + xs[j] % 2
            current_ok = after <= U <= after + length - 1
        prefix_ok = j in (0, N) or 2**j < 3**s
        residual = None
        generic_ok = mod3_ok = mod9_ok = union_ok = False
        intervals = []
        if count_ok:
            residual = 2**length * m - 3**weight * xs[j]
            low = 3**weight - 2**weight
            high = 2 ** (length - weight) * low
            generic_ok = low <= residual <= high
            hs = (1 if m % 3 == 1 else 2, MIN_E[m % 9] - 1)
            terminal = []
            for h in hs:
                observed_ok = all(bits[k] == 0 for k in range(max(0, N - h), j))
                if weight == 0:
                    ok = residual == 0
                elif length - weight < h:
                    ok = False
                else:
                    ok = low <= residual <= 2 ** (length - weight - h) * low
                terminal.append(observed_ok and ok)
            mod3_ok, mod9_ok = terminal
            if weight == 0:
                union_ok = residual == 0
            else:
                for e in range(2, length - weight + 2):
                    if allowed(m, e):
                        left = 3**weight - 3 * 2 ** (weight - 1) + 2 ** (length - e)
                        right = 2 ** (length - e - weight + 1) * low
                        intervals.append([e, left, right])
                union_ok = any(left <= residual <= right for _, left, right in intervals)
        upper_ok = True
        upper_value = None
        if minimum_ok and distinct_ok and count_ok:
            upper_value = occupied_product(m, xs, bits, j)
            upper_ok = upper_value >= TARGET
        conditions = {
            "minimum": minimum_ok,
            "repeated_source": distinct_ok,
            "count_with_current_parity": current_ok,
            "generic_hull": generic_ok,
            "upper_product": upper_ok,
            "topaz_prefix": prefix_ok,
            "trailing_mod3": mod3_ok,
            "trailing_mod9": mod9_ok,
            "incoming_union": union_ok,
        }
        baseline = minimum_ok and distinct_ok and current_ok and generic_ok and upper_ok
        conditions["baseline_onyx"] = baseline
        conditions["baseline_topaz"] = baseline and prefix_ok and in_carrier130
        for key, ok in conditions.items():
            if not ok and first[key] is None:
                first[key] = j
                if key in ("trailing_mod3", "trailing_mod9", "incoming_union"):
                    witnesses[key] = {
                        "j": j, "s_j": s, "x_j": xs[j], "L": length, "v": weight,
                        "R": residual, "allowed_intervals": intervals,
                        "baseline_at_same_prefix": baseline,
                        "in_current_carrier130": in_carrier130,
                        "upper_product": None if upper_value is None else
                            [upper_value.numerator, upper_value.denominator],
                    }
    return {"m": m, "in_carrier130": in_carrier130, "first": first, "witnesses": witnesses}


def main() -> None:
    signal.alarm(30)
    inputs = [json.loads(line) for line in (BASE / "prefixes.jsonl").read_text().splitlines()]
    if len(inputs) != 192:
        raise ValueError("Incomplete saved carrier")
    rows = []
    with (BASE / "boundary-witnesses.jsonl").open("x", encoding="utf-8") as output, (
        BASE / "boundary.log"
    ).open("x", encoding="utf-8") as log:
        for index, record in enumerate(inputs, 1):
            row = compare(record)
            output.write(json.dumps(row, separators=(",", ":")) + "\n")
            output.flush()
            rows.append(row)
            if index % 16 == 0:
                message = f"saved-data comparison {index}/192"
                print(message, flush=True)
                print(message, file=log, flush=True)
    reports = {}
    for label, population in (("original192", rows), ("target130", [r for r in rows if r["in_carrier130"]])):
        reports[label] = {
            "count": len(population),
            "latest_first_failure": {
                key: max((r["first"][key] for r in population if r["first"][key] is not None), default=None)
                for key in population[0]["first"]
            },
            "improvements_over_generic": {
                key: [r["m"] for r in population
                      if ordinal(r["first"][key]) < ordinal(r["first"]["generic_hull"])]
                for key in ("trailing_mod3", "trailing_mod9", "incoming_union")
            },
            "improvements_over_onyx_baseline": {
                key: [r["m"] for r in population
                      if ordinal(r["first"][key]) < ordinal(r["first"]["baseline_onyx"])]
                for key in ("trailing_mod3", "trailing_mod9", "incoming_union")
            },
            "improvements_over_topaz_baseline": {
                key: [r["m"] for r in population
                      if ordinal(r["first"][key]) < ordinal(r["first"]["baseline_topaz"])]
                for key in ("trailing_mod3", "trailing_mod9", "incoming_union")
            },
        }
    summary = {
        "status": "completed", "domain": "saved 192 traces, no new trajectories",
        "prefix_positions": 192 * 66, "comparisons": reports,
        "selected": [r for r in rows if r["m"] in (703, 1055, 671, 863)],
    }
    (BASE / "boundary-summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    with (BASE / "boundary-first-failures.csv").open("x", newline="") as stream:
        keys = list(rows[0]["first"])
        writer = csv.writer(stream)
        writer.writerow(["m", "in_carrier130"] + keys)
        for r in rows:
            writer.writerow([r["m"], r["in_carrier130"]] + [r["first"][k] for k in keys])
    print(json.dumps(reports, indent=2), flush=True)
    signal.alarm(0)


if __name__ == "__main__":
    main()
