#!/usr/bin/env python3
"""Independently verify the SR04 saved-certificate alignment-gap summary.

AUTHORING ONLY at delivery: this file has not been executed or compiled.
The parent researcher owns preregistration and any authorized invocation.

This checker reads the adopted certificate; it performs no trajectory replay,
carrier search, producer import, or network access. Native-prefix validity is
inherited from the adopted, SHA-pinned certificate. This is implementation
verification, not the sole mathematical review of certificate transfer.

Independent arithmetic route:
  rho_U = sum(3**(s-1-r) * 2**position[r] for r in range(s))
  N_low = 3**(u-s)*rho_U + 2**j*(3**(u-s)-2**(u-s))
  N_high = 3**(u-s)*rho_U + sum(
      3**(u-1-t)*2**floor(n*t/u) for t in range(s, u))
  descending bound = (D*m-N_high)/(D*m) for reason 'upper'
  ascending bound = (N_low-D*m)/(D*m) for reason 'lower'

In particular, this does not implement the producer's Q_j calculation and
does not infer an original-prefix correction b from a saved canonical row.

Required summary fields:
  counts: {total: int, reasons: {geometry: int, lower: int, upper: int}}
  min_bounds: {descending: witness, ascending: witness}
  witness: {numerator: str, denominator: str, m: int, j: int, s: int,
            z: int, reason: str, word: str}
Optional min_ties contains complete witness lists for both directions. Its
entries may omit numerator/denominator; when present these are checked too.
Additional summary metadata is allowed and is not used in recomputation.

CLI:
  python quartz4_wave2_verify.py --certificate PATH --summary PATH --output PATH

The independent analysis is limited to 60 seconds, 512 MiB, exactly 16579
saved rows, and 10 MiB of checker artifacts. Progress and atomic partial
checkpoints are saved at records 0, every 512 records, and final record 16579.
For output PATH, these are PATH.with_suffix('.partial.json') and
PATH.with_suffix('.progress.jsonl'). The last complete checkpoint survives
an interrupted computation. Available resource limits supplement bounded
input/domain/output guards; SIGALRM supplements per-record deadline checks.
Writing a small failure receipt after a timeout is cleanup, not analysis.
"""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import io
import json
import os
import signal
import sys
import tempfile
import time
from collections import Counter
from fractions import Fraction
from pathlib import Path
from typing import Any


N = 485
U = 306
EXPECTED_SHA256 = "882654bd950fb558248b582fd7cec50ba8070880620a405355feb75468d76b7f"
EXPECTED_TOTAL = 16579
EXPECTED_REASONS = {"geometry": 11647, "lower": 282, "upper": 4650}
CSV_FIELDS = ("m", "j", "s", "x", "word", "reason", "descent")
DIRECTIONS = ("descending", "ascending")
WITNESS_FIELDS = ("m", "j", "s", "z", "reason", "word")
MAX_SECONDS = 60.0
PROGRESS_RECORDS = 512
MAX_MEMORY_BYTES = 512 * 1024 * 1024
MAX_OUTPUT_BYTES = 10 * 1024 * 1024
MAX_CERTIFICATE_BYTES = 16 * 1024 * 1024
MAX_SUMMARY_BYTES = 4 * 1024 * 1024


class CheckFailure(Exception):
    """An input, arithmetic, or comparison check failed."""


