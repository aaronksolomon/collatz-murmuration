#!/usr/bin/env python3
"""Independent verification of the frozen OAK7/02 twelve-source certificate.

No producer import, new root, extra source, or longer native prefix is used.
Fractions reconstruct each exact clock and a two-progression minimization
reconstructs the least source. Corruptions are in-memory record tests only.
"""

from collections import Counter
from copy import deepcopy
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import platform
import resource
import signal
import sys
import time


BASE = Path(__file__).resolve().parent
INPUTS = {
    "head.json": "fbae0b84f62e153e73d7861c15ab49be295aa7a2689ab52eb7de8bb3a6228c41",
    "sources.jsonl": "85fda6f72076fd30415063846e17b5ce0dfa874be3f84beef8772c4cacd165bf",
    "summary.json": "ee15546bcae6d6e36a17cdd69e86e46ccda3e5ae7ffdd1dfa6db07bd95a3912c",
}
PRODUCER_PIN = "27350f22ef02b2bc1e7a9e333d1adfa8f96789df8c1c6272ae1e19eae2e59a4a"
N, U, Z = 217976794617, 137528045312, 80448749305
ROOT = (1 << 73) - 1
SOURCE_COUNT = 12
MAX_INDEX = 39624
B_STAR = Fraction(21218888209, 10)
COUNTS = {"phase_tests": 0, "native_edge_evaluations": 0,
          "saved_edge_comparisons": 0, "corruption_controls_rejected": 0}
RECEIPT = {}
START = time.monotonic()


class CheckFailure(Exception):
    pass


def require(condition, message):
    if not condition:
        raise CheckFailure(message)


def same(actual, expected, label):
    require(type(actual) is type(expected) and actual == expected,
            "mismatch: " + label)


def edge_budget(counter):
    COUNTS[counter] += 1
    require(COUNTS["native_edge_evaluations"] +
            COUNTS["saved_edge_comparisons"] <= 400, "edge-work cap")


def v2(value):
    require(type(value) is int and value > 0, "positive integer for valuation")
    return (value & -value).bit_length() - 1


def native_prefix(entrance, length):
    require(length in (4, 35), "undeclared native horizon")
    require(entrance > 0 and entrance % 2 == 1, "positive odd entrance")
    states, exponents = [entrance], []
    for _ in range(length):
        edge_budget("native_edge_evaluations")
        numerator = 3 * states[-1] + 1
        exponent = v2(numerator)
        successor = numerator >> exponent
        require(exponent >= 1 and successor > 0 and successor % 2 == 1,
                "native odd-edge identity")
        states.append(successor)
        exponents.append(exponent)
    return states, exponents


def compare_edges(states, exponents, expected_states, expected_exponents, label):
    require(type(states) is list and type(exponents) is list,
            label + ": list fields")
    same(len(states), len(expected_states), label + ": state count")
    same(len(exponents), len(expected_exponents), label + ": exponent count")
    same(states[0], expected_states[0], label + ": entrance")
    for j, exponent in enumerate(expected_exponents):
        edge_budget("saved_edge_comparisons")
        same(exponents[j], exponent, label + ": exponent " + str(j))
        same(states[j + 1], expected_states[j + 1], label + ": successor " + str(j))


