"""Analyze dyadic cap-residue gaps for L5 active-interval probe CSVs.

This companion to ``analyze_l5_return_gate.py`` focuses on the current
cap-endpoint exclusion target.  For an active interval ``[alpha,beta]`` and
legal entrance progression ``Q + 2^L Z``, it computes

    delta = (Q - beta) mod 2^L.

When the interval width is below ``2^L``, the progression misses the interval
exactly when ``1 <= delta <= 2^L - width``.  In the observed endpoint probes,
the nearest representative is above the interval, so ``delta`` is the actual
integer miss distance.
"""

from __future__ import annotations

import argparse
import csv
from collections import Counter
from dataclasses import dataclass
from math import isfinite, log2
from pathlib import Path
from statistics import median


@dataclass(frozen=True)
class CapResidueRow:
    """One nearest-active-interval cap-residue record."""

    source_csv: str
    row_index: int
    row: str
    source: str
    formal_hard: bool
    active_hits: int
    interval_index: int
    interval_first: int
    interval_last: int
    interval_width: int
    modulus_bits: int
    modulus: int
    prefix_q: int
    side: str
    endpoint_source: str
    progression_distance: int
    delta_above: int
    exclusion_margin: int
    width_below_modulus: bool
    residue_excludes: bool
    prefix_q_above_beta: bool
    return_class: str
    xi_zero: bool | None
    xi_over_width: float | None

    @property
    def delta_bits(self) -> float:
        """Return ``log2(delta_above)``."""
        return log2_or_none(self.delta_above)

    @property
    def width_bits(self) -> float:
        """Return ``log2(interval_width)``."""
        return log2_or_none(self.interval_width)

    @property
    def margin_bits(self) -> float:
        """Return ``log2(exclusion_margin)``."""
        return log2_or_none(self.exclusion_margin)

    @property
    def delta_over_width(self) -> float:
        """Return cap-residue gap divided by active interval width."""
        return self.delta_above / self.interval_width


def parse_bool(value: str | None) -> bool:
    """Parse bool fields emitted as 0/1 strings."""
    return value == "1"


def parse_optional_bool(value: str | None) -> bool | None:
    """Parse optional bool fields emitted as 0/1 or empty strings."""
    if value is None or value == "":
        return None
    return parse_bool(value)


def parse_optional_float(value: str | None) -> float | None:
    """Parse optional float fields."""
    if value is None or value == "":
        return None
    return float(value)


def log2_or_none(value: int) -> float:
    """Return log2 for positive integers, using ``-inf`` at zero."""
    if value == 0:
        return float("-inf")
    return log2(abs(value))


def finite_profile(values: list[float]) -> str:
    """Return min/q50/q90/max over finite floats."""
    finite = sorted(value for value in values if isfinite(value))
    if not finite:
        return "-"
    q90 = finite[round(0.9 * (len(finite) - 1))]
    return f"{finite[0]:.6g}/{median(finite):.6g}/{q90:.6g}/{finite[-1]:.6g}"


def int_profile(values: list[int]) -> str:
    """Return min/q50/q90/max over ints."""
    if not values:
        return "-"
    ordered = sorted(values)
    q90 = ordered[round(0.9 * (len(ordered) - 1))]
    return f"{ordered[0]}/{median(ordered):.1f}/{q90}/{ordered[-1]}"


def compact_counter(counter: Counter[str], *, top: int = 6) -> str:
    """Return compact counter text."""
    if not counter:
        return "-"
    return ", ".join(f"`{key}`={value}" for key, value in counter.most_common(top))


def read_rows(paths: tuple[Path, ...]) -> list[CapResidueRow]:
    """Read active interval records and compute cap-residue gaps."""
    records: list[CapResidueRow] = []
    for path in paths:
        with path.open(newline="") as handle:
            for row_index, row in enumerate(csv.DictReader(handle)):
                if int(row["active_interval_count"]) <= 0:
                    continue
                modulus_bits = int(row["suffix_length"])
                modulus = 1 << modulus_bits
                first = int(row["nearest_interval_first"])
                last = int(row["nearest_interval_last"])
                width = int(row["nearest_interval_width"])
                prefix_q = int(row["prefix_base_q"])
                delta_above = (prefix_q - last) % modulus
                exclusion_margin = modulus - width - delta_above
                width_below_modulus = width < modulus
                residue_excludes = width_below_modulus and 1 <= delta_above <= modulus - width
                records.append(
                    CapResidueRow(
                        source_csv=str(path),
                        row_index=row_index,
                        row=f"({row['length']},{row['odd_steps']})",
                        source=row["source"],
                        formal_hard=parse_bool(row["formal_hard_band_pass"]),
                        active_hits=int(row["active_interval_progression_hits"]),
                        interval_index=int(row["nearest_interval_index"]),
                        interval_first=first,
                        interval_last=last,
                        interval_width=width,
                        modulus_bits=modulus_bits,
                        modulus=modulus,
                        prefix_q=prefix_q,
                        side=row["nearest_interval_side"],
                        endpoint_source=row["nearest_interval_bound_source"],
                        progression_distance=int(row["nearest_interval_progression_distance"]),
                        delta_above=delta_above,
                        exclusion_margin=exclusion_margin,
                        width_below_modulus=width_below_modulus,
                        residue_excludes=residue_excludes,
                        prefix_q_above_beta=prefix_q > last,
                        return_class=row["return_gate_class"],
                        xi_zero=parse_optional_bool(row["return_gate_xi_is_zero"]),
                        xi_over_width=parse_optional_float(row["return_gate_xi_over_width"]),
                    )
                )
    return records


