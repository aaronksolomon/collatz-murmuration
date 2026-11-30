"""Run 2: exactly two preregistered native C8 preimage illustrations.

No search, no changed evaluator, no overwrite of prior evidence. See run.md.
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


sys.dont_write_bytecode = True
OWN = Path(__file__).resolve().parent
REPO = Path(__file__).resolve().parents[7]
BASELINE = "c6668b193b504d5a14bdbd0b7912527ab82abdc4"
EVALUATOR = "docs/research/integer-admissibility/coordination/rounds/lr02/2026-11-26-lr02-CPR1-01-files/evaluate.py"
SOURCES = {
    EVALUATOR: "56e62dadf9e3809afb478493cf2896d322008c88",
    "collatz/cycles.py": "8295b66ac1773c2700456e985a1833ed8fe13f25",
    "collatz/word_alignment.py": "ff5af6a797d56c6e8182ecc01c69b54d6bae902f",
}
RUN1 = {
    "check_phase.py": "88061519cc2208bb48df973618ad30df4334b74c7bed7cfc33a7f8a0312130f1",
    "requests.jsonl": "25f65441a3a370146f53586ce4581cceb48accbf3443c9da852da4d4155590fa",
    "witnesses-01.jsonl": "0780f68360ab4d48073f56b39b688c0c0275e916a3599e42af39377d4daebe4f",
    "phase-checks.jsonl": "87710289cc680a4157ada941f6cac9cc56f78b3afdb0678ac1ea7a4d33bbf00f",
    "checks.json": "6241c1b52554a76b870927412e54bbd40fbf8fd8a07a3d45769f0b78c1329e9b",
}
OUTPUTS = ("requests-preimage.jsonl", "witnesses-02.jsonl", "preimage-checks.jsonl", "checks-preimage.json")
COUNTS = {
    "requests": 0,
    "eligible_cuts": 0,
    "exact_checks": 0,
    "positive_integral_preimages": 0,
    "no_small_preimage_cases": 0,
    "strictly_worsened_preimage_errors": 0,
    "weak_band_nonexclusion_witnesses": 0,
}
CONTEXT: dict[str, Any] = {}
START = time.monotonic()
WRITTEN = 0


def require(condition: bool, message: str) -> None:
    COUNTS["exact_checks"] += 1
    if not condition:
        raise ArithmeticError(message)


def limit_check() -> None:
    if time.monotonic() - START > 30:
        raise RuntimeError("Run-2 wall limit reached.")
    if COUNTS["requests"] > 2 or COUNTS["eligible_cuts"] > 32:
        raise RuntimeError("Run-2 count limit reached.")


def ratio(value: int | Fraction) -> dict[str, str]:
    value = Fraction(value)
    return {"numerator": str(value.numerator), "denominator": str(value.denominator)}


def unratio(value: dict[str, str]) -> Fraction:
    return Fraction(int(value["numerator"]), int(value["denominator"]))


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_sources() -> dict:
    sources = []
    for path, expected in SOURCES.items():
        data = (REPO / path).read_bytes()
        blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        require(blob == expected, f"Frozen source changed: {path}")
        sources.append({"path": path, "git_blob": blob, "sha256": hashlib.sha256(data).hexdigest()})
    preserved = []
    for name, expected in RUN1.items():
        actual = sha256(OWN / name)
        require(actual == expected, f"Run-1 artifact changed: {name}")
        preserved.append({"path": name, "sha256": actual})
    return {"frozen_sources": sources, "preserved_run1_artifacts": preserved}


def write_line(handle: Any, record: dict) -> None:
    global WRITTEN
    limit_check()
    line = json.dumps(record, sort_keys=True, separators=(",", ":")) + "\n"
    size = len(line.encode("utf-8"))
    if WRITTEN + size > 180_000:
        raise RuntimeError("Run-2 evidence cap reached; reserve final-summary space.")
    handle.write(line)
    handle.flush()
    WRITTEN += size


def native_states(start: int, word: str) -> tuple[list[int], dict | None]:
    states = [start]
    value = start
    for i, bit in enumerate(word):
        actual = value % 2
        if actual != int(bit):
            return states, {"index": i, "state": str(value), "expected_parity": int(bit), "actual_parity": actual}
        value = (3 * value + 1) // 2 if actual else value // 2
        states.append(value)
    return states, None


def fixture_requests() -> list[dict]:
    requests = []
    for seed, word in ((11, "1101001"), (7, "1110100")):
        requests.append({
            "seed": str(seed), "offset": 0, "length": 7, "expected_row": [7, 4],
            "provenance": {
                "generator": "manual-independent-review-fixed-preimage-pair",
                "phase": f"original seed {seed}, seven observed steps",
                "reason": "Verify C8 and preserve a weak-band short-preimage nonexclusion example.",
                "prior_coverage": "Fixed adverse example, not a search or asymptotic counterfamily.",
                "contrast": "Preimage rotation worsens alignment but both 11 and 7 phases remain below error 4/5.",
                "expected_word": word,
                "source_commit": BASELINE,
                "governing_record": "2026-11-30-lr03-CHERT3-01-files/run.md#run-2-preregistration-exact-short-preimage-adversary",
                "claim": "CHERT3/01 C8, equation 11.8 through 11.10",
            },
        })
    return requests


def check_record(record: dict, index: int, cuts_file: Any, affine_fn: Any) -> None:
    request = record["request"]
    obj = record["observed_or_lifted"] or record["least"]
    require(record["schema"] == "lr02-v1", "Witness schema changed.")
    require(obj["word"] == request["provenance"]["expected_word"], "Predetermined word differs.")
    word = obj["word"]
    states = [int(v) for v in obj["states"]]
    x, y = states[0], states[-1]
    n, u = len(word), word.count("1")
    require(n == 7 and u == 4, "Fixture left preregistered row.")
    require(record["observed_or_lifted"] is None and obj["lift"] == "0", "Fixture was not its least representative.")
    require(obj["survives_above_two"] and obj["full_native_join"], "Original fixture lacks required survival or join.")
    root = unratio(obj["root"])
    delta = unratio(obj["root_relative_error"])
    expected_error = Fraction(384, 517) if x == 11 else Fraction(256, 329)
    require(delta == expected_error, "Displayed exact error differs.")
    require(delta < Fraction(4, 5), "Predetermined phase misses the stated weak band.")
    d = y - x
    determinant = (1 << n) - 3**u
    for i in range(n + 1):
        if not 0 < x < (1 << i):
            continue
        CONTEXT.update(request_index=index, seed=x, cut=i)
        limit_check()
        prefix, suffix = word[:i], word[i:]
        ell, w = len(suffix), suffix.count("1")
        v = states[i]
        # Empty suffix is the identity map; do not call a nonempty-word helper.
        if suffix:
            suffix_affine = affine_fn(tuple(map(int, suffix)))
            rho_v = suffix_affine.offset
        else:
            rho_v = 0
        a_v = Fraction(3**w, 1 << ell)
        beta_v = Fraction(rho_v, 1 << ell)
        require(a_v * v + beta_v == y, "Observed suffix affine map failed.")
        suffix_actual, suffix_mismatch = native_states(v, suffix)
        require(suffix_mismatch is None and suffix_actual == states[i:], "Actual suffix replay failed.")
        z0 = (x - beta_v) / a_v
        require(z0 == v - Fraction((1 << ell) * d, 3**w), "Exact short-preimage formula failed.")
        integral = z0.denominator == 1
        divisibility = d % (3**w) == 0
        require(integral == divisibility, "Preimage integrality/divisibility equivalence failed.")
        h0_available = integral and z0 > 0

        rotated = suffix + prefix
        rotated_affine = affine_fn(tuple(map(int, rotated)))
        require(rotated_affine.fixed_point_denominator == determinant, "Rotated determinant changed.")
        rotated_root = Fraction(rotated_affine.offset, determinant)
        require(a_v * rotated_root + beta_v == root, "Rotated-root suffix transport failed.")
        residue = (-rotated_affine.offset * pow(3**u, -1, 1 << n)) % (1 << n)
        address = residue or (1 << n)
        least_states, least_mismatch = native_states(address, rotated)
        require(least_mismatch is None, "Rotated least entrance is not native.")
        endpoint_v = a_v * address + beta_v
        require(endpoint_v.denominator == 1 and endpoint_v > 0, "Suffix endpoint of native rotation is not positive integral.")
        h = (endpoint_v - x) / (1 << i)
        require(h.denominator == 1 and h >= 0, "Suffix endpoint lattice h is not nonnegative integral.")
        require(address == z0 + Fraction(1 << n, 3**w) * h, "Endpoint-lattice expression for address failed.")
        # Every further positive native entrance is A + 2^n L (L>=0).
        # Its h increases by 3^w L, so h>=0 and the same formula cover all lifts.
        require(a_v * (1 << n) == (1 << i) * 3**w, "All-lift endpoint-lattice step failed.")
        require(h0_available == (h == 0), "h=0 existence and rotated least branch differ.")

        lower_bound = None
        error_at_preimage = None
        if h0_available:
            COUNTS["positive_integral_preimages"] += 1
            require(address == z0, "Positive integral preimage is not the least native address.")
            require(0 < z0 < Fraction(1 << n, 3**w), "Small-preimage size bound failed.")
            preimage_states, preimage_mismatch = native_states(int(z0), suffix)
            require(preimage_mismatch is None and preimage_states[-1] == x, "Short preimage does not natively join to original x.")
            require(least_states[:ell + 1] == preimage_states, "Rotated least suffix is not the paid preimage path.")
            require(least_states[ell:] == states[:i + 1], "Rotated continuation is not the actual observed prefix.")
            require(min(least_states) > 2, "Small-preimage survival failed.")
            error_at_preimage = abs(1 - rotated_root / z0)
            require(error_at_preimage == delta * x / (x - beta_v), "Exact preimage error transport failed.")
            require(error_at_preimage >= delta, "Preimage rotation improved error unexpectedly.")
            if d and w:
                require(error_at_preimage > delta, "Odd-suffix nonclosure did not strictly worsen error.")
                COUNTS["strictly_worsened_preimage_errors"] += 1
        else:
            COUNTS["no_small_preimage_cases"] += 1
            require(h >= 1, "Absent small preimage has h below one.")
            lower_bound = Fraction((1 << n) - rho_v, 3**w)
            require(address > lower_bound, "No-small-preimage strict lower bound failed.")

        actual_rotated_states, actual_mismatch = native_states(v, rotated)
        require((actual_mismatch is None) == (d % (1 << i) == 0), "Actual-visit seam guard failed.")
        if x == 11 and i == 6:
            require(z0 == 7 and rotated == "1110100", "Manual adverse preimage pair changed.")
            require(error_at_preimage == Fraction(256, 329), "Manual preimage exact error changed.")
            require(delta == Fraction(384, 517) < error_at_preimage < Fraction(4, 5), "No-improvement/nonexclusion distinction failed.")
            require(least_states == [7, 11, 17, 26, 13, 20, 10, 5], "Manual adverse rotated path changed.")
            COUNTS["weak_band_nonexclusion_witnesses"] += 1

        COUNTS["eligible_cuts"] += 1
        write_line(cuts_file, {
            "schema": "chert3-c8-fixed-preimage-v1",
            "request_index": index, "word": word, "original_start": str(x), "original_end": str(y),
            "cut": i, "actual_visit": str(v), "prefix": prefix, "suffix": suffix,
            "suffix_length": ell, "suffix_odd_count": w,
            "d_end_minus_start": str(d), "original_error": ratio(delta),
            "suffix_rho": str(rho_v), "suffix_slope": ratio(a_v), "suffix_intercept": ratio(beta_v),
            "exact_short_preimage": ratio(z0), "short_preimage_integral": integral,
            "short_preimage_positive": z0 > 0, "suffix_power_of_three_divides_d": divisibility,
            "h0_branch_available": h0_available, "rotated_word": rotated,
            "rotated_least_address": str(address), "rotated_least_states": list(map(str, least_states)),
            "rotated_root": ratio(rotated_root), "suffix_endpoint_from_least": ratio(endpoint_v),
            "least_endpoint_lattice_h": ratio(h), "all_positive_lift_h_step": str(3**w),
            "preimage_error": ratio(error_at_preimage) if error_at_preimage is not None else None,
            "no_preimage_address_lower_bound": ratio(lower_bound) if lower_bound is not None else None,
            "actual_visit_rotated_first_mismatch": actual_mismatch,
            "actual_visit_rotated_prefix_states": list(map(str, actual_rotated_states)),
            "rotated_least_survives_above_two": min(least_states) > 2,
            "all_applicable_exact_checks_passed": True,
        })


def main() -> None:
    for name in OUTPUTS:
        if (OWN / name).exists():
            raise FileExistsError(f"Preserve existing output: {name}")
    source_receipts: dict = {}
    failure = None
    try:
        source_receipts = verify_sources()
        spec = importlib.util.spec_from_file_location("chert3_run2_frozen_lr02_evaluator", REPO / EVALUATOR)
        if spec is None or spec.loader is None:
            raise ImportError("Cannot load frozen evaluator.")
        evaluator = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = evaluator
        spec.loader.exec_module(evaluator)
        with (OWN / "requests-preimage.jsonl").open("x", encoding="utf-8") as requests_file, (OWN / "witnesses-02.jsonl").open("x", encoding="utf-8") as witnesses_file, (OWN / "preimage-checks.jsonl").open("x", encoding="utf-8") as cuts_file:
            for index, request in enumerate(fixture_requests()):
                CONTEXT.clear()
                CONTEXT.update(request_index=index, seed=request["seed"])
                write_line(requests_file, request)
                record = evaluator.evaluate_request(request)
                COUNTS["requests"] += 1
                write_line(witnesses_file, record)
                check_record(record, index, cuts_file, evaluator.affine_for_parity_vector)
                print(json.dumps({"seed": request["seed"], "requests_done": COUNTS["requests"], "cuts_done": COUNTS["eligible_cuts"], "status": "passed"}), flush=True)
        require(COUNTS["requests"] == 2 and COUNTS["eligible_cuts"] == 9, "Predetermined panel coverage changed.")
        require(COUNTS["weak_band_nonexclusion_witnesses"] == 1, "Manual weak-band adverse pair was not preserved.")
        require(source_receipts == verify_sources(), "Frozen inputs or run-1 evidence changed during run 2.")
        limit_check()
    except Exception as error:
        failure = {"type": type(error).__name__, "message": str(error), "context": dict(CONTEXT)}
    artifacts = []
    for name in ("check_preimage.py", *OUTPUTS[:-1]):
        path = OWN / name
        if path.exists():
            artifacts.append({"path": str(path.relative_to(REPO)), "bytes": path.stat().st_size, "sha256": sha256(path)})
    summary = {
        "schema": "chert3-c8-preimage-checks-v1", "status": "failed" if failure else "passed",
        "baseline_commit": BASELINE, "python": sys.version.split()[0],
        "elapsed_seconds": time.monotonic() - START,
        "limits": {"requests": 2, "length": 7, "cut_records": 32, "seconds": 30, "bytes": 200_000},
        "counts": COUNTS, **source_receipts, "artifacts": artifacts,
        "streamed_evidence_bytes": WRITTEN, "failure": failure,
        "scientific_scope": "Two manual fixed examples verify C8 arithmetic; nonimprovement can coexist with retention in the same weak band. No search, growing counterfamily, or original-address exclusion is claimed.",
    }
    (OWN / "checks-preimage.json").write_text(json.dumps(summary, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    total_bytes = sum((OWN / name).stat().st_size for name in OUTPUTS)
    if total_bytes > 200_000:
        raise RuntimeError("Run-2 evidence exceeded byte cap.")
    print(json.dumps({"status": summary["status"], "counts": COUNTS, "elapsed_seconds": summary["elapsed_seconds"], "evidence_bytes": total_bytes, "failure": failure}), flush=True)
    if failure:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
