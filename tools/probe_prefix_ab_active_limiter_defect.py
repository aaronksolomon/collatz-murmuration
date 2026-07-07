"""Probe active-limiter compression and migration defects for prefix windows."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import math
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
    PrefixCeiling,
    effective_ending_zero_windows,
    effective_no_drop_ceiling,
    incremental_prefix_ceilings,
)


@dataclass(frozen=True)
class AbEnvelope:
    """Best ending-zero AB envelope for one row."""

    length: int
    odd_steps: int
    phase: int
    word: tuple[int, ...]
    ceiling: Fraction
    active_times: tuple[int, ...]


@dataclass(frozen=True)
class ActiveDefectRecord:
    """One selected trajectory-window active-limiter decomposition."""

    seed: int
    steps: int
    start: int
    stop: int
    length: int
    odd_steps: int
    start_value: int
    end_value: int
    start_end_ratio: str
    f_eff: str
    f_ab: str
    actual_loss: str
    actual_log_loss: str
    active_defect: str
    migration_defect: str
    active_log_defect: str
    active_explained_fraction: str
    migration_fraction: str
    split_valid: bool
    active_defined_count: int
    active_total_count: int
    active_limiter_times: str
    active_min_time: int
    actual_limiter_time: int
    limiter_overlap: bool
    best_ab_phase: int
    global_phase_cocycle: int
    nearest_ab_hamming: int
    nearest_ab_shift: int
    phase_gap: int
    transport_defect: int
    prefix_width: str
    ab_prefix_width: str
    word: str
    best_ab_word: str
    actual_limiter_word: str


@dataclass(frozen=True)
class SeedSummary:
    """Summary counts for one seed."""

    seed: int
    windows_seen: int
    comparable_windows: int
    selected_windows: int
    valid_splits: int
    limiter_overlaps: int
    mean_active_fraction: str
    mean_migration_fraction: str


def parse_fraction(text: str) -> Fraction:
    """Parse a decimal or rational threshold."""
    value = Fraction(text)
    if value < 0:
        raise argparse.ArgumentTypeError("value must be nonnegative")
    return value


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


def log_ratio_text(numerator: Fraction, denominator: Fraction) -> str:
    """Return log(numerator / denominator) as compact decimal text."""
    if numerator <= 0 or denominator <= 0:
        return ""
    return f"{math.log(float(numerator / denominator)):.17g}"


def word_text(word: tuple[int, ...]) -> str:
    """Return compact bit text."""
    return "".join(str(bit) for bit in word)


def trajectory(seed: int, steps: int) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Return accelerated Collatz values and parity word."""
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


def nearest_ab_rotation(word: tuple[int, ...], odd_steps: int) -> tuple[int, int]:
    """Return ``(distance, shift)`` for the nearest AB rotation."""
    ab_word = uniform_ab_parity_vector(len(word), odd_steps)
    best: tuple[int, int] | None = None
    for shift in range(len(word)):
        rotation = rotate_parity_vector(ab_word, shift)
        candidate = (hamming_distance(word, rotation), shift)
        if best is None or candidate < best:
            best = candidate
    if best is None:
        raise RuntimeError("no AB rotation found")
    return best


def prefix_ceiling_by_length(word: tuple[int, ...]) -> dict[int, PrefixCeiling]:
    """Return positive-denominator prefix ceilings keyed by prefix length."""
    return {prefix.length: prefix for prefix in incremental_prefix_ceilings(word)}


