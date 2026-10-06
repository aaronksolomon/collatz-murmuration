"""Summarize L5 active-interval return-gate diagnostics.

Input CSVs are produced by ``tools/probe_l5_centered_corridor.py`` with
``--active-intervals``.  This is a proof-facing analytics pass: it separates
contact generation from independent two-contact phase separation.
"""

from __future__ import annotations

import argparse
import csv
from collections import Counter
from dataclasses import dataclass
from math import isfinite
from pathlib import Path
from statistics import median


@dataclass(frozen=True)
class ReturnGateRow:
    """One active-interval return-gate row."""

    source_csv: str
    row_index: int
    row: str
    source: str
    formal_hard: bool
    active_interval_count: int
    active_hits: int
    nearest_side: str
    endpoint_source: str
    interval_gap_bits: float | None
    low_gap_bits: float | None
    return_class: str
    first_event: str
    first_distance: int | None
    negative_distance: int | None
    second_contact_gap: int | None
    width_over_floor: float | None
    gamma_over_width: float | None
    xi_over_width: float | None
    xi_zero: bool | None


def parse_bool(value: str | None) -> bool:
    """Parse bool fields emitted as 0/1 strings."""
    return value == "1"


def parse_int(value: str | None) -> int | None:
    """Parse optional int fields."""
    if value is None or value == "":
        return None
    return int(value)


def parse_float(value: str | None) -> float | None:
    """Parse optional float fields."""
    if value is None or value == "":
        return None
    return float(value)


def finite_profile(values: list[float | None]) -> str:
    """Return min/q50/q90/max over finite float values."""
    finite = sorted(value for value in values if value is not None and isfinite(value))
    if not finite:
        return "-"
    q90 = finite[round(0.9 * (len(finite) - 1))]
    return f"{finite[0]:.6g}/{median(finite):.6g}/{q90:.6g}/{finite[-1]:.6g}"


def int_profile(values: list[int | None]) -> str:
    """Return min/q50/q90/max over optional int values."""
    finite = sorted(value for value in values if value is not None)
    if not finite:
        return "-"
    q90 = finite[round(0.9 * (len(finite) - 1))]
    return f"{finite[0]}/{median(finite):.1f}/{q90}/{finite[-1]}"


def compact_counter(counter: Counter[str], *, top: int = 8) -> str:
    """Return compact counter text."""
    if not counter:
        return "-"
    return ", ".join(f"`{key}`={value}" for key, value in counter.most_common(top))


def read_rows(paths: tuple[Path, ...]) -> list[ReturnGateRow]:
    """Read return-gate rows from probe CSVs."""
    records: list[ReturnGateRow] = []
    for path in paths:
        with path.open(newline="") as handle:
            for row_index, row in enumerate(csv.DictReader(handle)):
                active_count = int(row["active_interval_count"])
                if active_count <= 0:
                    continue
                records.append(
                    ReturnGateRow(
                        source_csv=str(path),
                        row_index=row_index,
                        row=f"({row['length']},{row['odd_steps']})",
                        source=row["source"],
                        formal_hard=parse_bool(row["formal_hard_band_pass"]),
                        active_interval_count=active_count,
                        active_hits=int(row["active_interval_progression_hits"]),
                        nearest_side=row["nearest_interval_side"],
                        endpoint_source=row["nearest_interval_bound_source"],
                        interval_gap_bits=parse_float(row["nearest_interval_progression_distance_bits"]),
                        low_gap_bits=parse_float(row["low_window_distance_bits"]),
                        return_class=row["return_gate_class"],
                        first_event=row["return_gate_first_mismatch_event"],
                        first_distance=parse_int(row["return_gate_first_mismatch_distance"]),
                        negative_distance=parse_int(row["return_gate_first_negative_distance"]),
                        second_contact_gap=parse_int(row["return_gate_second_contact_gap"]),
                        width_over_floor=parse_float(row["return_gate_width_over_ab_floor"]),
                        gamma_over_width=parse_float(row["return_gate_gamma_over_width"]),
                        xi_over_width=parse_float(row["return_gate_xi_over_width"]),
                        xi_zero=(
                            None if row["return_gate_xi_is_zero"] == "" else parse_bool(row["return_gate_xi_is_zero"])
                        ),
                    )
                )
    return records


def group_map(records: list[ReturnGateRow]) -> dict[str, list[ReturnGateRow]]:
    """Return standard analysis groups."""
    second = [record for record in records if record.return_class == "second_contact"]
    return {
        "active": records,
        "formal_hard": [record for record in records if record.formal_hard],
        "second_contact": second,
        "formal_second": [record for record in second if record.formal_hard],
        "nonzero_xi": [record for record in second if record.xi_zero is False],
        "formal_nonzero_xi": [record for record in second if record.formal_hard and record.xi_zero is False],
    }


def source_stem(value: str) -> str:
    """Return source family before detailed indices."""
    return value.split(":", maxsplit=1)[0]


def summarize_group(name: str, group: list[ReturnGateRow]) -> str:
    """Return one Markdown summary table row."""
    xi_values = [record.xi_over_width for record in group]
    return (
        "| "
        + " | ".join(
            [
                name,
                str(len(group)),
                str(sum(record.formal_hard for record in group)),
                str(sum(record.active_hits for record in group)),
                compact_counter(Counter(record.return_class for record in group)),
                compact_counter(Counter(record.nearest_side for record in group), top=4),
                compact_counter(Counter(record.endpoint_source for record in group), top=4),
                finite_profile([record.interval_gap_bits for record in group]),
                finite_profile([record.width_over_floor for record in group]),
                finite_profile([record.gamma_over_width for record in group]),
                finite_profile(xi_values),
                f"{sum(record.xi_zero is True for record in group)}",
                int_profile([record.second_contact_gap for record in group]),
            ]
        )
        + " |"
    )


