#!/usr/bin/env python3
"""Exact finite audit of Brox's direct descent-source obstruction on negative rows."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import json
import signal
import time
from collections import Counter
from dataclasses import dataclass
from math import gcd
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import cycle_denominator, cyclic_numerator
from tools.classify_primitive_cycles import binary_necklaces, is_primitive_word

SCHEMA_VERSION = "negative-brox-direct-v1"
CSV_FIELDS = (
    "schema_version",
    "length",
    "odd_steps",
    "zero_steps",
    "word",
    "gaps",
    "descents",
    "denominator_abs",
    "rho",
    "q0_abs",
    "brox_sources",
    "min_brox_source",
    "min_source_ratio_num",
    "min_source_ratio_den",
    "size_excluded",
    "size_boundary",
    "full_divisibility",
)


@dataclass
class ProbeState:
    """Mutable durable counters for one probe run."""

    necklaces_seen: int = 0
    primitive_negative_words: int = 0
    rows_written: int = 0
    size_excluded: int = 0
    size_boundary: int = 0
    full_divisibility: int = 0
    current_length: int = 0
    stopped_by_signal: str | None = None


def odd_gap_word(word: tuple[int, ...]) -> tuple[int, ...]:
    """Return cyclic zero counts following each one-bit."""
    positions = [index for index, bit in enumerate(word) if bit == 1]
    if not positions:
        raise ValueError("odd gap word requires at least one one-bit")
    length = len(word)
    return tuple(
        ((positions[(index + 1) % len(positions)] - position) % length or length) - 1
        for index, position in enumerate(positions)
    )


def brox_sources(gaps: tuple[int, ...]) -> tuple[int, ...]:
    """Return Brox's cyclic descent-compressed source values ``H_j``."""
    sites = [index for index, gap in enumerate(gaps) if gap > 0]
    if not sites:
        return ()
    odd_steps = len(gaps)
    descents = len(sites)
    distances = tuple(
        (sites[(index + 1) % descents] - site) % odd_steps or odd_steps for index, site in enumerate(sites)
    )
    values: list[int] = []
    for root in range(descents):
        heights = [gaps[sites[(root + offset) % descents]] for offset in range(descents)]
        steps = [distances[(root + offset) % descents] for offset in range(descents)]
        prefix_exponent = 0
        value = 0
        for offset, height in enumerate(heights):
            suffix_distance = sum(steps[offset : descents - 1])
            value += (1 << prefix_exponent) * ((1 << height) - 1) * 3**suffix_distance
            prefix_exponent += height + steps[offset]
        values.append(value)
    return tuple(values)


def word_record(word: tuple[int, ...]) -> dict[str, object]:
    """Return one exact negative-row record and cross-check the two criteria."""
    denominator = cycle_denominator(word)
    if denominator >= 0:
        raise ValueError("record requires a negative determinant")
    denominator_abs = -denominator
    rho = cyclic_numerator(word)
    gaps = odd_gap_word(word)
    sources = brox_sources(gaps)
    rho_divisible = rho % denominator_abs == 0
    if sources:
        source_divisible = all(source % denominator_abs == 0 for source in sources)
        if source_divisible != rho_divisible:
            raise ArithmeticError("Brox and ordinary full-character divisibility disagree")
        minimum = min(sources)
        size_excluded = minimum < denominator_abs
        size_boundary = minimum == denominator_abs
        ratio_num = minimum
        ratio_den = denominator_abs
    else:
        if gaps != (0,) or denominator_abs != 1 or not rho_divisible:
            raise ArithmeticError("unexpected non-descending negative control")
        minimum = None
        size_excluded = False
        size_boundary = True
        ratio_num = 1
        ratio_den = 1
    return {
        "schema_version": SCHEMA_VERSION,
        "length": len(word),
        "odd_steps": sum(word),
        "zero_steps": len(word) - sum(word),
        "word": "".join(map(str, word)),
        "gaps": json.dumps(gaps, separators=(",", ":")),
        "descents": len(sources),
        "denominator_abs": denominator_abs,
        "rho": rho,
        "q0_abs": denominator_abs // gcd(denominator_abs, rho),
        "brox_sources": json.dumps(sources, separators=(",", ":")),
        "min_brox_source": "" if minimum is None else minimum,
        "min_source_ratio_num": ratio_num,
        "min_source_ratio_den": ratio_den,
        "size_excluded": int(size_excluded),
        "size_boundary": int(size_boundary),
        "full_divisibility": int(rho_divisible),
    }