def best_ab_envelope(length: int, odd_steps: int) -> AbEnvelope | None:
    """Return the best ending-zero AB envelope for one row."""
    try:
        ab_word = uniform_ab_parity_vector(length, odd_steps)
    except ValueError:
        return None

    best_phase = -1
    best_word: tuple[int, ...] | None = None
    best_ceiling: Fraction | None = None
    best_times: tuple[int, ...] = ()
    for phase in range(length):
        rotation = rotate_parity_vector(ab_word, phase)
        if rotation[-1] != 0:
            continue
        effective = effective_no_drop_ceiling(rotation)
        if effective is None:
            continue
        ceiling = effective.ceiling
        times = tuple(prefix.length for prefix in incremental_prefix_ceilings(rotation) if prefix.ceiling == ceiling)
        if best_ceiling is None or (ceiling, len(times), -phase) > (
            best_ceiling,
            len(best_times),
            -best_phase,
        ):
            best_phase = phase
            best_word = rotation
            best_ceiling = ceiling
            best_times = times

    if best_word is None or best_ceiling is None:
        return None
    return AbEnvelope(
        length=length,
        odd_steps=odd_steps,
        phase=best_phase,
        word=best_word,
        ceiling=best_ceiling,
        active_times=best_times,
    )


def one_positions(word: tuple[int, ...]) -> tuple[int, ...]:
    """Return one-bit positions."""
    return tuple(index for index, bit in enumerate(word) if bit)


def transport_defect(word: tuple[int, ...], reference: tuple[int, ...]) -> int:
    """Return unweighted one-mass transport distance to a reference word."""
    return sum(abs(left - right) for left, right in zip(one_positions(word), one_positions(reference), strict=True))


def prefix_width(word: tuple[int, ...]) -> Fraction:
    """Return balanced prefix-count width for a fixed row word."""
    length = len(word)
    odd_steps = sum(word)
    running = 0
    values = [Fraction(0)]
    for stop, bit in enumerate(word, start=1):
        running += bit
        values.append(Fraction(running * length - odd_steps * stop, length))
    return max(values) - min(values)


def phase_gap(left: int, right: int, modulus: int) -> int:
    """Return circular distance between phases."""
    gap = abs((left - right) % modulus)
    return min(gap, modulus - gap)


def build_record(
    *,
    seed: int,
    steps: int,
    values: tuple[int, ...],
    window: EffectiveCeilingWindow,
    envelope: AbEnvelope,
) -> ActiveDefectRecord:
    """Build one active-limiter decomposition record."""
    word = window.ceiling.word
    profile = prefix_ceiling_by_length(word)
    active_values = [profile[time] for time in envelope.active_times if time in profile]
    f_eff = window.ceiling.ceiling
    f_ab = envelope.ceiling
    actual_loss = f_ab - f_eff
    split_valid = bool(active_values)
    if split_valid:
        active_min = min(active_values, key=lambda item: (item.ceiling, item.length))
        active_defect: Fraction | None = f_ab - active_min.ceiling
        migration_defect: Fraction | None = active_min.ceiling - f_eff
        active_explained = None if actual_loss == 0 else active_defect / actual_loss
        migration_fraction = None if actual_loss == 0 else migration_defect / actual_loss
        active_log_text = log_ratio_text(f_ab, active_min.ceiling)
        active_min_time = active_min.length
    else:
        active_defect = None
        migration_defect = None
        active_explained = None
        migration_fraction = None
        active_log_text = ""
        active_min_time = 0

    nearest_distance, nearest_shift = nearest_ab_rotation(word, sum(word))
    global_phase = (envelope.phase - window.start) % len(word)
    limiter = window.ceiling.limiting_prefix
    limiter_overlap = limiter.length in envelope.active_times
    start_value = values[window.start]
    end_value = values[window.stop]
    start_end_ratio = Fraction(end_value, start_value)
    return ActiveDefectRecord(
        seed=seed,
        steps=steps,
        start=window.start,
        stop=window.stop,
        length=len(word),
        odd_steps=sum(word),
        start_value=start_value,
        end_value=end_value,
        start_end_ratio=decimal_text(start_end_ratio),
        f_eff=fraction_text(f_eff),
        f_ab=fraction_text(f_ab),
        actual_loss=fraction_text(actual_loss),
        actual_log_loss=log_ratio_text(f_ab, f_eff),
        active_defect=fraction_text(active_defect),
        migration_defect=fraction_text(migration_defect),
        active_log_defect=active_log_text,
        active_explained_fraction=decimal_text(active_explained),
        migration_fraction=decimal_text(migration_fraction),
        split_valid=split_valid,
        active_defined_count=len(active_values),
        active_total_count=len(envelope.active_times),
        active_limiter_times=";".join(str(time) for time in envelope.active_times),
        active_min_time=active_min_time,
        actual_limiter_time=limiter.length,
        limiter_overlap=limiter_overlap,
        best_ab_phase=envelope.phase,
        global_phase_cocycle=global_phase,
        nearest_ab_hamming=nearest_distance,
        nearest_ab_shift=nearest_shift,
        phase_gap=phase_gap(envelope.phase, nearest_shift, len(word)),
        transport_defect=transport_defect(word, envelope.word),
        prefix_width=decimal_text(prefix_width(word)),
        ab_prefix_width=decimal_text(prefix_width(envelope.word)),
        word=word_text(word),
        best_ab_word=word_text(envelope.word),
        actual_limiter_word=word_text(limiter.word),
    )


