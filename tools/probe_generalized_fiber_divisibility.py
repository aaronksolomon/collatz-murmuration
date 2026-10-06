"""Probe low-q fiber divisibility across generalized mx+q cycle words."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import json
import random
import sys
from dataclasses import dataclass
from datetime import UTC, datetime
from math import comb, gcd, log2, sqrt
from pathlib import Path
from statistics import median
from time import monotonic
from typing import Iterable, Iterator

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import (
    boundary_run_pairs,
    cycle_denominator,
    cyclic_numerator,
    min_rho,
    uniform_ab_parity_vector,
)
from tools.probe_floor_cokernel import (
    exact_necklaces,
    parse_row,
    sampled_fixed_row_words,
)
from tools.probe_rho_bridge_frontier import block_term_shares

DEFAULT_STREAM_PREFIX = Path("working_data/rho_divisibility/generalized_fiber_divisibility_stream")
CSV_FIELDS = [
    "run_id",
    "row_n",
    "row_u",
    "multiplier",
    "source",
    "chunk_index",
    "row_word_index",
    "sample_seed",
    "denominator",
    "rho",
    "q0",
    "absorbed_bits",
    "min_rho_ratio",
    "eff_ratio",
    "local_minima",
    "max_one_run",
    "max_zero_run",
    "word",
]


@dataclass(frozen=True)
class FiberRecord:
    """One word with generalized fiber divisibility and structure metrics."""

    word: tuple[int, ...]
    multiplier: int
    denominator: int
    rho: int
    q0: int
    absorbed_bits: float
    min_rho_ratio: float
    eff_ratio: float
    local_minima: int
    max_one_run: int
    max_zero_run: int


@dataclass(frozen=True)
class RowWork:
    """One row/chunk unit for streaming runs."""

    row: tuple[int, int]
    source: str
    chunk_index: int
    sample_seed: int | None
    words: tuple[tuple[int, ...], ...]
    total_words: int


def max_run(word: tuple[int, ...], bit: int) -> int:
    """Return max cyclic run length for one bit."""
    best = 0
    current = 0
    for value in word + word:
        if value == bit:
            current += 1
            best = max(best, min(current, len(word)))
        else:
            current = 0
    return best


def effective_ratio(word: tuple[int, ...], *, multiplier: int) -> float:
    """Return normalized inverse-Simpson Hercher term count."""
    shares = block_term_shares(word) if multiplier == 3 else generalized_term_shares(word, multiplier)
    if not shares:
        return 0.0
    return 1 / sum(share * share for share in shares) / len(shares)


def generalized_term_shares(word: tuple[int, ...], multiplier: int) -> tuple[float, ...]:
    """Return sorted odd-step numerator contribution shares for general multiplier."""
    terms = []
    denominator = 1
    remaining = sum(word)
    for bit in word:
        if bit:
            remaining -= 1
            terms.append(denominator * multiplier**remaining)
        denominator *= 2
    total = sum(terms)
    if total == 0:
        return ()
    return tuple(sorted((term / total for term in terms), reverse=True))


def record_for_word(
    word: tuple[int, ...],
    *,
    multiplier: int,
    denominator: int,
    ab_min_rho: int,
) -> FiberRecord:
    """Build one generalized fiber record."""
    rho = cyclic_numerator(word, multiplier=multiplier)
    absorbed = gcd(abs(denominator), rho)
    q0 = abs(denominator) // absorbed
    pairs = boundary_run_pairs(word)
    return FiberRecord(
        word=word,
        multiplier=multiplier,
        denominator=denominator,
        rho=rho,
        q0=q0,
        absorbed_bits=log2(absorbed),
        min_rho_ratio=min_rho(word, multiplier=multiplier) / ab_min_rho,
        eff_ratio=effective_ratio(word, multiplier=multiplier),
        local_minima=len(pairs),
        max_one_run=max_run(word, 1),
        max_zero_run=max_run(word, 0),
    )


def utc_stamp() -> str:
    """Return compact UTC timestamp for output names."""
    return datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")


def near_critical_row(length: int) -> tuple[int, int]:
    """Return the positive-denominator near-critical row for a length."""
    odd_steps = int(length / log2(3))
    while odd_steps > 0 and 2**length <= 3**odd_steps:
        odd_steps -= 1
    return length, odd_steps


def auto_rows(
    *,
    start_row: tuple[int, int] | None,
    max_length: int,
) -> Iterator[tuple[int, int]]:
    """Yield near-critical rows from a start row/length through max_length."""
    if start_row is None:
        start_length = 8
        for length in range(start_length, max_length + 1):
            yield near_critical_row(length)
        return

    start_length, start_odd_steps = start_row
    if start_length > max_length:
        raise ValueError("--start-row length cannot exceed --max-length")
    yield start_row
    for length in range(start_length + 1, max_length + 1):
        yield near_critical_row(length)


def row_work_units(
    *,
    row: tuple[int, int],
    exact_limit: int,
    chunk_size: int,
    sample_chunks: int,
    seed: int,
) -> Iterator[RowWork]:
    """Yield exact row work when feasible, otherwise sampled chunks."""
    length, odd_steps = row
    total_words = comb(length, odd_steps)
    if total_words <= exact_limit:
        words = exact_necklaces(length, odd_steps, primitive_only=False)
        yield RowWork(
            row=row,
            source="exact_necklaces",
            chunk_index=0,
            sample_seed=None,
            words=words,
            total_words=total_words,
        )
        return

    for chunk_index in range(sample_chunks):
        sample_seed = seed + length * 1_000_003 + odd_steps * 10_007 + chunk_index
        rng = random.Random(sample_seed)
        words = sampled_fixed_row_words(
            length,
            odd_steps,
            samples=chunk_size,
            rng=rng,
        )
        yield RowWork(
            row=row,
            source="sampled_fixed_row_words",
            chunk_index=chunk_index,
            sample_seed=sample_seed,
            words=words,
            total_words=total_words,
        )


def csv_row_for_record(
    record: FiberRecord,
    *,
    run_id: str,
    row: tuple[int, int],
    source: str,
    chunk_index: int,
    row_word_index: int,
    sample_seed: int | None,
) -> dict[str, object]:
    """Return one append-only CSV row."""
    return {
        "run_id": run_id,
        "row_n": row[0],
        "row_u": row[1],
        "multiplier": record.multiplier,
        "source": source,
        "chunk_index": chunk_index,
        "row_word_index": row_word_index,
        "sample_seed": "" if sample_seed is None else sample_seed,
        "denominator": record.denominator,
        "rho": record.rho,
        "q0": record.q0,
        "absorbed_bits": f"{record.absorbed_bits:.12g}",
        "min_rho_ratio": f"{record.min_rho_ratio:.12g}",
        "eff_ratio": f"{record.eff_ratio:.12g}",
        "local_minima": record.local_minima,
        "max_one_run": record.max_one_run,
        "max_zero_run": record.max_zero_run,
        "word": "".join(str(bit) for bit in record.word),
    }


class StreamingCsv:
    """Small append-only CSV writer that flushes every row."""

    def __init__(self, path: Path) -> None:
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.handle = self.path.open("a", newline="")
        self.writer = csv.DictWriter(self.handle, fieldnames=CSV_FIELDS)
        if self.path.stat().st_size == 0:
            self.writer.writeheader()
            self.handle.flush()

    def write(self, row: dict[str, object]) -> None:
        """Write and flush one row."""
        self.writer.writerow(row)
        self.handle.flush()

    def close(self) -> None:
        """Close the underlying file handle."""
        self.handle.close()


def write_checkpoint(path: Path, payload: dict[str, object]) -> None:
    """Write a durable JSON checkpoint."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")