def _paths(prefix: Path) -> dict[str, Path]:
    return {
        "csv": prefix.with_suffix(".csv"),
        "events": prefix.with_name(prefix.name + "_events.jsonl"),
        "checkpoint": prefix.with_name(prefix.name + "_checkpoint.json"),
        "metadata": prefix.with_name(prefix.name + "_metadata.json"),
        "summary": prefix.with_name(prefix.name + "_summary.md"),
    }


def _validate_probe_args(max_length: int, heartbeat_seconds: float, checkpoint_rows: int) -> None:
    if max_length <= 0:
        raise ValueError("max_length must be positive")
    if heartbeat_seconds <= 0:
        raise ValueError("heartbeat_seconds must be positive")
    if checkpoint_rows <= 0:
        raise ValueError("checkpoint_rows must be positive")


def _is_primitive_negative_word(word: tuple[int, ...]) -> bool:
    return any(word) and is_primitive_word(word) and cycle_denominator(word) < 0


def _atomic_json(path: Path, value: object) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")
    temporary.replace(path)


def _write_summary(
    path: Path,
    *,
    max_length: int,
    state: ProbeState,
    by_length: Counter[int],
    by_descent: Counter[int],
    output_csv: Path,
    events: Path,
) -> None:
    status = "stopped" if state.stopped_by_signal else "complete"
    lines = [
        "# Negative Brox Direct-Obstruction Census",
        "",
        f"Status: **{status}**",
        "",
        "This exact finite probe enumerates primitive binary necklaces on negative-determinant",
        "rows and compares ordinary full-character divisibility with Brox's descent-compressed",
        "source criterion. `size_excluded` means `min(H_j) < |D|`; it is a sufficient",
        "nonexistence certificate, not a claim beyond the displayed finite domain.",
        "",
        f"- requested maximum length: `{max_length}`",
        f"- last completed/current length: `{state.current_length}`",
        f"- primitive negative necklaces: `{state.primitive_negative_words}`",
        f"- size-excluded: `{state.size_excluded}`",
        f"- exact boundary records (including the $\\delta=0$ control): `{state.size_boundary}`",
        f"- full-divisibility hits: `{state.full_divisibility}`",
        f"- raw rows: [{output_csv.name}]({output_csv.name})",
        f"- event stream: [{events.name}]({events.name})",
        "",
        "## Counts By Length",
        "",
        "| length | primitive negative necklaces |",
        "|---:|---:|",
    ]
    lines.extend(f"| {length} | {by_length[length]} |" for length in sorted(by_length))
    lines.extend(
        [
            "",
            "## Counts By Descent Support",
            "",
            "| descents | primitive negative necklaces |",
            "|---:|---:|",
        ]
    )
    lines.extend(f"| {descent} | {by_descent[descent]} |" for descent in sorted(by_descent))
    path.write_text("\n".join(lines) + "\n")