def should_select(
    window: EffectiveCeilingWindow,
    envelope: AbEnvelope,
    *,
    min_ratio: Fraction,
    max_hamming: int,
) -> bool:
    """Return whether a window should be emitted."""
    ratio = window.ceiling.ceiling / envelope.ceiling
    if ratio >= min_ratio:
        return True
    nearest_distance, _nearest_shift = nearest_ab_rotation(window.ceiling.word, window.ceiling.odd_steps)
    return nearest_distance <= max_hamming


def scan_seed(
    seed: int,
    *,
    steps: int,
    max_window_length: int,
    min_ratio: Fraction,
    max_hamming: int,
    max_records: int,
    progress_interval: int,
) -> tuple[SeedSummary, tuple[ActiveDefectRecord, ...]]:
    """Scan one seed and return selected active-limiter records."""
    print(
        f"[seed] seed={seed} steps={steps} max_window_length={max_window_length} "
        f"min_ratio={float(min_ratio):.6g} max_hamming={max_hamming}",
        flush=True,
    )
    values, bits = trajectory(seed, steps)
    envelope_cache: dict[tuple[int, int], AbEnvelope | None] = {}
    records: list[ActiveDefectRecord] = []
    windows_seen = 0
    comparable_windows = 0
    started = monotonic()

    for window in effective_ending_zero_windows(bits, max_length=max_window_length):
        windows_seen += 1
        row = (window.ceiling.length, window.ceiling.odd_steps)
        if row not in envelope_cache:
            envelope_cache[row] = best_ab_envelope(*row)
        envelope = envelope_cache[row]
        if envelope is None:
            continue
        comparable_windows += 1
        if len(records) < max_records and should_select(
            window,
            envelope,
            min_ratio=min_ratio,
            max_hamming=max_hamming,
        ):
            record = build_record(
                seed=seed,
                steps=steps,
                values=values,
                window=window,
                envelope=envelope,
            )
            records.append(record)
            print(
                f"[record] seed={seed} window=[{record.start},{record.stop}) "
                f"row=({record.length},{record.odd_steps}) "
                f"loss={record.actual_loss} active={record.active_defect} "
                f"migration={record.migration_defect}",
                flush=True,
            )

        if progress_interval > 0 and windows_seen % progress_interval == 0:
            print(
                f"[heartbeat] seed={seed} windows={windows_seen} comparable={comparable_windows} "
                f"selected={len(records)} elapsed={monotonic() - started:.2f}s",
                flush=True,
            )

    valid_records = [record for record in records if record.split_valid]
    active_fractions = [
        Fraction(record.active_explained_fraction) for record in valid_records if record.active_explained_fraction
    ]
    migration_fractions = [Fraction(record.migration_fraction) for record in valid_records if record.migration_fraction]
    summary = SeedSummary(
        seed=seed,
        windows_seen=windows_seen,
        comparable_windows=comparable_windows,
        selected_windows=len(records),
        valid_splits=len(valid_records),
        limiter_overlaps=sum(record.limiter_overlap for record in records),
        mean_active_fraction=decimal_text(mean_fraction(active_fractions)),
        mean_migration_fraction=decimal_text(mean_fraction(migration_fractions)),
    )
    print(
        f"[seed-done] seed={seed} windows={windows_seen} comparable={comparable_windows} "
        f"selected={len(records)} valid_splits={summary.valid_splits} "
        f"elapsed={monotonic() - started:.2f}s",
        flush=True,
    )
    return summary, tuple(records)


