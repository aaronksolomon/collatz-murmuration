"""Search sparse frontier certificates separating supplied words from controls."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from itertools import product
from math import isfinite
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()


COST_FEATURES = (
    "green_floor_loss_bits",
    "mass_delay",
    "mass_l1",
    "green_well_distance_fraction",
)


@dataclass(frozen=True)
class ProbeRecord:
    """One supplied or control record in common certificate coordinates."""

    source: str
    group: str
    label: int
    row: tuple[int, int]
    word_int: str
    floor: float
    green_floor_loss_bits: float
    mass_delay: float
    mass_l1: float
    green_well_distance_fraction: float
    return_bits: float
    local_minima_fraction: float
    hercher_load: float

    def value(self, feature: str) -> float:
        """Return a certificate feature value."""
        return getattr(self, feature)


@dataclass(frozen=True)
class CertificateResult:
    """One coefficient vector and its observed margins."""

    coefficients: dict[str, float]
    support: int
    supplied_count: int
    supplied_min: float
    supplied_argmin: ProbeRecord
    group_count: int
    group_min: float
    group_argmin: ProbeRecord
    gap: float


def optional_float(row: dict[str, str], key: str, default: float = float("nan")) -> float:
    """Read a float field if present."""
    text = row.get(key, "")
    if text in {"", "None"}:
        return default
    return float(text)


def source_group(source: str) -> str:
    """Collapse classifier source labels into comparison groups."""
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


def record_from_classifier_row(row: dict[str, str]) -> ProbeRecord:
    """Convert a classifier CSV row."""
    source = row["source"]
    return ProbeRecord(
        source=source,
        group=source_group(source),
        label=int(row["label"]),
        row=(int(row["row_n"]), int(row["row_u"])),
        word_int=row["word_int"],
        floor=optional_float(row, "floor_ratio"),
        green_floor_loss_bits=optional_float(row, "green_floor_loss_bits"),
        mass_delay=optional_float(row, "mass_delay"),
        mass_l1=optional_float(row, "mass_l1"),
        green_well_distance_fraction=optional_float(
            row,
            "green_well_distance_fraction",
        ),
        return_bits=optional_float(row, "return_bits"),
        local_minima_fraction=optional_float(row, "local_minima_fraction"),
        hercher_load=optional_float(row, "hercher_load"),
    )


def record_from_supplied_row(path: Path, row: dict[str, str]) -> ProbeRecord:
    """Convert a supplied frontier CSV row."""
    length = int(row["length"])
    local_minima = optional_float(row, "local_minima")
    set_name = row.get("set", "supplied")
    return ProbeRecord(
        source=f"supplied:{path.stem}:{set_name}",
        group="supplied",
        label=1,
        row=(length, int(row["odd_steps"])),
        word_int=row["word_int"],
        floor=optional_float(row, "floor"),
        green_floor_loss_bits=optional_float(row, "green_floor_loss_bits"),
        mass_delay=optional_float(row, "mass_delay"),
        mass_l1=optional_float(row, "mass_l1"),
        green_well_distance_fraction=optional_float(
            row,
            "green_well_distance_fraction",
        ),
        return_bits=optional_float(row, "return_bits"),
        local_minima_fraction=local_minima / length if isfinite(local_minima) else float("nan"),
        hercher_load=optional_float(row, "hercher_load"),
    )


def read_classifier_csv(path: Path) -> tuple[ProbeRecord, ...]:
    """Read a classifier-coordinate CSV."""
    with path.open(newline="") as handle:
        return tuple(record_from_classifier_row(row) for row in csv.DictReader(handle))


def read_supplied_csv(path: Path) -> tuple[ProbeRecord, ...]:
    """Read supplied records from frontier or classifier-coordinate CSV."""
    with path.open(newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames and {"source", "label", "row_n"}.issubset(reader.fieldnames):
            return tuple(
                record_from_classifier_row(row) for row in reader if int(row["label"]) == 1
            )
        return tuple(record_from_supplied_row(path, row) for row in reader)


def dedupe(records: tuple[ProbeRecord, ...]) -> tuple[ProbeRecord, ...]:
    """Keep one row per group/word, preferring higher floor."""
    best: dict[tuple[str, tuple[int, int], str], ProbeRecord] = {}
    for record in records:
        key = record.group, record.row, record.word_int
        if key not in best or record.floor > best[key].floor:
            best[key] = record
    return tuple(best.values())


def parse_row(text: str) -> tuple[int, int]:
    """Parse a row as length,odd_steps."""
    left, right = text.split(",", maxsplit=1)
    return int(left), int(right)


def parse_grid(text: str) -> tuple[float, ...]:
    """Parse a comma-separated coefficient grid."""
    values = tuple(float(part) for part in text.split(",") if part)
    if not values:
        raise argparse.ArgumentTypeError("grid must contain at least one value")
    return values


def finite_record(record: ProbeRecord) -> bool:
    """Return whether all certificate features are finite."""
    return all(isfinite(record.value(feature)) for feature in ("floor", *COST_FEATURES))


def certificate_value(record: ProbeRecord, coefficients: dict[str, float]) -> float:
    """Return cost minus floor."""
    cost = sum(coefficients[feature] * record.value(feature) for feature in COST_FEATURES)
    return cost - record.floor


def coefficient_vectors(
    grids: dict[str, tuple[float, ...]],
    *,
    max_support: int,
) -> tuple[dict[str, float], ...]:
    """Return nonzero sparse coefficient vectors."""
    vectors = []
    for values in product(*(grids[feature] for feature in COST_FEATURES)):
        coefficients = dict(zip(COST_FEATURES, values, strict=True))
        support = sum(value != 0 for value in coefficients.values())
        if support == 0 or support > max_support:
            continue
        vectors.append(coefficients)
    return tuple(vectors)


def select_records(
    records: tuple[ProbeRecord, ...],
    *,
    row: tuple[int, int] | None,
    min_floor: float | None,
) -> tuple[ProbeRecord, ...]:
    """Select finite records for one row and floor band."""
    selected = []
    for record in records:
        if row is not None and record.row != row:
            continue
        if min_floor is not None and record.floor < min_floor:
            continue
        if finite_record(record):
            selected.append(record)
    return tuple(selected)


def best_result(
    *,
    supplied: tuple[ProbeRecord, ...],
    controls: tuple[ProbeRecord, ...],
    coefficients: dict[str, float],
) -> CertificateResult:
    """Score one coefficient vector against one control group."""
    supplied_argmin = min(supplied, key=lambda record: certificate_value(record, coefficients))
    group_argmin = min(controls, key=lambda record: certificate_value(record, coefficients))
    supplied_min = certificate_value(supplied_argmin, coefficients)
    group_min = certificate_value(group_argmin, coefficients)
    return CertificateResult(
        coefficients=coefficients,
        support=sum(value != 0 for value in coefficients.values()),
        supplied_count=len(supplied),
        supplied_min=supplied_min,
        supplied_argmin=supplied_argmin,
        group_count=len(controls),
        group_min=group_min,
        group_argmin=group_argmin,
        gap=supplied_min - group_min,
    )


def format_coefficients(coefficients: dict[str, float]) -> str:
    """Format nonzero coefficients compactly."""
    return " + ".join(
        f"{value:g}*{feature}" for feature, value in coefficients.items() if value != 0
    )


def print_results(
    group: str,
    results: tuple[CertificateResult, ...],
    *,
    top: int,
) -> None:
    """Print a compact Markdown report."""
    print(f"## Control group: {group}")
    print()
    print(
        "| rank | support | gap | supplied min | control min | coefficients | "
        "supplied floor/green/delay/well | control floor/green/delay/well |"
    )
    print("|---:|---:|---:|---:|---:|---|---|---|")
    for rank, result in enumerate(results[:top], start=1):
        supplied = result.supplied_argmin
        control = result.group_argmin
        print(
            f"| {rank} | {result.support} | {result.gap:.6f} | "
            f"{result.supplied_min:.6f} | {result.group_min:.6f} | "
            f"`{format_coefficients(result.coefficients)}` | "
            f"{supplied.floor:.3f}/{supplied.green_floor_loss_bits:.3f}/"
            f"{supplied.mass_delay:.3f}/{supplied.green_well_distance_fraction:.3f} | "
            f"{control.floor:.3f}/{control.green_floor_loss_bits:.3f}/"
            f"{control.mass_delay:.3f}/{control.green_well_distance_fraction:.3f} |"
        )
    print()


def write_csv(
    path: Path,
    rows: list[tuple[str, CertificateResult]],
) -> None:
    """Write certificate scan results."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = (
        "control_group",
        "support",
        "gap",
        "supplied_count",
        "control_count",
        "supplied_min",
        "control_min",
        "supplied_floor",
        "supplied_green_floor_loss_bits",
        "supplied_mass_delay",
        "supplied_mass_l1",
        "supplied_green_well_distance_fraction",
        "control_floor",
        "control_green_floor_loss_bits",
        "control_mass_delay",
        "control_mass_l1",
        "control_green_well_distance_fraction",
        *COST_FEATURES,
    )
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for group, result in rows:
            supplied = result.supplied_argmin
            control = result.group_argmin
            writer.writerow(
                (
                    group,
                    result.support,
                    f"{result.gap:.17g}",
                    result.supplied_count,
                    result.group_count,
                    f"{result.supplied_min:.17g}",
                    f"{result.group_min:.17g}",
                    f"{supplied.floor:.17g}",
                    f"{supplied.green_floor_loss_bits:.17g}",
                    f"{supplied.mass_delay:.17g}",
                    f"{supplied.mass_l1:.17g}",
                    f"{supplied.green_well_distance_fraction:.17g}",
                    f"{control.floor:.17g}",
                    f"{control.green_floor_loss_bits:.17g}",
                    f"{control.mass_delay:.17g}",
                    f"{control.mass_l1:.17g}",
                    f"{control.green_well_distance_fraction:.17g}",
                    *(f"{result.coefficients[feature]:.17g}" for feature in COST_FEATURES),
                )
            )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--supplied-csv", action="append", type=Path, required=True)
    parser.add_argument("--control-csv", action="append", type=Path, required=True)
    parser.add_argument("--control-group", action="append", default=[])
    parser.add_argument("--row", type=parse_row)
    parser.add_argument("--min-floor", type=float, default=0.15)
    parser.add_argument("--max-support", type=int, default=3)
    parser.add_argument(
        "--green-grid",
        type=parse_grid,
        default=parse_grid("0,0.02,0.04,0.06,0.08,0.1"),
    )
    parser.add_argument("--delay-grid", type=parse_grid, default=parse_grid("0,0.25,0.5,0.75,1"))
    parser.add_argument("--mass-l1-grid", type=parse_grid, default=parse_grid("0,0.25,0.5"))
    parser.add_argument("--well-grid", type=parse_grid, default=parse_grid("0,0.25,0.5,0.75,1"))
    parser.add_argument("--top", type=int, default=8)
    parser.add_argument("--csv", type=Path)
    args = parser.parse_args()

    supplied = dedupe(
        tuple(record for path in args.supplied_csv for record in read_supplied_csv(path))
    )
    controls = dedupe(
        tuple(
            record
            for path in args.control_csv
            for record in read_classifier_csv(path)
            if record.label == 0
        )
    )
    supplied = select_records(supplied, row=args.row, min_floor=args.min_floor)
    controls = select_records(controls, row=args.row, min_floor=args.min_floor)
    groups = tuple(args.control_group or ("ab_local_top_floor", "cyclic_matched"))
    grids = {
        "green_floor_loss_bits": args.green_grid,
        "mass_delay": args.delay_grid,
        "mass_l1": args.mass_l1_grid,
        "green_well_distance_fraction": args.well_grid,
    }
    vectors = coefficient_vectors(grids, max_support=args.max_support)
    all_rows: list[tuple[str, CertificateResult]] = []

    print("# Integer Cone Certificate Scan")
    print()
    print(f"supplied records: {len(supplied)}")
    print(f"control records: {len(controls)}")
    print(f"coefficient vectors: {len(vectors)}")
    print()

    for group in groups:
        group_controls = tuple(record for record in controls if record.group == group)
        if not supplied or not group_controls:
            print(f"## Control group: {group}")
            print()
            print("No records.")
            print()
            continue
        results = tuple(
            sorted(
                (
                    best_result(
                        supplied=supplied,
                        controls=group_controls,
                        coefficients=coefficients,
                    )
                    for coefficients in vectors
                ),
                key=lambda item: (item.support, -item.gap),
            )
        )
        best_by_support = []
        for support in range(1, args.max_support + 1):
            support_results = [result for result in results if result.support == support]
            best_by_support.extend(support_results[: args.top])
        print_results(group, tuple(best_by_support), top=len(best_by_support))
        all_rows.extend((group, result) for result in results)

    if args.csv is not None:
        write_csv(args.csv, all_rows)
        print(f"wrote CSV: {args.csv}")


if __name__ == "__main__":
    main()