def group_map(records: list[CapResidueRow]) -> dict[str, list[CapResidueRow]]:
    """Return standard groups."""
    return {
        "active": records,
        "formal_hard": [record for record in records if record.formal_hard],
        "cap_source": [record for record in records if record.endpoint_source.startswith("cap:")],
        "formal_cap": [
            record for record in records if record.formal_hard and record.endpoint_source.startswith("cap:")
        ],
        "second_contact": [record for record in records if record.return_class == "second_contact"],
        "xi_zero": [record for record in records if record.xi_zero is True],
        "xi_nonzero": [record for record in records if record.xi_zero is False],
    }


def summarize_group(name: str, group: list[CapResidueRow]) -> str:
    """Return one Markdown table row for a group."""
    return (
        "| "
        + " | ".join(
            [
                name,
                str(len(group)),
                str(sum(record.formal_hard for record in group)),
                str(sum(record.active_hits for record in group)),
                str(sum(record.residue_excludes for record in group)),
                str(sum(record.width_below_modulus for record in group)),
                str(sum(record.prefix_q_above_beta for record in group)),
                compact_counter(Counter(record.side for record in group)),
                compact_counter(Counter(record.endpoint_source for record in group)),
                finite_profile([record.delta_bits for record in group]),
                finite_profile([record.width_bits for record in group]),
                finite_profile([record.margin_bits for record in group]),
                finite_profile([log2(record.delta_over_width) for record in group]),
            ]
        )
        + " |"
    )


def threshold_rows(groups: dict[str, list[CapResidueRow]], thresholds: tuple[int, ...]) -> list[str]:
    """Return threshold rows for cap-residue gap bits."""
    lines = []
    for threshold in thresholds:
        cells = [str(threshold)]
        for name in ("active", "formal_hard", "cap_source", "formal_cap"):
            cells.append(str(sum(record.delta_bits <= threshold for record in groups[name])))
        lines.append("| " + " | ".join(cells) + " |")
    return lines


def format_record(record: CapResidueRow) -> str:
    """Return one compact record row."""
    return (
        "| "
        + " | ".join(
            [
                record.row,
                f"`{record.source}`",
                str(int(record.formal_hard)),
                str(record.interval_index),
                record.endpoint_source,
                record.side,
                f"{record.delta_bits:.6g}",
                f"{record.width_bits:.6g}",
                f"{log2(record.delta_over_width):.6g}",
                str(record.interval_width),
                record.return_class,
                "-" if record.xi_over_width is None else f"{record.xi_over_width:.6g}",
            ]
        )
        + " |"
    )


def summarize(paths: tuple[Path, ...], records: list[CapResidueRow]) -> str:
    """Return Markdown cap-residue summary."""
    groups = group_map(records)
    record_table_header = (
        "| row | source | hard | I | endpoint | side | delta bits | width bits | "
        "log2(delta/W) | W | class | Xi/B |"
    )
    lines = [
        "# L5 Cap-Residue Analysis",
        "",
        "Input files:",
        *[f"- `{path}`" for path in paths],
        "",
        "## Group Summary",
        "",
        "| group | records | formal hard | active hits | residue excludes | width<M | Q>beta | "
        "sides | endpoint sources | delta bits | width bits | margin bits | log2(delta/W) |",
        "|---|---:|---:|---:|---:|---:|---:|---|---|---:|---:|---:|---:|",
    ]
    for name, group in groups.items():
        lines.append(summarize_group(name, group))

    thresholds = (8, 12, 16, 18, 20, 24, 32)
    lines.extend(
        [
            "",
            "## Delta-Bit Threshold Counts",
            "",
            "| delta bits <= | active | formal hard | cap source | formal cap |",
            "|---:|---:|---:|---:|---:|",
            *threshold_rows(groups, thresholds),
            "",
            "## Endpoint Sources By Row",
            "",
        ]
    )
    by_row: dict[str, list[CapResidueRow]] = {}
    for record in records:
        by_row.setdefault(record.row, []).append(record)
    for row, group in sorted(by_row.items()):
        lines.append(f"- {row}: {compact_counter(Counter(record.endpoint_source for record in group), top=8)}")

    ordered = sorted(records, key=lambda record: (record.delta_bits, int(not record.formal_hard)))
    formal_ordered = [record for record in ordered if record.formal_hard]
    lines.extend(
        [
            "",
            "## Smallest Cap-Residue Gaps",
            "",
            record_table_header,
            "|---|---|---:|---:|---|---|---:|---:|---:|---:|---|---:|",
            *[format_record(record) for record in ordered[:20]],
            "",
            "## Smallest Formal-Hard Cap-Residue Gaps",
            "",
            record_table_header,
            "|---|---|---:|---:|---|---|---:|---:|---:|---:|---|---:|",
            *[format_record(record) for record in formal_ordered[:20]],
            "",
            "## Reading",
            "",
            "For the lifted progression target, `residue_excludes` is the exact interval "
            "miss condition `1 <= (Q-beta) mod 2^L <= 2^L-W`.  Large positive "
            "`log2(delta/W)` means the legal residue sits well above the active "
            "cell relative to its width, but this remains endpoint data unless "
            "the theorem branch is conditioned onto a legal active-cell hit.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    """Run cap-residue analysis."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="+", type=Path)
    args = parser.parse_args()
    paths = tuple(args.csv)
    print(summarize(paths, read_rows(paths)))


if __name__ == "__main__":
    main()
