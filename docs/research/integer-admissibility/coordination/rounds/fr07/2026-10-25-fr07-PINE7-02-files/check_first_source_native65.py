#!/usr/bin/env python3
"""Independent exact verifier for ONLY PINE7/02 Section 14's fixed case.

No producer module is imported.  The source is selected by the two residue
classes modulo 96; the native trace is reconstructed as accelerated odd
edges and then expanded into at most 65 physical shortcut transitions.
Independent values are complete before the producer JSON is opened.

Run only after the separately authorized execution signal:
  timeout 30s python -I check_first_source_native65.py \
      --producer first_source_native65.json --output first_source_native65_check.json

The output is created exclusively, flushed and fsynced.  Existing evidence
is never replaced.  No root, source, horizon or search-bound argument exists.
"""

import argparse
import datetime
from fractions import Fraction
import hashlib
import json
import os
from pathlib import Path
import resource
import signal
import sys
import time


N = 217976794617
U = 137528045312
Z = 80448749305
X0 = (1 << 73) - 1
HORIZON = 65
SEARCH_START = 30800
MAX_CANDIDATES = 12
I_LO = 33709842709
I_HI = 57079296007
MEMORY_LIMIT = 256 * 1024 * 1024
JSON_LIMIT = 200 * 1024
EXPECTED_WORK_SHA256 = "a9af09d086c20e29618b09f00be6de6755d8841040773361f76541da4455b6fa"
EXPECTED_PRODUCER_SCRIPT_SHA256 = "012aba4cf71af2457b449fed317960f79cc7c4c5e70abb5767298bd84b0488c0"
PREREGISTRATION_COMMIT = "782e5537bd13a7492f9defeed0e08b9d66973c4d"
PREREGISTRATION_BLOB = "289e032fd4231c58d1024cca9fd3e85d6416fe01"
FROZEN_WORK_COMMIT = "354f2d5ebd49a9c9c8cdfdfa2dc90e67075fdd67"
FROZEN_WORK_BLOB = "c421b45b226def923454fde0c555fc58f5780117"
SECTION_13_SHA256 = "44c17cde010bb4dd171f5c446fe6f7fd2eb28c62c7c443221b97541d50528c32"
SECTION_14_SHA256 = "5c49ce15aaa8e12909ccaf8dcfd36f2d498ba75fe0217f6131bd7550680de27b"


class PremiseError(Exception):
    pass


def require(condition, message):
    if not condition:
        raise PremiseError(message)


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def enforce_limits():
    _, hard = resource.getrlimit(resource.RLIMIT_AS)
    cap = MEMORY_LIMIT if hard == resource.RLIM_INFINITY else min(hard, MEMORY_LIMIT)
    resource.setrlimit(resource.RLIMIT_AS, (cap, cap))

    def timeout_handler(_signum, _frame):
        raise TimeoutError("The single fixed-case checker exceeded its 29-second internal limit")

    signal.signal(signal.SIGALRM, timeout_handler)
    signal.alarm(29)
    return cap


def section_bytes(work_text, number):
    start = work_text.index("## " + str(number) + ".")
    stop = work_text.find("\n## ", start + 1)
    return (work_text[start:] if stop < 0 else work_text[start:stop]).encode("utf-8")


def decimal_from_scaled(value, places):
    require(value >= 0, "A display interval unexpectedly has a negative endpoint")
    scale = 10 ** places
    whole, remainder = divmod(value, scale)
    return str(whole) + "." + str(remainder).rjust(places, "0")


def enclosure(value):
    """Exact closed outward interval; no binary floating point is used."""
    value = Fraction(value)
    scale = 10 ** 18
    low, remainder = divmod(value.numerator * scale, value.denominator)
    high = low + (remainder != 0)
    return {
        "lower": decimal_from_scaled(low, 18),
        "upper": decimal_from_scaled(high, 18),
        "closed_interval": True,
        "decimal_places": 18,
        "scaled_lower_numerator": str(low),
        "scaled_upper_numerator": str(high),
        "denominator": str(scale),
        "reduced_numerator_bits": value.numerator.bit_length(),
        "reduced_denominator_bits": value.denominator.bit_length(),
    }


def rational_hash(value):
    """Hash an unambiguous exact reduced numerator/denominator encoding."""
    value = Fraction(value)
    encoded = (hex(value.numerator) + "/" + hex(value.denominator)).encode("ascii")
    return {"encoding": "Python hex(reduced numerator) + '/' + hex(positive denominator)",
            "sha256": sha256(encoded), "encoding_bytes": len(encoded)}


