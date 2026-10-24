"""Exact, bounded FR07 selected-20 B-to-A necessary-source screen.

The mathematical domain and outcome branches are fixed in adjacent run.md.
This is candidate evidence, not an original-ARR admission or cycle verifier.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import platform
import time
from pathlib import Path
from typing import TextIO


ELL = 20
TAIL_SURPLUS = 4
B_RUN = 21
A_RUN = 33
SOURCE_CAP = (1 << 85) + (1 << 45)
MODULUS = 1 << 100
EXPECTED_WORDS = math.comb(23, 4)


def valuation_two(value: int) -> int:
    if value <= 0:
        raise ValueError("2-adic valuation requires a positive integer")
    return (value & -value).bit_length() - 1


def affine_numerator(exponents: tuple[int, ...]) -> tuple[int, int]:
    rho = 0
    exponent_sum = 0
    for exponent in exponents:
        if exponent < 1:
            raise ValueError("Every exponent must be positive")
        rho = 3 * rho + (1 << exponent_sum)
        exponent_sum += exponent
    return rho, exponent_sum


def attached_source(exponents: tuple[int, ...], next_run: int) -> int:
    rho, exponent_sum = affine_numerator(exponents)
    modulus = 1 << (exponent_sum + next_run + 2)
    target_residue = (1 << (next_run + 1)) - 1
    inverse = pow(3 ** len(exponents), -1, modulus)
    return (inverse * ((1 << exponent_sum) * target_residue - rho)) % modulus


def verify_native_prefix(
    source: int, exponents: tuple[int, ...], next_run: int
) -> int:
    if source <= 0 or source % 2 != 1:
        raise ValueError("Source must be positive odd")
    state = source
    for index, exponent in enumerate(exponents):
        numerator = 3 * state + 1
        actual = valuation_two(numerator)
        if actual != exponent:
            raise ValueError(f"Wrong native exponent at {index}: {actual}")
        state = numerator >> exponent
    target = state
    for index in range(next_run):
        numerator = 3 * state + 1
        if valuation_two(numerator) != 1:
            raise ValueError(f"Next one-run fails at {index}")
        state = numerator >> 1
    if valuation_two(3 * state + 1) < 2:
        raise ValueError("Next one-run was not maximal")
    rho, exponent_sum = affine_numerator(exponents)
    if (1 << exponent_sum) * target != 3 ** len(exponents) * source + rho:
        raise ValueError("Affine identity failed")
    return target


def emit(stream: TextIO, record: dict[str, object]) -> None:
    line = json.dumps(record, sort_keys=True)
    stream.write(line + "\n")
    stream.flush()
    print(line, flush=True)


def run(output: Path, events: Path) -> None:
    if output.exists() or events.exists():
        raise FileExistsError("Preserve previous output/events; choose new paths")
    started = time.monotonic()
    code_sha = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    with events.open("x", encoding="utf-8") as event_stream:
        emit(event_stream, {"event": "start", "ell": ELL,
                            "expected_words": EXPECTED_WORDS,
                            "source_cap": str(SOURCE_CAP),
                            "modulus": str(MODULUS), "code_sha256": code_sha})
        control_source = attached_source((1, 2), 4)
        control_target = verify_native_prefix(control_source, (1, 2), 4)
        if control_source != 27 or control_target != 31:
            raise ValueError("Explicit 27->41->31 control failed")
        emit(event_stream, {"event": "control", "source": 27, "target": 31,
                            "word": [1, 2], "next_run": 4, "status": "pass"})

        inverse = pow(3 ** 41, -1, MODULUS)
        target_residue = (1 << 34) - 1
        fixed_term = (1 << 65) * target_residue
        digest = hashlib.sha256()
        candidates: list[dict[str, object]] = []
        minimum: dict[str, object] | None = None
        count = 0
        for positions in itertools.combinations_with_replacement(range(ELL), TAIL_SURPLUS):
            excess = [0] * ELL
            for position in positions:
                excess[position] += 1
            word = (1,) * B_RUN + tuple(2 + value for value in excess)
            rho, exponent_sum = affine_numerator(word)
            if len(word) != 41 or exponent_sum != 65:
                raise ValueError("Enumeration left the declared B aggregate")
            source = (inverse * (fixed_term - rho)) % MODULUS
            target = verify_native_prefix(source, word, A_RUN)
            count += 1
            digest.update((",".join(map(str, excess)) + ":" + str(source) + "\n").encode())
            witness: dict[str, object] = {
                "tail_excess": excess, "source": str(source),
                "target": str(target), "rho": str(rho)
            }
            if minimum is None or source < int(str(minimum["source"])):
                minimum = witness
            if 0 < source < SOURCE_CAP:
                candidates.append(witness)
                emit(event_stream, {"event": "candidate", "index": count, **witness})
            if count % 256 == 0:
                emit(event_stream, {"event": "checkpoint", "processed": count,
                                    "candidates": len(candidates), "minimum": minimum,
                                    "elapsed_seconds": time.monotonic() - started})
            if time.monotonic() - started > 55:
                raise TimeoutError("Preregistered process ceiling approaching")

        if count != EXPECTED_WORDS:
            raise ValueError(f"Incomplete enumeration: {count} != {EXPECTED_WORDS}")
        if minimum is None:
            raise ValueError("Enumeration unexpectedly empty")
        result = {
            "status": "complete", "ell": ELL, "B_initial_run": B_RUN,
            "tail_length": ELL, "tail_surplus": TAIL_SURPLUS,
            "B_odd_duration": 41, "B_exponent_sum": 65, "A_initial_run": A_RUN,
            "modulus": str(MODULUS), "source_cap": str(SOURCE_CAP),
            "expected_words": EXPECTED_WORDS, "words_checked": count,
            "native_prefixes_verified": count, "candidate_count": len(candidates),
            "candidates": candidates, "minimum_residue_witness": minimum,
            "minimum_minus_cap": str(int(str(minimum["source"])) - SOURCE_CAP),
            "ordered_residue_sha256": digest.hexdigest(),
            "code_sha256": code_sha, "python": platform.python_version(),
            "control": {"source": 27, "word": [1, 2], "target": 31,
                        "next_maximal_one_run": 4, "status": "pass"},
            "scope": "Necessary attached-prefix source screen; not ARR/root/cycle admission",
            "elapsed_seconds": time.monotonic() - started,
        }
        output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        emit(event_stream, {"event": "complete", "processed": count,
                            "candidates": len(candidates), "minimum": minimum,
                            "output": output.name,
                            "ordered_residue_sha256": digest.hexdigest(),
                            "elapsed_seconds": time.monotonic() - started})


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--events", type=Path, required=True)
    arguments = parser.parse_args()
    run(arguments.output, arguments.events)


if __name__ == "__main__":
    main()
