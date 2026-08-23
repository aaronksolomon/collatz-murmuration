#!/usr/bin/env python3
"""Build the exact Phase-01 EIS cyclic multiscale necklace atlas."""

from __future__ import annotations

import argparse
import csv
import json
import math
import signal
import sys
import time
from collections import Counter
from dataclasses import dataclass
from itertools import combinations
from pathlib import Path
from typing import Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_eis_critical_types import (
    DEFAULT_ROWS,
    canonical_rotation,
    critical_type,
    numerator_from_positions,
    parse_rows,
    row_parameters,
    satisfies_probe_hypotheses,
    word_from_positions,
)

SCHEMA_VERSION = 1

ROW_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "D",
    "total_words",
    "pass1_words",
    "pass2_words",
    "necklace_count",
    "expected_necklaces",
    "critical_type_count",
    "zero_count",
    "distinct_full_D_fibers",
    "max_full_D_fiber",
    "prior_crosscheck",
    "status",
    "elapsed_seconds",
)
DIVISOR_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "D",
    "M",
    "rooted_divisible_count",
    "necklace_divisible_count",
    "rooted_fraction",
)


@dataclass(frozen=True)
class OutputPaths:
    necklaces: Path
    fiber_max: Path
    zero: Path
    divisors: Path
    rows: Path
    events: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return (
            self.necklaces,
            self.fiber_max,
            self.zero,
            self.divisors,
            self.rows,
            self.events,
        )

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