def select_source():
    require(N == U + Z and 0 < I_LO < I_HI < U, "Frozen row or phase interval is inconsistent")
    require(X0 % 4 == 3 and X0 % 3 != 0, "Frozen root has an invalid required residue")
    require(X0 + 1 == 1 << 73, "Frozen root no longer has the stated native head")
    trials = []
    selected = None
    for index in range(SEARCH_START, SEARCH_START + MAX_CANDIDATES):
        mechanical_U, phase = divmod(index * Z, U)
        inside = I_LO < phase < I_HI
        trials.append({"index": index, "phase": phase, "in_open_I": inside})
        if inside:
            selected = (index, mechanical_U, phase)
            break
    require(selected is not None, "No admitted phase in the twelve preregistered candidates")
    s, mechanical_U, phase = selected
    require(not any(t["in_open_I"] for t in trials[:-1]), "Selected phase is not first")
    exponent = s + mechanical_U
    a_num = pow(3, s)
    a_den = 1 << exponent
    require(a_den < a_num < 2 * a_den, "The canonical zero-height multiplier is outside (1,2)")
    threshold_num = a_num * (X0 + 4100)
    threshold_floor = threshold_num // a_den
    first_integer_above = threshold_floor + 1

    # The two allowed residue classes are derived directly from X=27 mod32,
    # 3 not dividing X.  No producer rounding or mod-three filtering is used.
    x = min(first_integer_above + ((r - first_integer_above) % 96) for r in (59, 91))
    previous = max((x - 1) - (((x - 1) - r) % 96) for r in (59, 91))
    require(x % 32 == 27 and x % 3 != 0, "Independently selected source has invalid residues")
    require(previous < x and previous % 32 == 27 and previous % 3 != 0,
            "Previous admitted integer was not reconstructed correctly")
    require(previous * a_den <= threshold_num < x * a_den,
            "The selected source is not the least allowed integer strictly above the threshold")

    a_value = Fraction(a_num, a_den)
    p_num = x * a_den - X0 * a_num
    p_value = Fraction(p_num, a_num)
    require(4100 * a_num < p_num < 4164 * a_num,
            "The exact source clock is not strictly between 4100 and 4164")
    require(x == a_value * (X0 + p_value), "The exact source clock identity failed")
    selection = {
        "trials": trials, "s1": s, "q": phase, "least_index_verified": True,
        "mechanical_U": mechanical_U, "A_denominator_binary_exponent": exponent,
    }
    source = {
        "X": str(x), "X_mod32": x % 32, "X_mod3": x % 3,
        "X_mod2_to65": str(x % (1 << 65)), "X_mod524288": x % 524288,
        "old_Q11_356891_mod524288": x % 524288 == 356891,
        "threshold_floor": str(threshold_floor), "previous_admissible_X": str(previous),
        "A": enclosure(a_value), "P": enclosure(p_value),
    }
    evidence = {
        "least_allowed_integer_verified_by_exact_cross_products": True,
        "source_clock_identity_verified_exactly": True,
        "source_clock_bounds_verified_exactly": True,
        "A_reduced_rational": rational_hash(a_value),
        "P_reduced_rational": rational_hash(p_value),
        "native_head": {"v2_x0_plus_1": 73, "initial_maximal_exponent_one_run": 72,
                        "first_34_edges_and_next_edge_native": True,
                        "scope": "symbolic head check at the single fixed numerical input"},
    }
    return x, s, phase, selection, source, evidence


