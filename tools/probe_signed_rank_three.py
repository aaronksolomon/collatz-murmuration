#!/usr/bin/env python3
"""Exact compressed census of coprime negative rank-three descent data."""

from __future__ import annotations

import argparse
import csv
import json
import signal
import sys
import time
from dataclasses import asdict, dataclass
from math import gcd
from pathlib import Path
from typing import Iterator

SCHEMA_VERSION = "signed-negative-rank-three-v1"
SURVIVOR_FIELDS = (
    "schema_version",
    "length",
    "odd_steps",
    "zero_steps",
    "heights",
    "distances",
    "denominator_abs",
    "brox_sources",
    "min_brox_source",
    "full_divisibility",
    "quotients",
)
ROW_FIELDS = (
    "schema_version",
    "length",
    "odd_steps",
    "zero_steps",
    "candidates",
    "size_excluded",
    "size_survivors",
    "full_divisibility",
    "least_survivor_num",
    "least_survivor_den",
    "closest_excluded_num",
    "closest_excluded_den",
)


@dataclass
class ProbeState:
    """Mutable durable counters for one exact census."""

    lengths_completed: int = 0
    rows_completed: int = 0
    candidates: int = 0
    size_excluded: int = 0
    size_survivors: int = 0
    full_divisibility: int = 0
    current_length: int = 0
    current_odd_steps: int = 0
    current_zero_steps: int = 0
    current_heights: tuple[int, int, int] | None = None
    current_distances: tuple[int, int, int] | None = None
    stopped_by_signal: str | None = None
    complete: bool = False


def positive_triples(total: int) -> Iterator[tuple[int, int, int]]:
    """Yield all ordered positive triples with the declared sum."""
    if total < 3:
        return
    for first in range(1, total - 1):
        for second in range(1, total - first):
            yield first, second, total - first - second


def canonical_pair_rotation(heights: tuple[int, int, int], distances: tuple[int, int, int]) -> bool:
    """Return whether paired descent data are least under cyclic rotation."""
    pairs = tuple(zip(heights, distances, strict=True))
    rotations = (pairs, pairs[1:] + pairs[:1], pairs[2:] + pairs[:2])
    return pairs == min(rotations)


def rank_three_sources(heights: tuple[int, int, int], distances: tuple[int, int, int]) -> tuple[int, int, int]:
    """Return the three exact Brox sources for compressed rank three."""
    values: list[int] = []
    for root in range(3):
        h0, h1, h2 = (heights[(root + offset) % 3] for offset in range(3))
        d0, d1, _d2 = (distances[(root + offset) % 3] for offset in range(3))
        value = (
            ((1 << h0) - 1) * 3 ** (d0 + d1)
            + (1 << (h0 + d0)) * ((1 << h1) - 1) * 3**d1
            + (1 << (h0 + d0 + h1 + d1)) * ((1 << h2) - 1)
        )
        values.append(value)
    return tuple(values)  # type: ignore[return-value]


