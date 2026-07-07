"""Falsify effective prefix AB extremality by exhaustive row search."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import sys
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path
from time import monotonic

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import (
    cyclic_denominator_from_counts,
    cyclic_rotations,
    uniform_ab_parity_vector,
)
from collatz.prefix_ceiling import (
    EffectiveCeilingWindow,
    best_effective_ab_row_ceiling,
    effective_no_drop_ceiling,
)


@dataclass(frozen=True)
class ExtremalityRecord:
    """One row-level AB extremality comparison."""

    length: int
    odd_steps: int
    combinations: int
    status: str
    ab_ceiling: str
    best_ceiling: str
    gap: str
    gap_float: str
    best_over_ab: str
    best_is_ab_rotation: bool
    min_ab_hamming: int
    best_word: str
    ab_word: str
    best_limiter_length: int
    best_limiter_word: str
    ab_limiter_length: int
    ab_limiter_word: str


def parse_row(text: str) -> tuple[int, int]:
    """Parse ``n,u`` row text."""
    try:
        left, right = text.split(",", maxsplit=1)
        row = (int(left), int(right))
    except ValueError as exc:
        raise argparse.ArgumentTypeError("row must have form n,u") from exc
    if row[0] <= 0 or row[1] < 0 or row[1] >= row[0]:
        raise argparse.ArgumentTypeError("row must satisfy 0 <= u < n and n > 0")
    return row


def fraction_text(value: Fraction | None) -> str:
    """Return stable fraction text."""
    if value is None:
        return ""
    return f"{value.numerator}/{value.denominator}"


def decimal_text(value: Fraction | None) -> str:
    """Return compact decimal text."""
    if value is None:
        return ""
    return f"{float(value):.17g}"


def word_text(word: tuple[int, ...] | None) -> str:
    """Return compact bit text."""
    if word is None:
        return ""
    return "".join(str(bit) for bit in word)


def hamming_distance(left: tuple[int, ...], right: tuple[int, ...]) -> int:
    """Return Hamming distance for equal-length words."""
    if len(left) != len(right):
        raise ValueError("words must have equal length")
    return sum(a != b for a, b in zip(left, right, strict=True))


def min_ab_hamming(word: tuple[int, ...], odd_steps: int) -> int:
    """Return minimum Hamming distance from an AB rotation."""
    ab_word = uniform_ab_parity_vector(len(word), odd_steps)
    return min(hamming_distance(word, rotation) for rotation in cyclic_rotations(ab_word))


def is_ab_rotation(word: tuple[int, ...], odd_steps: int) -> bool:
    """Return whether ``word`` is an AB rotation."""
    ab_word = uniform_ab_parity_vector(len(word), odd_steps)
    return word in set(cyclic_rotations(ab_word))


def row_candidates(min_n: int, max_n: int) -> list[tuple[int, int]]:
    """Return subcritical rows in increasing length order."""
    rows: list[tuple[int, int]] = []
    for length in range(min_n, max_n + 1):
        for odd_steps in range(length):
            if cyclic_denominator_from_counts(length, odd_steps) > 0:
                rows.append((length, odd_steps))
    return rows


def compare_row(
    length: int,
    odd_steps: int,
    *,
    max_combinations: int,
    progress_interval: int = 100_000,
) -> ExtremalityRecord:
    """Compare exhaustive ending-zero best against AB best for one row."""
    combinations = comb(length - 1, odd_steps)
    if combinations > max_combinations:
        return ExtremalityRecord(
            length=length,
            odd_steps=odd_steps,
            combinations=combinations,
            status="skipped_combinations",
            ab_ceiling="",
            best_ceiling="",
            gap="",
            gap_float="",
            best_over_ab="",
            best_is_ab_rotation=False,
            min_ab_hamming=-1,
            best_word="",
            ab_word="",
            best_limiter_length=0,
            best_limiter_word="",
            ab_limiter_length=0,
            ab_limiter_word="",
        )

    try:
        ab = best_effective_ab_row_ceiling(length, odd_steps, ending_zero_only=True)
    except ValueError:
        ab = None
    if ab is None:
        return ExtremalityRecord(
            length=length,
            odd_steps=odd_steps,
            combinations=combinations,
            status="skipped_no_ab",
            ab_ceiling="",
            best_ceiling="",
            gap="",
            gap_float="",
            best_over_ab="",
            best_is_ab_rotation=False,
            min_ab_hamming=-1,
            best_word="",
            ab_word="",
            best_limiter_length=0,
            best_limiter_word="",
            ab_limiter_length=0,
            ab_limiter_word="",
        )

    best = best_effective_row_ending_zero(
        length,
        odd_steps,
        progress_interval=progress_interval,
    )
    if best is None:
        return ExtremalityRecord(
            length=length,
            odd_steps=odd_steps,
            combinations=combinations,
            status="skipped_no_best",
            ab_ceiling=fraction_text(ab.ceiling.ceiling),
            best_ceiling="",
            gap="",
            gap_float="",
            best_over_ab="",
            best_is_ab_rotation=False,
            min_ab_hamming=-1,
            best_word="",
            ab_word=word_text(ab.ceiling.word),
            best_limiter_length=0,
            best_limiter_word="",
            ab_limiter_length=ab.ceiling.limiting_prefix.length,
            ab_limiter_word=word_text(ab.ceiling.limiting_prefix.word),
        )

    return build_record(length, odd_steps, combinations, best, ab)


def best_effective_row_ending_zero(
    length: int,
    odd_steps: int,
    *,
    progress_interval: int,
) -> EffectiveCeilingWindow | None:
    """Return best effective ceiling over ending-zero row words, streaming."""
    best: EffectiveCeilingWindow | None = None
    total = comb(length - 1, odd_steps)
    started = monotonic()
    for count, one_positions in enumerate(combinations(range(length - 1), odd_steps), start=1):
        bits = [0] * length
        for position in one_positions:
            bits[position] = 1
        word = tuple(bits)
        ceiling = effective_no_drop_ceiling(word)
        if ceiling is not None:
            candidate = EffectiveCeilingWindow(kind="window", start=0, stop=length, ceiling=ceiling)
            if best is None or (
                candidate.ceiling.ceiling,
                candidate.ceiling.length,
                candidate.ceiling.word_int,
            ) > (
                best.ceiling.ceiling,
                best.ceiling.length,
                best.ceiling.word_int,
            ):
                best = candidate
        if progress_interval > 0 and count % progress_interval == 0:
            print(
                f"[row-progress] row=({length},{odd_steps}) checked={count}/{total} "
                f"elapsed={monotonic() - started:.2f}s",
                flush=True,
            )
    return best


def build_record(
    length: int,
    odd_steps: int,
    combinations: int,
    best: EffectiveCeilingWindow,
    ab: EffectiveCeilingWindow,
) -> ExtremalityRecord:
    """Build a row comparison record."""
    best_ceiling = best.ceiling.ceiling
    ab_ceiling = ab.ceiling.ceiling
    gap = best_ceiling - ab_ceiling
    best_word = best.ceiling.word
    status = "counterexample" if gap > 0 and not is_ab_rotation(best_word, odd_steps) else "ok"
    return ExtremalityRecord(
        length=length,
        odd_steps=odd_steps,
        combinations=combinations,
        status=status,
        ab_ceiling=fraction_text(ab_ceiling),
        best_ceiling=fraction_text(best_ceiling),
        gap=fraction_text(gap),
        gap_float=decimal_text(gap),
        best_over_ab=decimal_text(best_ceiling / ab_ceiling),
        best_is_ab_rotation=is_ab_rotation(best_word, odd_steps),
        min_ab_hamming=min_ab_hamming(best_word, odd_steps),
        best_word=word_text(best_word),
        ab_word=word_text(ab.ceiling.word),
        best_limiter_length=best.ceiling.limiting_prefix.length,
        best_limiter_word=word_text(best.ceiling.limiting_prefix.word),
        ab_limiter_length=ab.ceiling.limiting_prefix.length,
        ab_limiter_word=word_text(ab.ceiling.limiting_prefix.word),
    )


def write_csv(path: Path, records: list[ExtremalityRecord]) -> None:
    """Write records to CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = tuple(ExtremalityRecord.__dataclass_fields__)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for record in records:
            writer.writerow({field: getattr(record, field) for field in fields})