def write_stream_summary(
    path: Path,
    *,
    run_id: str,
    csv_path: Path,
    checkpoint_path: Path,
    script_path: Path,
    records_written: int,
    chunks_done: int,
    best_q0: int | None,
) -> None:
    """Write the durable stream summary note."""
    path.write_text(
        "# Generalized Fiber Divisibility Stream\n\n"
        f"- run_id: `{run_id}`\n"
        f"- CSV: `{csv_path}`\n"
        f"- checkpoint: `{checkpoint_path}`\n"
        f"- launch script: `{script_path}`\n"
        f"- records written: `{records_written}`\n"
        f"- chunks completed: `{chunks_done}`\n"
        f"- best q0 observed: `{best_q0}`\n\n"
        "Detached launch pattern:\n\n"
        "```bash\n"
        f"screen -dmS rho_div_{run_id} /bin/zsh {script_path}\n"
        f"screen -ls | rg rho_div_{run_id}\n"
        f"tail -n 80 {csv_path.with_suffix('.stderr.log')}\n"
        "```\n"
    )


def range_text(values: Iterable[float], *, digits: int = 3) -> str:
    """Return min/median/max text."""
    ordered = sorted(values)
    if not ordered:
        return "-"
    return f"{ordered[0]:.{digits}f}/{median(ordered):.{digits}f}/{ordered[-1]:.{digits}f}"


