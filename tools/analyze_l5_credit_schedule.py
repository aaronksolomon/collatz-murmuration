"""Analyze first failure modes in the L5 slack-credit schedule.

The weighted downcrossing lemma reduces bad survival to nonnegativity of

    S_t = Y_t - M - h_A(t) + epsilon*m_A.

This probe walks forward from the global trough and records where the slack
first becomes negative.  It distinguishes the easy failures from the hard
near-minimum credit-shielding case:

* trough is not an AB near-well;
* the forced first 11 step drains too much because B is too large;
* a negative mismatch 01 lacks prepaid credit;
* another event causes the first downcrossing.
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
class CreditRecord:
    """First-failure diagnostics for one L5 row."""

    row: tuple[int, int]
    cap_bits: int
    source_csv: str
    start: int
    min_arg: int
    min_side: str
    b_over_ab_floor: float
    s_min_over_ab_floor: float
    min_ab_height: float
    first_failure_distance: int | None
    first_failure_index: int | None
    first_failure_event: str
    first_failure_reason: str
    first_failure_slack_before: float | None
    first_failure_slack_after: float | None
    first_failure_required_credit: float | None
    first_mismatch_distance: int | None
    first_mismatch_event: str | None
    first_negative_event_distance: int | None
    first_negative_required_credit: float | None
    first_negative_slack: float | None
    corridor_scale_pass: bool
    high_suffix_escape: bool
    bad_interval_nonempty: bool


def parse_bool(value: str) -> bool:
    """Parse the CSV bool encoding emitted by L5 probes."""
    return value in {"1", "True", "true"}


def profile(values: list[float]) -> str:
    """Return compact min/q50/q90/max profile."""
    finite = sorted(value for value in values if value is not None and isfinite(value))
    if not finite:
        return "-"
    q90 = finite[round(0.9 * (len(finite) - 1))]
    return f"{finite[0]:.4f}/{median(finite):.4f}/{q90:.4f}/{finite[-1]:.4f}"


def int_profile(values: list[int | None]) -> str:
    """Return compact min/q50/q90/max profile for optional integers."""
    finite = sorted(value for value in values if value is not None)
    if not finite:
        return "-"
    q90 = finite[round(0.9 * (len(finite) - 1))]
    return f"{finite[0]}/{median(finite):.1f}/{q90}/{finite[-1]}"


def side(index: int, start: int, stop: int) -> str:
    """Return suffix side label."""
    if start <= index < stop:
        return "suffix"
    if index < start:
        return "prefix"
    return "post"


def event_label(bit: int, ab_bit: int) -> str:
    """Return two-bit event label."""
    return f"{bit}{ab_bit}"


def cyclic_distance(start: int, stop: int, length: int) -> int:
    """Return forward cyclic distance from ``start`` to ``stop``."""
    return (stop - start) % length


def score_record(
    row: dict[str, str],
    *,
    source_csv: Path,
    floor_gate: Fraction,
    epsilon: Fraction,
) -> CreditRecord:
    """Score first slack failure for one record."""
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
    shadows = tuple(Fraction(value, 1) for value in integer_shadow_values(start, word)[:-1])
    minimum = min(shadows)
    min_arg = shadows.index(minimum)
    heights = tuple((value - ab_floor) / ab_floor for value in ab_values)
    slacks = tuple(
        shadow - minimum - (ab_value - ab_floor) + epsilon * ab_floor
        for shadow, ab_value in zip(shadows, ab_values, strict=True)
    )
    b_value = ab_floor + epsilon * ab_floor - minimum
    b_over = b_value / ab_floor
    m_over = minimum / ab_floor
    corridor_scale_pass = floor_gate <= m_over <= 1
    s_min = slacks[min_arg]

    first_negative_distance: int | None = None
    first_negative_required: Fraction | None = None
    first_negative_slack: Fraction | None = None
    first_failure_distance: int | None = None
    first_failure_index: int | None = None
    first_failure_event = "none"
    first_failure_reason = "survives"
    first_failure_slack_before: Fraction | None = None
    first_failure_slack_after: Fraction | None = None
    first_failure_required: Fraction | None = None
    first_mismatch_distance: int | None = None
    first_mismatch_event: str | None = None

    if s_min < 0:
        first_failure_distance = 0
        first_failure_index = min_arg
        first_failure_event = "trough"
        first_failure_reason = "trough_not_near_ab_well"
        first_failure_slack_after = s_min
    else:
        for distance in range(length):
            index = (min_arg + distance) % length
            next_index = (index + 1) % length
            bit = word[index]
            ab_bit = ab_word[index]
            label = event_label(bit, ab_bit)
            if label in {"10", "01"} and first_mismatch_distance is None:
                first_mismatch_distance = distance
                first_mismatch_event = label
            before = slacks[index]
            after = slacks[next_index]
            required = None
            if label == "01":
                required = 2 * ab_values[index] + 1 - b_value
                if first_negative_distance is None:
                    first_negative_distance = distance
                    first_negative_required = required
                    first_negative_slack = before
            if after < 0:
                first_failure_distance = distance + 1
                first_failure_index = next_index
                first_failure_event = label
                first_failure_slack_before = before
                first_failure_slack_after = after
                first_failure_required = required
                if label == "01":
                    first_failure_reason = "negative_mismatch_credit_fail"
                elif distance == 0 and label == "11":
                    first_failure_reason = "first_11_b_drain"
                else:
                    first_failure_reason = f"{label}_downcross"
                break

    return CreditRecord(
        row=(length, odd_steps),
        cap_bits=int(row["cap_bits"]),
        source_csv=str(source_csv),
        start=start,
        min_arg=min_arg,
        min_side=side(min_arg, suffix_start, suffix_stop),
        b_over_ab_floor=fraction_to_float(b_over),
        s_min_over_ab_floor=fraction_to_float(s_min / ab_floor),
        min_ab_height=fraction_to_float(heights[min_arg]),
        first_failure_distance=first_failure_distance,
        first_failure_index=first_failure_index,
        first_failure_event=first_failure_event,
        first_failure_reason=first_failure_reason,
        first_failure_slack_before=(
            fraction_to_float(first_failure_slack_before / ab_floor) if first_failure_slack_before is not None else None
        ),
        first_failure_slack_after=(
            fraction_to_float(first_failure_slack_after / ab_floor) if first_failure_slack_after is not None else None
        ),
        first_failure_required_credit=(
            fraction_to_float(first_failure_required / ab_floor) if first_failure_required is not None else None
        ),
        first_mismatch_distance=first_mismatch_distance,
        first_mismatch_event=first_mismatch_event,
        first_negative_event_distance=first_negative_distance,
        first_negative_required_credit=(
            fraction_to_float(first_negative_required / ab_floor) if first_negative_required is not None else None
        ),
        first_negative_slack=(
            fraction_to_float(first_negative_slack / ab_floor) if first_negative_slack is not None else None
        ),
        corridor_scale_pass=corridor_scale_pass,
        high_suffix_escape=parse_bool(row["high_suffix_escape"]),
        bad_interval_nonempty=parse_bool(row["bad_interval_nonempty"]),
    )


def read_records(paths: tuple[Path, ...], *, floor_gate: Fraction, centered_scaled: Fraction) -> list[CreditRecord]:
    """Read and score records."""
    records: list[CreditRecord] = []
    for path in paths:
        with path.open(newline="") as handle:
            for row in csv.DictReader(handle):
                length = int(row["length"])
                records.append(
                    score_record(
                        row,
                        source_csv=path,
                        floor_gate=floor_gate,
                        epsilon=centered_scaled / length,
                    )
                )
    return records


def standard_groups(records: list[CreditRecord]) -> dict[str, list[CreditRecord]]:
    """Return standard analysis groups."""
    return {
        "all": records,
        "bad_interval_nonempty": [record for record in records if record.bad_interval_nonempty],
        "high_suffix": [record for record in records if record.high_suffix_escape],
        "scale_pass": [record for record in records if record.corridor_scale_pass],
        "near_minimum_band": [
            record for record in records if record.corridor_scale_pass and record.b_over_ab_floor >= 0
        ],
        "high_suffix_and_scale": [
            record for record in records if record.high_suffix_escape and record.corridor_scale_pass
        ],
    }


def summarize(paths: tuple[Path, ...], records: list[CreditRecord], *, top: int) -> str:
    """Return Markdown summary."""
    groups = standard_groups(records)
    lines = [
        "# L5 Credit Schedule Probe",
        "",
        "This walks the slack process from the global trough and classifies the",
        "first downcrossing of `S_t=Y_t-M-h_A(t)+epsilon*m_A`.",
        "",
        "Input files:",
        *[f"- `{path}`" for path in paths],
        "",
        "| group | count | B/m_A | S_min/m_A | min AB height | first fail distance | "
        "first mismatch distance | first neg distance |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for name, group in groups.items():
        lines.append(
            "| "
            + " | ".join(
                [
                    name,
                    str(len(group)),
                    profile([record.b_over_ab_floor for record in group]),
                    profile([record.s_min_over_ab_floor for record in group]),
                    profile([record.min_ab_height for record in group]),
                    int_profile([record.first_failure_distance for record in group]),
                    int_profile([record.first_mismatch_distance for record in group]),
                    int_profile([record.first_negative_event_distance for record in group]),
                ]
            )
            + " |"
        )

    lines.extend(["", "## First Failure Reasons", ""])
    for name, group in groups.items():
        counts = Counter(record.first_failure_reason for record in group)
        compact = ", ".join(f"`{key}`={value}" for key, value in counts.most_common())
        lines.append(f"- **{name}:** {compact or '-'}")

    lines.extend(["", "## First Mismatch Events", ""])
    for name, group in groups.items():
        counts = Counter(record.first_mismatch_event or "none" for record in group)
        compact = ", ".join(f"`{key}`={value}" for key, value in counts.most_common())
        lines.append(f"- **{name}:** {compact or '-'}")

    near = groups["near_minimum_band"]
    lines.extend(["", f"## Near-Minimum Band Examples (Top {top})", ""])
    if not near:
        lines.append("No records in the near-minimum band.")
    else:
        lines.append(
            "| B/m_A | S_min/m_A | reason | fail distance | fail event | "
            "first mismatch | slack before | required | row | min side | source |"
        )
        lines.append("|---:|---:|---|---:|---|---|---:|---:|---|---|---|")
        near_sorted = sorted(
            near,
            key=lambda record: (
                abs(record.b_over_ab_floor),
                record.first_failure_distance if record.first_failure_distance is not None else 10**9,
            ),
        )
        for record in near_sorted[:top]:
            row = f"({record.row[0]},{record.row[1]})"
            source = Path(record.source_csv).name
            before = "-" if record.first_failure_slack_before is None else f"{record.first_failure_slack_before:.4f}"
            required = (
                "-" if record.first_failure_required_credit is None else f"{record.first_failure_required_credit:.4f}"
            )
            fail_distance = "-" if record.first_failure_distance is None else str(record.first_failure_distance)
            mismatch = (
                "-"
                if record.first_mismatch_distance is None
                else f"{record.first_mismatch_event}@{record.first_mismatch_distance}"
            )
            lines.append(
                f"| {record.b_over_ab_floor:.4f} | {record.s_min_over_ab_floor:.4f} | "
                f"`{record.first_failure_reason}` | {fail_distance} | "
                f"`{record.first_failure_event}` | `{mismatch}` | {before} | {required} | "
                f"`{row}` | `{record.min_side}` | `{source}` |"
            )

    lines.extend(
        [
            "",
            "## Reading",
            "",
            "The hard L5 branch would need `B/m_A=O(1/n)`, nonnegative `S_min`,",
            "and delayed failure only after a credit-shielding schedule.  Existing",
            "records mostly fail earlier, so this probe is for classifying the",
            "local algebraic obstruction rather than sampling theorem cases.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    """Run the probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="+", type=Path)
    parser.add_argument("--floor-gate", type=str, default="0.15")
    parser.add_argument("--centered-scaled-gate", type=str, default="10")
    parser.add_argument("--top", type=int, default=16)
    args = parser.parse_args()

    records = read_records(
        tuple(args.csv),
        floor_gate=Fraction(args.floor_gate),
        centered_scaled=Fraction(args.centered_scaled_gate),
    )
    print(summarize(tuple(args.csv), records, top=args.top))


if __name__ == "__main__":
    main()
