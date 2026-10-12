#!/usr/bin/env python3
"""Verify the registered MAPLE04 single-root finite certificate.

This program verifies supplied rows only. It does not continue or search an
orbit. Exact valuations are recomputed by repeated division by two.
Author: MAPLE04 independent helper. Do not run before the parent preregisters
the exact invocation.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
from dataclasses import dataclass
from pathlib import Path
import time


ROOT = 2**74 - 5
FLOOR = 2**71
ROW_U = 137528045312
ROW_Z = 80448749305
MAX_STEPS = 10000
MAX_STATE_BITS = 4096
MAX_SECONDS = 5.0
MAX_TRACE_BYTES = 20 * 1024 * 1024
FIELDS = [
    "phase",
    "integer",
    "incoming_exponent",
    "total_exponent",
    "mechanical_U",
    "canonical_height",
]


class VerificationError(ValueError):
    """A certificate condition failed."""


def require(condition: bool, explanation: str) -> None:
    if not condition:
        raise VerificationError(explanation)


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


@dataclass(frozen=True)
class State:
    phase: int
    integer: int
    incoming: int | None
    total: int
    mechanical: int
    height: int


def read_trace(raw: bytes) -> list[State]:
    require(len(raw) <= MAX_TRACE_BYTES, "Trace exceeds 20 MiB.")
    reader = csv.DictReader(io.StringIO(raw.decode("utf-8"), newline=""))
    require(reader.fieldnames == FIELDS, "Unexpected trace columns.")
    rows: list[State] = []
    for position, record in enumerate(reader):
        require(position <= MAX_STEPS, "Trace exceeds the step cap.")
        require(None not in record, f"Extra CSV fields at row {position}.")
        require(
            all(record[name] is not None for name in FIELDS),
            f"Missing CSV field at row {position}.",
        )
        incoming_text = record["incoming_exponent"]
        rows.append(
            State(
                phase=int(record["phase"], 10),
                integer=int(record["integer"], 10),
                incoming=None if incoming_text == "" else int(incoming_text, 10),
                total=int(record["total_exponent"], 10),
                mechanical=int(record["mechanical_U"], 10),
                height=int(record["canonical_height"], 10),
            )
        )
    require(bool(rows), "Empty trace.")
    return rows


def verify(args: argparse.Namespace) -> dict[str, object]:
    started = time.monotonic()
    raw_trace = args.trace.read_bytes()
    raw_result = args.result.read_bytes()
    require(len(raw_result) <= 1024 * 1024, "Result JSON exceeds 1 MiB.")
    result = json.loads(raw_result)
    generator_raw = args.generator.read_bytes()
    trace_sha = digest(raw_trace)
    generator_sha = digest(generator_raw)

    require(result["experiment"] == "MAPLE04-ROOTGATE/r1", "Wrong experiment.")
    require(int(result["root"]) == ROOT, "Wrong root.")
    require(int(result["floor"]) == FLOOR, "Wrong required floor.")
    require(result["row"] == {"u": ROW_U, "z": ROW_Z}, "Wrong row.")
    require(
        result["limits"]
        == {
            "odd_steps": MAX_STEPS,
            "integer_bits": MAX_STATE_BITS,
            "elapsed_seconds": MAX_SECONDS,
        },
        "Result limits differ from the preregistered limits.",
    )
    require(result["trace_sha256"] == trace_sha, "Trace hash mismatch.")
    require(result["script_sha256"] == generator_sha, "Generator hash mismatch.")
    require(
        result["certifies_full_row_exclusion"] is False,
        "Result overclaims full-row exclusion.",
    )
    require(
        result["minimum_root_assumption_used"] is False,
        "Result reports an unlicensed minimum-root assumption.",
    )

    rows = read_trace(raw_trace)
    require(len(rows) == result["recorded_states"], "Wrong recorded state count.")
    require(rows[0] == State(0, ROOT, None, 0, 0, 0), "Wrong initial row.")

    total = 0
    maximum_state_bits = 0
    maximum_numerator_bits = 0
    first_below_root: int | None = None
    first_below_floor: int | None = None
    first_negative_height: int | None = None
    repeated_states: list[list[int]] = []
    first_seen: dict[int, int] = {}

    for index, current in enumerate(rows):
        require(time.monotonic() - started < MAX_SECONDS, "Verifier time cap.")
        require(current.phase == index, f"Nonconsecutive phase at row {index}.")
        require(current.integer > 0, f"Nonpositive integer at phase {index}.")
        require(current.integer % 2 == 1, f"Even state at phase {index}.")
        require(current.integer % 3 != 0, f"State divisible by three at {index}.")
        state_bits = current.integer.bit_length()
        require(state_bits <= MAX_STATE_BITS, f"State bit cap at phase {index}.")
        maximum_state_bits = max(maximum_state_bits, state_bits)

        if index:
            previous = rows[index - 1]
            numerator = 3 * previous.integer + 1
            maximum_numerator_bits = max(
                maximum_numerator_bits, numerator.bit_length()
            )
            quotient = numerator
            exponent = 0
            while quotient % 2 == 0:
                quotient //= 2
                exponent += 1
            require(exponent >= 1, f"Nonpositive valuation at edge {index - 1}.")
            require(
                current.incoming == exponent,
                f"Incorrect incoming valuation at phase {index}.",
            )
            require(
                current.integer == quotient,
                f"Transition quotient mismatch at phase {index}.",
            )
            total += exponent

        mechanical = (index * ROW_Z) // ROW_U
        height = index + mechanical - total
        require(current.total == total, f"Accumulated exponent mismatch at {index}.")
        require(
            current.mechanical == mechanical,
            f"Mechanical phase mismatch at {index}.",
        )
        require(current.height == height, f"Canonical height mismatch at {index}.")

        if current.integer < ROOT and first_below_root is None:
            first_below_root = index
        if current.integer < FLOOR and first_below_floor is None:
            first_below_floor = index
        if height < 0 and first_negative_height is None:
            first_negative_height = index
        if current.integer in first_seen:
            repeated_states.append([first_seen[current.integer], index])
        else:
            first_seen[current.integer] = index

    failure_indices = [
        index
        for index in (first_below_floor, first_negative_height)
        if index is not None
    ]
    require(bool(failure_indices), "No required target gate fails in the trace.")
    first_failure = min(failure_indices)
    last = rows[-1]
    require(
        first_failure == last.phase,
        "Trace does not stop at the first required target-gate failure.",
    )
    require(
        result["outcome"]["kind"] == "FAIL_TARGET_GATE",
        "Wrong claimed outcome kind.",
    )
    expected_gates = []
    if last.height < 0:
        expected_gates.append("negative_canonical_height")
    if last.integer < FLOOR:
        expected_gates.append("below_required_floor")
    require(result["outcome"]["phase"] == first_failure, "Wrong failure phase.")
    require(result["outcome"]["gates"] == expected_gates, "Wrong failing gates.")
    require(
        result["last_state"]
        == {
            "phase": last.phase,
            "integer": str(last.integer),
            "incoming_exponent": last.incoming,
            "total_exponent": last.total,
            "mechanical_U": last.mechanical,
            "canonical_height": last.height,
        },
        "Terminal summary differs from the verified row.",
    )
    require(
        result["first_below_root_diagnostic"] == first_below_root,
        "Wrong below-root diagnostic.",
    )
    require(
        result["maximum_observed_integer_bits"] == maximum_state_bits,
        "Wrong maximum observed state-bit count.",
    )

    # Verify the exact finite claim being reviewed, not an unspecified failure.
    require(len(rows) == 129, "Expected this certificate to contain 129 states.")
    require(
        last == State(128, 2165514900981837779695, 8, 206, 74, -4),
        "The returned terminal claim has changed.",
    )
    require(
        first_below_floor == first_negative_height == first_below_root == 128,
        "The claimed first-event indices are incorrect.",
    )
    require(maximum_state_bits == 87, "Expected maximum state size is 87 bits.")
    require(not repeated_states, "An unreported repeated state appears.")

    # Independent algebraic checks of the already published first 48 edges.
    for pair in range(25):
        phase = 2 * pair
        expected = 3 ** (2 * pair) * 2 ** (74 - 3 * pair) - 5
        require(rows[phase].integer == expected, f"Even head formula at {phase}.")
        require(rows[phase].total == 3 * pair, f"Even head exponent at {phase}.")
    for pair in range(24):
        phase = 2 * pair + 1
        expected = 3 ** (2 * pair + 1) * 2 ** (73 - 3 * pair) - 7
        require(rows[phase].integer == expected, f"Odd head formula at {phase}.")
        require(
            rows[phase].total == 3 * pair + 1,
            f"Odd head exponent at {phase}.",
        )
    for edge in range(48):
        expected = 1 if edge % 2 == 0 else 2
        require(rows[edge + 1].incoming == expected, f"Head word at edge {edge}.")
    first_exponent_34 = next(row.phase for row in rows if row.total >= 34)
    require(
        first_exponent_34 == 23 and rows[23].total == 34,
        "Wrong first exponent-34 crossing.",
    )

    # Analytic successor checkpoints; these are finite formula checks, not
    # additional trajectory generation or an expansion of the checked domain.
    h_numerator = 3**48 - 1
    require(h_numerator % 64 == 0, "Analytic H is nonintegral.")
    h_value = h_numerator // 64
    k_numerator = 3**10 * h_value + 17
    require(k_numerator % 2048 == 0, "Analytic K is nonintegral.")
    k_value = k_numerator // 2048
    require(h_value % 4096 == 215, "Analytic H congruence fails.")
    require(k_value % 4096 == 3909, "Analytic K congruence fails.")
    require(
        rows[64].integer == 2 * 3**6 * k_value - 1,
        "Phase-64 analytic formula fails.",
    )
    require(
        rows[69].integer * 2048 == 3**11 * k_value + 89,
        "Phase-69 analytic formula fails.",
    )
    extension = [1] * 7 + [2, 1, 2] + [1] * 6 + [2, 1, 2, 1, 6]
    require(len(extension) == 21, "Internal analytic word length error.")
    for offset, exponent in enumerate(extension):
        require(
            rows[49 + offset].incoming == exponent,
            f"Analytic extension fails at edge {48 + offset}.",
        )
    require(
        all(row.height >= 0 and row.integer >= FLOOR for row in rows[:70]),
        "Analytic prefix through 69 violates a required gate.",
    )

    elapsed = time.monotonic() - started
    require(elapsed < MAX_SECONDS, "Verifier time cap.")
    return {
        "verification": "MAPLE04-ROOTGATE-VERIFY/r1",
        "status": "PASS",
        "scope": "Only the supplied 129-state certificate for x=2^74-5.",
        "method": "Every valuation recomputed by repeated division by two.",
        "recorded_states": len(rows),
        "verified_transitions": len(rows) - 1,
        "first_negative_canonical_height": first_negative_height,
        "first_below_required_floor": first_below_floor,
        "first_below_root_diagnostic": first_below_root,
        "terminal_state": result["last_state"],
        "terminal_floor_deficit": str(FLOOR - last.integer),
        "previous_canonical_height": rows[-2].height,
        "first_exponent_34_phase": first_exponent_34,
        "first_48_formula_verified": True,
        "analytic_extension_through_69_verified": True,
        "maximum_state_bits": maximum_state_bits,
        "maximum_transition_numerator_bits": maximum_numerator_bits,
        "repeated_states": repeated_states,
        "trace_sha256": trace_sha,
        "result_sha256": digest(raw_result),
        "generator_sha256": generator_sha,
        "verifier_sha256": digest(Path(__file__).read_bytes()),
        "elapsed_seconds": elapsed,
        "source_claim": "Adopted FR03 C2-C4: legal heights and high floor.",
        "minimum_root_assumption_used": False,
        "certifies_full_row_exclusion": False,
        "continues_or_searches_an_orbit": False,
        "generator_elapsed_metadata_independently_verified": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trace", type=Path, required=True)
    parser.add_argument("--result", type=Path, required=True)
    parser.add_argument("--generator", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    try:
        report = verify(args)
        exit_code = 0
    except Exception as error:
        report = {
            "verification": "MAPLE04-ROOTGATE-VERIFY/r1",
            "status": "FAIL",
            "error_type": type(error).__name__,
            "error": str(error),
            "verifier_sha256": digest(Path(__file__).read_bytes()),
        }
        exit_code = 1
    args.report.parent.mkdir(parents=True, exist_ok=True)
    rendered = json.dumps(report, indent=2, sort_keys=True) + "\n"
    # Preserve earlier evidence rather than silently replacing a report.
    with args.report.open("x", encoding="utf-8") as output:
        output.write(rendered)
    print(rendered, end="")
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())

