#!/usr/bin/env python3
"""Probe exact first returns from the signed tight rays of the descent map."""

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

SCHEMA_VERSION = "signed-tight-ray-v1"
CSV_FIELDS = (
    "schema_version",
    "sign",
    "start_exponent",
    "start_state",
    "status",
    "steps",
    "terminal_exponent",
    "terminal_state",
    "cycle_entry_step",
    "cycle_length",
    "max_bit_length",
    "sum_p",
    "sum_h",
    "final_state_bits",
    "final_state_sha256",
)


@dataclass(frozen=True)
class Transition:
    """One exact descent-return transition."""

    source: int
    sign: int
    p: int
    quotient: int
    h: int
    target: int


@dataclass
class RunState:
    """Durable counters and current-start state."""

    starts_completed: int = 0
    transitions_completed: int = 0
    current_sign: int = 1
    current_exponent: int = 1
    current_step: int = 0
    current_state: int = 1
    current_max_bits: int = 1
    stopped_by_signal: str | None = None
    complete: bool = False


class ProbeStop(Exception):
    """Internal cooperative-stop signal after a durable checkpoint."""


def valuation_two(value: int) -> int:
    """Return the exact two-adic valuation of a positive integer."""
    if value <= 0:
        raise ValueError("valuation requires a positive integer")
    return (value & -value).bit_length() - 1


def odd_part(value: int) -> int:
    """Return the odd part of a positive integer."""
    return value >> valuation_two(value)


def tight_ray_state(sign: int, exponent: int) -> int:
    """Return the signed tight-ray state ``2**exponent - sign``."""
    if sign not in (-1, 1):
        raise ValueError("sign must be -1 or 1")
    if exponent <= 0:
        raise ValueError("exponent must be positive")
    return (1 << exponent) - sign


def tight_exponent(state: int, sign: int) -> int | None:
    """Return ``p`` when ``state = 2**p - sign``, otherwise ``None``."""
    shifted = state + sign
    if shifted <= 0 or shifted & (shifted - 1):
        return None
    return shifted.bit_length() - 1


def descent_transition(state: int, sign: int) -> Transition:
    """Apply one exact signed descent-return step."""
    shifted = state + sign
    if shifted <= 0:
        raise ValueError("the negative boundary state has no descent return")
    p = valuation_two(shifted)
    quotient = shifted >> p
    numerator = pow(3, p) * quotient - sign
    h = valuation_two(numerator)
    target = numerator >> h
    return Transition(state, sign, p, quotient, h, target)


def _state_digest(state: int) -> str:
    payload = str(state).encode("ascii")
    return hashlib.sha256(payload).hexdigest()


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
    run_state: RunState,
    counts: dict[str, int],
    max_exponent: int,
    step_limit: int,
    bit_limit: int,
    csv_path: Path,
    events_path: Path,
    command: str,
) -> None:
    if run_state.stopped_by_signal:
        status = "stopped"
    elif run_state.complete:
        status = "complete"
    else:
        status = "running"
    lines = [
        "# Signed Tight-Ray Return Probe",
        "",
        f"Status: **{status}**",
        "",
        "Structural question: among exact starts on the rays",
        "$r=2^p-1$ and $r=2^p+1$, which bounded trajectories return to a tight ray,",
        "hit the negative boundary, enter a repeated non-tight state, or remain unresolved",
        "at the declared step/bit boundary? This finite probe does not establish the",
        "uniform tight-ray theorem.",
        "",
        f"- exponent domain: `1 <= p <= {max_exponent}` for both signs",
        f"- per-start step limit: `{step_limit}`",
        f"- state bit-length limit: `{bit_limit}`",
        f"- starts completed: `{run_state.starts_completed}`",
        f"- transitions completed: `{run_state.transitions_completed}`",
        f"- raw rows: [{csv_path.name}]({csv_path.name})",
        f"- event stream: [{events_path.name}]({events_path.name})",
        f"- reproducibility command: `{command}`",
        "",
        "## Outcome Counts",
        "",
        "| status | starts |",
        "|---|---:|",
    ]
    lines.extend(f"| {key} | {counts[key]} |" for key in sorted(counts))
    lines.extend(
        [
            "",
            "## Boundary",
            "",
            "Every row is exact integer arithmetic. A `ray_return` may be a transient",
            "funnel into another tight exponent and is not by itself a periodic orbit.",
            "Only `ray_cycle` records a return to its own starting state. `step_limit` and",
            "`bit_limit` are unresolved finite outcomes, not exclusions.",
        ]
    )
    path.write_text("\n".join(lines) + "\n")


