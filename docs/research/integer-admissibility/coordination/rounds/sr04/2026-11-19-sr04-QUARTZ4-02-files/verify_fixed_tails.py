#!/usr/bin/env python3
"""Verify the two supplied Q4B-FIXED2 partial tails, without searching.

AUTHORING ONLY at delivery: this script has not been executed or compiled.
The parent researcher owns the central preregistration and execution.

Input schema:
  {"status": "PASS", "n": 485, "u": 306, "M": 2256663,
   "seeds": [record, record]}
  record = {"seed": int, "states": [int, ...], "parities": str,
            "steps": int, "peak": int, "peak_step": int,
            "odd_steps": int, "termination": int,
            "peak_below_theta_M": bool, "peak_below_2250000": bool}

Only seeds 1411 and 71527 are permitted. The script checks the supplied
states and edges; it never generates or extends a forward trajectory.
Each supplied tail must terminate for the first time at a positive state
at most 2, within 240 steps. The two strict peak bounds are checked with
exact integer arithmetic, independently of the producer's recorded flags.

These are fixed partial-tail NONATTAINED-CONSTANT CONTROLS. They are not
full-row 485/306 targets, and verification does not exclude all aligned
paths or independently prove the global entrance-floor premise needed for
an attachment argument. Mathematical review remains a separate task.

CLI: --input PATH --output PATH
Durable checkpoints: output.with_suffix('.partial.json') after each seed,
plus an initial empty checkpoint and compact '.progress.jsonl' records.
Limits: 60 seconds, 512 MiB, 1 MiB input, 2 supplied tails of at most 240
edges each, and 10 MiB aggregate checker artifacts. No producer imports,
trajectory search, parameter expansion, or network access is used.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import signal
import sys
import tempfile
import time
from pathlib import Path
from typing import Any


CHECKER = "quartz4-fixed2-independent-evidence-checker-v1"
SEEDS = frozenset({1411, 71527})
N = 485
U = 306
M = 2256663
PEAK_CEILING = 2250000
MAX_STEPS = 240
MAX_SECONDS = 60.0
MAX_MEMORY_BYTES = 512 * 1024 * 1024
MAX_INPUT_BYTES = 1024 * 1024
MAX_OUTPUT_BYTES = 10 * 1024 * 1024
SCOPE = "fixed partial-tail nonattained-constant controls; not full-row targets"
BOUNDARY = (
    "Independent verification of supplied native tails and strict peak bounds; "
    "not an exclusion of all aligned paths, not a verification of the global "
    "entrance-floor premise, and not sole mathematical acceptance."
)


class CheckFailure(Exception):
    """The supplied evidence or a claimed summary field is invalid."""


class BudgetExceeded(CheckFailure):
    """A fixed resource or evidence-domain budget was exceeded."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise CheckFailure(message)


def check_time(start: float) -> None:
    if time.monotonic() - start >= MAX_SECONDS:
        raise BudgetExceeded("60-second analysis budget exceeded")


def alarm_handler(_signum: int, _frame: Any) -> None:
    raise BudgetExceeded("60-second wall-time alarm reached")


def progress(start: float, message: str) -> None:
    print(f"[fixed-tail checker {time.monotonic() - start:.3f}s] {message}", flush=True)


def install_resource_limits() -> dict[str, Any]:
    applied: dict[str, Any] = {
        "memory_bytes": MAX_MEMORY_BYTES,
        "output_bytes": MAX_OUTPUT_BYTES,
        "logical_guards": "1 MiB input, exactly two fixed tails, at most 240 supplied edges per tail",
    }
    try:
        import resource
    except ImportError:
        applied["resource_module"] = "unavailable; bounded logical guards apply"
        return applied
    for name, cap in (("RLIMIT_AS", MAX_MEMORY_BYTES), ("RLIMIT_FSIZE", MAX_OUTPUT_BYTES)):
        if not hasattr(resource, name):
            applied[name] = {"applied": False, "reason": "unavailable"}
            continue
        try:
            kind = getattr(resource, name)
            old_soft, old_hard = resource.getrlimit(kind)
            hard = cap if old_hard == resource.RLIM_INFINITY else min(old_hard, cap)
            soft = cap if old_soft == resource.RLIM_INFINITY else min(old_soft, cap)
            soft = min(soft, hard)
            resource.setrlimit(kind, (soft, hard))
            applied[name] = {"applied": True, "soft": soft, "hard": hard}
        except (OSError, ValueError) as error:
            applied[name] = {"applied": False, "reason": str(error)}
    return applied


