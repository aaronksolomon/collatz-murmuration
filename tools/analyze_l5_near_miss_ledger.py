"""Summarize the L5 singleton near-miss variable from cap-residue CSVs.

The adversarial cap-residue probes emit ``cap_phase_numerator`` in the
orientation

    D(2^ell Q_b - c_v) - 3^o rho_min.

For the L5-main floor-contact near-miss

    Gamma = 3^o rho_min - D(2^ell r_2(s) - c_v),

the normalized variable is therefore

    kappa = n Gamma / (3^o rho_min)
          = -n * cap_contact_height_gap_over_ab_floor.

This analyzer makes that signed variable visible next to the existing
cap-residue, selector, and D3/L5B route labels.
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
class NearMissRow:
    """One active cap-residue row with derived near-miss fields."""

    source_csv: Path
    row_index: int
    length: int
    odd_steps: int
    source: str
    formal_hard: bool
    active_index: int
    upper_source: str
    width: int
    side: str
    cap_phase_positive: bool | None
    kappa_floor: float | None
    cap_phase_room_slack_bits: float | None
    cap_phase_p_interval_pass: bool | None
    cap_phase_forbidden_residue: bool | None
    delta_over_width_log2: float | None
    selector_scope: str
    selector_hit: bool | None
    selector_route: str
    selector_status: str
    harmful_status: str
    harmful_route: str
    return_class: str
    first_mismatch_event: str
    cell_forced_new_fiber_count: int | None
    best_forced_new_fiber_same_fiber: bool | None

    @property
    def row(self) -> str:
        """Return compact row label."""
        return f"({self.length},{self.odd_steps})"


def parse_bool(value: str | None) -> bool | None:
    """Parse optional 0/1 bool fields."""
    if value is None or value == "":
        return None
    return value == "1"


def parse_int(value: str | None) -> int | None:
    """Parse optional integer fields."""
    if value is None or value == "":
        return None
    return int(value)


def parse_float(value: str | None) -> float | None:
    """Parse optional float fields."""
    if value is None or value == "":
        return None
    return float(value)


def text(value: str | None, default: str = "-") -> str:
    """Return a nonempty text value."""
    return value if value else default


def profile(values: list[float]) -> str:
    """Return min/q50/q90/max for finite floats."""
    finite = sorted(value for value in values if isfinite(value))
    if not finite:
        return "-"
    q90 = finite[round(0.9 * (len(finite) - 1))]
    return f"{finite[0]:.6g}/{median(finite):.6g}/{q90:.6g}/{finite[-1]:.6g}"


def compact(counter: Counter[str], *, top: int = 8) -> str:
    """Return compact counter text."""
    if not counter:
        return "-"
    return ", ".join(f"`{key}`={value}" for key, value in counter.most_common(top))


def read_rows(paths: tuple[Path, ...]) -> list[NearMissRow]:
    """Read rows from cap-residue CSVs."""
    records: list[NearMissRow] = []
    for path in paths:
        with path.open(newline="") as handle:
            reader = csv.DictReader(handle)
            for row_index, row in enumerate(reader):
                active_index = parse_int(row.get("active_interval_index"))
                if active_index is None:
                    continue
                length = int(row["length"])
                height_gap = parse_float(row.get("cap_contact_height_gap_over_ab_floor"))
                kappa_floor = None if height_gap is None else -length * height_gap
                records.append(
                    NearMissRow(
                        source_csv=path,
                        row_index=row_index,
                        length=length,
                        odd_steps=int(row["odd_steps"]),
                        source=text(row.get("source")),
                        formal_hard=parse_bool(row.get("formal_hard_band_pass")) is True,
                        active_index=active_index,
                        upper_source=text(row.get("active_interval_upper_source")),
                        width=int(row.get("active_interval_width") or 0),
                        side=text(row.get("nearest_progression_side")),
                        cap_phase_positive=parse_bool(row.get("cap_phase_numerator_positive")),
                        kappa_floor=kappa_floor,
                        cap_phase_room_slack_bits=parse_float(row.get("cap_phase_room_slack_bits")),
                        cap_phase_p_interval_pass=parse_bool(row.get("cap_phase_p_interval_pass")),
                        cap_phase_forbidden_residue=parse_bool(row.get("cap_phase_forbidden_residue")),
                        delta_over_width_log2=parse_float(row.get("delta_over_width_log2")),
                        selector_scope=text(row.get("selector_scope_status")),
                        selector_hit=parse_bool(row.get("selector_hit")),
                        selector_route=text(row.get("selector_strict_route")),
                        selector_status=text(row.get("selector_certificate_status")),
                        harmful_status=text(row.get("harmful_middle_status")),
                        harmful_route=text(row.get("harmful_middle_route")),
                        return_class=text(row.get("return_class")),
                        first_mismatch_event=text(row.get("first_mismatch_event")),
                        cell_forced_new_fiber_count=parse_int(row.get("cell_forced_new_fiber_count")),
                        best_forced_new_fiber_same_fiber=parse_bool(row.get("best_forced_new_fiber_same_fiber")),
                    )
                )
    return records


def group_rows(records: list[NearMissRow]) -> dict[str, list[NearMissRow]]:
    """Return standard row groups."""
    return {
        "active": records,
        "formal_hard": [row for row in records if row.formal_hard],
        "cap_endpoint": [row for row in records if row.upper_source.startswith("cap:")],
        "theorem_scope": [row for row in records if row.selector_scope == "theorem_scope_candidate"],
        "selector_hit": [row for row in records if row.selector_hit is True],
        "p_interval": [row for row in records if row.cap_phase_p_interval_pass is True],
        "same_fiber": [row for row in records if row.best_forced_new_fiber_same_fiber is True],
    }


def bucket_kappa(value: float | None, *, threshold: float) -> str:
    """Classify one kappa value."""
    if value is None:
        return "missing"
    if value <= 0:
        return "nonpositive"
    if value <= threshold:
        return "target_window"
    return "positive_large"


def markdown_summary(records: list[NearMissRow], *, threshold: float, show: int) -> str:
    """Return a Markdown summary."""
    groups = group_rows(records)
    lines = [
        "# L5 Near-Miss Ledger",
        "",
        "Near-miss orientation:",
        "",
        "```math",
        "\\kappa_{\\mathrm{floor}}=-n\\,\\frac{D(2^\\ell Q_b-c_v)-3^o\\rho_{\\min}^A}{3^o\\rho_{\\min}^A}.",
        "```",
        "",
        f"Target-window bucket uses `0 < kappa <= {threshold:g}`.",
        "",
        "## Group Summary",
        "",
        (
            "| group | records | formal hard | target-window | nonpositive | "
            "positive-large | kappa min/q50/q90/max | delta/W log2 | "
            "p-interval | forbidden phase | side labels | selector scopes | routes |"
        ),
        "|---|---:|---:|---:|---:|---:|---|---|---:|---:|---|---|---|",
    ]
    for name, group in groups.items():
        kappa_values = [row.kappa_floor for row in group if row.kappa_floor is not None]
        buckets = Counter(bucket_kappa(row.kappa_floor, threshold=threshold) for row in group)
        lines.append(
            "| "
            + " | ".join(
                [
                    name,
                    str(len(group)),
                    str(sum(row.formal_hard for row in group)),
                    str(buckets["target_window"]),
                    str(buckets["nonpositive"]),
                    str(buckets["positive_large"]),
                    profile(kappa_values),
                    profile([row.delta_over_width_log2 for row in group if row.delta_over_width_log2 is not None]),
                    str(sum(row.cap_phase_p_interval_pass is True for row in group)),
                    str(sum(row.cap_phase_forbidden_residue is True for row in group)),
                    compact(Counter(row.side for row in group)),
                    compact(Counter(row.selector_scope for row in group)),
                    compact(Counter(row.selector_route for row in group)),
                ]
            )
            + " |"
        )

    interesting = sorted(
        records,
        key=lambda row: (
            row.kappa_floor is None,
            abs(row.kappa_floor) if row.kappa_floor is not None else float("inf"),
        ),
    )[:show]
    lines.extend(
        [
            "",
            "## Smallest Absolute Kappa Rows",
            "",
            (
                "| row | source | hard | active | side | kappa | delta/W log2 | "
                "p interval | phase forbidden | selector scope | selector route | "
                "harmful route | return | new fibers | same fiber |"
            ),
            "|---|---|---:|---:|---|---:|---:|---:|---:|---|---|---|---|---:|---:|",
        ]
    )
    for row in interesting:
        lines.append(
            "| "
            + " | ".join(
                [
                    row.row,
                    f"`{row.source}`",
                    str(int(row.formal_hard)),
                    str(row.active_index),
                    row.side,
                    "" if row.kappa_floor is None else f"{row.kappa_floor:.6g}",
                    "" if row.delta_over_width_log2 is None else f"{row.delta_over_width_log2:.6g}",
                    "" if row.cap_phase_p_interval_pass is None else str(int(row.cap_phase_p_interval_pass)),
                    "" if row.cap_phase_forbidden_residue is None else str(int(row.cap_phase_forbidden_residue)),
                    f"`{row.selector_scope}`",
                    f"`{row.selector_route}`",
                    f"`{row.harmful_route}`",
                    f"`{row.return_class}`",
                    "" if row.cell_forced_new_fiber_count is None else str(row.cell_forced_new_fiber_count),
                    ""
                    if row.best_forced_new_fiber_same_fiber is None
                    else str(int(row.best_forced_new_fiber_same_fiber)),
                ]
            )
            + " |"
        )
    lines.extend(
        [
            "",
            "## Interpretation",
            "",
            "- `target-window` rows are the direct L5-main danger bucket for this floor-contact coordinate.",
            "- `nonpositive` rows have the legal singleton on or above the AB floor-contact side in this orientation.",
            "- `positive_large` rows miss the dangerous one-sided band at the observed scale.",
            (
                "- `p-interval` and selector labels show whether the cap-residue "
                "route is certifying the miss or only classifying the same "
                "alignment quantity."
            ),
        ]
    )
    return "\n".join(lines) + "\n"


def write_csv(path: Path, records: list[NearMissRow], *, threshold: float) -> None:
    """Write derived ledger rows."""
    fields = [
        "source_csv",
        "row_index",
        "length",
        "odd_steps",
        "source",
        "formal_hard",
        "active_index",
        "upper_source",
        "side",
        "kappa_floor",
        "kappa_bucket",
        "delta_over_width_log2",
        "cap_phase_room_slack_bits",
        "cap_phase_p_interval_pass",
        "cap_phase_forbidden_residue",
        "selector_scope",
        "selector_hit",
        "selector_route",
        "selector_status",
        "harmful_status",
        "harmful_route",
        "return_class",
        "first_mismatch_event",
        "cell_forced_new_fiber_count",
        "best_forced_new_fiber_same_fiber",
    ]
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for row in records:
            writer.writerow(
                {
                    "source_csv": row.source_csv.as_posix(),
                    "row_index": row.row_index,
                    "length": row.length,
                    "odd_steps": row.odd_steps,
                    "source": row.source,
                    "formal_hard": int(row.formal_hard),
                    "active_index": row.active_index,
                    "upper_source": row.upper_source,
                    "side": row.side,
                    "kappa_floor": "" if row.kappa_floor is None else f"{row.kappa_floor:.17g}",
                    "kappa_bucket": bucket_kappa(row.kappa_floor, threshold=threshold),
                    "delta_over_width_log2": ""
                    if row.delta_over_width_log2 is None
                    else f"{row.delta_over_width_log2:.17g}",
                    "cap_phase_room_slack_bits": ""
                    if row.cap_phase_room_slack_bits is None
                    else f"{row.cap_phase_room_slack_bits:.17g}",
                    "cap_phase_p_interval_pass": ""
                    if row.cap_phase_p_interval_pass is None
                    else int(row.cap_phase_p_interval_pass),
                    "cap_phase_forbidden_residue": ""
                    if row.cap_phase_forbidden_residue is None
                    else int(row.cap_phase_forbidden_residue),
                    "selector_scope": row.selector_scope,
                    "selector_hit": "" if row.selector_hit is None else int(row.selector_hit),
                    "selector_route": row.selector_route,
                    "selector_status": row.selector_status,
                    "harmful_status": row.harmful_status,
                    "harmful_route": row.harmful_route,
                    "return_class": row.return_class,
                    "first_mismatch_event": row.first_mismatch_event,
                    "cell_forced_new_fiber_count": ""
                    if row.cell_forced_new_fiber_count is None
                    else row.cell_forced_new_fiber_count,
                    "best_forced_new_fiber_same_fiber": ""
                    if row.best_forced_new_fiber_same_fiber is None
                    else int(row.best_forced_new_fiber_same_fiber),
                }
            )


def main() -> None:
    """Run the analyzer."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="+", type=Path)
    parser.add_argument("--threshold", type=float, default=10.0)
    parser.add_argument("--show", type=int, default=16)
    parser.add_argument("--output-csv", type=Path)
    args = parser.parse_args()

    records = read_rows(tuple(args.csv))
    if args.output_csv is not None:
        write_csv(args.output_csv, records, threshold=args.threshold)
    print(markdown_summary(records, threshold=args.threshold, show=args.show))


if __name__ == "__main__":
    main()
