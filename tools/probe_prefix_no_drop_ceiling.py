"""Probe prefix no-drop ceilings for finite Collatz parity words."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import sys
from dataclasses import dataclass
from math import comb
from pathlib import Path
from time import monotonic

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.maps import accelerated_collatz_step
from collatz.prefix_ceiling import (
    CeilingWindow,
    EffectiveCeilingWindow,
    best_ab_row_ceiling,
    best_ceiling,
    best_effective_ab_row_ceiling,
    best_effective_ceiling,
    best_effective_synthetic_row_ceiling,
    best_synthetic_row_ceiling,
    effective_ending_zero_windows,
    ending_zero_prefixes,
    ending_zero_suffixes,
    ending_zero_windows,
)


@dataclass(frozen=True)
class OutputRecord:
    """One probe output row."""

    source: str
    label: str
    kind: str
    start: int
    stop: int
    length: int
    odd_steps: int
    numerator: int
    denominator: int
    ceiling: str
    ceiling_float: float
    word_int: int
    word: str
    limiting_prefix_length: int
    limiting_prefix_word: str


def parse_word(text: str) -> tuple[int, ...]:
    """Parse a compact binary parity word."""
    if not text or any(character not in {"0", "1"} for character in text):
        raise ValueError("word must be a nonempty 0/1 string")
    return tuple(int(character) for character in text)


def parse_row(text: str) -> tuple[int, int]:
    """Parse ``n,u`` row text."""
    try:
        left, right = text.split(",", maxsplit=1)
        row = (int(left), int(right))
    except ValueError as exc:
        raise argparse.ArgumentTypeError("row must have form n,u") from exc
    if row[0] <= 0 or row[1] < 0 or row[1] > row[0]:
        raise argparse.ArgumentTypeError("row must satisfy 0 <= u <= n and n > 0")
    return row


def trajectory_word(seed: int, steps: int) -> tuple[int, ...]:
    """Return the parity word from an accelerated Collatz trajectory."""
    if seed <= 0:
        raise ValueError("seed must be positive")
    if steps <= 0:
        raise ValueError("steps must be positive")
    value = seed
    bits: list[int] = []
    for _ in range(steps):
        bits.append(value & 1)
        value = accelerated_collatz_step(value)
    return tuple(bits)


def word_text(word: tuple[int, ...]) -> str:
    """Return a compact bit string."""
    return "".join(str(bit) for bit in word)


def output_record(source: str, label: str, window: CeilingWindow) -> OutputRecord:
    """Convert a scanned window to a CSV-ready record."""
    ceiling = window.ceiling
    return OutputRecord(
        source=source,
        label=label,
        kind=window.kind,
        start=window.start,
        stop=window.stop,
        length=ceiling.length,
        odd_steps=ceiling.odd_steps,
        numerator=ceiling.numerator,
        denominator=ceiling.denominator,
        ceiling=f"{ceiling.ceiling.numerator}/{ceiling.ceiling.denominator}",
        ceiling_float=float(ceiling.ceiling),
        word_int=ceiling.word_int,
        word=word_text(ceiling.word),
        limiting_prefix_length=ceiling.length,
        limiting_prefix_word=word_text(ceiling.word),
    )


def output_effective_record(
    source: str,
    label: str,
    window: EffectiveCeilingWindow,
) -> OutputRecord:
    """Convert an effective scanned window to a CSV-ready record."""
    ceiling = window.ceiling
    limiting = ceiling.limiting_prefix
    return OutputRecord(
        source=source,
        label=label,
        kind=window.kind,
        start=window.start,
        stop=window.stop,
        length=ceiling.length,
        odd_steps=ceiling.odd_steps,
        numerator=limiting.numerator,
        denominator=limiting.denominator,
        ceiling=f"{limiting.ceiling.numerator}/{limiting.ceiling.denominator}",
        ceiling_float=float(limiting.ceiling),
        word_int=ceiling.word_int,
        word=word_text(ceiling.word),
        limiting_prefix_length=limiting.length,
        limiting_prefix_word=word_text(limiting.word),
    )


def scan_word(
    *,
    word: tuple[int, ...],
    label: str,
    max_window_length: int | None,
) -> list[OutputRecord]:
    """Return best prefix, suffix, and ending-zero window records for a word."""
    print(f"[scan] label={label} length={len(word)} odd_steps={sum(word)}", flush=True)
    records: list[OutputRecord] = []
    scans = (
        ("prefix_best", tuple(ending_zero_prefixes(word))),
        ("suffix_best", tuple(ending_zero_suffixes(word))),
        ("window_best", tuple(ending_zero_windows(word, max_length=max_window_length))),
    )
    for source, windows in scans:
        best = best_ceiling(windows)
        print(f"[scan] {label} {source} candidates={len(windows)}", flush=True)
        if best is not None:
            records.append(output_record(source, label, best))
    effective_windows = tuple(effective_ending_zero_windows(word, max_length=max_window_length))
    effective_best = best_effective_ceiling(effective_windows)
    print(f"[scan] {label} effective_window_best candidates={len(effective_windows)}", flush=True)
    if effective_best is not None:
        records.append(output_effective_record("effective_window_best", label, effective_best))
    return records


def scan_row(row: tuple[int, int], *, exhaustive_limit: int) -> list[OutputRecord]:
    """Return synthetic-vs-AB comparison records for one row."""
    length, odd_steps = row
    count = comb(length, odd_steps)
    label = f"{length},{odd_steps}"
    print(f"[row] {label} combinations={count}", flush=True)
    if count > exhaustive_limit:
        print(f"[row] {label} skipped: combinations exceed {exhaustive_limit}", flush=True)
        return []

    records: list[OutputRecord] = []
    synthetic = best_synthetic_row_ceiling(length, odd_steps, ending_zero_only=True)
    if synthetic is not None:
        records.append(output_record("synthetic_row_best", label, synthetic))

    try:
        ab = best_ab_row_ceiling(length, odd_steps, ending_zero_only=True)
    except ValueError as exc:
        print(f"[row] {label} AB skipped: {exc}", flush=True)
        ab = None
    if ab is not None:
        records.append(output_record("ab_row_best", label, ab))
    synthetic_effective = best_effective_synthetic_row_ceiling(
        length,
        odd_steps,
        ending_zero_only=True,
    )
    if synthetic_effective is not None:
        records.append(output_effective_record("synthetic_row_effective_best", label, synthetic_effective))

    try:
        ab_effective = best_effective_ab_row_ceiling(length, odd_steps, ending_zero_only=True)
    except ValueError as exc:
        print(f"[row] {label} effective AB skipped: {exc}", flush=True)
        ab_effective = None
    if ab_effective is not None:
        records.append(output_effective_record("ab_row_effective_best", label, ab_effective))
    return records


def write_csv(path: Path, records: list[OutputRecord]) -> None:
    """Write probe records to CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = tuple(OutputRecord.__dataclass_fields__)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for record in records:
            writer.writerow({field: getattr(record, field) for field in fields})