class BudgetExceeded(CheckFailure):
    """A fixed analysis time, record, memory, or output budget was exceeded."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise CheckFailure(message)


def check_time(start: float) -> None:
    if time.monotonic() - start >= MAX_SECONDS:
        raise BudgetExceeded("60-second analysis budget exceeded")


def progress(start: float, message: str) -> None:
    elapsed = time.monotonic() - start
    print(f"[independent-checker {elapsed:.3f}s] {message}", file=sys.stderr, flush=True)


def alarm_handler(_signum: int, _frame: Any) -> None:
    raise BudgetExceeded("60-second wall-time alarm reached")


def install_resource_limits() -> dict[str, Any]:
    """Lower available process limits; bounded logical guards remain active."""
    result: dict[str, Any] = {
        "memory_bytes": MAX_MEMORY_BYTES,
        "artifact_bytes": MAX_OUTPUT_BYTES,
        "logical_guards": "fixed 16579-row domain, capped inputs, aggregate artifact-byte checks",
    }
    try:
        import resource
    except ImportError:
        result["resource_module"] = "unavailable; bounded logical guards apply"
        return result

    for name, budget in (("RLIMIT_AS", MAX_MEMORY_BYTES), ("RLIMIT_FSIZE", MAX_OUTPUT_BYTES)):
        if not hasattr(resource, name):
            result[name] = {"applied": False, "reason": "unavailable"}
            continue
        try:
            limit = getattr(resource, name)
            current_soft, current_hard = resource.getrlimit(limit)
            soft = budget if current_soft == resource.RLIM_INFINITY else min(current_soft, budget)
            hard = budget if current_hard == resource.RLIM_INFINITY else min(current_hard, budget)
            soft = min(soft, hard)
            resource.setrlimit(limit, (soft, hard))
            result[name] = {"applied": True, "soft": soft, "hard": hard}
        except (OSError, ValueError) as error:
            result[name] = {"applied": False, "reason": str(error)}
    return result


class OutputArtifacts:
    """Durable partial/progress output with a shared 10 MiB disk budget."""

    def __init__(self, report_path: Path, checkpoint_path: Path,
                 progress_path: Path, start: float) -> None:
        self.report_path = report_path
        self.checkpoint_path = checkpoint_path
        self.progress_path = progress_path
        self.start = start
        self.paths = (report_path, checkpoint_path, progress_path)

    def validate_paths(self, inputs: tuple[Path, ...]) -> None:
        resolved = [path.resolve() for path in self.paths]
        require(len(set(resolved)) == len(resolved), "checker artifact paths must be distinct")
        require(not (set(resolved) & {path.resolve() for path in inputs}),
                "checker artifacts must not overwrite either input")

    def existing_bytes(self) -> int:
        return sum(path.stat().st_size for path in self.paths if path.exists())

    def check_growth(self, additional: int) -> None:
        # An atomic replacement temporarily coexists with its predecessor.
        # Count that transient file too, rather than only the final footprint.
        if self.existing_bytes() + additional > MAX_OUTPUT_BYTES:
            raise BudgetExceeded("10 MiB aggregate checker-artifact budget exceeded")

    def sync_directory(self, directory: Path) -> None:
        if not hasattr(os, "O_DIRECTORY"):
            return
        descriptor = os.open(directory, os.O_RDONLY | os.O_DIRECTORY)
        try:
            os.fsync(descriptor)
        finally:
            os.close(descriptor)

    def atomic_bytes(self, destination: Path, encoded: bytes) -> None:
        self.check_growth(len(encoded))
        destination.parent.mkdir(parents=True, exist_ok=True)
        temporary: Path | None = None
        try:
            with tempfile.NamedTemporaryFile(
                mode="wb", dir=destination.parent, prefix=destination.name + ".",
                suffix=".tmp", delete=False,
            ) as stream:
                temporary = Path(stream.name)
                stream.write(encoded)
                stream.flush()
                os.fsync(stream.fileno())
            os.replace(temporary, destination)
            temporary = None
            self.sync_directory(destination.parent)
        finally:
            if temporary is not None:
                temporary.unlink(missing_ok=True)

    def initialize_progress(self) -> None:
        # A new invocation starts a fresh log; the checkpoint is replaced
        # atomically when the initial record-zero state is written.
        self.atomic_bytes(self.progress_path, b"")

    def checkpoint(self, total: int, counts: Counter[str],
                   ties: dict[str, list[dict[str, Any]]],
                   certificate_sha256: str | None, stage: str) -> None:
        check_time(self.start)
        minimum_witnesses = {
            direction: min(ties[direction], key=witness_key) if ties[direction] else None
            for direction in DIRECTIONS
        }
        payload = {
            "checker": "quartz4-wave2-independent-numerator-checker-v2",
            "status": "partial",
            "stage": stage,
            "records": total,
            "expected_records": EXPECTED_TOTAL,
            "certificate_sha256": certificate_sha256,
            "expected_certificate_sha256": EXPECTED_SHA256,
            "elapsed_seconds": round(time.monotonic() - self.start, 6),
            "counts": {"total": total,
                       "reasons": {reason: counts[reason] for reason in sorted(EXPECTED_REASONS)}},
            "min_bounds": minimum_witnesses,
            "min_ties": ties,
            "tie_counts": {direction: len(ties[direction]) for direction in DIRECTIONS},
            "verification_boundary": "partial recomputation; primary comparison not yet certified",
        }
        encoded = (json.dumps(payload, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")
        self.atomic_bytes(self.checkpoint_path, encoded)
        compact = {
            "status": "partial", "stage": stage, "records": total,
            "elapsed_seconds": payload["elapsed_seconds"],
            "counts": payload["counts"], "tie_counts": payload["tie_counts"],
            "min_bounds": {
                direction: ({"numerator": witness["numerator"],
                             "denominator": witness["denominator"]} if witness else None)
                for direction, witness in minimum_witnesses.items()
            },
        }
        line = (json.dumps(compact, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")
        self.check_growth(len(line))
        with self.progress_path.open("ab") as stream:
            stream.write(line)
            stream.flush()
            os.fsync(stream.fileno())

    def write_report(self, report: dict[str, Any]) -> None:
        encoded = (json.dumps(report, indent=2, sort_keys=True) + "\n").encode("utf-8")
        self.atomic_bytes(self.report_path, encoded)


def bounded_bytes(path: Path, limit: int, start: float) -> bytes:
    check_time(start)
    require(path.stat().st_size <= limit, f"input exceeds {limit} bytes: {path}")
    chunks: list[bytes] = []
    total = 0
    with path.open("rb") as source:
        while True:
            check_time(start)
            block = source.read(1024 * 1024)
            if not block:
                break
            total += len(block)
            require(total <= limit, f"input grew beyond {limit} bytes: {path}")
            chunks.append(block)
    return b"".join(chunks)


def csv_integer(value: Any, field: str, row_number: int) -> int:
    require(
        isinstance(value, str) and value.isascii() and value.isdecimal(),
        f"row {row_number}: invalid unsigned decimal field {field}",
    )
    return int(value)


def witness_key(witness: dict[str, Any]) -> tuple[Any, ...]:
    return tuple(witness[field] for field in WITNESS_FIELDS)


def exact_witness(bound: Fraction, record: dict[str, Any]) -> dict[str, Any]:
    return {
        "numerator": str(bound.numerator),
        "denominator": str(bound.denominator),
        **record,
    }


def read_witness_key(value: Any, context: str) -> tuple[Any, ...]:
    require(isinstance(value, dict), f"{context}: expected witness object")
    for name in ("m", "j", "s", "z"):
        require(type(value.get(name)) is int, f"{context}: {name} must be an integer")
    for name in ("reason", "word"):
        require(isinstance(value.get(name), str), f"{context}: {name} must be a string")
    return witness_key(value)


def read_fraction(value: Any, context: str) -> Fraction:
    require(isinstance(value, dict), f"{context}: expected fraction object")
    parts: list[int] = []
    for name in ("numerator", "denominator"):
        token = value.get(name)
        require(
            isinstance(token, str) and token.isascii() and token.isdecimal(),
            f"{context}: {name} must be a positive decimal string",
        )
        part = int(token)
        require(part > 0, f"{context}: {name} must be positive")
        parts.append(part)
    return Fraction(parts[0], parts[1])


def recompute(certificate: Path, start: float, artifacts: OutputArtifacts) -> dict[str, Any]:
    counts: Counter[str] = Counter()
    minima: dict[str, Fraction | None] = {direction: None for direction in DIRECTIONS}
    ties: dict[str, list[dict[str, Any]]] = {direction: [] for direction in DIRECTIONS}
    artifacts.checkpoint(0, counts, ties, None, "recompute-start")
    compressed = bounded_bytes(certificate, MAX_CERTIFICATE_BYTES, start)
    digest = hashlib.sha256(compressed).hexdigest()
    require(digest == EXPECTED_SHA256, "certificate SHA256 differs from the adopted input")
    progress(start, f"pinned certificate SHA256 verified; {len(compressed)} compressed bytes")

    powers_two = [1 << exponent for exponent in range(N + 1)]
    powers_three = [3 ** exponent for exponent in range(U + 1)]
    D = powers_two[N] - powers_three[U]
    require(D > 0, "fixed row does not have positive D")

    # This is a suffix table of full-word numerators, independent of j and z.
    caps_suffix = [0] * (U + 1)
    for rank in range(U - 1, -1, -1):
        cap = (N * rank) // U
        caps_suffix[rank] = (
            caps_suffix[rank + 1] + powers_three[U - 1 - rank] * powers_two[cap]
        )

    seen_m: set[int] = set()
    total = 0
    csv.field_size_limit(16384)

    # Parse the exact bytes whose compressed digest was checked, avoiding a
    # second file read that could silently substitute a different certificate.
    with gzip.GzipFile(fileobj=io.BytesIO(compressed), mode="rb") as uncompressed:
        with io.TextIOWrapper(uncompressed, encoding="utf-8", newline="") as text_source:
            reader = csv.DictReader(text_source)
            require(tuple(reader.fieldnames or ()) == CSV_FIELDS, "unexpected certificate CSV header")
            for row_number, row in enumerate(reader, start=1):
                check_time(start)
                if row_number > EXPECTED_TOTAL:
                    raise BudgetExceeded("certificate exceeds the fixed 16579-record domain")
                require(None not in row and all(v is not None for v in row.values()),
                        f"row {row_number}: malformed CSV field count")
                m = csv_integer(row["m"], "m", row_number)
                j = csv_integer(row["j"], "j", row_number)
                s = csv_integer(row["s"], "s", row_number)
                z = csv_integer(row["x"], "x", row_number)
                word = row["word"]
                reason = row["reason"]
                require(m > 0 and z > 0, f"row {row_number}: nonpositive saved state")
                require(m not in seen_m, f"row {row_number}: duplicate saved m={m}")
                seen_m.add(m)
                require(0 <= j <= 129 and 0 <= s <= min(j, U),
                        f"row {row_number}: saved prefix lies outside the adopted horizon")
                require(len(word) == j and set(word) <= {"0", "1"},
                        f"row {row_number}: invalid saved binary word")
                require(reason in EXPECTED_REASONS, f"row {row_number}: unknown reason {reason!r}")
                require(row["descent"] in {"True", "False"},
                        f"row {row_number}: malformed saved descent flag")

                positions = [position for position, bit in enumerate(word) if bit == "1"]
                require(len(positions) == s, f"row {row_number}: word weight differs from saved s")
                rho = sum(
                    powers_three[s - 1 - rank] * powers_two[position]
                    for rank, position in enumerate(positions)
                )
                # An algebraic consistency check of the saved record, not a
                # replay or an independent proof of native parity admissibility.
                require(powers_two[j] * z == powers_three[s] * m + rho,
                        f"row {row_number}: saved affine identity fails")

                counts[reason] += 1
                total = row_number
                if reason in {"upper", "lower"}:
                    remaining = U - s
                    full_prefix_term = powers_three[remaining] * rho
                    N_low = full_prefix_term + powers_two[j] * (
                        powers_three[remaining] - powers_two[remaining]
                    )
                    N_high = full_prefix_term + caps_suffix[s]
                    require(N_low <= N_high,
                            f"row {row_number}: claimed interval failure has empty extrema")
                    denominator = D * m
                    if reason == "upper":
                        direction = "descending"
                        numerator = denominator - N_high
                    else:
                        direction = "ascending"
                        numerator = N_low - denominator
                    require(numerator > 0,
                            f"row {row_number}: {reason} does not produce a strictly positive gap")
                    bound = Fraction(numerator, denominator)
                    record = {"m": m, "j": j, "s": s, "z": z,
                              "reason": reason, "word": word}
                    previous = minima[direction]
                    if previous is None or bound < previous:
                        minima[direction] = bound
                        ties[direction] = [exact_witness(bound, record)]
                    elif bound == previous:
                        ties[direction].append(exact_witness(bound, record))

                if row_number % PROGRESS_RECORDS == 0:
                    artifacts.checkpoint(row_number, counts, ties, digest, "recompute")
                    progress(start, f"processed {row_number}/{EXPECTED_TOTAL} saved records")

    check_time(start)
    require(total == EXPECTED_TOTAL, f"expected 16579 saved records, found {total}")
    require(dict(counts) == EXPECTED_REASONS, "saved reason counts differ from the adopted certificate")
    for direction in DIRECTIONS:
        require(minima[direction] is not None and bool(ties[direction]),
                f"no positive saved interval gap for {direction}")
        ties[direction].sort(key=witness_key)
    artifacts.checkpoint(total, counts, ties, digest, "recompute-complete")
    progress(start, f"processed {total}/{EXPECTED_TOTAL}; independent fraction minima completed")
    return {
        "certificate_sha256": digest,
        "certificate_bytes": len(compressed),
        "counts": {"total": total, "reasons": dict(sorted(counts.items()))},
        "constants": {"n": N, "u": U, "D": str(D)},
        "min_bounds": {direction: ties[direction][0] for direction in DIRECTIONS},
        "min_ties": ties,
        "tie_counts": {direction: len(ties[direction]) for direction in DIRECTIONS},
    }


def compare_summary(summary_path: Path, independent: dict[str, Any], start: float) -> dict[str, Any]:
    # The primary summary is loaded only after independent recomputation.
    encoded = bounded_bytes(summary_path, MAX_SUMMARY_BYTES, start)
    primary = json.loads(encoded.decode("utf-8"))
    require(isinstance(primary, dict), "summary must be a JSON object")
    actual_counts = primary.get("counts")
    require(isinstance(actual_counts, dict), "summary counts must be an object")
    require(type(actual_counts.get("total")) is int, "summary total must be an integer")
    require(isinstance(actual_counts.get("reasons"), dict), "summary reasons must be an object")
    require(all(type(value) is int for value in actual_counts["reasons"].values()),
            "summary reason counts must be integers")
    require(actual_counts["total"] == independent["counts"]["total"], "summary total differs")
    require(actual_counts["reasons"] == independent["counts"]["reasons"], "summary reason counts differ")

    primary_minima = primary.get("min_bounds")
    require(isinstance(primary_minima, dict), "summary min_bounds must be an object")
    full_ties_checked = "min_ties" in primary
    if full_ties_checked:
        require(isinstance(primary["min_ties"], dict), "summary min_ties must be an object")

    for direction in DIRECTIONS:
        check_time(start)
        claimed = primary_minima.get(direction)
        claimed_key = read_witness_key(claimed, f"min_bounds.{direction}")
        claimed_bound = read_fraction(claimed, f"min_bounds.{direction}")
        expected_bound = read_fraction(independent["min_bounds"][direction], f"independent.{direction}")
        expected_keys = {witness_key(item) for item in independent["min_ties"][direction]}
        require(claimed_bound == expected_bound, f"{direction}: primary minimum fraction differs")
        require(claimed_key in expected_keys, f"{direction}: claimed witness is not an exact minimizer")

        if full_ties_checked:
            supplied_ties = primary["min_ties"].get(direction)
            require(isinstance(supplied_ties, list), f"{direction}: min_ties must be a list")
            require(len(supplied_ties) <= EXPECTED_TOTAL, f"{direction}: excessive tie list")
            supplied_keys: set[tuple[Any, ...]] = set()
            for index, item in enumerate(supplied_ties):
                check_time(start)
                context = f"min_ties.{direction}[{index}]"
                key = read_witness_key(item, context)
                require(key not in supplied_keys, f"{context}: duplicate tie witness")
                supplied_keys.add(key)
                if "numerator" in item or "denominator" in item:
                    require(read_fraction(item, context) == expected_bound,
                            f"{context}: wrong fraction for a claimed tie")
                if (index + 1) % PROGRESS_RECORDS == 0:
                    progress(start, f"compared {index + 1} {direction} tie witnesses")
            require(supplied_keys == expected_keys, f"{direction}: complete primary tie set differs")

    progress(start, "primary counts, exact minima, and claimed witnesses agree")
    return {
        "summary_sha256": hashlib.sha256(encoded).hexdigest(),
        "summary_bytes": len(encoded),
        "counts_agree": True,
        "exact_minima_agree": True,
        "claimed_witnesses_are_minimizers": True,
        "complete_tie_sets_checked": full_ties_checked,
        "complete_tie_sets_agree": True if full_ties_checked else None,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate", required=True, type=Path)
    parser.add_argument("--summary", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    start = time.monotonic()
    checkpoint_path = args.output.with_suffix(".partial.json")
    progress_path = args.output.with_suffix(".progress.jsonl")
    artifacts = OutputArtifacts(args.output, checkpoint_path, progress_path, start)
    report: dict[str, Any] = {
        "checker": "quartz4-wave2-independent-numerator-checker-v2",
        "status": "fail",
        "certificate_path": str(args.certificate),
        "summary_path": str(args.summary),
        "partial_checkpoint_path": str(checkpoint_path),
        "progress_log_path": str(progress_path),
        "expected_certificate_sha256": EXPECTED_SHA256,
        "scope": "saved-certificate gap-summary verification; no trajectory replay or carrier search",
        "verification_boundary": "independent implementation check, not sole mathematical acceptance",
        "limits": {"analysis_seconds": MAX_SECONDS, "records": EXPECTED_TOTAL,
                   "progress_record_interval": PROGRESS_RECORDS,
                   "memory_bytes": MAX_MEMORY_BYTES, "output_bytes": MAX_OUTPUT_BYTES,
                   "certificate_input_bytes": MAX_CERTIFICATE_BYTES,
                   "summary_input_bytes": MAX_SUMMARY_BYTES},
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
        artifacts.validate_paths((args.certificate, args.summary))
        artifacts.initialize_progress()
        progress(start, "starting fixed-domain independent numerator recomputation")
        independent = recompute(args.certificate, start, artifacts)
        report["independent"] = independent
        report["comparison"] = compare_summary(args.summary, independent, start)
        check_time(start)
        report["status"] = "pass"
        exit_code = 0
    except (BudgetExceeded, MemoryError) as error:
        report["error"] = {"type": type(error).__name__, "message": str(error)}
        exit_code = 124
    except (CheckFailure, OSError, EOFError, UnicodeError, ValueError,
            RecursionError, csv.Error) as error:
        report["error"] = {"type": type(error).__name__, "message": str(error)}
        exit_code = 2
    finally:
        if timer_installed:
            signal.setitimer(signal.ITIMER_REAL, 0)
            signal.signal(signal.SIGALRM, old_handler)
        report["analysis_elapsed_seconds"] = round(time.monotonic() - start, 6)

    try:
        artifacts.validate_paths((args.certificate, args.summary))
        artifacts.write_report(report)
    except (CheckFailure, OSError, MemoryError) as error:
        print(f"cannot write checker receipt: {error}", file=sys.stderr, flush=True)
        return 2
    print(f"{report['status']}: independent checker receipt written to {args.output}", flush=True)
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