def make_state(time_index, integer, odd_count, walk, s, q0):
    require(walk == q0 + N * odd_count - U * time_index,
            "Expanded accelerated walk disagrees with the registered canonical formula")
    odd_address = None
    if integer & 1:
        absolute_index = s + odd_count
        phase = (absolute_index * Z) % U
        height_numerator = walk - phase
        require(height_numerator % U == 0, "An odd boundary has a nonintegral canonical height")
        odd_address = {"index": absolute_index, "offset": odd_count,
                       "phase": phase, "height": height_numerator // U}
    return {"physical_time": time_index, "integer": str(integer), "parity": integer & 1,
            "odd_count": odd_count, "H": walk, "odd_address": odd_address}


def reconstruct_native65(x, s, q0):
    """Expand complete/last truncated accelerated edges, never beyond time65."""
    states = [make_state(0, x, 0, q0, s, q0)]
    accelerated = []
    completed_exponents = []
    time_index = 0
    odd_count = 0
    current_odd = x
    phase = q0
    height = 0
    while time_index < HORIZON:
        require(current_odd > 0 and current_odd & 1, "Accelerated reconstruction lost its odd input")
        numerator = 3 * current_odd + 1
        exponent = (numerator & -numerator).bit_length() - 1
        require(exponent >= 1, "An accelerated edge has a nonpositive exponent")
        observed_steps = min(exponent, HORIZON - time_index)
        starting_time = time_index
        starting_walk = U * height + phase
        next_odd_count = odd_count + 1
        for edge_step in range(1, observed_steps + 1):
            boundary_time = starting_time + edge_step
            # One native odd shortcut, then edge_step-1 exact halvings.
            integer = numerator >> edge_step
            require(integer > 0, "A native state was not a positive integer")
            walk = starting_walk + Z - U * (edge_step - 1)
            states.append(make_state(boundary_time, integer, next_odd_count, walk, s, q0))
        time_index += observed_steps
        edge_record = {
            "odd_input_index": s + odd_count,
            "start_physical_time": starting_time,
            "input_integer": str(current_odd),
            "observed_physical_steps": observed_steps,
            "complete_within_registered_horizon": observed_steps == exponent,
            "observed_end_integer": states[-1]["integer"],
        }
        if observed_steps == exponent:
            sigma, next_phase = divmod(phase + Z, U)
            next_height = height + 1 + sigma - exponent
            require(states[-1]["odd_address"]["height"] == next_height,
                    "Accelerated height recurrence disagrees at an odd endpoint")
            require(states[-1]["odd_address"]["phase"] == next_phase,
                    "Accelerated phase recurrence disagrees at an odd endpoint")
            edge_record["exponent"] = exponent
            completed_exponents.append(exponent)
            current_odd = numerator >> exponent
            odd_count = next_odd_count
            phase = next_phase
            height = next_height
        else:
            # No endpoint, parity or height beyond the frozen horizon is emitted.
            edge_record["exponent"] = None
        accelerated.append(edge_record)

    require(len(states) == HORIZON + 1 and states[-1]["physical_time"] == HORIZON,
            "The independent trace did not contain exactly 65 transitions")
    parity_word = "".join(str(row["parity"]) for row in states[:-1])
    require(parity_word[:5] == "11011", "The registered five-bit early-rise guard failed")
    require(completed_exponents[:3] == [1, 2, 1], "The registered native packet/next-edge guard failed")
    require(states[4]["odd_address"] is not None and states[4]["odd_address"]["height"] == 1,
            "The actual time-four odd state is not at canonical height one")
    require(int(states[0]["integer"]) >= X0 and states[0]["H"] >= 0,
            "The initial source itself fails the floor or walk premise")

    def first_failure(predicate):
        return next((row for row in states[1:] if predicate(row)), None)

    first_h = first_failure(lambda row: row["H"] < 0)
    first_odd = first_failure(lambda row: row["odd_address"] is not None and
                              row["odd_address"]["height"] < 0)
    first_floor = first_failure(lambda row: int(row["integer"]) < X0)
    packet_image = int(states[3]["integer"])
    require(packet_image == (9 * x + 5) // 8 and packet_image % 4 == 3,
            "The complete (1,2) packet image or following reset marker failed")
    packet = {"word": [1, 2], "r": 1, "ell": 1, "Q": 0, "R": 2, "E": 3,
              "image": str(packet_image), "image_mod4": 3,
              "following_native_exponent": 1, "derived_from_registered_trace_only": True}
    summary = {
        "input_parity_word": parity_word,
        "first_five_bits": parity_word[:5],
        "first_three_native_exponents": completed_exponents[:3],
        "complete_packet": packet,
        "first_H_lt0": first_h,
        "first_negative_actual_odd_state_height": first_odd,
        "first_integer_lt_x0": first_floor,
        "canonical_outcome": "PASS" if first_h is None else "FAIL",
        "actual_odd_height_outcome": "PASS" if first_odd is None else "FAIL",
        "numerical_outcome": "PASS" if first_floor is None else "FAIL",
        "completed_all65_transitions_even_after_failure": True,
    }
    outcome = "PASS" if first_h is None and first_floor is None else "FAIL"
    return states, accelerated, summary, outcome


def strict_equal(left, right):
    if type(left) is not type(right):
        return False
    if isinstance(left, dict):
        return left.keys() == right.keys() and all(strict_equal(left[k], right[k]) for k in left)
    if isinstance(left, list):
        return len(left) == len(right) and all(strict_equal(a, b) for a, b in zip(left, right))
    return left == right


def short_evidence(value):
    data = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    if len(data) <= 1600:
        return value
    return {"representation": "JSON value retained in hashed producer evidence",
            "sha256_of_compact_sorted_json": sha256(data.encode()),
            "character_count": len(data), "prefix": data[:800]}


class Comparisons:
    def __init__(self):
        self.count = 0
        self.failures = 0
        self.examples = []

    def check(self, label, actual, expected):
        self.count += 1
        if not strict_equal(actual, expected):
            self.failures += 1
            if len(self.examples) < 24:
                self.examples.append({"field": label, "producer": short_evidence(actual),
                                      "independent": short_evidence(expected)})

    def fields(self, prefix, actual, expected):
        if not isinstance(actual, dict):
            self.check(prefix, actual, expected)
            return
        for field, value in expected.items():
            self.check(prefix + "." + field, actual.get(field), value)


def compare_producer(producer, domain, phase, source, states, summary, outcome):
    checks = Comparisons()
    checks.fields("domain", producer.get("domain"), domain)
    checks.fields("phase_selection", producer.get("phase_selection"), phase)
    checks.fields("source_selection", producer.get("source_selection"), source)
    native = producer.get("native65")
    if not isinstance(native, dict):
        checks.check("native65_is_object", native, {})
        return checks
    initial = {key: states[0][key] for key in
               ("integer", "physical_time", "odd_count", "H", "odd_address")}
    checks.fields("native65.initial", native.get("initial"), initial)
    transitions = native.get("transitions")
    if not isinstance(transitions, list):
        checks.check("native65.transitions_is_list", transitions, [])
    else:
        checks.check("native65.transition_count", len(transitions), HORIZON)
        for number, (before, after) in enumerate(zip(states, states[1:]), 1):
            if number > len(transitions):
                break
            expected = {
                "step": number,
                "input": before["integer"], "output": after["integer"],
                "input_parity": before["parity"], "output_parity": after["parity"],
                "odd_count_before": before["odd_count"], "odd_count_after": after["odd_count"],
                "H_before": before["H"], "H_after": after["H"],
                "input_odd_address": before["odd_address"],
                "output_odd_address": after["odd_address"],
            }
            checks.fields("native65.transitions[" + str(number - 1) + "]", transitions[number - 1], expected)
    checks.fields("native65", native, summary)
    checks.check("outcome", producer.get("outcome"), outcome)
    return checks


def write_exclusive(path, report):
    data = (json.dumps(report, sort_keys=True, separators=(",", ":"), ensure_ascii=True) + "\n").encode()
    if len(data) > JSON_LIMIT:
        raise RuntimeError("The independent report exceeds the preregistered 200 KiB limit")
    descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(descriptor, "wb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    return sha256(data), len(data)


def main():
    started_ns = time.monotonic_ns()
    cpu_started_ns = time.process_time_ns()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--producer", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("The requested output already exists; evidence must not be overwritten")
    if args.output.resolve() == args.producer.resolve():
        parser.error("Producer and output paths must differ")
    script_path = Path(__file__).resolve()
    report = {
        "schema": "PINE7-02-independent-native65-review-v1",
        "review_disposition": "HOLD",
        "diagnostic_scope": "ONE root and the FIRST source of Section 13 only; no population conclusion",
        "method": "exact mod96 source selection; independently expanded accelerated odd edges",
        "created_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "provenance": {
            "checker_script_sha256": sha256(script_path.read_bytes()),
            "preregistration_commit": PREREGISTRATION_COMMIT,
            "preregistration_work_blob": PREREGISTRATION_BLOB,
            "frozen_work_commit": FROZEN_WORK_COMMIT,
            "frozen_work_blob": FROZEN_WORK_BLOB,
            "expected_producer_script_sha256": EXPECTED_PRODUCER_SCRIPT_SHA256,
        },
    }
    exit_status = 2
    try:
        report["limits"] = {"wall_seconds": 30, "internal_alarm_seconds": 29,
                            "address_space_bytes": enforce_limits(), "output_bytes_maximum": JSON_LIMIT}
        work_path = script_path.parent.parent / "2026-10-25-fr07-PINE7-02-work.md"
        work_bytes = work_path.read_bytes()
        work_digest = sha256(work_bytes)
        report["provenance"]["work_sha256"] = work_digest
        require(work_digest == EXPECTED_WORK_SHA256, "Frozen work bytes changed before the checker run")
        work_text = work_bytes.decode("utf-8")
        for number, expected in ((13, SECTION_13_SHA256), (14, SECTION_14_SHA256)):
            digest = sha256(section_bytes(work_text, number))
            report["provenance"]["section_" + str(number) + "_sha256"] = digest
            require(digest == expected, "A frozen mathematical/preregistration section changed")
        producer_script_path = script_path.parent / "first_source_native65.py"
        producer_script_digest = sha256(producer_script_path.read_bytes())
        report["provenance"]["producer_script_sha256"] = producer_script_digest
        require(producer_script_digest == EXPECTED_PRODUCER_SCRIPT_SHA256,
                "Producer script differs from its announced frozen hash")

        # All independent arithmetic and native trace construction occur BEFORE
        # the producer's numerical evidence is opened or decoded.
        x, s, q, phase, source, arithmetic = select_source()
        domain = {
            "n": N, "u": U, "z": Z, "x0": str(X0), "h": 0, "p0": 4096,
            "s0": 30000, "open_phase_interval": [I_LO, I_HI],
            "phase_search_start": SEARCH_START, "maximum_phase_candidates": MAX_CANDIDATES,
            "physical_horizon": HORIZON,
        }
        states, edges, summary, outcome = reconstruct_native65(x, s, q)
        report["domain"] = domain
        report["phase_selection"] = phase
        report["source_selection"] = source
        report["exact_arithmetic_evidence"] = arithmetic
        report["independent_native65"] = {"boundary_states": states, "accelerated_edges": edges,
                                           "summary": summary}
        report["independent_diagnostic_outcome"] = outcome
        report["counters"] = {
            "roots": 1, "sources": 1, "phase_candidates_tested": len(phase["trials"]),
            "physical_transitions": HORIZON, "physical_boundary_states": len(states),
            "accelerated_blocks_expanded": len(edges), "maximum_physical_boundary": HORIZON,
            "producer_numerical_evidence_read_only_after_independent_values_complete": True,
        }
        require(args.producer.stat().st_size <= JSON_LIMIT, "Producer JSON exceeds its preregistered size limit")
        producer_bytes = args.producer.read_bytes()
        report["provenance"]["producer_json_sha256"] = sha256(producer_bytes)
        report["provenance"]["producer_json_bytes"] = len(producer_bytes)
        producer = json.loads(producer_bytes)
        require(isinstance(producer, dict), "Producer JSON is not an object")
        comparisons = compare_producer(producer, domain, phase, source, states, summary, outcome)
        report["comparison"] = {
            "checked_fields": comparisons.count,
            "mismatching_fields": comparisons.failures,
            "first_mismatches": comparisons.examples,
            "matches": comparisons.failures == 0,
            "registered_trace_comparison_includes": [
                "fixed domain and least phase index", "least ordinary source and previous admissible integer",
                "exact rational clock bounds and outward intervals", "all 66 boundary states and 65 transitions",
                "all parities, odd counts, canonical walks and odd-index heights", "first separate failures",
                "complete local packet and five-bit early-rise guard", "fixed-case outcome"],
        }
        report["review_disposition"] = "ACCEPT" if comparisons.failures == 0 else "DISPUTE"
        report["interpretation"] = (
            "ACCEPT concerns reproduction of this fixed trace, whether the tested native65 predicate passes or fails. "
            "A failure rejects only this marked local assignment at this numerical input under the added predicate. "
            "A pass admits only this source. Neither outcome provides a cohort frequency, weighted capacity or cycle."
        )
        exit_status = 0 if comparisons.failures == 0 else 1
    except Exception as error:
        report["error"] = {"type": type(error).__name__, "message": str(error)}
        report["review_disposition"] = "HOLD"
        exit_status = 2
    finally:
        signal.alarm(0)
        report["runtime"] = {
            "wall_ns": time.monotonic_ns() - started_ns,
            "cpu_ns": time.process_time_ns() - cpu_started_ns,
            "maximum_resident_set_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        }
    digest, length = write_exclusive(args.output, report)
    print(json.dumps({"review_disposition": report["review_disposition"],
                      "independent_diagnostic_outcome": report.get("independent_diagnostic_outcome"),
                      "output": str(args.output), "sha256": digest, "bytes": length,
                      "mismatching_fields": report.get("comparison", {}).get("mismatching_fields")},
                     sort_keys=True))
    return exit_status


if __name__ == "__main__":
    sys.exit(main())
