"""Independent same-domain verification of ASH7's selected-20 B-to-A screen.

Preregistered verification: run.md, Controls and independent checks; explicitly
assigned to /root/independent_review. No author functions are imported.
Enumeration is recursive weak composition of 4 into 20 parts. Source cylinders
are propagated backwards one exact inverse edge at a time, with a growing
power-of-two modulus. This avoids the author's affine-numerator construction.
Only the registered 8,855 words and the registered 27 -> 41 -> 31 control occur.
Maximum run duration is 60 seconds; checkpoints are flushed every 256 words.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
import sys
import time
from typing import Iterator, TextIO


def compositions(total: int, parts: int) -> Iterator[tuple[int, ...]]:
    if parts == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for rest in compositions(total - first, parts - 1):
            yield (first,) + rest


def valuation_two(value: int) -> int:
    if value <= 0:
        raise ValueError("valuation requires a positive integer")
    return (value & -value).bit_length() - 1


def backwards_cylinder(word: tuple[int, ...], exact_next_run: int) -> tuple[int, int]:
    precision = exact_next_run + 2
    residue = (1 << (exact_next_run + 1)) - 1
    for exponent in reversed(word):
        precision += exponent
        modulus = 1 << precision
        residue = (((residue << exponent) - 1) * pow(3, -1, modulus)) % modulus
    return residue, 1 << precision


def check_native_word(source: int, word: tuple[int, ...], exact_next_run: int) -> int:
    if source <= 0 or source % 2 != 1:
        raise ValueError("nonpositive or even source")
    current = source
    for exponent in word:
        numerator = 3 * current + 1
        if valuation_two(numerator) != exponent:
            raise ValueError("backward cylinder fails an exact word exponent")
        current = numerator >> exponent
    target = current
    if valuation_two(target + 1) != exact_next_run + 1:
        raise ValueError("target fails exact successor-run valuation")
    for _ in range(exact_next_run):
        numerator = 3 * current + 1
        if valuation_two(numerator) != 1:
            raise ValueError("target fails a successor one-edge")
        current = numerator >> 1
    if valuation_two(3 * current + 1) < 2:
        raise ValueError("successor one-run is not maximal")
    return target


def emit(events: TextIO, record: dict[str, object]) -> None:
    line = json.dumps(record, sort_keys=True)
    events.write(line + "\n")
    events.flush()
    print(line, flush=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    here = Path(__file__).resolve().parent
    parser.add_argument("--output", type=Path, default=here / "ba20_independent_output.json")
    parser.add_argument("--events", type=Path, default=here / "ba20_independent_events.jsonl")
    parser.add_argument("--author-output", type=Path, default=here / "ba20_output.json")
    args = parser.parse_args()
    if args.output.exists() or args.events.exists():
        raise FileExistsError("Refusing to overwrite independent verification evidence")

    started = time.monotonic()
    limit_seconds = 60
    source_cap = (1 << 85) + (1 << 45)
    expected_modulus = 1 << 100
    expected_count = math.comb(23, 4)
    inspected: set[tuple[int, ...]] = set()
    candidates: list[dict[str, object]] = []
    minimum: dict[str, object] | None = None
    digest = hashlib.sha256()
    outcome: dict[str, object] = {
        "reviewer": "/root/independent_review",
        "status": "running",
        "ell": 20,
        "method": "recursive weak compositions; backward inverse-edge cylinders",
        "python": sys.version.split()[0],
        "expected_words": expected_count,
        "source_cap": str(source_cap),
        "modulus": str(expected_modulus),
        "word_count": 0,
        "native_prefixes_verified": 0,
        "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }

    with args.events.open("x", encoding="utf-8") as events:
        try:
            emit(events, {"event": "start", "expected_words": expected_count,
                          "time_limit_seconds": limit_seconds, "ell": 20})
            control_source, control_modulus = backwards_cylinder((1, 2), 4)
            control_target = check_native_word(control_source, (1, 2), 4)
            if (control_source, control_target, control_modulus) != (27, 31, 1 << 9):
                raise ValueError("registered exact-run control failed")
            outcome["control"] = {"source": 27, "target": 31, "modulus": 512,
                                  "next_maximal_one_run": 4, "status": "pass"}

            for index, excess in enumerate(compositions(4, 20), start=1):
                if index > expected_count:
                    raise ValueError("enumeration exceeded declared domain")
                if excess in inspected or len(excess) != 20 or sum(excess) != 4:
                    raise ValueError("duplicate or malformed weak composition")
                inspected.add(excess)
                word = (1,) * 21 + tuple(2 + item for item in excess)
                if len(word) != 41 or sum(word) != 65:
                    raise ValueError("word duration or exponent total mismatch")
                source, modulus = backwards_cylinder(word, 33)
                if modulus != expected_modulus:
                    raise ValueError("backward precision did not reach 100 bits")
                target = check_native_word(source, word, 33)
                record: dict[str, object] = {
                    "tail_excess": list(excess), "source": str(source),
                    "target": str(target),
                }
                digest.update((json.dumps(record, sort_keys=True) + "\n").encode("utf-8"))
                if minimum is None or source < int(str(minimum["source"])):
                    minimum = record
                if 0 < source < source_cap:
                    candidates.append(record)
                    emit(events, {"event": "candidate", "index": index, **record})
                outcome["word_count"] = index
                outcome["native_prefixes_verified"] = index
                if index % 256 == 0:
                    emit(events, {"event": "checkpoint", "words_checked": index,
                                  "candidate_count": len(candidates),
                                  "minimum_residue_witness": minimum})
                    if time.monotonic() - started >= limit_seconds:
                        raise TimeoutError("registered 60-second ceiling reached")

            if len(inspected) != expected_count:
                raise ValueError("weak-composition enumeration incomplete")
            if minimum is None:
                raise ValueError("empty enumeration")
            if time.monotonic() - started >= limit_seconds:
                raise TimeoutError("registered 60-second ceiling reached")

            author = json.loads(args.author_output.read_text(encoding="utf-8"))
            comparison = {
                "author_completed": author["status"] == "complete",
                "count_equal": len(inspected) == author["words_checked"],
                "candidate_count_equal": len(candidates) == author["candidate_count"],
                "source_cap_equal": str(source_cap) == author["source_cap"],
                "modulus_equal": str(expected_modulus) == author["modulus"],
                "minimum_source_equal": minimum["source"] == author["minimum_residue_witness"]["source"],
                "minimum_word_equal": minimum["tail_excess"] == author["minimum_residue_witness"]["tail_excess"],
                "minimum_target_equal": minimum["target"] == author["minimum_residue_witness"]["target"],
            }
            if not all(comparison.values()):
                raise ValueError("independent result disagrees with author evidence: " + str(comparison))
            outcome.update({
                "status": "complete", "unique_compositions": len(inspected),
                "candidate_count": len(candidates), "candidates": candidates,
                "minimum_residue_witness": minimum,
                "minimum_minus_cap": str(int(str(minimum["source"])) - source_cap),
                "enumeration_order_sha256": digest.hexdigest(),
                "author_evidence_sha256": hashlib.sha256(args.author_output.read_bytes()).hexdigest(),
                "author_comparison": comparison,
                "scope": "No B-to-nonterminal-G source at ell20; no selected-length exclusion",
            })
            emit(events, {"event": "complete", "words_checked": len(inspected),
                          "candidate_count": len(candidates),
                          "minimum_residue_witness": minimum,
                          "author_comparison": comparison})
        except Exception as error:
            outcome.update({"status": "failed", "error_type": type(error).__name__,
                            "error": str(error), "candidate_count": len(candidates),
                            "candidates": candidates, "minimum_residue_witness": minimum})
            emit(events, {"event": "failure", "words_checked": outcome["word_count"],
                          "error_type": type(error).__name__, "error": str(error),
                          "minimum_residue_witness": minimum})
        finally:
            outcome["elapsed_seconds"] = time.monotonic() - started
            with args.output.open("x", encoding="utf-8") as output:
                json.dump(outcome, output, indent=2, sort_keys=True)
                output.write("\n")
    return 0 if outcome["status"] == "complete" else 1


if __name__ == "__main__":
    raise SystemExit(main())
