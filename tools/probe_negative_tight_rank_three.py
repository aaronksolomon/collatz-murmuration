#!/usr/bin/env python3
"""Probe the exact three-transition return equation on the negative tight ray."""

from __future__ import annotations

import argparse
import csv
import json
import signal
import sys
import time
from dataclasses import asdict, dataclass
from pathlib import Path

SCHEMA_VERSION = "negative-tight-rank-three-v1"
CSV_FIELDS = (
    "schema_version",
    "exponent",
    "a",
    "first_quotient_bits",
    "b1",
    "c",
    "third_height",
    "third_state_bits",
    "third_vs_start",
    "terminal_tight_exponent",
    "unique_tight_branch",
    "status",
)


@dataclass
class ProbeState:
    """Durable counters for one exact exponent panel."""

    exponents_completed: int = 0
    unique_tight_candidates: int = 0
    second_quotient_tight: int = 0
    exact_rank_three_returns: int = 0
    other_tight_returns: int = 0
    non_tight_third_states: int = 0
    current_exponent: int = 0
    stopped_by_signal: str | None = None
    complete: bool = False


def valuation_two(value: int) -> int:
    """Return the exact two-adic valuation of a positive integer."""
    if value <= 0:
        raise ValueError("valuation requires a positive integer")
    return (value & -value).bit_length() - 1


def power_two_exponent(value: int) -> int | None:
    """Return ``q`` exactly when ``value == 2**q``."""
    if value <= 0 or value & (value - 1):
        return None
    return value.bit_length() - 1


def analyze_exponent(exponent: int, *, power_three: int | None = None) -> dict[str, object]:
    """Evaluate SDP-R13.5 exactly for one even starting exponent."""
    if exponent < 2 or exponent % 2:
        raise ValueError("the negative tight rank-three branch requires an even exponent >= 2")
    three_to_p = pow(3, exponent) if power_three is None else power_three
    if three_to_p != pow(3, exponent):
        raise ValueError("power_three does not equal 3**exponent")

    a = valuation_two(exponent)
    first_quotient = (three_to_p - 1) >> (a + 2)
    second_numerator = pow(3, a + 1) * first_quotient + 1
    b1 = valuation_two(second_numerator)
    second_state = second_numerator >> b1
    c = valuation_two(second_state - 1)
    second_quotient = (second_state - 1) >> c

    third_numerator = pow(3, c) * second_quotient + 1
    third_height = valuation_two(third_numerator)
    third_state = third_numerator >> third_height
    start_state = (1 << exponent) + 1
    third_vs_start = (third_state > start_state) - (third_state < start_state)
    terminal_exponent = power_two_exponent(third_state - 1)

    unique_tight_branch = second_quotient >= 3
    if not unique_tight_branch:
        status = "second_quotient_tight"
    elif third_state == start_state:
        status = "exact_rank_three_return"
    elif terminal_exponent is not None:
        status = "other_tight_return"
    else:
        status = "non_tight_third_state"

    return {
        "schema_version": SCHEMA_VERSION,
        "exponent": exponent,
        "a": a,
        "first_quotient_bits": first_quotient.bit_length(),
        "b1": b1,
        "c": c,
        "third_height": third_height,
        "third_state_bits": third_state.bit_length(),
        "third_vs_start": third_vs_start,
        "terminal_tight_exponent": "" if terminal_exponent is None else terminal_exponent,
        "unique_tight_branch": int(unique_tight_branch),
        "status": status,
    }


def _paths(prefix: Path) -> dict[str, Path]:
    return {
        "csv": prefix.with_suffix(".csv"),
        "events": prefix.with_name(prefix.name + "_events.jsonl"),
        "checkpoint": prefix.with_name(prefix.name + "_checkpoint.json"),
        "metadata": prefix.with_name(prefix.name + "_metadata.json"),
        "summary": prefix.with_name(prefix.name + "_summary.md"),
    }


def _atomic_json(path: Path, value: object) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")
    temporary.replace(path)


def _write_summary(
    path: Path,
    *,
    state: ProbeState,
    min_exponent: int,
    max_exponent: int,
    paths: dict[str, Path],
    command: str,
) -> None:
    status = "complete" if state.complete else "stopped" if state.stopped_by_signal else "running"
    lines = [
        "# Negative Tight Rank-Three Return Probe",
        "",
        f"Status: **{status}**",
        "",
        "This deterministic exact probe tests SDP-R13.5 on every even exponent",
        "in the declared range. It evaluates exactly three negative signed-descent",
        "transitions from $2^p+1$ and asks whether the unique-$M_i=1$ branch",
        "returns to the same state. It is not a generic eventual-return probe.",
        "",
        f"- even exponent domain: `{min_exponent} <= p <= {max_exponent}`",
        f"- exponents completed: `{state.exponents_completed}`",
        f"- unique-tight candidates: `{state.unique_tight_candidates}`",
        f"- second quotient also tight: `{state.second_quotient_tight}`",
        f"- exact three-transition returns: `{state.exact_rank_three_returns}`",
        f"- other tight third states: `{state.other_tight_returns}`",
        f"- non-tight third states: `{state.non_tight_third_states}`",
        f"- raw rows: [{paths['csv'].name}]({paths['csv'].name})",
        f"- event stream: [{paths['events'].name}]({paths['events'].name})",
        f"- reproducibility command: `{command}`",
        "",
        "Every row uses arbitrary-precision integer arithmetic. A complete run",
        "proves only the displayed finite exponent statement; it makes no claim",
        "outside the panel or about rank-three circuits with all quotients at least three.",
    ]
    path.write_text("\n".join(lines) + "\n")


