#!/usr/bin/env python3
"""Audit the row population and optimistic power floor for TFT-ZS0."""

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
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import TextIO

SCHEMA_VERSION = "tft-zs0-v1"
DEFAULT_ATLAS_ROWS = Path("working_data/target-fiber-testing/TFT-t0-01-rows.csv")
DEFAULT_ENDPOINTS = Path("working_data/target-fiber-testing/TFT-t0-01-profile-endpoints.csv")
DEFAULT_ROOT_ROWS = Path("working_data/target-fiber-testing/TFT-rp0-01-rows.csv")
EXPECTED_ATLAS_HASH = "402a658fdfec6779f8ab5fab8978799ba22c657a525afdadfe4c1ff2d9c1dff5"
EXPECTED_ENDPOINT_HASH = "db371b47e545fd8098ef5de6323136e91dd03be8dee2a570c32815a0f37f5c60"
EXPECTED_ROOT_HASH = "78c4c77340604d7f2e4357055a85a6ddc6bc436ce13f0afafe7326ff567c15eb"

SOURCE_FIELDS = (
    "schema_version",
    "role",
    "path",
    "expected_sha256",
    "actual_sha256",
    "audit_pass",
)
REGISTRY_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "denominator",
    "legal_ideals",
    "profiles",
    "occupied_targets",
    "zero_multiplicity",
    "zero_root_reject",
    "zero_type",
    "prime_status",
    "complete_image",
)
FEASIBILITY_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "denominator",
    "legal_ideals",
    "zero_root_reject",
    "prime_status",
    "complete_image",
    "zero_type",
    "possible_primary",
)
COST_FIELDS = (
    "schema_version",
    "cost_rank",
    "n",
    "u",
    "z",
    "denominator",
    "legal_ideals",
    "cumulative_legal_ideals",
    "prime_status",
    "complete_image",
    "zero_type",
)
POWER_FIELDS = (
    "schema_version",
    "alpha",
    "equivalence_margin",
    "feature_multiplicity",
    "confirmatory_rows_required",
    "discovery_rows_required",
    "validation_rows_required",
    "total_primary_rows_required",
    "exact_primary_rows",
    "possible_primary_rows",
    "primary_upper_bound_deficit",
    "feasible_prime_typed_upper_bound",
    "decision",
)


@dataclass(frozen=True)
class OutputPaths:
    sources: Path
    registry: Path
    feasibility: Path
    cost_frontier: Path
    power: Path
    events: Path
    failures: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return (
            self.sources,
            self.registry,
            self.feasibility,
            self.cost_frontier,
            self.power,
            self.events,
            self.failures,
        )

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


@dataclass
class DeferredStop:
    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


