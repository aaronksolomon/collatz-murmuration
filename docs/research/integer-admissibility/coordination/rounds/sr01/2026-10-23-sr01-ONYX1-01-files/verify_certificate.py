"""Independent saved-evidence verifier for the fixed SR01 ONYX1 certificate.

Authored by the noncoauthor coverage reviewer. This script imports no producer
code, generates no additional trajectory, and validates only the saved 192x65
certificate. All mathematical comparisons use exact integers or rationals.
"""

from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import sys


HERE = Path(__file__).resolve().parent
N, U = 65, 41
TEST_NAMES = (
    "descent", "repeat", "odd_budget", "product_lower",
    "product_upper", "suffix_envelope", "nonreturn",
)


def check(condition: bool, detail: str) -> None:
    if not condition:
        raise ValueError(detail)


def offset(word: list[int]) -> int:
    """Compute the integer translation numerator of a given branch word."""
    value = 0
    for place, bit in enumerate(word):
        if bit:
            value = 3 * value + (1 << place)
    return value


def first_matching(witnesses: list[dict]) -> dict | None:
    return witnesses[0] if witnesses else None


def verify_row(row: dict) -> None:
    m = row["minimum"]
    states = row["states"]
    check(type(m) is int and m > 1, "invalid candidate type/value")
    check(len(states) == N + 1, f"{m}: wrong state count")
    check(all(type(x) is int and x > 0 for x in states), f"{m}: nonpositive/noninteger state")
    check(states[0] == m, f"{m}: wrong initial state")
    word = row["bits"]
    check(type(word) is str and len(word) == N and set(word) <= {"0", "1"},
          f"{m}: invalid branch encoding")
    bits = [int(bit) for bit in word]
    for j, bit in enumerate(bits):
        check(bit == states[j] % 2, f"{m}: branch parity mismatch at {j}")
        check(2 * states[j + 1] == (1 + 2 * bit) * states[j] + bit,
              f"{m}: transition mismatch at {j}")

    counts = [sum(bits[:j]) for j in range(N + 1)]
    check(row["odd_count"] == counts[-1], f"{m}: wrong odd count")
    returns = [j for j in range(1, N + 1) if states[j] == m]
    check(row["return_times"] == returns, f"{m}: wrong return times")
    # gcd(65,41)=1 makes the full return/count conjunction force least period 65.
    accepted = states[N] == m and counts[N] == U
    check(type(row["accepted"]) is bool and row["accepted"] == accepted,
          f"{m}: acceptance mismatch")
    if accepted:
        check(returns == [N], f"{m}: inconsistent least period")

    expansion = Fraction(1 << N, 3**U)
    all_witnesses: dict[str, list[dict]] = {name: [] for name in TEST_NAMES}
    for j, x in enumerate(states):
        count = counts[j]
        remaining, missing = N - j, U - count
        feasible_budget = 0 <= missing <= remaining
        if j and x < m:
            all_witnesses["descent"].append({"step": j, "value": x})
        if 0 < j < N and x in states[:j]:
            all_witnesses["repeat"].append({
                "step": j, "earlier": states[:j].index(x), "value": x,
            })
        if not feasible_budget:
            all_witnesses["odd_budget"].append({
                "step": j, "odd_count": count, "remaining": remaining,
            })

        # Independent of the producer's running multiplicative accumulator:
        # x_j/m = (3^count/2^j) * product(1+1/(3*x_i)).
        partial = Fraction((1 << j) * x, (3**count) * m)
        if count <= U and (partial > expansion or (count < U and partial == expansion)):
            all_witnesses["product_lower"].append({
                "step": j, "odd_count": count,
                "numerator": partial.numerator, "denominator": partial.denominator,
            })

        source_prefix = states[:min(j + 1, N)]
        minimum_ok = min(states[:j + 1]) >= m
        distinct_ok = len(set(source_prefix)) == len(source_prefix)
        if minimum_ok and distinct_ok and feasible_budget:
            used = {states[i] for i in range(j) if bits[i]}
            check(len(used) == count, f"{m}: product guard allowed repeated odd source")
            check(all(value % 3 for value in used), f"{m}: non-unit odd source")
            # At least 2*(U+1) odd 3-units occur in this finite interval;
            # deleting at most U visited values leaves enough for any completion.
            available = [value for value in range(m, m + 6 * (U + 1))
                         if value % 2 and value % 3 and value not in used]
            check(len(available) >= missing, f"{m}: verifier completion bound too short")
            upper = partial
            for value in available[:missing]:
                upper *= 1 + Fraction(1, 3 * value)
            if upper < expansion:
                all_witnesses["product_upper"].append({
                    "step": j, "odd_count": count,
                    "numerator": upper.numerator, "denominator": upper.denominator,
                })

        if feasible_budget:
            # Build extremal branch words; do not take the producer's formula
            # for their numerators on trust.
            low = offset([1] * missing + [0] * (remaining - missing))
            high = offset([0] * (remaining - missing) + [1] * missing)
            check(low == 3**missing - 2**missing, f"{m}: lower suffix identity failed")
            check(high == (1 << (remaining - missing)) * low,
                  f"{m}: upper suffix identity failed")
            requested = (1 << remaining) * m - (3**missing) * x
            if requested < low or requested > high:
                all_witnesses["suffix_envelope"].append({
                    "step": j, "odd_count": count, "remaining": remaining,
                    "missing_odds": missing, "requested": requested,
                    "lower": low, "upper": high,
                    "side": "below" if requested < low else "above",
                })

    if states[N] != m:
        all_witnesses["nonreturn"].append({"step": N, "value": states[N]})
    first = {name: first_matching(all_witnesses[name]) for name in TEST_NAMES}
    check(row["first"] == first, f"{m}: incorrect first witness or nonfiring claim")
    earliest = min((w["step"] for w in first.values() if w is not None), default=None)
    check(row["earliest"] == earliest, f"{m}: incorrect earliest time")
    earliest_tests = [name for name in TEST_NAMES
                      if first[name] is not None and first[name]["step"] == earliest]
    check(row["earliest_tests"] == earliest_tests, f"{m}: incorrect earliest tests")
    check(set(row) == {"minimum", "states", "bits", "odd_count", "return_times",
                       "accepted", "first", "earliest", "earliest_tests"},
          f"{m}: unrecognized row schema")


