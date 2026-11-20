#!/usr/bin/env python3
"""Verify the four preregistered peer re-entry records, without extending them.

Standard library only.  This is independent of the earlier TOPAZ4 verifier.
Run from any directory; inputs and receipts are relative to this script.
"""

from __future__ import annotations

import hashlib
import json
import os
import sys
import time
import traceback
from datetime import datetime, timezone
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path


BASE = Path(__file__).resolve().parent
INPUT = BASE / "peer-reentry-inputs.json"
JSONL = BASE / "peer-reentry-verification.jsonl"
FINAL = BASE / "peer-reentry-verification.json"
EXPECTED_INPUT_SHA256 = "9fb28c10a12879211987179527386fb47de61b23fb93a026ec83fe086aa593b1"
PREREGISTRATION_COMMIT = "f9da8b3d3890c87fb4bde57576b25c05a06ab996"
N, U, M = 485, 306, 2256663
TWO_N, THREE_U = 2**N, 3**U
D = TWO_N - THREE_U
ALPHA, G = Fraction(THREE_U, TWO_N), Fraction(D, TWO_N)
MAX_TRANSITIONS = 1940
MAX_SECONDS = 20
MAX_OUTPUT_BYTES = 4 * 1024 * 1024
DOMAIN = (
    (5, 24757289630, 24731994809),
    (7, 18567967223, 18548996107),
    (9, 41777926253, 41735241242),
    (11, 31333444690, 31301430932),
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def rational(value: Fraction | int) -> dict[str, str]:
    value = Fraction(value)
    return {"numerator": str(value.numerator), "denominator": str(value.denominator)}


def log2_display(value: Fraction, *, negative: bool = False) -> str:
    """Descriptive only: no assertion depends on a Decimal logarithm."""
    require(value > 0, "A descriptive logarithm received a nonpositive value")
    with localcontext() as context:
        context.prec = 100
        answer = (
            Decimal(value.numerator).ln() - Decimal(value.denominator).ln()
        ) / Decimal(2).ln()
        if negative:
            answer = -answer
        return str(answer)


class Run:
    def __init__(self, metadata: dict) -> None:
        self.started = time.monotonic()
        self.metadata = metadata
        self.transitions = 0
        self.records: list[dict] = []
        self.active_input: dict = {"operation": "input preflight", "path": str(INPUT)}
        self.jsonl_bytes = 0
        self.stream = JSONL.open("x", encoding="utf-8")

    def guard(self) -> None:
        require(time.monotonic() - self.started <= MAX_SECONDS, "20-second resource limit exceeded")
        require(self.transitions <= MAX_TRANSITIONS, "Native-transition limit exceeded")

    def emit(self, record: dict, *, failure: bool = False) -> None:
        if not failure:
            self.guard()
        record.setdefault("verification_provenance", {
            "script_sha256": self.metadata["script_sha256"],
            "input_sha256": self.metadata.get("input_sha256"),
            "expected_input_sha256": EXPECTED_INPUT_SHA256,
            "preregistration_commit": PREREGISTRATION_COMMIT,
        })
        line = json.dumps(record, sort_keys=True, separators=(",", ":")) + "\n"
        encoded_size = len(line.encode("utf-8"))
        # Reserve half the output allowance for the final, compact JSON receipt.
        require(self.jsonl_bytes + encoded_size <= MAX_OUTPUT_BYTES // 2,
                "JSONL checkpoint would exhaust the reserved output allowance")
        self.stream.write(line)
        self.stream.flush()
        os.fsync(self.stream.fileno())
        self.jsonl_bytes += encoded_size
        self.records.append(record)
        print(json.dumps({
            "record_type": record["record_type"],
            "label": record.get("label"),
            "status": record.get("status"),
            "native_transitions": self.transitions,
        }, sort_keys=True), flush=True)


def replay(run: Run, supplied: dict, expected: tuple[int, int, int]) -> dict:
    offset, expected_x, expected_y = expected
    states = [int(supplied["x"])]
    run.active_input = {
        "operation": "native replay",
        "full_input_record": supplied,
        "expected_domain_record": list(expected),
        "partial_states": states,
    }
    require(int(supplied["offset"]) == offset, "Unexpected source offset")
    require(str(supplied["seed"]) == "9780657630", "Unexpected provenance seed")
    require(int(supplied["n"]) == N and int(supplied["u"]) == U, "Unexpected registered signature")
    require(states[0] == expected_x and int(supplied["y"]) == expected_y,
            "Source or endpoint differs from the fixed preregistered domain")
    require(states[0] > 2, "Initial state is outside the surviving population")

    bits: list[str] = []
    odd_states: list[int] = []
    rho = 0
    two_power = 1
    correction = Fraction(1)
    first_87_correction = Fraction(1)
    for _ in range(N):
        run.guard()
        require(run.transitions < MAX_TRANSITIONS, "Attempted an unregistered native transition")
        value = states[-1]
        bit = value & 1
        bits.append(str(bit))
        if bit:
            odd_states.append(value)
            factor = Fraction(3 * value + 1, 3 * value)
            correction *= factor
            if len(odd_states) <= 87:
                first_87_correction *= factor
            rho = 3 * rho + two_power
            following = (3 * value + 1) // 2
        else:
            following = value // 2
        states.append(following)
        run.transitions += 1
        two_power *= 2
        require(following > 2, "Trajectory reached 1 or 2 inside the registered window")

    x, y = states[0], states[-1]
    error = x - y
    word = "".join(bits)
    require(len(states) == 486 and len(word) == 485, "Incomplete native replay")
    require(len(odd_states) == U, "Actual odd count is not 306")
    require(y == expected_y, "Actual endpoint does not match the supplied endpoint")
    require(y - x == int(supplied["signed_miss"]), "Supplied signed miss does not match replay")
    require(rho == int(supplied["rho"]), "Independently accumulated numerator differs from supplied rho")
    require(rho == TWO_N * y - THREE_U * x, "Affine identity failed")
    require(rho > 0 and error > 0, "Fixed supplied control is not a descending positive-root target")
    require(correction == Fraction(y, x) / ALPHA, "Native correction-product identity failed")
    require(min(odd_states[:87]) >= M, "An observed first-87 odd input is below M")

    root = Fraction(rho, D)
    root_ratio = root / x
    delta = abs(Fraction(1) - root_ratio)
    require(delta == Fraction(error, 1) / (G * x), "Root and endpoint alignment definitions disagree")
    require(delta > 0, "Unexpected exact closure")
    record = {
        "record_type": "native_replay",
        "label": f"offset_{offset}",
        "status": "pass",
        "input_record": supplied,
        "offset": offset,
        "n": N,
        "u": U,
        "x": str(x),
        "y": str(y),
        "descending_error": str(error),
        "rho": str(rho),
        "word": word,
        "states": [str(value) for value in states],
        "minimum_state": str(min(states)),
        "root": rational(root),
        "root_over_source": rational(root_ratio),
        "correction_product": rational(correction),
        "alignment_gap": rational(delta),
        "first_87_odd_inputs": [str(value) for value in odd_states[:87]],
        "first_87_minimum": str(min(odd_states[:87])),
        "first_87_correction_product": rational(first_87_correction),
        "descriptive_100_digit_decimal": {
            "alignment_bonus_bits": log2_display(delta, negative=True),
            "endpoint_precision_bits": log2_display(Fraction(error, x), negative=True),
            "source_height_bits": log2_display(Fraction(x)),
        },
        "checks": {
            "all_486_states_above_two": True,
            "exact_signature": True,
            "supplied_endpoint_and_numerator": True,
            "own_root_and_correction": True,
            "observed_first_87_odd_floor": True,
        },
    }
    run.emit(record)
    return {"record": record, "states": states, "word": word, "delta": delta}


def check_pair(run: Run, earlier: dict, later: dict, interior_count: int) -> None:
    old_record, new_record = earlier["record"], later["record"]
    run.active_input = {
        "operation": "two-step re-entry",
        "full_input_records": [old_record["input_record"], new_record["input_record"]],
        "expected_interior_count": interior_count,
    }
    before, after = earlier["states"], later["states"]
    require(new_record["offset"] - old_record["offset"] == 2, "Pair is not separated by two steps")
    require(before[2:] == after[:-2], "Actual 484-state overlap failed")

    # The following path supplies Y, T(Y), T^2(Y) directly.  No extension is run.
    outgoing_states = before[:3]
    incoming_states = after[-3:]
    require(incoming_states[0] == before[-1], "Incoming prefix is not attached to the earlier endpoint")
    outgoing = "".join(str(value & 1) for value in outgoing_states[:2])
    incoming = "".join(str(value & 1) for value in incoming_states[:2])
    expected_words = ("01", "10") if interior_count == 307 else ("10", "01")
    require((outgoing, incoming) == expected_words, "Observed outgoing/incoming parities disagree with the registered excursion")
    require(later["word"] == earlier["word"][2:] + incoming, "Shifted full words fail overlap/attachment")

    count_1 = U - int(outgoing[0]) + int(incoming[0])
    count_2 = count_1 - int(outgoing[1]) + int(incoming[1])
    require(count_1 == interior_count and count_2 == U, "Actual count increment rule failed")
    require(sum(value & 1 for value in before[1:]) == count_1,
            "Direct middle-window source count disagrees with increment rule")

    x, y = before[0], before[-1]
    x_new, y_new = after[0], after[-1]
    error, new_error = x - y, x_new - y_new
    require(error > 0 and new_error > 0, "A selected target endpoint is not descending")
    actual_ratio = later["delta"] / earlier["delta"]
    if interior_count == 307:
        sign = 1
        expected_x = Fraction(3 * x + 2, 4)
        expected_y = Fraction(3 * y + 1, 4)
        expected_ratio = (1 + Fraction(1, 3 * error)) / (1 + Fraction(2, 3 * x))
        require(error % 4 == 1, "Adverse zero-middle-length residue condition failed")
        require(actual_ratio > 1, "307 excursion did not worsen alignment")
        require(incoming_states[1] > outgoing_states[1], "Interior 307 window is not ascending")
    else:
        require(interior_count == 305, "Unregistered excursion type")
        sign = -1
        expected_x = Fraction(3 * x + 1, 4)
        expected_y = Fraction(3 * y + 2, 4)
        expected_ratio = (1 - Fraction(1, 3 * error)) / (1 + Fraction(1, 3 * x))
        require(error % 4 == 3, "Favorable zero-middle-length residue condition failed")
        require(actual_ratio < 1, "305 excursion did not improve alignment")
        require(incoming_states[1] < outgoing_states[1], "Interior 305 window is not descending")
    expected_error = Fraction(3 * error + sign, 4)
    require(expected_x == x_new and expected_y == y_new, "Two-step native affine formulas failed")
    require(expected_error.denominator == 1 and expected_error == new_error, "Exact (3E +/- 1)/4 recurrence failed")
    require(actual_ratio == expected_ratio, "Exact alignment-ratio identity failed")

    run.emit({
        "record_type": "two_step_reentry",
        "label": f"offset_{old_record['offset']}_to_{new_record['offset']}",
        "status": "pass",
        "offsets": [old_record["offset"], new_record["offset"]],
        "actual_count_sequence": [U, count_1, count_2],
        "outgoing_word": outgoing,
        "incoming_word": incoming,
        "outgoing_states": [str(value) for value in outgoing_states],
        "incoming_states_from_following_path": [str(value) for value in incoming_states],
        "checked_overlap_states": 484,
        "middle_word_length": 0,
        "prefix_parameters": {"N": 3, "H": 4, "eta": 1, "zeta": 2, "d": 1},
        "old_error": str(error),
        "new_error": str(new_error),
        "error_recurrence_sign": sign,
        "predicted_error": rational(expected_error),
        "actual_alignment_ratio": rational(actual_ratio),
        "predicted_alignment_ratio": rational(expected_ratio),
        "reciprocal_alignment_change": rational(1 / later["delta"] - 1 / earlier["delta"]),
        "alignment_direction": "worsens" if sign == 1 else "improves",
        "descriptive_100_digit_decimal": {
            "alignment_bonus_change_bits": log2_display(actual_ratio, negative=True),
        },
    })


def main() -> int:
    # A second invocation must not erase a completed or partial registered run.
    if JSONL.exists() or FINAL.exists():
        print("Refusing to overwrite an existing peer re-entry receipt; no replay performed.",
              file=sys.stderr, flush=True)
        return 1
    metadata = {
        "verification": "TOPAZ4 wave-2 second fixed consumer",
        "preregistration_commit": PREREGISTRATION_COMMIT,
        "started_utc": datetime.now(timezone.utc).isoformat(),
        "python": sys.version,
        "script_name": Path(__file__).name,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "input_name": INPUT.name,
        "expected_input_sha256": EXPECTED_INPUT_SHA256,
        "scope": "Four supplied replays and two attached re-entry checks; no seed extension or recovery-census rerun.",
        "seed_relationship": "The supplied seed/offset provenance is retained; the seed-to-offset prehistory is not replayed.",
        "limits": {"native_transitions": MAX_TRANSITIONS, "seconds": MAX_SECONDS,
                   "combined_receipt_bytes": MAX_OUTPUT_BYTES},
        "exact_constants": {"n": N, "u": U, "M": M, "alpha": rational(ALPHA), "g": rational(G)},
    }
    run = Run(metadata)
    failure = None
    exit_code = 0
    try:
        raw = INPUT.read_bytes()
        text = raw.decode("utf-8")
        run.active_input = {"operation": "input integrity", "full_input_text": text}
        actual_hash = hashlib.sha256(raw).hexdigest()
        metadata["input_sha256"] = actual_hash
        require(actual_hash == EXPECTED_INPUT_SHA256, "Pinned input SHA-256 mismatch")
        document = json.loads(text)
        metadata["input_provenance"] = {key: value for key, value in document.items() if key != "records"}
        records = document["records"]
        require(isinstance(records, list) and len(records) == 4, "Expected exactly four supplied records")
        replayed = {}
        for supplied, expected in zip(records, DOMAIN, strict=True):
            replayed[expected[0]] = replay(run, supplied, expected)
        check_pair(run, replayed[5], replayed[7], 307)
        check_pair(run, replayed[9], replayed[11], 305)
        run.active_input = {"operation": "fixed scalar", "predicate": "3^221 > 2^349"}
        left, right = 3**221, 2**349
        require(Fraction(left, right) > 1, "Registered completed-tail scalar inequality failed")
        run.emit({
            "record_type": "fixed_scalar",
            "label": "three_to_221_exceeds_two_to_349",
            "status": "pass",
            "left": str(left), "right": str(right), "ratio": rational(Fraction(left, right)),
            "scope": "Fixed integer comparison only; the imported finite continuation certificate is not rerun.",
        })
        require(run.transitions == MAX_TRANSITIONS, "The registered four-replay count is incomplete")
        run.guard()
    except BaseException as error:
        exit_code = 130 if isinstance(error, KeyboardInterrupt) else 1
        failure = {
            "record_type": "failure", "label": "first_failed_input", "status": "fail",
            "error_type": type(error).__name__, "error": str(error),
            "full_failed_input": run.active_input,
            "traceback": traceback.format_exc(), "native_transitions": run.transitions,
        }
        try:
            run.emit(failure, failure=True)
        except BaseException as checkpoint_error:
            failure["checkpoint_error"] = repr(checkpoint_error)
    finally:
        run.stream.close()
        receipt = {
            "metadata": metadata,
            "status": "pass" if failure is None else "fail",
            "native_transitions": run.transitions,
            "elapsed_seconds": time.monotonic() - run.started,
            "record_count": len(run.records),
            "records": run.records,
            "failure": failure,
            "jsonl_bytes": run.jsonl_bytes,
        }
        final_text = json.dumps(receipt, sort_keys=True, separators=(",", ":")) + "\n"
        total_bytes = run.jsonl_bytes + len(final_text.encode("utf-8"))
        require(total_bytes <= MAX_OUTPUT_BYTES, "Combined receipts would exceed 4 MiB")
        with FINAL.open("x", encoding="utf-8") as stream:
            stream.write(final_text)
            stream.flush()
            os.fsync(stream.fileno())
        print(json.dumps({
            "status": receipt["status"], "native_transitions": run.transitions,
            "records": len(run.records), "combined_receipt_bytes": total_bytes,
            "final_receipt": str(FINAL), "elapsed_seconds": receipt["elapsed_seconds"],
        }, sort_keys=True), flush=True)
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