def run_probe(
    *,
    max_length: int,
    output_prefix: Path,
    heartbeat_seconds: float = 2.0,
    checkpoint_rows: int = 500,
) -> ProbeState:
    """Stream the exact census and durable checkpoints."""
    _validate_probe_args(max_length, heartbeat_seconds, checkpoint_rows)
    paths = _paths(output_prefix)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    state = ProbeState()
    by_length: Counter[int] = Counter()
    by_descent: Counter[int] = Counter()
    stop_requested = False

    def request_stop(signum: int, _frame: object) -> None:
        nonlocal stop_requested
        stop_requested = True
        state.stopped_by_signal = signal.Signals(signum).name

    previous_handlers = {signum: signal.signal(signum, request_stop) for signum in (signal.SIGINT, signal.SIGTERM)}
    metadata = {
        "schema_version": SCHEMA_VERSION,
        "max_length": max_length,
        "heartbeat_seconds": heartbeat_seconds,
        "checkpoint_rows": checkpoint_rows,
        "output_prefix": str(output_prefix),
        "started_unix": time.time(),
    }
    _atomic_json(paths["metadata"], metadata)
    last_heartbeat = time.monotonic()

    def durable_update(event: str) -> None:
        checkpoint = {
            **state.__dict__,
            "by_length": dict(sorted(by_length.items())),
            "by_descent": dict(sorted(by_descent.items())),
            "updated_unix": time.time(),
        }
        _atomic_json(paths["checkpoint"], checkpoint)
        with paths["events"].open("a") as event_handle:
            event_handle.write(json.dumps({"event": event, **checkpoint}, sort_keys=True) + "\n")
            event_handle.flush()
        _write_summary(
            paths["summary"],
            max_length=max_length,
            state=state,
            by_length=by_length,
            by_descent=by_descent,
            output_csv=paths["csv"],
            events=paths["events"],
        )

    try:
        with paths["csv"].open("w", newline="") as csv_handle:
            writer = csv.DictWriter(csv_handle, fieldnames=CSV_FIELDS)
            writer.writeheader()
            csv_handle.flush()
            durable_update("start")
            for length in range(1, max_length + 1):
                state.current_length = length
                length_start = time.monotonic()
                for word in binary_necklaces(length):
                    state.necklaces_seen += 1
                    if stop_requested:
                        break
                    row_written = False
                    if _is_primitive_negative_word(word):
                        record = word_record(word)
                        writer.writerow(record)
                        state.primitive_negative_words += 1
                        state.rows_written += 1
                        state.size_excluded += int(record["size_excluded"])
                        state.size_boundary += int(record["size_boundary"])
                        state.full_divisibility += int(record["full_divisibility"])
                        by_length[length] += 1
                        by_descent[int(record["descents"])] += 1
                        row_written = True
                    now = time.monotonic()
                    due_rows = row_written and state.rows_written % checkpoint_rows == 0
                    due_time = now - last_heartbeat >= heartbeat_seconds
                    if due_rows or due_time:
                        csv_handle.flush()
                        durable_update("checkpoint")
                        print(
                            f"[negative-brox] n={length} seen={state.necklaces_seen} "
                            f"rows={state.rows_written} "
                            f"size_excluded={state.size_excluded} hits={state.full_divisibility}",
                            flush=True,
                        )
                        last_heartbeat = now
                csv_handle.flush()
                durable_update("length_complete" if not stop_requested else "signal_stop")
                print(
                    f"[negative-brox-length] n={length} negative={by_length[length]} "
                    f"elapsed={time.monotonic() - length_start:.3f}s",
                    flush=True,
                )
                if stop_requested:
                    break
            durable_update("complete" if not stop_requested else "stopped")
    finally:
        for signum, handler in previous_handlers.items():
            signal.signal(signum, handler)
    return state


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-length", type=int, default=20)
    parser.add_argument(
        "--output-prefix",
        type=Path,
        default=Path("working_data/negative_determinant_cycles/brox_direct_n20_20260731"),
    )
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--checkpoint-rows", type=int, default=500)
    args = parser.parse_args()
    run_probe(
        max_length=args.max_length,
        output_prefix=args.output_prefix,
        heartbeat_seconds=args.heartbeat_seconds,
        checkpoint_rows=args.checkpoint_rows,
    )


if __name__ == "__main__":
    main()
