#!/usr/bin/env python3
"""Exact support-scale OAC bottom-spectrum and quotient-window map."""

from __future__ import annotations

import argparse
import csv
import hashlib
import heapq
import json
import math
import os
import shlex
import signal
import sys
import time
from dataclasses import dataclass
from decimal import Decimal, localcontext
from pathlib import Path
from typing import TextIO

import gmpy2

SCHEMA_VERSION = "oac-sm1-v1"
ROW_FIELDS = (
    "schema_version",
    "row_index",
    "source",
    "n",
    "u",
    "z",
    "coprime_rank",
    "u_offset",
    "denominator",
    "denominator_bits",
    "primality_code",
    "primality_status",
    "epsilon_decimal",
    "rho_mech",
    "quotient_lower",
    "quotient_upper",
    "window_gap",
    "mu_lower",
    "mu_support",
    "delta_er",
    "delta_gw",
    "disposition",
)


@dataclass(frozen=True)
class Row:
    n: int
    u: int
    z: int
    denominator: int
    coprime_rank: int
    u_offset: int


@dataclass(frozen=True)
class OutputPaths:
    rows: Path
    spectra: Path
    scout: Path
    events: Path
    failures: Path
    checkpoint: Path
    manifest: Path

    def created(self) -> tuple[Path, ...]:
        return (
            self.rows,
            self.spectra,
            self.scout,
            self.events,
            self.failures,
            self.checkpoint,
            self.manifest,
        )


STOP_REQUESTED = False


