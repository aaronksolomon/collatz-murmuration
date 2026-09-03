#!/usr/bin/env python3
"""Census canonical-anchor-preserving affine isolated-zero controls."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import os
import shlex
import signal
import sys
import time
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import TextIO

SCHEMA_VERSION = "ia14.2-ap2b-v1"
PINNED_INPUT_SHA256 = "221a05bf6314590b58d1a2c71f8122c06fc9b67ac6bee86f5a633509075e8744"
PINNED_DENOMINATOR = 5_077_565
PINNED_PROFILES = 312_455
PINNED_IMAGE_SIZE = 307_338
PINNED_COLLISION_EXCESS = 5_117
PINNED_REPEATED_FIBERS = 5_092
PINNED_SINGLETON_FIBERS = 302_246

PROFILE_FIELDS = (
    "schema_version",
    "profile_index",
    "endpoint_residue",
    "bridge_json",
    "zero_hit",
)
FIBER_FIELDS = (
    "schema_version",
    "fiber_index",
    "endpoint_residue",
    "multiplicity",
    "source_profile_index",
    "source_bridge_json",
    "shifted_gcd",
    "unit_eligible",
    "isolated_zero_plantable",
    "unit_a",
    "unit_a_inverse",
    "transformed_endpoint",
    "transformed_anchor",
    "zero_hits",
    "neutral_descent",
    "verification",
)
GCD_FIELDS = (
    "schema_version",
    "shifted_gcd",
    "fibers",
    "singleton_fibers",
    "repeated_fibers",
    "unit_eligible_fibers",
    "plantable_singletons",
)


@dataclass(slots=True)
class FiberData:
    multiplicity: int
    source_profile_index: int
    source_bridge_json: str


@dataclass(frozen=True)
class OutputPaths:
    profiles: Path
    fibers: Path
    gcd: Path
    events: Path
    failures: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return (self.profiles, self.fibers, self.gcd, self.events, self.failures)

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


@dataclass
class DeferredSignal:
    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


class ProbeStopped(RuntimeError):
    """Cooperative partial-run stop."""


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        profiles=prefix.with_name(prefix.name + "-profiles.csv"),
        fibers=prefix.with_name(prefix.name + "-fibers.csv"),
        gcd=prefix.with_name(prefix.name + "-gcd.csv"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        failures=prefix.with_name(prefix.name + "-failures.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _durable_flush(handle: TextIO) -> None:
    handle.flush()
    os.fsync(handle.fileno())


def _write_jsonl(handle: TextIO, record: dict[str, object]) -> None:
    handle.write(json.dumps(record, sort_keys=True, separators=(",", ":")) + "\n")
    _durable_flush(handle)


def _write_atomic(path: Path, value: dict[str, object] | str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    text = value if isinstance(value, str) else json.dumps(value, indent=2, sort_keys=True) + "\n"
    temporary.write_text(text, encoding="utf-8")
    temporary.replace(path)


def affine_planting_data(residue: int, multiplicity: int, denominator: int) -> dict[str, int | str]:
    """Return exact centered-affine planting data for one occupied fiber."""
    if not 0 <= residue < denominator or multiplicity <= 0:
        raise ValueError("residue or multiplicity is outside the declared domain")
    shifted_gcd = math.gcd(residue - 1, denominator)
    unit_eligible = int(shifted_gcd == 1)
    plantable = int(unit_eligible == 1 and multiplicity == 1)
    if not plantable:
        return {
            "shifted_gcd": shifted_gcd,
            "unit_eligible": unit_eligible,
            "isolated_zero_plantable": 0,
            "unit_a": "",
            "unit_a_inverse": "",
            "transformed_endpoint": "",
            "transformed_anchor": 1,
            "zero_hits": "",
            "neutral_descent": "",
            "verification": "ineligible" if not unit_eligible else "fiber_not_singleton",
        }
    shifted_inverse = pow((residue - 1) % denominator, -1, denominator)
    unit_a = (-shifted_inverse) % denominator
    unit_a_inverse = pow(unit_a, -1, denominator)
    transformed_endpoint = (1 + unit_a * (residue - 1)) % denominator
    transformed_anchor = (1 + unit_a * (1 - 1)) % denominator
    if (
        math.gcd(unit_a, denominator) != 1
        or transformed_endpoint != 0
        or transformed_anchor != 1
        or (unit_a * unit_a_inverse) % denominator != 1
    ):
        raise ArithmeticError("affine planting verification failed")
    return {
        "shifted_gcd": shifted_gcd,
        "unit_eligible": 1,
        "isolated_zero_plantable": 1,
        "unit_a": unit_a,
        "unit_a_inverse": unit_a_inverse,
        "transformed_endpoint": transformed_endpoint,
        "transformed_anchor": transformed_anchor,
        "zero_hits": 1,
        "neutral_descent": 0,
        "verification": "anchor_fixed_unique_zero",
    }


def _summary_text(state: dict[str, object], paths: OutputPaths) -> str:
    return f"""# IA14.2 AP-2b Anchored-Affine Isolated-Zero Census — Operational Manifest