class Artifacts:
    """Atomic, fsynced receipts and partial checkpoints with bounded output."""

    def __init__(self, output: Path, start: float) -> None:
        self.output = output
        self.partial = output.with_suffix(".partial.json")
        self.log = output.with_suffix(".progress.jsonl")
        self.paths = (self.output, self.partial, self.log)
        self.start = start

    def validate_paths(self, source: Path) -> None:
        targets = [path.resolve() for path in self.paths]
        require(len(set(targets)) == len(targets), "artifact paths must be distinct")
        require(source.resolve() not in targets, "checker artifacts must not overwrite input evidence")

    def check_growth(self, additional: int) -> None:
        current = sum(path.stat().st_size for path in self.paths if path.exists())
        # Include the temporary coexistence of old and new atomic files.
        if current + additional > MAX_OUTPUT_BYTES:
            raise BudgetExceeded("10 MiB aggregate checker-artifact budget exceeded")

    def atomic_bytes(self, destination: Path, data: bytes) -> None:
        self.check_growth(len(data))
        destination.parent.mkdir(parents=True, exist_ok=True)
        temporary: Path | None = None
        try:
            with tempfile.NamedTemporaryFile(
                mode="wb", dir=destination.parent, prefix=destination.name + ".",
                suffix=".tmp", delete=False,
            ) as stream:
                temporary = Path(stream.name)
                stream.write(data)
                stream.flush()
                os.fsync(stream.fileno())
            os.replace(temporary, destination)
            temporary = None
            if hasattr(os, "O_DIRECTORY"):
                descriptor = os.open(destination.parent, os.O_RDONLY | os.O_DIRECTORY)
                try:
                    os.fsync(descriptor)
                finally:
                    os.close(descriptor)
        finally:
            if temporary is not None:
                temporary.unlink(missing_ok=True)

    def write_json(self, destination: Path, value: dict[str, Any]) -> None:
        encoded = (json.dumps(value, indent=2, sort_keys=True) + "\n").encode("utf-8")
        self.atomic_bytes(destination, encoded)

    def initialize(self) -> None:
        self.atomic_bytes(self.log, b"")

    def checkpoint(self, completed: list[dict[str, Any]], digest: str | None) -> None:
        check_time(self.start)
        state = {
            "checker": CHECKER,
            "status": "PARTIAL",
            "scope": SCOPE,
            "verification_boundary": BOUNDARY,
            "input_sha256": digest,
            "n": N, "u": U, "M": M,
            "expected_seeds": sorted(SEEDS),
            "verified_seed_count": len(completed),
            "verified_seeds": completed,
            "elapsed_seconds": round(time.monotonic() - self.start, 6),
        }
        self.write_json(self.partial, state)
        event = {
            "status": "PARTIAL", "verified_seed_count": len(completed),
            "verified_seeds": [record["seed"] for record in completed],
            "elapsed_seconds": state["elapsed_seconds"],
            "input_sha256": digest,
        }
        line = (json.dumps(event, separators=(",", ":"), sort_keys=True) + "\n").encode("utf-8")
        self.check_growth(len(line))
        with self.log.open("ab") as stream:
            stream.write(line)
            stream.flush()
            os.fsync(stream.fileno())


