#!/usr/bin/env python3
"""Independent, producer-free replay of the three preregistered recovery records.

This script evaluates exactly 35 + 83 + 121 native transitions.  It does not
import or inspect check_recovery_records.py, enumerate candidate entrances,
or rerun the inherited recovery catalogue.  The table below is transcribed
from run.md, rather than selected from the producer's output.

All mathematical decisions use integers/Fraction.  Decimal values are display
checks only.  The bounded integer interval is computed by rounding endpoints;
none of its integers is enumerated or followed.
"""
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, localcontext
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import json
import signal
import sys
import time

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[6]
OUT = HERE / "recovery-independent-verification.json"
TABLE = (
    ("phase_a_maximum", 0, "maximum", 159487, 35, 32, 8601188876),
    ("phase_b_maximum", 1, "maximum", 1988859, 83, 62, 78457189112),
    ("phase_b_longest_at_peak", 1, "longest", 1723519, 121, 85, 23285935970),
)
M, B = 2256663, 78533882356
N, R = 485, 306
THETA = Q(3**R, 2**N)
G = 1 - THETA
A = Q(3*M + 1, 3*M)
ALPHA = Q(1, 1024) / G
KAPPA_MIN, KAPPA_MAX = Q(1023, 1024), Q(1025, 1024)
checks: list[dict] = []
cases: list[dict] = []
transitions = 0
started = time.monotonic()


def check(name, condition):
    checks.append({"name": name, "pass": bool(condition)})


def load(path):
    return json.loads(path.read_text())


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def decimal(q, precision=50):
    with localcontext() as context:
        context.prec = precision
        return str(Decimal(q.numerator) / Decimal(q.denominator))


def fraction_record(q):
    return {
        "numerator": str(q.numerator),
        "denominator": str(q.denominator),
        "decimal_50_digits_descriptive_only": decimal(q),
    }


def read_fraction(saved):
    return Q(int(saved["numerator"]), int(saved["denominator"]))


def compare_fraction(name, saved, expected):
    check(name + ".exact", read_fraction(saved) == expected)
    # Compare numeric values, without imposing any spelling of trailing zeros.
    check(
        name + ".descriptive_40_digit_rounding",
        Decimal(saved["decimal_40_digits_descriptive_only"])
        == Decimal(decimal(expected, 40)),
    )


