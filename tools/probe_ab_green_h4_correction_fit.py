"""Fit a simple H4 barrier/overlap correction model."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import random
from dataclasses import dataclass
from math import isfinite
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.survey_integer_near_cycles import parse_row

FEATURE_NAMES = (
    "predicted_loss_bits",
    "h2_loss_sum_bits",
    "h2_loss_abs_diff_bits",
    "predicted_floor_margin_bits",
    "floor_fragility",
    "lowering_overlap_near_predicted_well",
    "lowering_overlap_fraction",
    "h2_well_sep_fraction",
    "event_to_predicted_well_fraction",
    "cross_sep_fraction",
    "fragility_overlap",
)


@dataclass(frozen=True)
class H4FeatureRow:
    """One finite H4 feature row."""

    index: int
    status: str
    exact_loss_bits: float
    predicted_loss_bits: float
    error_bits: float
    correction_at_predicted_well_bits: float
    features: tuple[float, ...]


@dataclass(frozen=True)
class FitResult:
    """Fitted linear correction model."""

    coefficients: tuple[float, ...]
    means: tuple[float, ...]
    scales: tuple[float, ...]
    feature_names: tuple[str, ...]


@dataclass(frozen=True)
class Prediction:
    """One model prediction."""

    row: H4FeatureRow
    split: str
    fitted_correction_bits: float
    corrected_loss_bits: float
    corrected_error_bits: float
    oracle_corrected_loss_bits: float
    oracle_error_bits: float


def finite_float(value: str) -> float:
    """Parse a finite float or return nan/inf as encoded."""
    return float(value)


def capped_fragility(margin_bits: float) -> float:
    """Return a bounded reciprocal floor-margin feature."""
    return min(50.0, 1.0 / (margin_bits + 0.02))


def row_features(row: dict[str, str], *, length: int) -> tuple[float, ...]:
    """Return non-oracle structural features for one finite row."""
    predicted = finite_float(row["predicted_loss_bits"])
    h2_a = finite_float(row["h2_loss_a_bits"])
    h2_b = finite_float(row["h2_loss_b_bits"])
    margin = finite_float(row["predicted_floor_margin_bits"])
    fragility = capped_fragility(margin)
    near_overlap = float(int(row["lowering_overlap_near_predicted_well"]))
    overlap_fraction = int(row["lowering_overlap_count"]) / length
    well_sep = int(row["h2_well_sep"]) / length
    event_to_well = int(row["min_event_to_predicted_well"]) / length
    cross_sep = int(row["cross_sep"]) / length
    return (
        predicted,
        h2_a + h2_b,
        abs(h2_a - h2_b),
        margin,
        fragility,
        near_overlap,
        overlap_fraction,
        well_sep,
        event_to_well,
        cross_sep,
        fragility * near_overlap,
    )


def read_rows(path: Path, *, row: tuple[int, int]) -> tuple[H4FeatureRow, ...]:
    """Read finite rows usable for correction fitting."""
    rows = []
    with path.open(newline="") as handle:
        for index, item in enumerate(csv.DictReader(handle)):
            predicted = finite_float(item["predicted_loss_bits"])
            error = finite_float(item["error_bits"])
            correction = finite_float(item["correction_at_predicted_well_bits"])
            margin = finite_float(item["predicted_floor_margin_bits"])
            if not all(isfinite(value) for value in (predicted, error, correction, margin)):
                continue
            rows.append(
                H4FeatureRow(
                    index=index,
                    status=item["status"],
                    exact_loss_bits=finite_float(item["exact_loss_bits"]),
                    predicted_loss_bits=predicted,
                    error_bits=error,
                    correction_at_predicted_well_bits=correction,
                    features=row_features(item, length=row[0]),
                )
            )
    return tuple(rows)


def standardize(
    train_rows: tuple[H4FeatureRow, ...],
    rows: tuple[H4FeatureRow, ...],
) -> tuple[tuple[float, ...], tuple[float, ...], tuple[tuple[float, ...], ...]]:
    """Return train means/scales and standardized feature rows."""
    width = len(FEATURE_NAMES)
    means = tuple(
        sum(row.features[index] for row in train_rows) / len(train_rows)
        for index in range(width)
    )
    scales = []
    for index, mean in enumerate(means):
        variance = sum((row.features[index] - mean) ** 2 for row in train_rows) / len(
            train_rows
        )
        scale = variance**0.5
        scales.append(scale if scale > 1e-12 else 1.0)
    standardized = tuple(
        tuple((value - mean) / scale for value, mean, scale in zip(row.features, means, scales))
        for row in rows
    )
    return means, tuple(scales), standardized


def solve_linear_system(matrix: list[list[float]], values: list[float]) -> tuple[float, ...]:
    """Solve a dense linear system by Gaussian elimination."""
    size = len(values)
    augmented = [row[:] + [value] for row, value in zip(matrix, values, strict=True)]
    for column in range(size):
        pivot = max(range(column, size), key=lambda item: abs(augmented[item][column]))
        if abs(augmented[pivot][column]) < 1e-12:
            raise ValueError("singular linear system")
        augmented[column], augmented[pivot] = augmented[pivot], augmented[column]
        divisor = augmented[column][column]
        for item in range(column, size + 1):
            augmented[column][item] /= divisor
        for row_index in range(size):
            if row_index == column:
                continue
            factor = augmented[row_index][column]
            if factor == 0:
                continue
            for item in range(column, size + 1):
                augmented[row_index][item] -= factor * augmented[column][item]
    return tuple(row[-1] for row in augmented)


def fit_model(
    train_rows: tuple[H4FeatureRow, ...],
    *,
    ridge: float,
) -> FitResult:
    """Fit standardized ridge-linear correction model."""
    means, scales, standardized = standardize(train_rows, train_rows)
    design = [(1.0, *features) for features in standardized]
    width = len(design[0])
    matrix = [[0.0 for _ in range(width)] for _ in range(width)]
    values = [0.0 for _ in range(width)]
    for vector, row in zip(design, train_rows, strict=True):
        for left in range(width):
            values[left] += vector[left] * row.error_bits
            for right in range(width):
                matrix[left][right] += vector[left] * vector[right]
    for index in range(1, width):
        matrix[index][index] += ridge
    return FitResult(
        coefficients=solve_linear_system(matrix, values),
        means=means,
        scales=scales,
        feature_names=FEATURE_NAMES,
    )


def estimate_correction(model: FitResult, row: H4FeatureRow) -> float:
    """Return fitted correction in bits."""
    standardized = tuple(
        (value - mean) / scale
        for value, mean, scale in zip(row.features, model.means, model.scales)
    )
    vector = (1.0, *standardized)
    return sum(
        coefficient * value
        for coefficient, value in zip(model.coefficients, vector, strict=True)
    )


def split_rows(
    rows: tuple[H4FeatureRow, ...],
    *,
    train_fraction: float,
    seed: int,
) -> tuple[tuple[H4FeatureRow, ...], tuple[H4FeatureRow, ...]]:
    """Return deterministic train/test rows."""
    shuffled = list(rows)
    random.Random(seed).shuffle(shuffled)
    split = round(train_fraction * len(shuffled))
    return tuple(shuffled[:split]), tuple(shuffled[split:])


def predictions_for(
    rows: tuple[H4FeatureRow, ...],
    *,
    split: str,
    model: FitResult,
) -> tuple[Prediction, ...]:
    """Predict corrected losses for rows."""
    predictions = []
    for row in rows:
        fitted = estimate_correction(model, row)
        corrected_loss = max(0.0, row.predicted_loss_bits - fitted)
        oracle_loss = max(
            0.0,
            row.predicted_loss_bits - row.correction_at_predicted_well_bits,
        )
        predictions.append(
            Prediction(
                row=row,
                split=split,
                fitted_correction_bits=fitted,
                corrected_loss_bits=corrected_loss,
                corrected_error_bits=corrected_loss - row.exact_loss_bits,
                oracle_corrected_loss_bits=oracle_loss,
                oracle_error_bits=oracle_loss - row.exact_loss_bits,
            )
        )
    return tuple(predictions)


def quantile(values: list[float], fraction: float) -> float:
    """Return nearest-rank quantile."""
    if not values:
        return float("nan")
    ordered = sorted(values)
    index = min(len(ordered) - 1, round(fraction * (len(ordered) - 1)))
    return ordered[index]


def metrics(
    predictions: tuple[Prediction, ...],
    *,
    threshold: float,
) -> tuple[tuple[str, float | int], ...]:
    """Return baseline/model/oracle error metrics."""
    baseline = [abs(item.row.error_bits) for item in predictions]
    fitted = [abs(item.corrected_error_bits) for item in predictions]
    oracle = [abs(item.oracle_error_bits) for item in predictions]
    return (
        ("count", len(predictions)),
        ("baseline_q50", quantile(baseline, 0.5)),
        ("baseline_q90", quantile(baseline, 0.9)),
        ("baseline_max", max(baseline) if baseline else float("nan")),
        ("baseline_high_error", sum(value >= threshold for value in baseline)),
        ("fitted_q50", quantile(fitted, 0.5)),
        ("fitted_q90", quantile(fitted, 0.9)),
        ("fitted_max", max(fitted) if fitted else float("nan")),
        ("fitted_high_error", sum(value >= threshold for value in fitted)),
        ("oracle_q50", quantile(oracle, 0.5)),
        ("oracle_q90", quantile(oracle, 0.9)),
        ("oracle_max", max(oracle) if oracle else float("nan")),
        ("oracle_high_error", sum(value >= threshold for value in oracle)),
    )


def write_predictions(path: Path, predictions: tuple[Prediction, ...]) -> None:
    """Write prediction rows."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            (
                "index",
                "split",
                "status",
                "exact_loss_bits",
                "predicted_loss_bits",
                "baseline_error_bits",
                "fitted_correction_bits",
                "corrected_loss_bits",
                "corrected_error_bits",
                "oracle_correction_bits",
                "oracle_corrected_loss_bits",
                "oracle_error_bits",
                *FEATURE_NAMES,
            )
        )
        for item in predictions:
            row = item.row
            writer.writerow(
                (
                    row.index,
                    item.split,
                    row.status,
                    f"{row.exact_loss_bits:.17g}",
                    f"{row.predicted_loss_bits:.17g}",
                    f"{row.error_bits:.17g}",
                    f"{item.fitted_correction_bits:.17g}",
                    f"{item.corrected_loss_bits:.17g}",
                    f"{item.corrected_error_bits:.17g}",
                    f"{row.correction_at_predicted_well_bits:.17g}",
                    f"{item.oracle_corrected_loss_bits:.17g}",
                    f"{item.oracle_error_bits:.17g}",
                    *(f"{value:.17g}" for value in row.features),
                )
            )


