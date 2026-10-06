"""Probe first-mismatch phase order between AB near-well contacts.

The current L5 hard branch suggests a derived itinerary:

    after an AB near-well contact, positive 10 credit must precede any
    dangerous negative 01 debit.

This diagnostic scans AB near-well arcs in existing L5 ridge-basin outputs and
records first-mismatch order.  It is not a proof test for L5; current records
do not sample the true theorem-scale hard branch.  It is a falsification and
formulation aid for the phase-order lemma.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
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
class ArcRecord:
    """One near-well-to-near-well arc."""

    row: tuple[int, int]
    source_csv: str
    start_value: int
    threshold: float
    arc_start: int
    arc_end: int
    arc_length: int
    start_slack: float
    start_ab_height: float
    first_mismatch_event: str
    first_mismatch_distance: int | None
    first_negative_before_positive: bool
    positive_count: int
    negative_count: int
    min_slack_on_arc: float
    high_suffix_escape: bool
    scale_pass: bool
    hard_band_pass: bool


def parse_bool(value: str) -> bool:
    """Parse a bool from probe CSV fields."""
    return value in {"1", "True", "true"}


def event_label(bit: int, ab_bit: int) -> str:
    """Return two-bit event label."""
    return f"{bit}{ab_bit}"


def cyclic_distance(start: int, stop: int, length: int) -> int:
    """Return forward cyclic distance from ``start`` to ``stop``."""
    return (stop - start) % length


def profile(values: list[float]) -> str:
    """Return min/q50/q90/max profile."""
    if not values:
        return "-"
    ordered = sorted(values)
    q90 = ordered[round(0.9 * (len(ordered) - 1))]
    return f"{ordered[0]:.4f}/{median(ordered):.4f}/{q90:.4f}/{ordered[-1]:.4f}"


def int_profile(values: list[int | None]) -> str:
    """Return min/q50/q90/max profile for optional integers."""
    finite = sorted(value for value in values if value is not None)
    if not finite:
        return "-"
    q90 = finite[round(0.9 * (len(finite) - 1))]
    return f"{finite[0]}/{median(finite):.1f}/{q90}/{finite[-1]}"


def near_well_indices(heights: tuple[Fraction, ...], threshold: Fraction) -> tuple[int, ...]:
    """Return indices whose AB height is at most ``threshold``."""
    return tuple(index for index, height in enumerate(heights) if height <= threshold)


def next_contact(index: int, contacts: tuple[int, ...], length: int) -> int:
    """Return next contact strictly after ``index`` cyclically."""
    distances = [(cyclic_distance(index, contact, length), contact) for contact in contacts]
    positive = [(distance, contact) for distance, contact in distances if distance > 0]
    if not positive:
        return index
    return min(positive)[1]


def score_row(
    row: dict[str, str],
    *,
    source_csv: Path,
    threshold: Fraction,
    centered_scaled: Fraction,
) -> list[ArcRecord]:
    """Score near-well arcs for one row."""
    word = parse_word(row["word"])
    length = int(row["length"])
    odd_steps = int(row["odd_steps"])
    start = int(row["start"])
    if len(word) != length or sum(word) != odd_steps:
        raise ValueError("word row does not match length/odd_steps")

    epsilon = centered_scaled / length
    ab_word = tuple(uniform_ab_parity_vector(length, odd_steps))
    ab_profile = cyclic_cocycle_profile(ab_word)
    ab_floor = ab_profile.floor_coordinate
    ab_values = ab_profile.fixed_points
    heights = tuple((value - ab_floor) / ab_floor for value in ab_values)
    contacts = near_well_indices(heights, threshold)
    if not contacts:
        return []

    shadows = tuple(Fraction(value, 1) for value in integer_shadow_values(start, word)[:-1])
    minimum = min(shadows)
    b_over = (ab_floor + epsilon * ab_floor - minimum) / ab_floor
    scale_pass = Fraction("0.15") <= minimum / ab_floor <= 1
    hard_band_pass = scale_pass and 0 <= b_over <= 3 * epsilon
    slacks = tuple(
        shadow - minimum - (ab_value - ab_floor) + epsilon * ab_floor
        for shadow, ab_value in zip(shadows, ab_values, strict=True)
    )

    records: list[ArcRecord] = []
    for contact in contacts:
        end = next_contact(contact, contacts, length)
        arc_length = cyclic_distance(contact, end, length)
        if arc_length == 0:
            arc_length = length
        first_mismatch_event = "none"
        first_mismatch_distance: int | None = None
        first_negative_before_positive = False
        positive_count = 0
        negative_count = 0
        seen_positive = False
        arc_slacks = [slacks[contact]]
        for distance in range(arc_length):
            index = (contact + distance) % length
            label = event_label(word[index], ab_word[index])
            arc_slacks.append(slacks[(index + 1) % length])
            if label in {"10", "01"}:
                if first_mismatch_distance is None:
                    first_mismatch_distance = distance
                    first_mismatch_event = label
                if label == "10":
                    positive_count += 1
                    seen_positive = True
                else:
                    negative_count += 1
                    if not seen_positive:
                        first_negative_before_positive = True

        records.append(
            ArcRecord(
                row=(length, odd_steps),
                source_csv=str(source_csv),
                start_value=start,
                threshold=fraction_to_float(threshold),
                arc_start=contact,
                arc_end=end,
                arc_length=arc_length,
                start_slack=fraction_to_float(slacks[contact] / ab_floor),
                start_ab_height=fraction_to_float(heights[contact]),
                first_mismatch_event=first_mismatch_event,
                first_mismatch_distance=first_mismatch_distance,
                first_negative_before_positive=first_negative_before_positive,
                positive_count=positive_count,
                negative_count=negative_count,
                min_slack_on_arc=fraction_to_float(min(arc_slacks) / ab_floor),
                high_suffix_escape=parse_bool(row["high_suffix_escape"]),
                scale_pass=scale_pass,
                hard_band_pass=hard_band_pass,
            )
        )
    return records


def read_arcs(
    paths: tuple[Path, ...],
    *,
    thresholds: tuple[Fraction, ...],
    centered_scaled: Fraction,
) -> list[ArcRecord]:
    """Read all arc records."""
    arcs: list[ArcRecord] = []
    for path in paths:
        with path.open(newline="") as handle:
            rows = list(csv.DictReader(handle))
        for row in rows:
            for threshold in thresholds:
                arcs.extend(
                    score_row(
                        row,
                        source_csv=path,
                        threshold=threshold,
                        centered_scaled=centered_scaled,
                    )
                )
    return arcs


def summarize(paths: tuple[Path, ...], arcs: list[ArcRecord]) -> str:
    """Return Markdown summary."""
    groups = {
        "all": arcs,
        "high_suffix": [arc for arc in arcs if arc.high_suffix_escape],
        "scale_pass": [arc for arc in arcs if arc.scale_pass],
        "hard_band": [arc for arc in arcs if arc.hard_band_pass],
    }
    lines = [
        "# L5 Phase-Order Probe",
        "",
        "This scans AB near-well arcs and records whether positive `10` credit",
        "precedes negative `01` debit before the next near-well contact.",
        "",
        "Input files:",
        *[f"- `{path}`" for path in paths],
        "",
        "| group | arcs | arc length | start slack | min slack | first mismatch distance | neg before pos |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for name, group in groups.items():
        lines.append(
            "| "
            + " | ".join(
                [
                    name,
                    str(len(group)),
                    int_profile([arc.arc_length for arc in group]),
                    profile([arc.start_slack for arc in group]),
                    profile([arc.min_slack_on_arc for arc in group]),
                    int_profile([arc.first_mismatch_distance for arc in group]),
                    str(sum(arc.first_negative_before_positive for arc in group)),
                ]
            )
            + " |"
        )

    lines.extend(["", "## First Mismatch Events", ""])
    for name, group in groups.items():
        counts = Counter(arc.first_mismatch_event for arc in group)
        compact = ", ".join(f"`{key}`={value}" for key, value in counts.most_common())
        lines.append(f"- **{name}:** {compact or '-'}")

    lines.extend(["", "## By Threshold", ""])
    thresholds = sorted({arc.threshold for arc in arcs})
    for threshold in thresholds:
        group = [arc for arc in arcs if arc.threshold == threshold]
        counts = Counter(arc.first_mismatch_event for arc in group)
        bad = sum(arc.first_negative_before_positive for arc in group)
        compact = ", ".join(f"`{key}`={value}" for key, value in counts.most_common())
        lines.append(
            f"- threshold `{threshold:.4f}`: arcs `{len(group)}`, "
            f"first mismatch {compact or '-'}, neg-before-pos `{bad}`"
        )

    lines.extend(
        [
            "",
            "## Reading",
            "",
            "The theorem hard branch should lie in `hard_band` and should require",
            "positive-credit-first order on relevant near-well arcs.  Existing",
            "records do not populate that hard band, so this probe is mainly a",
            "language check for the derived phase-order lemma.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    """Run the probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="+", type=Path)
    parser.add_argument("--threshold", action="append", type=str)
    parser.add_argument("--centered-scaled-gate", type=str, default="10")
    args = parser.parse_args()

    thresholds = (
        tuple(Fraction(value) for value in args.threshold)
        if args.threshold is not None
        else (Fraction("0"), Fraction("0.05"), Fraction("0.10"))
    )
    arcs = read_arcs(
        tuple(args.csv),
        thresholds=thresholds,
        centered_scaled=Fraction(args.centered_scaled_gate),
    )
    print(summarize(tuple(args.csv), arcs))


if __name__ == "__main__":
    main()
