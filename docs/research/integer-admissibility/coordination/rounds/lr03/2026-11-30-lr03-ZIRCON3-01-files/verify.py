"""Validate nine fixed LR03 fixtures through the unchanged LR02 evaluator.

This is bounded exact validation, not a candidate generator, census, or proof
from examples. Outputs are created exclusively; partial JSONL evidence survives
an error. No computation occurs on import.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import math
import signal
import sys
import time
from fractions import Fraction
from pathlib import Path
from typing import Any, TextIO


EXPECTED_EVALUATOR_SHA256 = (
    "944deb66f85f934c7971078c83d565894c86ad144fb3be6d585a58d7862c19ae"
)
MAX_REQUESTS = 9
MAX_ACTUAL_CUT_CHECKS = 2000
MAX_SECONDS = 30.0
MAX_OUTPUT_BYTES = 2 * 1024 * 1024
FINAL_REPORT_RESERVE = 8192
REPO = Path(__file__).resolve().parents[7]
EVALUATOR_PATH = (
    REPO
    / "docs/research/integer-admissibility/coordination/rounds/lr02"
    / "2026-11-26-lr02-CPR1-01-files/evaluate.py"
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ArithmeticError(message)


def ratio(value: Fraction) -> dict[str, str]:
    return {"numerator": str(value.numerator), "denominator": str(value.denominator)}


def read_ratio(value: dict[str, str]) -> Fraction:
    return Fraction(int(value["numerator"]), int(value["denominator"]))


class OutputBudget:
    """Count artifact bytes and the short progress messages together."""

    def __init__(self) -> None:
        self.bytes_written = 0

    def emit(self, output: TextIO, value: Any, *, final: bool = False) -> None:
        encoded = json.dumps(value, sort_keys=True, ensure_ascii=True) + "\n"
        size = len(encoded.encode("utf-8"))
        ceiling = MAX_OUTPUT_BYTES if final else MAX_OUTPUT_BYTES - FINAL_REPORT_RESERVE
        if self.bytes_written + size > ceiling:
            raise RuntimeError("The registered output-byte ceiling would be exceeded.")
        output.write(encoded)
        output.flush()
        self.bytes_written += size


def request_signature(request: dict[str, Any]) -> tuple[Any, ...]:
    if "seed" in request:
        return ("seed", str(request["seed"]), request.get("offset", 0), request["length"])
    return ("word", request.get("word"), request.get("lift", 0))


def read_requests(path: Path) -> list[dict[str, Any]]:
    if path.stat().st_size > 65536:
        raise ValueError("The fixed request file exceeds 64 KiB.")
    requests = [json.loads(line) for line in path.read_text().splitlines() if line.strip()]
    expected = [
        ("seed", "108", 0, 8),
        ("seed", "41", 0, 62),
        ("seed", "11750041759", 0, 485),
        ("seed", "19", 0, 8),
        ("seed", "1", 0, 2),
        ("seed", "2", 0, 2),
        ("word", "01" * 2, 1),
        ("word", "01" * 8, 1),
        ("word", "01" * 32, 1),
    ]
    if len(requests) != MAX_REQUESTS or [request_signature(r) for r in requests] != expected:
        raise ValueError("Only the nine registered requests, in their fixed order, are permitted.")
    for request in requests:
        provenance = request.get("provenance", {})
        if any(
            key not in provenance
            for key in ("generator", "phase", "reason", "prior_coverage", "contrast", "fixture_id")
        ):
            raise ValueError("A fixed request lacks its required provenance.")
    return requests


def load_evaluator() -> Any:
    actual_hash = hashlib.sha256(EVALUATOR_PATH.read_bytes()).hexdigest()
    if actual_hash != EXPECTED_EVALUATOR_SHA256:
        raise RuntimeError(
            "Frozen evaluator hash mismatch; no fixture was evaluated: " + actual_hash
        )
    spec = importlib.util.spec_from_file_location("lr02_frozen_evaluator", EVALUATOR_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError("Cannot load the frozen LR02 evaluator.")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    require(module.VERSION == "lr02-v1", "Unexpected frozen evaluator schema.")
    return module


def actual_record(record: dict[str, Any]) -> tuple[dict[str, Any], str]:
    """Use the supplied observation/lift; fallback only when it equals the least."""
    request = record["request"]
    observation = record["observed_or_lifted"]
    if observation is not None:
        actual = observation
        selected = "observed_or_lifted"
    else:
        actual = record["least"]
        selected = "least_equals_supplied_observation"
    if "seed" in request:
        require(request.get("offset", 0) == 0, "Unexpected nonzero fixture offset.")
        require(int(actual["start"]) == int(request["seed"]), "Observed seed was replaced.")
    else:
        require(actual["word"] == request["word"], "Explicit word was replaced.")
        require(int(actual["lift"]) == request["lift"], "Explicit lift was replaced.")
        if request["lift"]:
            require(observation is not None, "A nonzero supplied lift has been lost.")
    require(
        actual["least_positive_address"] == record["least"]["start"],
        "Least-address provenance is inconsistent.",
    )
    return actual, selected


def determinant3(rows: list[list[int]]) -> int:
    a, b, c = rows
    return (
        a[0] * (b[1] * c[2] - b[2] * c[1])
        - a[1] * (b[0] * c[2] - b[2] * c[0])
        + a[2] * (b[0] * c[1] - b[1] * c[0])
    )


def context_certificate(actual: dict[str, Any]) -> dict[str, Any]:
    states = list(map(int, actual["states"]))
    require(
        states == [108, 54, 27, 41, 62, 31, 47, 71, 107],
        "The 108 fixture no longer has its cited complete trajectory.",
    )
    word = actual["word"]
    starts = [2, 5, 6]
    require(all(word[i : i + 2] == "11" for i in starts), "A cited context is absent.")
    pairs = [(states[i], states[i + 2]) for i in starts]
    require(pairs == [(27, 62), (31, 71), (47, 107)], "Unexpected context endpoints.")
    require(all(4 * b - 9 * a == 5 for a, b in pairs), "Context transport failed.")
    rows = [[1, a, b] for a, b in pairs]
    det = determinant3(rows)
    nonzero_minor = rows[0][0] * rows[1][1] - rows[1][0] * rows[0][1]
    require(det == 0 and nonzero_minor == 4, "The context matrix does not have rank two.")
    differences = [(a - pairs[0][0], b - pairs[0][1]) for a, b in pairs[1:]]
    require(differences == [(4, 9), (20, 45)], "Unexpected context differences.")
    require(all(4 * db == 9 * da for da, db in differences), "Differences are not proportional.")
    require(len(set(states)) == len(states), "The cited transient fixture repeats a state.")
    require(read_ratio(actual["root_relative_error"]) == Fraction(64, 351), "Wrong 108 gap.")
    require(read_ratio(actual["root_share"]) == Fraction(287, 351), "Wrong 108 root share.")
    return {
        "context": "11",
        "start_positions": starts,
        "entrance_exit_pairs": pairs,
        "matrix_rows": rows,
        "determinant_3x3": det,
        "nonzero_2x2_minor": nonzero_minor,
        "rank": 2,
        "differences_from_first": differences,
        "connector_words": [word[2:5], word[5:6]],
        "all_observed_states_distinct": True,
        "scope": "Finite aligned transient control; no asymptotic inference.",
    }


def validate_actual(record: dict[str, Any], started: float) -> dict[str, Any]:
    require(record["schema"] == "lr02-v1", "Witness schema changed.")
    require(
        record["evaluator_sha256"] == EXPECTED_EVALUATOR_SHA256,
        "Witness does not identify the frozen evaluator.",
    )
    actual, selected = actual_record(record)
    n, u = actual["n"], actual["u"]
    word = actual["word"]
    states = list(map(int, actual["states"]))
    require(len(states) == n + 1 and len(word) == n, "Malformed actual horizon.")
    require(n + 1 <= MAX_ACTUAL_CUT_CHECKS, "One fixture exceeds the cut ceiling.")
    x, y = states[0], states[-1]
    rho, determinant = int(actual["rho"]), int(actual["determinant"])
    require(determinant == 2**n - 3**u > 0, "Wrong contracting determinant.")
    common = math.gcd(rho, determinant)
    denominator = determinant // common
    e, remainder = divmod(x - y, common)
    require(remainder == 0, "The integer miss is not divisible by gcd(rho,D).")
    require(math.gcd(denominator, 6) == 1, "Reduced root denominator is not a six-unit.")
    root = Fraction(rho, determinant)
    require(root.denominator == denominator, "Wrong reduced denominator.")
    require(root == read_ratio(actual["root"]), "Evaluator root differs.")
    initial_error = abs(1 - root / x)
    require(initial_error == read_ratio(actual["root_relative_error"]), "Evaluator gap differs.")
    closed = e == 0
    require(closed == (x == y) == actual["exact_closure"], "Closure branch is inconsistent.")
    retained_two_bits = initial_error <= Fraction(1, 4)
    profile: list[Fraction] = []
    heights: list[int] = []
    errors: list[Fraction] = []
    value = root
    prefix_odds = 0
    previous_error: Fraction | None = None
    for i in range(n + 1):
        if time.monotonic() - started > MAX_SECONDS:
            raise TimeoutError("The registered 30-second limit was reached.")
        require(value > 0, f"Nonpositive rational profile at cut {i}.")
        require(value.denominator == denominator, f"Reduced denominator changed at cut {i}.")
        numerator = value.numerator
        height = 2 ** (n - i) * 3**prefix_odds
        require(height >= 2**u, f"Primitive multiplier bound failed at cut {i}.")
        require(
            denominator * states[i] - numerator == height * e,
            f"Primitive displacement identity failed at cut {i}.",
        )
        positive_denominator = numerator + height * e
        require(
            positive_denominator == denominator * states[i] > 0,
            f"Invalid ordinary denominator at cut {i}.",
        )
        error = abs(1 - value / states[i])
        require(
            error == Fraction(height * abs(e), positive_denominator),
            f"Exact profile-error identity failed at cut {i}.",
        )
        if previous_error is not None:
            require(error <= previous_error, f"Relative profile error increased at cut {i}.")
            if word[i - 1] == "0":
                require(error == previous_error, f"Even-step relative error changed at cut {i}.")
            elif not closed:
                require(error < previous_error, f"Odd-step relative error failed to decrease at cut {i}.")
        if closed:
            require(error == 0 and value == states[i], "Closed profile differs from its native path.")
        elif retained_two_bits:
            multiplier = 3 if e > 0 else 5
            require(
                numerator >= multiplier * height * abs(e),
                f"Two-bit numerator necessity failed at cut {i}.",
            )
        profile.append(value)
        heights.append(height)
        errors.append(error)
        previous_error = error
        if i < n:
            bit = int(word[i])
            require(states[i] % 2 == bit, f"Actual parity mismatch at cut {i}.")
            value = (3 * value + 1) / 2 if bit else value / 2
            prefix_odds += bit
    require(prefix_odds == u, "Prefix odd count did not reach the row count.")
    require(profile[-1] == root, "Rational profile did not close.")
    minimum_index = min(range(n + 1), key=profile.__getitem__)
    minimum_numerator = profile[minimum_index].numerator
    minimum_height = heights[minimum_index]
    lower_bound = Fraction(
        minimum_height * abs(e), minimum_numerator + minimum_height * e
    )
    require(initial_error >= lower_bound, "Rational-minimum lower bound failed.")
    if closed:
        side = "exact_closure"
    elif e > 0:
        side = "descending_below_root_share_one"
    else:
        side = "ascending_above_root_share_one"
    fixture_id = record["request"]["provenance"]["fixture_id"]
    result: dict[str, Any] = {
        "fixture_id": fixture_id,
        "word_id": actual["word_id"],
        "verified": True,
        "actual_record_selected": selected,
        "actual_start": actual["start"],
        "actual_end": actual["end"],
        "actual_lift": actual["lift"],
        "least_positive_address": actual["least_positive_address"],
        "n": n,
        "u": u,
        "actual_cut_checks": n + 1,
        "gcd_rho_D": str(common),
        "reduced_denominator_q": str(denominator),
        "primitive_displacement_e": str(e),
        "side": side,
        "exact_closure": closed,
        "survives_above_two": actual["survives_above_two"],
        "source_distinct": actual["source_distinct"],
        "odd_source_distinct": actual["odd_source_distinct"],
        "root_share": actual["root_share"],
        "initial_relative_error": ratio(initial_error),
        "raw_alignment_sign": (
            "positive_infinity" if closed else "positive" if initial_error < 1 else "negative" if initial_error > 1 else "zero"
        ),
        "retained_p2": retained_two_bits,
        "constant_reduced_denominator_all_cuts": True,
        "positive_rational_profile_all_cuts": True,
        "primitive_displacement_identity_all_cuts": True,
        "primitive_multiplier_at_least_2_power_u_all_cuts": True,
        "relative_profile_error_nonincreasing": True,
        "rational_profile_closes": True,
        "rational_minimum": {
            "first_index": minimum_index,
            "value": ratio(profile[minimum_index]),
            "numerator_a_j": str(minimum_numerator),
            "multiplier_H_j": str(minimum_height),
            "relative_error_lower_bound": ratio(lower_bound),
            "lower_bound_passed": True,
            "p2_numerator_multiplier": 0 if closed else (3 if e > 0 else 5) if retained_two_bits else None,
            "p2_bound_checked": retained_two_bits and not closed,
        },
    }
    if fixture_id == "native-108-quarter-aligned":
        result["repeated_context_certificate"] = context_certificate(actual)
    elif fixture_id == "native-19-ascending-negative-bits":
        require(e < 0 and initial_error > 1, "The ascending negative-bit control lost its role.")
    elif fixture_id.startswith("closure-"):
        require(closed and not actual["survives_above_two"], "A closure control lost its role.")
    elif fixture_id.startswith("alternating-"):
        require(
            denominator == 1 and e == 1 and not closed,
            "The nonclosing denominator-one lift lost its role.",
        )
        require(actual["survives_above_two"], "The actual alternating lift fails survival.")
        require(
            not record["least"]["survives_above_two"],
            "The alternating least/actual survival contrast was lost.",
        )
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--requests", type=Path, default=Path(__file__).with_name("requests.jsonl"))
    parser.add_argument("--output-dir", type=Path, default=Path(__file__).parent)
    args = parser.parse_args()
    requests = read_requests(args.requests)
    output_paths = {
        "witnesses": args.output_dir / "witnesses-01.jsonl",
        "diagnostics": args.output_dir / "diagnostics.jsonl",
        "verification": args.output_dir / "verification.json",
    }
    if not args.output_dir.is_dir():
        raise ValueError("The owned output directory must already exist.")
    if any(path.exists() for path in output_paths.values()):
        raise FileExistsError("Refusing to overwrite existing evidence or verification output.")
    started = time.monotonic()
    evaluator = load_evaluator()
    budget = OutputBudget()
    completed = 0
    actual_cut_checks = 0
    status = "completed"
    failure: str | None = None
    active_fixture: str | None = None
    old_handler = None

    def alarm_handler(_signum: int, _frame: Any) -> None:
        raise TimeoutError("The registered 30-second limit was reached.")

    if hasattr(signal, "setitimer"):
        old_handler = signal.signal(signal.SIGALRM, alarm_handler)
        signal.setitimer(signal.ITIMER_REAL, max(0.001, MAX_SECONDS - (time.monotonic() - started)))
    try:
        with output_paths["witnesses"].open("x") as witnesses, output_paths["diagnostics"].open("x") as diagnostics:
            for request in requests:
                active_fixture = request["provenance"]["fixture_id"]
                record = evaluator.evaluate_request(request)
                budget.emit(witnesses, record)
                actual, _ = actual_record(record)
                upcoming = actual["n"] + 1
                if actual_cut_checks + upcoming > MAX_ACTUAL_CUT_CHECKS:
                    raise RuntimeError("The registered actual-cut ceiling would be exceeded.")
                diagnostic = validate_actual(record, started)
                budget.emit(diagnostics, diagnostic)
                actual_cut_checks += upcoming
                completed += 1
                budget.emit(sys.stdout, {
                    "fixture": active_fixture,
                    "completed": completed,
                    "actual_cut_checks": actual_cut_checks,
                    "status": "verified",
                })
    except Exception as error:
        status = "failed_or_capped"
        failure = f"{type(error).__name__}: {error}"[:1500]
    finally:
        if hasattr(signal, "setitimer"):
            signal.setitimer(signal.ITIMER_REAL, 0)
            if old_handler is not None:
                signal.signal(signal.SIGALRM, old_handler)
    report = {
        "status": status,
        "validation_kind": "Nine fixed exact fixtures; no search and no proof by examples.",
        "evaluator_sha256": EXPECTED_EVALUATOR_SHA256,
        "requests_sha256": hashlib.sha256(args.requests.read_bytes()).hexdigest(),
        "verifier_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "python_version": sys.version.split()[0],
        "registered_requests": MAX_REQUESTS,
        "completed_requests": completed,
        "actual_cut_checks": actual_cut_checks,
        "elapsed_seconds": time.monotonic() - started,
        "artifact_and_progress_bytes_before_final_report": budget.bytes_written,
        "limits": {
            "requests": MAX_REQUESTS,
            "actual_cut_checks": MAX_ACTUAL_CUT_CHECKS,
            "seconds": MAX_SECONDS,
            "artifact_and_progress_bytes": MAX_OUTPUT_BYTES,
        },
        "last_fixture": active_fixture,
        "failure": failure,
        "outputs": {name: path.name for name, path in output_paths.items()},
    }
    with output_paths["verification"].open("x") as output:
        budget.emit(output, report, final=True)
    return 0 if status == "completed" and completed == MAX_REQUESTS else 1


if __name__ == "__main__":
    raise SystemExit(main())