def pearson(left: list[float], right: list[float]) -> float:
    """Return Pearson correlation."""
    if len(left) != len(right) or len(left) < 2:
        return 0.0
    left_mean = sum(left) / len(left)
    right_mean = sum(right) / len(right)
    numerator = sum(
        (left_value - left_mean) * (right_value - right_mean)
        for left_value, right_value in zip(left, right, strict=True)
    )
    left_norm = sqrt(sum((value - left_mean) ** 2 for value in left))
    right_norm = sqrt(sum((value - right_mean) ** 2 for value in right))
    return numerator / left_norm / right_norm if left_norm and right_norm else 0.0


def ranks(values: list[float]) -> list[float]:
    """Return average ranks for values."""
    ordered = sorted((value, index) for index, value in enumerate(values))
    result = [0.0] * len(values)
    cursor = 0
    while cursor < len(ordered):
        end = cursor + 1
        while end < len(ordered) and ordered[end][0] == ordered[cursor][0]:
            end += 1
        rank = (cursor + end - 1) / 2
        for _value, index in ordered[cursor:end]:
            result[index] = rank
        cursor = end
    return result


def spearman(left: list[float], right: list[float]) -> float:
    """Return Spearman rank correlation."""
    return pearson(ranks(left), ranks(right))


def summarize_records(
    *,
    row: tuple[int, int],
    multiplier: int,
    source: str,
    records: list[FiberRecord],
    top: int,
) -> None:
    """Print generalized fiber divisibility summary."""
    denominator = records[0].denominator if records else 0
    print(f"## m={multiplier}, row={row}, D={denominator}, source={source}")
    print()
    print(f"records: {len(records)}")
    print(
        "ranges: "
        f"log2(q0)={range_text((log2(record.q0) for record in records), digits=2)}, "
        f"absorbed_bits={range_text((record.absorbed_bits for record in records), digits=2)}, "
        f"R={range_text((record.min_rho_ratio for record in records))}, "
        f"E/m={range_text((record.eff_ratio for record in records))}"
    )
    print()
    print("### Correlations With Absorbed Bits")
    print()
    print("| feature | pearson | spearman |")
    print("|---|---:|---:|")
    absorbed = [record.absorbed_bits for record in records]
    features = {
        "R": [record.min_rho_ratio for record in records],
        "E/m": [record.eff_ratio for record in records],
        "m": [float(record.local_minima) for record in records],
        "max_one_run": [float(record.max_one_run) for record in records],
        "max_zero_run": [float(record.max_zero_run) for record in records],
    }
    for label, values in features.items():
        print(f"| `{label}` | {pearson(absorbed, values):.3f} | {spearman(absorbed, values):.3f} |")

    print()
    print("### Lowest q0 Words")
    print()
    print("| rank | q0 | log2 q0 | absorbed bits | R | E/m | m | max runs | word |")
    print("|---:|---:|---:|---:|---:|---:|---:|---|---|")
    ordered_records = sorted(
        records,
        key=lambda item: (item.q0, -item.min_rho_ratio),
    )
    for index, record in enumerate(ordered_records[:top], start=1):
        word_text = "".join(str(bit) for bit in record.word)
        if len(word_text) > 96:
            word_text = word_text[:96] + "..."
        print(
            f"| {index} | {record.q0} | {log2(record.q0):.2f} | "
            f"{record.absorbed_bits:.2f} | {record.min_rho_ratio:.3f} | "
            f"{record.eff_ratio:.3f} | {record.local_minima} | "
            f"{record.max_one_run}/{record.max_zero_run} | `{word_text}` |"
        )
    print()