def print_report(
    *,
    rows: tuple[H4FeatureRow, ...],
    train_predictions: tuple[Prediction, ...],
    test_predictions: tuple[Prediction, ...],
    test_label: str,
    model: FitResult,
    threshold: float,
    original_row_count: int,
    validation_row_count: int | None = None,
) -> None:
    """Print fit report."""
    print("# H4 Barrier/Overlap Correction Fit")
    print()
    print(f"input rows: {original_row_count}")
    print(f"finite fitted rows: {len(rows)}")
    print(f"barrier/nonfinite rows: {original_row_count - len(rows)}")
    if validation_row_count is not None:
        print(f"validation input rows: {validation_row_count}")
    print()
    for label, selected in (("train", train_predictions), (test_label, test_predictions)):
        print(f"## {label.title()} Metrics")
        print()
        print("| metric | value |")
        print("|---|---:|")
        for metric, value in metrics(selected, threshold=threshold):
            if isinstance(value, int):
                print(f"| {metric} | `{value}` |")
            else:
                print(f"| {metric} | `{value:.6f}` |")
        print()
    print("## Standardized Coefficients")
    print()
    print("| term | coefficient |")
    print("|---|---:|")
    print(f"| intercept | `{model.coefficients[0]:.6f}` |")
    for name, coefficient in zip(
        model.feature_names,
        model.coefficients[1:],
        strict=True,
    ):
        print(f"| {name} | `{coefficient:.6f}` |")


