"""Replay exactly three preregistered inherited recovery records.

This checks selected suffixes and necessary first-low prefix conditions.
It does not construct a 485/306 prefix, search for a new seed, or replay
the recovery catalogue. All mathematical decisions use exact fractions.
"""

from __future__ import annotations

import hashlib
import json
import os
from dataclasses import dataclass
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path
import resource
import time
import traceback


HERE = Path(__file__).resolve().parent
RECEIPT = HERE.parents[6] / "data/sr-recovery-envelope/verification.json"
OUTPUT = HERE / "recovery-records.json"
PROGRESS = HERE / "recovery-progress.jsonl"
PREREGISTRATION_COMMIT = "db56e6d49f7629150f80000f6acc11ac0dba37be"
M = 2256663
B = 78533882356
THETA = Fraction(3**306, 2**485)
G = 1 - THETA
A = Fraction(3 * M + 1, 3 * M)
ALIGNMENT_LOWER = Fraction(1023, 1024)
ALIGNMENT_UPPER = Fraction(1025, 1024)
MAX_TRANSITIONS = 239
MAX_SECONDS = 30
MAX_MEMORY = 256 * 1024 * 1024

RECORDS = (
    {
        "id": "phase_a_maximum",
        "label": "Phase A maximum",
        "phase_index": 0,
        "receipt_record": "maximum",
        "m": 159487,
        "L": 35,
        "q": 32,
        "y": 8601188876,
    },
    {
        "id": "phase_b_maximum",
        "label": "Phase B maximum",
        "phase_index": 1,
        "receipt_record": "maximum",
        "m": 1988859,
        "L": 83,
        "q": 62,
        "y": 78457189112,
    },
    {
        "id": "phase_b_longest_at_peak",
        "label": "Phase B longest record at its printed peak",
        "phase_index": 1,
        "receipt_record": "longest",
        "m": 1723519,
        "L": 121,
        "q": 85,
        "y": 23285935970,
    },
)


def exact(value: Fraction | int) -> dict:
    value = Fraction(value)
    with localcontext() as context:
        context.prec = 40
        display = str(Decimal(value.numerator) / Decimal(value.denominator))
    return {
        "numerator": str(value.numerator),
        "denominator": str(value.denominator),
        "decimal_40_digits_descriptive_only": display,
    }


@dataclass(frozen=True)
class Interval:
    lower: Fraction
    upper: Fraction
    lower_closed: bool
    upper_closed: bool

    @property
    def empty(self) -> bool:
        return self.lower > self.upper or (
            self.lower == self.upper
            and not (self.lower_closed and self.upper_closed)
        )

    def encoded(self) -> dict:
        return {
            "lower": exact(self.lower),
            "upper": exact(self.upper),
            "lower_closed": self.lower_closed,
            "upper_closed": self.upper_closed,
            "empty": self.empty,
        }


def intersection(left: Interval, right: Interval) -> Interval:
    lower = max(left.lower, right.lower)
    upper = min(left.upper, right.upper)
    lower_closed = all(
        interval.lower != lower or interval.lower_closed
        for interval in (left, right)
    )
    upper_closed = all(
        interval.upper != upper or interval.upper_closed
        for interval in (left, right)
    )
    return Interval(lower, upper, lower_closed, upper_closed)


def save(evidence: dict) -> None:
    temporary = OUTPUT.with_suffix(".json.tmp")
    with temporary.open("w", encoding="utf-8") as handle:
        json.dump(evidence, handle, indent=2)
        handle.write("\n")
        handle.flush()
        os.fsync(handle.fileno())
    temporary.replace(OUTPUT)


