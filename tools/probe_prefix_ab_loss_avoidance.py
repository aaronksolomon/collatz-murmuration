"""Scan trajectory windows for first AB effective-loss threshold crossings."""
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


@dataclass(frozen=True)
class AvoidanceRecord:
    """One selected trajectory-window loss record."""

    record_type: str
    seed: int
    steps: int
    max_window_length: int
    threshold_loss: str
    threshold_ratio: str
    crossed: bool
    avoidance_steps: int
    start: int
    stop: int
    length: int
    odd_steps: int
    trajectory_ceiling: str
    ab_ceiling: str
    trajectory_over_ab: str
    loss_over_ab: str
    min_ab_hamming: int
    nearest_ab_shift: int
    word: str
    nearest_ab_word: str
    limiting_prefix_length: int
    limiting_prefix_word: str


@dataclass(frozen=True)
class SeedResult:
    """Selected avoidance records plus scan counts for one seed."""

    seed: int
    windows_seen: int
    comparable_windows: int
    skipped_no_ab: int
    records: tuple[AvoidanceRecord, ...]


def parse_fraction(text: str) -> Fraction:
    """Parse a decimal or rational threshold."""
    value = Fraction(text)
    if value < 0 or value > 1:
        raise argparse.ArgumentTypeError("thresholds must be between 0 and 1")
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


def word_text(word: tuple[int, ...] | None) -> str:
    """Return compact bit text."""
    if word is None:
        return ""
    return "".join(str(bit) for bit in word)


def trajectory_word(seed: int, steps: int) -> tuple[int, ...]:
    """Return the accelerated Collatz parity word for ``steps`` iterates."""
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
    """Return the ending-zero AB effective ceiling, if the row is AB-representable."""
    try:
        ab = best_effective_ab_row_ceiling(length, odd_steps, ending_zero_only=True)
    except ValueError:
        return None
    return None if ab is None else ab.ceiling.ceiling


def build_record(
    *,
    record_type: str,
    seed: int,
    steps: int,
    max_window_length: int,
    threshold_loss: Fraction | None,
    window: EffectiveCeilingWindow | None,
    ab_ceiling: Fraction | None,
) -> AvoidanceRecord:
    """Build a CSV-ready selected-window record."""
    if threshold_loss is None:
        threshold_ratio: Fraction | None = None
    else:
        threshold_ratio = 1 - threshold_loss

    if window is None or ab_ceiling is None:
        return AvoidanceRecord(
            record_type=record_type,
            seed=seed,
            steps=steps,
            max_window_length=max_window_length,
            threshold_loss=fraction_text(threshold_loss),
            threshold_ratio=fraction_text(threshold_ratio),
            crossed=False,
            avoidance_steps=steps,
            start=-1,
            stop=-1,
            length=0,
            odd_steps=0,
            trajectory_ceiling="",
            ab_ceiling="",
            trajectory_over_ab="",
            loss_over_ab="",
            min_ab_hamming=-1,
            nearest_ab_shift=-1,
            word="",
            nearest_ab_word="",
            limiting_prefix_length=0,
            limiting_prefix_word="",
        )

    trajectory_ceiling = window.ceiling.ceiling
    ratio = trajectory_ceiling / ab_ceiling
    loss_ratio = 1 - ratio
    distance, nearest_word, nearest_shift = nearest_ab_rotation(
        window.ceiling.word,
        window.ceiling.odd_steps,
    )
    return AvoidanceRecord(
        record_type=record_type,
        seed=seed,
        steps=steps,
        max_window_length=max_window_length,
        threshold_loss=fraction_text(threshold_loss),
        threshold_ratio=fraction_text(threshold_ratio),
        crossed=True,
        avoidance_steps=window.stop,
        start=window.start,
        stop=window.stop,
        length=window.ceiling.length,
        odd_steps=window.ceiling.odd_steps,
        trajectory_ceiling=fraction_text(trajectory_ceiling),
        ab_ceiling=fraction_text(ab_ceiling),
        trajectory_over_ab=decimal_text(ratio),
        loss_over_ab=decimal_text(loss_ratio),
        min_ab_hamming=distance,
        nearest_ab_shift=nearest_shift,
        word=word_text(window.ceiling.word),
        nearest_ab_word=word_text(nearest_word),
        limiting_prefix_length=window.ceiling.limiting_prefix.length,
        limiting_prefix_word=word_text(window.ceiling.limiting_prefix.word),
    )


