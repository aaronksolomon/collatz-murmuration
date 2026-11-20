"""Independent fixed replay of ONYX4's one supplied small-source window.

No ONYX producer code is read or imported. This script reads only the pinned
data record at key 11750041759, follows exactly 485 native transitions, and
records the stated conditional singleton consequence without enumeration.
"""

from __future__ import annotations

import argparse
from decimal import Decimal, localcontext
from fractions import Fraction
import hashlib
import json
import os
from pathlib import Path
import resource
import time
import traceback


HERE = Path(__file__).resolve().parent
DEFAULT_SOURCE = HERE.parent / "2026-11-19-sr04-ONYX4-02-files/delay-witnesses.json"
OUTPUT = HERE / "small-source-uptake.json"
PROGRESS = HERE / "small-source-uptake-progress.jsonl"
SOURCE_BLOB = "80b0225940949a2a9568ae34bbfbc42c981048dd"
WORK_BLOB = "c3946c4553710b8b76c487bc0889d7931935a508"
PREREGISTRATION_COMMIT = "a423324e8e731c27ed15d738c6376d892e58b971"
RUN_BLOB = "6c38a8381329e7a95ed958eba0732b7932e31a9d"
X = 11750041759
EXPECTED_Y = 11738036600
N = 485
U = 306
M = 2256663
B = 78533882356
MAX_SECONDS = 30
MAX_MEMORY = 128 * 1024 * 1024


def exact(value: Fraction | int) -> dict:
    value = Fraction(value)
    return {"numerator": str(value.numerator), "denominator": str(value.denominator)}


