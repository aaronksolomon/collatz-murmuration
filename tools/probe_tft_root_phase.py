#!/usr/bin/env python3
"""Build the exact TFT-R6 root-phase family atlas through a fixed scale."""

from __future__ import annotations

import argparse
import csv
import json
import math
import os
import shlex
import shutil
import signal
import sys
import time
from contextlib import ExitStack
from dataclasses import dataclass
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_ia11_endpoint_audit import inverse_knight_unit
from tools.probe_ia142_nd0 import positive_cell_mass
from tools.probe_tft1_edge import frobenius_cells

SCHEMA_VERSION = "tft-rp0-v1"
DETERMINISTIC_BASES_64 = (2, 325, 9_375, 28_178, 450_775, 9_780_504, 1_795_265_022)
SPRP16_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53)

ROW_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "denominator",
    "denominator_bits",
    "frobenius_cells",
    "legal_ideals",
    "root_width",
    "width_over_denominator",
    "allowed_phase_count",
    "excluded_family_count",
    "excluded_fraction",
    "kappa",
    "zero_phase",
    "zero_root_reject",
    "zero_left_margin",
    "zero_right_margin",
    "prime_status",
    "composite_witness",
    "neutral_descent_eligible_in_excluded_family",
)
FAMILY_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "denominator",
    "phase_first",
    "phase_last",
    "family_size",
    "endpoint_first",
    "endpoint_last",
    "endpoint_step",
    "contains_zero",
    "neutral_descent_eligible",
)
CANDIDATE_FIELDS = ROW_FIELDS
N_FIELDS = (
    "schema_version",
    "n",
    "rows",
    "zero_root_reject_rows",
    "certified_prime_rows",
    "certified_prime_zero_reject_rows",
    "sprp16_candidate_rows",
    "sprp16_candidate_zero_reject_rows",
    "minimum_width_ratio",
    "maximum_width_ratio",
)
TRANSITION_FIELDS = (
    "schema_version",
    "transition_index",
    "previous_row_index",
    "previous_n",
    "previous_u",
    "previous_prime_status",
    "previous_zero_root_reject",
    "current_row_index",
    "current_n",
    "current_u",
    "current_prime_status",
    "current_zero_root_reject",
)