def request_stop(_signum: int, _frame: object) -> None:
    global STOP_REQUESTED
    STOP_REQUESTED = True


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        rows=prefix.with_name(prefix.name + "-rows.csv"),
        spectra=prefix.with_name(prefix.name + "-spectra.jsonl"),
        scout=prefix.with_name(prefix.name + "-prime-scout.jsonl"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        failures=prefix.with_name(prefix.name + "-failures.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        manifest=prefix.with_name(prefix.name + "-manifest.md"),
    )


def atomic_write(path: Path, payload: dict[str, object] | str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    text = payload if isinstance(payload, str) else json.dumps(payload, indent=2, sort_keys=True) + "\n"
    temporary.write_text(text, encoding="utf-8")
    os.replace(temporary, path)


def append_jsonl(handle: TextIO, payload: dict[str, object], *, durable: bool = True) -> None:
    handle.write(json.dumps(payload, sort_keys=True, separators=(",", ":")) + "\n")
    handle.flush()
    if durable:
        os.fsync(handle.fileno())


def largest_positive_u(z: int) -> int:
    if z < 1:
        raise ValueError("z must be positive")
    guess = max(z + 1, int(z / math.log2(1.5)))
    while (1 << (guess + z)) <= 3**guess:
        guess -= 1
    while (1 << (guess + 1 + z)) > 3 ** (guess + 1):
        guess += 1
    if guess <= z:
        raise ArithmeticError("positive strip has no u above z")
    return guess


def closest_coprime_rows(z: int, count: int) -> tuple[Row, ...]:
    if count < 1:
        raise ValueError("count must be positive")
    maximum = largest_positive_u(z)
    rows: list[Row] = []
    candidate = maximum
    while candidate > z and len(rows) < count:
        if math.gcd(candidate, z) == 1:
            denominator = (1 << (candidate + z)) - 3**candidate
            if denominator > 1:
                rows.append(
                    Row(
                        n=candidate + z,
                        u=candidate,
                        z=z,
                        denominator=denominator,
                        coprime_rank=len(rows),
                        u_offset=maximum - candidate,
                    )
                )
        candidate -= 1
    if len(rows) != count:
        raise ArithmeticError(f"z={z} has only {len(rows)} requested positive coprime rows")
    return tuple(rows)


def bottom_weight(label: int, *, u: int, z: int) -> int:
    if not 1 <= label < z:
        raise ValueError("bottom label must lie in [1,z)")
    tau = (label * u + z - 1) // z
    return (1 << (tau + label - 3)) * 3 ** (u - tau - 1)


def bottom_spectrum(*, u: int, z: int) -> tuple[tuple[int, int], ...]:
    tau = (u + z - 1) // z
    weight = (1 << (tau - 2)) * 3 ** (u - tau - 1)
    values = [(1, weight)]
    previous_tau = tau
    for label in range(2, z):
        tau = (label * u + z - 1) // z
        step = tau - previous_tau
        if step == 1:
            quotient, remainder = divmod(weight, 3)
            weight = quotient * 4
        elif step == 2:
            quotient, remainder = divmod(weight, 9)
            weight = quotient * 8
        else:
            raise ArithmeticError("bottom walk step is outside {1,2}")
        if remainder:
            raise ArithmeticError("bottom recurrence lost integrality")
        values.append((label, weight))
        previous_tau = tau
    if values[-1][1] != bottom_weight(z - 1, u=u, z=z):
        raise ArithmeticError("bottom recurrence failed its terminal closed-form check")
    return tuple(values)


def rho_mechanical(*, u: int, z: int) -> int:
    term = 3 ** (u - 1)
    total = term
    previous_floor = 0
    for phase in range(1, u):
        current_floor = (phase * z) // u
        step = current_floor - previous_floor
        quotient, remainder = divmod(term, 3)
        if remainder:
            raise ArithmeticError("mechanical recurrence lost ternary divisibility")
        term = quotient * (1 << (1 + step))
        total += term
        previous_floor = current_floor
    return total


def quotient_lower_endpoint(*, u: int, denominator: int) -> int:
    lower = max(1 << 71, (3**u - (1 << u) + denominator - 1) // denominator)
    candidate = lower + ((3 - lower) % 4)
    while candidate % 3 == 0:
        candidate += 4
    if candidate < lower or candidate % 4 != 3 or candidate % 3 == 0:
        raise ArithmeticError("quotient lower endpoint failed its exact sieve")
    return candidate


def primality(value: int) -> tuple[int, str]:
    code = int(gmpy2.is_prime(value, 25))
    return code, {0: "composite", 1: "probable_prime", 2: "definite_prime"}[code]


def epsilon_decimal(n: int, u: int) -> str:
    with localcontext() as context:
        context.prec = 60
        value = Decimal(n) - Decimal(u) * (Decimal(3).ln() / Decimal(2).ln())
        return format(value, ".50f")


def spectrum_digest(spectrum: tuple[tuple[int, int], ...]) -> str:
    digest = hashlib.sha256()
    for label, weight in spectrum:
        digest.update(f"{label}:{weight}\n".encode())
    return digest.hexdigest()


def analyze_row(row: Row, *, support_count: int) -> tuple[dict[str, object], dict[str, object]]:
    if row.z - 1 < support_count:
        raise ValueError("row has too few ambient bottom cells")
    spectrum = bottom_spectrum(u=row.u, z=row.z)
    ordered = sorted(spectrum, key=lambda item: (item[1], item[0]))
    selected = heapq.nsmallest(support_count, spectrum, key=lambda item: (item[1], item[0]))
    if selected != ordered[:support_count]:
        raise ArithmeticError("bounded and complete bottom selections disagree")
    lower_count = support_count - 1
    mu_lower = sum(weight for _, weight in selected[:lower_count])
    mu_support = mu_lower + selected[lower_count][1]
    rho_mech = rho_mechanical(u=row.u, z=row.z)
    complement_numerator = rho_mech - (3**row.u - (1 << row.u))
    if complement_numerator < 0 or complement_numerator % 4:
        raise ArithmeticError("mechanical complement identity failed integrality")
    quotient_lower = quotient_lower_endpoint(u=row.u, denominator=row.denominator)
    quotient_upper = rho_mech // row.denominator
    window_gap = quotient_upper - quotient_lower
    delta_er = mu_lower - row.denominator
    delta_gw = None if window_gap < 0 else rho_mech - quotient_lower * row.denominator - 4 * mu_support
    if window_gap < 0:
        disposition = "SM1-N"
    elif delta_gw is not None and delta_gw < 0:
        disposition = "SM1-C"
    elif delta_er >= 0:
        disposition = "SM1-E"
    else:
        disposition = "SM1-X"
    prime_code, prime_status = primality(row.denominator)
    record: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        **row.__dict__,
        "denominator_bits": row.denominator.bit_length(),
        "primality_code": prime_code,
        "primality_status": prime_status,
        "epsilon_decimal": epsilon_decimal(row.n, row.u),
        "rho_mech": rho_mech,
        "quotient_lower": quotient_lower,
        "quotient_upper": quotient_upper,
        "window_gap": window_gap,
        "mu_lower": mu_lower,
        "mu_support": mu_support,
        "delta_er": delta_er,
        "delta_gw": delta_gw,
        "disposition": disposition,
    }
    certificate = {
        "schema_version": SCHEMA_VERSION,
        "n": row.n,
        "u": row.u,
        "z": row.z,
        "support_count": support_count,
        "lightest_labels": [label for label, _ in selected],
        "lightest_weights_sha256": hashlib.sha256(
            "\n".join(str(weight) for _, weight in selected).encode()
        ).hexdigest(),
        "spectrum_sha256": spectrum_digest(spectrum),
        "cutoff_weight": selected[-1][1],
        "next_weight": ordered[support_count][1] if support_count < len(ordered) else None,
        "minimum_weight": selected[0][1],
        "maximum_weight": ordered[-1][1],
    }
    return record, certificate


def _manifest(state: dict[str, object], paths: OutputPaths, *, command: str, log_path: Path) -> str:
    counts = state["disposition_counts"]
    return "\n".join(
        [
            "# OAC Support-Scale Severity Map 01 — Operational Manifest",
            "",
            f"Status: {state['status']}",
            "",
            f"Command: `{command}`",
            "",
            f"Detached session: `{state['session_name']}`",
            "",
            f"Log: `{log_path}`",
            "",
            f"Core: {state['min_z']} <= z <= {state['max_z']}, {state['core_ranks']} closest coprime ranks per z.",
            "",
            f"Prime scout: {state['scout_candidates']} candidates; retained prime-typed rows: {state['prime_rows']}.",
            "",
            f"Exact panel: {state['rows_completed']}/{state['panel_rows']} rows.",
            "",
            f"Dispositions: `{json.dumps(counts, sort_keys=True)}`.",
            "",
            "Artifacts:",
            "",
            f"- rows: `{paths.rows}`",
            f"- spectra: `{paths.spectra}`",
            f"- prime scout: `{paths.scout}`",
            f"- events: `{paths.events}`",
            f"- failures: `{paths.failures}`",
            f"- checkpoint: `{paths.checkpoint}`",
            "",
            "This is an exact finite row computation. Empty quotient windows",
            "are kept distinct from firing structural inequalities, and no",
            "finite pattern is extrapolated.",
            "",
        ]
    )


def run_probe(  # noqa: C901
    *,
    min_z: int,
    max_z: int,
    core_ranks: int,
    support_count: int,
    scout_max_z: int,
    scout_ranks: int,
    scout_ceiling: int,
    prime_target: int,
    wall_seconds: float,
    heartbeat_seconds: float,
    prefix: Path,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO,
) -> dict[str, object]:
    global STOP_REQUESTED
    STOP_REQUESTED = False
    if min_z > max_z or min_z <= support_count or max_z > scout_max_z:
        raise ValueError("invalid core or support domain")
    if min(core_ranks, scout_ranks, scout_ceiling, prime_target) < 1:
        raise ValueError("rank, scout, and prime limits must be positive")
    paths = output_paths(prefix)
    prefix.parent.mkdir(parents=True, exist_ok=True)
    existing = [path for path in paths.created() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite outputs: {existing}")
    state: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running",
        "session_name": session_name,
        "min_z": min_z,
        "max_z": max_z,
        "core_ranks": core_ranks,
        "scout_candidates": 0,
        "prime_rows": 0,
        "panel_rows": 0,
        "rows_completed": 0,
        "disposition_counts": {key: 0 for key in ("SM1-N", "SM1-C", "SM1-E", "SM1-X")},
    }
    started = time.monotonic()
    last_heartbeat = started
    signal.signal(signal.SIGINT, request_stop)
    signal.signal(signal.SIGTERM, request_stop)
    atomic_write(paths.checkpoint, state)
    with (
        paths.rows.open("w", newline="", encoding="utf-8") as rows_handle,
        paths.spectra.open("w", encoding="utf-8") as spectra_handle,
        paths.scout.open("w", encoding="utf-8") as scout_handle,
        paths.events.open("w", encoding="utf-8") as events_handle,
        paths.failures.open("w", encoding="utf-8") as failures_handle,
    ):
        writer = csv.DictWriter(rows_handle, fieldnames=ROW_FIELDS)
        writer.writeheader()
        rows_handle.flush()
        try:
            prime_rows: list[Row] = []
            print(f"[start] core_z=[{min_z},{max_z}] core_ranks={core_ranks}", file=out, flush=True)
            for z in range(min_z, scout_max_z + 1):
                for row in closest_coprime_rows(z, scout_ranks):
                    code, status = primality(row.denominator)
                    state["scout_candidates"] = int(state["scout_candidates"]) + 1
                    append_jsonl(
                        scout_handle,
                        {
                            "schema_version": SCHEMA_VERSION,
                            "n": row.n,
                            "u": row.u,
                            "z": row.z,
                            "coprime_rank": row.coprime_rank,
                            "u_offset": row.u_offset,
                            "denominator_bits": row.denominator.bit_length(),
                            "primality_code": code,
                            "primality_status": status,
                        },
                        durable=False,
                    )
                    if code:
                        prime_rows.append(row)
                        state["prime_rows"] = len(prime_rows)
                        append_jsonl(events_handle, {"event": "prime_typed", **row.__dict__, "status": status})
                    if int(state["scout_candidates"]) % 32 == 0:
                        scout_handle.flush()
                        os.fsync(scout_handle.fileno())
                        atomic_write(paths.checkpoint, state)
                    now = time.monotonic()
                    if now - last_heartbeat >= heartbeat_seconds:
                        print(
                            f"[heartbeat] scout={state['scout_candidates']} prime_typed={len(prime_rows)}",
                            file=out,
                            flush=True,
                        )
                        last_heartbeat = now
                    if len(prime_rows) >= prime_target or int(state["scout_candidates"]) >= scout_ceiling:
                        break
                    if STOP_REQUESTED or now - started >= wall_seconds:
                        break
                if (
                    len(prime_rows) >= prime_target
                    or int(state["scout_candidates"]) >= scout_ceiling
                    or STOP_REQUESTED
                    or time.monotonic() - started >= wall_seconds
                ):
                    break
            scout_handle.flush()
            os.fsync(scout_handle.fileno())

            core = {
                row
                for z in range(min_z, max_z + 1)
                for row in closest_coprime_rows(z, core_ranks)
            }
            selected = sorted(core | set(prime_rows), key=lambda row: (row.z, row.coprime_rank, row.u))
            sources = {
                row: "core+prime" if row in core and row in prime_rows else "core" if row in core else "prime"
                for row in selected
            }
            state["panel_rows"] = len(selected)
            atomic_write(paths.checkpoint, state)
            append_jsonl(
                events_handle,
                {
                    "event": "panel_fixed",
                    "core_rows": len(core),
                    "prime_rows": len(prime_rows),
                    "union_rows": len(selected),
                },
            )

            for row_index, row in enumerate(selected, start=1):
                if STOP_REQUESTED or time.monotonic() - started >= wall_seconds:
                    state["status"] = "partial"
                    break
                record, certificate = analyze_row(row, support_count=support_count)
                record = {"row_index": row_index, "source": sources[row], **record}
                writer.writerow({field: "" if record.get(field) is None else record.get(field) for field in ROW_FIELDS})
                rows_handle.flush()
                os.fsync(rows_handle.fileno())
                append_jsonl(spectra_handle, {"row_index": row_index, **row.__dict__, **certificate})
                counts = state["disposition_counts"]
                if not isinstance(counts, dict):
                    raise ArithmeticError("disposition counter lost its type")
                disposition = str(record["disposition"])
                counts[disposition] = int(counts[disposition]) + 1
                state["rows_completed"] = row_index
                atomic_write(paths.checkpoint, state)
                print(
                    f"[row] {row_index}/{len(selected)} (n,u,z)=({row.n},{row.u},{row.z}) "
                    f"rank={row.coprime_rank} {disposition} prime={record['primality_status']}",
                    file=out,
                    flush=True,
                )
            if state.get("status") == "running":
                state["status"] = "complete"
        except Exception as error:
            state["status"] = "failed"
            state["disposition"] = "SM1-A"
            append_jsonl(failures_handle, {"event": "failure", "type": type(error).__name__, "message": str(error)})
            atomic_write(paths.checkpoint, state)
            atomic_write(paths.manifest, _manifest(state, paths, command=command, log_path=log_path))
            raise
    if state["status"] == "partial":
        state["disposition"] = "SM1-U"
    else:
        nonzero = [key for key, value in state["disposition_counts"].items() if value]
        state["disposition"] = nonzero[0] if len(nonzero) == 1 else "SM1-MIXED"
    state["elapsed_seconds"] = time.monotonic() - started
    atomic_write(paths.checkpoint, state)
    atomic_write(paths.manifest, _manifest(state, paths, command=command, log_path=log_path))
    print(
        f"[complete] status={state['status']} disposition={state['disposition']} "
        f"rows={state['rows_completed']}/{state['panel_rows']} elapsed={state['elapsed_seconds']:.3f}s",
        file=out,
        flush=True,
    )
    return state


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-z", type=int, default=935)
    parser.add_argument("--max-z", type=int, default=950)
    parser.add_argument("--core-ranks", type=int, default=24)
    parser.add_argument("--support-count", type=int, default=934)
    parser.add_argument("--scout-max-z", type=int, default=1200)
    parser.add_argument("--scout-ranks", type=int, default=32)
    parser.add_argument("--scout-ceiling", type=int, default=4096)
    parser.add_argument("--prime-target", type=int, default=3)
    parser.add_argument("--wall-seconds", type=float, default=600.0)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--prefix", type=Path, required=True)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    run_probe(
        min_z=args.min_z,
        max_z=args.max_z,
        core_ranks=args.core_ranks,
        support_count=args.support_count,
        scout_max_z=args.scout_max_z,
        scout_ranks=args.scout_ranks,
        scout_ceiling=args.scout_ceiling,
        prime_target=args.prime_target,
        wall_seconds=args.wall_seconds,
        heartbeat_seconds=args.heartbeat_seconds,
        prefix=args.prefix,
        session_name=args.session_name,
        log_path=args.log_path,
        command=shlex.join(sys.argv),
        out=sys.stdout,
    )


if __name__ == "__main__":
    main()