def candidate_record(
    *,
    length: int,
    odd_steps: int,
    heights: tuple[int, int, int],
    distances: tuple[int, int, int],
) -> dict[str, object]:
    """Return one exact survivor record and cross-check source propagation."""
    zero_steps = length - odd_steps
    denominator_abs = 3**odd_steps - (1 << length)
    if denominator_abs <= 0:
        raise ValueError("candidate must lie on a negative-determinant row")
    sources = rank_three_sources(heights, distances)
    divisible = sources[0] % denominator_abs == 0
    if any((source % denominator_abs == 0) != divisible for source in sources):
        raise ArithmeticError("Brox divisibility did not propagate between roots")
    quotients = tuple(source // denominator_abs for source in sources) if divisible else ()
    if quotients and any(quotient <= 0 or quotient % 2 == 0 for quotient in quotients):
        raise ArithmeticError("closed quotient circuit must be positive and odd")
    return {
        "schema_version": SCHEMA_VERSION,
        "length": length,
        "odd_steps": odd_steps,
        "zero_steps": zero_steps,
        "heights": json.dumps(heights, separators=(",", ":")),
        "distances": json.dumps(distances, separators=(",", ":")),
        "denominator_abs": denominator_abs,
        "brox_sources": json.dumps(sources, separators=(",", ":")),
        "min_brox_source": min(sources),
        "full_divisibility": int(divisible),
        "quotients": json.dumps(quotients, separators=(",", ":")),
    }


def _paths(prefix: Path) -> dict[str, Path]:
    return {
        "survivors": prefix.with_name(prefix.name + "_survivors.csv"),
        "rows": prefix.with_name(prefix.name + "_rows.csv"),
        "events": prefix.with_name(prefix.name + "_events.jsonl"),
        "checkpoint": prefix.with_name(prefix.name + "_checkpoint.json"),
        "metadata": prefix.with_name(prefix.name + "_metadata.json"),
        "summary": prefix.with_name(prefix.name + "_summary.md"),
    }


def _atomic_json(path: Path, value: object) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")
    temporary.replace(path)


def _ratio_less(
    left_num: int,
    left_den: int,
    right: tuple[int, int] | None,
) -> bool:
    return right is None or left_num * right[1] < right[0] * left_den


def _ratio_greater(
    left_num: int,
    left_den: int,
    right: tuple[int, int] | None,
) -> bool:
    return right is None or left_num * right[1] > right[0] * left_den


def _write_summary(
    path: Path,
    *,
    state: ProbeState,
    max_length: int,
    paths: dict[str, Path],
    command: str,
) -> None:
    status = "complete" if state.complete else "stopped" if state.stopped_by_signal else "running"
    lines = [
        "# Coprime Negative Rank-Three Census",
        "",
        f"Status: **{status}**",
        "",
        "This deterministic exact probe enumerates paired positive-height and",
        "positive-distance triples modulo cyclic rotation on every coprime",
        "negative-determinant row in the declared length range. It tests Brox's",
        "exact source divisibility and writes every candidate surviving the strict",
        "size gate. It does not test cap minimality and claims nothing beyond the",
        "completed finite domain.",
        "",
        f"- requested maximum binary length: `{max_length}`",
        f"- last/current length: `{state.current_length}`",
        f"- completed lengths: `{state.lengths_completed}`",
        f"- completed coprime rows: `{state.rows_completed}`",
        f"- canonical rank-three candidates: `{state.candidates}`",
        f"- strict size exclusions: `{state.size_excluded}`",
        f"- size survivors: `{state.size_survivors}`",
        f"- exact divisibility hits: `{state.full_divisibility}`",
        f"- row aggregates: [{paths['rows'].name}]({paths['rows'].name})",
        f"- survivor rows: [{paths['survivors'].name}]({paths['survivors'].name})",
        f"- event stream: [{paths['events'].name}]({paths['events'].name})",
        f"- reproducibility command: `{command}`",
        "",
        "A stopped run remains a partial certificate only through its recorded",
        "completed rows and candidate checkpoint.",
    ]
    path.write_text("\n".join(lines) + "\n")


def _validate_args(max_length: int, heartbeat_seconds: float, checkpoint_candidates: int) -> None:
    if max_length < 6:
        raise ValueError("max_length must be at least six for positive rank-three data")
    if heartbeat_seconds <= 0:
        raise ValueError("heartbeat_seconds must be positive")
    if checkpoint_candidates <= 0:
        raise ValueError("checkpoint_candidates must be positive")


def run_probe(  # noqa: C901 - orchestration keeps every durable update together
    *,
    max_length: int,
    output_prefix: Path,
    heartbeat_seconds: float = 2.0,
    checkpoint_candidates: int = 10_000,
) -> ProbeState:
    """Enumerate and durably stream the exact coprime negative rank-three panel."""
    _validate_args(max_length, heartbeat_seconds, checkpoint_candidates)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    paths = _paths(output_prefix)
    state = ProbeState()
    stop_requested = False
    command = "uv run python " + " ".join(sys.argv)
    metadata = {
        "schema_version": SCHEMA_VERSION,
        "max_length": max_length,
        "heartbeat_seconds": heartbeat_seconds,
        "checkpoint_candidates": checkpoint_candidates,
        "output_prefix": str(output_prefix),
        "command": command,
        "random_seed": None,
        "started_unix": time.time(),
    }
    _atomic_json(paths["metadata"], metadata)

    def request_stop(signum: int, _frame: object) -> None:
        nonlocal stop_requested
        stop_requested = True
        state.stopped_by_signal = signal.Signals(signum).name

    previous_handlers = {signum: signal.signal(signum, request_stop) for signum in (signal.SIGINT, signal.SIGTERM)}
    last_heartbeat = time.monotonic()

    def durable_update(event: str) -> None:
        checkpoint = {**asdict(state), "updated_unix": time.time()}
        _atomic_json(paths["checkpoint"], checkpoint)
        with paths["events"].open("a") as handle:
            handle.write(json.dumps({"event": event, **checkpoint}, sort_keys=True) + "\n")
            handle.flush()
        _write_summary(
            paths["summary"],
            state=state,
            max_length=max_length,
            paths=paths,
            command=command,
        )

    try:
        with (
            paths["survivors"].open("w", newline="") as survivor_handle,
            paths["rows"].open("w", newline="") as row_handle,
        ):
            survivor_writer = csv.DictWriter(survivor_handle, fieldnames=SURVIVOR_FIELDS)
            row_writer = csv.DictWriter(row_handle, fieldnames=ROW_FIELDS)
            survivor_writer.writeheader()
            row_writer.writeheader()
            survivor_handle.flush()
            row_handle.flush()
            durable_update("start")

            for length in range(6, max_length + 1):
                state.current_length = length
                for odd_steps in range(3, length - 2):
                    zero_steps = length - odd_steps
                    if gcd(length, odd_steps) != 1 or (1 << length) >= 3**odd_steps:
                        continue
                    state.current_odd_steps = odd_steps
                    state.current_zero_steps = zero_steps
                    row_candidates = row_excluded = row_survivors = row_hits = 0
                    least_survivor: tuple[int, int] | None = None
                    closest_excluded: tuple[int, int] | None = None
                    denominator_abs = 3**odd_steps - (1 << length)

                    for heights in positive_triples(zero_steps):
                        for distances in positive_triples(odd_steps):
                            if not canonical_pair_rotation(heights, distances):
                                continue
                            state.current_heights = heights
                            state.current_distances = distances
                            sources = rank_three_sources(heights, distances)
                            minimum = min(sources)
                            state.candidates += 1
                            row_candidates += 1
                            if minimum < denominator_abs:
                                state.size_excluded += 1
                                row_excluded += 1
                                if _ratio_greater(minimum, denominator_abs, closest_excluded):
                                    closest_excluded = minimum, denominator_abs
                            else:
                                record = candidate_record(
                                    length=length,
                                    odd_steps=odd_steps,
                                    heights=heights,
                                    distances=distances,
                                )
                                survivor_writer.writerow(record)
                                state.size_survivors += 1
                                row_survivors += 1
                                hit = int(record["full_divisibility"])
                                state.full_divisibility += hit
                                row_hits += hit
                                if _ratio_less(minimum, denominator_abs, least_survivor):
                                    least_survivor = minimum, denominator_abs

                            now = time.monotonic()
                            due_count = state.candidates % checkpoint_candidates == 0
                            due_time = now - last_heartbeat >= heartbeat_seconds
                            if due_count or due_time or stop_requested:
                                survivor_handle.flush()
                                row_handle.flush()
                                durable_update("signal_stop" if stop_requested else "checkpoint")
                                print(
                                    f"[rank3] n={length} u={odd_steps} candidates={state.candidates} "
                                    f"survivors={state.size_survivors} hits={state.full_divisibility}",
                                    flush=True,
                                )
                                last_heartbeat = now
                            if stop_requested:
                                break
                        if stop_requested:
                            break

                    if stop_requested:
                        break
                    row_writer.writerow(
                        {
                            "schema_version": SCHEMA_VERSION,
                            "length": length,
                            "odd_steps": odd_steps,
                            "zero_steps": zero_steps,
                            "candidates": row_candidates,
                            "size_excluded": row_excluded,
                            "size_survivors": row_survivors,
                            "full_divisibility": row_hits,
                            "least_survivor_num": "" if least_survivor is None else least_survivor[0],
                            "least_survivor_den": "" if least_survivor is None else least_survivor[1],
                            "closest_excluded_num": "" if closest_excluded is None else closest_excluded[0],
                            "closest_excluded_den": "" if closest_excluded is None else closest_excluded[1],
                        }
                    )
                    row_handle.flush()
                    survivor_handle.flush()
                    state.rows_completed += 1
                    durable_update("row_complete")
                    print(
                        f"[rank3-row] n={length} u={odd_steps} candidates={row_candidates} "
                        f"survivors={row_survivors} hits={row_hits}",
                        flush=True,
                    )
                if stop_requested:
                    break
                state.lengths_completed += 1
                durable_update("length_complete")

            state.complete = not stop_requested
            durable_update("complete" if state.complete else "stopped")
    finally:
        for signum, handler in previous_handlers.items():
            signal.signal(signum, handler)
    return state


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-length", type=int, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--checkpoint-candidates", type=int, default=10_000)
    args = parser.parse_args()
    run_probe(
        max_length=args.max_length,
        output_prefix=args.output_prefix,
        heartbeat_seconds=args.heartbeat_seconds,
        checkpoint_candidates=args.checkpoint_candidates,
    )


if __name__ == "__main__":
    main()
