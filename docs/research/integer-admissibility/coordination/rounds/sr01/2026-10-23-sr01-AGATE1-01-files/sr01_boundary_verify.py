"""Independent saved-data verification of the AGATE1 incoming-boundary delta."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import signal
from fractions import Fraction as Q
from pathlib import Path


def demand(value: bool, description: str) -> None:
    if not value:
        raise RuntimeError(description)


def pos_numerator(positions: list[int]) -> int:
    return sum(2**position * 3 ** (len(positions)-ordinal-1)
               for ordinal, position in enumerate(positions))


def prefix_row(trace: dict) -> dict:
    m = trace["m"]
    xs = trace["states"]
    bits = [x & 1 for x in xs[:-1]]
    counters = [sum(bits[:j]) for j in range(66)]
    table = {1: (2, 4), 2: (1, 3), 4: (0, 2), 5: (3, 5), 7: (0, 4), 8: (1, 5)}
    residue = m % 9
    legal_e = lambda e: e >= 2 and e % 6 in table[residue]
    first_e = min(e for e in range(2, 8) if legal_e(e))
    h_mod3 = 1 if m % 3 == 1 else 2
    h_mod9 = first_e - 1
    names = [
        "minimum", "repeated_source", "count_with_current_parity", "generic_hull",
        "upper_product", "topaz_prefix", "trailing_mod3", "trailing_mod9",
        "incoming_union", "baseline_onyx", "baseline_topaz",
    ]
    first = dict.fromkeys(names)
    witnesses = {}
    in130 = m in {12*k+r for k in range(7, 72) for r in (7, 11)}
    products = [Q(1)]
    for x in xs[:-1]:
        products.append(products[-1] * (1 + Q(1, 3*x)) if x & 1 else products[-1])
    for j in range(66):
        L, v = 65-j, 41-counters[j]
        minimum = all(x >= m for x in xs[:j+1])
        source_distinct = all(xs[k] not in xs[:k] for k in range(j))
        count = 0 <= v <= L
        if L:
            current_count = 0 <= v-(xs[j]&1) <= L-1
        else:
            current_count = count
        topaz = j == 0 or j == 65 or (1 << j) < 3**counters[j]
        residual = None
        generic = terminal3 = terminal9 = union = False
        intervals = []
        if count:
            residual = (1 << L)*m - 3**v*xs[j]
            generic_low = pos_numerator(list(range(v)))
            generic_high = pos_numerator(list(range(L-v, L)))
            generic = generic_low <= residual <= generic_high
            terminals = []
            for h in (h_mod3, h_mod9):
                observed_zero_bits = not any(bits[max(0, 65-h):j])
                if v == 0:
                    attainable_hull = residual == 0
                elif v+h > L:
                    attainable_hull = False
                else:
                    high = pos_numerator(list(range(L-h-v, L-h)))
                    attainable_hull = generic_low <= residual <= high
                terminals.append(observed_zero_bits and attainable_hull)
            terminal3, terminal9 = terminals
            if v == 0:
                union = residual == 0
            else:
                for e in range(2, L-v+2):
                    if not legal_e(e):
                        continue
                    q = L-e
                    smallest = pos_numerator(list(range(v-1)) + [q])
                    largest = pos_numerator(list(range(q-v+1, q+1)))
                    intervals.append([e, smallest, largest])
                union = any(lo <= residual <= hi for _, lo, hi in intervals)
        upper = None
        upper_ok = True
        if minimum and source_distinct and count:
            used = {xs[k] for k in range(j) if bits[k]}
            demand(len(used) == counters[j], f"guard failure at {m},{j}")
            # This finite arithmetic sequence contains at least v unused
            # odd three-units; it generates no trajectory or word.
            candidates = [m+2*k for k in range(3*41+1)
                          if (m+2*k) % 3 and m+2*k not in used]
            demand(len(candidates) >= v, "insufficient envelope candidates")
            upper = products[j] * math.prod(1+Q(1, 3*b) for b in candidates[:v])
            upper_ok = upper >= Q(2**65, 3**41)
        checks = {
            "minimum": minimum, "repeated_source": source_distinct,
            "count_with_current_parity": current_count, "generic_hull": generic,
            "upper_product": upper_ok, "topaz_prefix": topaz,
            "trailing_mod3": terminal3, "trailing_mod9": terminal9,
            "incoming_union": union,
        }
        baseline = minimum and source_distinct and current_count and generic and upper_ok
        checks["baseline_onyx"] = baseline
        checks["baseline_topaz"] = baseline and topaz and in130
        for name in names:
            if not checks[name] and first[name] is None:
                first[name] = j
                if name in ("trailing_mod3", "trailing_mod9", "incoming_union"):
                    witnesses[name] = {
                        "j": j, "s_j": counters[j], "x_j": xs[j], "L": L, "v": v,
                        "R": residual, "allowed_intervals": intervals,
                        "baseline_at_same_prefix": baseline,
                        "in_current_carrier130": in130,
                        "upper_product": None if upper is None else
                            [upper.numerator, upper.denominator],
                    }
    return {"m": m, "in_carrier130": in130, "first": first, "witnesses": witnesses}


def run(base: Path) -> dict:
    signal.alarm(30)
    expected_table = {1: [2, 4], 2: [1, 3], 4: [0, 2],
                      5: [3, 5], 7: [0, 4], 8: [1, 5]}
    for residue, expected in expected_table.items():
        actual = [e for e in range(6) if pow(2, e, 9)*residue % 3 == 1
                  and pow(2, e, 9)*residue % 9 != 1]
        demand(actual == expected, f"mod9 exponent table {residue}")
    traces = [json.loads(line) for line in (base/"prefixes.jsonl").read_text().splitlines()]
    saved = [json.loads(line) for line in (base/"boundary-witnesses.jsonl").read_text().splitlines()]
    summary = json.loads((base/"boundary-summary.json").read_text())
    expected_carrier = sorted(12*k+r for k in range(96) for r in (7, 11))
    demand([t["m"] for t in traces] == expected_carrier, "input carrier")
    demand([t["m"] for t in saved] == expected_carrier, "output carrier")
    checked = []
    for number, (trace, stored) in enumerate(zip(traces, saved), 1):
        actual = prefix_row(trace)
        demand(actual == stored, f"complete boundary record mismatch for {trace['m']}")
        checked.append(actual)
        if number % 16 == 0:
            print(f"verified saved boundary records {number}/192", flush=True)
    reports = {}
    infinity = lambda k: 66 if k is None else k
    for label, population in (("original192", checked),
                              ("target130", [r for r in checked if r["in_carrier130"]])):
        report = {
            "count": len(population),
            "latest_first_failure": {
                key: max((r["first"][key] for r in population
                          if r["first"][key] is not None), default=None)
                for key in population[0]["first"]
            }
        }
        for source, output in (("generic_hull", "improvements_over_generic"),
                               ("baseline_onyx", "improvements_over_onyx_baseline"),
                               ("baseline_topaz", "improvements_over_topaz_baseline")):
            report[output] = {
                key: [r["m"] for r in population
                      if infinity(r["first"][key]) < infinity(r["first"][source])]
                for key in ("trailing_mod3", "trailing_mod9", "incoming_union")
            }
        reports[label] = report
    demand(reports == summary["comparisons"], "aggregate comparison mismatch")
    demand(summary["selected"] == [r for r in checked if r["m"] in (703, 1055, 671, 863)],
           "selected witness mismatch")
    demand(summary["prefix_positions"] == 192*66, "position count")
    # Fixed supplied ten-step witness, checked without generating a trajectory.
    tail = [3440, 1720, 860, 430, 215, 323, 485, 728, 364, 182, 91]
    tail_bits = [int(x & 1) for x in tail[:-1]]
    demand("".join(map(str, tail_bits)) == "0000111000", "native-tail word")
    demand(all(2*b == (1+2*(a&1))*a+(a&1) for a, b in zip(tail, tail[1:])),
           "native-tail prescribed recurrence")
    demand(min(tail) == 91 and all(x % 3 for x in tail), "native-tail occupancy")
    demand(pos_numerator([4, 5, 6]) == 2**10*91-3**3*3440 == 304,
           "native-tail numerator")
    demand(3**3-3*2**2+2**6 == 79 and 2**4*(3**3-2**3) == 304,
           "e4 band")
    demand(3**3-3*2**2+2**8 == 271 and 2**6*(3**3-2**3) == 1216,
           "e2 band")
    demand(271 <= 304 <= 1216 and (304-256)//3 == 16,
           "overlap and rejected exact e2 spectrum")
    names = ("boundary_compare.py", "boundary-witnesses.jsonl", "boundary-summary.json",
             "prefixes.jsonl")
    result = {
        "status": "PASS", "reviewer": "/root/independent_review",
        "scope": "saved traces only; no trajectory generation or word enumeration",
        "record_count": 192, "prefix_positions": 12672,
        "fixed_native_tail_control": {
            "states": tail, "word": "0000111000", "rho": 304,
            "actual_terminal_exponent": 4, "ambiguous_hull_exponents": [2, 4],
            "e2_required_two_one_numerator": 16,
            "full_cycle_prefix_attachment_claimed": False,
        },
        "exponent_table_verified": expected_table,
        "comparisons": reports,
        "sha256": {name: hashlib.sha256((base/name).read_bytes()).hexdigest() for name in names},
    }
    signal.alarm(0)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("artifact_dir", type=Path)
    parser.add_argument("--output", type=Path, default=Path("/tmp/sr01_boundary_verification.json"))
    args = parser.parse_args()
    result = run(args.artifact_dir)
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2), flush=True)