def save(evidence: dict) -> None:
    temporary = OUTPUT.with_suffix(".json.tmp")
    with temporary.open("w", encoding="utf-8") as handle:
        json.dump(evidence, handle, indent=2)
        handle.write("\n")
        handle.flush()
        os.fsync(handle.fileno())
    temporary.replace(OUTPUT)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    args = parser.parse_args()
    if OUTPUT.exists() or PROGRESS.exists():
        raise FileExistsError("Preserve existing verification evidence; overwriting is disabled.")
    resource.setrlimit(resource.RLIMIT_AS, (MAX_MEMORY, MAX_MEMORY))
    start = time.monotonic()
    evidence = {
        "status": "RUNNING",
        "role": "Independent verification of ONYX-owned supplied data; not witness discovery",
        "source_pins": {
            "witness_data_git_blob": SOURCE_BLOB,
            "onyx_work_git_blob": WORK_BLOB,
            "preregistration_commit": PREREGISTRATION_COMMIT,
            "preregistration_run_git_blob": RUN_BLOB,
        },
        "source_path": str(args.source.resolve()),
        "selected_record_key": str(X),
        "input": {"x": str(X), "steps": N, "expected_odd_count": U, "expected_endpoint": str(EXPECTED_Y), "M": M, "B": B},
        "limits": {"native_transitions": N, "wall_seconds": MAX_SECONDS, "memory_bytes": MAX_MEMORY},
        "native_transitions": 0,
        "checks": [],
        "regenerated_states": [str(X)],
        "regenerated_word": "",
        "producer_code_read_or_imported": False,
        "other_trajectories_replayed": False,
        "component_enumerated": False,
        "redundant_component_delta_bound_computed": False,
    }
    save(evidence)
    with PROGRESS.open("x", encoding="utf-8") as progress:
        def emit(record: dict) -> None:
            line = json.dumps(record)
            progress.write(line + "\n")
            progress.flush()
            os.fsync(progress.fileno())
            print(line, flush=True)

        def check(name: str, predicate: bool, details: dict | None = None) -> None:
            record = {"name": name, "pass": bool(predicate)}
            if details is not None:
                record["details"] = details
            evidence["checks"].append(record)
            if not predicate:
                raise AssertionError(name)

        emit({"event": "start", "x": str(X), "native_transition_limit": N, "source_blob": SOURCE_BLOB})
        try:
            source_bytes = args.source.read_bytes()
            actual_blob = hashlib.sha1(b"blob " + str(len(source_bytes)).encode("ascii") + b"\0" + source_bytes).hexdigest()
            evidence["source_data_sha256"] = hashlib.sha256(source_bytes).hexdigest()
            evidence["observed_source_git_blob"] = actual_blob
            check("pinned_source_git_blob_matches", actual_blob == SOURCE_BLOB)
            saved = json.loads(source_bytes)["witnesses"][str(X)]
            check("selected_saved_entrance_matches", int(saved["x"]) == X)
            check("saved_signature_matches_declared_scope", (saved["n"], saved["u"]) == (N, U))
            saved_states = [int(value) for value in saved["states"]]
            saved_word = saved["word"]
            check("saved_state_and_word_lengths", len(saved_states) == N + 1 and len(saved_word) == N)

            states = [X]
            bits = []
            odd_counts = [0]
            affine_numerators = [0]
            correction = Fraction(1)
            for clock in range(N):
                assert time.monotonic() - start < MAX_SECONDS
                value = states[-1]
                bit = value % 2
                bits.append(str(bit))
                if bit:
                    following = (3 * value + 1) // 2
                    odd_counts.append(odd_counts[-1] + 1)
                    affine_numerators.append(3 * affine_numerators[-1] + 2**clock)
                    correction *= Fraction(3 * value + 1, 3 * value)
                else:
                    following = value // 2
                    odd_counts.append(odd_counts[-1])
                    affine_numerators.append(affine_numerators[-1])
                states.append(following)
                evidence["regenerated_states"].append(str(following))
                evidence["native_transitions"] += 1
            word = "".join(bits)
            evidence["regenerated_word"] = word
            evidence["prefix_odd_counts"] = odd_counts
            y = states[-1]
            matching_states = sum(actual == supplied for actual, supplied in zip(states, saved_states))
            matching_bits = sum(actual == supplied for actual, supplied in zip(word, saved_word))
            check("all_486_states_match_saved", matching_states == N + 1, {"matching_states": matching_states})
            check("all_485_parity_bits_match_saved", matching_bits == N, {"matching_bits": matching_bits})
            check("endpoint_matches_fixed_prediction", y == EXPECTED_Y)
            check("endpoint_matches_saved_record", y == int(saved["y"]))
            check("exactly_306_odd_sources", odd_counts[-1] == U)
            check("all_486_states_above_two", all(value > 2 for value in states))

            first_descent = next((clock for clock in range(1, N + 1) if states[clock] < X), None)
            minimum = min(states)
            minimum_clocks = [clock for clock, value in enumerate(states) if value == minimum]
            odd_minimum = min(states[clock] for clock in range(N) if bits[clock] == "1")
            odd_minimum_clocks = [clock for clock in range(N) if bits[clock] == "1" and states[clock] == odd_minimum]
            check("first_descent_is_121", first_descent == 121)
            check("first_descent_matches_saved", first_descent == saved["first_descent"])
            check("unique_minimum_matches_fixed_prediction", minimum == 445753855 and minimum_clocks == [439])
            check("minimum_matches_saved_record", minimum == int(saved["minimum"]) and minimum_clocks == [saved["minimum_step"]])
            check("odd_minimum_matches_saved_record", odd_minimum == int(saved["minimum_odd"]) and odd_minimum_clocks == [saved["minimum_odd_step"]])

            scores = [U * clock - N * odd_counts[clock] for clock in range(N)]
            maximum_score = max(scores)
            canonical_clocks = [clock for clock, value in enumerate(scores) if value == maximum_score]
            check("canonical_argmax_is_unique_439", canonical_clocks == [439])
            k = canonical_clocks[0]
            check("canonical_cut_has_274_prior_odds", odd_counts[k] == 274)
            check("canonical_cut_matches_saved_record", k == saved["canonical_step"] and states[k] == int(saved["canonical_state"]) and odd_counts[k] == saved["canonical_prefix_odds"])

            two_power = 2**N
            three_power = 3**U
            D = two_power - three_power
            theta = Fraction(three_power, two_power)
            g = Fraction(D, two_power)
            rho = two_power * y - three_power * X
            xi = Fraction(rho, D)
            root_ratio = xi / X
            signed_miss = y - X
            signed_root_offset = root_ratio - 1
            delta = abs(Fraction(X) - xi) / X
            delta_from_endpoint = Fraction(abs(signed_miss) * two_power, D * X)
            correction_from_endpoints = Fraction(two_power * y, three_power * X)
            canonical_numerator = Fraction(3**odd_counts[k] * rho + D * affine_numerators[k], 2**k)

            check("row_denominator_positive_and_matches_saved", D > 0 and D == int(saved["D"]))
            check("word_affine_numerator_matches_endpoint_identity", affine_numerators[-1] == rho)
            check("affine_numerator_matches_saved", rho == int(saved["rho"]))
            check("signed_miss_matches_prediction_and_saved", signed_miss == -12005159 and signed_miss == int(saved["signed_miss"]))
            check("own_rational_root_closes_its_affine_map", Fraction(three_power * xi + rho, two_power) == xi)
            check("own_root_is_strictly_between_zero_and_entrance", 0 < xi < X)
            check("root_gap_matches_endpoint_gap", delta == delta_from_endpoint)
            check("root_gap_matches_saved_exact_fraction", delta == Fraction(int(saved["delta_numerator"]), int(saved["delta_denominator"])))
            check("actual_correction_product_matches_endpoint_fraction", correction == correction_from_endpoints)
            check("actual_correction_product_matches_saved_fraction", correction == Fraction(int(saved["correction_numerator"]), int(saved["correction_denominator"])))
            check("root_ratio_matches_correction_identity", root_ratio == theta * (correction - 1) / g)
            check("canonical_root_numerator_matches_saved", canonical_numerator.denominator == 1 and canonical_numerator.numerator == int(saved["canonical_root_numerator"]))
            check("entrance_is_below_B", 2 < X < B)
            check("all_486_states_above_M", all(value > M for value in states))
            check("exact_gap_is_strictly_between_zero_and_one", 0 < delta < 1)
            check("regenerated_and_saved_words_begin_111", word.startswith("111") and saved_word.startswith("111"))
            check("exactly_485_native_transitions_performed", evidence["native_transitions"] == N)

            with localcontext() as context:
                context.prec = 120
                ln2 = Decimal(2).ln()
                def decimal_value(value: Fraction) -> str:
                    return str(Decimal(value.numerator) / Decimal(value.denominator))
                def log2_fraction(value: Fraction) -> Decimal:
                    return (Decimal(value.numerator).ln() - Decimal(value.denominator).ln()) / ln2
                descriptive = {
                    "precision_digits": 120,
                    "decision_predicates": False,
                    "xi_over_x": decimal_value(root_ratio),
                    "delta_align": decimal_value(delta),
                    "P_align_bits": str(-log2_fraction(delta)),
                    "P_row_bits": str(-log2_fraction(g)),
                    "P_end_bits": str(-log2_fraction(Fraction(abs(signed_miss), X))),
                    "correction": decimal_value(correction),
                }
            assert time.monotonic() - start < MAX_SECONDS
            evidence.update({
                "status": "PASS",
                "checks_passed": len(evidence["checks"]),
                "observed": {
                    "y": str(y), "odd_count": odd_counts[-1],
                    "first_descent": first_descent,
                    "minimum": str(minimum), "minimum_clocks": minimum_clocks,
                    "minimum_odd": str(odd_minimum), "minimum_odd_clocks": odd_minimum_clocks,
                    "canonical_clock": k, "canonical_score": maximum_score,
                    "canonical_state": str(states[k]), "canonical_prefix_odds": odd_counts[k],
                    "remaining_steps": N - k, "remaining_odds": U - odd_counts[k],
                    "initial_parity_prefix": word[:3],
                },
                "exact_diagnostics": {
                    "D": str(D), "rho": str(rho), "theta": exact(theta), "g": exact(g),
                    "xi": exact(xi), "xi_over_x": exact(root_ratio),
                    "signed_miss": str(signed_miss), "signed_root_offset": exact(signed_root_offset),
                    "delta_align": exact(delta), "correction": exact(correction),
                    "canonical_root_numerator": str(canonical_numerator.numerator),
                },
                "descriptive_decimals": descriptive,
                "singleton_consequence": {
                    "status": "Conditional application of accepted A2.4",
                    "graph": "Full native isolated-odd-slide graph, original cut, 2 < source < 2^100",
                    "verified_inputs": ["full native 485/306 path", "survival above two", "source below B", "initial 111"],
                    "argument": "A2.4 allows only k0,k1. Initial gap and first two post-odd gaps are zero, so nonnegativity forces r0=r1=k0=k1=s=0. Only the normal word remains; the cap is below 2^485, so that word has one native representative in the graph.",
                    "component_size": 1,
                    "delta_le_one_needed_for_singleton_argument": False,
                    "component_enumeration_performed": False,
                    "nontrivial_merger_attained": False,
                },
                "disposition": "ACCEPT supplied small-source occupancy, tiny positive alignment precision, and conditional singleton class",
                "excluded_review_scope": ["ONYX generating seed and other windows", "other supplied witness", "global best gap or prevalence", "sharpness of component distortion bound", "uncapped lifts, phase changes, coordinated edits, and single-zero moves"],
                "elapsed_seconds": time.monotonic() - start,
            })
            save(evidence)
            emit({
                "event": "complete", "status": "PASS", "x": str(X), "y": str(y),
                "checks_passed": evidence["checks_passed"], "native_transitions": N,
                "odd_count": U, "minimum": str(minimum), "minimum_clock": k,
                "delta_align_descriptive": descriptive["delta_align"],
                "P_align_bits_descriptive": descriptive["P_align_bits"],
                "P_row_bits_descriptive": descriptive["P_row_bits"],
                "conditional_component_size": 1,
                "elapsed_seconds": evidence["elapsed_seconds"],
            })
        except BaseException as error:
            evidence.update({"status": "FAIL", "error": {"type": type(error).__name__, "message": str(error), "traceback": traceback.format_exc()}, "elapsed_seconds": time.monotonic() - start})
            save(evidence)
            emit({"event": "error", "status": "FAIL", "error": str(error), "native_transitions": evidence["native_transitions"]})
            raise


if __name__ == "__main__":
    main()
