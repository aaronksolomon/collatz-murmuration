"""Analyze the weighted downcrossing corridor for L5 records.

This reads L5 ridge-basin CSVs and computes the replacement spike quantities

    G_t = Y_t - A_t,
    wall = M - m_A - epsilon*m_A,

where Y_t is the integer shadow profile, A_t is the same-row AB profile, and
M = min_t Y_t.  The corridor survives exactly when every
G_t - wall >= 0 and M is in the theorem scale band.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from math import isfinite
from pathlib import Path
from statistics import median

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile
from collatz.cycles import uniform_ab_parity_vector
from tools.probe_high_suffix_escape import fraction_to_float, integer_shadow_values, parse_word


@dataclass(frozen=True)
class DowncrossingSummary:
    """Weighted downcrossing diagnostics for one record."""

    row: tuple[int, int]
    cap_bits: int
    suffix_start: int
    suffix_stop: int
    source_csv: str
    start: int
    m_over_ab_floor: float
    min_arg: int
    min_in_suffix: bool
    min_ab_height: float
    min_corridor_margin: float
    min_margin_arg: int
    min_margin_in_suffix: bool
    corridor_scale_pass: bool
    corridor_survives: bool
    high_suffix_escape: bool
    bad_interval_nonempty: bool
    negative_injection_count: int
    positive_injection_count: int
    matched_count: int
    negative_injection_weight: float
    positive_injection_weight: float
    net_injection_weight: float
    first_negative_after_min_distance: int | None
    level_failures: tuple[int, ...]
    max_recurrence_residual: float


def parse_bool(value: str) -> bool:
    """Parse the CSV bool encoding emitted by L5 probes."""
    return value in {"1", "True", "true"}


def profile(values: list[float]) -> str:
    """Return compact min/q50/q90/max profile."""
    finite = sorted(value for value in values if isfinite(value))
    if not finite:
        return "-"
    q90 = finite[round(0.9 * (len(finite) - 1))]
    return f"{finite[0]:.4f}/{median(finite):.4f}/{q90:.4f}/{finite[-1]:.4f}"


def int_profile(values: list[int]) -> str:
    """Return compact min/q50/q90/max profile for integers."""
    if not values:
        return "-"
    ordered = sorted(values)
    q90 = ordered[round(0.9 * (len(ordered) - 1))]
    return f"{ordered[0]}/{median(ordered):.1f}/{q90}/{ordered[-1]}"


def optional_int_profile(values: list[int | None]) -> str:
    """Return compact profile after dropping ``None``."""
    return int_profile([value for value in values if value is not None])


def side(index: int, start: int, stop: int) -> str:
    """Return suffix side label."""
    if start <= index < stop:
        return "suffix"
    if index < start:
        return "prefix"
    return "post"


def cyclic_distance(start: int, stop: int, length: int) -> int:
    """Return forward cyclic distance from ``start`` to ``stop``."""
    return (stop - start) % length


def score_record(
    row: dict[str, str],
    *,
    source_csv: Path,
    floor_gate: Fraction,
    epsilon: Fraction,
    levels: tuple[Fraction, ...],
) -> DowncrossingSummary:
    """Score one ridge-basin CSV row."""
    word = parse_word(row["word"])
    length = int(row["length"])
    odd_steps = int(row["odd_steps"])
    suffix_start = int(row["suffix_start"])
    suffix_stop = int(row["suffix_stop"])
    start = int(row["start"])
    if len(word) != length or sum(word) != odd_steps:
        raise ValueError("word row does not match length/odd_steps")

    ab_word = tuple(uniform_ab_parity_vector(length, odd_steps))
    ab_profile = cyclic_cocycle_profile(ab_word)
    ab_floor = ab_profile.floor_coordinate
    ab_values = ab_profile.fixed_points
    full_shadows = tuple(Fraction(value, 1) for value in integer_shadow_values(start, word))
    shadows = full_shadows[:-1]
    minimum = min(shadows)
    min_arg = shadows.index(minimum)
    gaps = tuple(shadow - ab_value for shadow, ab_value in zip(shadows, ab_values, strict=True))
    wall = minimum - ab_floor - epsilon * ab_floor
    margins = tuple(gap - wall for gap in gaps)
    min_margin = min(margins)
    min_margin_arg = margins.index(min_margin)
    m_over = minimum / ab_floor
    corridor_scale_pass = floor_gate <= m_over <= 1
    corridor_survives = corridor_scale_pass and min_margin >= 0

    negative_count = 0
    positive_count = 0
    matched_count = 0
    negative_weight = Fraction(0)
    positive_weight = Fraction(0)
    max_residual = Fraction(0)
    first_negative_after_min: int | None = None
    for index, (bit, ab_bit) in enumerate(zip(word, ab_word, strict=True)):
        gap = gaps[index]
        next_gap = gaps[index + 1] if index + 1 < length else full_shadows[-1] - ab_values[0]
        ab_value = ab_values[index]
        if (bit, ab_bit) == (0, 0):
            predicted = gap / 2
            matched_count += 1
        elif (bit, ab_bit) == (1, 1):
            predicted = 3 * gap / 2
            matched_count += 1
        elif (bit, ab_bit) == (1, 0):
            predicted = 3 * gap / 2 + ab_value + Fraction(1, 2)
            positive_count += 1
            positive_weight += ab_value / ab_floor
        else:
            predicted = gap / 2 - ab_value - Fraction(1, 2)
            negative_count += 1
            negative_weight += ab_value / ab_floor
            distance = cyclic_distance(min_arg, index, length)
            if distance > 0 and (first_negative_after_min is None or distance < first_negative_after_min):
                first_negative_after_min = distance
        max_residual = max(max_residual, abs(next_gap - predicted))

    heights = tuple((value - ab_floor) / ab_floor for value in ab_values)
    y_rel = tuple((shadow - minimum) / ab_floor for shadow in shadows)
    level_failures = []
    for level in levels:
        for index, height in enumerate(heights):
            if height >= level and y_rel[index] < level - epsilon:
                level_failures.append(index)
                break

    return DowncrossingSummary(
        row=(length, odd_steps),
        cap_bits=int(row["cap_bits"]),
        suffix_start=suffix_start,
        suffix_stop=suffix_stop,
        source_csv=str(source_csv),
        start=start,
        m_over_ab_floor=fraction_to_float(m_over),
        min_arg=min_arg,
        min_in_suffix=suffix_start <= min_arg < suffix_stop,
        min_ab_height=fraction_to_float(heights[min_arg]),
        min_corridor_margin=fraction_to_float(min_margin / ab_floor),
        min_margin_arg=min_margin_arg,
        min_margin_in_suffix=suffix_start <= min_margin_arg < suffix_stop,
        corridor_scale_pass=corridor_scale_pass,
        corridor_survives=corridor_survives,
        high_suffix_escape=parse_bool(row["high_suffix_escape"]),
        bad_interval_nonempty=parse_bool(row["bad_interval_nonempty"]),
        negative_injection_count=negative_count,
        positive_injection_count=positive_count,
        matched_count=matched_count,
        negative_injection_weight=fraction_to_float(negative_weight),
        positive_injection_weight=fraction_to_float(positive_weight),
        net_injection_weight=fraction_to_float(positive_weight - negative_weight),
        first_negative_after_min_distance=first_negative_after_min,
        level_failures=tuple(level_failures),
        max_recurrence_residual=fraction_to_float(max_residual / ab_floor),
    )


def read_summaries(
    paths: tuple[Path, ...],
    *,
    floor_gate: Fraction,
    epsilon: Fraction,
    levels: tuple[Fraction, ...],
) -> list[DowncrossingSummary]:
    """Read and score all records."""
    summaries: list[DowncrossingSummary] = []
    for path in paths:
        with path.open(newline="") as handle:
            for row in csv.DictReader(handle):
                summaries.append(
                    score_record(
                        row,
                        source_csv=path,
                        floor_gate=floor_gate,
                        epsilon=epsilon,
                        levels=levels,
                    )
                )
    return summaries


def group_records(records: list[DowncrossingSummary]) -> dict[str, list[DowncrossingSummary]]:
    """Return standard analysis groups."""
    return {
        "all": records,
        "bad_interval_nonempty": [record for record in records if record.bad_interval_nonempty],
        "high_suffix": [record for record in records if record.high_suffix_escape],
        "scale_pass": [record for record in records if record.corridor_scale_pass],
        "corridor_survives": [record for record in records if record.corridor_survives],
        "high_suffix_and_scale": [
            record for record in records if record.high_suffix_escape and record.corridor_scale_pass
        ],
    }


def summarize(paths: tuple[Path, ...], records: list[DowncrossingSummary], *, top: int) -> str:
    """Return Markdown summary."""
    groups = group_records(records)
    lines = [
        "# L5 Weighted Downcrossing Probe",
        "",
        "This checks the replacement corridor object",
        "`G_t=Y_t-(m_A+h_A(t))` with wall `M-m_A-epsilon*m_A`.",
        "",
        "Input files:",
        *[f"- `{path}`" for path in paths],
        "",
        "| group | count | M/m_A | min margin/m_A | min AB height | "
        "neg inj count | pos inj count | net inj weight | first neg after min | "
        "level failures |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for group, group_records_ in groups.items():
        level_failure_count = [len(record.level_failures) for record in group_records_]
        lines.append(
            "| "
            + " | ".join(
                [
                    group,
                    str(len(group_records_)),
                    profile([record.m_over_ab_floor for record in group_records_]),
                    profile([record.min_corridor_margin for record in group_records_]),
                    profile([record.min_ab_height for record in group_records_]),
                    int_profile([record.negative_injection_count for record in group_records_]),
                    int_profile([record.positive_injection_count for record in group_records_]),
                    profile([record.net_injection_weight for record in group_records_]),
                    optional_int_profile([record.first_negative_after_min_distance for record in group_records_]),
                    int_profile(level_failure_count),
                ]
            )
            + " |"
        )

    side_counts = Counter(
        side(record.min_arg, record.suffix_start, record.suffix_stop) for record in records if record.corridor_survives
    )
    margin_side_counts = Counter(
        side(record.min_margin_arg, record.suffix_start, record.suffix_stop)
        for record in records
        if record.corridor_survives
    )
    lines.extend(["", "## Corridor Survivors", ""])
    lines.append(f"- count: `{len(groups['corridor_survives'])}`")
    lines.append(f"- min side counts: `{dict(side_counts)}`")
    lines.append(f"- tightest margin side counts: `{dict(margin_side_counts)}`")

    lines.extend(["", f"## Top Corridor Survivors By Tight Margin (Top {top})", ""])
    survivors = sorted(groups["corridor_survives"], key=lambda record: record.min_corridor_margin)
    if not survivors:
        lines.append("No sampled records satisfy the weighted corridor at theorem scale.")
    else:
        lines.append(
            "| margin/m_A | M/m_A | min arg | margin arg | min AB height | "
            "neg/pos | net weight | high suffix | bad interval | row | source |"
        )
        lines.append("|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|")
        for record in survivors[:top]:
            row = f"({record.row[0]},{record.row[1]})"
            source = Path(record.source_csv).name
            lines.append(
                f"| {record.min_corridor_margin:.4f} | {record.m_over_ab_floor:.4f} | "
                f"{record.min_arg} | {record.min_margin_arg} | {record.min_ab_height:.4f} | "
                f"{record.negative_injection_count}/{record.positive_injection_count} | "
                f"{record.net_injection_weight:.3f} | `{record.high_suffix_escape}` | "
                f"`{record.bad_interval_nonempty}` | `{row}` | `{source}` |"
            )

    residuals = [record.max_recurrence_residual for record in records]
    lines.extend(
        [
            "",
            "## Recurrence Check",
            "",
            f"- max scaled recurrence residual profile: `{profile(residuals)}`",
            "",
            "## Reading",
            "",
            "A true L5 counter-branch would need both high suffix and theorem-scale",
            "corridor survival.  Existing records separate those conditions, so this",
            "probe is mainly a coordinate check and a guide for the next derived",
            "itinerary: where the corridor is tight, and how positive/negative",
            "mismatch debt is scheduled.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    """Run the probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="+", type=Path)
    parser.add_argument("--floor-gate", type=str, default="0.15")
    parser.add_argument("--centered-scaled-gate", type=str, default="10")
    parser.add_argument("--level", action="append", type=str)
    parser.add_argument("--top", type=int, default=12)
    args = parser.parse_args()

    levels = (
        tuple(Fraction(value) for value in args.level)
        if args.level is not None
        else (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4))
    )
    # Epsilon is row-dependent, so pass a nominal value here only through the
    # per-record scorer after length is known by rescaling centered gate.
    floor_gate = Fraction(args.floor_gate)
    centered_scaled = Fraction(args.centered_scaled_gate)

    scored: list[DowncrossingSummary] = []
    for path in args.csv:
        with path.open(newline="") as handle:
            for row in csv.DictReader(handle):
                length = int(row["length"])
                scored.append(
                    score_record(
                        row,
                        source_csv=path,
                        floor_gate=floor_gate,
                        epsilon=centered_scaled / length,
                        levels=levels,
                    )
                )

    print(summarize(tuple(args.csv), scored, top=args.top))


if __name__ == "__main__":
    main()
