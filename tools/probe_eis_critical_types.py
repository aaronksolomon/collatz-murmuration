#!/usr/bin/env python3
"""Exact finite census of EIS first-critical target-zero list sizes."""

from __future__ import annotations

import argparse
import csv
import json
import math
import signal
import sys
import time
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import combinations
from pathlib import Path
from typing import Sequence, TextIO

SCHEMA_VERSION = 1
DEFAULT_ROWS = ((17, 10), (18, 11), (19, 11), (21, 13), (22, 13), (23, 13), (23, 14))

ZERO_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "D",
    "word_index",
    "word",
    "rho",
    "x",
    "sigma",
    "k",
    "A",
    "N",
    "U",
    "critical_type",
    "critical_prefix",
    "necklace_key",
)
TYPE_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "D",
    "sigma",
    "k",
    "A",
    "N",
    "U",
    "language_count",
    "H_crit",
    "falling_factorial_3",
    "list_two_trigger",
    "necklace_count",
    "max_same_necklace_multiplicity",
    "same_necklace_triple",
)
ROW_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "D",
    "threshold_h",
    "total_words",
    "processed_words",
    "observed_type_count",
    "type_bound",
    "zero_count",
    "max_H_crit",
    "trigger_type_count",
    "same_necklace_triple_count",
    "status",
    "elapsed_seconds",
)


@dataclass(frozen=True)
class OutputPaths:
    zero: Path
    types: Path
    rows: Path
    events: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return self.zero, self.types, self.rows, self.events

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