def check_head(record):
    states, exponents = native_prefix(ROOT, 35)
    require(exponents == [1] * 35, "finite all-one head")
    for j, state in enumerate(states):
        same(state, (3 ** j) * (1 << (73 - j)) - 1,
             "head closed-form state " + str(j))
        height = (j * Z) // U
        multiplier = Fraction(3 ** j, 1 << j)
        clock = Fraction(state, 1) / multiplier - ROOT
        same(clock, Fraction(1, 1) - Fraction(2, 3) ** j,
             "head exact clock " + str(j))
        require(height >= 0 and 0 <= clock < 1, "head height/clock")
        if j:
            require(state > ROOT and clock > 0, "head root floor")
            require(65 * j - 41 * j > 0, "observed S127 prefix inequality")
    first_support = next(j for j in range(1, 36) if (j * Z) // U > 0)
    expected_scalars = {
        "root": ROOT, "head_end_index": 34, "head_total_exponent": 34,
        "boundary_next_exponent": 1, "S129_first_shift": v2(7153 * ROOT + 1568693),
        "S129_first_support": first_support, "finite_head_only": True,
    }
    same(set(record), set(expected_scalars) | {"head_exponents", "states_through_guard"},
         "head schema")
    require(first_support == 2 and expected_scalars["S129_first_shift"] == 2,
            "S129 r=2, shift=2")
    for key, expected in expected_scalars.items():
        same(record[key], expected, "head." + key)
    same(record["head_exponents"], [1] * 34, "head.exponents")
    compare_edges(record["states_through_guard"],
                  record["head_exponents"] + [record["boundary_next_exponent"]],
                  states, exponents, "head")


def compare_source(record, expected, label):
    same(set(record), set(expected), label + ": schema")
    # Check the original entrance before looking at any edge; a source mutation
    # is rejected without evaluating a trajectory from the changed integer.
    same(record["source"], expected["source"], label + ": least source")
    for key in expected:
        if key not in ("native_states", "native_exponents", "source"):
            same(record[key], expected[key], label + ": " + key)
    compare_edges(record["native_states"], record["native_exponents"],
                  expected["native_states"], expected["native_exponents"], label)


def reconstruct_sources(records):
    previous_index, previous_clock = 30000, Fraction(4096, 1)
    expected_records = []
    for ordinal in range(1, SOURCE_COUNT + 1):
        index = None
        for trial in range(previous_index + 800, previous_index + 803):
            COUNTS["phase_tests"] += 1
            require(COUNTS["phase_tests"] <= 36 and trial <= MAX_INDEX,
                    "phase-domain cap")
            if 0 < (trial * Z) % U < U - Z:
                index = trial
                break
        require(index is not None, "three-position flat-phase witness")
        mechanical_surplus, phase = divmod(index * Z, U)
        position = index + mechanical_surplus
        multiplier = Fraction(3 ** index, 1 << position)
        require(1 < multiplier < 2, "source multiplier bounds")
        threshold = multiplier * (ROOT + previous_clock + 4)
        threshold_floor = threshold.numerator // threshold.denominator
        # X=27 mod32, 3 does not divide X, is exactly 59 or91 mod96.
        candidates = [residue + 96 * ((threshold_floor - residue) // 96 + 1)
                      for residue in (59, 91)]
        source = min(candidates)
        require(source > threshold and source % 32 == 27 and source % 3 != 0,
                "least-source arithmetic")
        for residue, candidate in zip((59, 91), candidates):
            require(candidate > threshold and candidate - 96 <= threshold and
                    candidate % 96 == residue, "progression minimum")
        clock = Fraction(source, 1) / multiplier - ROOT
        increment = clock - previous_clock
        require(4 < increment < 68 and 4096 < clock < B_STAR,
                "exact source-clock bounds")
        states, exponents = native_prefix(source, 4)
        require(exponents[:3] == [1, 2, 1] and states[2] % 4 == 3,
                "original packet and true reset marker")
        partial_exponent, heights = 0, []
        prior_local_clock, prior_multiplier = None, None
        for j, state in enumerate(states):
            if j:
                partial_exponent += exponents[j - 1]
            height = index + j + ((index + j) * Z) // U - position - partial_exponent
            heights.append(height)
            local_multiplier = multiplier * Fraction(3 ** j, 1 << partial_exponent)
            local_clock = Fraction(state, 1) / local_multiplier - ROOT
            require(state % 2 == 1 and state % 3 != 0 and state > 0,
                    "source-window ordinary states")
            require(0 < local_clock < B_STAR, "source-window root-clock range")
            if j:
                same(local_clock - prior_local_clock, Fraction(1, 3) / prior_multiplier,
                     "native-window clock increment")
            prior_local_clock, prior_multiplier = local_clock, local_multiplier
        k = (source - 27) // 32
        same(exponents[3], 1 + v2(81 * k + 71), "fourth exponent formula")
        same(heights[3], 0, "third height")
        same(heights[4], 2 - exponents[3], "fourth height formula")
        require(heights[:3] == [0, 0, 0], "flat selected packet")
        require((81 * source + 85) == states[4] * (1 << (exponents[3] + 4)),
                "fourth affine identity")
        bad = source % 128 == 59
        same(bad, exponents[3] >= 3, "saved-domain bad-residue equivalence")
        same(bad, states[4] < ROOT, "saved-domain fourth-floor equivalence")
        expected = {
            "B_index": position, "U_index": mechanical_surplus,
            "bad_residue": bad, "canonical_heights": heights,
            "clock_floor": clock.numerator // clock.denominator,
            "fourth_below_root": states[4] < ROOT,
            "fourth_minus_root": states[4] - ROOT,
            "increment_floor": increment.numerator // increment.denominator,
            "index": index, "native_exponents": exponents, "native_states": states,
            "ordinal": ordinal, "phase": phase, "source": source,
            "source_mod128": source % 128, "source_mod3": source % 3,
        }
        compare_source(records[ordinal - 1], expected, "source " + str(ordinal))
        expected_records.append(expected)
        previous_index, previous_clock = index, clock
        print(json.dumps({"verified_ordinal": ordinal, "index": index,
                          "fourth_exponent": exponents[3], "bad": bad}), flush=True)
    return expected_records


def reject_control(record, expected, label, required_message):
    try:
        compare_source(record, expected, label)
    except CheckFailure as error:
        require(required_message in str(error), label + ": wrong rejection predicate")
        COUNTS["corruption_controls_rejected"] += 1
        return {"control": label, "rejected": True, "reason": str(error),
                "new_native_edges": 0}
    raise CheckFailure(label + ": corrupted record was accepted")


def run():
    require(N == U + Z and ROOT % 4 == 3 and ROOT % 3 != 0,
            "fixed row and finite root residues")
    require((1 << 71) + 3 <= ROOT < (1 << 73), "declared lower root strip")
    data = {}
    for name, expected_hash in INPUTS.items():
        payload = (BASE / "fixed-forward" / name).read_bytes()
        digest = hashlib.sha256(payload).hexdigest()
        RECEIPT["input_sha256"][name] = digest
        same(digest, expected_hash, "input SHA256 " + name)
        data[name] = ([json.loads(line) for line in payload.splitlines()]
                      if name.endswith(".jsonl") else json.loads(payload))
    records = data["sources.jsonl"]
    same(len(records), SOURCE_COUNT, "exact saved source domain")
    check_head(data["head.json"])
    expected = reconstruct_sources(records)
    bad_ordinals = [row["ordinal"] for row in expected if row["bad_residue"]]
    summary_checks = {
        "status": "COMPLETE_AUTHOR_CHECKED_FIXED_DOMAIN", "root": ROOT,
        "source_count": SOURCE_COUNT, "bad_count": len(bad_ordinals),
        "bad_ordinals": bad_ordinals, "max_source_index": expected[-1]["index"],
        "native_edges": 83, "head_edges": 35, "source_edges": 48,
        "phase_tests": COUNTS["phase_tests"], "producer_sha256": PRODUCER_PIN,
        "no_full_population_frequency_claim": True,
        "no_global_root_ARR_or_cycle_admission_claim": True,
    }
    for key, value in summary_checks.items():
        same(data["summary.json"][key], value, "summary." + key)
    same(COUNTS["native_edge_evaluations"], 83, "exact native-edge domain")
    changed_source = deepcopy(records[0])
    changed_source["source"] += 32
    changed_successor = deepcopy(records[0])
    changed_successor["native_states"][1] += 2
    controls = [
        reject_control(changed_source, expected[0], "changed source", "least source"),
        reject_control(changed_successor, expected[0], "changed successor", "successor 0"),
    ]
    RECEIPT.update({
        "status": "PASS_INDEPENDENT_SAVED_DOMAIN_VERIFICATION",
        "root": ROOT, "source_count": SOURCE_COUNT, "bad_count": len(bad_ordinals),
        "bad_ordinals": bad_ordinals, "source_indices": [row["index"] for row in expected],
        "source_mod128_counts": dict(Counter(row["source_mod128"] for row in expected)),
        "fourth_exponent_counts": dict(Counter(row["native_exponents"][3] for row in expected)),
        "all_twelve_fourth_states_above_root": all(row["native_states"][4] > ROOT for row in expected),
        "all_saved_heights_nonnegative": all(min(row["canonical_heights"]) >= 0 for row in expected),
        "finite_head_only": True, "global_root_ARR_or_cycle_admission_verified": False,
        "full_population_bad_set_emptiness_claimed": False,
        "producer_imported_or_executed": False, "negative_controls": controls,
    })


def interrupted(signum, _frame):
    raise CheckFailure("resource/termination signal " + str(signum))


def main():
    resource.setrlimit(resource.RLIMIT_AS, (256 * 1024 * 1024, 256 * 1024 * 1024))
    resource.setrlimit(resource.RLIMIT_CPU, (20, 22))
    signal.signal(signal.SIGTERM, interrupted)
    signal.signal(signal.SIGXCPU, interrupted)
    RECEIPT.update({"status": "RUNNING", "input_sha256": {},
                    "reviewer": "/root/prior_scope", "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                    "python": sys.version, "platform": platform.platform(),
                    "limits": {"wall_seconds_external": 30, "address_space_bytes": 256 * 1024 * 1024,
                               "cpu_seconds_soft": 20, "native_edges": 83, "edge_work_cap": 400}})
    output = BASE / "independent_receipt.json"
    output.write_text(json.dumps(RECEIPT, indent=2, sort_keys=True) + "\n")
    exit_code = 0
    try:
        run()
    except Exception as error:
        exit_code = 1
        RECEIPT.update({"status": "FAIL_INDEPENDENT_SAVED_DOMAIN_VERIFICATION",
                        "error_type": type(error).__name__, "error": str(error)})
        print(str(error), file=sys.stderr, flush=True)
    finally:
        RECEIPT.update({"counts": dict(COUNTS), "exit_code": exit_code,
                        "elapsed_seconds": time.monotonic() - START,
                        "peak_resident_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss})
        output.write_text(json.dumps(RECEIPT, indent=2, sort_keys=True) + "\n")
        print(json.dumps({"status": RECEIPT["status"], "counts": COUNTS,
                          "elapsed_seconds": RECEIPT["elapsed_seconds"]}), flush=True)
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