def threshold_rows(groups: dict[str, list[ReturnGateRow]], thresholds: tuple[float, ...]) -> list[str]:
    """Return threshold count table rows."""
    lines = []
    for threshold in thresholds:
        cells = [f"{threshold:g}"]
        for name in ("second_contact", "formal_second", "nonzero_xi", "formal_nonzero_xi"):
            group = groups[name]
            cells.append(str(sum((record.xi_over_width or 0) > threshold for record in group)))
        lines.append("| " + " | ".join(cells) + " |")
    return lines


def format_record(record: ReturnGateRow) -> str:
    """Return one compact record table row."""
    return (
        "| "
        + " | ".join(
            [
                record.row,
                f"`{record.source}`",
                str(int(record.formal_hard)),
                record.endpoint_source,
                record.nearest_side,
                "-" if record.interval_gap_bits is None else f"{record.interval_gap_bits:.6g}",
                "-" if record.width_over_floor is None else f"{record.width_over_floor:.6g}",
                "-" if record.gamma_over_width is None else f"{record.gamma_over_width:.6g}",
                "-" if record.xi_over_width is None else f"{record.xi_over_width:.6g}",
                "-" if record.second_contact_gap is None else str(record.second_contact_gap),
                "-" if record.first_distance is None else f"{record.first_event}@{record.first_distance}",
                "-" if record.negative_distance is None else f"01@{record.negative_distance}",
            ]
        )
        + " |"
    )


def summarize(paths: tuple[Path, ...], records: list[ReturnGateRow]) -> str:
    """Return Markdown summary for return-gate analytics."""
    groups = group_map(records)
    lines = [
        "# L5 Return-Gate Analysis",
        "",
        "Input files:",
        *[f"- `{path}`" for path in paths],
        "",
        "## Group Summary",
        "",
        "| group | records | formal hard | active hits | classes | sides | endpoint sources | "
        "I-gap bits | B/m_A | Gamma/B | Xi/B | Xi=0 | second gap |",
        "|---|---:|---:|---:|---|---|---|---:|---:|---:|---:|---:|---:|",
    ]
    for name, group in groups.items():
        lines.append(summarize_group(name, group))

    thresholds = (0, 1e-6, 1e-3, 0.01, 0.05, 0.1, 0.25, 1)
    lines.extend(
        [
            "",
            "## Xi/B Threshold Counts",
            "",
            "| threshold | second | formal second | nonzero second | formal nonzero |",
            "|---:|---:|---:|---:|---:|",
            *threshold_rows(groups, thresholds),
            "",
            "## Dependency Patterns",
            "",
        ]
    )
    second = groups["second_contact"]
    zero = [record for record in second if record.xi_zero is True]
    nonzero = [record for record in second if record.xi_zero is False]
    for name, group in (("xi_zero", zero), ("xi_nonzero", nonzero)):
        source_counts = compact_counter(Counter(source_stem(record.source) for record in group))
        gap_counts = compact_counter(Counter(str(record.second_contact_gap) for record in group))
        first_counts = compact_counter(Counter(str(record.first_distance) for record in group))
        negative_counts = compact_counter(Counter(str(record.negative_distance) for record in group))
        lines.extend(
            [
                f"### {name}",
                "",
                f"- records: `{len(group)}`",
                f"- source families: {source_counts}",
                f"- second-contact gaps: {gap_counts}",
                f"- first distances: {first_counts}",
                f"- negative distances: {negative_counts}",
                "",
            ]
        )

    nonzero_sorted = sorted(
        nonzero,
        key=lambda record: (
            record.xi_over_width if record.xi_over_width is not None else float("inf"),
            record.interval_gap_bits if record.interval_gap_bits is not None else float("inf"),
        ),
    )
    strongest = sorted(
        nonzero,
        key=lambda record: record.xi_over_width if record.xi_over_width is not None else float("-inf"),
        reverse=True,
    )
    lines.extend(
        [
            "## Smallest Nonzero Xi/B",
            "",
            "| row | source | hard | endpoint | side | I-gap | B/m_A | Gamma/B | Xi/B | gap | first | neg |",
            "|---|---|---:|---|---|---:|---:|---:|---:|---:|---|---|",
            *[format_record(record) for record in nonzero_sorted[:20]],
            "",
            "## Largest Nonzero Xi/B",
            "",
            "| row | source | hard | endpoint | side | I-gap | B/m_A | Gamma/B | Xi/B | gap | first | neg |",
            "|---|---|---:|---|---|---:|---:|---:|---:|---:|---|---|",
            *[format_record(record) for record in strongest[:20]],
            "",
            "## Reading",
            "",
            "Second-contact generation and two-contact phase separation are distinct. "
            "If `Xi/B` is often zero or far below `1`, the generated landing "
            "contact is not by itself an L5 certificate. The next useful proof "
            "target is an independence filter, or a direct exclusion of the "
            "dependent-contact endpoint branch.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    """Run the return-gate analysis."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="+", type=Path)
    args = parser.parse_args()
    paths = tuple(args.csv)
    print(summarize(paths, read_rows(paths)))


if __name__ == "__main__":
    main()
