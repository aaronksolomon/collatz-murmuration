"""Probe low-loss/near-AB windows for phase and residue handoff structure."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import sys
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from time import monotonic

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import rotate_parity_vector, uniform_ab_parity_vector
from collatz.maps import accelerated_collatz_step
from collatz.prefix_ceiling import (
    EffectiveCeilingWindow,
    best_effective_ab_row_ceiling,
    effective_ending_zero_windows,
)
from tools.profile_parity_cylinders import parity_cylinder_residue


@dataclass(frozen=True)
class HandoffRecord:
    """One selected low-loss or near-AB window."""

    seed: int
    steps: int
    start: int
    stop: int
    length: int
    odd_steps: int
    start_value: int
    end_value: int
    trajectory_over_ab: str
    loss_over_ab: str
    min_ab_hamming: int
    nearest_ab_shift: int
    limiter_length: int
    limiter_odd_steps: int
    limiter_ratio: str
    limiter_phase: int
    local_residue: int
    actual_local_residue: int
    residue_match: bool
    certificate_key: str
    word: str
    nearest_ab_word: str
    limiting_prefix_word: str


@dataclass(frozen=True)
class PairRecord:
    """Repeated certificate-key pair diagnostic."""

    seed: int
    certificate_key: str
    first_start: int
    second_start: int
    first_stop: int
    second_stop: int
    same_start_value: bool
    first_start_value: int
    second_start_value: int
    first_local_residue: int
    second_local_residue: int
    residue_agreement_bits: int


@dataclass(frozen=True)
class SeedSummary:
    """Summary counts for one seed."""

    seed: int
    windows_seen: int
    comparable_windows: int
    selected_windows: int
    low_loss_windows: int
    near_ab_windows: int
    repeated_keys: int
    max_residue_agreement_bits: int


def parse_fraction(text: str) -> Fraction:
    """Parse a decimal or rational value."""
    value = Fraction(text)
    if value < 0:
        raise argparse.ArgumentTypeError("value must be nonnegative")
    return value


def fraction_text(value: Fraction) -> str:
    """Return stable fraction text."""
    return f"{value.numerator}/{value.denominator}"


def decimal_text(value: Fraction) -> str:
    """Return compact decimal text."""
    return f"{float(value):.17g}"


def word_text(word: tuple[int, ...]) -> str:
    """Return compact bit text."""
    return "".join(str(bit) for bit in word)


def trajectory(seed: int, steps: int) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Return accelerated trajectory values and parity word."""
    if seed <= 0:
        raise ValueError("seed must be positive")
    if steps <= 0:
        raise ValueError("steps must be positive")
    values = [seed]
    bits: list[int] = []
    value = seed
    for _ in range(steps):
        bits.append(value & 1)
        value = accelerated_collatz_step(value)
        values.append(value)
    return tuple(values), tuple(bits)


def hamming_distance(left: tuple[int, ...], right: tuple[int, ...]) -> int:
    """Return Hamming distance for equal-length words."""
    if len(left) != len(right):
        raise ValueError("words must have equal length")
    return sum(a != b for a, b in zip(left, right, strict=True))


def nearest_ab_rotation(word: tuple[int, ...], odd_steps: int) -> tuple[int, tuple[int, ...], int]:
    """Return ``(distance, AB rotation, shift)`` nearest to ``word``."""
    ab_word = uniform_ab_parity_vector(len(word), odd_steps)
    best_distance: int | None = None
    best_word: tuple[int, ...] | None = None
    best_shift = 0
    for shift in range(len(word)):
        rotation = rotate_parity_vector(ab_word, shift)
        distance = hamming_distance(word, rotation)
        if best_distance is None or (distance, shift) < (best_distance, best_shift):
            best_distance = distance
            best_word = rotation
            best_shift = shift
    if best_distance is None or best_word is None:
        raise RuntimeError("no AB rotation found")
    return best_distance, best_word, best_shift


def effective_ab_ceiling(length: int, odd_steps: int) -> Fraction | None:
    """Return the ending-zero AB effective ceiling, if available."""
    try:
        ab = best_effective_ab_row_ceiling(length, odd_steps, ending_zero_only=True)
    except ValueError:
        return None
    return None if ab is None else ab.ceiling.ceiling


def residue_agreement_bits(left: int, right: int, *, max_bits: int) -> int:
    """Return the number of low bits shared by two residues."""
    diff = left ^ right
    if diff == 0:
        return max_bits
    return min(max_bits, (diff & -diff).bit_length() - 1)


