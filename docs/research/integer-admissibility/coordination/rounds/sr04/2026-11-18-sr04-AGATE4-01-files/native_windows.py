"""Bounded native-window discovery; exact predicates, no external dependencies."""
from __future__ import annotations

from bisect import bisect_left
from pathlib import Path
import json
import platform
import sys
import time

HERE = Path(__file__).resolve().parent
N, U = 485, 306
D = (1 << N) - 3**U


def step(value: int) -> int:
    return (3 * value + 1) // 2 if value % 2 else value // 2


def trace(start: int, limit: int) -> tuple[list[int], list[int]]:
    states, counts = [start], [0]
    for _ in range(limit):
        if states[-1] <= 2:
            break
        counts.append(counts[-1] + states[-1] % 2)
        states.append(step(states[-1]))
    return states, counts


def exact_witness(start: int, provenance: dict) -> dict | None:
    states, counts = trace(start, N)
    if len(states) != N + 1 or min(states) <= 2 or counts[-1] != U:
        return None
    error = abs(states[-1] - start)
    if not error or error**10 >= start**9:
        return None
    return {
        **provenance, "start": start, "end": states[-1], "n": N, "u": U,
        "error": error, "quality_exact": error**10 < start**9,
        "descending": states[-1] < start,
        "automatic_scale_exact": D**10 * start <= 1 << (10 * N),
        "minimum": min(states), "minimum_at": states.index(min(states)),
        "maximum": max(states), "maximum_at": states.index(max(states)),
        "first_below": next((i for i, v in enumerate(states) if v < start), None),
        "word": "".join(str(v % 2) for v in states[:-1]), "states": states,
    }


def seeds():
    for value in (27, 837799, 63728127, 670617279):
        yield "named-control", value, {}
    for exponent in (64, 72, 80, 88, 92, 96, 97, 98, 99):
        for coefficient in range(1, 256, 2):
            value = (coefficient << exponent) - 1
            if value < 1 << 99:
                yield "odd-rise", value, {"a": exponent, "c": coefficient}


def main() -> None:
    begun = time.monotonic()
    summary = {
        "status": "running", "python": sys.version,
        "platform": platform.platform(), "seed_count": 0, "transitions": 0,
        "windows": 0, "full_signature_windows": 0,
        "padding_candidates": 0, "best_signature_start": None,
        "best_485_odd_count": None, "witness": None,
    }
    with (HERE / "progress.jsonl").open("w", encoding="utf-8") as log:
        def emit(record: dict) -> None:
            message = json.dumps(record, sort_keys=True)
            log.write(message + "\n")
            log.flush()
            print(message, flush=True)

        emit({"event": "start", "python": sys.version})
        for family, seed, parameters in seeds():
            if summary["seed_count"] >= 2048 or time.monotonic() - begun >= 120:
                summary["status"] = "limit"
                break
            states, counts = trace(seed, 1455)
            summary["seed_count"] += 1
            summary["transitions"] += len(states) - 1
            maximum_count = None
            for offset in range(max(0, len(states) - N)):
                odd_count = counts[offset + N] - counts[offset]
                maximum_count = max(maximum_count or 0, odd_count)
                summary["windows"] += 1
                if odd_count == U:
                    summary["full_signature_windows"] += 1
                    previous = summary["best_signature_start"]
                    if previous is None or states[offset] < previous:
                        summary["best_signature_start"] = states[offset]
                    result = exact_witness(states[offset], {
                        "method": "moving-window", "seed": seed,
                        "offset": offset, "padding": 0, "family": family,
                        **parameters,
                    })
                    if result is not None:
                        summary["witness"] = result
                        break
            if summary["witness"] is None:
                for offset in range(len(states) - 1):
                    end = bisect_left(counts, counts[offset] + U, lo=offset + 1)
                    if end >= len(states) or end - offset > N:
                        continue
                    padding = N - (end - offset)
                    start = states[offset] << padding
                    summary["padding_candidates"] += 1
                    error = abs(states[end] - start)
                    if error and error**10 < start**9:
                        result = exact_witness(start, {
                            "method": "even-padding", "seed": seed,
                            "offset": offset, "segment_length": end - offset,
                            "padding": padding, "family": family, **parameters,
                        })
                        if result is not None:
                            summary["witness"] = result
                            break
            if maximum_count is not None:
                summary["best_485_odd_count"] = max(
                    summary["best_485_odd_count"] or 0, maximum_count)
            emit({"event": "seed", "family": family, "seed": seed,
                  "steps": len(states) - 1, "maximum_485_odds": maximum_count,
                  "seed_count": summary["seed_count"],
                  "witness": summary["witness"] is not None})
            (HERE / "result.json").write_text(
                json.dumps(summary, indent=2) + "\n", encoding="utf-8")
            if summary["witness"] is not None:
                summary["status"] = "witness-found"
                break
        else:
            summary["status"] = "panel-completed"
        summary["elapsed_seconds"] = time.monotonic() - begun
        (HERE / "result.json").write_text(
            json.dumps(summary, indent=2) + "\n", encoding="utf-8")
        emit({"event": "finish", "status": summary["status"],
              "seeds": summary["seed_count"], "transitions": summary["transitions"],
              "elapsed_seconds": summary["elapsed_seconds"]})


if __name__ == "__main__":
    main()