def output_paths(prefix: Path) -> OutputPaths:
    """Return durable output paths for an atlas prefix."""
    return OutputPaths(
        necklaces=prefix.with_name(prefix.name + "-necklaces.jsonl"),
        fiber_max=prefix.with_name(prefix.name + "-fiber-max.jsonl"),
        zero=prefix.with_name(prefix.name + "-zero.jsonl"),
        divisors=prefix.with_name(prefix.name + "-divisors.csv"),
        rows=prefix.with_name(prefix.name + "-rows.csv"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def positive_divisors(value: int) -> tuple[int, ...]:
    """Return the positive divisors of ``value`` in increasing order."""
    if value <= 0:
        raise ValueError("value must be positive")
    lower: list[int] = []
    upper: list[int] = []
    candidate = 1
    while candidate * candidate <= value:
        if value % candidate == 0:
            lower.append(candidate)
            if candidate * candidate != value:
                upper.append(value // candidate)
        candidate += 1
    return tuple(lower + list(reversed(upper)))


def numerator_from_word(word: str) -> int:
    """Return the exact Collatz numerator of a binary word."""
    positions = tuple(index for index, bit in enumerate(word) if bit == "1")
    return numerator_from_positions(positions, len(positions))


def root_record(word: str, determinant: int, threshold: int) -> dict[str, object]:
    """Return the compact exact rooted decoder record used by the atlas."""
    n = len(word)
    positions = tuple(index for index, bit in enumerate(word) if bit == "1")
    u = len(positions)
    numerator = numerator_from_positions(positions, u)
    sigma, k, prefix_weight = critical_type(positions, n, threshold)
    suffix_weight = u - prefix_weight
    prefix = word[:k]
    suffix = word[k:]
    prefix_numerator = numerator_from_word(prefix)
    suffix_numerator = numerator_from_word(suffix)
    prefix_residue = pow(3, suffix_weight, determinant) * prefix_numerator % determinant
    suffix_residue = -pow(2, k, determinant) * suffix_numerator % determinant
    return {
        "rho": numerator,
        "residue": numerator % determinant,
        "sigma": sigma,
        "k": k,
        "A": prefix_weight,
        "pre_res": prefix_residue,
        "suf_res": suffix_residue,
    }


def _write_json_line(handle: TextIO, payload: dict[str, object]) -> None:
    handle.write(json.dumps(payload, separators=(",", ":"), sort_keys=True) + "\n")


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _event(handle: TextIO, event: str, **payload: object) -> None:
    _write_json_line(handle, {"event": event, "time": time.time(), **payload})
    handle.flush()


def _checkpoint(
    path: Path,
    *,
    status: str,
    rows: Sequence[tuple[int, int]],
    completed_rows: int,
    total_pass1_words: int,
    total_pass2_words: int,
    total_necklaces: int,
    total_zero: int,
    current: dict[str, object] | None,
    command: str,
    session_name: str,
) -> None:
    _write_json_atomic(
        path,
        {
            "schema_version": SCHEMA_VERSION,
            "status": status,
            "rows": [list(row) for row in rows],
            "completed_rows": completed_rows,
            "total_pass1_words": total_pass1_words,
            "total_pass2_words": total_pass2_words,
            "total_necklaces": total_necklaces,
            "total_zero": total_zero,
            "current": current,
            "command": command,
            "session_name": session_name,
            "updated_at": time.time(),
        },
    )


def load_prior_rows(path: Path | None) -> dict[tuple[int, int], dict[str, int]]:
    """Load the retained critical-census row totals used for cross-checking."""
    if path is None:
        return {}
    rows: dict[tuple[int, int], dict[str, int]] = {}
    with path.open(newline="", encoding="utf-8") as handle:
        for record in csv.DictReader(handle):
            key = (int(record["n"]), int(record["u"]))
            rows[key] = {
                "total_words": int(record["total_words"]),
                "critical_type_count": int(record["observed_type_count"]),
                "zero_count": int(record["zero_count"]),
            }
    return rows


def _summary_text(
    *,
    status: str,
    rows: Sequence[tuple[int, int]],
    completed_rows: int,
    total_pass1_words: int,
    total_pass2_words: int,
    total_necklaces: int,
    total_zero: int,
    command: str,
    session_name: str,
    prior_rows: Path | None,
    paths: OutputPaths,
) -> str:
    domain = ", ".join(f"({n},{u})" for n, u in rows)
    log_path = paths.summary.with_name(paths.summary.name.removesuffix("-summary.md") + ".log")
    return f"""# EIS Cyclic Multiscale Atlas 01 Operational Manifest

Status: {status}

- Exact rows $(n,u)$: {domain}
- Completed rows: {completed_rows} / {len(rows)}
- First-pass rooted words: {total_pass1_words}
- Reconstructed orbit words: {total_pass2_words}
- Serialized primitive necklaces: {total_necklaces}
- Full-$D$ zero roots: {total_zero}
- Prior row cross-check: `{prior_rows}`
- Session: `{session_name}`
- Command: `{command}`
- Log: `{log_path}`
- Status checks: `screen -ls`; `tail -n 30 {log_path}`
- Necklace records: `{paths.necklaces}`
- Fiber-maximum stream: `{paths.fiber_max}`
- Zero-witness stream: `{paths.zero}`
- Divisor records: `{paths.divisors}`
- Row records: `{paths.rows}`
- Event stream: `{paths.events}`
- Terminal checkpoint: `{paths.checkpoint}`

This is an exact finite Phase-01 baseline. It has no asymptotic, empirical-
result, or theorem status.
"""


def _validate_prior(
    prior: dict[tuple[int, int], dict[str, int]],
    row: tuple[int, int],
    *,
    total_words: int,
    critical_type_count: int,
    zero_count: int,
) -> str:
    if not prior:
        return "not_requested"
    if row not in prior:
        raise ArithmeticError(f"prior cross-check row is missing: {row}")
    expected = prior[row]
    observed = {
        "total_words": total_words,
        "critical_type_count": critical_type_count,
        "zero_count": zero_count,
    }
    if expected != observed:
        raise ArithmeticError(f"prior cross-check mismatch for {row}: {expected} != {observed}")
    return "passed"


def run_probe(  # noqa: C901, PLR0915 - one orchestration owns durable state
    *,
    rows: Sequence[tuple[int, int]],
    output_prefix: Path,
    checkpoint_words: int,
    heartbeat_seconds: float,
    session_name: str,
    command: str,
    prior_rows_path: Path | None = None,
    out: TextIO = sys.stdout,
    enforce_hypotheses: bool = True,
) -> dict[str, object]:
    """Enumerate and stream the exact cyclic multiscale atlas."""
    if checkpoint_words <= 0 or heartbeat_seconds <= 0:
        raise ValueError("checkpoint_words and heartbeat_seconds must be positive")
    normalized_rows = tuple((int(n), int(u)) for n, u in rows)
    if not normalized_rows:
        raise ValueError("at least one row is required")
    if enforce_hypotheses:
        rejected = [row for row in normalized_rows if not satisfies_probe_hypotheses(*row)]
        if rejected:
            raise ValueError(f"rows fail the exact probe hypotheses: {rejected}")

    paths = output_paths(output_prefix)
    existing = [path for path in paths.all_paths() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite existing output: {existing[0]}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    prior = load_prior_rows(prior_rows_path)

    completed_rows = 0
    total_pass1_words = 0
    total_pass2_words = 0
    total_necklaces = 0
    total_zero = 0
    current: dict[str, object] | None = None
    status = "running"
    started = time.monotonic()

    with (
        paths.necklaces.open("x", encoding="utf-8") as necklace_handle,
        paths.fiber_max.open("x", encoding="utf-8") as fiber_handle,
        paths.zero.open("x", encoding="utf-8") as zero_handle,
        paths.divisors.open("x", newline="", encoding="utf-8") as divisor_handle,
        paths.rows.open("x", newline="", encoding="utf-8") as row_handle,
        paths.events.open("x", encoding="utf-8") as event_handle,
    ):
        divisor_writer = csv.DictWriter(divisor_handle, fieldnames=DIVISOR_FIELDS)
        row_writer = csv.DictWriter(row_handle, fieldnames=ROW_FIELDS)
        divisor_writer.writeheader()
        row_writer.writeheader()
        divisor_handle.flush()
        row_handle.flush()
        _event(event_handle, "start", rows=normalized_rows, command=command, session_name=session_name)
        _checkpoint(
            paths.checkpoint,
            status=status,
            rows=normalized_rows,
            completed_rows=0,
            total_pass1_words=0,
            total_pass2_words=0,
            total_necklaces=0,
            total_zero=0,
            current=None,
            command=command,
            session_name=session_name,
        )

        try:
            for n, u in normalized_rows:
                row_started = time.monotonic()
                z, determinant, threshold = row_parameters(n, u)
                total_words = math.comb(n, u)
                expected_necklaces, remainder = divmod(total_words, n)
                if remainder:
                    raise ArithmeticError("coprime fixed-weight row does not divide into n-root necklaces")
                residue_counts: Counter[int] = Counter()
                gcd_counts: Counter[int] = Counter()
                type_counts: Counter[tuple[int, int]] = Counter()
                row_zero = 0
                row_max_fiber = 0
                last_report = time.monotonic()
                _event(event_handle, "row_start", n=n, u=u, D=determinant, total_words=total_words)
                print(f"[row-start] n={n} u={u} D={determinant} words={total_words}", file=out, flush=True)

                for word_index, positions in enumerate(combinations(range(n), u), start=1):
                    numerator = numerator_from_positions(positions, u)
                    residue = numerator % determinant
                    residue_counts[residue] += 1
                    gcd_counts[math.gcd(determinant, numerator)] += 1
                    sigma, k, _ = critical_type(positions, n, threshold)
                    type_counts[(sigma, k)] += 1
                    if residue_counts[residue] > row_max_fiber:
                        row_max_fiber = residue_counts[residue]
                        _write_json_line(
                            fiber_handle,
                            {
                                "schema_version": SCHEMA_VERSION,
                                "n": n,
                                "u": u,
                                "D": determinant,
                                "word_index": word_index,
                                "word": word_from_positions(positions, n),
                                "rho": numerator,
                                "residue": residue,
                                "new_max_fiber": row_max_fiber,
                            },
                        )
                        fiber_handle.flush()
                    if residue == 0:
                        row_zero += 1
                        total_zero += 1
                        _write_json_line(
                            zero_handle,
                            {
                                "schema_version": SCHEMA_VERSION,
                                "n": n,
                                "u": u,
                                "z": z,
                                "D": determinant,
                                "word_index": word_index,
                                "word": word_from_positions(positions, n),
                                "rho": numerator,
                                "x": numerator // determinant,
                                "sigma": sigma,
                                "k": k,
                            },
                        )
                        zero_handle.flush()

                    total_pass1_words += 1
                    now = time.monotonic()
                    if word_index % checkpoint_words == 0 or now - last_report >= heartbeat_seconds:
                        current = {
                            "pass": 1,
                            "n": n,
                            "u": u,
                            "processed_words": word_index,
                            "total_words": total_words,
                            "distinct_fibers": len(residue_counts),
                            "max_fiber": row_max_fiber,
                            "zero_count": row_zero,
                        }
                        _checkpoint(
                            paths.checkpoint,
                            status=status,
                            rows=normalized_rows,
                            completed_rows=completed_rows,
                            total_pass1_words=total_pass1_words,
                            total_pass2_words=total_pass2_words,
                            total_necklaces=total_necklaces,
                            total_zero=total_zero,
                            current=current,
                            command=command,
                            session_name=session_name,
                        )
                        _event(event_handle, "progress", **current)
                        print(
                            f"[progress] pass=1 n={n} u={u} words={word_index}/{total_words} "
                            f"fibers={len(residue_counts)} max={row_max_fiber} zeros={row_zero}",
                            file=out,
                            flush=True,
                        )
                        last_report = now

                if sum(type_counts.values()) != total_words:
                    raise ArithmeticError("critical-type counts do not cover the first pass")
                if enforce_hypotheses and len(type_counts) > z + 1:
                    raise ArithmeticError("critical-type count exceeds z+1")
                prior_status = _validate_prior(
                    prior,
                    (n, u),
                    total_words=total_words,
                    critical_type_count=len(type_counts),
                    zero_count=row_zero,
                )

                row_necklaces = 0
                row_pass2_words = 0
                for combination_index, positions in enumerate(combinations(range(n), u), start=1):
                    word = word_from_positions(positions, n)
                    if canonical_rotation(word) != word:
                        continue
                    roots = tuple(word[shift:] + word[:shift] for shift in range(n))
                    records = tuple(root_record(root, determinant, threshold) for root in roots)
                    numerators = tuple(int(record["rho"]) for record in records)
                    residues = tuple(int(record["residue"]) for record in records)
                    gcd_values = tuple(math.gcd(determinant, numerator) for numerator in numerators)
                    if len(set(gcd_values)) != 1:
                        raise ArithmeticError("target cofactor is not root-independent")
                    for index, (root, record) in enumerate(zip(roots, records, strict=True)):
                        expected_next = (
                            int(record["rho"]) // 2 if root[0] == "0" else (3 * int(record["rho"]) + determinant) // 2
                        )
                        if expected_next != numerators[(index + 1) % n]:
                            raise ArithmeticError("adjacent-rotation formula failed")
                        matches = record["pre_res"] == record["suf_res"]
                        if matches != (record["residue"] == 0):
                            raise ArithmeticError("prefix/suffix target matching failed")

                    critical_reuse = Counter(f"{record['sigma']}:{record['k']}" for record in records)
                    gcd_value = gcd_values[0]
                    payload = {
                        "schema_version": SCHEMA_VERSION,
                        "n": n,
                        "u": u,
                        "z": z,
                        "D": determinant,
                        "necklace": word,
                        "gcd_D_rho": gcd_value,
                        "target_cofactor": determinant // gcd_value,
                        "rho": numerators,
                        "residue": residues,
                        "fiber_multiplicity": tuple(residue_counts[value] for value in residues),
                        "critical": tuple(
                            (
                                record["sigma"],
                                record["k"],
                                record["A"],
                                record["pre_res"],
                                record["suf_res"],
                            )
                            for record in records
                        ),
                        "critical_reuse": dict(sorted(critical_reuse.items())),
                        "distinct_rotation_residues": len(set(residues)),
                        "max_full_D_fiber": max(residue_counts[value] for value in residues),
                        "zero_necklace": all(value == 0 for value in residues),
                    }
                    _write_json_line(necklace_handle, payload)
                    row_necklaces += 1
                    total_necklaces += 1
                    row_pass2_words += n
                    total_pass2_words += n

                    now = time.monotonic()
                    if row_pass2_words % checkpoint_words < n or now - last_report >= heartbeat_seconds:
                        necklace_handle.flush()
                        current = {
                            "pass": 2,
                            "n": n,
                            "u": u,
                            "combination_index": combination_index,
                            "total_words": total_words,
                            "serialized_necklaces": row_necklaces,
                            "reconstructed_words": row_pass2_words,
                        }
                        _checkpoint(
                            paths.checkpoint,
                            status=status,
                            rows=normalized_rows,
                            completed_rows=completed_rows,
                            total_pass1_words=total_pass1_words,
                            total_pass2_words=total_pass2_words,
                            total_necklaces=total_necklaces,
                            total_zero=total_zero,
                            current=current,
                            command=command,
                            session_name=session_name,
                        )
                        _event(event_handle, "progress", **current)
                        print(
                            f"[progress] pass=2 n={n} u={u} necklaces={row_necklaces}/{expected_necklaces} "
                            f"words={row_pass2_words}/{total_words}",
                            file=out,
                            flush=True,
                        )
                        last_report = now

                necklace_handle.flush()
                if row_pass2_words != total_words or row_necklaces != expected_necklaces:
                    raise ArithmeticError("canonical necklace pass does not cover the row exactly")

                divisors = positive_divisors(determinant)
                for modulus in divisors:
                    rooted_count = sum(count for gcd_value, count in gcd_counts.items() if gcd_value % modulus == 0)
                    necklace_count, divisor_remainder = divmod(rooted_count, n)
                    if divisor_remainder:
                        raise ArithmeticError("divisor occupancy is not a union of complete necklaces")
                    divisor_writer.writerow(
                        {
                            "schema_version": SCHEMA_VERSION,
                            "n": n,
                            "u": u,
                            "z": z,
                            "D": determinant,
                            "M": modulus,
                            "rooted_divisible_count": rooted_count,
                            "necklace_divisible_count": necklace_count,
                            "rooted_fraction": f"{rooted_count}/{total_words}",
                        }
                    )
                divisor_handle.flush()
                row_writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "n": n,
                        "u": u,
                        "z": z,
                        "D": determinant,
                        "total_words": total_words,
                        "pass1_words": total_words,
                        "pass2_words": row_pass2_words,
                        "necklace_count": row_necklaces,
                        "expected_necklaces": expected_necklaces,
                        "critical_type_count": len(type_counts),
                        "zero_count": row_zero,
                        "distinct_full_D_fibers": len(residue_counts),
                        "max_full_D_fiber": row_max_fiber,
                        "prior_crosscheck": prior_status,
                        "status": "complete",
                        "elapsed_seconds": f"{time.monotonic() - row_started:.9f}",
                    }
                )
                row_handle.flush()
                completed_rows += 1
                current = None
                _checkpoint(
                    paths.checkpoint,
                    status=status,
                    rows=normalized_rows,
                    completed_rows=completed_rows,
                    total_pass1_words=total_pass1_words,
                    total_pass2_words=total_pass2_words,
                    total_necklaces=total_necklaces,
                    total_zero=total_zero,
                    current=None,
                    command=command,
                    session_name=session_name,
                )
                _event(
                    event_handle,
                    "row_complete",
                    n=n,
                    u=u,
                    necklaces=row_necklaces,
                    max_fiber=row_max_fiber,
                    zero_count=row_zero,
                )
                print(
                    f"[row-complete] n={n} u={u} necklaces={row_necklaces} max_fiber={row_max_fiber} zeros={row_zero}",
                    file=out,
                    flush=True,
                )
            status = "complete"
        except BaseException as error:
            status = "interrupted" if isinstance(error, KeyboardInterrupt) else "failed"
            _event(event_handle, status, error=repr(error))
            _checkpoint(
                paths.checkpoint,
                status=status,
                rows=normalized_rows,
                completed_rows=completed_rows,
                total_pass1_words=total_pass1_words,
                total_pass2_words=total_pass2_words,
                total_necklaces=total_necklaces,
                total_zero=total_zero,
                current=current,
                command=command,
                session_name=session_name,
            )
            paths.summary.write_text(
                _summary_text(
                    status=status,
                    rows=normalized_rows,
                    completed_rows=completed_rows,
                    total_pass1_words=total_pass1_words,
                    total_pass2_words=total_pass2_words,
                    total_necklaces=total_necklaces,
                    total_zero=total_zero,
                    command=command,
                    session_name=session_name,
                    prior_rows=prior_rows_path,
                    paths=paths,
                ),
                encoding="utf-8",
            )
            raise

        _event(event_handle, "complete", completed_rows=completed_rows, necklaces=total_necklaces)
        _checkpoint(
            paths.checkpoint,
            status=status,
            rows=normalized_rows,
            completed_rows=completed_rows,
            total_pass1_words=total_pass1_words,
            total_pass2_words=total_pass2_words,
            total_necklaces=total_necklaces,
            total_zero=total_zero,
            current=None,
            command=command,
            session_name=session_name,
        )

    paths.summary.write_text(
        _summary_text(
            status=status,
            rows=normalized_rows,
            completed_rows=completed_rows,
            total_pass1_words=total_pass1_words,
            total_pass2_words=total_pass2_words,
            total_necklaces=total_necklaces,
            total_zero=total_zero,
            command=command,
            session_name=session_name,
            prior_rows=prior_rows_path,
            paths=paths,
        ),
        encoding="utf-8",
    )
    print(
        f"[complete] rows={completed_rows} pass1={total_pass1_words} "
        f"pass2={total_pass2_words} necklaces={total_necklaces} zeros={total_zero}",
        file=out,
        flush=True,
    )
    return {
        "status": status,
        "completed_rows": completed_rows,
        "total_pass1_words": total_pass1_words,
        "total_pass2_words": total_pass2_words,
        "total_necklaces": total_necklaces,
        "total_zero": total_zero,
        "elapsed_seconds": time.monotonic() - started,
    }


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line parser."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", type=parse_rows, default=DEFAULT_ROWS)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-words", type=int, default=10_000)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--session-name", default="eis_atlas_01")
    parser.add_argument("--command", default="")
    parser.add_argument("--prior-rows", type=Path)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the command-line probe."""
    arguments = build_parser().parse_args(argv)

    def interrupt(_signum: int, _frame: object) -> None:
        raise KeyboardInterrupt

    signal.signal(signal.SIGTERM, interrupt)
    signal.signal(signal.SIGINT, interrupt)
    run_probe(
        rows=arguments.rows,
        output_prefix=arguments.output_prefix,
        checkpoint_words=arguments.checkpoint_words,
        heartbeat_seconds=arguments.heartbeat_seconds,
        session_name=arguments.session_name,
        command=arguments.command,
        prior_rows_path=arguments.prior_rows,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
