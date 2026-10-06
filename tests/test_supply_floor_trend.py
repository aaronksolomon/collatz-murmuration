import csv
from math import isclose

from tools.supply_floor_trend import (
    FloorPoint,
    best_by_row,
    collect_points,
    fit_exponential,
)


def test_best_by_row_keeps_highest_floor() -> None:
    low = FloorPoint("grid", "a.csv", (5, 3), 1, 0.2, None, None, None)
    high = FloorPoint("tailored", "b.csv", (5, 3), 1, 0.3, None, None, None)

    assert best_by_row((low, high)) == (high,)


def test_fit_exponential_recovers_simple_slope() -> None:
    points = (
        FloorPoint("grid", "a.csv", (0, 0), 1, 1.0, None, None, None),
        FloorPoint("grid", "a.csv", (10, 1), 1, 0.5, None, None, None),
    )

    fit = fit_exponential(points)

    assert isclose(fit.predict(0), 1.0)
    assert isclose(fit.predict(10), 0.5)


def test_collect_points_reads_grid_and_tailored_csvs(tmp_path) -> None:
    grid = tmp_path / "adversarial_trace_grid_demo.csv"
    with grid.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            (
                "length",
                "odd_steps",
                "filter",
                "min_m",
                "max_m",
                "min_return_bits",
                "seen",
                "eligible",
                "matched",
                "floor_q0",
                "floor_q50",
                "floor_q90",
                "floor_top",
                "top_m",
                "top_return_bits",
            )
        )
        writer.writerow((5, 3, "unfiltered", "", "", "", 10, 8, 2, 0.1, 0.2, 0.25, 0.3, 2, 4.0))
    tailored = tmp_path / "tailored_trace_reverse_demo.csv"
    with tailored.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            ("length", "odd_steps", "start", "terminal", "floor", "return_bits", "local_minima")
        )
        writer.writerow((5, 3, 19, 17, 0.4, 3.2, 2))

    points = collect_points(tmp_path)

    assert len(points) == 2
    assert max(point.floor_top for point in points) == 0.4