def _terminal_record(
    *,
    sign: int,
    exponent: int,
    start: int,
    status: str,
    steps: int,
    terminal_exponent: int | None,
    state: int,
    cycle_entry_step: int | None,
    cycle_length: int | None,
    max_bits: int,
    sum_p: int,
    sum_h: int,
) -> dict[str, object]:
    display_state = str(state) if state.bit_length() <= 4096 else ""
    return {
        "schema_version": SCHEMA_VERSION,
        "sign": sign,
        "start_exponent": exponent,
        "start_state": start,
        "status": status,
        "steps": steps,
        "terminal_exponent": "" if terminal_exponent is None else terminal_exponent,
        "terminal_state": display_state,
        "cycle_entry_step": "" if cycle_entry_step is None else cycle_entry_step,
        "cycle_length": "" if cycle_length is None else cycle_length,
        "max_bit_length": max_bits,
        "sum_p": sum_p,
        "sum_h": sum_h,
        "final_state_bits": state.bit_length(),
        "final_state_sha256": _state_digest(state),
    }


def trace_tight_start(
    *,
    sign: int,
    exponent: int,
    step_limit: int,
    bit_limit: int,
    progress_steps: int,
    on_progress: Callable[[int, int, int, int, int], None],
) -> dict[str, object]:
    """Trace one tight start until an exact finite terminal condition."""
    start = tight_ray_state(sign, exponent)
    state = start
    seen = {state: 0}
    max_bits = state.bit_length()
    sum_p = 0
    sum_h = 0
    for step in range(1, step_limit + 1):
        if sign == -1 and state == 1:
            return _terminal_record(
                sign=sign,
                exponent=exponent,
                start=start,
                status="negative_boundary",
                steps=step - 1,
                terminal_exponent=None,
                state=state,
                cycle_entry_step=None,
                cycle_length=None,
                max_bits=max_bits,
                sum_p=sum_p,
                sum_h=sum_h,
            )
        transition = descent_transition(state, sign)
        sum_p += transition.p
        sum_h += transition.h
        state = transition.target
        max_bits = max(max_bits, state.bit_length())
        terminal_exponent = tight_exponent(state, sign)
        if terminal_exponent is not None:
            status = "ray_cycle" if state == start else "ray_return"
            return _terminal_record(
                sign=sign,
                exponent=exponent,
                start=start,
                status=status,
                steps=step,
                terminal_exponent=terminal_exponent,
                state=state,
                cycle_entry_step=0 if status == "ray_cycle" else None,
                cycle_length=step if status == "ray_cycle" else None,
                max_bits=max_bits,
                sum_p=sum_p,
                sum_h=sum_h,
            )
        if state in seen:
            entry = seen[state]
            return _terminal_record(
                sign=sign,
                exponent=exponent,
                start=start,
                status="non_tight_cycle",
                steps=step,
                terminal_exponent=None,
                state=state,
                cycle_entry_step=entry,
                cycle_length=step - entry,
                max_bits=max_bits,
                sum_p=sum_p,
                sum_h=sum_h,
            )
        seen[state] = step
        if state.bit_length() > bit_limit:
            return _terminal_record(
                sign=sign,
                exponent=exponent,
                start=start,
                status="bit_limit",
                steps=step,
                terminal_exponent=None,
                state=state,
                cycle_entry_step=None,
                cycle_length=None,
                max_bits=max_bits,
                sum_p=sum_p,
                sum_h=sum_h,
            )
        if step % progress_steps == 0:
            on_progress(step, state, max_bits, sum_p, sum_h)
    return _terminal_record(
        sign=sign,
        exponent=exponent,
        start=start,
        status="step_limit",
        steps=step_limit,
        terminal_exponent=None,
        state=state,
        cycle_entry_step=None,
        cycle_length=None,
        max_bits=max_bits,
        sum_p=sum_p,
        sum_h=sum_h,
    )


def _validate_probe_args(
    max_exponent: int,
    step_limit: int,
    bit_limit: int,
    progress_steps: int,
    heartbeat_seconds: float,
) -> None:
    if min(max_exponent, step_limit, bit_limit, progress_steps) <= 0:
        raise ValueError("integer bounds must be positive")
    if heartbeat_seconds <= 0:
        raise ValueError("heartbeat_seconds must be positive")