@dataclass(frozen=True)
class OutputPaths:
    rows: Path
    families: Path
    candidates: Path
    n_summary: Path
    transitions: Path
    events: Path
    failures: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return (
            self.rows,
            self.families,
            self.candidates,
            self.n_summary,
            self.transitions,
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
    """A signal or preregistered resource ceiling stopped the atlas."""


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        rows=prefix.with_name(prefix.name + "-rows.csv"),
        families=prefix.with_name(prefix.name + "-families.csv"),
        candidates=prefix.with_name(prefix.name + "-candidates.csv"),
        n_summary=prefix.with_name(prefix.name + "-n-summary.csv"),
        transitions=prefix.with_name(prefix.name + "-transitions.csv"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        failures=prefix.with_name(prefix.name + "-failures.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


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


def _small_primes(limit: int) -> tuple[int, ...]:
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for value in range(2, math.isqrt(limit) + 1):
        if sieve[value]:
            sieve[value * value : limit + 1 : value] = b"\x00" * (((limit - value * value) // value) + 1)
    return tuple(index for index, keep in enumerate(sieve) if keep)


def _strong_probable_prime(value: int, base: int) -> bool:
    if value % base == 0:
        return value == base
    odd_part = value - 1
    powers_two = 0
    while odd_part % 2 == 0:
        powers_two += 1
        odd_part //= 2
    residue = pow(base, odd_part, value)
    if residue in (1, value - 1):
        return True
    for _ in range(powers_two - 1):
        residue = residue * residue % value
        if residue == value - 1:
            return True
    return False


def prime_status(value: int, trial_primes: tuple[int, ...]) -> tuple[str, int | str]:
    """Return exact small-prime/composite typing and explicit SPRP typing."""
    for prime in trial_primes:
        if value == prime:
            return "certified_prime", ""
        if value % prime == 0:
            return "composite_small_factor", prime
    bases = DETERMINISTIC_BASES_64 if value < 2**64 else SPRP16_BASES
    for base in bases:
        if not _strong_probable_prime(value, base % value):
            return "composite_mr_witness", base
    return ("certified_prime", "") if value < 2**64 else ("sprp16_candidate", "")


def root_width(n: int, u: int, powers_three: list[int]) -> tuple[int, int]:
    z = n - u
    rho_mechanical = sum((1 << (t + (t * z) // u)) * powers_three[u - 1 - t] for t in range(u))
    difference = rho_mechanical - (powers_three[u] - (1 << u))
    if difference < 0 or difference % 4:
        raise ArithmeticError("TFT-R6 root-width numerator is not nonnegative and divisible by four")
    return difference // 4, rho_mechanical


def _ratio(numerator: int, denominator: int) -> str:
    return format(numerator / denominator, ".17g")


def _summary_text(state: dict[str, object], paths: OutputPaths, command: str) -> str:
    lines = [
        "# TFT-RP0 Root-Phase Family Atlas 01 — Operational Manifest",
        "",
        f"Status: {state['status']}",
        "",
        f"Disposition: `{state['panel_disposition']}`",
        "",
        f"Command: `{command}`",
        "",
        f"Domain: all coprime positive rows with {state['minimum_n']} <= n <= {state['maximum_n']}.",
        "",
        f"Rows: {state['rows']}; nonempty root-excluded families: {state['nonempty_families']}.",
        "",
        f"Certified primes: {state['certified_primes']}; SPRP16 candidates: {state['sprp16_candidates']}.",
        "",
        f"High-panel prime-typed rows: {state['high_prime_typed_rows']}; zero rejects: {state['high_zero_rejects']}; "
        f"zero nonrejects: {state['high_zero_nonrejects']}.",
        "",
        "## Artifacts",
        "",
        *[f"- `{path}`" for path in paths.all_paths() if path != paths.summary],
        "",
        "Large SPRP16 survivors are candidates, not proved primes. Root-family arithmetic is exact on every row.",
        "",
    ]
    return "\n".join(lines)


def run_probe(  # noqa: C901, PLR0913, PLR0915
    *,
    minimum_n: int,
    maximum_n: int,
    high_minimum_n: int,
    output_prefix: Path,
    trial_limit: int,
    checkpoint_interval: int,
    heartbeat_seconds: float,
    wall_seconds: float,
    output_gib: float,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO = sys.stdout,
    deferred_stop: DeferredStop | None = None,
) -> dict[str, object]:
    if not 5 <= minimum_n <= maximum_n or not minimum_n <= high_minimum_n <= maximum_n:
        raise ValueError("invalid atlas or high-panel bounds")
    paths = output_paths(output_prefix)
    existing = [path for path in paths.all_paths() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite probe outputs: {existing}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    trial_primes = _small_primes(trial_limit)
    powers_three = [1]
    for _ in range(maximum_n):
        powers_three.append(3 * powers_three[-1])

    start = time.monotonic()
    last_report = start
    opened: list[TextIO] = []
    counters: dict[str, object] = {"status": "running", "stage": "initializing", "accepted": 0}

    def progress(stage: str, accepted: int, total: int | None = None, *, force: bool = False) -> None:
        nonlocal last_report
        now = time.monotonic()
        counters.update({"stage": stage, "accepted": accepted, "total": total})
        if deferred_stop is not None and deferred_stop.signal_name is not None:
            raise ProbeStopped(f"received {deferred_stop.signal_name}")
        if now - start > wall_seconds:
            raise ProbeStopped("wall ceiling reached")
        due = force or accepted % checkpoint_interval == 0 or now - last_report >= heartbeat_seconds
        if not due:
            return
        _flush(tuple(opened))
        output_bytes = sum(path.stat().st_size for path in paths.streams() if path.exists())
        free_bytes = shutil.disk_usage(output_prefix.parent).free
        counters.update(
            {"elapsed_seconds": round(now - start, 6), "output_bytes": output_bytes, "free_bytes": free_bytes}
        )
        _write_atomic(paths.checkpoint, counters)
        total_text = "?" if total is None else str(total)
        print(
            f"[heartbeat] stage={stage} accepted={accepted}/{total_text} "
            f"elapsed={now - start:.1f}s output_mib={output_bytes / 2**20:.1f}",
            file=out,
            flush=True,
        )
        last_report = now
        if output_bytes > output_gib * 2**30 or free_bytes < 2**30:
            raise ProbeStopped("output or free-space ceiling reached")

    with ExitStack() as stack:
        handles = {path: stack.enter_context(path.open("x", newline="", encoding="utf-8")) for path in paths.streams()}
        opened.extend(handles.values())
        writers = {
            "rows": csv.DictWriter(handles[paths.rows], fieldnames=ROW_FIELDS),
            "families": csv.DictWriter(handles[paths.families], fieldnames=FAMILY_FIELDS),
            "candidates": csv.DictWriter(handles[paths.candidates], fieldnames=CANDIDATE_FIELDS),
            "n_summary": csv.DictWriter(handles[paths.n_summary], fieldnames=N_FIELDS),
            "transitions": csv.DictWriter(handles[paths.transitions], fieldnames=TRANSITION_FIELDS),
        }
        for writer in writers.values():
            writer.writeheader()
        _jsonl(
            handles[paths.events],
            {
                "event": "start",
                "schema_version": SCHEMA_VERSION,
                "minimum_n": minimum_n,
                "maximum_n": maximum_n,
                "high_minimum_n": high_minimum_n,
                "trial_limit": trial_limit,
                "deterministic_bases_64": DETERMINISTIC_BASES_64,
                "sprp16_bases": SPRP16_BASES,
                "session_name": session_name,
                "log_path": str(log_path),
                "command": command,
            },
            durable=True,
        )

        row_count = 0
        family_count = 0
        certified_primes = 0
        sprp_candidates = 0
        high_prime_rows = 0
        high_rejects = 0
        high_nonrejects = 0
        transition_count = 0
        previous_high: dict[str, object] | None = None
        calibrations: dict[tuple[int, int], tuple[int, bool]] = {}

        for n in range(minimum_n, maximum_n + 1):
            n_rows = 0
            n_rejects = 0
            n_certified = 0
            n_certified_rejects = 0
            n_candidates = 0
            n_candidate_rejects = 0
            ratios: list[float] = []
            for u in range(n // 2 + 1, n):
                z = n - u
                if math.gcd(u, z) != 1:
                    continue
                denominator = (1 << n) - powers_three[u]
                if denominator <= 1:
                    continue
                row_count += 1
                n_rows += 1
                width, _ = root_width(n, u, powers_three)
                if n <= 40:
                    direct = sum(positive_cell_mass(label, u=u, z=z) for label in frobenius_cells(u, z))
                    if direct != width:
                        raise ArithmeticError("direct cell sum disagrees with TFT-R6 root width")
                cells = (u - 1) * (z - 1) // 2
                alpha = inverse_knight_unit(u, z, denominator)
                kappa = 24 * (alpha - 1) * pow(2, -n, denominator) % denominator
                if math.gcd(kappa, denominator) != 1:
                    raise ArithmeticError("root-family multiplier is not a unit")
                zero_phase = (-pow(kappa, -1, denominator)) % denominator
                if (1 + kappa * zero_phase) % denominator:
                    raise ArithmeticError("zero phase failed endpoint replay")
                allowed = min(denominator, width + 1)
                excluded = denominator - allowed
                zero_reject = zero_phase > width
                if zero_reject and excluded == 0:
                    raise ArithmeticError("zero rejected despite empty root family")
                status, witness = prime_status(denominator, trial_primes)
                if status == "certified_prime":
                    certified_primes += 1
                    n_certified += 1
                elif status == "sprp16_candidate":
                    sprp_candidates += 1
                    n_candidates += 1
                ratio = width / denominator
                ratios.append(ratio)
                if zero_reject:
                    n_rejects += 1
                    if status == "certified_prime":
                        n_certified_rejects += 1
                    elif status == "sprp16_candidate":
                        n_candidate_rejects += 1
                record: dict[str, object] = {
                    "schema_version": SCHEMA_VERSION,
                    "row_index": row_count,
                    "n": n,
                    "u": u,
                    "z": z,
                    "denominator": denominator,
                    "denominator_bits": denominator.bit_length(),
                    "frobenius_cells": cells,
                    "legal_ideals": math.comb(n, u) // n,
                    "root_width": width,
                    "width_over_denominator": _ratio(width, denominator),
                    "allowed_phase_count": allowed,
                    "excluded_family_count": excluded,
                    "excluded_fraction": _ratio(excluded, denominator),
                    "kappa": kappa,
                    "zero_phase": zero_phase,
                    "zero_root_reject": int(zero_reject),
                    "zero_left_margin": zero_phase - width if zero_reject else "",
                    "zero_right_margin": denominator - zero_phase if zero_reject else "",
                    "prime_status": status,
                    "composite_witness": witness,
                    "neutral_descent_eligible_in_excluded_family": 0,
                }
                writers["rows"].writerow(record)
                if excluded:
                    family_count += 1
                    writers["families"].writerow(
                        {
                            "schema_version": SCHEMA_VERSION,
                            "row_index": row_count,
                            "n": n,
                            "u": u,
                            "z": z,
                            "denominator": denominator,
                            "phase_first": width + 1,
                            "phase_last": denominator - 1,
                            "family_size": excluded,
                            "endpoint_first": (1 + kappa * (width + 1)) % denominator,
                            "endpoint_last": (1 - kappa) % denominator,
                            "endpoint_step": kappa,
                            "contains_zero": int(zero_reject),
                            "neutral_descent_eligible": 0,
                        }
                    )
                if status in {"certified_prime", "sprp16_candidate"}:
                    writers["candidates"].writerow(record)
                    if n >= high_minimum_n:
                        high_prime_rows += 1
                        high_rejects += int(zero_reject)
                        high_nonrejects += int(not zero_reject)
                        current = record
                        if (
                            previous_high is not None
                            and previous_high["zero_root_reject"] != current["zero_root_reject"]
                        ):
                            transition_count += 1
                            writers["transitions"].writerow(
                                {
                                    "schema_version": SCHEMA_VERSION,
                                    "transition_index": transition_count,
                                    "previous_row_index": previous_high["row_index"],
                                    "previous_n": previous_high["n"],
                                    "previous_u": previous_high["u"],
                                    "previous_prime_status": previous_high["prime_status"],
                                    "previous_zero_root_reject": previous_high["zero_root_reject"],
                                    "current_row_index": current["row_index"],
                                    "current_n": current["n"],
                                    "current_u": current["u"],
                                    "current_prime_status": current["prime_status"],
                                    "current_zero_root_reject": current["zero_root_reject"],
                                }
                            )
                        previous_high = current
                if (n, u) in {(22, 13), (27, 14)}:
                    calibrations[(n, u)] = (width, zero_reject)
                progress("rows", row_count, None)
            if n_rows:
                writers["n_summary"].writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "n": n,
                        "rows": n_rows,
                        "zero_root_reject_rows": n_rejects,
                        "certified_prime_rows": n_certified,
                        "certified_prime_zero_reject_rows": n_certified_rejects,
                        "sprp16_candidate_rows": n_candidates,
                        "sprp16_candidate_zero_reject_rows": n_candidate_rejects,
                        "minimum_width_ratio": format(min(ratios), ".17g"),
                        "maximum_width_ratio": format(max(ratios), ".17g"),
                    }
                )
        expected_calibrations = {(22, 13): (1_649_727, False), (27, 14): (31_964_205, True)}
        if minimum_n <= 22 and maximum_n >= 27 and calibrations != expected_calibrations:
            raise ArithmeticError("known TFT-1E root calibrations failed")
        progress("rows", row_count, row_count, force=True)

        replay_rows = 0
        replay_families = 0
        replay_candidates = 0
        with paths.rows.open(newline="", encoding="utf-8") as handle:
            for record in csv.DictReader(handle):
                replay_rows += 1
                denominator = int(record["denominator"])
                width = int(record["root_width"])
                excluded = denominator - min(denominator, width + 1)
                zero_reject = int(record["zero_phase"]) > width
                if (
                    int(record["excluded_family_count"]) != excluded
                    or int(record["zero_root_reject"]) != int(zero_reject)
                    or int(record["neutral_descent_eligible_in_excluded_family"]) != 0
                ):
                    raise ArithmeticError("streamed row replay failed")
                replay_families += int(excluded > 0)
                replay_candidates += record["prime_status"] in {"certified_prime", "sprp16_candidate"}
                progress("replay", replay_rows, row_count)
        if (
            replay_rows != row_count
            or replay_families != family_count
            or replay_candidates != certified_primes + sprp_candidates
        ):
            raise ArithmeticError("streamed atlas counters failed replay")

        if high_prime_rows == 0:
            disposition = "TFT-RP0V"
        elif high_rejects == high_prime_rows:
            disposition = "TFT-RP0E"
        elif high_rejects == 0:
            disposition = "TFT-RP0N"
        else:
            disposition = "TFT-RP0M"
        elapsed = time.monotonic() - start
        state: dict[str, object] = {
            "schema_version": SCHEMA_VERSION,
            "status": "complete",
            "panel_disposition": disposition,
            "minimum_n": minimum_n,
            "maximum_n": maximum_n,
            "high_minimum_n": high_minimum_n,
            "rows": row_count,
            "nonempty_families": family_count,
            "certified_primes": certified_primes,
            "sprp16_candidates": sprp_candidates,
            "high_prime_typed_rows": high_prime_rows,
            "high_zero_rejects": high_rejects,
            "high_zero_nonrejects": high_nonrejects,
            "high_transitions": transition_count,
            "elapsed_seconds": round(elapsed, 6),
        }
        _jsonl(
            handles[paths.events],
            {"event": "complete", "panel_disposition": disposition, "elapsed_seconds": round(elapsed, 6)},
            durable=True,
        )
        _flush(tuple(opened))
        _write_atomic(paths.checkpoint, state)
        _write_atomic(paths.summary, _summary_text(state, paths, command))
        print(
            f"[complete] disposition={disposition} rows={row_count} "
            f"prime_typed={certified_primes + sprp_candidates} elapsed={elapsed:.1f}s",
            file=out,
            flush=True,
        )
        return state


def _record_failure(prefix: Path, error: BaseException, command: str) -> None:
    paths = output_paths(prefix)
    record = {
        "schema_version": SCHEMA_VERSION,
        "event": "failure",
        "disposition": "TFT-RP0A",
        "error_type": type(error).__name__,
        "error": str(error),
        "command": command,
    }
    paths.failures.parent.mkdir(parents=True, exist_ok=True)
    with paths.failures.open("a", encoding="utf-8") as handle:
        _jsonl(handle, record, durable=True)
    _write_atomic(paths.checkpoint, {"status": "incomplete", **record})
    if not paths.summary.exists():
        _write_atomic(
            paths.summary,
            "# TFT-RP0 Root-Phase Family Atlas 01 — Operational Manifest\n\n"
            "Status: incomplete\n\nDisposition: `TFT-RP0A`\n\n"
            f"Failure: `{type(error).__name__}: {error}`\n",
        )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--minimum-n", type=int, default=5)
    parser.add_argument("--maximum-n", type=int, default=1_000)
    parser.add_argument("--high-minimum-n", type=int, default=100)
    parser.add_argument("--trial-limit", type=int, default=10_000)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-interval", type=int, default=100)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--wall-seconds", type=float, default=1_800.0)
    parser.add_argument("--output-gib", type=float, default=1.0)
    parser.add_argument("--session-name", default="tft_rp0_01")
    parser.add_argument("--log-path", type=Path, required=True)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    command = shlex.join(sys.argv)
    deferred = DeferredStop()
    previous = {signum: signal.signal(signum, deferred.request) for signum in (signal.SIGINT, signal.SIGTERM)}
    try:
        run_probe(
            minimum_n=args.minimum_n,
            maximum_n=args.maximum_n,
            high_minimum_n=args.high_minimum_n,
            output_prefix=args.output_prefix,
            trial_limit=args.trial_limit,
            checkpoint_interval=args.checkpoint_interval,
            heartbeat_seconds=args.heartbeat_seconds,
            wall_seconds=args.wall_seconds,
            output_gib=args.output_gib,
            session_name=args.session_name,
            log_path=args.log_path,
            command=command,
            deferred_stop=deferred,
        )
    except BaseException as error:
        _record_failure(args.output_prefix, error, command)
        print(f"[failed] disposition=TFT-RP0A error={type(error).__name__}: {error}", flush=True)
        return 1
    finally:
        for signum, handler in previous.items():
            signal.signal(signum, handler)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
