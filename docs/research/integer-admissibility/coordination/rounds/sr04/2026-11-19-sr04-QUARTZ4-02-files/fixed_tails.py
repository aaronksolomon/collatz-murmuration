#!/usr/bin/env python3
"""Q4B-FIXED2: exactly two saved-certificate candidates, no search expansion.

AUTHORING ONLY until the central run record authorizes execution.
Usage: python quartz4_fixed_tails.py --output /absolute/path/fixed2.json
Checkpoints: fixed2.partial.json, atomically replaced and fsynced after each
seed; the requested final JSON is also written on a controlled non-PASS stop.
PASS requires both first terminations by 240 and both strict peak tests.
These candidates are not asserted to be native full-row witnesses.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import resource
import signal
import sys
import time


N, U, M = 485, 306, 2256663
FIXED_SEEDS = (1411, 71527)
MAX_STEPS = 240
MAX_TRANSITIONS = 480
WALL_SECONDS = 60
MEMORY_BYTES = 512 * 1024 * 1024
AUXILIARY_THRESHOLD = 2250000
THETA_NUMERATOR = 3**U
THETA_DENOMINATOR = 2**N


class BudgetExceeded(RuntimeError):
    """Stop without extending the registered domain or limits."""


def alarm_stop(_signum, _frame):
    raise BudgetExceeded("60-second wall-time limit reached")


def atomic_json(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    with temporary.open("w", encoding="utf-8") as stream:
        json.dump(payload, stream, indent=2, sort_keys=True)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(temporary, path)
    directory_fd = os.open(path.parent, os.O_RDONLY)
    try:
        os.fsync(directory_fd)
    finally:
        os.close(directory_fd)


def refresh(document: dict, started: float) -> None:
    """Derive metadata from append-only states, including on interrupted runs."""
    for record in document["seeds"]:
        states = record["states"]
        parities = "".join(str(value & 1) for value in states[:-1])
        peak = max(states)
        steps = len(states) - 1
        terminated = states[-1] <= 2
        record.update(
            parities=parities,
            steps=steps,
            peak=peak,
            peak_step=states.index(peak),
            odd_steps=parities.count("1"),
            even_steps=parities.count("0"),
            termination=states[-1],
            terminated=terminated,
            termination_time=steps if terminated else None,
            stop_reason="first_at_most_two" if terminated else "incomplete",
            alive_last=steps - int(terminated),
            peak_below_theta_M=(peak * THETA_DENOMINATOR < M * THETA_NUMERATOR),
            peak_below_2250000=(peak < AUXILIARY_THRESHOLD),
            peak_le_2250000=(peak <= AUXILIARY_THRESHOLD),
        )
        if not terminated and steps == MAX_STEPS:
            record["stop_reason"] = "240_step_horizon"
    document["total_transitions"] = sum(r["steps"] for r in document["seeds"])
    document["complete"] = (
        [r["seed"] for r in document["seeds"]] == list(FIXED_SEEDS)
        and all(r["terminated"] for r in document["seeds"])
    )
    document["candidate_exclusion_supported"] = document["complete"] and all(
        r["peak_below_theta_M"] for r in document["seeds"]
    )
    document["elapsed_seconds"] = time.monotonic() - started


def replay_into(document: dict, seed: int, deadline: float) -> None:
    record = {"seed": seed, "states": [seed]}
    document["seeds"].append(record)
    states = record["states"]
    for _ in range(MAX_STEPS):
        if time.monotonic() >= deadline:
            raise BudgetExceeded("60-second wall-time limit reached")
        value = states[-1]
        if value <= 2:
            return
        states.append((3 * value + 1) // 2 if value & 1 else value // 2)
        if states[-1] <= 2:
            return
    # No extension: the caller saves this incomplete record and stops.


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    output = args.output.expanduser().resolve()
    partial = output.with_name(output.stem + ".partial.json")
    if output == partial or output.exists() or partial.exists():
        parser.error("Use fresh, distinct final/checkpoint paths; existing files are preserved")

    started = time.monotonic()
    document = {
        "schema": "Q4B-FIXED2/v1",
        "status": "PARTIAL",
        "n": N,
        "u": U,
        "M": M,
        "fixed_seed_domain": list(FIXED_SEEDS),
        "seeds": [],
        "max_steps_per_seed": MAX_STEPS,
        "max_total_transitions": MAX_TRANSITIONS,
        "wall_limit_seconds": WALL_SECONDS,
        "address_space_limit_bytes": MEMORY_BYTES,
        "theta_numerator": THETA_NUMERATOR,
        "theta_denominator": THETA_DENOMINATOR,
        "auxiliary_threshold": AUXILIARY_THRESHOLD,
        "theta_M_above_2250000": (
            M * THETA_NUMERATOR > AUXILIARY_THRESHOLD * THETA_DENOMINATOR
        ),
        "started_utc": datetime.now(timezone.utc).isoformat(),
        "scope": (
            "Two fixed saved-certificate candidates only; complete tails to first <=2. "
            "No full-row witness, new global alignment record, or expanded census."
        ),
    }
    exit_code = 2
    try:
        resource.setrlimit(resource.RLIMIT_AS, (MEMORY_BYTES, MEMORY_BYTES))
        resource.setrlimit(resource.RLIMIT_CPU, (WALL_SECONDS, WALL_SECONDS))
        signal.signal(signal.SIGALRM, alarm_stop)
        signal.setitimer(signal.ITIMER_REAL, WALL_SECONDS)
        refresh(document, started)
        atomic_json(partial, document)
        if not document["theta_M_above_2250000"]:
            raise ValueError("Fixed exact threshold comparison failed")
        for seed in FIXED_SEEDS:
            replay_into(document, seed, started + WALL_SECONDS)
            refresh(document, started)
            if document["total_transitions"] > MAX_TRANSITIONS:
                raise BudgetExceeded("480-transition limit exceeded")
            record = document["seeds"][-1]
            document["status"] = "PARTIAL" if record["terminated"] else "INCOMPLETE"
            atomic_json(partial, document)
            print(json.dumps({
                "event": "seed_checkpoint",
                "seed": seed,
                "steps": record["steps"],
                "termination": record["termination"],
                "terminated": record["terminated"],
                "peak": record["peak"],
                "peak_step": record["peak_step"],
                "peak_below_theta_M": record["peak_below_theta_M"],
                "peak_below_2250000": record["peak_below_2250000"],
            }), flush=True)
            if not record["terminated"]:
                document["error"] = f"Seed {seed} did not terminate by 240; no extension"
                break
        if document["complete"]:
            passed = all(
                r["peak_below_theta_M"] and r["peak_below_2250000"]
                for r in document["seeds"]
            )
            document["status"] = "PASS" if passed else "BOUND_NOT_MET"
            exit_code = 0 if passed else 1
    except (Exception, KeyboardInterrupt) as error:
        document["status"] = "ERROR"
        document["error"] = f"{type(error).__name__}: {error}"
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        refresh(document, started)
        try:
            atomic_json(partial, document)
            atomic_json(output, document)
        except Exception as save_error:
            print(f"Unable to finish JSON save: {type(save_error).__name__}: {save_error}", file=sys.stderr)
            return 2
    print(json.dumps({
        "event": "finished",
        "status": document["status"],
        "total_transitions": document["total_transitions"],
        "output": str(output),
        "partial": str(partial),
    }), flush=True)
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