def run_probe(  # noqa: C901 - streaming orchestration keeps durability paths together
    *,
    max_exponent: int,
    step_limit: int,
    bit_limit: int,
    progress_steps: int,
    heartbeat_seconds: float,
    output_prefix: Path,
) -> RunState:
    """Run and stream the two signed tight-ray panels."""
    _validate_probe_args(max_exponent, step_limit, bit_limit, progress_steps, heartbeat_seconds)
    paths = _paths(output_prefix)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    run_state = RunState()
    counts: dict[str, int] = {}
    stop_requested = False
    command = " ".join(sys.argv)
    metadata = {
        "schema_version": SCHEMA_VERSION,
        "max_exponent": max_exponent,
        "step_limit": step_limit,
        "bit_limit": bit_limit,
        "progress_steps": progress_steps,
        "heartbeat_seconds": heartbeat_seconds,
        "output_prefix": str(output_prefix),
        "command": command,
        "started_unix": time.time(),
    }
    _atomic_json(paths["metadata"], metadata)
    last_heartbeat = time.monotonic()

    def request_stop(signum: int, _frame: object) -> None:
        nonlocal stop_requested
        stop_requested = True
        run_state.stopped_by_signal = signal.Signals(signum).name

    previous_handlers = {number: signal.signal(number, request_stop) for number in (signal.SIGINT, signal.SIGTERM)}

    def durable_update(event: str) -> None:
        checkpoint = {**asdict(run_state), "counts": counts, "updated_unix": time.time()}
        _atomic_json(paths["checkpoint"], checkpoint)
        with paths["events"].open("a") as handle:
            handle.write(json.dumps({"event": event, **checkpoint}, sort_keys=True) + "\n")
            handle.flush()
        _write_summary(
            paths["summary"],
            run_state=run_state,
            counts=counts,
            max_exponent=max_exponent,
            step_limit=step_limit,
            bit_limit=bit_limit,
            csv_path=paths["csv"],
            events_path=paths["events"],
            command=command,
        )

    try:
        with paths["csv"].open("w", newline="") as csv_handle:
            writer = csv.DictWriter(csv_handle, fieldnames=CSV_FIELDS)
            writer.writeheader()
            csv_handle.flush()
            for sign in (1, -1):
                for exponent in range(1, max_exponent + 1):
                    if stop_requested:
                        durable_update("signal_stop")
                        return run_state
                    run_state.current_sign = sign
                    run_state.current_exponent = exponent
                    run_state.current_step = 0
                    run_state.current_state = tight_ray_state(sign, exponent)
                    run_state.current_max_bits = run_state.current_state.bit_length()

                    def on_progress(step: int, state: int, max_bits: int, sum_p: int, sum_h: int) -> None:
                        nonlocal last_heartbeat
                        run_state.current_step = step
                        run_state.current_state = state
                        run_state.current_max_bits = max_bits
                        run_state.transitions_completed += progress_steps
                        durable_update("orbit_progress")
                        now = time.monotonic()
                        if now - last_heartbeat >= heartbeat_seconds:
                            print(
                                f"[heartbeat] sign={sign:+d} p={exponent} step={step} bits={state.bit_length()}",
                                flush=True,
                            )
                            last_heartbeat = now
                        if stop_requested:
                            raise ProbeStop

                    try:
                        record = trace_tight_start(
                            sign=sign,
                            exponent=exponent,
                            step_limit=step_limit,
                            bit_limit=bit_limit,
                            progress_steps=progress_steps,
                            on_progress=on_progress,
                        )
                    except ProbeStop:
                        durable_update("signal_stop")
                        return run_state
                    writer.writerow(record)
                    csv_handle.flush()
                    run_state.starts_completed += 1
                    run_state.current_step = int(record["steps"])
                    run_state.transitions_completed += int(record["steps"]) % progress_steps
                    status = str(record["status"])
                    counts[status] = counts.get(status, 0) + 1
                    durable_update("start_complete")
                    print(
                        f"[result] sign={sign:+d} p={exponent} status={status} "
                        f"steps={record['steps']} terminal_p={record['terminal_exponent']}",
                        flush=True,
                    )
        run_state.complete = True
        durable_update("complete")
        return run_state
    finally:
        for number, handler in previous_handlers.items():
            signal.signal(number, handler)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-exponent", type=int, required=True)
    parser.add_argument("--step-limit", type=int, default=20_000)
    parser.add_argument("--bit-limit", type=int, default=200_000)
    parser.add_argument("--progress-steps", type=int, default=250)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--output-prefix", type=Path, required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    run_probe(
        max_exponent=args.max_exponent,
        step_limit=args.step_limit,
        bit_limit=args.bit_limit,
        progress_steps=args.progress_steps,
        heartbeat_seconds=args.heartbeat_seconds,
        output_prefix=args.output_prefix,
    )


if __name__ == "__main__":
    main()
