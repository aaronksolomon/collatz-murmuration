"""Bounded, predetermined C5/C6 verification; no candidate search.

Run from the repository root with Python 3.12. The frozen LR02 evaluator is
imported unchanged. All output paths must be new; partial JSONL is preserved.
The governing authorization, limits and outcome tree are in sibling run.md.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
import time
from fractions import Fraction
from pathlib import Path
from typing import Any


OWN = Path(__file__).resolve().parent
REPO = Path(__file__).resolve().parents[7]
BASELINE = "c6668b193b504d5a14bdbd0b7912527ab82abdc4"
EVALUATOR_PATH = (
    "docs/research/integer-admissibility/coordination/rounds/lr02/"
    "2026-11-26-lr02-CPR1-01-files/evaluate.py"
)
SOURCE_BLOBS = {
    EVALUATOR_PATH: "56e62dadf9e3809afb478493cf2896d322008c88",
    "collatz/cycles.py": "8295b66ac1773c2700456e985a1833ed8fe13f25",
    "collatz/word_alignment.py": "ff5af6a797d56c6e8182ecc01c69b54d6bae902f",
}
OUTPUT_NAMES = (
    "requests.jsonl",
    "witnesses-01.jsonl",
    "phase-checks.jsonl",
    "checks.json",
)
MAX_REQUESTS = 24
MAX_LENGTH = 34
MAX_CUTS = 1000
MAX_SECONDS = 30
MAX_BYTES = 5_000_000
STARTED = time.monotonic()
COUNTS = {
    "requests": 0,
    "evaluated_objects": 0,
    "cut_records": 0,
    "exact_checks": 0,
    "paid_actual_rotations": 0,
    "failed_actual_rotation_joins": 0,
    "ordinary_address_bound_cases": 0,
    "retained_band_nonclosure_objects": 0,
    "survival_guard_cases": 0,
    "closure_objects": 0,
    "ascending_objects": 0,
    "padded_family_survival_mismatches": 0,
}
CONTEXT: dict[str, Any] = {}
WRITTEN_BYTES = 0


def require(condition: bool, message: str) -> None:
    COUNTS["exact_checks"] += 1
    if not condition:
        raise ArithmeticError(message)


def resource_check() -> None:
    if time.monotonic() - STARTED > MAX_SECONDS:
        raise RuntimeError("Preregistered 30-second wall limit reached.")
    if COUNTS["requests"] > MAX_REQUESTS or COUNTS["cut_records"] > MAX_CUTS:
        raise RuntimeError("Preregistered count limit reached.")


def fraction_record(value: Fraction | int) -> dict[str, str]:
    value = Fraction(value)
    return {"numerator": str(value.numerator), "denominator": str(value.denominator)}


def read_fraction(value: dict[str, str]) -> Fraction:
    return Fraction(int(value["numerator"]), int(value["denominator"]))


def valuation(value: int, prime: int) -> int:
    if value == 0:
        raise ValueError("Zero valuation must be handled as the closure branch.")
    value = abs(value)
    count = 0
    while value % prime == 0:
        value //= prime
        count += 1
    return count


def prime_to_six(value: int) -> int:
    value = abs(value)
    if value == 0:
        raise ValueError("Zero has no prime-to-six part in this checker.")
    for prime in (2, 3):
        while value % prime == 0:
            value //= prime
    return value


def source_receipt() -> list[dict[str, str]]:
    receipt = []
    for name, expected in SOURCE_BLOBS.items():
        data = (REPO / name).read_bytes()
        actual = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        require(actual == expected, f"Frozen source blob changed: {name}")
        receipt.append({
            "path": name,
            "git_blob": actual,
            "sha256": hashlib.sha256(data).hexdigest(),
        })
    return receipt


def provenance(generator: str, phase: str, reason: str, contrast: str, **extra: Any) -> dict:
    return {
        "generator": generator,
        "phase": phase,
        "reason": reason,
        "prior_coverage": "Fixed illustration; no uniform-alignment claim or candidate search.",
        "contrast": contrast,
        "source_commit": BASELINE,
        "governing_record": "2026-11-30-lr03-CHERT3-01-files/run.md",
        **extra,
    }


def fixed_requests() -> list[dict]:
    word = "00110111"
    result = [{
        "seed": "108", "offset": 0, "length": 8, "expected_row": [8, 5],
        "provenance": provenance(
            "inherited-108-control", "original actual entrance",
            "Preserve the inherited aligned native path and its failed low-state cyclic join.",
            "Separately admitted rotations below.",
            fixture="108-seed",
            source_path="docs/research/integer-admissibility/coordination/rounds/lr01/2026-11-23-lr01-CHERT1-03-work.md",
        ),
    }]
    for shift in range(8):
        result.append({
            "word": word[shift:] + word[:shift], "expected_row": [8, 5],
            "provenance": provenance(
                "fixed-rotation-of-inherited-108-word", f"chronological left rotation {shift}",
                "Replay each displayed rotation at its own least native address.",
                "A rotated native address is not the corresponding actual visit of the 108 path.",
                fixture=f"108-rotation-{shift}", parent_word=word, shift=shift,
                source_path="docs/research/integer-admissibility/coordination/rounds/lr01/2026-11-23-lr01-CHERT1-03-work.md",
            ),
        })
    result.extend([
        {
            "word": word, "lift": 1, "expected_row": [8, 5],
            "provenance": provenance(
                "fixed-higher-lift", "original cut, lift 1",
                "Verify actual-lift semantics and phase identities beyond the least representative.",
                "Same word at least entrance 108 versus observed entrance 364.",
                fixture="108-lift-1", parent_word=word,
            ),
        },
        {
            "seed": "19", "offset": 0, "length": 8, "expected_row": [8, 5],
            "provenance": provenance(
                "inherited-19-to-20-control", "original actual entrance",
                "Exercise ascending endpoint and out-of-band root-share behavior.",
                "Ascending direction does not itself imply membership in a retained raw band.",
                fixture="19-overshoot",
            ),
        },
        {
            "word": "01", "expected_row": [2, 1],
            "provenance": provenance(
                "trivial-closure-control", "even cut of the 2-to-1-to-2 cycle",
                "Exercise zero displacement and all-cut admission without claiming nontrivial survival.",
                "Exact closure must remain separate from above-two survival.",
                fixture="01-closure",
            ),
        },
    ])
    for k in (0, 2, 8, 32):
        result.append({
            "seed": str(6 * (1 << k)), "offset": 0, "length": k + 2,
            "lift": 1, "expected_row": [k + 2, 1],
            "provenance": provenance(
                "explicit-single-heavy-visit-family", f"original cut, k={k}, actual lift 1",
                "Preserve one source-3 visit, no source repeats, and exactly decaying raw alignment.",
                "Actual entrance survives; the least representative reaches 1 and 2.",
                fixture=f"padded-6-{k}", k=k, generating_word="0^k01",
                exact_share="1/(12*2^k-9)",
            ),
        })
    require(len(result) <= MAX_REQUESTS, "Too many predetermined requests.")
    return result


def native_check(start: int, word: str) -> tuple[list[int], dict | None]:
    states = [start]
    value = start
    for index, character in enumerate(word):
        observed = value & 1
        expected = int(character)
        if observed != expected:
            return states, {
                "index": index, "state": str(value),
                "expected_parity": expected, "actual_parity": observed,
            }
        value = (3 * value + 1) // 2 if observed else value // 2
        states.append(value)
    return states, None


def stream_json(handle: Any, record: dict) -> None:
    global WRITTEN_BYTES
    resource_check()
    line = json.dumps(record, sort_keys=True, separators=(",", ":")) + "\n"
    size = len(line.encode("utf-8"))
    if WRITTEN_BYTES + size > MAX_BYTES - 20_000:
        raise RuntimeError("Preregistered evidence-byte limit reached.")
    handle.write(line)
    handle.flush()
    WRITTEN_BYTES += size


def verify_object(obj: dict, request_index: int, object_kind: str, phase_file: Any, affine_fn: Any) -> None:
    COUNTS["evaluated_objects"] += 1
    word = obj["word"]
    n = len(word)
    u = word.count("1")
    require(n <= MAX_LENGTH, "Word length exceeds preregistration.")
    states = [int(value) for value in obj["states"]]
    x, y = states[0], states[-1]
    d = y - x
    theta = Fraction(3**u, 1 << n)
    g = 1 - theta
    determinant = (1 << n) - 3**u
    rho = int(obj["rho"])
    root = Fraction(rho, determinant)
    delta = abs(1 - root / x)
    beta = Fraction(rho, 1 << n)
    require(theta < 1, "Fixture is not a contracting row.")
    require(read_fraction(obj["root_relative_error"]) == delta, "Evaluator error differs.")
    require(int(obj["signed_miss"]) == -d, "Signed-miss convention differs.")
    require(beta <= Fraction(3, 2)**u - 1, "Inherited numerator maximum failed.")
    if d == 0:
        COUNTS["closure_objects"] += 1
    elif d > 0:
        COUNTS["ascending_objects"] += 1
    if d and delta < 1:
        COUNTS["retained_band_nonclosure_objects"] += 1
        require(abs(d) <= delta * beta / (1 - delta), "Aligned displacement cap failed.")
    s = valuation(d, 2) if d else None
    d_v3 = valuation(d, 3) if d else None
    correction_prefix = Fraction(1)
    prefix_odd = 0
    previous_v3 = None
    for j in range(n + 1):
        CONTEXT.update(request_index=request_index, object_kind=object_kind, cut=j)
        resource_check()
        m = states[j]
        rotated = word[j:] + word[:j]
        affine = affine_fn(tuple(map(int, rotated)))
        rotated_rho = affine.offset
        rotated_root = Fraction(rotated_rho, determinant)
        require(affine.fixed_point_denominator == determinant, "Rotated row changed.")
        alpha = Fraction(3**prefix_odd, 1 << j)
        require(m == alpha * x * correction_prefix, "Prefix correction product failed.")
        require(rotated_root == m + alpha * d / g, "Rotated rational root formula failed.")
        signed_error = 1 - root / x
        require(1 - rotated_root / m == signed_error / correction_prefix, "Signed error transport failed.")
        require(abs(1 - rotated_root / m) <= delta, "Real error increased at a cut.")
        for epsilon in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)):
            if delta <= epsilon:
                require(1 - epsilon <= rotated_root / m <= 1 + epsilon, "Fixed raw band failed to transport.")

        actual_rotated_states, mismatch = native_check(m, rotated)
        paid = d % (1 << j) == 0
        require((mismatch is None) == paid, "Whole-rotation admission criterion failed.")
        if d:
            require(paid == (j <= s), "Paid cuts are not the valuation initial segment.")
        else:
            require(paid, "A closing cut was not admitted.")

        q = 1 << (n - j)
        suffix_odd = u - prefix_odd
        t = (-d * pow(3**suffix_odd, -1, 1 << j)) % (1 << j) if j else 0
        residue = (-rotated_rho * pow(3**u, -1, 1 << n)) % (1 << n)
        least_address = residue or (1 << n)
        require((m + q * t - least_address) % (1 << n) == 0, "Rotated address residue formula failed.")
        require((d + 3**suffix_odd * t) % (1 << j) == 0, "Endpoint-dependent seam congruence failed.")
        rotated_least_states, least_mismatch = native_check(least_address, rotated)
        require(least_mismatch is None, "Calculated least rotated address is not native.")
        bound_case = bool(d and j > s and 0 < m < q)
        if 0 < m < q:
            require(least_address == m + q * t, "Ordinary lift equality failed under its height guard.")
        if d and j > s:
            require(t > 0 and valuation(t, 2) == s, "Lift valuation differs from displacement valuation.")
        if bound_case:
            COUNTS["ordinary_address_bound_cases"] += 1
            bound = m + (1 << (n - j + s))
            require(least_address >= bound, "Ordinary address lower bound failed.")
            require(rotated_root / least_address <= (1 + delta) * m / bound, "Rotated root-share loss bound failed.")

        survival_guard = False
        if paid:
            COUNTS["paid_actual_rotations"] += 1
            require(actual_rotated_states[:n - j + 1] == states[j:], "Paid rotated suffix differs from actual suffix.")
            alpha_k = Fraction(1)
            prefix_min = min(states[:j + 1])
            for k in range(j + 1):
                expected_state = states[k] + alpha_k * d
                require(expected_state.denominator == 1, "Paid attached prefix is nonintegral.")
                require(actual_rotated_states[n - j + k] == expected_state, "Attached prefix affine difference failed.")
                if d < 0:
                    require(expected_state >= (1 - delta * g) * states[k], "Descending prefix survival bound failed.")
                if k < j:
                    alpha_k *= Fraction(3 if word[k] == "1" else 1, 2)
            survival_guard = bool(obj["survives_above_two"] and (
                d >= 0 or prefix_min > Fraction(2) / (1 - delta * g)
            ))
            if survival_guard:
                COUNTS["survival_guard_cases"] += 1
                require(min(actual_rotated_states) > 2, "Paid rotation failed a sufficient survival guard.")
            if d and delta < 1:
                require((1 << j) <= abs(d), "Paid-cut power exceeds nonzero displacement.")
                require((1 << j) <= delta * (Fraction(3, 2)**u - 1) / (1 - delta), "Generic paid-cut depth bound failed.")
        else:
            COUNTS["failed_actual_rotation_joins"] += 1
            require(mismatch is not None, "Missing first parity mismatch.")

        defect = determinant * m - rotated_rho
        expected_defect = -(1 << (n - j)) * 3**prefix_odd * d
        require(defect == expected_defect, "Full-root cut-defect propagation failed.")
        defect_v2 = defect_v3 = None
        if d:
            defect_v2 = valuation(defect, 2)
            defect_v3 = valuation(defect, 3)
            require(defect_v2 == n - j + s, "Defect 2-adic valuation failed.")
            require(defect_v3 == prefix_odd + d_v3, "Defect 3-adic valuation failed.")
            require(prime_to_six(defect) == prime_to_six(d), "Prime-to-six defect part changed.")
            if previous_v3 is not None:
                require(defect_v3 - previous_v3 == int(word[j - 1]), "Indexed defect valuations failed to reconstruct parity.")
            previous_v3 = defect_v3
        else:
            require(defect == 0, "Closed path has nonzero full-root defect.")

        COUNTS["cut_records"] += 1
        stream_json(phase_file, {
            "schema": "chert3-fixed-phase-v1",
            "request_index": request_index, "object_kind": object_kind,
            "word_id": obj["word_id"], "word": word, "start": str(x), "end": str(y),
            "d_end_minus_start": str(d), "cut": j, "actual_visit": str(m),
            "prefix_odd_count": prefix_odd, "suffix_odd_count": suffix_odd,
            "rotated_word": rotated, "rotated_root": fraction_record(rotated_root),
            "original_error": fraction_record(delta),
            "actual_visit_root_error": fraction_record(abs(1 - rotated_root / m)),
            "prefix_correction_product": fraction_record(correction_prefix),
            "actual_cut_full_native_admission": paid,
            "first_parity_mismatch": mismatch,
            "q": str(q), "canonical_missing_lift": str(t), "displacement_v2": s,
            "rotated_least_address": str(least_address),
            "rotated_least_root_share": fraction_record(rotated_root / least_address),
            "rotated_least_states": list(map(str, rotated_least_states)),
            "conditional_ordinary_bound_applies": bound_case,
            "sufficient_survival_guard_fired": survival_guard,
            "actual_rotated_survives_above_two": min(actual_rotated_states) > 2 if paid else None,
            "cut_defect": str(defect), "cut_defect_v2": defect_v2, "cut_defect_v3": defect_v3,
            "all_applicable_exact_checks_passed": True,
        })
        if j < n and word[j] == "1":
            correction_prefix *= Fraction(3 * m + 1, 3 * m)
            prefix_odd += 1


def check_fixture(record: dict) -> None:
    request = record["request"]
    fixture = request["provenance"]["fixture"]
    least = record["least"]
    actual = record["observed_or_lifted"] or least
    if fixture == "108-seed":
        require(int(actual["start"]) == 108 and int(actual["end"]) == 107, "108 endpoint fixture failed.")
        require(read_fraction(actual["root_share"]) == Fraction(287, 351), "108 root share failed.")
        states, mismatch = native_check(27, "11011100")
        require(mismatch == {"index": 6, "state": "107", "expected_parity": 0, "actual_parity": 1}, "Explicit failed 27 join changed.")
        require(states == [27, 41, 62, 31, 47, 71, 107], "Explicit failed join prefix changed.")
    elif fixture == "108-rotation-2":
        require(int(least["start"]) == 219 and int(least["end"]) == 209, "219 endpoint fixture failed.")
        require(read_fraction(least["root_share"]) == Fraction(287, 2847), "219 rotated root share failed.")
    elif fixture == "108-lift-1":
        require(record["observed_or_lifted"] is not None and int(actual["start"]) == 364, "Higher lift lost its actual entrance.")
    elif fixture == "19-overshoot":
        require(int(actual["start"]) == 19 and int(actual["end"]) == 20, "19 overshoot fixture failed.")
        require(read_fraction(actual["root_share"]) == Fraction(503, 247), "19 overshoot share failed.")
        require(read_fraction(actual["root_relative_error"]) > 1, "19 overshoot was silently put in a positive raw band.")
    elif fixture == "01-closure":
        require(actual["exact_closure"] and not actual["survives_above_two"], "Trivial closure/survival distinction failed.")
    elif fixture.startswith("padded-6-"):
        k = request["provenance"]["k"]
        require(actual["word"] == "0" * k + "01", "Padded family word failed.")
        require(int(actual["start"]) == 6 * (1 << k) and int(actual["end"]) == 5, "Padded family endpoints failed.")
        require(actual["lift"] == "1", "Padded family actual lift is not one.")
        require(actual["survives_above_two"] and not least["survives_above_two"], "Padded family lost its survival mismatch.")
        require(actual["source_distinct"] and actual["odd_source_distinct"], "Padded family acquired repeated sources.")
        require([int(actual["states"][i]) for i in actual["odd_source_positions"]] == [3], "Padded family correction source changed.")
        require(read_fraction(actual["root_share"]) == Fraction(1, 12 * (1 << k) - 9), "Padded family exact root share failed.")
        require(int(least["least_positive_address"]) == 2 * (1 << k), "Padded family least representative failed.")
        COUNTS["padded_family_survival_mismatches"] += 1


def artifact_receipt() -> list[dict[str, str | int]]:
    receipt = []
    for name in ("check_phase.py", "requests.jsonl", "witnesses-01.jsonl", "phase-checks.jsonl"):
        path = OWN / name
        if path.exists():
            data = path.read_bytes()
            receipt.append({"path": str(path.relative_to(REPO)), "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()})
    return receipt


def main() -> None:
    for name in OUTPUT_NAMES:
        if (OWN / name).exists():
            raise FileExistsError(f"Output already exists; preserve prior evidence: {name}")
    receipt: list[dict[str, str]] = []
    status = "failed"
    failure = None
    try:
        receipt = source_receipt()
        spec = importlib.util.spec_from_file_location("chert3_frozen_lr02_evaluator", REPO / EVALUATOR_PATH)
        if spec is None or spec.loader is None:
            raise ImportError("Cannot load frozen evaluator.")
        evaluator = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = evaluator
        spec.loader.exec_module(evaluator)
        require(evaluator.VERSION == "lr02-v1", "Frozen schema changed.")
        requests = fixed_requests()
        with (OWN / "requests.jsonl").open("x", encoding="utf-8") as request_file, (OWN / "witnesses-01.jsonl").open("x", encoding="utf-8") as witness_file, (OWN / "phase-checks.jsonl").open("x", encoding="utf-8") as phase_file:
            for index, request in enumerate(requests):
                CONTEXT.clear()
                CONTEXT.update(request_index=index, fixture=request["provenance"]["fixture"])
                stream_json(request_file, request)
                record = evaluator.evaluate_request(request)
                require(record["schema"] == "lr02-v1", "Witness schema changed.")
                COUNTS["requests"] += 1
                stream_json(witness_file, record)
                check_fixture(record)
                verify_object(record["least"], index, "least", phase_file, evaluator.affine_for_parity_vector)
                if record["observed_or_lifted"] is not None:
                    verify_object(record["observed_or_lifted"], index, "observed_or_lifted", phase_file, evaluator.affine_for_parity_vector)
                print(json.dumps({"fixture": request["provenance"]["fixture"], "requests_done": COUNTS["requests"], "cuts_done": COUNTS["cut_records"], "status": "pass"}), flush=True)
        require(receipt == source_receipt(), "Frozen inputs changed during execution.")
        require(COUNTS["padded_family_survival_mismatches"] == 4, "Not all fixed padded-family guards were checked.")
        resource_check()
        status = "passed"
    except Exception as error:
        failure = {"type": type(error).__name__, "message": str(error), "context": dict(CONTEXT)}
    summary = {
        "schema": "chert3-fixed-phase-checks-v1", "status": status,
        "baseline_commit": BASELINE, "python": sys.version.split()[0],
        "elapsed_seconds": time.monotonic() - STARTED,
        "limits": {"requests": MAX_REQUESTS, "length": MAX_LENGTH, "cut_records": MAX_CUTS, "seconds": MAX_SECONDS, "bytes": MAX_BYTES},
        "counts": COUNTS, "frozen_sources": receipt, "artifacts": artifact_receipt(),
        "streamed_evidence_bytes": WRITTEN_BYTES,
        "failure": failure,
        "scientific_scope": "Predetermined fixtures check exact C5/C6 arithmetic and counterexample joins. Passing is not uniform coverage, a new search, or proof of raw-tail decay.",
    }
    (OWN / "checks.json").write_text(json.dumps(summary, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    final_size = sum((OWN / name).stat().st_size for name in OUTPUT_NAMES)
    if final_size > MAX_BYTES:
        raise RuntimeError("Evidence size unexpectedly exceeded the preregistered cap.")
    print(json.dumps({"status": status, "counts": COUNTS, "elapsed_seconds": summary["elapsed_seconds"], "evidence_bytes": final_size, "checks_path": str(OWN / "checks.json"), "failure": failure}), flush=True)
    if failure:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
