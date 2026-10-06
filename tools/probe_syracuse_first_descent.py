#!/usr/bin/env python3
"""Exhaust exact first descent and correction rescue under ``Psi_+``."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import signal
import sys
import time
from collections.abc import Callable
from dataclasses import asdict, dataclass
from pathlib import Path

from collatz.syracuse_descent import bare_skeleton_expands, positive_descent_transition

SCHEMA_VERSION = "syracuse-first-descent-v1"
CSV_FIELDS = (
    "schema_version",
    "start",
    "status",
    "steps",
    "terminal_state",
    "terminal_state_bits",
    "terminal_state_sha256",
    "max_state",
    "max_state_step",
    "max_state_bits",
    "sum_p",
    "sum_h",
    "no_drop_prefixes",
    "bare_expanding_prefixes",
    "rescued_prefixes",
    "first_rescued_step",
    "first_rescued_state",
    "first_rescued_sum_p",
    "first_rescued_sum_h",
    "cycle_entry_step",
    "cycle_length",
)


@dataclass(frozen=True)
class TraceProgress:
    """Exact progress state for one starting value."""

    step: int
    state: int
    max_state: int
    max_state_step: int
    sum_p: int
    sum_h: int
    no_drop_prefixes: int
    bare_expanding_prefixes: int
    rescued_prefixes: int
    first_rescued_step: int | None
    first_rescued_state: int | None
    first_rescued_sum_p: int | None
    first_rescued_sum_h: int | None


@dataclass
class RunState:
    """Durable aggregate and current-start counters."""

    starts_completed: int = 0
    transitions_completed: int = 0
    descents: int = 0
    cycles: int = 0
    step_limits: int = 0
    bit_limits: int = 0
    rescued_starts: int = 0
    rescued_prefixes: int = 0
    longest_descent_steps: int = 0
    longest_descent_start: int | None = None
    largest_state_bits: int = 0
    largest_state_start: int | None = None
    current_start: int = 3
    current_step: int = 0
    current_state: int = 3
    current_max_state_bits: int = 2
    current_sum_p: int = 0
    current_sum_h: int = 0
    current_rescued_prefixes: int = 0
    stopped_by_signal: str | None = None
    complete: bool = False


class ProbeStop(Exception):
    """Internal cooperative-stop signal after a durable checkpoint."""


def _state_digest(state: int) -> str:
    return hashlib.sha256(str(state).encode("ascii")).hexdigest()


def _display_state(state: int) -> str:
    return str(state) if state.bit_length() <= 4096 else ""


def _terminal_record(
    *,
    start: int,
    status: str,
    progress: TraceProgress,
    cycle_entry_step: int | None = None,
    cycle_length: int | None = None,
) -> dict[str, object]:
    return {
        "schema_version": SCHEMA_VERSION,
        "start": start,
        "status": status,
        "steps": progress.step,
        "terminal_state": _display_state(progress.state),
        "terminal_state_bits": progress.state.bit_length(),
        "terminal_state_sha256": _state_digest(progress.state),
        "max_state": _display_state(progress.max_state),
        "max_state_step": progress.max_state_step,
        "max_state_bits": progress.max_state.bit_length(),
        "sum_p": progress.sum_p,
        "sum_h": progress.sum_h,
        "no_drop_prefixes": progress.no_drop_prefixes,
        "bare_expanding_prefixes": progress.bare_expanding_prefixes,
        "rescued_prefixes": progress.rescued_prefixes,
        "first_rescued_step": "" if progress.first_rescued_step is None else progress.first_rescued_step,
        "first_rescued_state": "" if progress.first_rescued_state is None else progress.first_rescued_state,
        "first_rescued_sum_p": "" if progress.first_rescued_sum_p is None else progress.first_rescued_sum_p,
        "first_rescued_sum_h": "" if progress.first_rescued_sum_h is None else progress.first_rescued_sum_h,
        "cycle_entry_step": "" if cycle_entry_step is None else cycle_entry_step,
        "cycle_length": "" if cycle_length is None else cycle_length,
    }


def _advance_progress(
    *,
    start: int,
    step: int,
    state: int,
    previous: TraceProgress,
    p: int,
    h: int,
) -> TraceProgress:
    """Return the exact next-step counters for one trace."""
    sum_p = previous.sum_p + p
    sum_h = previous.sum_h + h
    max_state = max(previous.max_state, state)
    max_state_step = step if state > previous.max_state else previous.max_state_step
    no_drop_prefixes = previous.no_drop_prefixes
    bare_expanding_prefixes = previous.bare_expanding_prefixes
    rescued_prefixes = previous.rescued_prefixes
    first_rescued_step = previous.first_rescued_step
    first_rescued_state = previous.first_rescued_state
    first_rescued_sum_p = previous.first_rescued_sum_p
    first_rescued_sum_h = previous.first_rescued_sum_h

    if state >= start:
        no_drop_prefixes += 1
        if bare_skeleton_expands(sum_p, sum_h):
            bare_expanding_prefixes += 1
        else:
            rescued_prefixes += 1
            if first_rescued_step is None:
                first_rescued_step = step
                first_rescued_state = state
                first_rescued_sum_p = sum_p
                first_rescued_sum_h = sum_h

    return TraceProgress(
        step=step,
        state=state,
        max_state=max_state,
        max_state_step=max_state_step,
        sum_p=sum_p,
        sum_h=sum_h,
        no_drop_prefixes=no_drop_prefixes,
        bare_expanding_prefixes=bare_expanding_prefixes,
        rescued_prefixes=rescued_prefixes,
        first_rescued_step=first_rescued_step,
        first_rescued_state=first_rescued_state,
        first_rescued_sum_p=first_rescued_sum_p,
        first_rescued_sum_h=first_rescued_sum_h,
    )


def trace_start(
    *,
    start: int,
    step_limit: int,
    bit_limit: int,
    on_progress: Callable[[TraceProgress], None],
) -> dict[str, object]:
    """Trace one odd start until its first strict ``Psi_+`` descent or limit."""
    if start <= 0 or start % 2 == 0:
        raise ValueError("start must be positive and odd")
    if step_limit <= 0 or bit_limit <= 0:
        raise ValueError("step_limit and bit_limit must be positive")

    state = start
    seen = {state: 0}
    progress = TraceProgress(
        step=0,
        state=state,
        max_state=state,
        max_state_step=0,
        sum_p=0,
        sum_h=0,
        no_drop_prefixes=0,
        bare_expanding_prefixes=0,
        rescued_prefixes=0,
        first_rescued_step=None,
        first_rescued_state=None,
        first_rescued_sum_p=None,
        first_rescued_sum_h=None,
    )

    for step in range(1, step_limit + 1):
        transition = positive_descent_transition(state)
        state = transition.target
        progress = _advance_progress(
            start=start,
            step=step,
            state=state,
            previous=progress,
            p=transition.p,
            h=transition.h,
        )
        on_progress(progress)

        if state < start:
            return _terminal_record(start=start, status="descent", progress=progress)
        if state in seen:
            entry = seen[state]
            return _terminal_record(
                start=start,
                status="cycle",
                progress=progress,
                cycle_entry_step=entry,
                cycle_length=step - entry,
            )
        seen[state] = step
        if state.bit_length() > bit_limit:
            return _terminal_record(start=start, status="bit_limit", progress=progress)

    return _terminal_record(start=start, status="step_limit", progress=progress)


def _paths(prefix: Path) -> dict[str, Path]:
    return {
        "csv": prefix.with_suffix(".csv"),
        "events": prefix.with_name(prefix.name + "_events.jsonl"),
        "checkpoint": prefix.with_name(prefix.name + "_checkpoint.json"),
        "metadata": prefix.with_name(prefix.name + "_metadata.json"),
        "status": prefix.with_name(prefix.name + "_status.md"),
    }


def _atomic_json(path: Path, value: object) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")
    temporary.replace(path)


def _write_status(
    path: Path,
    *,
    state: RunState,
    min_start: int,
    max_start: int,
    step_limit: int,
    bit_limit: int,
    paths: dict[str, Path],
    command: str,
) -> None:
    status = "complete" if state.complete else "stopped" if state.stopped_by_signal else "running"
    lines = [
        "# Positive Syracuse First-Descent And Skeleton-Rescue Census — Live Status",
        "",
        f"Status: **{status}**",
        "",
        "Structural question: on every odd start in the completed finite domain,",
        "how long does the exact induced map $\\Psi_+$ avoid a strict descent below",
        "its start, and can the state-dependent additive correction keep a no-drop",
        "prefix above its start when the cumulative bare multiplier",
        "$3^P/2^{P+H}$ is at most one? The latter records are called rescued",
        "prefixes. This census does not establish a uniform first-descent theorem.",
        "",
        f"- requested odd-start interval: `{min_start} <= r <= {max_start}`",
        f"- per-start step limit: `{step_limit}`",
        f"- state bit-length limit: `{bit_limit}`",
        f"- starts completed: `{state.starts_completed}`",
        f"- exact transitions completed: `{state.transitions_completed}`",
        f"- first descents: `{state.descents}`",
        f"- cycles before descent: `{state.cycles}`",
        f"- step-limit outcomes: `{state.step_limits}`",
        f"- bit-limit outcomes: `{state.bit_limits}`",
        f"- starts with rescued prefixes: `{state.rescued_starts}`",
        f"- rescued no-drop prefixes: `{state.rescued_prefixes}`",
        f"- longest completed descent: `{state.longest_descent_steps}` steps from `{state.longest_descent_start}`",
        f"- largest state: `{state.largest_state_bits}` bits from start `{state.largest_state_start}`",
        f"- raw rows: [{paths['csv'].name}]({paths['csv'].name})",
        f"- event stream: [{paths['events'].name}]({paths['events'].name})",
        f"- reproducibility command: `{command}`",
        "",
        "## Boundary",
        "",
        "Every transition and skeleton comparison uses exact integer arithmetic.",
        "A completed `descent` row proves only that its named finite start reaches a",
        "smaller $\\Psi_+$ state. A rescued prefix isolates the additive correction;",
        "it is not evidence for an unbounded orbit. Limit outcomes are unresolved,",
        "and a stopped run is a certificate only for its streamed completed rows.",
    ]
    path.write_text("\n".join(lines) + "\n")


def _validate_args(
    *,
    min_start: int,
    max_start: int,
    step_limit: int,
    bit_limit: int,
    checkpoint_steps: int,
    checkpoint_starts: int,
    heartbeat_seconds: float,
) -> None:
    if min_start < 3 or min_start % 2 == 0:
        raise ValueError("min_start must be an odd integer at least three")
    if max_start < min_start:
        raise ValueError("max_start must be at least min_start")
    if min(step_limit, bit_limit, checkpoint_steps, checkpoint_starts) <= 0:
        raise ValueError("integer limits must be positive")
    if heartbeat_seconds <= 0:
        raise ValueError("heartbeat_seconds must be positive")


def run_probe(  # noqa: C901 - durable orchestration is intentionally centralized
    *,
    min_start: int,
    max_start: int,
    step_limit: int,
    bit_limit: int,
    checkpoint_steps: int,
    checkpoint_starts: int,
    heartbeat_seconds: float,
    output_prefix: Path,
) -> RunState:
    """Run and durably stream the exact finite first-descent census."""
    _validate_args(
        min_start=min_start,
        max_start=max_start,
        step_limit=step_limit,
        bit_limit=bit_limit,
        checkpoint_steps=checkpoint_steps,
        checkpoint_starts=checkpoint_starts,
        heartbeat_seconds=heartbeat_seconds,
    )
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    paths = _paths(output_prefix)
    state = RunState(current_start=min_start, current_state=min_start, current_max_state_bits=min_start.bit_length())
    stop_requested = False
    command = "uv run python " + " ".join(sys.argv)
    metadata = {
        "schema_version": SCHEMA_VERSION,
        "min_start": min_start,
        "max_start": max_start,
        "step_limit": step_limit,
        "bit_limit": bit_limit,
        "checkpoint_steps": checkpoint_steps,
        "checkpoint_starts": checkpoint_starts,
        "heartbeat_seconds": heartbeat_seconds,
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
        _write_status(
            paths["status"],
            state=state,
            min_start=min_start,
            max_start=max_start,
            step_limit=step_limit,
            bit_limit=bit_limit,
            paths=paths,
            command=command,
        )

    try:
        with paths["csv"].open("w", newline="") as csv_handle:
            writer = csv.DictWriter(csv_handle, fieldnames=CSV_FIELDS)
            writer.writeheader()
            csv_handle.flush()
            durable_update("start")

            for start in range(min_start, max_start + 1, 2):
                if stop_requested:
                    durable_update("signal_stop")
                    return state
                state.current_start = start
                state.current_step = 0
                state.current_state = start
                state.current_max_state_bits = start.bit_length()
                state.current_sum_p = 0
                state.current_sum_h = 0
                state.current_rescued_prefixes = 0

                def on_progress(progress: TraceProgress) -> None:
                    nonlocal last_heartbeat
                    state.current_step = progress.step
                    state.current_state = progress.state
                    state.current_max_state_bits = progress.max_state.bit_length()
                    state.current_sum_p = progress.sum_p
                    state.current_sum_h = progress.sum_h
                    state.current_rescued_prefixes = progress.rescued_prefixes
                    state.transitions_completed += 1
                    now = time.monotonic()
                    due_count = progress.step % checkpoint_steps == 0
                    due_time = now - last_heartbeat >= heartbeat_seconds
                    if due_count or due_time or stop_requested:
                        csv_handle.flush()
                        durable_update("signal_stop" if stop_requested else "orbit_progress")
                        print(
                            f"[heartbeat] start={start} step={progress.step} state_bits={progress.state.bit_length()} "
                            f"rescued={progress.rescued_prefixes}",
                            flush=True,
                        )
                        last_heartbeat = now
                    if stop_requested:
                        raise ProbeStop

                try:
                    record = trace_start(
                        start=start,
                        step_limit=step_limit,
                        bit_limit=bit_limit,
                        on_progress=on_progress,
                    )
                except ProbeStop:
                    durable_update("signal_stop")
                    return state

                writer.writerow(record)
                csv_handle.flush()
                state.starts_completed += 1
                status = str(record["status"])
                if status == "descent":
                    state.descents += 1
                    steps = int(record["steps"])
                    if steps > state.longest_descent_steps:
                        state.longest_descent_steps = steps
                        state.longest_descent_start = start
                elif status == "cycle":
                    state.cycles += 1
                elif status == "step_limit":
                    state.step_limits += 1
                elif status == "bit_limit":
                    state.bit_limits += 1
                rescued = int(record["rescued_prefixes"])
                state.rescued_prefixes += rescued
                state.rescued_starts += int(rescued > 0)
                max_bits = int(record["max_state_bits"])
                if max_bits > state.largest_state_bits:
                    state.largest_state_bits = max_bits
                    state.largest_state_start = start
                now = time.monotonic()
                due_count = state.starts_completed % checkpoint_starts == 0
                due_time = now - last_heartbeat >= heartbeat_seconds
                if due_count or due_time:
                    durable_update("starts_checkpoint")
                    print(
                        f"[progress] starts={state.starts_completed} current={start} status={status} "
                        f"steps={record['steps']} rescued_starts={state.rescued_starts}",
                        flush=True,
                    )
                    last_heartbeat = now

        state.complete = True
        durable_update("complete")
        return state
    finally:
        for signum, handler in previous_handlers.items():
            signal.signal(signum, handler)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-start", type=int, default=3)
    parser.add_argument("--max-start", type=int, required=True)
    parser.add_argument("--step-limit", type=int, default=20_000)
    parser.add_argument("--bit-limit", type=int, default=200_000)
    parser.add_argument("--checkpoint-steps", type=int, default=250)
    parser.add_argument("--checkpoint-starts", type=int, default=1_000)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--output-prefix", type=Path, required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    run_probe(
        min_start=args.min_start,
        max_start=args.max_start,
        step_limit=args.step_limit,
        bit_limit=args.bit_limit,
        checkpoint_steps=args.checkpoint_steps,
        checkpoint_starts=args.checkpoint_starts,
        heartbeat_seconds=args.heartbeat_seconds,
        output_prefix=args.output_prefix,
    )


if __name__ == "__main__":
    main()