def load_evidence(path: Path, start: float) -> tuple[dict[str, Any], str]:
    check_time(start)
    require(path.stat().st_size <= MAX_INPUT_BYTES, "input exceeds the fixed 1 MiB evidence budget")
    with path.open("rb") as stream:
        encoded = stream.read(MAX_INPUT_BYTES + 1)
    require(len(encoded) <= MAX_INPUT_BYTES, "input grew beyond the fixed evidence budget")
    check_time(start)
    evidence = json.loads(encoded.decode("utf-8"))
    require(isinstance(evidence, dict), "input must be a JSON object")
    require(evidence.get("status") == "PASS", "producer input does not claim PASS")
    for field, expected in (("n", N), ("u", U), ("M", M)):
        require(type(evidence.get(field)) is int and evidence[field] == expected,
                f"fixed top-level {field} differs from {expected}")
    records = evidence.get("seeds")
    require(isinstance(records, list) and len(records) == len(SEEDS),
            "input must contain exactly the two prescribed seed records")
    given_seeds: list[int] = []
    for index, record in enumerate(records):
        require(isinstance(record, dict), f"seed record {index} must be an object")
        require(type(record.get("seed")) is int, f"seed record {index} lacks an integer seed")
        given_seeds.append(record["seed"])
    require(len(set(given_seeds)) == len(SEEDS) and set(given_seeds) == SEEDS,
            "seed set must be exactly {1411, 71527}, without duplicates")
    return evidence, hashlib.sha256(encoded).hexdigest()