def build_record(
    *,
    seed: int,
    steps: int,
    values: tuple[int, ...],
    window: EffectiveCeilingWindow,
    ab_ceiling: Fraction,
    ratio: Fraction,
    loss_ratio: Fraction,
    min_distance: int,
    nearest_word: tuple[int, ...],
    nearest_shift: int,
) -> HandoffRecord:
    """Build a selected-window record."""
    word = window.ceiling.word
    limiter = window.ceiling.limiting_prefix
    local_residue = parity_cylinder_residue(word)
    modulus = 1 << len(word)
    actual_local_residue = values[window.start] % modulus
    limiter_ratio = Fraction(limiter.length, len(word))
    limiter_phase = (window.start + limiter.length) % len(word)
    certificate_key = (
        f"row={len(word)},{sum(word)};"
        f"shift={nearest_shift};"
        f"lim={limiter.length},{limiter.odd_steps};"
        f"limphase={limiter_phase}"
    )
    return HandoffRecord(
        seed=seed,
        steps=steps,
        start=window.start,
        stop=window.stop,
        length=len(word),
        odd_steps=sum(word),
        start_value=values[window.start],
        end_value=values[window.stop],
        trajectory_over_ab=decimal_text(ratio),
        loss_over_ab=decimal_text(loss_ratio),
        min_ab_hamming=min_distance,
        nearest_ab_shift=nearest_shift,
        limiter_length=limiter.length,
        limiter_odd_steps=limiter.odd_steps,
        limiter_ratio=decimal_text(limiter_ratio),
        limiter_phase=limiter_phase,
        local_residue=local_residue,
        actual_local_residue=actual_local_residue,
        residue_match=local_residue == actual_local_residue,
        certificate_key=certificate_key,
        word=word_text(word),
        nearest_ab_word=word_text(nearest_word),
        limiting_prefix_word=word_text(limiter.word),
    )


def select_records_for_seed(
    seed: int,
    *,
    steps: int,
    max_window_length: int,
    min_ratio: Fraction,
    max_hamming: int,
    max_records: int,
    progress_interval: int,
) -> tuple[SeedSummary, tuple[HandoffRecord, ...], tuple[PairRecord, ...]]:
    """Return selected records and repeat-key diagnostics for one seed."""
    print(
        f"[seed] seed={seed} steps={steps} max_window_length={max_window_length} "
        f"min_ratio={float(min_ratio):.6g} max_hamming={max_hamming}",
        flush=True,
    )
    values, bits = trajectory(seed, steps)
    ab_cache: dict[tuple[int, int], Fraction | None] = {}
    records: list[HandoffRecord] = []
    windows_seen = 0
    comparable_windows = 0
    low_loss_windows = 0
    near_ab_windows = 0
    started = monotonic()

    for window in effective_ending_zero_windows(bits, max_length=max_window_length):
        windows_seen += 1
        row = (window.ceiling.length, window.ceiling.odd_steps)
        if row not in ab_cache:
            ab_cache[row] = effective_ab_ceiling(*row)
        ab_ceiling = ab_cache[row]
        if ab_ceiling is None:
            continue

        comparable_windows += 1
        ratio = window.ceiling.ceiling / ab_ceiling
        loss_ratio = 1 - ratio
        min_distance, nearest_word, nearest_shift = nearest_ab_rotation(
            window.ceiling.word,
            window.ceiling.odd_steps,
        )
        is_low_loss = ratio >= min_ratio
        is_near_ab = min_distance <= max_hamming
        if is_low_loss:
            low_loss_windows += 1
        if is_near_ab:
            near_ab_windows += 1
        if (is_low_loss or is_near_ab) and len(records) < max_records:
            records.append(
                build_record(
                    seed=seed,
                    steps=steps,
                    values=values,
                    window=window,
                    ab_ceiling=ab_ceiling,
                    ratio=ratio,
                    loss_ratio=loss_ratio,
                    min_distance=min_distance,
                    nearest_word=nearest_word,
                    nearest_shift=nearest_shift,
                )
            )

        if progress_interval > 0 and windows_seen % progress_interval == 0:
            print(
                f"[heartbeat] seed={seed} windows={windows_seen} comparable={comparable_windows} "
                f"selected={len(records)} elapsed={monotonic() - started:.2f}s",
                flush=True,
            )

    pairs = repeated_key_pairs(seed, tuple(records))
    max_agreement = max((pair.residue_agreement_bits for pair in pairs), default=0)
    print(
        f"[seed-done] seed={seed} windows={windows_seen} comparable={comparable_windows} "
        f"selected={len(records)} low_loss={low_loss_windows} near_ab={near_ab_windows} "
        f"repeated_keys={len(pairs)} elapsed={monotonic() - started:.2f}s",
        flush=True,
    )
    return (
        SeedSummary(
            seed=seed,
            windows_seen=windows_seen,
            comparable_windows=comparable_windows,
            selected_windows=len(records),
            low_loss_windows=low_loss_windows,
            near_ab_windows=near_ab_windows,
            repeated_keys=len(pairs),
            max_residue_agreement_bits=max_agreement,
        ),
        tuple(records),
        pairs,
    )


