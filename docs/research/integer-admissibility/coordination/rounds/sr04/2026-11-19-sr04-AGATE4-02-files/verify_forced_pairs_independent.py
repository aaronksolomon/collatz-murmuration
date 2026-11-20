#!/usr/bin/env python3
"""Independent scalar audit of the separately preregistered forced-pair test.

No producer implementation is read or imported.  There is one fixed inherited
record, zero native transitions, no binary-word enumeration, and no source scan.
The adjacent-pair counting lemma is proved in the accompanying review; this
program checks its prescribed integer parameters and exact scalar consequence.
"""
from decimal import Decimal, localcontext
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import json
import signal
import sys
import time

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "forced-pairs-independent-verification.json"
M = 2256663
m, L, q, y = 159487, 35, 32, 8601188876
j, p = 485 - L, 306 - q
started = time.monotonic()
checks = []


def check(name, condition):
    checks.append({"name": name, "pass": bool(condition)})


def dec(value, precision=60):
    with localcontext() as context:
        context.prec = precision
        return str(Decimal(value.numerator) / Decimal(value.denominator))


def frac(saved):
    return Q(int(saved["numerator"]), int(saved["denominator"]))


def record(value):
    return {"numerator": str(value.numerator),
            "denominator": str(value.denominator),
            "decimal_60_digits_descriptive_only": dec(value)}


def hash_file(path):
    return sha256(path.read_bytes()).hexdigest()


