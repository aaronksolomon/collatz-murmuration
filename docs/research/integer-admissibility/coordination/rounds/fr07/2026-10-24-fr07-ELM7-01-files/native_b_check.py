#!/usr/bin/env python3
"""Independent exact checker for ELM7's preregistered ell=12,13 B screen.

Enumeration uses recursive positive compositions. Affine numerators use the
direct recurrence C_next = 3*C + 2**prefix, independently of the producer's
closed numerator formula. This program must not be used on additional domains.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import resource
import signal
import sys
import time
from typing import Any, Iterator, TextIO


LENGTHS = (12, 13)
TOTAL_GAP = 24
CAP = 1 << 85
MAX_WORDS = 2_704_156
MAX_SECONDS = 300
MAX_ADDRESS_SPACE = 256 * 1024 * 1024
CHECKPOINT_EVERY = 25_000
THREE_41 = 3**41
TWO_65 = 1 << 65


class VerificationFailure(RuntimeError):
    """A completeness, arithmetic, native-history or agreement check failed."""


class RunLimit(RuntimeError):
    """The preregistered wall-clock allowance expired."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise VerificationFailure(message)


def positive_compositions(total: int, parts: int) -> Iterator[tuple[int, ...]]:
    """Yield positive compositions recursively in ascending lexicographic order."""
    values = [0] * parts

    def visit(position: int, remaining: int) -> Iterator[tuple[int, ...]]:
        if position == parts - 1:
            values[position] = remaining
            yield tuple(values)
            return
        slots_after = parts - position - 1
        for value in range(1, remaining - slots_after + 1):
            values[position] = value
            yield from visit(position + 1, remaining - value)

    yield from visit(0, total)


def direct_one_run(length: int) -> tuple[int, int]:
    """Build the initial one-run by the affine recurrence, not a closed form."""
    numerator = 0
    prefix = 0
    for _ in range(length):
        numerator = 3 * numerator + (1 << prefix)
        prefix += 1
    return numerator, prefix


def valuation_two(value: int) -> int:
    require(value > 0, "2-adic valuation requires a positive integer")
    return (value & -value).bit_length() - 1


def native_witness(
    ell: int, gaps: tuple[int, ...], numerator: int, source: int
) -> dict[str, Any]:
    """Replay every stated B valuation and the exact following maximal one-run."""
    require(source > 0 and source % 2 == 1, "source is not positive odd")
    exponents = (1,) * (41 - ell) + tuple(gap + 1 for gap in gaps)
    require(len(exponents) == 41, "native control has wrong B length")
    require(sum(exponents) == 65, "native control has wrong B exponent sum")
    state = source
    for index, exponent in enumerate(exponents):
        next_numerator = 3 * state + 1
        actual = valuation_two(next_numerator)
        require(
            actual == exponent,
            f"native B valuation mismatch at ell={ell}, edge={index}: "
            f"expected={exponent}, actual={actual}",
        )
        state = next_numerator >> exponent
        require(state > 0 and state % 2 == 1, "invalid B intermediate state")
    image = state
    require(image % 4 == 3, "B terminal is not an actual reset marker")
    require(TWO_65 * image == THREE_41 * source + numerator,
            "direct affine endpoint identity failed")
    run_length = 53 - ell
    require(valuation_two(image + 1) == run_length + 1,
            "following A initial run is not maximal at the required length")
    for index in range(run_length):
        next_numerator = 3 * state + 1
        require(valuation_two(next_numerator) == 1,
                f"following one-run fails at ell={ell}, edge={index}")
        state = next_numerator >> 1
    require(valuation_two(3 * state + 1) >= 2,
            "following one-run continues beyond its declared maximum")
    cuts = []
    cumulative = 0
    for gap in gaps[:-1]:
        cumulative += gap
        cuts.append(cumulative)
    return {
        "ell": ell,
        "cuts": cuts,
        "positive_exponents": [gap + 1 for gap in gaps],
        "rho": numerator,
        "source": source,
        "image": image,
        "after_one_run": state,
    }


def write_json(path: Path, value: Any) -> None:
    temporary = path.with_name(path.name + ".tmp")
    with temporary.open("w", encoding="utf-8") as output:
        json.dump(value, output, indent=2, sort_keys=True)
        output.write("\n")
        output.flush()
    os.replace(temporary, path)


def append_jsonl(output: TextIO, value: Any) -> None:
    output.write(json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n")
    output.flush()


def digest_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(65536), b""):
            digest.update(block)
    return digest.hexdigest()


