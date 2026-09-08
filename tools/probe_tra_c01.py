#!/usr/bin/env python3
"""Stream the exact TRA-C0/C1 static mass, lift, and cut-run atlas."""

from __future__ import annotations

import argparse
import bisect
import csv
import hashlib
import json
import math
import os
import signal
import time
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import IO, Callable

SCHEMA = "tra-c01-v1"
EXPECTED = {
    "profiles": 4_646_114,
    "rows": 31,
    "sum_d": 773_054_977,
    "occupied": 4_640_995,
    "missing": 768_413_982,
    "root_excluded": 400_634_958,
    "residual": 367_779_024,
    "collision_excess": 5_119,
    "repeated_fibers": 5_094,
    "collision_pairs": 5_144,
    "max_multiplicity": 3,
    "zero_root_excluded": 22,
    "zero_residual": 9,
}


@dataclass(frozen=True)
class Source:
    source_id: str
    relative: str
    digest: str
    kind: str
    select: Callable[[int, int, int], bool]


SOURCES = (
    Source(
        "fs3b",
        "working_data/endpoint-image-tractability/IA14.2-fs3b-01-profiles.csv",
        "57dea89eacd6b23e6f04da4f692ecb11070011c9a35cc455ae4cfe932bab256d",
        "rho",
        lambda n, _u, _z: n == 28,
    ),
    Source(
        "ap2a",
        "working_data/endpoint-image-tractability/IA14.2-ap2a-01-profiles.csv",
        "221a05bf6314590b58d1a2c71f8122c06fc9b67ac6bee86f5a633509075e8744",
        "rho",
        lambda n, u, z: (n, u, z) == (27, 17, 10),
    ),
    Source(
        "fs3a",
        "working_data/endpoint-image-tractability/IA14.2-fs3a-01-profiles.csv",
        "369f4715c58a6981904cc5765a7d28b9a4f07af7f726f46fe712009fee9fb636",
        "rho",
        lambda n, _u, _z: n == 27,
    ),
    Source(
        "ed1",
        "working_data/root-word-zero-exclusion/IA14.2-ed1-01-profiles.csv",
        "f4fb4c07c942b15baa08246d3bdc698b82755096d8011b84c3a53bee9d0c0b14",
        "rho",
        lambda n, _u, _z: 24 <= n <= 26,
    ),
    Source(
        "circuits",
        "working_data/endpoint-image-tractability/EIS-circuits-01-profiles.csv",
        "eb9c1fbf97eb94809402350a828f2137c43d7552ca732270f3bf838e756835d9",
        "ideal",
        lambda n, _u, _z: n <= 23,
    ),
)
RP0 = (
    "working_data/target-fiber-testing/TFT-rp0-01-rows.csv",
    "78c4c77340604d7f2e4357055a85a6ddc6bc436ce13f0afafe7326ff567c15eb",
)
T0 = (
    "working_data/target-fiber-testing/TFT-t0-01-profile-endpoints.csv",
    "db371b47e545fd8098ef5de6323136e91dd03be8dee2a570c32815a0f37f5c60",
)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def positive_cell_mass(label: int, u: int, z: int) -> int:
    for b in range(1, u):
        shifted = label + b * z
        if shifted % u == 0:
            a = z - shifted // u
            if 1 <= a < z and a * u + b * z < u * z:
                exponent = u + a - b - 3
                if exponent < 0:
                    raise ArithmeticError("negative cell-mass exponent")
                return (1 << exponent) * 3 ** (b - 1)
    raise ArithmeticError(f"no Frobenius coordinate for {label}")