def histogram(values: list[int]) -> dict[str, int]:
    return {str(key): value for key, value in sorted(Counter(values).items())}


def verify_summary(rows: list[dict], summary: dict) -> None:
    expected = {
        "status": "complete", "n": N, "u": U, "minimum_bound": 1152,
        "starts": len(rows), "transitions": len(rows) * N,
        "accepted": [row["minimum"] for row in rows if row["accepted"]],
        "final_return": [row["minimum"] for row in rows
                         if row["states"][-1] == row["minimum"]],
        "final_odd_count_41": [row["minimum"] for row in rows if row["odd_count"] == U],
        "first_witness_histograms": {
            name: histogram([row["first"][name]["step"] for row in rows
                             if row["first"][name] is not None])
            for name in TEST_NAMES
        },
        "test_nonfiring": {
            name: [row["minimum"] for row in rows if row["first"][name] is None]
            for name in TEST_NAMES
        },
        "earliest_histogram": histogram([row["earliest"] for row in rows]),
        "largest_earliest": max(row["earliest"] for row in rows),
        "largest_state": max(max(row["states"]) for row in rows),
    }
    check(set(summary) == set(expected) | {"elapsed_seconds"}, "unexpected summary schema")
    for key, value in expected.items():
        check(summary[key] == value, f"summary mismatch: {key}")
    check(type(summary["elapsed_seconds"]) in (int, float)
          and 0 <= summary["elapsed_seconds"] <= 60, "invalid reported run duration")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report-out", type=Path,
                        help="Optionally create a new JSON receipt; never overwrite an existing file")
    args = parser.parse_args()
    inputs = {name: (HERE / name).read_bytes() for name in (
        "prefix_certificate.py", "run.md", "traces.jsonl", "summary.json",
    )}
    rows = [json.loads(line) for line in inputs["traces.jsonl"].decode("utf-8").splitlines()]
    summary = json.loads(inputs["summary.json"])
    carrier = [m for m in range(2, 1153) if m % 4 == 3 and m % 3 != 0]
    check(len(carrier) == 192, "carrier cardinality failed")
    check([row["minimum"] for row in rows] == carrier, "missing, duplicated or unexpected start")
    sixth_power_gap = (1 << 390) - 3**246
    check(sixth_power_gap > 0, "AOP expansion sign failed")
    ceiling = 1 + Fraction(82 * 3**246, sixth_power_gap)
    check(ceiling <= 1153, "AOP ceiling does not establish m <= 1152")
    # Also establish the rounding is exact for the displayed real bound.
    check(ceiling > 1152, "advertised rounded AOP ceiling was not sharp for its formula")
    for index, row in enumerate(rows, 1):
        verify_row(row)
        if index % 32 == 0:
            print(f"VERIFIED {index}/192 saved traces", flush=True)
    verify_summary(rows, summary)
    check(not summary["accepted"], "target return present; exclusion cannot be certified")
    # A minimal negative control alters saved evidence only; it launches no orbit.
    changed = json.loads(json.dumps(rows[0]))
    changed["states"][1] += 2
    try:
        verify_row(changed)
    except ValueError:
        pass
    else:
        raise ValueError("tampered-transition control was not rejected")

    hashes = {name: hashlib.sha256(content).hexdigest() for name, content in inputs.items()}
    hashes["verify_certificate.py"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    report = {
        "status": "ACCEPT",
        "reviewer": "/root/coverage_review (independent noncoauthor reviewer)",
        "scope": "Saved 192-start, 65-transition certificate; no new trajectory search",
        "python": sys.version.split()[0],
        "sha256": hashes,
        "carrier_count": len(carrier),
        "verified_transitions": N * len(rows),
        "verified_candidate_witness_records": len(rows) * len(TEST_NAMES),
        "aop_bound_strictly_between": [1152, 1153],
        "accepted": summary["accepted"],
        "final_returns": summary["final_return"],
        "descent_nonfiring": summary["test_nonfiring"]["descent"],
        "suffix_envelope_nonfiring": summary["test_nonfiring"]["suffix_envelope"],
        "suffix_envelope_latest_first_witness": max(
            row["first"]["suffix_envelope"]["step"] for row in rows
        ),
        "combined_latest_first_witness": summary["largest_earliest"],
        "tampered_transition_control_rejected": True,
        "semantic_dispositions": {
            "carrier_and_aop_ceiling": "ACCEPT",
            "least_period_and_odd_count_predicate": "ACCEPT",
            "all_saved_transitions_and_first_witnesses": "ACCEPT",
            "suffix_envelope": "ACCEPT as necessary outer interval; parity legality discarded safely",
            "product_completion": "ACCEPT with producer minimum/distinct-source/budget guards",
            "first_witness_as_unique_cause": "RESTRICT: test witnesses overlap; no causal independence asserted",
            "new_generic_exclusion_theorem": "NOT REVIEWED / NOT IMPLIED",
            "producer_elapsed_time": "Recorded metadata range checked; runtime not independently measured",
        },
    }
    if args.report_out is not None:
        with args.report_out.open("x", encoding="utf-8") as handle:
            json.dump(report, handle, indent=2, sort_keys=True)
            handle.write("\n")
    print(json.dumps(report, indent=2, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
