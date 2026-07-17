#!/usr/bin/env python3
"""Generate Figure 6 for the integer-admissibility explainer."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path

from bokeh.io import export_png
from bokeh.layouts import gridplot
from bokeh.models import Band, ColumnDataSource, Legend, LegendItem, Range1d
from bokeh.plotting import figure
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

ROOT = Path(__file__).parent.parent
DATA = ROOT / "data"
OUTPUT = ROOT / "docs" / "explanations" / "integer_admissibility_explainer" / "fig3_supply_gap.png"

BACKGROUND = "#111418"
FOREGROUND = "#E6E6E6"
MUTED = "#A7ADB5"
GRID = "#343A40"
BLUE = "#56B4E9"
ORANGE = "#E69F00"
GREEN = "#009E73"
PURPLE = "#CC79A7"
RED = "#D55E00"
REFERENCE = "#F0E442"


@dataclass(frozen=True)
class FigureData:
    """Reviewed compact inputs for the two-panel figure."""

    supplied: dict[str, list[float | bool]]
    uniform: dict[str, list[float]]
    median_bands: dict[str, list[float]]


def _read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def load_figure_data() -> FigureData:
    """Load only reviewed tracked data used in Figure 6."""
    supplied_rows = _read_rows(DATA / "ia_supplied_floor_quantiles_20260613.csv")
    baseline_rows = _read_rows(DATA / "ia_random_word_floor_baseline_20260716.csv")
    large_rows = _read_rows(DATA / "ia_uniform_large_row_log_floor_20260716.csv")
    band_rows = _read_rows(DATA / "ia_uniform_median_constant_20260716.csv")

    supplied = {
        "n": [float(row["n"]) for row in supplied_rows],
        "median": [float(row["floor_q50"]) for row in supplied_rows],
        "q90": [float(row["floor_q90"]) for row in supplied_rows],
        "maximum": [float(row["floor_top"]) for row in supplied_rows],
        "positive": [row["evidence_class"] == "positive_return" for row in supplied_rows],
    }
    uniform = {
        "n": [float(row["n"]) for row in baseline_rows] + [float(row["row_n"]) for row in large_rows],
        "median_scaled": [float(row["n_floor_q50"]) for row in baseline_rows]
        + [float(row["scaled_p50"]) for row in large_rows],
        "q90_scaled": [float(row["n_floor_q90"]) for row in baseline_rows]
        + [float(row["scaled_p90"]) for row in large_rows],
    }
    median_bands = {
        "n": [float(row["row_n"]) for row in band_rows],
        "center": [float(row["scaled_median"]) for row in band_rows],
        "low": [float(row["median_band_low"]) for row in band_rows],
        "high": [float(row["median_band_high"]) for row in band_rows],
    }
    return FigureData(supplied=supplied, uniform=uniform, median_bands=median_bands)


def _style_plot(plot: figure) -> None:
    plot.background_fill_color = BACKGROUND
    plot.border_fill_color = BACKGROUND
    plot.outline_line_color = GRID
    plot.title.text_color = FOREGROUND
    plot.title.text_font_size = "15px"
    plot.xaxis.axis_label_text_color = FOREGROUND
    plot.yaxis.axis_label_text_color = FOREGROUND
    plot.xaxis.major_label_text_color = MUTED
    plot.yaxis.major_label_text_color = MUTED
    plot.xaxis.axis_line_color = GRID
    plot.yaxis.axis_line_color = GRID
    plot.xaxis.major_tick_line_color = GRID
    plot.yaxis.major_tick_line_color = GRID
    plot.grid.grid_line_color = GRID
    plot.grid.grid_line_alpha = 0.28


def _add_legend(plot: figure, items: list[LegendItem], *, columns: int) -> None:
    legend = Legend(
        items=items,
        orientation="horizontal",
        ncols=columns,
        location="center",
        label_text_color=FOREGROUND,
        label_text_font_size="10px",
        background_fill_color=BACKGROUND,
        border_line_color=GRID,
        margin=8,
        padding=7,
        spacing=8,
    )
    plot.add_layout(legend, "below")


def _build_linear_panel(data: FigureData) -> figure:
    plot = figure(
        width=760,
        height=610,
        title="Raw floor quantiles versus 1/n",
        x_axis_label="inverse row length  1/n   (a C/n law is linear)",
        y_axis_label="AB-normalized floor ratio  r = m(w) / m_A",
        toolbar_location=None,
        x_range=Range1d(0, max(1 / value for value in data.supplied["n"]) * 1.08),
        y_range=Range1d(0, 0.78),
    )
    supplied_x = [1 / value for value in data.supplied["n"]]
    uniform_x = [1 / value for value in data.uniform["n"]]
    uniform_median = [value / n for value, n in zip(data.uniform["median_scaled"], data.uniform["n"], strict=True)]
    uniform_q90 = [value / n for value, n in zip(data.uniform["q90_scaled"], data.uniform["n"], strict=True)]

    supplied_median = plot.scatter(supplied_x, data.supplied["median"], color=GREEN, marker="circle", size=8)
    supplied_q90 = plot.scatter(supplied_x, data.supplied["q90"], color=ORANGE, marker="square", size=8)
    supplied_maximum = plot.scatter(supplied_x, data.supplied["maximum"], color=RED, marker="triangle", size=9)
    uniform_median_renderer = plot.scatter(uniform_x, uniform_median, color=BLUE, marker="circle", size=8)
    uniform_q90_renderer = plot.scatter(uniform_x, uniform_q90, color=PURPLE, marker="square", size=8)

    weak_x = [x for x, positive in zip(supplied_x, data.supplied["positive"], strict=True) if not positive]
    weak_y = [
        value
        for value, positive in zip(data.supplied["median"], data.supplied["positive"], strict=True)
        if not positive
    ]
    weak = plot.scatter(
        weak_x,
        weak_y,
        marker="circle",
        size=14,
        fill_alpha=0,
        line_color=FOREGROUND,
        line_width=1.5,
    )

    max_x = max(uniform_x + supplied_x)
    reference_x = [0, max_x]
    reference = plot.line(reference_x, [0, 25 * max_x], color=REFERENCE, line_width=2.5)
    source = ColumnDataSource(
        {
            "x": reference_x,
            "lower": [0, 24.87 * max_x],
            "upper": [0, 25.21 * max_x],
        }
    )
    band = Band(
        base="x",
        lower="lower",
        upper="upper",
        source=source,
        fill_color=BLUE,
        fill_alpha=0.20,
        line_alpha=0,
        level="underlay",
    )
    plot.add_layout(band)

    _style_plot(plot)
    _add_legend(
        plot,
        [
            LegendItem(label="supplied median", renderers=[supplied_median]),
            LegendItem(label="supplied 90th percentile", renderers=[supplied_q90]),
            LegendItem(label="supplied sample maximum", renderers=[supplied_maximum]),
            LegendItem(label="uniform median", renderers=[uniform_median_renderer]),
            LegendItem(label="uniform 90th percentile", renderers=[uniform_q90_renderer]),
            LegendItem(label="weak/negative return quality", renderers=[weak]),
            LegendItem(label="r = 25/n; blue wedge C in [24.87, 25.21]", renderers=[reference]),
        ],
        columns=2,
    )
    return plot


def _build_scaled_panel(data: FigureData) -> figure:
    plot = figure(
        width=760,
        height=610,
        title="Row-scaled quantiles across six orders of magnitude",
        x_axis_type="log",
        x_axis_label="row length  n",
        y_axis_label="row-scaled floor ratio  n r",
        toolbar_location=None,
        y_range=Range1d(0, 82),
    )
    supplied_scaled_median = [n * value for n, value in zip(data.supplied["n"], data.supplied["median"], strict=True)]
    supplied_scaled_q90 = [n * value for n, value in zip(data.supplied["n"], data.supplied["q90"], strict=True)]
    supplied_median = plot.scatter(data.supplied["n"], supplied_scaled_median, color=GREEN, marker="circle", size=8)
    supplied_q90 = plot.scatter(data.supplied["n"], supplied_scaled_q90, color=ORANGE, marker="square", size=8)
    uniform_median = plot.line(
        data.uniform["n"], data.uniform["median_scaled"], color=BLUE, line_dash="dashed", line_width=2
    )
    plot.scatter(data.uniform["n"], data.uniform["median_scaled"], color=BLUE, marker="circle", size=8)
    uniform_q90 = plot.line(
        data.uniform["n"], data.uniform["q90_scaled"], color=PURPLE, line_dash="dotdash", line_width=2
    )
    plot.scatter(data.uniform["n"], data.uniform["q90_scaled"], color=PURPLE, marker="square", size=8)

    errors = plot.segment(
        data.median_bands["n"],
        data.median_bands["low"],
        data.median_bands["n"],
        data.median_bands["high"],
        color=FOREGROUND,
        line_width=2.2,
    )
    plot.scatter(
        data.median_bands["n"],
        data.median_bands["center"],
        color=BLUE,
        marker="diamond",
        size=11,
        line_color=FOREGROUND,
    )
    band_source = ColumnDataSource(
        {"x": [min(data.uniform["n"]), max(data.uniform["n"])], "low": [24.87] * 2, "high": [25.21] * 2}
    )
    plot.add_layout(
        Band(
            base="x",
            lower="low",
            upper="high",
            source=band_source,
            fill_color=BLUE,
            fill_alpha=0.18,
            line_alpha=0,
            level="underlay",
        )
    )
    reference = plot.line(
        [min(data.uniform["n"]), max(data.uniform["n"])],
        [25.04, 25.04],
        color=REFERENCE,
        line_dash="dotted",
        line_width=2,
    )

    _style_plot(plot)
    _add_legend(
        plot,
        [
            LegendItem(label="supplied median", renderers=[supplied_median]),
            LegendItem(label="supplied 90th percentile", renderers=[supplied_q90]),
            LegendItem(label="uniform median", renderers=[uniform_median]),
            LegendItem(label="uniform 90th percentile", renderers=[uniform_q90]),
            LegendItem(label="simultaneous 99% median intervals", renderers=[errors]),
            LegendItem(label="common median C band [24.87, 25.21]", renderers=[reference]),
        ],
        columns=2,
    )
    return plot


def build_figure(data: FigureData):
    """Build the complete two-panel Bokeh layout."""
    return gridplot([[_build_linear_panel(data), _build_scaled_panel(data)]], toolbar_location=None)


def _make_driver() -> webdriver.Chrome:
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    return webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options,
    )


def main() -> None:
    data = load_figure_data()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    driver = _make_driver()
    try:
        export_png(build_figure(data), filename=OUTPUT, webdriver=driver)
    finally:
        driver.quit()
    print(OUTPUT, flush=True)


if __name__ == "__main__":
    main()