def build_records(
    *,
    row: tuple[int, int],
    multiplier: int,
    samples: int,
    seed: int,
) -> tuple[str, list[FiberRecord]]:
    """Return source label and records."""
    length, odd_steps = row
    rng = random.Random(seed)
    if samples:
        source = f"sampled {samples} seed={seed}"
        words = sampled_fixed_row_words(length, odd_steps, samples=samples, rng=rng)
    else:
        source = "exact necklaces"
        words = exact_necklaces(length, odd_steps, primitive_only=False)
    denominator = cycle_denominator(
        (1,) * odd_steps + (0,) * (length - odd_steps),
        multiplier=multiplier,
    )
    ab_word = uniform_ab_parity_vector(length, odd_steps)
    ab_min_rho = min_rho(ab_word, multiplier=multiplier)
    records = [
        record_for_word(
            word,
            multiplier=multiplier,
            denominator=denominator,
            ab_min_rho=ab_min_rho,
        )
        for word in words
    ]
    return source, records


def stream_records(
    *,
    rows: Iterable[tuple[int, int]],
    multipliers: tuple[int, ...],
    output_prefix: Path,
    exact_limit: int,
    chunk_size: int,
    sample_chunks: int,
    seed: int,
    heartbeat_seconds: float,
) -> None:
    """Stream generalized fiber divisibility records to disk."""
    run_id = utc_stamp()
    csv_path = output_prefix.parent / f"{output_prefix.name}_{run_id}.csv"
    checkpoint_path = output_prefix.parent / f"{output_prefix.name}_{run_id}.checkpoint.json"
    summary_path = output_prefix.parent / f"{output_prefix.name}_summary.md"
    script_path = output_prefix.parent / f"run_{output_prefix.name}_{run_id}.zsh"
    output_prefix.parent.mkdir(parents=True, exist_ok=True)

    argv_text = " ".join(json.dumps(part) for part in ["uv", "run", "python", *sys.argv])
    script_path.write_text(
        "#!/bin/zsh\n"
        "set -euo pipefail\n"
        f"{argv_text} > {csv_path.with_suffix('.stdout.log')} "
        f"2> {csv_path.with_suffix('.stderr.log')}\n"
    )

    print(f"[start] run_id={run_id}", flush=True)
    print(f"[output] csv={csv_path}", flush=True)
    print(f"[output] checkpoint={checkpoint_path}", flush=True)
    print(f"[output] summary={summary_path}", flush=True)
    print(f"[output] script={script_path}", flush=True)
    write_stream_summary(
        summary_path,
        run_id=run_id,
        csv_path=csv_path,
        checkpoint_path=checkpoint_path,
        script_path=script_path,
        records_written=0,
        chunks_done=0,
        best_q0=None,
    )

    writer = StreamingCsv(csv_path)
    started = monotonic()
    last_heartbeat = started
    records_written = 0
    chunks_done = 0
    rows_done = 0
    best_q0: int | None = None
    try:
        for row in rows:
            rows_done += 1
            length, odd_steps = row
            row_total = comb(length, odd_steps)
            print(
                f"[row] index={rows_done} row=({length},{odd_steps}) "
                f"binom={row_total} mode={'exact' if row_total <= exact_limit else 'sampled'}",
                flush=True,
            )
            for work in row_work_units(
                row=row,
                exact_limit=exact_limit,
                chunk_size=chunk_size,
                sample_chunks=sample_chunks,
                seed=seed,
            ):
                chunks_done += 1
                for multiplier in multipliers:
                    denominator = cycle_denominator(
                        (1,) * odd_steps + (0,) * (length - odd_steps),
                        multiplier=multiplier,
                    )
                    ab_word = uniform_ab_parity_vector(length, odd_steps)
                    ab_min_rho = min_rho(ab_word, multiplier=multiplier)
                    for row_word_index, word in enumerate(work.words):
                        record = record_for_word(
                            word,
                            multiplier=multiplier,
                            denominator=denominator,
                            ab_min_rho=ab_min_rho,
                        )
                        writer.write(
                            csv_row_for_record(
                                record,
                                run_id=run_id,
                                row=row,
                                source=work.source,
                                chunk_index=work.chunk_index,
                                row_word_index=row_word_index,
                                sample_seed=work.sample_seed,
                            )
                        )
                        records_written += 1
                        best_q0 = record.q0 if best_q0 is None else min(best_q0, record.q0)
                        now = monotonic()
                        if now - last_heartbeat >= heartbeat_seconds:
                            elapsed = now - started
                            print(
                                "[heartbeat] "
                                f"elapsed={elapsed:.1f}s rows={rows_done} chunks={chunks_done} "
                                f"records={records_written} current=({length},{odd_steps}) "
                                f"m={multiplier} best_q0={best_q0}",
                                flush=True,
                            )
                            last_heartbeat = now
                write_checkpoint(
                    checkpoint_path,
                    {
                        "run_id": run_id,
                        "updated_utc": utc_stamp(),
                        "rows_done": rows_done,
                        "chunks_done": chunks_done,
                        "records_written": records_written,
                        "current_row": [length, odd_steps],
                        "last_chunk_index": work.chunk_index,
                        "last_source": work.source,
                        "best_q0": best_q0,
                        "csv_path": str(csv_path),
                        "summary_path": str(summary_path),
                    },
                )
                write_stream_summary(
                    summary_path,
                    run_id=run_id,
                    csv_path=csv_path,
                    checkpoint_path=checkpoint_path,
                    script_path=script_path,
                    records_written=records_written,
                    chunks_done=chunks_done,
                    best_q0=best_q0,
                )
                print(
                    f"[chunk] row=({length},{odd_steps}) chunk={work.chunk_index} "
                    f"source={work.source} words={len(work.words)} records={records_written}",
                    flush=True,
                )
    finally:
        writer.close()

    write_stream_summary(
        summary_path,
        run_id=run_id,
        csv_path=csv_path,
        checkpoint_path=checkpoint_path,
        script_path=script_path,
        records_written=records_written,
        chunks_done=chunks_done,
        best_q0=best_q0,
    )
    print(f"[done] records={records_written} chunks={chunks_done}", flush=True)