def _validate_args(
    min_exponent: int,
    max_exponent: int,
    heartbeat_seconds: float,
    checkpoint_exponents: int,
) -> tuple[int, int]:
    if min_exponent < 2 or max_exponent < min_exponent:
        raise ValueError("require 2 <= min_exponent <= max_exponent")
    if heartbeat_seconds <= 0:
        raise ValueError("heartbeat_seconds must be positive")
    if checkpoint_exponents <= 0:
        raise ValueError("checkpoint_exponents must be positive")
    first_even = min_exponent + min_exponent % 2
    last_even = max_exponent - max_exponent % 2
    if first_even > last_even:
        raise ValueError("the requested interval contains no even exponent")
    return first_even, last_even


def _require_fresh_output(paths: dict[str, Path]) -> None:
    existing = [path for path in paths.values() if path.exists()]
    if existing:
        names = ", ".join(str(path) for path in existing)
        raise FileExistsError(f"refusing to overwrite existing probe artifacts: {names}")


def run_probe(  # noqa: C901 - streaming orchestration keeps durability paths together
    *,
    min_exponent: int,
    max_exponent: int,
    heartbeat_seconds: float,
    checkpoint_exponents: int,
    output_prefix: Path,
) -> ProbeState:
    """Run and durably stream the exact unique-tight rank-three panel."""
    first_even, last_even = _validate_args(
        min_exponent,
        max_exponent,
        heartbeat_seconds,
        checkpoint_exponents,
    )
    paths = _paths(output_prefix)
    _require_fresh_output(paths)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    state = ProbeState(current_exponent=first_even)
    stop_requested = False
    command = "uv run python " + " ".join(sys.argv)
    metadata = {
        "schema_version": SCHEMA_VERSION,
        "min_exponent": first_even,
        "max_exponent": last_even,
        "heartbeat_seconds": heartbeat_seconds,
        "checkpoint_exponents": checkpoint_exponents,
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

    previous_handlers = {number: signal.signal(number, request_stop) for number in (signal.SIGINT, signal.SIGTERM)}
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
            min_exponent=first_even,
            max_exponent=last_even,
            paths=paths,
            command=command,
        )

    three_to_p = pow(3, first_even)
    try:
        with paths["csv"].open("x", newline="") as csv_handle:
            writer = csv.DictWriter(csv_handle, fieldnames=CSV_FIELDS)
            writer.writeheader()
            csv_handle.flush()
            durable_update("start")

            for exponent in range(first_even, last_even + 1, 2):
                state.current_exponent = exponent
                record = analyze_exponent(exponent, power_three=three_to_p)
                writer.writerow(record)
                csv_handle.flush()
                state.exponents_completed += 1
                status = str(record["status"])
                if int(record["unique_tight_branch"]):
                    state.unique_tight_candidates += 1
                if status == "second_quotient_tight":
                    state.second_quotient_tight += 1
                elif status == "exact_rank_three_return":
                    state.exact_rank_three_returns += 1
                elif status == "other_tight_return":
                    state.other_tight_returns += 1
                else:
                    state.non_tight_third_states += 1

                now = time.monotonic()
                due_count = state.exponents_completed % checkpoint_exponents == 0
                due_time = now - last_heartbeat >= heartbeat_seconds
                if due_count or due_time or stop_requested:
                    durable_update("signal_stop" if stop_requested else "checkpoint")
                    print(
                        f"[tight-rank3] p={exponent} tested={state.exponents_completed} "
                        f"returns={state.exact_rank_three_returns} "
                        f"other_tight={state.other_tight_returns}",
                        flush=True,
                    )
                    last_heartbeat = now
                if stop_requested:
                    durable_update("stopped")
                    return state
                three_to_p *= 9

        state.complete = True
        durable_update("complete")
        return state
    finally:
        for number, handler in previous_handlers.items():
            signal.signal(number, handler)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-exponent", type=int, default=130)
    parser.add_argument("--max-exponent", type=int, required=True)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--checkpoint-exponents", type=int, default=100)
    parser.add_argument("--output-prefix", type=Path, required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    run_probe(
        min_exponent=args.min_exponent,
        max_exponent=args.max_exponent,
        heartbeat_seconds=args.heartbeat_seconds,
        checkpoint_exponents=args.checkpoint_exponents,
        output_prefix=args.output_prefix,
    )


if __name__ == "__main__":
    main()