def run():
    evidence_path = HERE / "forced-pairs.json"
    trace_path = HERE / "forced-pairs-progress.jsonl"
    prior_path = HERE / "recovery-records.json"
    evidence = json.loads(evidence_path.read_text())
    trace = [json.loads(line) for line in trace_path.read_text().splitlines()
             if line.strip()]
    prior = json.loads(prior_path.read_text())
    old_case = prior["cases"][0]
    check("domain.prior_record_is_preregistered_phase_a",
          old_case["input"]["id"] == "phase_a_maximum"
          and (old_case["input"]["m"], old_case["input"]["L"],
               old_case["input"]["q"], old_case["input"]["y"]) == (m, L, q, y))
    check("domain.producer_source_hash", evidence["source_evidence_sha256"]
          == hash_file(prior_path))
    check("domain.producer_source_path", evidence["source_evidence"]
          == "recovery-records.json")
    check("domain.no_native_iterations_no_scan_no_attainment",
          evidence["native_transitions"] == 0
          and evidence["binary_word_enumeration"] is False
          and evidence["source_scan"] is False
          and evidence["full_row_native_attachment_established"] is False)
    check("domain.preregistered_limits", evidence["limits"] == {
        "fixed_records": 1, "native_transitions": 0,
        "wall_seconds": 10, "memory_bytes": 128 * 1024**2,
    })

    h = max(0, p - (j+1)//2)
    singles = p - 2*h
    theta = Q(3**306, 2**485)
    A = Q(3*M+1, 3*M)
    # Algebraic second odd factor at the prescribed floor; no trajectory replay.
    B2 = Q(9*M+5, 9*M+3)
    P2 = Q(9*M+5, 9*M)
    C = Q(2**L * y, 3**q * m)
    floor_cap = A**p
    pair_cap = A**singles * P2**h
    threshold = Q(1023, 1024)
    old = theta * C * floor_cap
    new = theta * C * pair_cap
    compact_numerator = y * (3*M+1)**singles * (9*M+5)**h
    compact_denominator = 2**j * m * M**(p-h)
    compact = Q(compact_numerator, compact_denominator)
    lhs = 1024 * compact_numerator
    rhs = 1023 * compact_denominator

    check("pair_count.fixed_partition_has_225_boxes", j == 450 and j//2 == 225)
    check("pair_count.excess_ones_force_49_disjoint_pairs", h == p-225 == 49)
    check("pair_count.176_odd_factors_remain", singles == 176 and 2*h+singles == p)
    check("pair_factor.exact_identity", A * B2 == P2)
    check("pair_factor.exact_improvement_identity",
          A*A-P2 == Q(M+1, 9*M*M) > 0)
    check("pair_factor.positive_factors", A > 1 and B2 > 1 and P2 > 1)
    check("algebra.signature_partitions", (j, p) == (450, 274)
          and j+L == 485 and p+q == 306)
    check("algebra.complete_power_of_three_cancellation", singles+2*h == p)
    check("algebra.tail_matches_saved_exact_fraction", C == frac(old_case["C_tail"]))
    check("algebra.floor_cap_matches_saved_exact_fraction",
          floor_cap == frac(old_case["prefix_correction_upper_A_to_p"]))
    check("algebra.old_upper_matches_saved_exact_fraction",
          old == frac(old_case["endpoint_ratio_corridor"]["upper"]))
    check("algebra.pair_upper_matches_compact_fraction", new == compact)
    check("algebra.pair_upper_strictly_below_floor_upper", new < old)
    check("decision.original_floor_only_pass_preserved", old > threshold
          and not old_case["source_interval_intersection"]["empty"]
          and old_case["predicates"]["necessary_mod_3_attachment_passes"])
    check("decision.pair_upper_strictly_below_threshold", new < threshold)
    check("decision.exact_integer_cross_product", lhs < rhs)
    check("decision.margin_equals_cross_product_ratio",
          threshold-new == Q(rhs-lhs, 1024*compact_denominator))

    expected_input = {
        "m": m, "L": L, "q": q, "y": y, "j": j, "p": p, "M": M,
        "h": h, "unpaired_odd_count": singles,
    }
    check("producer.input_parameters", evidence["input"] == expected_input)
    values = {
        "theta": theta, "A": A, "B2": B2, "P2": P2,
        "C_tail": C, "C_tail_closed_formula": C,
        "floor_only_prefix_correction_cap": floor_cap,
        "forced_pair_prefix_correction_cap": pair_cap,
        "threshold": threshold,
        "floor_only_kappa_upper": old,
        "forced_pair_kappa_upper": new,
        "old_upper_minus_threshold": old-threshold,
        "old_upper_minus_new_upper": old-new,
        "threshold_minus_new_upper": threshold-new,
    }
    for name, value in values.items():
        check("producer." + name + ".exact", frac(evidence[name]) == value)
        check("producer." + name + ".descriptive_50_digit_rounding",
              Decimal(evidence[name]["decimal_50_digits_descriptive_only"])
              == Decimal(dec(value, 50)))
    expected_signs = {
        "old_upper_minus_threshold": "positive",
        "old_upper_minus_new_upper": "positive",
        "threshold_minus_new_upper": "positive",
    }
    check("producer.recorded_signs", evidence["signs"] == expected_signs)
    check("producer.original_pass_is_retained",
          evidence["original_floor_only_pass_preserved"] is True)
    check("producer.new_exclusion_boolean",
          evidence["forced_pair_upper_strictly_below_1023_over_1024"] is True)
    disposition = "FLOOR_ONLY_PASS_REJECTED_AT_SPECIFIED_FIRST_M_CUT"
    check("producer.disposition", evidence["disposition"] == disposition)
    check("producer.eleven_named_checks_pass",
          len(evidence["checks"]) == 11 and all(evidence["checks"].values()))
    check("producer.status", evidence["status"] == "PASS")
    check("progress.only_start_and_complete",
          len(trace) == 2 and [row["event"] for row in trace]
          == ["start", "complete"])
    check("progress.fixed_record_zero_transitions",
          all(row["record"] == "phase_a_maximum"
              and row["native_transitions"] == 0 for row in trace))
    check("progress.preregistration_pin",
          trace[0]["preregistration_commit"] == evidence["preregistration_commit"])
    check("progress.final_status_checks_disposition",
          trace[1]["status"] == "PASS" and trace[1]["checks_passed"] == 11
          and trace[1]["disposition"] == disposition
          and trace[1]["signs"] == expected_signs)
    for key, value in (
        ("old_kappa_upper_descriptive", old),
        ("new_kappa_upper_descriptive", new),
        ("reduction_descriptive", old-new),
        ("new_margin_descriptive", threshold-new),
    ):
        check("progress." + key,
              Decimal(trace[1][key]) == Decimal(dec(value, 50)))
    check("domain.completed_within_wall_limit", time.monotonic()-started < 10)
    return {
        "preregistration_commit_recorded_by_producer":
            evidence["preregistration_commit"],
        "input_sha256": {
            "run.md": hash_file(HERE/"run.md"),
            "recovery-records.json": hash_file(prior_path),
            "forced-pairs.json": hash_file(evidence_path),
            "forced-pairs-progress.jsonl": hash_file(trace_path),
            Path(__file__).name: hash_file(Path(__file__)),
        },
        "input": expected_input,
        "exact_values": {name: record(value) for name, value in values.items()},
        "integer_cross_product": {
            "left": str(lhs), "right": str(rhs), "right_minus_left": str(rhs-lhs),
            "left_strictly_less_than_right": lhs < rhs,
            "formula": (
                "1024*y*(3*M+1)^176*(9*M+5)^49 "
                "< 1023*2^450*m*M^225"
            ),
        },
        "disposition": disposition,
        "original_floor_only_result": "UNRESOLVED_RELAXED_PASS",
    }


def main():
    result = {
        "status": "ERROR",
        "scope": "One separately preregistered Phase A forced-pair scalar",
        "producer_imported_or_implementation_consulted": False,
        "native_transitions": 0,
        "binary_words_enumerated": 0,
        "source_candidates_enumerated": 0,
        "full_row_native_attachment_established": False,
        "restrictions": [
            "The selected m must be the first odd source below M.",
            "The prefix signature is exactly length450, oddcount274.",
            "The previously passing floor-only relaxation remains a separate result.",
            "Other low cuts, tails, and global endpoint attainability remain open.",
            "The pair identity consumes the same correction product, not a second budget.",
        ],
    }
    try:
        if hasattr(signal, "alarm"):
            signal.alarm(10)
        try:
            import resource
            resource.setrlimit(resource.RLIMIT_AS, (128*1024**2, 128*1024**2))
        except (ImportError, ValueError):
            pass
        result.update(run())
        result["status"] = "PASS" if all(c["pass"] for c in checks) else "FAIL"
    except Exception as error:
        result["error"] = repr(error)
    finally:
        if hasattr(signal, "alarm"):
            signal.alarm(0)
        result["checks_total"] = len(checks)
        result["checks_passed"] = sum(c["pass"] for c in checks)
        result["failed_checks"] = [c["name"] for c in checks if not c["pass"]]
        result["checks"] = checks
        result["elapsed_seconds"] = time.monotonic()-started
        temporary = OUTPUT.with_suffix(".tmp")
        temporary.write_text(json.dumps(result, indent=2)+"\n")
        temporary.replace(OUTPUT)
        print(json.dumps({
            "status": result["status"], "checks_passed": result["checks_passed"],
            "checks_total": result["checks_total"],
            "native_transitions": 0, "failed_checks": result["failed_checks"],
            "error": result.get("error"), "receipt": str(OUTPUT),
        }))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())