def canonical_record(record: dict[str, Any]) -> tuple[Any, ...]:
    """Normalize JSON integer encodings without changing the witness contents."""
    return (
        int(record["ell"]),
        tuple(int(item) for item in record["cuts"]),
        tuple(int(item) for item in record["positive_exponents"]),
        int(record["rho"]),
        int(record["source"]),
        int(record["image"]),
        int(record["after_one_run"]),
    )


def compare_producer(
    producer_path: Path, results: list[dict[str, Any]], candidate_path: Path
) -> dict[str, Any]:
    """Compare complete domains, extrema, all admitted witnesses, and sequences."""
    with producer_path.open("r", encoding="utf-8") as source:
        producer = json.load(source)
    require(producer.get("status") == "complete", "producer is not complete")
    require(int(producer["cap_exclusive"]) == CAP, "producer cap mismatch")
    require(int(producer["total_count"]) == MAX_WORDS, "producer total mismatch")
    producer_results = producer["results"]
    require(len(producer_results) == len(LENGTHS), "producer domain count mismatch")
    by_length = {int(row["ell"]): row for row in producer_results}
    require(set(by_length) == set(LENGTHS), "producer domain differs")
    comparisons = []
    for own in results:
        ell = own["ell"]
        other = by_length[ell]
        for key in ("count", "expected", "minimum", "admitted_count"):
            require(int(own[key]) == int(other[key]),
                    f"producer {key} mismatch at ell={ell}")
        require(canonical_record(own["minimum_witness"]) ==
                canonical_record(other["minimum_witness"]),
                f"producer minimum witness mismatch at ell={ell}")
        require(own["residue_sequence_sha256"] == other["residue_sequence_sha256"],
                f"producer full residue sequence mismatch at ell={ell}")
        admitted = other["admitted"]
        require(len(admitted) == own["admitted_count"],
                f"producer admitted list length mismatch at ell={ell}")
        index = 0
        with candidate_path.open("r", encoding="utf-8") as source:
            for line in source:
                record = json.loads(line)
                if int(record["ell"]) != ell:
                    continue
                require(index < len(admitted), "checker has an extra admitted record")
                require(canonical_record(record) == canonical_record(admitted[index]),
                        f"producer admitted witness mismatch at ell={ell}, index={index}")
                index += 1
        require(index == len(admitted), "checker is missing an admitted record")
        comparisons.append({"ell": ell, "agreement": True,
                            "complete_records_compared": index})
    return {
        "agreement": True,
        "producer_path": str(producer_path),
        "producer_sha256": digest_file(producer_path),
        "comparisons": comparisons,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--producer", type=Path, required=True)
    args = parser.parse_args()
    start = time.monotonic()
    soft, hard = resource.getrlimit(resource.RLIMIT_AS)
    limit = MAX_ADDRESS_SPACE if hard == resource.RLIM_INFINITY else min(MAX_ADDRESS_SPACE, hard)
    if soft != resource.RLIM_INFINITY:
        limit = min(limit, soft)
    resource.setrlimit(resource.RLIMIT_AS, (limit, hard))

    def alarm_handler(_signum: int, _frame: Any) -> None:
        raise RunLimit("300-second preregistered wall-clock ceiling reached")

    signal.signal(signal.SIGALRM, alarm_handler)
    signal.setitimer(signal.ITIMER_REAL, MAX_SECONDS)
    # Refuse to overwrite either partial or completed evidence from any attempt.
    args.out.mkdir(parents=True, exist_ok=False)
    candidate_path = args.out / "native_b_check_candidates.jsonl"
    progress_path = args.out / "native_b_check_progress.jsonl"
    witness_path = args.out / "native_b_check_witnesses.jsonl"
    summary_path = args.out / "native_b_check_summary.json"
    checkpoint_path = args.out / "native_b_check_checkpoint.json"
    state: dict[str, Any] = {
        "status": "running", "domain": list(LENGTHS), "total_count": 0,
        "cap_exclusive": CAP, "maximum_complete_words": MAX_WORDS,
        "wall_limit_seconds": MAX_SECONDS, "address_space_limit_bytes": limit,
        "python_version": sys.version, "pid": os.getpid(),
        "implementation": "recursive-positive-compositions/direct-affine-recurrence",
        "code_sha256": digest_file(Path(__file__)), "results": [],
        "admitted_records_file": candidate_path.name,
    }
    results: list[dict[str, Any]] = state["results"]
    with candidate_path.open("x", encoding="utf-8") as candidates, \
         progress_path.open("x", encoding="utf-8") as progress, \
         witness_path.open("x", encoding="utf-8") as witnesses:

        def checkpoint(event: str) -> None:
            state["elapsed_seconds"] = time.monotonic() - start
            record = {
                "event": event, "status": state["status"],
                "elapsed_seconds": state["elapsed_seconds"],
                "total_count": state["total_count"],
                "current_ell": state.get("current_ell"),
                "count": state.get("current_count", 0),
                "minimum": state.get("current_minimum"),
                "admitted_count": state.get("current_admitted_count", 0),
            }
            if "error" in state:
                record["error"] = state["error"]
            append_jsonl(progress, record)
            print(json.dumps(record, sort_keys=True), flush=True)
            write_json(checkpoint_path, state)

        try:
            checkpoint("start")
            for ell in LENGTHS:
                expected = math.comb(23, ell - 1)
                require(expected == 1_352_078, "preregistered binomial count differs")
                run_b = 41 - ell
                initial_numerator, initial_prefix = direct_one_run(run_b)
                modulus = 1 << (120 - ell)
                mask = modulus - 1
                inverse = pow(THREE_41, -1, modulus)
                image_target = (1 << (54 - ell)) - 1
                target_numerator = TWO_65 * image_target
                sequence_digest = hashlib.sha256()
                count = 0
                admitted_count = 0
                minimum: int | None = None
                minimum_witness: dict[str, Any] | None = None
                native_control_count = 0
                state.update(current_ell=ell, current_count=0,
                             current_minimum=None, current_admitted_count=0)
                checkpoint("domain_start")
                for gaps in positive_compositions(TOTAL_GAP, ell):
                    require(count < expected, "composition generator exceeds its exact domain")
                    require(state["total_count"] < MAX_WORDS, "series word ceiling exceeded")
                    numerator = initial_numerator
                    prefix = initial_prefix
                    for gap in gaps:
                        numerator = 3 * numerator + (1 << prefix)
                        prefix += gap + 1
                    require(run_b + len(gaps) == 41 and prefix == 65,
                            "B length/exponent control failed")
                    source_value = (inverse * (target_numerator - numerator)) & mask
                    require(((THREE_41 * source_value + numerator - target_numerator) & mask) == 0,
                            "source congruence control failed")
                    count += 1
                    state["total_count"] += 1
                    sequence_digest.update(source_value.to_bytes(16, "big"))
                    reasons = []
                    if minimum is None or source_value < minimum:
                        reasons.append("new_minimum")
                    admitted = 0 < source_value < CAP
                    if admitted:
                        reasons.append("admitted")
                    if count == 1:
                        reasons.append("first")
                    if count == expected:
                        reasons.append("last")
                    if reasons:
                        witness = native_witness(ell, gaps, numerator, source_value)
                        native_control_count += 1
                        append_jsonl(witnesses, {"reasons": reasons, "count": count,
                                               "witness": witness})
                        if "new_minimum" in reasons:
                            minimum = source_value
                            minimum_witness = witness
                        if admitted:
                            admitted_count += 1
                            append_jsonl(candidates, witness)
                    state.update(current_count=count, current_minimum=minimum,
                                 current_admitted_count=admitted_count)
                    if count % CHECKPOINT_EVERY == 0:
                        checkpoint("before_next_chunk")
                    if count % 1024 == 0 and time.monotonic() - start >= MAX_SECONDS:
                        raise RunLimit("300-second preregistered wall-clock ceiling reached")
                require(count == expected, "composition generator is incomplete")
                require(minimum is not None and minimum_witness is not None,
                        "minimum witness missing from a nonempty domain")
                results.append({
                    "ell": ell, "count": count, "expected": expected,
                    "minimum": minimum, "minimum_witness": minimum_witness,
                    "admitted_count": admitted_count,
                    "residue_sequence_sha256": sequence_digest.hexdigest(),
                    "native_control_count": native_control_count,
                })
                checkpoint("domain_complete")
            require(state["total_count"] == MAX_WORDS, "series completeness mismatch")
            state["producer_comparison"] = compare_producer(args.producer, results, candidate_path)
            state["status"] = "complete"
            state["candidate_records_sha256"] = digest_file(candidate_path)
            state["native_witnesses_sha256"] = digest_file(witness_path)
            checkpoint("complete")
            state["progress_sha256"] = digest_file(progress_path)
            write_json(summary_path, state)
            return 0
        except BaseException as error:
            state["status"] = "partial" if isinstance(error, RunLimit) else "failed"
            state["error"] = {"type": type(error).__name__, "message": str(error)}
            state["exhaustive_result_claimed"] = False
            # Disable the expired timer while preserving a bounded failure receipt.
            signal.setitimer(signal.ITIMER_REAL, 0)
            checkpoint("failure")
            write_json(summary_path, state)
            return 124 if isinstance(error, RunLimit) else 1
        finally:
            signal.setitimer(signal.ITIMER_REAL, 0)


if __name__ == "__main__":
    raise SystemExit(main())
