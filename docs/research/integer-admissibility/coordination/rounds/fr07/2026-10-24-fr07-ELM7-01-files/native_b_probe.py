"""Exact native B-to-A source screen on the preregistered ell=12,13 domain."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import os
from pathlib import Path
import platform
import resource
import time


def emit(handle, record: dict) -> None:
    handle.write(json.dumps(record, sort_keys=True) + "\n")
    handle.flush()


def valuation_two(value: int) -> int:
    if value <= 0:
        raise ValueError("valuation requires a positive integer")
    return (value & -value).bit_length() - 1


def native_control(source: int, word: tuple[int, ...], run: int) -> dict:
    if source <= 0 or source % 2 == 0:
        raise ValueError("source is not a positive odd integer")
    state = source
    for exponent in word:
        numerator = 3 * state + 1
        if valuation_two(numerator) != exponent:
            raise ValueError("literal B valuation mismatch")
        state = numerator >> exponent
    image = state
    if valuation_two(image + 1) != run + 1:
        raise ValueError("following maximal one-run mismatch")
    for _ in range(run):
        numerator = 3 * state + 1
        if valuation_two(numerator) != 1:
            raise ValueError("following one-prefix mismatch")
        state = numerator >> 1
    if valuation_two(3 * state + 1) < 2:
        raise ValueError("following one-run not maximal")
    return {"image": image, "after_one_run": state}


def witness(ell: int, cuts: tuple[int, ...], rho: int, source: int) -> dict:
    points = (0,) + cuts + (24,)
    positive_exponents = tuple(1 + points[i + 1] - points[i] for i in range(ell))
    word = (1,) * (41 - ell) + positive_exponents
    if len(word) != 41 or sum(word) != 65:
        raise ValueError("word aggregate mismatch")
    direct_rho, total = 0, 0
    for exponent in word:
        direct_rho = 3 * direct_rho + (1 << total)
        total += exponent
    if direct_rho != rho:
        raise ValueError("closed numerator disagrees with recurrence")
    control = native_control(source, word, 53 - ell)
    return {
        "ell": ell,
        "cuts": list(cuts),
        "positive_exponents": list(positive_exponents),
        "rho": rho,
        "source": source,
        **control,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    resource.setrlimit(resource.RLIMIT_AS, (256 * 1024**2, 256 * 1024**2))
    output = Path(args.out)
    output.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    cap = 1 << 85
    summaries = []
    with (output / "native_b_events.jsonl").open("a") as events, (
        output / "native_b_candidates.jsonl"
    ).open("a") as candidates:
        emit(events, {
            "event": "start", "pid": os.getpid(), "python": platform.python_version(),
            "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "lengths": [12, 13], "cap_exclusive": cap,
        })
        try:
            for ell in (12, 13):
                renewal = 41 - ell
                modulus = 1 << (120 - ell)
                mask = modulus - 1
                inverse = pow(3**41, -1, modulus)
                marker = (1 << 65) * ((1 << (54 - ell)) - 1)
                base = (3**ell) * (3**renewal - (1 << renewal))
                base += (1 << renewal) * (3 ** (ell - 1))
                table = [
                    {cut: (3 ** (ell - 1 - j)) * (1 << (renewal + j + cut))
                     for cut in range(1, 24)}
                    for j in range(1, ell)
                ]
                digest = hashlib.sha256()
                minimum = None
                minimum_witness = None
                last_witness = None
                admitted = []
                checked_controls = 0
                count = 0
                for cuts in itertools.combinations(range(1, 24), ell - 1):
                    rho = base + sum(table[j][cut] for j, cut in enumerate(cuts))
                    source = ((marker - rho) * inverse) & mask
                    digest.update(source.to_bytes(16, "big"))
                    count += 1
                    is_new_min = minimum is None or source < minimum
                    if is_new_min or 0 < source < cap or count == 1:
                        record = witness(ell, cuts, rho, source)
                        if (3**41 * source + rho - marker) % modulus:
                            raise ValueError("source congruence mismatch")
                        checked_controls += 1
                        if is_new_min:
                            minimum, minimum_witness = source, record
                        if 0 < source < cap:
                            admitted.append(record)
                            emit(candidates, record)
                    last_witness = (cuts, rho, source)
                    if count % 25000 == 0:
                        elapsed = time.monotonic() - start
                        checkpoint = {
                            "event": "progress", "ell": ell, "processed": count,
                            "expected": math.comb(23, ell - 1), "minimum": minimum,
                            "admitted": len(admitted), "elapsed_seconds": round(elapsed, 3),
                        }
                        emit(events, checkpoint)
                        print(json.dumps(checkpoint, sort_keys=True), flush=True)
                        if elapsed > 300:
                            raise TimeoutError("preregistered elapsed ceiling reached")
                if count != math.comb(23, ell - 1):
                    raise ValueError("enumeration incomplete")
                if last_witness is None:
                    raise ValueError("empty enumeration")
                witness(ell, *last_witness)
                checked_controls += 1
                result = {
                    "ell": ell, "count": count, "expected": math.comb(23, ell - 1),
                    "minimum": minimum, "minimum_witness": minimum_witness,
                    "admitted_count": len(admitted), "admitted": admitted,
                    "residue_sequence_sha256": digest.hexdigest(),
                    "native_control_count": checked_controls,
                }
                summaries.append(result)
                emit(events, {"event": "length_complete", **result})
                (output / "native_b_partial.json").write_text(json.dumps({
                    "status": "partial", "results": summaries
                }, sort_keys=True, indent=2) + "\n")
            final = {
                "status": "complete", "lengths": [12, 13], "cap_exclusive": cap,
                "total_count": sum(item["count"] for item in summaries),
                "elapsed_seconds": round(time.monotonic() - start, 3),
                "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                "results": summaries,
            }
            (output / "native_b_summary.json").write_text(
                json.dumps(final, sort_keys=True, indent=2) + "\n"
            )
            emit(events, {"event": "complete", "total_count": final["total_count"],
                          "elapsed_seconds": final["elapsed_seconds"]})
            print(json.dumps(final, sort_keys=True), flush=True)
        except BaseException as error:
            emit(events, {"event": "failed", "error_type": type(error).__name__,
                          "error": str(error), "elapsed_seconds": time.monotonic() - start})
            raise


if __name__ == "__main__":
    main()

