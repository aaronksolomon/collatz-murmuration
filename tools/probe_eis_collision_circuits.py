#!/usr/bin/env python3
"""Generate a direct flat-endpoint dataset and audit the EIS-R2 decomposition."""

from __future__ import annotations

import argparse
import csv
import json
import math
import os
import sys
import time
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_ia11_endpoint_audit import (
    COLLISION_FIELDS,
    Profile,
    RowState,
    collision_record,
    factor_prime_powers,
    flat_endpoint,
    gap_components,
    ideal_from_bridge,
    inverse_knight_unit,
)

PROFILE_FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "profile_index",
    "bridge",
    "height",
    "ideal",
    "ideal_size",
    "flat_endpoint",
)

ROW_FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "profiles",
    "expected_profiles",
    "endpoint_classes",
    "collision_pairs",
    "collision_fibers",
    "maximum_fiber_size",
    "nested_collisions",
    "connected_collisions",
    "minimal_signed_circuits",
    "component_count_histogram",
    "identity_checked",
    "identity_lhs",
    "identity_rhs",
    "identity_passed",
)


@dataclass(frozen=True)
class OutputPaths:
    profiles: Path
    collisions: Path
    rows: Path
    events: Path
    checkpoint: Path
    summary: Path

    def all_paths(self) -> tuple[Path, ...]:
        return self.profiles, self.collisions, self.rows, self.events, self.checkpoint, self.summary


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        profiles=prefix.with_name(prefix.name + "-profiles.csv"),
        collisions=prefix.with_name(prefix.name + "-collisions.csv"),
        rows=prefix.with_name(prefix.name + "-rows.csv"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def atlas_rows(max_n: int) -> tuple[tuple[int, int, int], ...]:
    """Return the complete coprime positive row panel through ``max_n``."""
    if max_n < 1:
        raise ValueError("max_n must be positive")
    rows = []
    for u in range(2, max_n):
        for z in range(1, u):
            denominator = (1 << (u + z)) - 3**u
            if u + z <= max_n and denominator > 1 and math.gcd(u, z) == 1:
                rows.append((u, z, denominator))
    return tuple(sorted(rows, key=lambda row: (row[0] + row[1], row[0], row[1])))


def iter_legal_bridges(u: int, z: int):
    """Yield every maximum-walk-rooted legal bridge on one row."""
    increments = tuple(((phase + 1) * z) // u - (phase * z) // u for phase in range(u))
    current = [0] * (u + 1)

    def visit(phase: int):
        if phase == u:
            if current[phase] == 0:
                yield tuple(current)
            return
        upper = current[phase] + increments[phase]
        for next_height in range(upper + 1):
            current[phase + 1] = next_height
            yield from visit(phase + 1)
        current[phase + 1] = 0

    yield from visit(0)


def interval_component_identity(ideals: list[frozenset[int]], *, u: int, z: int) -> int:
    """Return the EIS-R2 interval sum over all comparable ideal pairs."""
    total = 0
    for lower in ideals:
        for upper in ideals:
            if lower <= upper:
                total += 1 << len(gap_components(upper - lower, u=u, z=z))
    return total


def _write_json_atomic(path: Path, value: object) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(temporary, path)


def _summary_text(metadata: dict[str, object]) -> str:
    return "\n".join(
        [
            "# EIS-R2 Direct Collision-Circuit Audit",
            "",
            f"Status: {metadata['status']}",
            "",
            f"- maximum row size: `n <= {metadata['max_n']}`",
            f"- identity-validation size: `n <= {metadata['identity_max_n']}`",
            f"- rows scheduled: `{metadata['rows_scheduled']}`",
            f"- rows completed: `{metadata['rows_completed']}`",
            f"- profiles generated: `{metadata['profiles_generated']}`",
            f"- flat collision pairs: `{metadata['collision_pairs']}`",
            f"- identity failures: `{metadata['identity_failures']}`",
            f"- profiles: `{metadata['profiles_path']}`",
            f"- collisions: `{metadata['collisions_path']}`",
            f"- rows: `{metadata['rows_path']}`",
            f"- events: `{metadata['events_path']}`",
            f"- checkpoint: `{metadata['checkpoint_path']}`",
            f"- log: `{metadata['log_path']}`",
            f"- session: `{metadata['session_name']}`",
            f"- command: `{metadata['command']}`",
            "",
            "This is an exact finite probe outcome in the promoted flat endpoint coordinate.",
            "",
        ]
    )


def _checkpoint(metadata: dict[str, object], paths: OutputPaths) -> None:
    _write_json_atomic(paths.checkpoint, metadata)
    paths.summary.write_text(_summary_text(metadata), encoding="utf-8")


def run_probe(  # noqa: C901, PLR0913
    *,
    max_n: int,
    identity_max_n: int,
    output_prefix: Path,
    heartbeat_seconds: float,
    checkpoint_every: int,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO | None,
) -> dict[str, object]:
    """Generate the exact flat-endpoint panel and stream all EIS-R2 checks."""
    if heartbeat_seconds <= 0 or checkpoint_every < 1:
        raise ValueError("heartbeat and checkpoint intervals must be positive")
    if identity_max_n > max_n:
        raise ValueError("identity_max_n cannot exceed max_n")
    rows = atlas_rows(max_n)
    paths = output_paths(output_prefix)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    for path in paths.all_paths():
        if path.exists():
            raise FileExistsError(f"refusing to overwrite existing output: {path}")

    metadata: dict[str, object] = {
        "status": "running",
        "max_n": max_n,
        "identity_max_n": identity_max_n,
        "rows_scheduled": len(rows),
        "rows_completed": 0,
        "profiles_generated": 0,
        "collision_pairs": 0,
        "identity_failures": 0,
        "current": None,
        "profiles_path": str(paths.profiles),
        "collisions_path": str(paths.collisions),
        "rows_path": str(paths.rows),
        "events_path": str(paths.events),
        "checkpoint_path": str(paths.checkpoint),
        "summary_path": str(paths.summary),
        "log_path": str(log_path),
        "session_name": session_name,
        "command": command,
        "started_unix": time.time(),
    }
    _checkpoint(metadata, paths)

    with (
        paths.profiles.open("w", newline="", encoding="utf-8") as profile_handle,
        paths.collisions.open("w", newline="", encoding="utf-8") as collision_handle,
        paths.rows.open("w", newline="", encoding="utf-8") as row_handle,
        paths.events.open("w", encoding="utf-8") as event_handle,
    ):
        profile_writer = csv.DictWriter(profile_handle, fieldnames=PROFILE_FIELDS)
        collision_writer = csv.DictWriter(collision_handle, fieldnames=COLLISION_FIELDS)
        row_writer = csv.DictWriter(row_handle, fieldnames=ROW_FIELDS)
        for writer in (profile_writer, collision_writer, row_writer):
            writer.writeheader()
        for handle in (profile_handle, collision_handle, row_handle):
            handle.flush()

        last_heartbeat = time.monotonic()
        for u, z, denominator in rows:
            n = u + z
            alpha = inverse_knight_unit(u, z, denominator)
            prime_powers = tuple(item[2] for item in factor_prime_powers(denominator))
            state = RowState(
                u=u,
                z=z,
                denominator=denominator,
                alpha=alpha,
                prime_powers=prime_powers,
                divisors=(),
            )
            fibers: dict[int, list[Profile]] = defaultdict(list)
            ideals: list[frozenset[int]] = []
            component_histogram: Counter[int] = Counter()
            nested = connected = minimal = 0
            event_handle.write(json.dumps({"event": "row_start", "n": n, "u": u, "z": z}) + "\n")
            event_handle.flush()
            if out is not None:
                print(f"[progress] row=({n},{u}) z={z} D={denominator} start", file=out, flush=True)

            for profile_index, bridge in enumerate(iter_legal_bridges(u, z), start=1):
                ideal = ideal_from_bridge(u, z, bridge)
                endpoint = flat_endpoint(ideal, alpha=alpha, modulus=denominator)
                profile = Profile(
                    ordinal=profile_index,
                    bridge=bridge,
                    height=max(bridge),
                    raw_endpoint=endpoint,
                    flat_endpoint=endpoint,
                    terminal_hit=endpoint == 0,
                    ideal=ideal,
                    coverage_mask=0,
                )
                profile_writer.writerow(
                    {
                        "n": n,
                        "u": u,
                        "z": z,
                        "denominator": denominator,
                        "profile_index": profile_index,
                        "bridge": json.dumps(bridge, separators=(",", ":")),
                        "height": profile.height,
                        "ideal": json.dumps(sorted(ideal), separators=(",", ":")),
                        "ideal_size": len(ideal),
                        "flat_endpoint": endpoint,
                    }
                )
                for prior in fibers[endpoint]:
                    record = collision_record(prior, profile, state=state, pair_kind="flat_core_generated")
                    collision_writer.writerow(record)
                    collision_handle.flush()
                    state.flat_collision_pairs += 1
                    component_count = int(record["component_count"])
                    component_histogram[component_count] += 1
                    nested += int(record["nested"])
                    connected += int(component_count == 1)
                    minimal += int(record["minimal_signed_circuit"])
                fibers[endpoint].append(profile)
                ideals.append(ideal)
                metadata["profiles_generated"] = int(metadata["profiles_generated"]) + 1

                if profile_index % checkpoint_every == 0:
                    profile_handle.flush()
                    metadata["current"] = {
                        "row": [n, u],
                        "stage": "profiles",
                        "profiles": profile_index,
                        "collision_pairs": state.flat_collision_pairs,
                    }
                    _checkpoint(metadata, paths)
                now = time.monotonic()
                if now - last_heartbeat >= heartbeat_seconds:
                    profile_handle.flush()
                    if out is not None:
                        print(
                            f"[heartbeat] row=({n},{u}) stage=profiles profiles={profile_index} "
                            f"collisions={state.flat_collision_pairs}",
                            file=out,
                            flush=True,
                        )
                    last_heartbeat = now

            expected_profiles = math.comb(n, u) // n
            if len(ideals) != expected_profiles or len(set(ideals)) != expected_profiles:
                raise ArithmeticError("generated ideal population disagrees with the rational-Catalan count")

            identity_checked = n <= identity_max_n
            identity_lhs = len(ideals) ** 2 if identity_checked else 0
            identity_rhs = 0
            identity_passed = True
            if identity_checked:
                for lower_index, lower in enumerate(ideals, start=1):
                    for upper in ideals:
                        if lower <= upper:
                            identity_rhs += 1 << len(gap_components(upper - lower, u=u, z=z))
                    if lower_index % 100 == 0:
                        metadata["current"] = {
                            "row": [n, u],
                            "stage": "identity",
                            "lower_ideals_completed": lower_index,
                            "lower_ideals_total": len(ideals),
                            "partial_rhs": identity_rhs,
                        }
                        _checkpoint(metadata, paths)
                        now = time.monotonic()
                        if now - last_heartbeat >= heartbeat_seconds:
                            if out is not None:
                                print(
                                    f"[heartbeat] row=({n},{u}) stage=identity lower={lower_index}/{len(ideals)}",
                                    file=out,
                                    flush=True,
                                )
                            last_heartbeat = now
                identity_passed = identity_lhs == identity_rhs
                if not identity_passed:
                    metadata["identity_failures"] = int(metadata["identity_failures"]) + 1
                    raise ArithmeticError("EIS-R2 interval-component identity failed")

            fiber_sizes = [len(fiber) for fiber in fibers.values()]
            row_record = {
                "n": n,
                "u": u,
                "z": z,
                "denominator": denominator,
                "profiles": len(ideals),
                "expected_profiles": expected_profiles,
                "endpoint_classes": len(fibers),
                "collision_pairs": state.flat_collision_pairs,
                "collision_fibers": sum(size > 1 for size in fiber_sizes),
                "maximum_fiber_size": max(fiber_sizes, default=0),
                "nested_collisions": nested,
                "connected_collisions": connected,
                "minimal_signed_circuits": minimal,
                "component_count_histogram": json.dumps(
                    dict(sorted(component_histogram.items())), separators=(",", ":")
                ),
                "identity_checked": int(identity_checked),
                "identity_lhs": identity_lhs,
                "identity_rhs": identity_rhs,
                "identity_passed": int(identity_passed),
            }
            row_writer.writerow(row_record)
            row_handle.flush()
            metadata["rows_completed"] = int(metadata["rows_completed"]) + 1
            metadata["collision_pairs"] = int(metadata["collision_pairs"]) + state.flat_collision_pairs
            metadata["current"] = {"row": [n, u], "stage": "complete"}
            event_handle.write(json.dumps({"event": "row_complete", **row_record}, sort_keys=True) + "\n")
            event_handle.flush()
            _checkpoint(metadata, paths)
            if out is not None:
                print(
                    f"[row-complete] row=({n},{u}) profiles={len(ideals)} "
                    f"collisions={state.flat_collision_pairs} identity={identity_passed}",
                    file=out,
                    flush=True,
                )

    metadata["status"] = "complete"
    metadata["current"] = None
    metadata["completed_unix"] = time.time()
    _checkpoint(metadata, paths)
    if out is not None:
        print(
            f"[complete] rows={metadata['rows_completed']} profiles={metadata['profiles_generated']} "
            f"collisions={metadata['collision_pairs']} identity_failures={metadata['identity_failures']}",
            file=out,
            flush=True,
        )
    return metadata


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-n", type=int, default=23)
    parser.add_argument("--identity-max-n", type=int, default=18)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--checkpoint-every", type=int, default=250)
    parser.add_argument("--session-name", default="ia11_sync_01")
    parser.add_argument("--log-path", type=Path, required=True)
    args = parser.parse_args()
    run_probe(
        max_n=args.max_n,
        identity_max_n=args.identity_max_n,
        output_prefix=args.output_prefix,
        heartbeat_seconds=args.heartbeat_seconds,
        checkpoint_every=args.checkpoint_every,
        session_name=args.session_name,
        log_path=args.log_path,
        command=" ".join(sys.argv),
        out=sys.stdout,
    )


if __name__ == "__main__":
    main()