def mechanical_rho(u: int, z: int) -> int:
    return sum((1 << (t + (t * z) // u)) * 3 ** (u - 1 - t) for t in range(u))


def output_paths(prefix: Path) -> dict[str, Path]:
    names = {
        "sources": "sources.csv",
        "masses": "mass-lifts.csv",
        "runs": "missing-runs.csv",
        "fibers": "collision-fibers.jsonl",
        "lags": "collision-lags.csv",
        "rows": "rows.csv",
        "aliases": "aliases.csv",
        "completion": "completion.csv",
        "events": "events.jsonl",
        "failures": "failures.jsonl",
        "checkpoint": "checkpoint.json",
        "summary": "summary.md",
    }
    return {key: prefix.with_name(f"{prefix.name}-{suffix}") for key, suffix in names.items()}


def atomic_write(path: Path, payload: object) -> None:
    text = payload if isinstance(payload, str) else json.dumps(payload, indent=2, sort_keys=True) + "\n"
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(text, encoding="utf-8")
    os.replace(temporary, path)


def capacity(t: int, width: int, denominator: int) -> int:
    return 0 if t > width else (width - t) // denominator + 1


def missing_runs(phases: list[int], width: int, denominator: int, masses: list[int]) -> list[dict[str, object]]:
    runs: list[dict[str, object]] = []
    boundaries = [-1, *phases, denominator]
    for left, right in zip(boundaries, boundaries[1:]):
        start, end = left + 1, right - 1
        if start > end:
            continue
        cap = capacity(start, width, denominator)
        if capacity(end, width, denominator) != cap:
            raise ArithmeticError("capacity changed inside a missing run")
        ranks, lower, upper = [], [], []
        for q in range(cap):
            x = start + q * denominator
            rank = bisect.bisect_left(masses, x)
            ranks.append(rank)
            lower.append(masses[rank - 1] if rank else None)
            upper.append(masses[rank] if rank < len(masses) else None)
        runs.append(
            {
                "start": start,
                "end": end,
                "length": end - start + 1,
                "capacity": cap,
                "target_class": "residual" if cap else "root_excluded",
                "cut_ranks": ranks,
                "lower_masses": lower,
                "upper_masses": upper,
            }
        )
    return runs


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--prefix", type=Path, required=True)
    parser.add_argument("--wall-seconds", type=float, default=3600.0)
    return parser.parse_args()


def main() -> int:  # noqa: C901
    args = parse_args()
    root = args.root.resolve()
    paths = output_paths(args.prefix.resolve())
    paths["summary"].parent.mkdir(parents=True, exist_ok=True)
    existing = [str(path) for path in paths.values() if path.exists()]
    if existing:
        raise FileExistsError("refusing to overwrite: " + ", ".join(existing))

    stop = {"signal": ""}
    signal.signal(signal.SIGINT, lambda s, _f: stop.__setitem__("signal", signal.Signals(s).name))
    signal.signal(signal.SIGTERM, lambda s, _f: stop.__setitem__("signal", signal.Signals(s).name))
    start_time = time.monotonic()
    counters: Counter[str] = Counter()
    completed_rows: list[dict[str, object]] = []

    stream_specs = {
        "sources": [
            "schema_version",
            "source_id",
            "path",
            "expected_sha256",
            "actual_sha256",
            "status",
            "records_scanned",
            "records_selected",
        ],
        "masses": [
            "schema_version",
            "source_id",
            "source_line",
            "n",
            "u",
            "z",
            "D",
            "profile_index",
            "positive_mass",
            "phase",
            "lift",
            "source_endpoint",
            "computed_endpoint",
        ],
        "runs": [
            "schema_version",
            "n",
            "u",
            "z",
            "D",
            "run_index",
            "start",
            "end",
            "length",
            "capacity",
            "target_class",
            "cut_ranks_json",
            "lower_masses_json",
            "upper_masses_json",
        ],
        "lags": ["schema_version", "n", "u", "z", "D", "lag", "unordered_pairs", "contributing_fibers"],
        "rows": [
            "schema_version",
            "n",
            "u",
            "z",
            "D",
            "prime_status",
            "kappa",
            "W",
            "expected_profiles",
            "profiles",
            "occupied_phases",
            "missing_phases",
            "root_excluded_phases",
            "residual_holes",
            "collision_excess",
            "repeated_fibers",
            "collision_pairs",
            "max_multiplicity",
            "zero_phase",
            "zero_class",
            "zero_multiplicity",
            "max_lift",
        ],
        "aliases": [
            "schema_version",
            "n",
            "u",
            "z",
            "D",
            "zero_phase",
            "zero_capacity",
            "lift_aliases",
            "cut_run_start",
            "cut_run_end",
            "cut_aliases",
            "cut_disposition",
        ],
        "completion": ["schema_version", "n", "u", "z", "layer", "component", "status", "evidence"],
    }
    handles: dict[str, IO[str]] = {}
    writers: dict[str, csv.DictWriter] = {}
    try:
        for key, fields in stream_specs.items():
            handles[key] = paths[key].open("x", newline="", encoding="utf-8")
            writers[key] = csv.DictWriter(handles[key], fieldnames=fields)
            writers[key].writeheader()
        fibers_handle = paths["fibers"].open("x", encoding="utf-8")
        events_handle = paths["events"].open("x", encoding="utf-8")
        failures_handle = paths["failures"].open("x", encoding="utf-8")
        atomic_write(paths["summary"], "# TRA-C01-01 Operational Summary\n\nStatus: running\n")

        all_pins = [(source.source_id, source.relative, source.digest) for source in SOURCES] + [
            ("rp0", *RP0),
            ("t0_oracle", *T0),
        ]
        actual_hashes: dict[str, str] = {}
        for source_id, relative, expected_hash in all_pins:
            path = root / relative
            if not path.exists():
                raise FileNotFoundError(path)
            actual = sha256_file(path)
            actual_hashes[source_id] = actual
            if actual != expected_hash:
                raise ArithmeticError(f"hash mismatch {source_id}: {actual}")
            print(f"[source] id={source_id} hash=pass", flush=True)

        metadata: dict[tuple[int, int, int], dict[str, object]] = {}
        with (root / RP0[0]).open(newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                n = int(row["n"])
                if n > 28:
                    break
                key = (n, int(row["u"]), int(row["z"]))
                metadata[key] = {
                    "D": int(row["denominator"]),
                    "W": int(row["root_width"]),
                    "kappa": int(row["kappa"]),
                    "zero_phase": int(row["zero_phase"]),
                    "prime_status": row["prime_status"],
                }

        mass_writer = writers["masses"]
        closed_rows: set[tuple[int, int, int]] = set()
        last_heartbeat = time.monotonic()

        def checkpoint(status: str, source_id: str = "") -> None:
            atomic_write(
                paths["checkpoint"],
                {
                    "schema_version": SCHEMA,
                    "status": status,
                    "source_id": source_id,
                    "records_scanned": counters["scanned"],
                    "profiles_accepted": counters["profiles"],
                    "rows_completed": len(completed_rows),
                    "elapsed_seconds": round(time.monotonic() - start_time, 3),
                    "signal": stop["signal"],
                },
            )

        def process_row(  # noqa: C901
            key: tuple[int, int, int],
            source_id: str,
            entries: list[tuple[int, int, int, int]],
        ) -> None:
            if key in closed_rows:
                raise ArithmeticError(f"noncontiguous or duplicate row {key}")
            closed_rows.add(key)
            n, u, z = key
            meta = metadata[key]
            denominator, width = int(meta["D"]), int(meta["W"])
            expected_profiles = math.comb(n, u) // n
            if len(entries) != expected_profiles:
                raise ArithmeticError(f"row {key} profiles {len(entries)} != {expected_profiles}")
            entries.sort()
            masses = sorted(value[2] for value in entries)
            if masses[0] != 0 or masses[-1] != width or len(set(masses)) != len(masses):
                raise ArithmeticError(f"mass support invariant failed for {key}")
            by_phase: dict[int, list[tuple[int, int, int]]] = defaultdict(list)
            for phase, lift, mass, profile_index in entries:
                by_phase[phase].append((lift, mass, profile_index))
            phases = sorted(by_phase)
            lag_pairs: Counter[int] = Counter()
            lag_fibers: Counter[int] = Counter()
            repeated = collision_pairs = excess = 0
            max_mult = 0
            for phase, members in by_phase.items():
                multiplicity = len(members)
                max_mult = max(max_mult, multiplicity)
                if multiplicity < 2:
                    continue
                repeated += 1
                excess += multiplicity - 1
                pairs = []
                for i in range(multiplicity):
                    for j in range(i + 1, multiplicity):
                        lag = members[j][0] - members[i][0]
                        lag_pairs[lag] += 1
                        lag_fibers[lag] += 1
                        collision_pairs += 1
                        pairs.append([members[i][2], members[j][2], lag])
                fibers_handle.write(
                    json.dumps(
                        {
                            "schema_version": SCHEMA,
                            "n": n,
                            "u": u,
                            "z": z,
                            "D": denominator,
                            "phase": phase,
                            "members": members,
                            "pairs": pairs,
                        },
                        separators=(",", ":"),
                    )
                    + "\n"
                )
            for lag in sorted(lag_pairs):
                writers["lags"].writerow(
                    {
                        "schema_version": SCHEMA,
                        "n": n,
                        "u": u,
                        "z": z,
                        "D": denominator,
                        "lag": lag,
                        "unordered_pairs": lag_pairs[lag],
                        "contributing_fibers": lag_fibers[lag],
                    }
                )

            runs = missing_runs(phases, width, denominator, masses)
            root_excluded = residual = 0
            zero_run: dict[str, object] | None = None
            zero_phase = int(meta["zero_phase"])
            residual_by_capacity: Counter[int] = Counter()
            for index, run in enumerate(runs, 1):
                length = int(run["length"])
                if run["target_class"] == "residual":
                    residual += length
                    residual_by_capacity[int(run["capacity"])] += length
                else:
                    root_excluded += length
                if int(run["start"]) <= zero_phase <= int(run["end"]):
                    zero_run = run
                writers["runs"].writerow(
                    {
                        "schema_version": SCHEMA,
                        "n": n,
                        "u": u,
                        "z": z,
                        "D": denominator,
                        "run_index": index,
                        **{k: run[k] for k in ("start", "end", "length", "capacity", "target_class")},
                        "cut_ranks_json": json.dumps(run["cut_ranks"], separators=(",", ":")),
                        "lower_masses_json": json.dumps(run["lower_masses"], separators=(",", ":")),
                        "upper_masses_json": json.dumps(run["upper_masses"], separators=(",", ":")),
                    }
                )
            occupied = len(phases)
            missing = denominator - occupied
            zero_mult = len(by_phase.get(zero_phase, ()))
            zero_class = (
                "occupied"
                if zero_mult
                else ("residual" if capacity(zero_phase, width, denominator) else "root_excluded")
            )
            if zero_class == "residual":
                if zero_run is None:
                    raise ArithmeticError(f"missing zero run for {key}")
                zero_capacity = int(zero_run["capacity"])
                lift_aliases = residual_by_capacity[zero_capacity] - 1
                cut_aliases = int(zero_run["length"]) - 1
                writers["aliases"].writerow(
                    {
                        "schema_version": SCHEMA,
                        "n": n,
                        "u": u,
                        "z": z,
                        "D": denominator,
                        "zero_phase": zero_phase,
                        "zero_capacity": zero_capacity,
                        "lift_aliases": lift_aliases,
                        "cut_run_start": zero_run["start"],
                        "cut_run_end": zero_run["end"],
                        "cut_aliases": cut_aliases,
                        "cut_disposition": "TRA-C1A" if cut_aliases else "TRA-C1R",
                    }
                )
            row_out = {
                "schema_version": SCHEMA,
                "n": n,
                "u": u,
                "z": z,
                "D": denominator,
                "prime_status": meta["prime_status"],
                "kappa": meta["kappa"],
                "W": width,
                "expected_profiles": expected_profiles,
                "profiles": len(entries),
                "occupied_phases": occupied,
                "missing_phases": missing,
                "root_excluded_phases": root_excluded,
                "residual_holes": residual,
                "collision_excess": excess,
                "repeated_fibers": repeated,
                "collision_pairs": collision_pairs,
                "max_multiplicity": max_mult,
                "zero_phase": zero_phase,
                "zero_class": zero_class,
                "zero_multiplicity": zero_mult,
                "max_lift": max(value[1] for value in entries),
            }
            writers["rows"].writerow(row_out)
            completed_rows.append(row_out)
            for layer, component, status_value, evidence in (
                ("L0", "row arithmetic/root gate", "complete", "RP0"),
                ("L1", "mass/phase/lift/cut runs", "complete", source_id),
                ("L2", "ideal structural marks", "partial", source_id),
                ("L3", "Hasse transitions", "not_run", ""),
                ("L4", "all rooted rotations", "partial", "existing row-local artifacts"),
                ("L5", "RLL graph", "partial", "existing row-local artifacts"),
                ("L6", "adaptive certificates", "partial", "existing row-local artifacts"),
                ("L7", "three-root synchronization", "not_run", ""),
            ):
                writers["completion"].writerow(
                    {
                        "schema_version": SCHEMA,
                        "n": n,
                        "u": u,
                        "z": z,
                        "layer": layer,
                        "component": component,
                        "status": status_value,
                        "evidence": evidence,
                    }
                )
            for handle in handles.values():
                handle.flush()
            fibers_handle.flush()
            print(
                f"[row] row={key} profiles={len(entries)} occupied={occupied} "
                f"residual={residual} root_excluded={root_excluded}",
                flush=True,
            )
            checkpoint("running", source_id)

        for source in SOURCES:
            source_path = root / source.relative
            source_scanned = source_selected = 0
            current_key: tuple[int, int, int] | None = None
            entries: list[tuple[int, int, int, int]] = []
            rho_cache: dict[tuple[int, int], int] = {}
            with source_path.open(newline="", encoding="utf-8") as handle:
                reader = csv.DictReader(handle)
                for source_line, row in enumerate(reader, 2):
                    source_scanned += 1
                    counters["scanned"] += 1
                    n, u, z = int(row["n"]), int(row["u"]), int(row["z"])
                    if source.select(n, u, z):
                        key = (n, u, z)
                        if current_key is not None and key != current_key:
                            process_row(current_key, source.source_id, entries)
                            entries = []
                        current_key = key
                        meta = metadata.get(key)
                        if meta is None:
                            raise ArithmeticError(f"missing RP0 metadata for {key}")
                        denominator = int(meta["D"])
                        if int(row["denominator"]) != denominator:
                            raise ArithmeticError(f"denominator mismatch for {key}")
                        if source.kind == "ideal":
                            ideal = json.loads(row["ideal"])
                            mass = sum(positive_cell_mass(int(label), u, z) for label in ideal)
                        else:
                            mech = rho_cache.setdefault((u, z), mechanical_rho(u, z))
                            delta = mech - int(row["rho"])
                            mass, remainder = divmod(delta, 4)
                            if remainder or mass < 0:
                                raise ArithmeticError(f"rho-to-mass failure line {source_line}")
                        phase, lift = divmod(mass, denominator)[1], mass // denominator
                        computed = (1 + int(meta["kappa"]) * mass) % denominator
                        source_endpoint = int(row["flat_endpoint"])
                        if computed != source_endpoint or mass > int(meta["W"]):
                            raise ArithmeticError(f"endpoint/mass failure {source.source_id}:{source_line}")
                        profile_index = int(row["profile_index"])
                        entries.append((phase, lift, mass, profile_index))
                        mass_writer.writerow(
                            {
                                "schema_version": SCHEMA,
                                "source_id": source.source_id,
                                "source_line": source_line,
                                "n": n,
                                "u": u,
                                "z": z,
                                "D": denominator,
                                "profile_index": profile_index,
                                "positive_mass": mass,
                                "phase": phase,
                                "lift": lift,
                                "source_endpoint": source_endpoint,
                                "computed_endpoint": computed,
                            }
                        )
                        source_selected += 1
                        counters["profiles"] += 1
                    now = time.monotonic()
                    if counters["scanned"] % 50_000 == 0 or counters["profiles"] % 5_000 == 0:
                        handles["masses"].flush()
                        os.fsync(handles["masses"].fileno())
                        checkpoint("running", source.source_id)
                    if now - last_heartbeat >= 2:
                        last_heartbeat = now
                        print(
                            f"[heartbeat] source={source.source_id} scanned={counters['scanned']} "
                            f"accepted={counters['profiles']} rows={len(completed_rows)} "
                            f"elapsed={now - start_time:.1f}s",
                            flush=True,
                        )
                    if stop["signal"] or now - start_time > args.wall_seconds:
                        checkpoint("partial", source.source_id)
                        raise TimeoutError(stop["signal"] or "wall limit")
            if current_key is not None:
                process_row(current_key, source.source_id, entries)
            writers["sources"].writerow(
                {
                    "schema_version": SCHEMA,
                    "source_id": source.source_id,
                    "path": source.relative,
                    "expected_sha256": source.digest,
                    "actual_sha256": actual_hashes[source.source_id],
                    "status": "pass",
                    "records_scanned": source_scanned,
                    "records_selected": source_selected,
                }
            )
            handles["sources"].flush()

        totals = Counter()
        totals["profiles"] = counters["profiles"]
        totals["rows"] = len(completed_rows)
        totals["sum_d"] = sum(int(row["D"]) for row in completed_rows)
        totals["occupied"] = sum(int(row["occupied_phases"]) for row in completed_rows)
        totals["missing"] = sum(int(row["missing_phases"]) for row in completed_rows)
        totals["root_excluded"] = sum(int(row["root_excluded_phases"]) for row in completed_rows)
        totals["residual"] = sum(int(row["residual_holes"]) for row in completed_rows)
        totals["collision_excess"] = sum(int(row["collision_excess"]) for row in completed_rows)
        totals["repeated_fibers"] = sum(int(row["repeated_fibers"]) for row in completed_rows)
        totals["collision_pairs"] = sum(int(row["collision_pairs"]) for row in completed_rows)
        totals["max_multiplicity"] = max(int(row["max_multiplicity"]) for row in completed_rows)
        totals["zero_root_excluded"] = sum(row["zero_class"] == "root_excluded" for row in completed_rows)
        totals["zero_residual"] = sum(row["zero_class"] == "residual" for row in completed_rows)
        mismatch = {key: [totals[key], value] for key, value in EXPECTED.items() if totals[key] != value}
        if mismatch:
            raise ArithmeticError(f"aggregate mismatch: {mismatch}")
        elapsed = time.monotonic() - start_time
        event = {
            "schema_version": SCHEMA,
            "event": "complete",
            "totals": dict(totals),
            "elapsed_seconds": elapsed,
            "branches": ["TRA-C0E", "TRA-C0D"],
        }
        events_handle.write(json.dumps(event, sort_keys=True) + "\n")
        events_handle.flush()
        alias_rows = [row for row in completed_rows if row["zero_class"] == "residual"]
        summary = (
            "# TRA-C01-01 Operational Summary\n\nStatus: complete\n\n"
            + "\n".join(
                [
                    f"- Profiles: {totals['profiles']:,}",
                    f"- Rows: {totals['rows']}",
                    f"- Occupied phases: {totals['occupied']:,}",
                    f"- Missing phases: {totals['missing']:,}",
                    f"- Root-excluded phases: {totals['root_excluded']:,}",
                    f"- Residual holes: {totals['residual']:,}",
                    f"- Collision excess / pairs: {totals['collision_excess']:,} / {totals['collision_pairs']:,}",
                    f"- Root-allowed zero rows: {len(alias_rows)}",
                    f"- Elapsed seconds: {elapsed:.3f}",
                    "- Static replay: pass (`TRA-C0E`)",
                    "- Upper-layer coverage: incomplete (`TRA-C0D`)",
                ]
            )
            + "\n"
        )
        atomic_write(paths["summary"], summary)
        checkpoint("complete")
        print(f"[complete] profiles={totals['profiles']} rows={totals['rows']} elapsed={elapsed:.1f}s", flush=True)
        return 0
    except Exception as exc:
        failure = {
            "schema_version": SCHEMA,
            "event": "failure",
            "type": type(exc).__name__,
            "message": str(exc),
            "profiles": counters["profiles"],
            "rows_completed": len(completed_rows),
        }
        if "failures_handle" in locals():
            failures_handle.write(json.dumps(failure, sort_keys=True) + "\n")
            failures_handle.flush()
        atomic_write(
            paths["summary"],
            "# TRA-C01-01 Operational Summary\n\n"
            "Status: partial/failed\n\n"
            f"- Type: `{type(exc).__name__}`\n"
            f"- Message: `{exc}`\n"
            f"- Profiles accepted: {counters['profiles']:,}\n"
            f"- Rows completed: {len(completed_rows)}\n",
        )
        atomic_write(paths["checkpoint"], failure)
        print(f"[failure] {type(exc).__name__}: {exc}", flush=True)
        return 2
    finally:
        for handle in handles.values():
            handle.close()
        for name in ("fibers_handle", "events_handle", "failures_handle"):
            if name in locals():
                locals()[name].close()


if __name__ == "__main__":
    raise SystemExit(main())
