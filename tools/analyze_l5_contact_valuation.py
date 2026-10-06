"""Probe low-credit contacts and dyadic first-mismatch valuations for L5.

The current L5 hard branch predicts:

* a bad survivor has a low-credit near-well contact;
* from such a contact, the first mismatch cannot be `01`;
* the first mismatch distance is the 2-adic valuation of the difference
  between the actual and AB parity-cylinder residues rooted at that contact.

Current CSVs do not sample true hard survivors, so this is a formulation probe.
It checks the exact local identities and records where available records do or
do not enter the low-credit contact regime.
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
from tools.probe_integer_itinerary_phase_lock import parity_cylinder_residue


@dataclass(frozen=True)
class ContactRecord:
    """One candidate contact rooted at an AB near-well."""

    row: tuple[int, int]
    source_csv: str
    start_value: int
    contact: int
    is_global_minimum: bool
    threshold: float
    b_over_ab_floor: float
    slack_over_ab_floor: float
    ab_height: float
    low_credit: bool
    first_mismatch_distance: int | None
    first_mismatch_event: str
    first_mismatch_slack_after: float | None
    first_mismatch_survives: bool | None
    valuation_distance: int | None
    valuation_matches_mismatch: bool
    valuation_ab_bit: int | None
    surviving_positive_first_pass: bool | None
    high_suffix_escape: bool
    scale_pass: bool
    hard_band_pass: bool
    bad_interval_nonempty: bool


def parse_bool(value: str) -> bool:
    """Parse bools emitted by earlier probes."""
    return value in {"1", "True", "true"}


def rotate(word: tuple[int, ...], start: int) -> tuple[int, ...]:
    """Return cyclic rotation rooted at ``start``."""
    return word[start:] + word[:start]


def event_label(bit: int, ab_bit: int) -> str:
    """Return two-bit event label."""
    return f"{bit}{ab_bit}"


def nu2(value: int) -> int | None:
    """Return the 2-adic valuation of a nonzero integer."""
    if value == 0:
        return None
    value = abs(value)
    return (value & -value).bit_length() - 1


def first_mismatch(
    word: tuple[int, ...],
    ab_word: tuple[int, ...],
    *,
    start: int,
) -> tuple[int | None, str]:
    """Return first mismatch distance and event after ``start``."""
    length = len(word)
    for distance in range(length):
        index = (start + distance) % length
        if word[index] != ab_word[index]:
            return distance, event_label(word[index], ab_word[index])
    return None, "none"


def profile(values: list[float | None]) -> str:
    """Return min/q50/q90/max profile."""
    finite = sorted(value for value in values if value is not None and isfinite(value))
    if not finite:
        return "-"
    q90 = finite[round(0.9 * (len(finite) - 1))]
    return f"{finite[0]:.4f}/{median(finite):.4f}/{q90:.4f}/{finite[-1]:.4f}"


def int_profile(values: list[int | None]) -> str:
    """Return min/q50/q90/max profile for optional integers."""
    finite = sorted(value for value in values if value is not None)
    if not finite:
        return "-"
    q90 = finite[round(0.9 * (len(finite) - 1))]
    return f"{finite[0]}/{median(finite):.1f}/{q90}/{finite[-1]}"


def near_well_contacts(heights: tuple[Fraction, ...], threshold: Fraction) -> tuple[int, ...]:
    """Return indices with AB height at most ``threshold``."""
    return tuple(index for index, height in enumerate(heights) if height <= threshold)


def score_row(
    row: dict[str, str],
    *,
    source_csv: Path,
    threshold: Fraction,
    floor_gate: Fraction,
    centered_scaled: Fraction,
) -> list[ContactRecord]:
    """Score one CSV row."""
    word = parse_word(row["word"])
    length = int(row["length"])
    odd_steps = int(row["odd_steps"])
    start_value = int(row["start"])
    if len(word) != length or sum(word) != odd_steps:
        raise ValueError("word row does not match length/odd_steps")

    epsilon = centered_scaled / length
    ab_word = tuple(uniform_ab_parity_vector(length, odd_steps))
    ab_profile = cyclic_cocycle_profile(ab_word)
    ab_floor = ab_profile.floor_coordinate
    ab_values = ab_profile.fixed_points
    heights = tuple((value - ab_floor) / ab_floor for value in ab_values)
    shadows = tuple(Fraction(value, 1) for value in integer_shadow_values(start_value, word)[:-1])
    minimum = min(shadows)
    min_arg = shadows.index(minimum)
    b_value = ab_floor + epsilon * ab_floor - minimum
    b_over = b_value / ab_floor
    scale_pass = floor_gate <= minimum / ab_floor <= 1
    hard_band_pass = scale_pass and 0 <= b_over <= 3 * epsilon
    slacks = tuple(
        shadow - minimum - (ab_value - ab_floor) + epsilon * ab_floor
        for shadow, ab_value in zip(shadows, ab_values, strict=True)
    )

    contacts = set(near_well_contacts(heights, threshold))
    contacts.add(min_arg)

    records: list[ContactRecord] = []
    for contact in sorted(contacts):
        first_distance, first_event = first_mismatch(word, ab_word, start=contact)
        actual_residue = parity_cylinder_residue(rotate(word, contact))
        ab_residue = parity_cylinder_residue(rotate(ab_word, contact))
        valuation_distance = nu2(actual_residue - ab_residue)
        valuation_matches = valuation_distance == first_distance
        valuation_ab_bit = None
        if valuation_distance is not None:
            valuation_ab_bit = ab_word[(contact + valuation_distance) % length]

        first_mismatch_after: Fraction | None = None
        first_mismatch_survives: bool | None = None
        if first_distance is not None:
            first_mismatch_after = slacks[(contact + first_distance + 1) % length]
            first_mismatch_survives = first_mismatch_after >= 0

        slack = slacks[contact]
        low_credit = b_value >= 0 and 0 <= slack <= b_value
        surviving_positive_first_pass: bool | None
        if not low_credit:
            surviving_positive_first_pass = None
        elif first_event in {"10", "none"}:
            surviving_positive_first_pass = True
        elif first_mismatch_survives:
            surviving_positive_first_pass = False
        else:
            surviving_positive_first_pass = True

        records.append(
            ContactRecord(
                row=(length, odd_steps),
                source_csv=str(source_csv),
                start_value=start_value,
                contact=contact,
                is_global_minimum=contact == min_arg,
                threshold=fraction_to_float(threshold),
                b_over_ab_floor=fraction_to_float(b_over),
                slack_over_ab_floor=fraction_to_float(slack / ab_floor),
                ab_height=fraction_to_float(heights[contact]),
                low_credit=low_credit,
                first_mismatch_distance=first_distance,
                first_mismatch_event=first_event,
                first_mismatch_slack_after=(
                    fraction_to_float(first_mismatch_after / ab_floor) if first_mismatch_after is not None else None
                ),
                first_mismatch_survives=first_mismatch_survives,
                valuation_distance=valuation_distance,
                valuation_matches_mismatch=valuation_matches,
                valuation_ab_bit=valuation_ab_bit,
                surviving_positive_first_pass=surviving_positive_first_pass,
                high_suffix_escape=parse_bool(row["high_suffix_escape"]),
                scale_pass=scale_pass,
                hard_band_pass=hard_band_pass,
                bad_interval_nonempty=parse_bool(row["bad_interval_nonempty"]),
            )
        )
    return records


def read_contacts(
    paths: tuple[Path, ...],
    *,
    thresholds: tuple[Fraction, ...],
    floor_gate: Fraction,
    centered_scaled: Fraction,
) -> list[ContactRecord]:
    """Read all contact records."""
    records: list[ContactRecord] = []
    seen: set[tuple[str, int, float, int]] = set()
    for path in paths:
        with path.open(newline="") as handle:
            for row_index, row in enumerate(csv.DictReader(handle)):
                for threshold in thresholds:
                    for record in score_row(
                        row,
                        source_csv=path,
                        threshold=threshold,
                        floor_gate=floor_gate,
                        centered_scaled=centered_scaled,
                    ):
                        key = (str(path), row_index, record.threshold, record.contact)
                        if key not in seen:
                            records.append(record)
                            seen.add(key)
    return records


def standard_groups(records: list[ContactRecord]) -> dict[str, list[ContactRecord]]:
    """Return standard groups."""
    return {
        "all": records,
        "global_min": [record for record in records if record.is_global_minimum],
        "low_credit": [record for record in records if record.low_credit],
        "low_credit_global_min": [record for record in records if record.low_credit and record.is_global_minimum],
        "bad_interval_low_credit": [record for record in records if record.bad_interval_nonempty and record.low_credit],
        "scale_low_credit": [record for record in records if record.scale_pass and record.low_credit],
        "hard_band": [record for record in records if record.hard_band_pass],
    }


def summarize(paths: tuple[Path, ...], records: list[ContactRecord]) -> str:
    """Return Markdown summary."""
    groups = standard_groups(records)
    lines = [
        "# L5 Contact-Valuation Probe",
        "",
        "This checks low-credit AB near-well contacts and the dyadic first-mismatch",
        "valuation identity.",
        "",
        "Input files:",
        *[f"- `{path}`" for path in paths],
        "",
        "| group | contacts | low credit | B/m_A | S/m_A | AB height | "
        "mismatch distance | valuation distance | valuation mismatches | "
        "surviving first-01 | first-01 downcross |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for name, group in groups.items():
        valuation_mismatches = sum(not record.valuation_matches_mismatch for record in group)
        surviving_first_01 = sum(record.surviving_positive_first_pass is False for record in group)
        first_01_downcross = sum(
            record.low_credit and record.first_mismatch_event == "01" and record.first_mismatch_survives is False
            for record in group
        )
        lines.append(
            "| "
            + " | ".join(
                [
                    name,
                    str(len(group)),
                    str(sum(record.low_credit for record in group)),
                    profile([record.b_over_ab_floor for record in group]),
                    profile([record.slack_over_ab_floor for record in group]),
                    profile([record.ab_height for record in group]),
                    int_profile([record.first_mismatch_distance for record in group]),
                    int_profile([record.valuation_distance for record in group]),
                    str(valuation_mismatches),
                    str(surviving_first_01),
                    str(first_01_downcross),
                ]
            )
            + " |"
        )

    lines.extend(["", "## First Mismatch Events", ""])
    for name, group in groups.items():
        counts = Counter(record.first_mismatch_event for record in group)
        compact = ", ".join(f"`{key}`={value}" for key, value in counts.most_common())
        lines.append(f"- **{name}:** {compact or '-'}")

    lines.extend(["", "## Low-Credit First-01 Cases", ""])
    failures = [record for record in records if record.low_credit and record.first_mismatch_event == "01"]
    if not failures:
        lines.append("No low-credit contact has first mismatch `01` in these records.")
    else:
        for record in failures[:20]:
            lines.append(
                "- "
                f"row `{record.row}`, start `{record.start_value}`, contact `{record.contact}`, "
                f"B/m_A `{record.b_over_ab_floor:.4f}`, S/m_A `{record.slack_over_ab_floor:.4f}`, "
                f"event `{record.first_mismatch_event}`, valuation `{record.valuation_distance}`, "
                f"post-mismatch S/m_A `{record.first_mismatch_slack_after:.4f}`"
            )

    lines.extend(
        [
            "",
            "## Reading",
            "",
            "The valuation identity is exact in these finite records: the first parity",
            "mismatch distance agrees with the 2-adic valuation of the rooted",
            "parity-cylinder residue difference.  The theorem hard branch is still not",
            "sampled here.  The useful signal is survival-aware: low-credit first-`01`",
            "cases should immediately downcross unless they have enough credit to be",
            "genuine hard-branch shielding cases.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    """Run the probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="+", type=Path)
    parser.add_argument("--threshold", action="append", type=str)
    parser.add_argument("--floor-gate", type=str, default="0.15")
    parser.add_argument("--centered-scaled-gate", type=str, default="10")
    args = parser.parse_args()

    thresholds = (
        tuple(Fraction(value) for value in args.threshold)
        if args.threshold is not None
        else (Fraction("0"), Fraction("0.05"), Fraction("0.10"))
    )
    records = read_contacts(
        tuple(args.csv),
        thresholds=thresholds,
        floor_gate=Fraction(args.floor_gate),
        centered_scaled=Fraction(args.centered_scaled_gate),
    )
    print(summarize(tuple(args.csv), records))


if __name__ == "__main__":
    main()