Status: {state["status"]}

Exact domain: complete AP-2a endpoint profile stream on $(27,17,10)$.

- schema: `{SCHEMA_VERSION}`
- input: `{state["input_path"]}`
- input SHA-256: `{state["input_sha256"]}`
- denominator: {state["denominator"]}
- accepted profiles: {state["profiles"]}
- occupied endpoint fibers: {state["fibers"]}
- audited endpoint fibers: {state["fibers_audited"]}
- singleton fibers: {state["singleton_fibers"]}
- repeated fibers: {state["repeated_fibers"]}
- collision excess: {state["collision_excess"]}
- unit-eligible fibers: {state["unit_eligible_fibers"]}
- plantable isolated-zero fibers: {state["plantable_singletons"]}
- zero hits in canonical input: {state["canonical_zero_hits"]}
- shifted-gcd classes: {state["gcd_classes"]}
- disposition: `{state["disposition"]}`
- stage: `{state["stage"]}`
- stopped by: `{state["stopped_by"]}`
- failure: `{state["failure"]}`
- profile audit: `{paths.profiles}`
- complete fiber census: `{paths.fibers}`
- shifted-gcd histogram: `{paths.gcd}`
- events: `{paths.events}`
- failures: `{paths.failures}`
- checkpoint: `{paths.checkpoint}`
- command: `{state["command"]}`
- session: `{state["session_name"]}`
- status check: `screen -ls | rg {state["session_name"]}`
- log: `{state["log_path"]}`