def validate_args(args: argparse.Namespace, multipliers: tuple[int, ...]) -> None:
    """Validate CLI arguments."""
    if args.samples < 0:
        raise SystemExit("--samples must be non-negative")
    if args.top <= 0:
        raise SystemExit("--top must be positive")
    if args.max_length <= 0:
        raise SystemExit("--max-length must be positive")
    if args.exact_limit <= 0:
        raise SystemExit("--exact-limit must be positive")
    if args.chunk_size <= 0:
        raise SystemExit("--chunk-size must be positive")
    if args.sample_chunks_per_row <= 0:
        raise SystemExit("--sample-chunks-per-row must be positive")
    if args.heartbeat_seconds <= 0:
        raise SystemExit("--heartbeat-seconds must be positive")
    if any(multiplier <= 1 or multiplier % 2 == 0 for multiplier in multipliers):
        raise SystemExit("--multiplier values must be odd integers greater than 1")


def main() -> None:
    """Run generalized fiber divisibility probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", action="append", type=parse_row)
    parser.add_argument("--start-row", type=parse_row)
    parser.add_argument("--max-length", type=int, default=18)
    parser.add_argument("--multiplier", action="append", type=int)
    parser.add_argument("--samples", type=int, default=0)
    parser.add_argument("--seed", type=int, default=20260601)
    parser.add_argument("--top", type=int, default=8)
    parser.add_argument("--stream", action="store_true")
    parser.add_argument("--output-prefix", type=Path, default=DEFAULT_STREAM_PREFIX)
    parser.add_argument("--exact-limit", type=int, default=200_000)
    parser.add_argument("--chunk-size", type=int, default=10_000)
    parser.add_argument("--sample-chunks-per-row", type=int, default=4)
    parser.add_argument("--heartbeat-seconds", type=float, default=5.0)
    args = parser.parse_args()

    rows = args.row or [(8, 5), (10, 6), (11, 7)]
    multipliers = tuple(args.multiplier or [3, 5, 7])
    validate_args(args, multipliers)

    if args.stream:
        stream_rows = rows if args.row else auto_rows(start_row=args.start_row, max_length=args.max_length)
        stream_records(
            rows=stream_rows,
            multipliers=multipliers,
            output_prefix=args.output_prefix,
            exact_limit=args.exact_limit,
            chunk_size=args.chunk_size,
            sample_chunks=args.sample_chunks_per_row,
            seed=args.seed,
            heartbeat_seconds=args.heartbeat_seconds,
        )
        return

    print("# Generalized Fiber Divisibility Probe")
    print()
    for row in rows:
        for multiplier in multipliers:
            source, records = build_records(
                row=row,
                multiplier=multiplier,
                samples=args.samples,
                seed=args.seed,
            )
            summarize_records(
                row=row,
                multiplier=multiplier,
                source=source,
                records=records,
                top=args.top,
            )


if __name__ == "__main__":
    main()