def scan_seed(  # noqa: C901
    seed: int,
    *,
    steps: int,
    max_window_length: int,
    thresholds: tuple[Fraction, ...],
    progress_interval: int,
    stop_after_all_crossed: bool,
) -> SeedResult:
    """Scan one trajectory for first loss-threshold crossings."""
    print(f"[seed] start seed={seed} steps={steps} max_window_length={max_window_length}", flush=True)
    word = trajectory_word(seed, steps)
    ab_cache: dict[tuple[int, int], Fraction | None] = {}
    first_crossing: dict[Fraction, tuple[EffectiveCeilingWindow, Fraction] | None] = {
        threshold: None for threshold in thresholds
    }
    best_loss: tuple[Fraction, EffectiveCeilingWindow, Fraction] | None = None
    windows_seen = 0
    comparable_windows = 0
    skipped_no_ab = 0
    started = monotonic()

    for window in effective_ending_zero_windows(word, max_length=max_window_length):
        windows_seen += 1
        row = (window.ceiling.length, window.ceiling.odd_steps)
        if row not in ab_cache:
            ab_cache[row] = effective_ab_ceiling(*row)
        ab_ceiling = ab_cache[row]
        if ab_ceiling is None:
            skipped_no_ab += 1
            continue

        comparable_windows += 1
        ratio = window.ceiling.ceiling / ab_ceiling
        loss_ratio = 1 - ratio
        if best_loss is None or loss_ratio > best_loss[0]:
            best_loss = (loss_ratio, window, ab_ceiling)

        for threshold in thresholds:
            if first_crossing[threshold] is None and loss_ratio >= threshold:
                first_crossing[threshold] = (window, ab_ceiling)
                print(
                    f"[crossing] seed={seed} threshold={float(threshold):.3f} "
                    f"window=[{window.start},{window.stop}) row=({row[0]},{row[1]}) "
                    f"loss_over_ab={float(loss_ratio):.6g}",
                    flush=True,
                )

        if stop_after_all_crossed and all(first_crossing[threshold] is not None for threshold in thresholds):
            print(
                f"[seed-stop] seed={seed} all_thresholds_crossed_at={window.stop} windows={windows_seen}",
                flush=True,
            )
            break

        if progress_interval > 0 and windows_seen % progress_interval == 0:
            print(
                f"[heartbeat] seed={seed} windows={windows_seen} comparable={comparable_windows} "
                f"elapsed={monotonic() - started:.2f}s",
                flush=True,
            )

    records: list[AvoidanceRecord] = []
    for threshold in thresholds:
        selected = first_crossing[threshold]
        if selected is None:
            records.append(
                build_record(
                    record_type="first_crossing",
                    seed=seed,
                    steps=steps,
                    max_window_length=max_window_length,
                    threshold_loss=threshold,
                    window=None,
                    ab_ceiling=None,
                )
            )
        else:
            window, ab_ceiling = selected
            records.append(
                build_record(
                    record_type="first_crossing",
                    seed=seed,
                    steps=steps,
                    max_window_length=max_window_length,
                    threshold_loss=threshold,
                    window=window,
                    ab_ceiling=ab_ceiling,
                )
            )

    if best_loss is not None:
        _loss, window, ab_ceiling = best_loss
        records.append(
            build_record(
                record_type="best_loss",
                seed=seed,
                steps=steps,
                max_window_length=max_window_length,
                threshold_loss=None,
                window=window,
                ab_ceiling=ab_ceiling,
            )
        )

    print(
        f"[seed-done] seed={seed} windows={windows_seen} comparable={comparable_windows} "
        f"skipped_no_ab={skipped_no_ab} elapsed={monotonic() - started:.2f}s",
        flush=True,
    )
    return SeedResult(
        seed=seed,
        windows_seen=windows_seen,
        comparable_windows=comparable_windows,
        skipped_no_ab=skipped_no_ab,
        records=tuple(records),
    )