def write_summary(path: Path, *, output: Path, records: list[OutputRecord], command: str) -> None:
    """Write an auditable Markdown summary for the probe run."""
    path.parent.mkdir(parents=True, exist_ok=True)
    by_source: dict[str, int] = {}
    for record in records:
        by_source[record.source] = by_source.get(record.source, 0) + 1

    lines = [
        "# Prefix No-Drop Ceiling Probe Summary",
        "",
        "Status: completed",
        "",
        f"Command: `{command}`",
        f"CSV output: `{output}`",
        "",
        "## Record Counts",
        "",
        "| source | count |",
        "|---|---:|",
    ]
    for source in sorted(by_source):
        lines.append(f"| `{source}` | {by_source[source]} |")
    if not by_source:
        lines.append("| none | 0 |")
    lines.extend(
        [
            "",
            "## Interpretation",
            "",
            "This run records exact positive-denominator ceilings for selected finite words. "
            "For row records, compare `synthetic_row_best` against `ab_row_best`; any "
            "strict synthetic advantage is a boundary-condition warning for naive AB "
            "prefix extremality.",
            "",
        ]
    )
    path.write_text("\n".join(lines))


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line parser."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--word", action="append", default=[], help="0/1 parity word to scan")
    parser.add_argument("--seed", type=int, action="append", default=[], help="trajectory seed to scan")
    parser.add_argument("--steps", type=int, default=256, help="steps for each seed trajectory")
    parser.add_argument("--row", type=parse_row, action="append", default=[], help="synthetic row n,u")
    parser.add_argument(
        "--max-window-length",
        type=int,
        default=128,
        help="maximum ending-zero window length for word scans",
    )
    parser.add_argument(
        "--exhaustive-limit",
        type=int,
        default=200_000,
        help="maximum row combinations for exhaustive synthetic mode",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("working_data/prefix_no_drop_ceiling_probe.csv"),
        help="CSV output path",
    )
    parser.add_argument(
        "--summary",
        type=Path,
        default=Path("working_data/unbounded_trajectories/prefix_no_drop_ceiling_summary.md"),
        help="Markdown summary output path",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """Run the probe."""
    parser = build_parser()
    args = parser.parse_args(argv)
    started = monotonic()
    records: list[OutputRecord] = []

    for index, text in enumerate(args.word, start=1):
        records.extend(
            scan_word(
                word=parse_word(text),
                label=f"word_{index}",
                max_window_length=args.max_window_length,
            )
        )

    for seed in args.seed:
        records.extend(
            scan_word(
                word=trajectory_word(seed, args.steps),
                label=f"seed_{seed}_steps_{args.steps}",
                max_window_length=args.max_window_length,
            )
        )

    for row in args.row:
        records.extend(scan_row(row, exhaustive_limit=args.exhaustive_limit))

    write_csv(args.output, records)
    write_summary(args.summary, output=args.output, records=records, command=" ".join(sys.argv))
    elapsed = monotonic() - started
    print(
        f"[done] records={len(records)} output={args.output} summary={args.summary} elapsed={elapsed:.2f}s",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
