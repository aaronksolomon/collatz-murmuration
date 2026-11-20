"""One preregistered forced-pair comparison; zero native transitions.

Reads the already verified Phase A record and retains its floor-only pass.
All outcome decisions are exact. No binary word or trajectory is generated.
"""

from __future__ import annotations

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
SOURCE = HERE / "recovery-records.json"
OUTPUT = HERE / "forced-pairs.json"
PROGRESS = HERE / "forced-pairs-progress.jsonl"
PREREGISTRATION_COMMIT = "1dc9f09fb2f8d56d15966d71aed9153f0ecdbcd4"
MAX_SECONDS = 10
MAX_MEMORY = 128 * 1024 * 1024


def fraction_from_saved(value: dict) -> Fraction:
    return Fraction(int(value["numerator"]), int(value["denominator"]))


def exact(value: Fraction | int) -> dict:
    value = Fraction(value)
    with localcontext() as context:
        context.prec = 50
        display = str(Decimal(value.numerator) / Decimal(value.denominator))
    return {
        "numerator": str(value.numerator),
        "denominator": str(value.denominator),
        "decimal_50_digits_descriptive_only": display,
    }


def sign(value: Fraction) -> str:
    return "positive" if value > 0 else "negative" if value < 0 else "zero"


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
    evidence = {
        "status": "RUNNING",
        "preregistration_commit": PREREGISTRATION_COMMIT,
        "scope": "One fixed Phase A record and its necessary first-M forced-pair bound",
        "limits": {"fixed_records": 1, "native_transitions": 0, "wall_seconds": MAX_SECONDS, "memory_bytes": MAX_MEMORY},
        "native_transitions": 0,
        "binary_word_enumeration": False,
        "source_scan": False,
        "full_row_native_attachment_established": False,
    }
    save(evidence)
    with PROGRESS.open("x", encoding="utf-8") as progress:
        def emit(record: dict) -> None:
            line = json.dumps(record)
            progress.write(line + "\n")
            progress.flush()
            os.fsync(progress.fileno())
            print(line, flush=True)

        emit({"event": "start", "record": "phase_a_maximum", "native_transitions": 0, "preregistration_commit": PREREGISTRATION_COMMIT})
        try:
            source_bytes = SOURCE.read_bytes()
            source = json.loads(source_bytes)
            assert source["status"] == "PASS"
            candidates = [case for case in source["cases"] if case["input"]["id"] == "phase_a_maximum"]
            assert len(candidates) == 1
            saved = candidates[0]
            m, L, q, y = (saved["input"][key] for key in ("m", "L", "q", "y"))
            assert (m, L, q, y) == (159487, 35, 32, 8601188876)
            M = 2256663
            j, p = 485 - L, 306 - q
            h = max(0, p - (j + 1) // 2)
            single_count = p - 2 * h
            theta = Fraction(3**306, 2**485)
            A = Fraction(3 * M + 1, 3 * M)
            B2 = 1 + Fraction(2, 9 * M + 3)
            P2 = 1 + Fraction(5, 9 * M)
            threshold = Fraction(1023, 1024)
            tail = fraction_from_saved(saved["C_tail"])
            tail_formula = Fraction(2**L * y, 3**q * m)
            old_cap = A**p
            new_cap = A**single_count * P2**h
            old_upper = theta * tail * old_cap
            saved_old_upper = fraction_from_saved(saved["endpoint_ratio_corridor"]["upper"])
            new_upper = theta * tail * new_cap
            compact_upper = Fraction(y * (3 * M + 1)**176 * (9 * M + 5)**49, 2**450 * m * M**225)
            old_excess = old_upper - threshold
            reduction = old_upper - new_upper
            new_margin = threshold - new_upper
            checks = {
                "saved_record_parameters_match": True,
                "saved_tail_matches_exact_closed_formula": tail == tail_formula,
                "forced_pair_count_is_49": h == 49,
                "remaining_single_count_is_176": single_count == 176,
                "pair_factor_identity_at_M": A * B2 == P2,
                "pair_factor_is_stricter_than_two_floor_factors": P2 < A**2,
                "old_upper_matches_saved_fraction": old_upper == saved_old_upper,
                "saved_floor_only_overlap_was_nonempty": not saved["source_interval_intersection"]["empty"],
                "saved_floor_only_modulo_three_gate_passed": saved["predicates"]["necessary_mod_3_attachment_passes"],
                "old_upper_is_strictly_above_threshold": old_excess > 0,
                "new_upper_matches_compact_cross_product_formula": new_upper == compact_upper,
            }
            assert all(checks.values())
            assert time.monotonic() - start < MAX_SECONDS
            rejected = new_upper < threshold
            evidence.update({
                "status": "PASS",
                "source_evidence": SOURCE.name,
                "source_evidence_sha256": hashlib.sha256(source_bytes).hexdigest(),
                "input": {"m": m, "L": L, "q": q, "y": y, "j": j, "p": p, "M": M, "h": h, "unpaired_odd_count": single_count},
                "checks": checks,
                "theta": exact(theta),
                "A": exact(A),
                "B2": exact(B2),
                "P2": exact(P2),
                "C_tail": exact(tail),
                "C_tail_closed_formula": exact(tail_formula),
                "floor_only_prefix_correction_cap": exact(old_cap),
                "forced_pair_prefix_correction_cap": exact(new_cap),
                "threshold": exact(threshold),
                "floor_only_kappa_upper": exact(old_upper),
                "forced_pair_kappa_upper": exact(new_upper),
                "old_upper_minus_threshold": exact(old_excess),
                "old_upper_minus_new_upper": exact(reduction),
                "threshold_minus_new_upper": exact(new_margin),
                "signs": {
                    "old_upper_minus_threshold": sign(old_excess),
                    "old_upper_minus_new_upper": sign(reduction),
                    "threshold_minus_new_upper": sign(new_margin),
                },
                "forced_pair_upper_strictly_below_1023_over_1024": rejected,
                "original_floor_only_pass_preserved": True,
                "disposition": "FLOOR_ONLY_PASS_REJECTED_AT_SPECIFIED_FIRST_M_CUT" if rejected else "UNRESOLVED_AFTER_FORCED_PAIR_BOUND",
                "scope_limit": "The selected suffix is excluded only when it is the first odd source below M with the forced full-row prefix signature; other earlier low cuts and global endpoint attainability remain open.",
                "elapsed_seconds": time.monotonic() - start,
            })
            save(evidence)
            emit({
                "event": "complete",
                "status": evidence["status"],
                "record": "phase_a_maximum",
                "native_transitions": 0,
                "checks_passed": len(checks),
                "old_kappa_upper_descriptive": exact(old_upper)["decimal_50_digits_descriptive_only"],
                "new_kappa_upper_descriptive": exact(new_upper)["decimal_50_digits_descriptive_only"],
                "reduction_descriptive": exact(reduction)["decimal_50_digits_descriptive_only"],
                "new_margin_descriptive": exact(new_margin)["decimal_50_digits_descriptive_only"],
                "signs": evidence["signs"],
                "disposition": evidence["disposition"],
                "elapsed_seconds": evidence["elapsed_seconds"],
            })
        except BaseException as error:
            evidence.update({"status": "FAIL", "error": {"type": type(error).__name__, "message": str(error), "traceback": traceback.format_exc()}, "elapsed_seconds": time.monotonic() - start})
            save(evidence)
            emit({"event": "error", "status": "FAIL", "error": str(error), "native_transitions": 0})
            raise


if __name__ == "__main__":
    main()