def main() -> None:
    if OUTPUT.exists() or PROGRESS.exists():
        raise FileExistsError("Preserve existing evidence; this producer will not overwrite it.")
    resource.setrlimit(resource.RLIMIT_AS, (MAX_MEMORY, MAX_MEMORY))
    start = time.monotonic()
    transitions = 0
    receipt_bytes = RECEIPT.read_bytes()
    receipt = json.loads(receipt_bytes)
    assert receipt["status"] == "PASS"
    assert receipt["phases"][1]["cap_exclusive"] == M
    assert receipt["phases"][1]["start_cap"] == B
    evidence = {
        "status": "RUNNING",
        "preregistration_commit": PREREGISTRATION_COMMIT,
        "scope": "Three inherited suffix records; necessary first-M prefix conditions only",
        "source_receipt": "data/sr-recovery-envelope/verification.json",
        "source_receipt_sha256": hashlib.sha256(receipt_bytes).hexdigest(),
        "limits": {
            "records": 3,
            "native_transitions": MAX_TRANSITIONS,
            "wall_seconds": MAX_SECONDS,
            "memory_bytes": MAX_MEMORY,
        },
        "constants": {
            "M": M,
            "B": B,
            "theta": exact(THETA),
            "g": exact(G),
            "A": exact(A),
            "alpha": exact(Fraction(1, 1024) / G),
            "near_alignment_endpoint_ratio": Interval(
                ALIGNMENT_LOWER, ALIGNMENT_UPPER, True, True
            ).encoded(),
        },
        "claims_not_established": [
            "Existence of a full 485/306 native prefix for a retained suffix",
            "A unique maximizing record or globally unattainable endpoint",
            "An optimal root-alignment bound or any occupancy distribution",
        ],
        "cases": [],
    }
    save(evidence)
    with PROGRESS.open("x", encoding="utf-8") as progress:
        try:
            for specification in RECORDS:
                case = {"input": dict(specification), "status": "RUNNING"}
                evidence["cases"].append(case)
                inherited = receipt["phases"][specification["phase_index"]][
                    specification["receipt_record"]
                ]
                m, L, q, y = (specification[key] for key in ("m", "L", "q", "y"))
                assert (inherited["seed"], inherited["peak_step"], inherited["peak_odds"], inherited["peak"]) == (m, L, q, y)
                j, p = 485 - L, 306 - q
                assert m & 1 and 2 < m < M and j >= 138 and p > 0
                states = [m]
                word = []
                odd_clocks = []
                product = Fraction(1)
                case["states"] = states
                case["odd_source_clocks"] = odd_clocks
                for clock in range(L):
                    assert time.monotonic() - start < MAX_SECONDS
                    assert transitions < MAX_TRANSITIONS
                    value = states[-1]
                    odd = value & 1
                    word.append(str(odd))
                    if odd:
                        odd_clocks.append(clock)
                        product *= Fraction(3 * value + 1, 3 * value)
                        following = (3 * value + 1) // 2
                    else:
                        following = value // 2
                    states.append(following)
                    transitions += 1
                tail = Fraction(2**L * y, 3**q * m)
                checks = {
                    "receipt_parameters_match": True,
                    "selected_endpoint_matches": states[-1] == y,
                    "selected_odd_count_matches": len(odd_clocks) == q,
                    "all_selected_states_above_two": min(states) > 2,
                    "correction_product_matches_affine_ratio": product == tail,
                }
                assert all(checks.values())
                prefix_bound = A**p
                source_upper = Fraction(2**j * m, 3**p)
                source_corridor = Interval(source_upper / prefix_bound, source_upper, True, False)
                near_alignment = Interval(Fraction(1024 * y, 1025), Fraction(1024 * y, 1023), True, True)
                overlap = intersection(source_corridor, near_alignment)
                kappa_lower = THETA * tail
                kappa_upper = kappa_lower * prefix_bound
                correction_excluded = kappa_upper < ALIGNMENT_LOWER
                mod3_pass = m % 3 != 0
                if correction_excluded:
                    assert overlap.empty
                retained = not overlap.empty and mod3_pass
                exclusions = []
                if overlap.empty:
                    exclusions.append("empty_first_low_and_near_alignment_source_intersection")
                if not mod3_pass:
                    exclusions.append("divisible_by_three_state_after_positive_prefix_odd_count")
                case.update({
                    "status": "PASS",
                    "checks": checks,
                    "word": "".join(word),
                    "odd_sources": [states[clock] for clock in odd_clocks],
                    "prefix_length_j": j,
                    "prefix_odd_count_p": p,
                    "C_tail": exact(tail),
                    "C_tail_from_actual_odd_sources": exact(product),
                    "prefix_correction_upper_A_to_p": exact(prefix_bound),
                    "endpoint_ratio_corridor": Interval(kappa_lower, kappa_upper, False, True).encoded(),
                    "first_M_source_corridor": source_corridor.encoded(),
                    "near_alignment_source_interval": near_alignment.encoded(),
                    "source_interval_intersection": overlap.encoded(),
                    "predicates": {
                        "kappa_upper_strictly_below_1023_over_1024": correction_excluded,
                        "m_mod_3": m % 3,
                        "necessary_mod_3_attachment_passes": mod3_pass,
                        "relaxed_source_overlap_nonempty": not overlap.empty,
                        "all_tested_necessary_conditions_pass": retained,
                    },
                    "disposition": "UNRESOLVED_RELAXED_PASS" if retained else "EXCLUDED_AT_SPECIFIED_FIRST_LOW_CUT",
                    "exclusion_reasons": exclusions,
                    "full_row_native_attachment_established": False,
                })
                evidence["native_transitions"] = transitions
                evidence["elapsed_seconds"] = time.monotonic() - start
                save(evidence)
                record = {
                    "id": specification["id"],
                    "status": "PASS",
                    "native_transitions": L,
                    "cumulative_native_transitions": transitions,
                    "C_tail": exact(tail),
                    "kappa_upper_descriptive": exact(kappa_upper)["decimal_40_digits_descriptive_only"],
                    "predicates": case["predicates"],
                    "disposition": case["disposition"],
                    "elapsed_seconds": time.monotonic() - start,
                }
                line = json.dumps(record)
                progress.write(line + "\n")
                progress.flush()
                os.fsync(progress.fileno())
                print(line, flush=True)
            assert len(evidence["cases"]) == 3 and transitions == MAX_TRANSITIONS
            assert time.monotonic() - start < MAX_SECONDS
            evidence["status"] = "PASS"
            evidence["native_transitions"] = transitions
            evidence["elapsed_seconds"] = time.monotonic() - start
            evidence["summary"] = {
                "verified_selected_suffixes": 3,
                "excluded_at_specified_first_low_cut": sum(
                    case["disposition"] == "EXCLUDED_AT_SPECIFIED_FIRST_LOW_CUT"
                    for case in evidence["cases"]
                ),
                "unresolved_relaxed_passes": sum(
                    case["disposition"] == "UNRESOLVED_RELAXED_PASS"
                    for case in evidence["cases"]
                ),
            }
            save(evidence)
        except BaseException as error:
            evidence["status"] = "FAIL"
            evidence["error"] = {"type": type(error).__name__, "message": str(error), "traceback": traceback.format_exc()}
            evidence["native_transitions"] = transitions
            evidence["elapsed_seconds"] = time.monotonic() - start
            save(evidence)
            line = json.dumps({"status": "FAIL", "error": str(error), "native_transitions": transitions})
            progress.write(line + "\n")
            progress.flush()
            os.fsync(progress.fileno())
            print(line, flush=True)
            raise


if __name__ == "__main__":
    main()