def repeated_key_pairs(seed: int, records: tuple[HandoffRecord, ...]) -> tuple[PairRecord, ...]:
    """Return adjacent repeated certificate-key diagnostics."""
    by_key: dict[str, list[HandoffRecord]] = {}
    for record in records:
        by_key.setdefault(record.certificate_key, []).append(record)

    pairs: list[PairRecord] = []
    for key, key_records in sorted(by_key.items()):
        if len(key_records) < 2:
            continue
        for first, second in zip(key_records, key_records[1:], strict=False):
            max_bits = min(first.length, second.length)
            pairs.append(
                PairRecord(
                    seed=seed,
                    certificate_key=key,
                    first_start=first.start,
                    second_start=second.start,
                    first_stop=first.stop,
                    second_stop=second.stop,
                    same_start_value=first.start_value == second.start_value,
                    first_start_value=first.start_value,
                    second_start_value=second.start_value,
                    first_local_residue=first.local_residue,
                    second_local_residue=second.local_residue,
                    residue_agreement_bits=residue_agreement_bits(
                        first.local_residue,
                        second.local_residue,
                        max_bits=max_bits,
                    ),
                )
            )
    return tuple(pairs)


def write_csv(path: Path, rows: list[object], fields: tuple[str, ...]) -> None:
    """Write dataclass rows to CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for row in rows:
            writer.writerow({field: getattr(row, field) for field in fields})


def write_summary(
    path: Path,
    *,
    windows_output: Path,
    pairs_output: Path,
    summaries: tuple[SeedSummary, ...],
    command: str,
) -> None:
    """Write Markdown summary."""
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Prefix AB Handoff Falsifier",
        "",
        "Status: completed",
        "",
        f"Command: `{command}`",
        f"Windows CSV: `{windows_output}`",
        f"Pairs CSV: `{pairs_output}`",
        "",
        "## Counts",
        "",
        "| seed | windows | comparable | selected | low-loss | near-AB | repeated keys | max residue agreement bits |",
        "|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for summary in summaries:
        lines.append(
            f"| {summary.seed} | {summary.windows_seen} | {summary.comparable_windows} | "
            f"{summary.selected_windows} | {summary.low_loss_windows} | "
            f"{summary.near_ab_windows} | {summary.repeated_keys} | "
            f"{summary.max_residue_agreement_bits} |"
        )
    lines.extend(
        [
            "",
            "## Read",
            "",
            "This is a fast-falsification probe for U-Handoff.  It selects windows "
            "that are low-loss or near an AB rotation and records AB phase, "
            "limiter phase, local parity-cylinder residue, and repeated "
            "certificate-key pairs.  Many selected windows with no repeated "
            "keys or weak residue agreement would be evidence against the "
            "simplest phase-locking handoff theorem.",
            "",
        ]
    )
    path.write_text("\n".join(lines))


def build_parser() -> argparse.ArgumentParser:
    """Build CLI parser."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, action="append", required=True)
    parser.add_argument("--steps", type=int, default=256)
    parser.add_argument("--max-window-length", type=int, default=128)
    parser.add_argument("--min-ratio", type=parse_fraction, default=Fraction(9, 10))
    parser.add_argument("--max-hamming", type=int, default=2)
    parser.add_argument("--max-records-per-seed", type=int, default=500)
    parser.add_argument("--windows-output", type=Path, required=True)
    parser.add_argument("--pairs-output", type=Path, required=True)
    parser.add_argument("--summary", type=Path, required=True)
    parser.add_argument("--progress-interval", type=int, default=10_000)
    return parser


def main(argv: list[str] | None = None) -> int:
    """Run the probe."""
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.max_hamming < 0:
        raise SystemExit("--max-hamming must be nonnegative")
    started = monotonic()
    print(
        f"[start] seeds={args.seed} steps={args.steps} max_window_length={args.max_window_length}",
        flush=True,
    )
    summaries: list[SeedSummary] = []
    records: list[HandoffRecord] = []
    pairs: list[PairRecord] = []
    for seed in args.seed:
        summary, seed_records, seed_pairs = select_records_for_seed(
            seed,
            steps=args.steps,
            max_window_length=args.max_window_length,
            min_ratio=args.min_ratio,
            max_hamming=args.max_hamming,
            max_records=args.max_records_per_seed,
            progress_interval=args.progress_interval,
        )
        summaries.append(summary)
        records.extend(seed_records)
        pairs.extend(seed_pairs)

    write_csv(args.windows_output, records, tuple(HandoffRecord.__dataclass_fields__))
    write_csv(args.pairs_output, pairs, tuple(PairRecord.__dataclass_fields__))
    write_summary(
        args.summary,
        windows_output=args.windows_output,
        pairs_output=args.pairs_output,
        summaries=tuple(summaries),
        command=" ".join(sys.argv),
    )
    print(
        f"[done] records={len(records)} pairs={len(pairs)} summary={args.summary} elapsed={monotonic() - started:.2f}s",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