def write_summary(path: Path, *, output: Path, records: list[ExtremalityRecord]) -> None:
    """Write a Markdown summary."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tested = [record for record in records if record.status in {"ok", "counterexample"}]
    counterexamples = [record for record in records if record.status == "counterexample"]
    skipped = [record for record in records if record.status.startswith("skipped")]
    lines = [
        "# Prefix AB Extremality Falsifier",
        "",
        "Status: completed",
        "",
        f"CSV output: `{output}`",
        "",
        "## Counts",
        "",
        f"- records: `{len(records)}`",
        f"- tested rows: `{len(tested)}`",
        f"- skipped rows: `{len(skipped)}`",
        f"- counterexamples: `{len(counterexamples)}`",
        "",
    ]
    if counterexamples:
        lines.extend(
            [
                "## Counterexamples",
                "",
                "| row | best / AB | gap | hamming | best word | AB word |",
                "|---|---:|---:|---:|---:|---:|",
            ]
        )
        for record in counterexamples[:20]:
            lines.append(
                f"| `({record.length},{record.odd_steps})` | {record.best_over_ab} | "
                f"`{record.gap}` | {record.min_ab_hamming} | `{record.best_word}` | "
                f"`{record.ab_word}` |"
            )
    else:
        lines.extend(
            [
                "## Counterexamples",
                "",
                "No strict non-AB winner found among tested rows.",
            ]
        )
    lines.extend(
        [
            "",
            "## Read",
            "",
            "A counterexample is a row where the exhaustive ending-zero maximizer of "
            "`F_eff` has exact positive gap over the best AB rotation and is not itself "
            "an AB rotation.",
            "",
        ]
    )
    path.write_text("\n".join(lines))


def build_parser() -> argparse.ArgumentParser:
    """Build parser."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-n", type=int, default=1)
    parser.add_argument("--max-n", type=int, default=28)
    parser.add_argument("--row", type=parse_row, action="append", default=[])
    parser.add_argument("--max-combinations", type=int, default=1_000_000)
    parser.add_argument("--progress-interval", type=int, default=100_000)
    parser.add_argument("--continue-on-counterexample", action="store_true")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("working_data/unbounded_trajectories/prefix_ab_extremality_falsifier.csv"),
    )
    parser.add_argument(
        "--summary",
        type=Path,
        default=Path("working_data/unbounded_trajectories/prefix_ab_extremality_falsifier.md"),
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """Run the falsifier."""
    parser = build_parser()
    args = parser.parse_args(argv)
    started = monotonic()
    rows = args.row or row_candidates(args.min_n, args.max_n)
    records: list[ExtremalityRecord] = []
    print(
        f"[start] rows={len(rows)} min_n={args.min_n} max_n={args.max_n} max_combinations={args.max_combinations}",
        flush=True,
    )

    for index, (length, odd_steps) in enumerate(rows, start=1):
        record = compare_row(
            length,
            odd_steps,
            max_combinations=args.max_combinations,
            progress_interval=args.progress_interval,
        )
        records.append(record)
        print(
            f"[row] {index}/{len(rows)} row=({length},{odd_steps}) "
            f"comb={record.combinations} status={record.status} "
            f"best_over_ab={record.best_over_ab}",
            flush=True,
        )
        if record.status == "counterexample" and not args.continue_on_counterexample:
            print("[stop] first counterexample found", flush=True)
            break

    write_csv(args.output, records)
    write_summary(args.summary, output=args.output, records=records)
    print(
        f"[done] records={len(records)} output={args.output} summary={args.summary} "
        f"elapsed={monotonic() - started:.2f}s",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