class ProbeStopped(RuntimeError):
    """A signal or resource ceiling stopped the preflight."""


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        sources=prefix.with_name(prefix.name + "-sources.csv"),
        registry=prefix.with_name(prefix.name + "-registry.csv"),
        feasibility=prefix.with_name(prefix.name + "-feasibility.csv"),
        cost_frontier=prefix.with_name(prefix.name + "-cost-frontier.csv"),
        power=prefix.with_name(prefix.name + "-power.csv"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        failures=prefix.with_name(prefix.name + "-failures.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while chunk := handle.read(1024 * 1024):
            digest.update(chunk)
    return digest.hexdigest()


def confirmatory_rows_required(alpha: float, margin: float, multiplicity: int = 1) -> int:
    """Distribution-free two-sided Hoeffding row requirement on a unit range."""
    if not 0 < alpha < 1:
        raise ValueError("alpha must lie in (0,1)")
    if not 0 < margin < 1:
        raise ValueError("margin must lie in (0,1)")
    if multiplicity < 1:
        raise ValueError("multiplicity must be positive")
    return math.ceil(math.log(2 * multiplicity / alpha) / (2 * margin**2))


def _write_atomic(path: Path, value: dict[str, object] | str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    text = value if isinstance(value, str) else json.dumps(value, indent=2, sort_keys=True) + "\n"
    temporary.write_text(text, encoding="utf-8")
    temporary.replace(path)


def _flush(handles: tuple[TextIO, ...]) -> None:
    for handle in handles:
        handle.flush()
        os.fsync(handle.fileno())


def _jsonl(handle: TextIO, record: dict[str, object], *, durable: bool = False) -> None:
    handle.write(json.dumps(record, sort_keys=True, separators=(",", ":")) + "\n")
    if durable:
        _flush((handle,))


def _read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def _key(row: dict[str, str]) -> tuple[int, int, int, int]:
    return tuple(int(row[field]) for field in ("n", "u", "z", "denominator"))


def _zero_type(*, zero_root_reject: int, zero_multiplicity: int) -> str:
    if zero_root_reject:
        if zero_multiplicity:
            raise ValueError("root-excluded zero cannot be occupied")
        return "root-excluded"
    if zero_multiplicity:
        return "root-allowed-occupied"
    return "root-allowed-missing"


def _check_stop(
    *,
    stop: DeferredStop,
    started: float,
    wall_seconds: float,
    paths: OutputPaths,
    output_bytes: int,
    output_ceiling: int,
) -> None:
    if stop.signal_name is not None:
        raise ProbeStopped(stop.signal_name)
    if time.monotonic() - started > wall_seconds:
        raise ProbeStopped("wall ceiling")
    if output_bytes > output_ceiling:
        raise ProbeStopped("output ceiling")
    if paths.checkpoint.exists() and paths.checkpoint.stat().st_size > output_ceiling:
        raise ProbeStopped("checkpoint ceiling")


def run_probe(  # noqa: C901, PLR0913, PLR0915
    *,
    atlas_rows_path: Path,
    endpoints_path: Path,
    root_rows_path: Path,
    output_prefix: Path,
    expected_atlas_hash: str,
    expected_endpoint_hash: str,
    expected_root_hash: str,
    expected_atlas_rows: int,
    expected_endpoints: int,
    ideal_ceiling: int,
    alpha: float,
    equivalence_margin: float,
    discovery_rows: int,
    validation_rows: int,
    checkpoint_interval: int,
    heartbeat_seconds: float,
    wall_seconds: float,
    output_mib: int,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    paths = output_paths(output_prefix)
    existing = [path for path in paths.all_paths() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite: {existing[0]}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)

    started = time.monotonic()
    stop = DeferredStop()
    previous_handlers: dict[int, object] = {}
    for sig in (signal.SIGINT, signal.SIGTERM):
        previous_handlers[sig] = signal.getsignal(sig)
        signal.signal(sig, stop.request)

    handles: list[TextIO] = []
    state: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running",
        "stage": "sources",
        "session_name": session_name,
        "command": command,
        "log_path": str(log_path),
        "profile_endpoints_scanned": 0,
        "root_rows_scanned": 0,
    }
    output_ceiling = output_mib * 1024 * 1024

    try:
        for path in paths.streams():
            handles.append(path.open("x", newline="", encoding="utf-8"))
        (
            sources_handle,
            registry_handle,
            feasibility_handle,
            cost_handle,
            power_handle,
            events_handle,
            failures_handle,
        ) = handles
        source_writer = csv.DictWriter(sources_handle, fieldnames=SOURCE_FIELDS)
        registry_writer = csv.DictWriter(registry_handle, fieldnames=REGISTRY_FIELDS)
        feasibility_writer = csv.DictWriter(feasibility_handle, fieldnames=FEASIBILITY_FIELDS)
        cost_writer = csv.DictWriter(cost_handle, fieldnames=COST_FIELDS)
        power_writer = csv.DictWriter(power_handle, fieldnames=POWER_FIELDS)
        for writer in (source_writer, registry_writer, feasibility_writer, cost_writer, power_writer):
            writer.writeheader()
        _flush(tuple(handles))
        _write_atomic(paths.checkpoint, state)
        _jsonl(events_handle, {"event": "start", **state}, durable=True)
        print("[start] TFT-ZS0 population and power preflight", file=out, flush=True)

        source_specs = (
            ("atlas_rows", atlas_rows_path, expected_atlas_hash),
            ("profile_endpoints", endpoints_path, expected_endpoint_hash),
            ("root_rows", root_rows_path, expected_root_hash),
        )
        for role, path, expected_hash in source_specs:
            actual_hash = sha256_file(path)
            passed = actual_hash == expected_hash
            source_writer.writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "role": role,
                    "path": str(path),
                    "expected_sha256": expected_hash,
                    "actual_sha256": actual_hash,
                    "audit_pass": int(passed),
                }
            )
            _flush((sources_handle,))
            if not passed:
                raise ValueError(f"hash mismatch for {role}")

        atlas_rows = _read_csv(atlas_rows_path)
        if len(atlas_rows) != expected_atlas_rows:
            raise ValueError(f"expected {expected_atlas_rows} atlas rows, found {len(atlas_rows)}")
        atlas_by_key = {_key(row): row for row in atlas_rows}
        if len(atlas_by_key) != len(atlas_rows):
            raise ValueError("duplicate atlas row identity")

        endpoint_counts: dict[tuple[int, int, int, int], int] = defaultdict(int)
        zero_counts: dict[tuple[int, int, int, int], int] = defaultdict(int)
        occupied: dict[tuple[int, int, int, int], set[int]] = defaultdict(set)
        last_heartbeat = time.monotonic()
        state["stage"] = "endpoint_replay"
        with endpoints_path.open(newline="", encoding="utf-8") as endpoint_handle:
            for index, row in enumerate(csv.DictReader(endpoint_handle), start=1):
                key = _key(row)
                if key not in atlas_by_key:
                    raise ValueError(f"endpoint row absent from atlas: {key}")
                endpoint = int(row["flat_endpoint"])
                endpoint_counts[key] += 1
                zero_counts[key] += int(endpoint == 0)
                occupied[key].add(endpoint)
                state["profile_endpoints_scanned"] = index
                if index % checkpoint_interval == 0:
                    state["elapsed_seconds"] = time.monotonic() - started
                    _write_atomic(paths.checkpoint, state)
                    _jsonl(
                        events_handle,
                        {"event": "endpoint_checkpoint", "count": index},
                        durable=True,
                    )
                    print(f"[progress] endpoint_replay={index}", file=out, flush=True)
                    last_heartbeat = time.monotonic()
                elif time.monotonic() - last_heartbeat >= heartbeat_seconds:
                    print(f"[heartbeat] endpoint_replay={index}", file=out, flush=True)
                    last_heartbeat = time.monotonic()
                if index % checkpoint_interval == 0 or (time.monotonic() - last_heartbeat >= heartbeat_seconds):
                    _check_stop(
                        stop=stop,
                        started=started,
                        wall_seconds=wall_seconds,
                        paths=paths,
                        output_bytes=sum(path.stat().st_size for path in paths.streams()),
                        output_ceiling=output_ceiling,
                    )
        if sum(endpoint_counts.values()) != expected_endpoints:
            raise ValueError(f"expected {expected_endpoints} endpoints, found {sum(endpoint_counts.values())}")

        root_rows = _read_csv(root_rows_path)
        root_by_key = {_key(row): row for row in root_rows}
        if len(root_by_key) != len(root_rows):
            raise ValueError("duplicate root row identity")
        exact_primary = 0
        exact_prime_typed = 0
        state["stage"] = "complete_registry"
        for atlas_row in atlas_rows:
            key = _key(atlas_row)
            root_row = root_by_key.get(key)
            if root_row is None:
                raise ValueError(f"complete row absent from root registry: {key}")
            profiles = int(atlas_row["profiles"])
            occupied_targets = int(atlas_row["occupied_targets"])
            if endpoint_counts[key] != profiles:
                raise ValueError(f"profile-count mismatch on row {key}")
            if len(occupied[key]) != occupied_targets:
                raise ValueError(f"occupied-count mismatch on row {key}")
            if int(root_row["legal_ideals"]) != profiles:
                raise ValueError(f"legal-ideal mismatch on row {key}")
            zero_root_reject = int(root_row["zero_root_reject"])
            zero_multiplicity = zero_counts[key]
            target_type = _zero_type(
                zero_root_reject=zero_root_reject,
                zero_multiplicity=zero_multiplicity,
            )
            prime_status = root_row["prime_status"]
            exact_primary += int(target_type == "root-allowed-missing")
            exact_prime_typed += int(
                target_type == "root-allowed-missing" and prime_status in {"certified_prime", "sprp16_candidate"}
            )
            registry_writer.writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "n": key[0],
                    "u": key[1],
                    "z": key[2],
                    "denominator": key[3],
                    "legal_ideals": root_row["legal_ideals"],
                    "profiles": profiles,
                    "occupied_targets": occupied_targets,
                    "zero_multiplicity": zero_multiplicity,
                    "zero_root_reject": zero_root_reject,
                    "zero_type": target_type,
                    "prime_status": prime_status,
                    "complete_image": 1,
                }
            )
        _flush((registry_handle,))

        state["stage"] = "feasibility_scan"
        root_allowed: list[tuple[int, dict[str, str], str, bool]] = []
        feasible_upper = 0
        feasible_prime_upper = 0
        for index, root_row in enumerate(root_rows, start=1):
            key = _key(root_row)
            cost = int(root_row["legal_ideals"])
            is_root_allowed = int(root_row["zero_root_reject"]) == 0
            if is_root_allowed:
                atlas_row = atlas_by_key.get(key)
                known_type = "occupancy-unresolved"
                if atlas_row is not None:
                    known_type = _zero_type(
                        zero_root_reject=0,
                        zero_multiplicity=zero_counts[key],
                    )
                root_allowed.append((cost, root_row, known_type, atlas_row is not None))
                if cost <= ideal_ceiling and known_type != "root-allowed-occupied":
                    feasible_upper += 1
                    prime_typed = root_row["prime_status"] in {
                        "certified_prime",
                        "sprp16_candidate",
                    }
                    feasible_prime_upper += int(prime_typed)
                    feasibility_writer.writerow(
                        {
                            "schema_version": SCHEMA_VERSION,
                            "n": key[0],
                            "u": key[1],
                            "z": key[2],
                            "denominator": key[3],
                            "legal_ideals": cost,
                            "zero_root_reject": 0,
                            "prime_status": root_row["prime_status"],
                            "complete_image": int(atlas_row is not None),
                            "zero_type": known_type,
                            "possible_primary": int(known_type != "root-allowed-occupied"),
                        }
                    )
            state["root_rows_scanned"] = index
            if index % 1000 == 0:
                state["elapsed_seconds"] = time.monotonic() - started
                _write_atomic(paths.checkpoint, state)
                _flush((feasibility_handle,))
                _jsonl(
                    events_handle,
                    {"event": "registry_checkpoint", "count": index},
                    durable=True,
                )
                print(f"[progress] registry_rows={index}", file=out, flush=True)
            if index % 1000 == 0:
                _check_stop(
                    stop=stop,
                    started=started,
                    wall_seconds=wall_seconds,
                    paths=paths,
                    output_bytes=sum(path.stat().st_size for path in paths.streams()),
                    output_ceiling=output_ceiling,
                )
        _flush((feasibility_handle,))

        confirmatory = confirmatory_rows_required(alpha, equivalence_margin)
        total_required = discovery_rows + validation_rows + confirmatory
        root_allowed.sort(key=lambda item: (item[0], _key(item[1])))
        cumulative_cost = 0
        for rank, (cost, root_row, known_type, is_complete) in enumerate(root_allowed[:total_required], start=1):
            cumulative_cost += cost
            key = _key(root_row)
            cost_writer.writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "cost_rank": rank,
                    "n": key[0],
                    "u": key[1],
                    "z": key[2],
                    "denominator": key[3],
                    "legal_ideals": cost,
                    "cumulative_legal_ideals": cumulative_cost,
                    "prime_status": root_row["prime_status"],
                    "complete_image": int(is_complete),
                    "zero_type": known_type,
                }
            )
        _flush((cost_handle,))

        if exact_primary >= total_required:
            disposition = "TFT-ZS0P"
        elif feasible_upper >= total_required:
            disposition = "TFT-ZS0F"
        else:
            disposition = "TFT-ZS0U"
        deficit = max(0, total_required - feasible_upper)
        power_writer.writerow(
            {
                "schema_version": SCHEMA_VERSION,
                "alpha": format(alpha, ".17g"),
                "equivalence_margin": format(equivalence_margin, ".17g"),
                "feature_multiplicity": 1,
                "confirmatory_rows_required": confirmatory,
                "discovery_rows_required": discovery_rows,
                "validation_rows_required": validation_rows,
                "total_primary_rows_required": total_required,
                "exact_primary_rows": exact_primary,
                "possible_primary_rows": feasible_upper,
                "primary_upper_bound_deficit": deficit,
                "feasible_prime_typed_upper_bound": feasible_prime_upper,
                "decision": disposition,
            }
        )
        _flush((power_handle,))

        threshold_cost = root_allowed[total_required - 1][0] if len(root_allowed) >= total_required else None
        threshold_cumulative = (
            sum(item[0] for item in root_allowed[:total_required]) if len(root_allowed) >= total_required else None
        )
        state.update(
            {
                "status": "complete",
                "stage": "complete",
                "disposition": disposition,
                "atlas_rows": len(atlas_rows),
                "profile_endpoints": sum(endpoint_counts.values()),
                "root_rows": len(root_rows),
                "exact_primary_rows": exact_primary,
                "exact_prime_typed_primary_rows": exact_prime_typed,
                "feasible_possible_primary_rows": feasible_upper,
                "feasible_prime_typed_upper_bound": feasible_prime_upper,
                "required_primary_rows": total_required,
                "primary_upper_bound_deficit": deficit,
                "threshold_legal_ideals": threshold_cost,
                "threshold_cumulative_legal_ideals": threshold_cumulative,
                "elapsed_seconds": time.monotonic() - started,
            }
        )
        summary = (
            "# TFT-ZS0 Population And Power Preflight 01 — Operational Manifest\n\n"
            "Status: complete\n\n"
            f"Disposition: `{disposition}`\n\n"
            f"Exact complete rows: {len(atlas_rows)}; exact primary rows: {exact_primary}; "
            f"exact prime-typed primary rows: {exact_prime_typed}.\n\n"
            f"Feasible root-allowed upper bound at $|J(P)|\\le{ideal_ceiling:,}$: "
            f"{feasible_upper}; prime-typed upper bound: {feasible_prime_upper}.\n\n"
            f"Optimistic necessary split: {discovery_rows} discovery, {validation_rows} "
            f"validation, {confirmatory} confirmatory; total {total_required}. "
            f"Upper-bound deficit: {deficit}.\n\n"
            + (
                f"The {total_required}th least-cost root-allowed row has "
                f"$|J(P)|={threshold_cost:,}$; the cumulative first-{total_required} cost is "
                f"{threshold_cumulative:,} legal ideals. "
                if threshold_cost is not None and threshold_cumulative is not None
                else f"The registry contains fewer than {total_required} root-allowed rows. "
            )
            + "Occupancy is unresolved on rows without complete images, so these are "
            "necessary cost bounds only.\n\n"
            "Artifacts:\n\n" + "\n".join(f"- `{path}`" for path in paths.streams()) + "\n\n"
            f"Command: `{command}`\n\n"
            f"Session: `{session_name}`\n\n"
            f"Log: `{log_path}`\n\n"
            "The scan inspected row cost and zero root type only. It did not evaluate a new "
            "endpoint image or target feature.\n"
        )
        _write_atomic(paths.summary, summary)
        _write_atomic(paths.checkpoint, state)
        _jsonl(events_handle, {"event": "complete", **state}, durable=True)
        print(
            f"[complete] disposition={disposition} exact_primary={exact_primary} "
            f"possible_primary={feasible_upper} required={total_required}",
            file=out,
            flush=True,
        )
        return state
    except Exception as exc:
        state.update(
            {
                "status": "stopped" if isinstance(exc, ProbeStopped) else "failed",
                "error_type": type(exc).__name__,
                "error": str(exc),
                "elapsed_seconds": time.monotonic() - started,
            }
        )
        _write_atomic(paths.checkpoint, state)
        if handles:
            failures_handle = handles[-1]
            _jsonl(failures_handle, state, durable=True)
        print(f"[failure] {type(exc).__name__}: {exc}", file=out, flush=True)
        raise
    finally:
        for handle in handles:
            handle.close()
        for sig, handler in previous_handlers.items():
            signal.signal(sig, handler)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--atlas-rows-path", type=Path, default=DEFAULT_ATLAS_ROWS)
    parser.add_argument("--endpoints-path", type=Path, default=DEFAULT_ENDPOINTS)
    parser.add_argument("--root-rows-path", type=Path, default=DEFAULT_ROOT_ROWS)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--expected-atlas-hash", default=EXPECTED_ATLAS_HASH)
    parser.add_argument("--expected-endpoint-hash", default=EXPECTED_ENDPOINT_HASH)
    parser.add_argument("--expected-root-hash", default=EXPECTED_ROOT_HASH)
    parser.add_argument("--expected-atlas-rows", type=int, default=23)
    parser.add_argument("--expected-endpoints", type=int, default=528_700)
    parser.add_argument("--ideal-ceiling", type=int, default=2_000_000)
    parser.add_argument("--alpha", type=float, default=0.05)
    parser.add_argument("--equivalence-margin", type=float, default=1 / 3)
    parser.add_argument("--discovery-rows", type=int, default=4)
    parser.add_argument("--validation-rows", type=int, default=4)
    parser.add_argument("--checkpoint-interval", type=int, default=50_000)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--wall-seconds", type=float, default=300.0)
    parser.add_argument("--output-mib", type=int, default=64)
    parser.add_argument("--session-name", default="tft_zs0_01")
    parser.add_argument(
        "--log-path",
        type=Path,
        default=Path("working_data/target-fiber-testing/TFT-zs0-01.log"),
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    command = shlex.join([sys.executable, *sys.argv])
    run_probe(
        atlas_rows_path=args.atlas_rows_path,
        endpoints_path=args.endpoints_path,
        root_rows_path=args.root_rows_path,
        output_prefix=args.output_prefix,
        expected_atlas_hash=args.expected_atlas_hash,
        expected_endpoint_hash=args.expected_endpoint_hash,
        expected_root_hash=args.expected_root_hash,
        expected_atlas_rows=args.expected_atlas_rows,
        expected_endpoints=args.expected_endpoints,
        ideal_ceiling=args.ideal_ceiling,
        alpha=args.alpha,
        equivalence_margin=args.equivalence_margin,
        discovery_rows=args.discovery_rows,
        validation_rows=args.validation_rows,
        checkpoint_interval=args.checkpoint_interval,
        heartbeat_seconds=args.heartbeat_seconds,
        wall_seconds=args.wall_seconds,
        output_mib=args.output_mib,
        session_name=args.session_name,
        log_path=args.log_path,
        command=command,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