def mean_fraction(values: list[Fraction]) -> Fraction | None:
    """Return mean of fractions, if any."""
    if not values:
        return None
    return sum(values, start=Fraction(0)) / len(values)


def write_csv(path: Path, records: list[object], fields: tuple[str, ...]) -> None:
    """Write dataclass records to CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for record in records:
            writer.writerow({field: getattr(record, field) for field in fields})


def write_summary(
    path: Path,
    *,
    output: Path,
    summaries: tuple[SeedSummary, ...],
    command: str,
    launch_script: Path | None,
    stdout_log: Path | None,
    stderr_log: Path | None,
    screen_session: str,
) -> None:
    """Write Markdown summary."""
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Prefix AB Active-Limiter Defect Probe",
        "",
        "Status: completed",
        "",
        f"Command: `{command}`",
        f"CSV output: `{output}`",
    ]
    if launch_script is not None:
        lines.append(f"Launch script: `{launch_script}`")
    if screen_session:
        lines.append(f"Launch command: `screen -dmS {screen_session} /bin/zsh {launch_script}`")
        lines.append(f"Status check: `screen -ls | rg {screen_session}`")
    if stdout_log is not None:
        lines.append(f"Stdout log: `{stdout_log}`")
    if stderr_log is not None:
        lines.append(f"Stderr log: `{stderr_log}`")
    lines.extend(
        [
            "",
            "## Counts",
            "",
            "| seed | windows | comparable | selected | valid splits | limiter overlaps | "
            "mean active fraction | mean migration fraction |",
            "|---:|---:|---:|---:|---:|---:|---:|---:|",
        ]
    )
    for summary in summaries:
        lines.append(
            f"| {summary.seed} | {summary.windows_seen} | {summary.comparable_windows} | "
            f"{summary.selected_windows} | {summary.valid_splits} | "
            f"{summary.limiter_overlaps} | {summary.mean_active_fraction} | "
            f"{summary.mean_migration_fraction} |"
        )
    lines.extend(
        [
            "",
            "## Read",
            "",
            "This probe decomposes effective AB loss into active-limiter compression "
            "defect plus limiter migration where the observed word has defined "
            "prefix ceilings at the AB active limiter times.  The split is "
            "marked invalid when no AB active limiter time is subcritical for "
            "the observed word.",
            "",
        ]
    )
    path.write_text("\n".join(lines))


def build_parser() -> argparse.ArgumentParser:
    """Build CLI parser."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, action="append", required=True)
    parser.add_argument("--steps", type=int, default=256)
    parser.add_argument("--max-window-length", type=int, default=96)
    parser.add_argument("--min-ratio", type=parse_fraction, default=Fraction(9, 10))
    parser.add_argument("--max-hamming", type=int, default=2)
    parser.add_argument("--max-records-per-seed", type=int, default=200)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--summary", type=Path, required=True)
    parser.add_argument("--launch-script", type=Path)
    parser.add_argument("--stdout-log", type=Path)
    parser.add_argument("--stderr-log", type=Path)
    parser.add_argument("--screen-session", default="")
    parser.add_argument("--progress-interval", type=int, default=5000)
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
    records: list[ActiveDefectRecord] = []
    for seed in args.seed:
        summary, seed_records = scan_seed(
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

    write_csv(args.output, records, tuple(ActiveDefectRecord.__dataclass_fields__))
    write_summary(
        args.summary,
        output=args.output,
        summaries=tuple(summaries),
        command=" ".join(sys.argv),
        launch_script=args.launch_script,
        stdout_log=args.stdout_log,
        stderr_log=args.stderr_log,
        screen_session=args.screen_session,
    )
    print(
        f"[done] records={len(records)} output={args.output} "
        f"summary={args.summary} elapsed={monotonic() - started:.2f}s",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