def output_paths(prefix: Path) -> OutputPaths:
    """Return all durable output paths for a probe prefix."""
    return OutputPaths(
        zero=prefix.with_name(prefix.name + "-zero.csv"),
        types=prefix.with_name(prefix.name + "-types.csv"),
        rows=prefix.with_name(prefix.name + "-rows.csv"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def row_parameters(n: int, u: int) -> tuple[int, int, int]:
    """Return ``(z, D, h)`` using exact integer arithmetic."""
    if n <= 0 or not 0 < u < n:
        raise ValueError("require n > u > 0")
    z = n - u
    determinant = 2**n - 3**u
    if determinant <= 1:
        raise ValueError("require D = 2^n - 3^u > 1")
    threshold = n + u - (determinant.bit_length() - 1)
    return z, determinant, threshold


def satisfies_probe_hypotheses(n: int, u: int) -> bool:
    """Test the positive-coprime and EIS-R22b/R23a gates exactly."""
    try:
        z, determinant, _ = row_parameters(n, u)
    except ValueError:
        return False
    return (
        math.gcd(n, u) == 1
        and determinant > 2 ** (z + 2)
        and u - z > 2
        and determinant * determinant > 2 ** (2 * n - z + 2)
    )


def numerator_from_positions(positions: Sequence[int], u: int) -> int:
    """Return the canonical numerator for increasing one positions."""
    return sum(2**position * 3 ** (u - 1 - index) for index, position in enumerate(positions))


def critical_type(positions: Sequence[int], n: int, threshold: int) -> tuple[int, int, int]:
    """Return ``(sigma, k, A)`` at the first weighted-depth crossing."""
    position_index = 0
    ones_seen = 0
    for k in range(1, n + 1):
        if position_index < len(positions) and positions[position_index] == k - 1:
            ones_seen += 1
            position_index += 1
        sigma = k + ones_seen
        if sigma >= threshold:
            return sigma, k, ones_seen
    raise ArithmeticError("critical threshold was not reached")


def word_from_positions(positions: Sequence[int], n: int) -> str:
    """Return the left-to-right binary word for increasing one positions."""
    bits = ["0"] * n
    for position in positions:
        bits[position] = "1"
    return "".join(bits)


def canonical_rotation(word: str) -> str:
    """Return the lexicographically least left cyclic rotation."""
    return min(word[shift:] + word[:shift] for shift in range(len(word)))


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _event(handle: TextIO, event: str, **payload: object) -> None:
    handle.write(json.dumps({"event": event, "time": time.time(), **payload}, sort_keys=True) + "\n")
    handle.flush()


def _checkpoint(
    path: Path,
    *,
    status: str,
    rows: Sequence[tuple[int, int]],
    completed_rows: int,
    total_processed: int,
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
            "total_processed": total_processed,
            "total_zero": total_zero,
            "current_row": current,
            "command": command,
            "session_name": session_name,
            "updated_at": time.time(),
        },
    )


def _summary_text(
    *,
    status: str,
    rows: Sequence[tuple[int, int]],
    completed_rows: int,
    total_processed: int,
    total_zero: int,
    trigger_types: int,
    same_necklace_triples: int,
    command: str,
    session_name: str,
    paths: OutputPaths,
) -> str:
    domain = ", ".join(f"({n},{u})" for n, u in rows)
    return f"""# EIS Critical-Type Probe Operational Manifest

Status: {status}

- Exact rows $(n,u)$: {domain}
- Completed rows: {completed_rows} / {len(rows)}
- Processed rooted words: {total_processed}
- Target-zero rooted words: {total_zero}
- Types with $H_D^{{\\mathrm{{crit}}}}(\\vartheta)\\ge3$: {trigger_types}
- Same-necklace type triples: {same_necklace_triples}
- Session: `{session_name}`
- Command: `{command}`
- Zero records: `{paths.zero}`
- Type records: `{paths.types}`
- Row records: `{paths.rows}`
- Event stream: `{paths.events}`
- Terminal checkpoint: `{paths.checkpoint}`

The domain is finite. A missing trigger has no asymptotic or theorem status.
"""


def run_probe(  # noqa: C901 - streamed orchestration keeps one durable checkpoint state
    *,
    rows: Sequence[tuple[int, int]],
    output_prefix: Path,
    checkpoint_words: int,
    heartbeat_seconds: float,
    session_name: str,
    command: str,
    out: TextIO = sys.stdout,
    enforce_hypotheses: bool = True,
) -> dict[str, object]:
    """Enumerate the pinned rows and stream exact critical-type counts."""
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

    total_processed = 0
    total_zero = 0
    completed_rows = 0
    total_trigger_types = 0
    total_same_necklace_triples = 0
    started = time.monotonic()
    current_checkpoint: dict[str, object] | None = None
    status = "running"

    with (
        paths.zero.open("x", newline="", encoding="utf-8") as zero_handle,
        paths.types.open("x", newline="", encoding="utf-8") as type_handle,
        paths.rows.open("x", newline="", encoding="utf-8") as row_handle,
        paths.events.open("x", encoding="utf-8") as event_handle,
    ):
        zero_writer = csv.DictWriter(zero_handle, fieldnames=ZERO_FIELDS)
        type_writer = csv.DictWriter(type_handle, fieldnames=TYPE_FIELDS)
        row_writer = csv.DictWriter(row_handle, fieldnames=ROW_FIELDS)
        zero_writer.writeheader()
        type_writer.writeheader()
        row_writer.writeheader()
        zero_handle.flush()
        type_handle.flush()
        row_handle.flush()
        _event(event_handle, "start", rows=normalized_rows, command=command, session_name=session_name)
        _checkpoint(
            paths.checkpoint,
            status=status,
            rows=normalized_rows,
            completed_rows=0,
            total_processed=0,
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
                language_counts: Counter[tuple[int, int]] = Counter()
                zero_counts: Counter[tuple[int, int]] = Counter()
                necklace_counts: defaultdict[tuple[int, int], Counter[str]] = defaultdict(Counter)
                zero_prefixes: set[tuple[int, int, str]] = set()
                row_zero = 0
                last_report = time.monotonic()
                _event(
                    event_handle,
                    "row_start",
                    n=n,
                    u=u,
                    z=z,
                    D=determinant,
                    total_words=total_words,
                    threshold_h=threshold,
                )
                print(
                    f"[row-start] n={n} u={u} D={determinant} words={total_words} h={threshold}",
                    file=out,
                    flush=True,
                )

                for word_index, positions in enumerate(combinations(range(n), u), start=1):
                    sigma, k, prefix_weight = critical_type(positions, n, threshold)
                    type_key = (sigma, k)
                    language_counts[type_key] += 1
                    numerator = numerator_from_positions(positions, u)
                    if numerator % determinant == 0:
                        word = word_from_positions(positions, n)
                        prefix = word[:k]
                        cylinder_key = (sigma, k, prefix)
                        if cylinder_key in zero_prefixes:
                            raise ArithmeticError("duplicate zero completion in one critical cylinder")
                        zero_prefixes.add(cylinder_key)
                        necklace = canonical_rotation(word)
                        zero_counts[type_key] += 1
                        necklace_counts[type_key][necklace] += 1
                        row_zero += 1
                        total_zero += 1
                        zero_writer.writerow(
                            {
                                "schema_version": SCHEMA_VERSION,
                                "n": n,
                                "u": u,
                                "z": z,
                                "D": determinant,
                                "word_index": word_index,
                                "word": word,
                                "rho": numerator,
                                "x": numerator // determinant,
                                "sigma": sigma,
                                "k": k,
                                "A": prefix_weight,
                                "N": n - k,
                                "U": u - prefix_weight,
                                "critical_type": f"{sigma}:{k}",
                                "critical_prefix": prefix,
                                "necklace_key": necklace,
                            }
                        )
                        zero_handle.flush()
                        _event(
                            event_handle,
                            "zero_word",
                            n=n,
                            u=u,
                            word_index=word_index,
                            critical_type=f"{sigma}:{k}",
                        )

                    total_processed += 1
                    now = time.monotonic()
                    should_checkpoint = word_index % checkpoint_words == 0
                    should_heartbeat = now - last_report >= heartbeat_seconds
                    if should_checkpoint or should_heartbeat:
                        current_checkpoint = {
                            "n": n,
                            "u": u,
                            "D": determinant,
                            "processed_words": word_index,
                            "total_words": total_words,
                            "zero_count": row_zero,
                            "type_language_counts": {
                                f"{sigma_value}:{k_value}": count
                                for (sigma_value, k_value), count in sorted(language_counts.items())
                            },
                            "type_zero_counts": {
                                f"{sigma_value}:{k_value}": count
                                for (sigma_value, k_value), count in sorted(zero_counts.items())
                            },
                        }
                        _checkpoint(
                            paths.checkpoint,
                            status=status,
                            rows=normalized_rows,
                            completed_rows=completed_rows,
                            total_processed=total_processed,
                            total_zero=total_zero,
                            current=current_checkpoint,
                            command=command,
                            session_name=session_name,
                        )
                        _event(
                            event_handle,
                            "progress",
                            n=n,
                            u=u,
                            processed_words=word_index,
                            total_words=total_words,
                            zero_count=row_zero,
                        )
                        print(
                            f"[progress] n={n} u={u} words={word_index}/{total_words} zeros={row_zero}",
                            file=out,
                            flush=True,
                        )
                        last_report = now

                if sum(language_counts.values()) != total_words:
                    raise ArithmeticError("type-language counts do not cover the row")
                if sum(zero_counts.values()) != row_zero:
                    raise ArithmeticError("type-zero counts do not cover the zero fiber")
                if len(language_counts) > z + 1:
                    raise ArithmeticError("observed critical-type count exceeds z+1")
                if any(sigma not in {threshold, threshold + 1} for sigma, _ in language_counts):
                    raise ArithmeticError("critical weighted depth is outside {h,h+1}")

                row_trigger_types = 0
                row_same_necklace_triples = 0
                max_h_crit = 0
                for sigma, k in sorted(language_counts):
                    prefix_weight = sigma - k
                    h_crit = zero_counts[(sigma, k)]
                    max_h_crit = max(max_h_crit, h_crit)
                    max_necklace = max(necklace_counts[(sigma, k)].values(), default=0)
                    list_trigger = h_crit >= 3
                    same_necklace_triple = max_necklace >= 3
                    row_trigger_types += int(list_trigger)
                    row_same_necklace_triples += int(same_necklace_triple)
                    type_writer.writerow(
                        {
                            "schema_version": SCHEMA_VERSION,
                            "n": n,
                            "u": u,
                            "z": z,
                            "D": determinant,
                            "sigma": sigma,
                            "k": k,
                            "A": prefix_weight,
                            "N": n - k,
                            "U": u - prefix_weight,
                            "language_count": language_counts[(sigma, k)],
                            "H_crit": h_crit,
                            "falling_factorial_3": h_crit * (h_crit - 1) * (h_crit - 2),
                            "list_two_trigger": int(list_trigger),
                            "necklace_count": len(necklace_counts[(sigma, k)]),
                            "max_same_necklace_multiplicity": max_necklace,
                            "same_necklace_triple": int(same_necklace_triple),
                        }
                    )
                type_handle.flush()
                total_trigger_types += row_trigger_types
                total_same_necklace_triples += row_same_necklace_triples
                row_writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "n": n,
                        "u": u,
                        "z": z,
                        "D": determinant,
                        "threshold_h": threshold,
                        "total_words": total_words,
                        "processed_words": total_words,
                        "observed_type_count": len(language_counts),
                        "type_bound": z + 1,
                        "zero_count": row_zero,
                        "max_H_crit": max_h_crit,
                        "trigger_type_count": row_trigger_types,
                        "same_necklace_triple_count": row_same_necklace_triples,
                        "status": "complete",
                        "elapsed_seconds": f"{time.monotonic() - row_started:.9f}",
                    }
                )
                row_handle.flush()
                completed_rows += 1
                current_checkpoint = None
                _checkpoint(
                    paths.checkpoint,
                    status=status,
                    rows=normalized_rows,
                    completed_rows=completed_rows,
                    total_processed=total_processed,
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
                    zero_count=row_zero,
                    max_H_crit=max_h_crit,
                    trigger_type_count=row_trigger_types,
                )
                print(
                    f"[row-complete] n={n} u={u} zeros={row_zero} max_H={max_h_crit} triggers={row_trigger_types}",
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
                total_processed=total_processed,
                total_zero=total_zero,
                current=current_checkpoint,
                command=command,
                session_name=session_name,
            )
            paths.summary.write_text(
                _summary_text(
                    status=status,
                    rows=normalized_rows,
                    completed_rows=completed_rows,
                    total_processed=total_processed,
                    total_zero=total_zero,
                    trigger_types=total_trigger_types,
                    same_necklace_triples=total_same_necklace_triples,
                    command=command,
                    session_name=session_name,
                    paths=paths,
                ),
                encoding="utf-8",
            )
            raise

        _event(
            event_handle,
            "complete",
            completed_rows=completed_rows,
            total_processed=total_processed,
            total_zero=total_zero,
            trigger_types=total_trigger_types,
        )
        _checkpoint(
            paths.checkpoint,
            status=status,
            rows=normalized_rows,
            completed_rows=completed_rows,
            total_processed=total_processed,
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
            total_processed=total_processed,
            total_zero=total_zero,
            trigger_types=total_trigger_types,
            same_necklace_triples=total_same_necklace_triples,
            command=command,
            session_name=session_name,
            paths=paths,
        ),
        encoding="utf-8",
    )
    print(
        f"[complete] rows={completed_rows} words={total_processed} zeros={total_zero} triggers={total_trigger_types}",
        file=out,
        flush=True,
    )
    return {
        "status": status,
        "completed_rows": completed_rows,
        "total_processed": total_processed,
        "total_zero": total_zero,
        "trigger_types": total_trigger_types,
        "same_necklace_triples": total_same_necklace_triples,
        "elapsed_seconds": time.monotonic() - started,
    }


def parse_rows(value: str) -> tuple[tuple[int, int], ...]:
    """Parse comma-separated ``n:u`` row pairs."""
    try:
        rows = tuple(tuple(int(part) for part in item.split(":")) for item in value.split(","))
    except ValueError as error:
        raise argparse.ArgumentTypeError("rows must be comma-separated n:u pairs") from error
    if not rows or any(len(row) != 2 for row in rows):
        raise argparse.ArgumentTypeError("rows must be comma-separated n:u pairs")
    return tuple((row[0], row[1]) for row in rows)


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line parser."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--rows",
        type=parse_rows,
        default=DEFAULT_ROWS,
        help="comma-separated n:u pairs",
    )
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-words", type=int, default=10_000)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--session-name", default="eis_crit_01")
    parser.add_argument("--command", default="")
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
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