def write_csv(path: Path, records: list[AvoidanceRecord]) -> None:
    """Write selected records to CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = tuple(AvoidanceRecord.__dataclass_fields__)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for record in records:
            writer.writerow({field: getattr(record, field) for field in fields})


def write_summary(  # noqa: C901
    path: Path,
    *,
    output: Path,
    results: list[SeedResult],
    command: str,
    stdout_log: Path | None,
    stderr_log: Path | None,
    launch_script: Path | None,
    screen_session: str,
) -> None:
    """Write a Markdown summary."""
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Prefix AB Loss Avoidance Probe",
        "",
        "Status: completed",
        "",
        f"Command: `{command}`",
        f"CSV output: `{output}`",
    ]
    if launch_script is not None:
        lines.append(f"Launch script: `{launch_script}`")
    if screen_session:
        lines.append(f"Screen session: `{screen_session}`")
        lines.append(f"Status check: `screen -ls | rg {screen_session}`")
    if stdout_log is not None:
        lines.append(f"Stdout log: `{stdout_log}`")
    if stderr_log is not None:
        lines.append(f"Stderr log: `{stderr_log}`")

    lines.extend(
        [
            "",
            "## Scan Counts",
            "",
            "| seed | windows | comparable | skipped no AB |",
            "|---:|---:|---:|---:|",
        ]
    )
    for result in results:
        lines.append(
            f"| {result.seed} | {result.windows_seen} | {result.comparable_windows} | {result.skipped_no_ab} |"
        )

    lines.extend(
        [
            "",
            "## First Crossings",
            "",
            "| seed | loss threshold | crossed | avoidance steps | window | row | traj / AB | loss / AB | Hamming |",
            "|---:|---:|---|---:|---:|---:|---:|---:|---:|",
        ]
    )
    for result in results:
        for record in result.records:
            if record.record_type != "first_crossing":
                continue
            lines.append(
                f"| {record.seed} | `{record.threshold_loss}` | "
                f"{'yes' if record.crossed else 'no'} | {record.avoidance_steps} | "
                f"`[{record.start},{record.stop})` | `({record.length},{record.odd_steps})` | "
                f"{record.trajectory_over_ab or ''} | {record.loss_over_ab or ''} | "
                f"{record.min_ab_hamming if record.min_ab_hamming >= 0 else ''} |"
            )

    lines.extend(
        [
            "",
            "## Most Lossy Windows",
            "",
            "| seed | window | row | traj / AB | loss / AB | Hamming | limiting prefix |",
            "|---:|---:|---:|---:|---:|---:|---:|",
        ]
    )
    for result in results:
        for record in result.records:
            if record.record_type != "best_loss":
                continue
            lines.append(
                f"| {record.seed} | `[{record.start},{record.stop})` | "
                f"`({record.length},{record.odd_steps})` | {record.trajectory_over_ab} | "
                f"{record.loss_over_ab} | {record.min_ab_hamming} | "
                f"`{record.limiting_prefix_length}` |"
            )

    lines.extend(
        [
            "",
            "## Read",
            "",
            "This is a fast-fail scan for the loss branch.  Long avoidance of mild "
            "thresholds would weaken the approach; early crossings mean ordinary "
            "large-start trajectories quickly expose prefix AB effective loss.",
            "",
        ]
    )
    path.write_text("\n".join(lines))


def build_parser() -> argparse.ArgumentParser:
    """Build CLI parser."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, action="append", required=True, help="trajectory seed")
    parser.add_argument("--steps", type=int, default=1024, help="accelerated steps per seed")
    parser.add_argument(
        "--max-window-length",
        type=int,
        default=256,
        help="maximum ending-zero window length",
    )
    parser.add_argument(
        "--loss-threshold",
        type=parse_fraction,
        action="append",
        default=[],
        help="loss/AB threshold such as 0.05; repeatable",
    )
    parser.add_argument("--output", type=Path, required=True, help="CSV output path")
    parser.add_argument("--summary", type=Path, required=True, help="Markdown summary path")
    parser.add_argument("--stdout-log", type=Path, help="stdout log path to record in summary")
    parser.add_argument("--stderr-log", type=Path, help="stderr log path to record in summary")
    parser.add_argument("--launch-script", type=Path, help="launch script path to record in summary")
    parser.add_argument("--screen-session", default="", help="screen session name to record in summary")
    parser.add_argument(
        "--progress-interval",
        type=int,
        default=25_000,
        help="heartbeat interval in scanned windows",
    )
    parser.add_argument(
        "--stop-after-all-crossed",
        action="store_true",
        help="stop each seed once every requested loss threshold has crossed",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """Run the probe."""
    parser = build_parser()
    args = parser.parse_args(argv)
    thresholds = tuple(args.loss_threshold or [Fraction(1, 20), Fraction(1, 10), Fraction(1, 4), Fraction(1, 2)])
    started = monotonic()
    print(
        f"[start] seeds={args.seed} steps={args.steps} max_window_length={args.max_window_length} "
        f"thresholds={[float(item) for item in thresholds]}",
        flush=True,
    )
    results = [
        scan_seed(
            seed,
            steps=args.steps,
            max_window_length=args.max_window_length,
            thresholds=thresholds,
            progress_interval=args.progress_interval,
            stop_after_all_crossed=args.stop_after_all_crossed,
        )
        for seed in args.seed
    ]
    records = [record for result in results for record in result.records]
    write_csv(args.output, records)
    write_summary(
        args.summary,
        output=args.output,
        results=results,
        command=" ".join(sys.argv),
        stdout_log=args.stdout_log,
        stderr_log=args.stderr_log,
        launch_script=args.launch_script,
        screen_session=args.screen_session,
    )
    print(
        f"[done] records={len(records)} output={args.output} summary={args.summary} "
        f"elapsed={monotonic() - started:.2f}s",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
