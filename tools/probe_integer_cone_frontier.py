"""Probe multi-coordinate frontiers for integer-supplied words."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from math import isfinite
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()


FRONTIER_COSTS = (
    "green_floor_loss_bits",
    "mass_delay",
    "mass_l1",
    "green_well_distance_fraction",
)

PERCENTILE_FEATURES = (
    "floor_ratio",
    "green_floor_loss_bits",
    "mass_delay",
    "mass_l1",
    "local_minima_fraction",
    "hercher_load",
    "green_well_distance_fraction",
    "ab_hamming_fraction",
)


@dataclass(frozen=True)
class ConeRow:
    """One classifier row."""

    raw: dict[str, str]

    @property
    def source(self) -> str:
        """Return source label."""
        return self.raw["source"]

    @property
    def label(self) -> int:
        """Return 1 for supplied, 0 for control."""
        return int(self.raw["label"])

    @property
    def row(self) -> tuple[int, int]:
        """Return cycle row."""
        return int(self.raw["row_n"]), int(self.raw["row_u"])

    def value(self, feature: str) -> float:
        """Return numeric feature value."""
        text = self.raw.get(feature, "")
        if text == "" or text == "None":
            return float("nan")
        return float(text)


@dataclass(frozen=True)
class FrontierRecord:
    """One supplied word scored against a control frontier."""

    source: str
    row_n: int
    row_u: int
    word_int: str
    control_group: str
    controls: int
    dominated: bool
    control_distance_delta: float
    floor_ratio: float
    return_bits: float
    height_bits: float
    ab_hamming_fraction: float
    floor_percentile: float
    green_loss_low_percentile: float
    mass_delay_low_percentile: float
    mass_l1_low_percentile: float
    local_minima_high_percentile: float
    hercher_load_high_percentile: float
    well_distance_low_percentile: float
    joint_min_percentile: float
    joint_mean_percentile: float
    green_floor_loss_bits: float
    mass_delay: float
    mass_l1: float
    local_minima_fraction: float
    hercher_load: float
    green_well_distance_fraction: float


def read_rows(path: Path) -> tuple[ConeRow, ...]:
    """Read classifier rows."""
    with path.open(newline="") as handle:
        return tuple(ConeRow(row) for row in csv.DictReader(handle))


def source_group(source: str) -> str:
    """Collapse source labels into frontier comparison groups."""
    if source.startswith("supplied:"):
        return "supplied"
    if source == "control_cyclic_hamming_matched":
        return "cyclic_matched"
    if source == "control_hamming_matched":
        return "fixed_matched"
    if source.startswith("control_top_floor"):
        return "ab_local_top_floor"
    if source.startswith("control_random"):
        return "random_ab_swaps"
    if source == "control:AB":
        return "ab"
    return source


def finite_values(rows: tuple[ConeRow, ...], feature: str) -> list[float]:
    """Return finite feature values."""
    return [row.value(feature) for row in rows if isfinite(row.value(feature))]


def percentile_higher(value: float, controls: tuple[ConeRow, ...], feature: str) -> float:
    """Return share of controls at or below value."""
    values = finite_values(controls, feature)
    if not values or not isfinite(value):
        return float("nan")
    return sum(item <= value for item in values) / len(values)


def percentile_lower(value: float, controls: tuple[ConeRow, ...], feature: str) -> float:
    """Return share of controls at or above value."""
    values = finite_values(controls, feature)
    if not values or not isfinite(value):
        return float("nan")
    return sum(item >= value for item in values) / len(values)


def dominated_by_control(supplied: ConeRow, controls: tuple[ConeRow, ...]) -> bool:
    """Return whether a control is at least as good in floor and core costs."""
    floor = supplied.value("floor_ratio")
    costs = {feature: supplied.value(feature) for feature in FRONTIER_COSTS}
    for control in controls:
        if control.value("floor_ratio") < floor:
            continue
        if all(control.value(feature) <= value for feature, value in costs.items()):
            return True
    return False


def selected_controls(
    supplied: ConeRow,
    rows: tuple[ConeRow, ...],
    *,
    group: str,
    distance_tolerance: float | None,
) -> tuple[ConeRow, ...]:
    """Return controls for one supplied row and comparison group."""
    target_distance = supplied.value("ab_hamming_fraction")
    controls = tuple(
        row
        for row in rows
        if row.label == 0 and row.row == supplied.row and source_group(row.source) == group
    )
    if distance_tolerance is None:
        return controls
    matched = tuple(
        row
        for row in controls
        if abs(row.value("ab_hamming_fraction") - target_distance) <= distance_tolerance
    )
    return matched or controls


def mean(values: tuple[float, ...]) -> float:
    """Return mean of finite values."""
    finite = [value for value in values if isfinite(value)]
    return sum(finite) / len(finite) if finite else float("nan")


def score_supplied(
    supplied: ConeRow,
    controls: tuple[ConeRow, ...],
    *,
    group: str,
) -> FrontierRecord:
    """Score supplied word against one control group."""
    floor_pct = percentile_higher(supplied.value("floor_ratio"), controls, "floor_ratio")
    green_pct = percentile_lower(
        supplied.value("green_floor_loss_bits"),
        controls,
        "green_floor_loss_bits",
    )
    delay_pct = percentile_lower(supplied.value("mass_delay"), controls, "mass_delay")
    mass_l1_pct = percentile_lower(supplied.value("mass_l1"), controls, "mass_l1")
    local_pct = percentile_higher(
        supplied.value("local_minima_fraction"),
        controls,
        "local_minima_fraction",
    )
    load_pct = percentile_higher(supplied.value("hercher_load"), controls, "hercher_load")
    well_pct = percentile_lower(
        supplied.value("green_well_distance_fraction"),
        controls,
        "green_well_distance_fraction",
    )
    joint = (
        floor_pct,
        green_pct,
        delay_pct,
        mass_l1_pct,
        local_pct,
        load_pct,
        well_pct,
    )
    control_distances = finite_values(controls, "ab_hamming_fraction")
    distance_delta = (
        supplied.value("ab_hamming_fraction") - mean(tuple(control_distances))
        if control_distances
        else float("nan")
    )
    return FrontierRecord(
        source=supplied.source,
        row_n=supplied.row[0],
        row_u=supplied.row[1],
        word_int=supplied.raw["word_int"],
        control_group=group,
        controls=len(controls),
        dominated=dominated_by_control(supplied, controls),
        control_distance_delta=distance_delta,
        floor_ratio=supplied.value("floor_ratio"),
        return_bits=supplied.value("return_bits"),
        height_bits=supplied.value("height_bits"),
        ab_hamming_fraction=supplied.value("ab_hamming_fraction"),
        floor_percentile=floor_pct,
        green_loss_low_percentile=green_pct,
        mass_delay_low_percentile=delay_pct,
        mass_l1_low_percentile=mass_l1_pct,
        local_minima_high_percentile=local_pct,
        hercher_load_high_percentile=load_pct,
        well_distance_low_percentile=well_pct,
        joint_min_percentile=min(joint),
        joint_mean_percentile=mean(joint),
        green_floor_loss_bits=supplied.value("green_floor_loss_bits"),
        mass_delay=supplied.value("mass_delay"),
        mass_l1=supplied.value("mass_l1"),
        local_minima_fraction=supplied.value("local_minima_fraction"),
        hercher_load=supplied.value("hercher_load"),
        green_well_distance_fraction=supplied.value("green_well_distance_fraction"),
    )


def probe_frontiers(
    rows: tuple[ConeRow, ...],
    *,
    groups: tuple[str, ...],
    distance_tolerance: float | None,
) -> tuple[FrontierRecord, ...]:
    """Score supplied rows against requested frontiers."""
    supplied_rows = tuple(row for row in rows if row.label == 1)
    records = []
    for supplied in supplied_rows:
        for group in groups:
            controls = selected_controls(
                supplied,
                rows,
                group=group,
                distance_tolerance=distance_tolerance if group != "ab_local_top_floor" else None,
            )
            if controls:
                records.append(score_supplied(supplied, controls, group=group))
    return tuple(records)


def write_csv(path: Path, records: tuple[FrontierRecord, ...]) -> None:
    """Write frontier records."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = tuple(FrontierRecord.__dataclass_fields__)
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for record in records:
            writer.writerow(tuple(getattr(record, field) for field in fields))


