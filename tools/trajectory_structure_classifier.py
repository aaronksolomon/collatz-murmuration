"""Classify integer trajectory-window supply into row, m, floor, and return layers."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from math import exp, lgamma, log, pi, sqrt
from pathlib import Path


@dataclass(frozen=True)
class GridSummaryRow:
    """One row/filter summary from a trace-grid CSV."""

    source_file: str
    row: tuple[int, int]
    label: str
    min_m: int | None
    max_m: int | None
    seen: int
    eligible: int
    matched: int
    floor_q50: float | None
    floor_q90: float | None
    floor_top: float | None
    top_m: float | None
    top_return_bits: float | None
    avg_m: float | None
    avg_floor: float | None
    avg_green_share: float | None
    avg_black_share: float | None
    avg_white_share: float | None

    @property
    def is_unfiltered(self) -> bool:
        """Return whether this is a row-level summary rather than an m-band."""
        return self.label == "unfiltered" or self.label.startswith("Q>=")


@dataclass(frozen=True)
class RowStructure:
    """Best available structural summary for one row."""

    row: tuple[int, int]
    source_file: str
    seen: int
    eligible: int
    matched: int
    floor_top: float | None
    top_m: float | None
    top_return_bits: float | None
    avg_m: float | None
    max_band_label: str | None
    max_band_min_m: int | None
    max_band_max_m: int | None
    max_band_hits: int
    max_band_floor: float | None

    @property
    def length(self) -> int:
        """Return row length."""
        return self.row[0]

    @property
    def odd_steps(self) -> int:
        """Return odd-step count."""
        return self.row[1]

    @property
    def odd_density(self) -> float:
        """Return odd-step density."""
        return self.odd_steps / self.length

    @property
    def ab_local_minima(self) -> int:
        """Return AB local-minimum count for this row."""
        return self.length - self.odd_steps

    @property
    def random_m_expectation(self) -> float:
        """Return expected one-run count in a random fixed-row word."""
        return self.odd_steps * (self.length - self.odd_steps) / self.length

    @property
    def eligible_rate(self) -> float:
        """Return eligible trajectories per sampled seed."""
        return self.eligible / self.seen if self.seen else 0.0

    @property
    def match_rate_per_seed(self) -> float:
        """Return matched windows per sampled seed."""
        return self.matched / self.seen if self.seen else 0.0

    @property
    def match_rate_per_eligible(self) -> float:
        """Return matched windows per eligible trajectory."""
        return self.matched / self.eligible if self.eligible else 0.0

    @property
    def max_m_to_ab_ratio(self) -> float | None:
        """Return top supplied m divided by AB m."""
        if self.top_m is None or self.ab_local_minima == 0:
            return None
        return self.top_m / self.ab_local_minima

    @property
    def max_band_to_ab_range(self) -> tuple[float, float] | None:
        """Return highest nonempty m-band range divided by AB m."""
        if self.max_band_min_m is None or self.max_band_max_m is None or self.ab_local_minima == 0:
            return None
        return (
            self.max_band_min_m / self.ab_local_minima,
            self.max_band_max_m / self.ab_local_minima,
        )

    @property
    def max_band_observed_share(self) -> float | None:
        """Return observed share of matches in the highest nonempty m band."""
        if self.matched <= 0 or self.max_band_hits <= 0:
            return None
        return self.max_band_hits / self.matched

    @property
    def max_band_random_share(self) -> float | None:
        """Return random fixed-row share for the highest nonempty m band."""
        if self.max_band_min_m is None or self.max_band_max_m is None:
            return None
        return cyclic_run_band_probability(
            self.length,
            self.odd_steps,
            self.max_band_min_m,
            self.max_band_max_m,
        )

    @property
    def row_cost(self) -> float:
        """Return KL row cost D(p || 1/2)."""
        return binary_kl_half(self.odd_density)

    @property
    def binomial_local_probability(self) -> float:
        """Return local normal/Stirling approximation for exact row probability."""
        p = self.odd_density
        variance = self.length * p * (1.0 - p)
        if variance <= 0:
            return 0.0
        return exp(-self.length * self.row_cost) / sqrt(2.0 * pi * variance)

    @property
    def pressure_class(self) -> str:
        """Return coarse structural class for the observed supplied row."""
        if self.matched == 0:
            return "empty"
        band_ratio = self.max_band_to_ab_range
        high_m = band_ratio is not None and band_ratio[0] >= 0.70
        elevated_m = band_ratio is not None and band_ratio[1] >= 0.70
        strong_floor = self.floor_top is not None and self.floor_top >= 0.15
        good_return = self.top_return_bits is not None and self.top_return_bits > 0.0
        if high_m:
            m_label = "high-m"
        elif elevated_m:
            m_label = "elevated-m"
        else:
            m_label = "typical-m"
        floor_label = "strong-floor" if strong_floor else "weak-floor"
        return_label = "good-return" if good_return else "weak-return"
        return f"{m_label}/{floor_label}/{return_label}"


@dataclass(frozen=True)
class ExponentialFit:
    """Log-linear fit for a positive rate."""

    intercept: float
    slope: float
    count: int

    @property
    def half_life_rows(self) -> float:
        """Return row half-life implied by a negative slope."""
        return log(0.5) / self.slope if self.slope < 0 else float("inf")

    def predict(self, length: int) -> float:
        """Return predicted rate at one length."""
        return exp(self.intercept + self.slope * length)


def optional_float(text: str | None) -> float | None:
    """Parse optional CSV float."""
    if text is None or text == "":
        return None
    return float(text)


def binary_kl_half(p: float) -> float:
    """Return D(Bernoulli(p) || Bernoulli(1/2))."""
    if not 0.0 < p < 1.0:
        return 0.0
    return p * log(2.0 * p) + (1.0 - p) * log(2.0 * (1.0 - p))


def log_comb(n: int, k: int) -> float:
    """Return log binomial coefficient."""
    if k < 0 or k > n:
        return float("-inf")
    return lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)


def cyclic_run_count_probability(length: int, odd_steps: int, local_minima: int) -> float:
    """Return random fixed-row probability of a cyclic one-run count.

    For a circular binary word with ``u`` ones and ``z`` zeros, the number of
    labeled words with ``k`` one-runs is
    ``n / k * C(u - 1, k - 1) * C(z - 1, k - 1)``.
    """
    zeros = length - odd_steps
    k = local_minima
    if length <= 0 or odd_steps <= 0 or zeros <= 0 or k <= 0:
        return 0.0
    if k > min(odd_steps, zeros):
        return 0.0
    log_count = log(length) - log(k) + log_comb(odd_steps - 1, k - 1) + log_comb(zeros - 1, k - 1)
    return exp(log_count - log_comb(length, odd_steps))


def cyclic_run_band_probability(
    length: int,
    odd_steps: int,
    min_m: int,
    max_m: int,
) -> float:
    """Return random fixed-row probability of a cyclic one-run-count band."""
    return sum(
        cyclic_run_count_probability(length, odd_steps, local_minima)
        for local_minima in range(min_m, max_m + 1)
    )


def read_grid_csv(path: Path) -> tuple[GridSummaryRow, ...]:
    """Read one trace-grid CSV."""
    rows = []
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            rows.append(
                GridSummaryRow(
                    source_file=path.name,
                    row=(int(row["length"]), int(row["odd_steps"])),
                    label=row["filter"],
                    min_m=int(row["min_m"]) if row.get("min_m") else None,
                    max_m=int(row["max_m"]) if row.get("max_m") else None,
                    seen=int(row["seen"]),
                    eligible=int(row["eligible"]),
                    matched=int(row["matched"]),
                    floor_q50=optional_float(row.get("floor_q50")),
                    floor_q90=optional_float(row.get("floor_q90")),
                    floor_top=optional_float(row.get("floor_top")),
                    top_m=optional_float(row.get("top_m")),
                    top_return_bits=optional_float(row.get("top_return_bits")),
                    avg_m=optional_float(row.get("avg_m")),
                    avg_floor=optional_float(row.get("avg_floor")),
                    avg_green_share=optional_float(row.get("avg_green_share")),
                    avg_black_share=optional_float(row.get("avg_black_share")),
                    avg_white_share=optional_float(row.get("avg_white_share")),
                )
            )
    return tuple(rows)


def m_band_upper(label: str) -> int:
    """Return a sortable upper m-band endpoint."""
    first_part = label.split(",", maxsplit=1)[0]
    if not first_part.startswith("m="):
        return -1
    _left, right = first_part.removeprefix("m=").split("-", 1)
    return int(right)


def best_unfiltered(rows: tuple[GridSummaryRow, ...]) -> GridSummaryRow:
    """Return the largest-sample unfiltered row summary."""
    unfiltered = [row for row in rows if row.is_unfiltered]
    if not unfiltered:
        raise ValueError("row group has no unfiltered summary")
    return max(unfiltered, key=lambda row: (row.seen, row.matched, row.floor_top or -1.0))


def best_positive_band(rows: tuple[GridSummaryRow, ...]) -> GridSummaryRow | None:
    """Return the highest m band with any hits."""
    bands = [row for row in rows if not row.is_unfiltered and row.matched > 0]
    if not bands:
        return None
    return max(bands, key=lambda row: (m_band_upper(row.label), row.matched))


def collect_structures(paths: tuple[Path, ...]) -> tuple[RowStructure, ...]:
    """Collect one best structural row summary per row from CSV paths."""
    grouped: dict[tuple[int, int], list[GridSummaryRow]] = {}
    for path in paths:
        for row in read_grid_csv(path):
            grouped.setdefault(row.row, []).append(row)

    structures = []
    for row_key in sorted(grouped):
        group = tuple(grouped[row_key])
        base = best_unfiltered(group)
        band = best_positive_band(group)
        structures.append(
            RowStructure(
                row=row_key,
                source_file=base.source_file,
                seen=base.seen,
                eligible=base.eligible,
                matched=base.matched,
                floor_top=base.floor_top,
                top_m=base.top_m,
                top_return_bits=base.top_return_bits,
                avg_m=base.avg_m,
                max_band_label=band.label if band is not None else None,
                max_band_min_m=band.min_m if band is not None else None,
                max_band_max_m=band.max_m if band is not None else None,
                max_band_hits=band.matched if band is not None else 0,
                max_band_floor=band.floor_top if band is not None else None,
            )
        )
    return tuple(structures)


def fit_rate(structures: tuple[RowStructure, ...]) -> ExponentialFit:
    """Fit log(match rate per seed) versus row length."""
    selected = [row for row in structures if row.match_rate_per_seed > 0]
    if len(selected) < 2:
        raise ValueError("at least two positive rows are required")
    xs = [float(row.length) for row in selected]
    ys = [log(row.match_rate_per_seed) for row in selected]
    x_mean = sum(xs) / len(xs)
    y_mean = sum(ys) / len(ys)
    denominator = sum((x - x_mean) ** 2 for x in xs)
    slope = sum((x - x_mean) * (y - y_mean) for x, y in zip(xs, ys, strict=True))
    slope /= denominator
    return ExponentialFit(
        intercept=y_mean - slope * x_mean,
        slope=slope,
        count=len(selected),
    )


def format_optional(value: float | None, *, digits: int = 3) -> str:
    """Return markdown text for optional floats."""
    return "-" if value is None else f"{value:.{digits}f}"


def format_range(value: tuple[float, float] | None, *, digits: int = 3) -> str:
    """Return markdown text for an optional float range."""
    if value is None:
        return "-"
    return f"{value[0]:.{digits}f}-{value[1]:.{digits}f}"


def print_summary(structures: tuple[RowStructure, ...]) -> None:
    """Print the structural supply table."""
    print("# Trajectory Structure Classification")
    print()
    print(
        "| row | class | matched/seed | matched/eligible | eligible% | row cost | "
        "binom approx | avg m | top-floor m | AB m | top-m/AB | max m band | "
        "band/AB | obs band share | rand band share | top floor | Q |"
    )
    print("|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|")
    for row in structures:
        print(
            f"| ({row.length},{row.odd_steps}) | {row.pressure_class} | "
            f"{row.match_rate_per_seed:.3g} | {row.match_rate_per_eligible:.3g} | "
            f"{100.0 * row.eligible_rate:.1f} | {row.row_cost:.4f} | "
            f"{row.binomial_local_probability:.3g} | "
            f"{format_optional(row.avg_m, digits=1)} | "
            f"{format_optional(row.top_m, digits=0)} | {row.ab_local_minima} | "
            f"{format_optional(row.max_m_to_ab_ratio)} | "
            f"{row.max_band_label or '-'} | "
            f"{format_range(row.max_band_to_ab_range)} | "
            f"{format_optional(row.max_band_observed_share)} | "
            f"{format_optional(row.max_band_random_share)} | "
            f"{format_optional(row.floor_top)} | "
            f"{format_optional(row.top_return_bits)} |"
        )


def print_fit(fit: ExponentialFit, *, predictions: tuple[int, ...]) -> None:
    """Print match-rate fit."""
    print()
    print("## Match-Rate Fit")
    print()
    print(
        f"`log(match/seed) = {fit.intercept:.3f} + {fit.slope:.5f} n`, "
        f"points `{fit.count}`, half-life `{fit.half_life_rows:.1f}` rows."
    )
    print()
    print("| n | predicted match/seed |")
    print("|---:|---:|")
    for length in predictions:
        print(f"| {length} | {fit.predict(length):.3g} |")


def print_class_counts(structures: tuple[RowStructure, ...]) -> None:
    """Print structural class counts."""
    print()
    print("## Class Counts")
    print()
    counts: dict[str, int] = {}
    for row in structures:
        counts[row.pressure_class] = counts.get(row.pressure_class, 0) + 1
    print("| class | rows |")
    print("|---|---:|")
    for label, count in sorted(counts.items()):
        print(f"| {label} | {count} |")


def default_paths(data_dir: Path) -> tuple[Path, ...]:
    """Return default mtail grid CSV paths."""
    return tuple(sorted(data_dir.glob("mtail_*_seed*.csv")))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=Path("working_data"))
    parser.add_argument("--csv", type=Path, action="append")
    parser.add_argument("--predict", type=int, action="append", default=[149, 233, 317, 401, 485])
    args = parser.parse_args()

    paths = tuple(args.csv) if args.csv else default_paths(args.data_dir)
    if not paths:
        raise SystemExit("no grid CSVs supplied")
    structures = collect_structures(paths)
    print_summary(structures)
    if sum(row.match_rate_per_seed > 0 for row in structures) >= 2:
        print_fit(fit_rate(structures), predictions=tuple(args.predict))
    print_class_counts(structures)


if __name__ == "__main__":
    main()