def ceil(q):
    return -((-q.numerator) // q.denominator)


def floor(q):
    return q.numerator // q.denominator


@dataclass(frozen=True)
class Interval:
    lower: Q
    upper: Q
    lower_closed: bool
    upper_closed: bool

    @property
    def empty(self):
        return self.lower > self.upper or (
            self.lower == self.upper
            and not (self.lower_closed and self.upper_closed)
        )

    def intersect(self, other):
        lower = max(self.lower, other.lower)
        upper = min(self.upper, other.upper)
        lower_closed = (
            (self.lower < lower or self.lower_closed)
            and (other.lower < lower or other.lower_closed)
        )
        upper_closed = (
            (self.upper > upper or self.upper_closed)
            and (other.upper > upper or other.upper_closed)
        )
        return Interval(lower, upper, lower_closed, upper_closed)

    def integers(self):
        lower = ceil(self.lower) if self.lower_closed else floor(self.lower) + 1
        upper = floor(self.upper) if self.upper_closed else ceil(self.upper) - 1
        return {
            "lower": lower,
            "upper": upper,
            "empty": self.empty or lower > upper,
            "count_by_endpoint_subtraction_only": (
                0 if self.empty or lower > upper else upper - lower + 1
            ),
        }

    def record(self):
        return {
            "lower": fraction_record(self.lower),
            "upper": fraction_record(self.upper),
            "lower_closed": self.lower_closed,
            "upper_closed": self.upper_closed,
            "empty": self.empty,
        }


def compare_interval(name, saved, actual):
    compare_fraction(name + ".lower", saved["lower"], actual.lower)
    compare_fraction(name + ".upper", saved["upper"], actual.upper)
    check(name + ".lower_closed", saved["lower_closed"] == actual.lower_closed)
    check(name + ".upper_closed", saved["upper_closed"] == actual.upper_closed)
    check(name + ".empty", saved["empty"] == actual.empty)


def run():
    global transitions
    evidence_path = HERE / "recovery-records.json"
    progress_path = HERE / "recovery-progress.jsonl"
    source_path = REPO / "data/sr-recovery-envelope/verification.json"
    evidence = load(evidence_path)
    source = load(source_path)
    progress = [json.loads(line) for line in progress_path.read_text().splitlines()
                if line.strip()]

    check("domain.exactly_three_saved_cases", len(evidence["cases"]) == len(TABLE))
    check("domain.exactly_three_progress_records", len(progress) == len(TABLE))
    check("domain.saved_ids_equal_preregistered_order",
          [c["input"]["id"] for c in evidence["cases"]] == [t[0] for t in TABLE])
    check("domain.no_full_row_claim",
          all(not c["full_row_native_attachment_established"]
              for c in evidence["cases"]))
    check("source.receipt_digest_matches_evidence",
          digest(source_path) == evidence["source_receipt_sha256"])
    check("source.receipt_path_matches",
          evidence["source_receipt"] == "data/sr-recovery-envelope/verification.json")
    check("source.inherited_receipt_status", source["status"] == "PASS")
    phase_b = source["phases"][1]
    check("constants.M_matches_inherited_cap", phase_b["cap_exclusive"] == M)
    check("constants.B_matches_inherited_cap", phase_b["start_cap"] == B)
    check("constants.B_is_floor_of_recovery_bound",
          B == 1024 * phase_b["maximum"]["peak"] // 1023)
    check("constants.earliest_low_clock_from_lifetime",
          N - phase_b["longest"]["steps"] + 1
          == phase_b["earliest_possible_low_visit"] == 138)
    check("constants.no_low_source_correction_deficit",
          THETA * A**R < KAPPA_MIN)
    check("constants.g_positive_and_g_alpha_exact",
          G > 0 and G * ALPHA == Q(1, 1024))
    check("constants.saved_M_B",
          evidence["constants"]["M"] == M and evidence["constants"]["B"] == B)
    for name, value in (("theta", THETA), ("g", G), ("A", A), ("alpha", ALPHA)):
        compare_fraction("constants." + name, evidence["constants"][name], value)
    compare_interval(
        "constants.near_alignment_endpoint_ratio",
        evidence["constants"]["near_alignment_endpoint_ratio"],
        Interval(KAPPA_MIN, KAPPA_MAX, True, True),
    )

    for table_row, saved, trace in zip(TABLE, evidence["cases"], progress):
        ident, phase_index, record_name, m, length, odd_count, endpoint = table_row
        label = ident + "."
        inp = saved["input"]
        check(label + "input_matches_preregistration",
              (inp["id"], inp["phase_index"], inp["receipt_record"],
               inp["m"], inp["L"], inp["q"], inp["y"]) == table_row)
        inherited = source["phases"][phase_index][record_name]
        check(label + "inherited_record_matches_preregistration",
              (inherited["seed"], inherited["peak_step"],
               inherited["peak_odds"], inherited["peak"])
              == (m, length, odd_count, endpoint))

        # The only native iterations in this program.
        states = [m]
        bits = []
        for _ in range(length):
            value = states[-1]
            bit = value % 2
            bits.append(bit)
            states.append((value + bit * (2*value + 1)) // 2)
            transitions += 1
        clocks = [i for i, bit in enumerate(bits) if bit]
        odd_sources = [states[i] for i in clocks]
        word = "".join(str(bit) for bit in bits)
        q = len(clocks)
        y = states[-1]
        j, p = N - length, R - q
        tail = Q(2**length * y, 3**q * m)
        product = Q(1)
        for value in odd_sources:
            product *= Q(3*value + 1, 3*value)
        # A third independent expression for the affine numerator.
        rho = sum(3**(q-rank-1) * 2**clock
                  for rank, clock in enumerate(clocks))

        check(label + "native_state_list", states == saved["states"])
        check(label + "native_word", word == saved["word"])
        check(label + "odd_source_clocks", clocks == saved["odd_source_clocks"])
        check(label + "odd_source_values", odd_sources == saved["odd_sources"])
        check(label + "selected_endpoint_and_odd_count",
              (y, q) == (endpoint, odd_count))
        check(label + "selected_segment_survives", min(states) > 2)
        check(label + "selected_endpoint_is_segment_peak", max(states) == y)
        check(label + "affine_numerator_from_odd_clocks",
              2**length * y - 3**q * m == rho)
        check(label + "tail_product_equals_endpoint_ratio", tail == product)
        check(label + "clock_and_count_partition",
              saved["prefix_length_j"] == j
              and saved["prefix_odd_count_p"] == p
              and j + length == N and p + q == R)
        check(label + "first_low_cut_basic_gates",
              2 < m < M and m % 2 == 1 and j >= 138
              and 1 <= p <= j and 1 <= q <= length)
        check(label + "positive_prefix_count_forced_by_small_source",
              3 * 2**j > B)
        compare_fraction(label + "C_tail", saved["C_tail"], tail)
        compare_fraction(
            label + "C_tail_from_actual_odd_sources",
            saved["C_tail_from_actual_odd_sources"], product,
        )
        power = A**p
        compare_fraction(
            label + "prefix_correction_upper",
            saved["prefix_correction_upper_A_to_p"], power,
        )

        ratio = Interval(THETA * tail, THETA * power * tail, False, True)
        zero_correction_source = Q(2**j * m, 3**p)
        prefix = Interval(zero_correction_source / power,
                          zero_correction_source, True, False)
        near = Interval(Q(1024*y, 1025), Q(1024*y, 1023), True, True)
        overlap = prefix.intersect(near)
        bounded = overlap.intersect(Interval(Q(3), Q(B), True, True))
        tail_selector = Interval(
            KAPPA_MIN / (THETA * power), KAPPA_MAX / THETA, True, False,
        )
        tail_selected = (
            tail_selector.lower <= tail < tail_selector.upper
        )
        check(label + "tail_selector_equivalent_to_real_overlap",
              tail_selected == (not overlap.empty))
        check(label + "interval_reciprocity",
              prefix.lower * ratio.upper == y
              and prefix.upper * ratio.lower == y)
        compare_interval(label + "endpoint_ratio_corridor",
                         saved["endpoint_ratio_corridor"], ratio)
        compare_interval(label + "first_M_source_corridor",
                         saved["first_M_source_corridor"], prefix)
        compare_interval(label + "near_alignment_source_interval",
                         saved["near_alignment_source_interval"], near)
        compare_interval(label + "source_interval_intersection",
                         saved["source_interval_intersection"], overlap)

        native_gate = m % 3 != 0
        upper_excludes = ratio.upper < KAPPA_MIN
        relaxed_pass = not overlap.empty
        all_pass = native_gate and relaxed_pass
        predicates = {
            "kappa_upper_strictly_below_1023_over_1024": upper_excludes,
            "m_mod_3": m % 3,
            "necessary_mod_3_attachment_passes": native_gate,
            "relaxed_source_overlap_nonempty": relaxed_pass,
            "all_tested_necessary_conditions_pass": all_pass,
        }
        disposition = ("UNRESOLVED_RELAXED_PASS" if all_pass
                       else "EXCLUDED_AT_SPECIFIED_FIRST_LOW_CUT")
        reasons = []
        if not relaxed_pass:
            reasons.append("empty_first_low_and_near_alignment_source_intersection")
        if not native_gate:
            reasons.append("divisible_by_three_state_after_positive_prefix_odd_count")
        check(label + "producer_predicates", saved["predicates"] == predicates)
        check(label + "producer_disposition", saved["disposition"] == disposition)
        check(label + "producer_exclusion_reasons",
              saved["exclusion_reasons"] == reasons)
        expected_checks = {
            "receipt_parameters_match": True,
            "selected_endpoint_matches": True,
            "selected_odd_count_matches": True,
            "all_selected_states_above_two": True,
            "correction_product_matches_affine_ratio": True,
        }
        check(label + "producer_checks", saved["checks"] == expected_checks)
        check(label + "producer_case_status", saved["status"] == "PASS")
        check(label + "no_native_prefix_attainment_claim",
              saved["full_row_native_attachment_established"] is False)
        check(label + "progress_identity_status_counts",
              trace["id"] == ident and trace["status"] == "PASS"
              and trace["native_transitions"] == length
              and trace["cumulative_native_transitions"] == transitions)
        compare_fraction(label + "progress_C_tail", trace["C_tail"], tail)
        check(label + "progress_ratio_upper_display",
              Decimal(trace["kappa_upper_descriptive"])
              == Decimal(decimal(ratio.upper, 40)))
        check(label + "progress_predicates_and_disposition",
              trace["predicates"] == predicates
              and trace["disposition"] == disposition)

        cases.append({
            "id": ident,
            "m": m, "L": length, "q": q, "y": y, "j": j, "p": p,
            "native_transitions": length,
            "word": word,
            "states_sha256_of_compact_json": sha256(
                json.dumps(states, separators=(",", ":")).encode()
            ).hexdigest(),
            "minimum_selected_state": min(states),
            "affine_numerator": str(rho),
            "C_tail": fraction_record(tail),
            "endpoint_ratio_corridor": ratio.record(),
            "first_M_source_corridor": prefix.record(),
            "near_alignment_source_interval": near.record(),
            "source_interval_intersection": overlap.record(),
            "bounded_integer_source_interval": bounded.integers(),
            "necessary_mod_3_attachment_passes": native_gate,
            "tail_selector_passes": tail_selected,
            "kappa_upper_minus_threshold": fraction_record(ratio.upper - KAPPA_MIN),
            "disposition": disposition,
            "exclusion_reasons": reasons,
            "full_row_native_attachment_established": False,
        })

    summary = {
        "verified_selected_suffixes": len(cases),
        "excluded_at_specified_first_low_cut": sum(
            c["disposition"] == "EXCLUDED_AT_SPECIFIED_FIRST_LOW_CUT" for c in cases
        ),
        "unresolved_relaxed_passes": sum(
            c["disposition"] == "UNRESOLVED_RELAXED_PASS" for c in cases
        ),
    }
    check("domain.exact_native_transition_budget",
          transitions == evidence["native_transitions"] == 239)
    check("domain.preregistered_limits",
          evidence["limits"] == {
              "records": 3, "native_transitions": 239,
              "wall_seconds": 30, "memory_bytes": 256 * 1024**2,
          })
    check("summary.producer_summary_matches", evidence["summary"] == summary)
    check("summary.producer_status", evidence["status"] == "PASS")
    check("summary.completed_within_wall_limit", time.monotonic() - started < 30)
    return {
        "preregistration_commit_recorded_by_producer":
            evidence["preregistration_commit"],
        "input_sha256": {
            "run.md": digest(HERE / "run.md"),
            "recovery-records.json": digest(evidence_path),
            "recovery-progress.jsonl": digest(progress_path),
            "data/sr-recovery-envelope/verification.json": digest(source_path),
            Path(__file__).name: digest(Path(__file__)),
        },
        "summary": summary,
    }


def main():
    report = {
        "status": "ERROR",
        "scope": "Independent replay of exactly three preregistered suffix records",
        "producer_imported_or_implementation_consulted": False,
        "native_transitions": 0,
        "source_candidates_enumerated": 0,
        "inherited_recovery_catalogue_replayed": False,
        "limitations": [
            "The inherited receipt's exhaustive coverage is cited, not rerun.",
            "Only the stated first-low cut and signature are tested.",
            "A nonempty real or integer corridor does not supply a native prefix.",
            "No global endpoint nonattainment, uniqueness, or optimum is established.",
        ],
    }
    try:
        if hasattr(signal, "alarm"):
            signal.alarm(30)
        try:
            import resource
            resource.setrlimit(resource.RLIMIT_AS, (256 * 1024**2, 256 * 1024**2))
        except (ImportError, ValueError):
            pass
        report.update(run())
        report["status"] = "PASS" if all(c["pass"] for c in checks) else "FAIL"
    except Exception as error:
        report["error"] = repr(error)
    finally:
        if hasattr(signal, "alarm"):
            signal.alarm(0)
        report["native_transitions"] = transitions
        report["checks_total"] = len(checks)
        report["checks_passed"] = sum(c["pass"] for c in checks)
        report["failed_checks"] = [c["name"] for c in checks if not c["pass"]]
        report["checks"] = checks
        report["cases"] = cases
        report["elapsed_seconds"] = time.monotonic() - started
        temporary = OUT.with_suffix(".tmp")
        temporary.write_text(json.dumps(report, indent=2) + "\n")
        temporary.replace(OUT)
        print(json.dumps({
            "status": report["status"],
            "checks_passed": report["checks_passed"],
            "checks_total": report["checks_total"],
            "native_transitions": transitions,
            "failed_checks": report["failed_checks"],
            "error": report.get("error"),
            "receipt": str(OUT),
        }))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())