def quantile(values: list[float], fraction: float) -> float:
    """Return nearest-rank quantile."""
    if not values:
        return float("nan")
    ordered = sorted(values)
    index = min(len(ordered) - 1, round(fraction * (len(ordered) - 1)))
    return ordered[index]


def print_report(records: tuple[FrontierRecord, ...], *, top: int) -> None:
    """Print compact frontier report."""
    print("# Integer Cone Multi-Coordinate Frontier Probe")
    print()
    print(
        "| control group | count | dominated | joint min q50/top | "
        "joint mean q50/top | floor pct q50/top |"
    )
    print("|---|---:|---:|---:|---:|---:|")
    for group in sorted({record.control_group for record in records}):
        selected = [record for record in records if record.control_group == group]
        print(
            f"| {group} | {len(selected)} | "
            f"{sum(record.dominated for record in selected)} | "
            f"{quantile([record.joint_min_percentile for record in selected], 0.5):.3f}/"
            f"{max(record.joint_min_percentile for record in selected):.3f} | "
            f"{quantile([record.joint_mean_percentile for record in selected], 0.5):.3f}/"
            f"{max(record.joint_mean_percentile for record in selected):.3f} | "
            f"{quantile([record.floor_percentile for record in selected], 0.5):.3f}/"
            f"{max(record.floor_percentile for record in selected):.3f} |"
        )
    print()
    print("## Best Joint Frontier Candidates")
    print()
    print(
        "| rank | group | source | row | floor | Q | joint min | joint mean | "
        "green pct | delay pct | local pct | well pct | dominated |"
    )
    print("|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|")
    for rank, record in enumerate(
        sorted(records, key=lambda item: item.joint_mean_percentile, reverse=True)[:top],
        start=1,
    ):
        print(
            f"| {rank} | {record.control_group} | {record.source} | "
            f"({record.row_n},{record.row_u}) | {record.floor_ratio:.3f} | "
            f"{record.return_bits:.3f} | {record.joint_min_percentile:.3f} | "
            f"{record.joint_mean_percentile:.3f} | "
            f"{record.green_loss_low_percentile:.3f} | "
            f"{record.mass_delay_low_percentile:.3f} | "
            f"{record.local_minima_high_percentile:.3f} | "
            f"{record.well_distance_low_percentile:.3f} | "
            f"{'yes' if record.dominated else 'no'} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--classifier-csv", type=Path, required=True)
    parser.add_argument(
        "--control-group",
        action="append",
        default=None,
        choices=("ab_local_top_floor", "cyclic_matched", "fixed_matched", "random_ab_swaps"),
    )
    parser.add_argument("--distance-tolerance", type=float, default=0.03)
    parser.add_argument("--top", type=int, default=20)
    parser.add_argument("--csv", type=Path)
    args = parser.parse_args()
    if args.distance_tolerance < 0:
        raise SystemExit("--distance-tolerance must be nonnegative")
    if args.top <= 0:
        raise SystemExit("--top must be positive")

    records = probe_frontiers(
        read_rows(args.classifier_csv),
        groups=tuple(args.control_group or ("ab_local_top_floor", "cyclic_matched")),
        distance_tolerance=args.distance_tolerance,
    )
    print_report(records, top=args.top)
    if args.csv is not None:
        write_csv(args.csv, records)
        print(f"\nwrote CSV: {args.csv}")


if __name__ == "__main__":
    main()