def count_csv_rows(path: Path) -> int:
    """Return data-row count for a CSV."""
    with path.open(newline="") as handle:
        return sum(1 for _row in csv.DictReader(handle))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, default=(317, 200))
    parser.add_argument("--feature-csv", type=Path, required=True)
    parser.add_argument("--validation-feature-csv", type=Path)
    parser.add_argument("--train-fraction", type=float, default=0.7)
    parser.add_argument("--seed", type=int, default=2026061502)
    parser.add_argument("--ridge", type=float, default=1.0)
    parser.add_argument("--high-error", type=float, default=1.0)
    parser.add_argument("--csv", type=Path)
    args = parser.parse_args()
    if not 0 < args.train_fraction < 1:
        raise SystemExit("--train-fraction must be between 0 and 1")
    if args.ridge < 0:
        raise SystemExit("--ridge must be nonnegative")
    if args.high_error <= 0:
        raise SystemExit("--high-error must be positive")

    original_row_count = count_csv_rows(args.feature_csv)
    rows = read_rows(args.feature_csv, row=args.row)
    if len(rows) < 10:
        raise SystemExit("not enough finite rows to fit")
    validation_row_count = None
    if args.validation_feature_csv is None:
        train_rows, test_rows = split_rows(
            rows,
            train_fraction=args.train_fraction,
            seed=args.seed,
        )
        test_label = "test"
    else:
        train_rows = rows
        validation_row_count = count_csv_rows(args.validation_feature_csv)
        test_rows = read_rows(args.validation_feature_csv, row=args.row)
        test_label = "validation"
    model = fit_model(train_rows, ridge=args.ridge)
    train_predictions = predictions_for(train_rows, split="train", model=model)
    test_predictions = predictions_for(test_rows, split=test_label, model=model)
    print_report(
        rows=rows,
        train_predictions=train_predictions,
        test_predictions=test_predictions,
        test_label=test_label,
        model=model,
        threshold=args.high_error,
        original_row_count=original_row_count,
        validation_row_count=validation_row_count,
    )
    if args.csv is not None:
        write_predictions(args.csv, (*train_predictions, *test_predictions))
        print(f"\nwrote CSV: {args.csv}")


if __name__ == "__main__":
    main()