def check_record(record: dict[str, Any], start: float) -> dict[str, Any]:
    """Check only provided vertices and edges; never append a trajectory state."""
    check_time(start)
    seed = record["seed"]
    context = f"seed {seed}"
    states = record.get("states")
    require(isinstance(states, list), f"{context}: states must be a list")
    require(2 <= len(states) <= MAX_STEPS + 1,
            f"{context}: supplied tail must have between 1 and 240 edges")
    for index, state in enumerate(states):
        check_time(start)
        require(type(state) is int and state > 0,
                f"{context}: state {index} must be a positive integer")
    require(states[0] == seed, f"{context}: first supplied state differs from seed")
    require(states[-1] <= 2, f"{context}: supplied tail has not terminated at a state at most 2")

    supplied_parities = record.get("parities")
    steps = len(states) - 1
    require(isinstance(supplied_parities, str) and len(supplied_parities) == steps
            and set(supplied_parities) <= {"0", "1"},
            f"{context}: supplied parity word has invalid length or alphabet")
    parities: list[str] = []
    odd_steps = 0
    for index, (source, target) in enumerate(zip(states[:-1], states[1:])):
        check_time(start)
        require(source > 2, f"{context}: an earlier state at step {index} was already terminal")
        odd = source % 2
        bit = "1" if odd else "0"
        require(supplied_parities[index] == bit,
                f"{context}: parity bit at step {index} disagrees with its supplied source")
        # This one-edge comparison verifies a supplied edge. The expected
        # target is never appended, searched from, or used to extend the list.
        expected_target = (3 * source + 1) // 2 if odd else source // 2
        require(target == expected_target, f"{context}: supplied edge {index} is not a shortcut edge")
        parities.append(bit)
        odd_steps += odd

    peak = max(states)
    peak_step = states.index(peak)
    termination = states[-1]
    exact_fields = {
        "steps": steps, "peak": peak, "peak_step": peak_step,
        "odd_steps": odd_steps, "termination": termination,
    }
    for field, computed in exact_fields.items():
        require(type(record.get(field)) is int and record[field] == computed,
                f"{context}: recorded {field} differs from the supplied-tail reconstruction")

    peak_scaled = peak * (1 << N)
    threshold_scaled = M * (3 ** U)
    below_theta_M = peak_scaled < threshold_scaled
    below_2250000 = peak < PEAK_CEILING
    for field, actual in (("peak_below_theta_M", below_theta_M),
                          ("peak_below_2250000", below_2250000)):
        require(type(record.get(field)) is bool and record[field] == actual,
                f"{context}: recorded Boolean {field} disagrees with exact arithmetic")
        require(actual, f"{context}: required strict inequality {field} is false")

    return {
        "seed": seed,
        "states": states,
        "parities": "".join(parities),
        **exact_fields,
        "peak_below_theta_M": below_theta_M,
        "peak_below_2250000": below_2250000,
        "peak_times_2_pow_485": str(peak_scaled),
        "M_times_3_pow_306": str(threshold_scaled),
        "native_supplied_edges_verified": steps,
        "all_preterminal_states_above_2": True,
        "terminal_is_first_state_at_most_2": True,
        "full_row_target_claim": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    start = time.monotonic()
    artifacts = Artifacts(args.output, start)
    completed: list[dict[str, Any]] = []
    report: dict[str, Any] = {
        "checker": CHECKER, "status": "FAIL", "scope": SCOPE,
        "verification_boundary": BOUNDARY,
        "input_path": str(args.input),
        "partial_checkpoint_path": str(artifacts.partial),
        "progress_log_path": str(artifacts.log),
        "n": N, "u": U, "M": M,
        "expected_seeds": sorted(SEEDS),
        "verified_seeds": completed,
        "limits": {"seconds": MAX_SECONDS, "memory_bytes": MAX_MEMORY_BYTES,
                   "output_bytes": MAX_OUTPUT_BYTES, "input_bytes": MAX_INPUT_BYTES,
                   "seeds": len(SEEDS), "steps_per_seed": MAX_STEPS},
        "trajectory_search_performed": False,
    }
    timer_installed = False
    old_handler: Any = None
    exit_code = 1
    try:
        if hasattr(signal, "SIGALRM") and hasattr(signal, "setitimer"):
            old_handler = signal.signal(signal.SIGALRM, alarm_handler)
            signal.setitimer(signal.ITIMER_REAL, MAX_SECONDS)
            timer_installed = True
        report["resource_limits"] = install_resource_limits()
        artifacts.validate_paths(args.input)
        artifacts.initialize()
        artifacts.checkpoint(completed, None)
        progress(start, "starting verification of exactly two supplied fixed tails")
        evidence, digest = load_evidence(args.input, start)
        report["input_sha256"] = digest
        for record in evidence["seeds"]:
            verified = check_record(record, start)
            completed.append(verified)
            artifacts.checkpoint(completed, digest)
            progress(start, f"verified seed {verified['seed']}: {verified['steps']} supplied edges; "
                     f"{len(completed)}/{len(SEEDS)} tails complete")
        check_time(start)
        require({record["seed"] for record in completed} == SEEDS, "verified seed coverage differs")
        report["verified_seed_count"] = len(completed)
        report["supplied_edge_count"] = sum(record["steps"] for record in completed)
        report["status"] = "PASS"
        exit_code = 0
    except (BudgetExceeded, MemoryError) as error:
        report["error"] = {"type": type(error).__name__, "message": str(error)}
        exit_code = 124
    except (CheckFailure, OSError, UnicodeError, ValueError, RecursionError) as error:
        report["error"] = {"type": type(error).__name__, "message": str(error)}
        exit_code = 2
    finally:
        if timer_installed:
            signal.setitimer(signal.ITIMER_REAL, 0)
            signal.signal(signal.SIGALRM, old_handler)
        report["analysis_elapsed_seconds"] = round(time.monotonic() - start, 6)
        report["verified_seed_count"] = len(completed)

    try:
        artifacts.validate_paths(args.input)
        artifacts.write_json(args.output, report)
    except (CheckFailure, OSError, MemoryError) as error:
        print(f"cannot write fixed-tail verification receipt: {error}", file=sys.stderr, flush=True)
        return 2
    progress(start, f"{report['status']}: fixed-tail verification receipt written to {args.output}")
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