Scope: each planted model is a canonical-anchor-preserving affine unit
relabeling of the finite endpoint map, not another canonical Collatz endpoint
normalization. The census is a method-class control, not a cycle witness,
asymptotic theorem, or intrinsic complexity bound.
"""


def run_probe(  # noqa: C901, PLR0913, PLR0915
    *,
    input_path: Path,
    expected_input_sha256: str,
    denominator: int,
    output_prefix: Path,
    checkpoint_every: int,
    heartbeat_seconds: float,
    wall_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    expected_profiles: int | None = PINNED_PROFILES,
    expected_image_size: int | None = PINNED_IMAGE_SIZE,
    expected_collision_excess: int | None = PINNED_COLLISION_EXCESS,
    expected_repeated_fibers: int | None = PINNED_REPEATED_FIBERS,
    expected_singleton_fibers: int | None = PINNED_SINGLETON_FIBERS,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    """Run the exact complete anchored-affine isolated-zero census."""
    if checkpoint_every <= 0 or not 0 < heartbeat_seconds <= 3 or wall_seconds <= 0:
        raise ValueError("checkpoint and wall must be positive; heartbeat must lie in (0,3]")
    if denominator <= 1:
        raise ValueError("denominator must exceed one")
    digest = _sha256(input_path)
    if digest != expected_input_sha256:
        raise ValueError("input profile stream SHA-256 mismatch")
    paths = output_paths(output_prefix)
    existing = [path for path in paths.all_paths() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite output artifacts: {existing}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)

    state: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running / partial",
        "input_path": str(input_path),
        "input_sha256": digest,
        "denominator": denominator,
        "profiles": 0,
        "fibers": 0,
        "fibers_audited": 0,
        "singleton_fibers": 0,
        "repeated_fibers": 0,
        "collision_excess": 0,
        "unit_eligible_fibers": 0,
        "plantable_singletons": 0,
        "canonical_zero_hits": 0,
        "gcd_classes": 0,
        "stage": "initializing",
        "disposition": "running",
        "stopped_by": None,
        "failure": None,
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
    }
    started = time.monotonic()
    last_heartbeat = started
    deferred = DeferredSignal()
    old_handlers = {signum: signal.getsignal(signum) for signum in (signal.SIGINT, signal.SIGTERM)}
    for signum in old_handlers:
        signal.signal(signum, deferred.request)

    handles = [path.open("x", newline="", encoding="utf-8") for path in paths.streams()]
    profiles_handle, fibers_handle, gcd_handle, events_handle, failures_handle = handles
    profile_writer = csv.DictWriter(profiles_handle, fieldnames=PROFILE_FIELDS)
    fiber_writer = csv.DictWriter(fibers_handle, fieldnames=FIBER_FIELDS)
    gcd_writer = csv.DictWriter(gcd_handle, fieldnames=GCD_FIELDS)
    for writer in (profile_writer, fiber_writer, gcd_writer):
        writer.writeheader()

    def persist() -> None:
        state["elapsed_seconds"] = round(time.monotonic() - started, 6)
        for handle in handles:
            _durable_flush(handle)
        _write_atomic(paths.checkpoint, state)
        _write_atomic(paths.summary, _summary_text(state, paths))

    def progress(*, force: bool = False) -> None:
        nonlocal last_heartbeat
        now = time.monotonic()
        if deferred.signal_name is not None:
            state["stopped_by"] = deferred.signal_name
            raise ProbeStopped(deferred.signal_name)
        if now - started >= wall_seconds:
            state["stopped_by"] = "wall_seconds"
            raise ProbeStopped("wall_seconds")
        if force or now - last_heartbeat >= heartbeat_seconds:
            persist()
            print(
                f"[heartbeat] elapsed={now - started:.2f}s stage={state['stage']} "
                f"profiles={state['profiles']} fibers={state['fibers']} "
                f"audited={state['fibers_audited']} "
                f"singletons={state['singleton_fibers']} planted={state['plantable_singletons']}",
                file=out,
                flush=True,
            )
            last_heartbeat = now

    _write_jsonl(
        events_handle,
        {
            "schema_version": SCHEMA_VERSION,
            "event": "start",
            "input_path": str(input_path),
            "input_sha256": digest,
            "denominator": denominator,
            "command": command,
            "session": session_name,
        },
    )
    persist()
    print(f"[start] input={input_path} D={denominator}", file=out, flush=True)

    fiber_data: dict[int, FiberData] = {}
    try:
        state["stage"] = "loading_profiles"
        with input_path.open(newline="", encoding="utf-8") as input_handle:
            reader = csv.DictReader(input_handle)
            required = {"profile_index", "flat_endpoint", "bridge_json"}
            if reader.fieldnames is None or not required.issubset(reader.fieldnames):
                raise ValueError("input profile stream is missing required fields")
            for expected_index, row in enumerate(reader, start=1):
                profile_index = int(row["profile_index"])
                residue = int(row["flat_endpoint"])
                if profile_index != expected_index or not 0 <= residue < denominator:
                    raise ArithmeticError("input profile index or endpoint is invalid")
                zero_hit = int(residue == 0)
                state["canonical_zero_hits"] = int(state["canonical_zero_hits"]) + zero_hit
                profile_writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "profile_index": profile_index,
                        "endpoint_residue": residue,
                        "bridge_json": row["bridge_json"],
                        "zero_hit": zero_hit,
                    }
                )
                if residue in fiber_data:
                    fiber_data[residue].multiplicity += 1
                else:
                    fiber_data[residue] = FiberData(1, profile_index, row["bridge_json"])
                state["profiles"] = profile_index
                state["fibers"] = len(fiber_data)
                state["collision_excess"] = profile_index - len(fiber_data)
                if profile_index % checkpoint_every == 0:
                    progress(force=True)
                else:
                    progress()

        if int(state["canonical_zero_hits"]) != 0:
            raise ArithmeticError("canonical input unexpectedly contains a zero endpoint")
        if expected_profiles is not None and int(state["profiles"]) != expected_profiles:
            raise ArithmeticError("pinned profile population gate failed")
        if expected_image_size is not None and len(fiber_data) != expected_image_size:
            raise ArithmeticError("pinned endpoint-image size gate failed")
        collision_excess = int(state["profiles"]) - len(fiber_data)
        if expected_collision_excess is not None and collision_excess != expected_collision_excess:
            raise ArithmeticError("pinned collision-excess gate failed")

        singleton_fibers = sum(data.multiplicity == 1 for data in fiber_data.values())
        repeated_fibers = len(fiber_data) - singleton_fibers
        if expected_singleton_fibers is not None and singleton_fibers != expected_singleton_fibers:
            raise ArithmeticError("pinned singleton-fiber gate failed")
        if expected_repeated_fibers is not None and repeated_fibers != expected_repeated_fibers:
            raise ArithmeticError("pinned repeated-fiber gate failed")
        state["singleton_fibers"] = singleton_fibers
        state["repeated_fibers"] = repeated_fibers
        persist()

        histogram: dict[int, Counter[str]] = {}
        state["stage"] = "auditing_fibers"
        for fiber_index, residue in enumerate(sorted(fiber_data), start=1):
            data = fiber_data[residue]
            planting = affine_planting_data(residue, data.multiplicity, denominator)
            shifted_gcd = int(planting["shifted_gcd"])
            counts = histogram.setdefault(shifted_gcd, Counter())
            counts["fibers"] += 1
            counts["singleton_fibers" if data.multiplicity == 1 else "repeated_fibers"] += 1
            counts["unit_eligible_fibers"] += int(planting["unit_eligible"])
            counts["plantable_singletons"] += int(planting["isolated_zero_plantable"])
            state["unit_eligible_fibers"] = int(state["unit_eligible_fibers"]) + int(planting["unit_eligible"])
            state["plantable_singletons"] = int(state["plantable_singletons"]) + int(
                planting["isolated_zero_plantable"]
            )
            fiber_writer.writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "fiber_index": fiber_index,
                    "endpoint_residue": residue,
                    "multiplicity": data.multiplicity,
                    "source_profile_index": data.source_profile_index,
                    "source_bridge_json": data.source_bridge_json,
                    **planting,
                }
            )
            state["fibers_audited"] = fiber_index
            if fiber_index % checkpoint_every == 0:
                progress(force=True)
            else:
                progress()

        state["stage"] = "writing_histogram"
        for shifted_gcd in sorted(histogram):
            counts = histogram[shifted_gcd]
            gcd_writer.writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "shifted_gcd": shifted_gcd,
                    **{field: counts[field] for field in GCD_FIELDS[2:]},
                }
            )
        state["gcd_classes"] = len(histogram)
        state["status"] = "complete"
        state["stage"] = "complete"
        state["disposition"] = (
            "anchored_affine_class_admits_isolated_zero"
            if int(state["plantable_singletons"]) > 0
            else "no_anchored_affine_isolated_zero"
        )
        persist()
        _write_jsonl(
            events_handle,
            {
                "schema_version": SCHEMA_VERSION,
                "event": "complete",
                "elapsed_seconds": time.monotonic() - started,
                "plantable_singletons": state["plantable_singletons"],
                "disposition": state["disposition"],
            },
        )
        print(
            f"[complete] profiles={state['profiles']} fibers={state['fibers']} "
            f"singletons={state['singleton_fibers']} planted={state['plantable_singletons']} "
            f"disposition={state['disposition']}",
            file=out,
            flush=True,
        )
    except ProbeStopped:
        state["status"] = "stopped / partial"
        state["disposition"] = "partial"
        persist()
        _write_jsonl(
            events_handle,
            {"schema_version": SCHEMA_VERSION, "event": "stopped", "reason": state["stopped_by"]},
        )
        print(f"[stopped] reason={state['stopped_by']}", file=out, flush=True)
    except Exception as error:
        state["status"] = "failed / partial"
        state["failure"] = f"{type(error).__name__}: {error}"
        state["disposition"] = "failed"
        _write_jsonl(
            failures_handle,
            {
                "schema_version": SCHEMA_VERSION,
                "error_type": type(error).__name__,
                "error": str(error),
                "stage": state["stage"],
                "profiles": state["profiles"],
                "fibers": state["fibers"],
                "fibers_audited": state["fibers_audited"],
            },
        )
        persist()
        print(f"[failed] {state['failure']}", file=out, flush=True)
        raise
    finally:
        for handle in handles:
            handle.close()
        for signum, old_handler in old_handlers.items():
            signal.signal(signum, old_handler)
    return state


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=2_048)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--wall-seconds", type=float, default=300.0)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    return parser


def main() -> int:
    args = _parser().parse_args()
    command = shlex.join(sys.argv)
    state = run_probe(
        input_path=args.input,
        expected_input_sha256=PINNED_INPUT_SHA256,
        denominator=PINNED_DENOMINATOR,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        heartbeat_seconds=args.heartbeat_seconds,
        wall_seconds=args.wall_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=command,
    )
    return 0 if state["status"] == "complete" else 2


if __name__ == "__main__":
    raise SystemExit(main())
