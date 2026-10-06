"""Summarize best supplied AB-floor envelopes from saved working-data CSVs."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from math import exp, log
from pathlib import Path


@dataclass(frozen=True)
class FloorPoint:
    """One saved supplied-floor observation."""

    source: str
    file: str
    row: tuple[int, int]
    matched: int
    floor_top: float
    floor_q90: float | None
    return_bits: float | None
    local_minima: float | None


@dataclass(frozen=True)
class ExponentialFit:
    """Log-linear fit for supplied floor versus row length."""

    intercept: float
    slope: float
    count: int

    @property
    def half_life_rows(self) -> float:
        """Return row-length half-life implied by the fitted slope."""
        return log(0.5) / self.slope if self.slope < 0 else float("inf")

    def predict(self, length: int) -> float:
        """Return predicted floor at one row length."""
        return exp(self.intercept + self.slope * length)


def optional_float(text: str | None) -> float | None:
    """Parse optional CSV float."""
    if text is None or text == "":
        return None
    return float(text)


def read_grid_points(path: Path) -> tuple[FloorPoint, ...]:
    """Read unfiltered row summaries from an adversarial trace grid CSV."""
    points = []
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            if row.get("filter") != "unfiltered":
                continue
            floor_top = optional_float(row.get("floor_top"))
            if floor_top is None or floor_top <= 0:
                continue
            points.append(
                FloorPoint(
                    source="grid",
                    file=path.name,
                    row=(int(row["length"]), int(row["odd_steps"])),
                    matched=int(row["matched"]),
                    floor_top=floor_top,
                    floor_q90=optional_float(row.get("floor_q90")),
                    return_bits=optional_float(row.get("top_return_bits")),
                    local_minima=optional_float(row.get("top_m")),
                )
            )
    return tuple(points)


def read_tailored_points(path: Path) -> tuple[FloorPoint, ...]:
    """Read best row floors from a tailored reverse/supplied candidate CSV."""
    by_row: dict[tuple[int, int], list[dict[str, str]]] = {}
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            if not row.get("floor"):
                continue
            key = (int(row["length"]), int(row["odd_steps"]))
            by_row.setdefault(key, []).append(row)

    points = []
    for row_key, rows in by_row.items():
        best = max(rows, key=lambda row: float(row["floor"]))
        points.append(
            FloorPoint(
                source="tailored",
                file=path.name,
                row=row_key,
                matched=len(rows),
                floor_top=float(best["floor"]),
                floor_q90=None,
                return_bits=optional_float(best.get("return_bits")),
                local_minima=optional_float(best.get("local_minima")),
            )
        )
    return tuple(points)


def collect_points(data_dir: Path) -> tuple[FloorPoint, ...]:
    """Collect grid and tailored supplied-floor points from a data directory."""
    points: list[FloorPoint] = []
    for path in sorted(data_dir.glob("adversarial_trace_grid*.csv")):
        points.extend(read_grid_points(path))
    for path in sorted(data_dir.glob("tailored_trace_reverse*.csv")):
        points.extend(read_tailored_points(path))
    return tuple(points)


def best_by_row(points: tuple[FloorPoint, ...]) -> tuple[FloorPoint, ...]:
    """Return the highest supplied floor for each row."""
    best: dict[tuple[int, int], FloorPoint] = {}
    for point in points:
        if point.row not in best or point.floor_top > best[point.row].floor_top:
            best[point.row] = point
    return tuple(sorted(best.values(), key=lambda point: point.row))


def fit_exponential(points: tuple[FloorPoint, ...]) -> ExponentialFit:
    """Fit ``log(floor_top) = intercept + slope * length``."""
    if len(points) < 2:
        raise ValueError("at least two points are required for a trend fit")
    xs = [float(point.row[0]) for point in points]
    ys = [log(point.floor_top) for point in points]
    x_mean = sum(xs) / len(xs)
    y_mean = sum(ys) / len(ys)
    denominator = sum((x - x_mean) ** 2 for x in xs)
    if denominator == 0:
        raise ValueError("trend fit requires distinct row lengths")
    slope = sum((x - x_mean) * (y - y_mean) for x, y in zip(xs, ys, strict=True))
    slope /= denominator
    return ExponentialFit(
        intercept=y_mean - slope * x_mean,
        slope=slope,
        count=len(points),
    )


def display_optional(value: float | None, *, digits: int = 3) -> str:
    """Return display text for an optional float."""
    return "-" if value is None else f"{value:.{digits}f}"


def print_points(points: tuple[FloorPoint, ...]) -> None:
    """Print best row points as a markdown table."""
    print("| row | source | file | matched | top | q90 | Q bits | m |")
    print("|---:|---|---|---:|---:|---:|---:|---:|")
    for point in points:
        print(
            f"| ({point.row[0]},{point.row[1]}) | {point.source} | {point.file} | "
            f"{point.matched} | {point.floor_top:.3f} | "
            f"{display_optional(point.floor_q90)} | "
            f"{display_optional(point.return_bits)} | "
            f"{display_optional(point.local_minima, digits=0)} |"
        )


def print_fit(label: str, fit: ExponentialFit, *, predictions: tuple[int, ...]) -> None:
    """Print one exponential fit."""
    print()
    print(f"## {label}")
    print()
    print(
        f"`log(top) = {fit.intercept:.3f} + {fit.slope:.5f} n`, "
        f"points `{fit.count}`, half-life `{fit.half_life_rows:.1f}` rows."
    )
    print()
    print("| n | predicted top |")
    print("|---:|---:|")
    for length in predictions:
        print(f"| {length} | {fit.predict(length):.3f} |")


def positive_return_or_unknown(point: FloorPoint) -> bool:
    """Return whether a point has positive return quality or no recorded Q field."""
    return point.return_bits is None or point.return_bits > 0


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=Path("working_data"))
    parser.add_argument("--predict", type=int, action="append", default=[65, 149, 233, 317, 401])
    args = parser.parse_args()

    points = best_by_row(collect_points(args.data_dir))
    print("# Supplied AB-Floor Trend")
    print()
    print_points(points)

    if len(points) >= 2:
        print_fit("All Best Rows", fit_exponential(points), predictions=tuple(args.predict))
    positive = tuple(point for point in points if positive_return_or_unknown(point))
    if len(positive) >= 2:
        print_fit(
            "Positive Return / Unknown Return Rows",
            fit_exponential(positive),
            predictions=tuple(args.predict),
        )


if __name__ == "__main__":
    main()
