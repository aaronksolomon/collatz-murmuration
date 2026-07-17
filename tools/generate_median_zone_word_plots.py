#!/usr/bin/env python3
"""Generate Bokeh PNGs for the median-zone word-structure study."""

from __future__ import annotations

import csv
import math
from collections import defaultdict
from pathlib import Path

import numpy as np
from bokeh.io import export_png
from bokeh.models import BasicTicker, ColorBar, ColumnDataSource, LinearColorMapper, Range1d
from bokeh.palettes import Bright, Cividis256
from bokeh.plotting import figure
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

ROOT = Path(__file__).parent.parent
FEATURES = ROOT / "working_data" / "word_floor_exclusion" / "median_zone_word_features_20260716.csv"
PROFILES = ROOT / "working_data" / "word_floor_exclusion" / "median_zone_word_profiles_20260716.csv"
LEVELS = ROOT / "working_data" / "word_floor_exclusion" / "median_zone_level_summary_20260716.csv"
OUTPUT_DIR = ROOT / "working_data" / "word_floor_exclusion" / "median_zone_visuals_20260716"

BACKGROUND = "#111418"
FOREGROUND = "#E6E6E6"
MUTED = "#A7ADB5"
GRID = "#343A40"


def make_driver() -> webdriver.Chrome:
    """Create a fresh Chrome driver for one figure export."""
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    return webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options,
    )


def style_plot(plot: figure) -> None:
    """Apply the repository's dark research-plot styling."""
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
    plot.grid.grid_line_alpha = 0.25


def export_figure(plot: figure, path: Path) -> None:
    """Export one figure with a fresh Chrome session."""
    path.parent.mkdir(parents=True, exist_ok=True)
    driver = make_driver()
    try:
        export_png(plot, filename=path, webdriver=driver)
    finally:
        driver.quit()
    print(path, flush=True)


def load_profiles() -> tuple[dict[int, np.ndarray], dict[int, np.ndarray]]:
    """Load selected bit and bridge matrices keyed by row length."""
    bit_rows: dict[tuple[int, int], list[tuple[int, int]]] = defaultdict(list)
    bridge_rows: dict[tuple[int, int], list[tuple[int, int]]] = defaultdict(list)
    with PROFILES.open(newline="") as handle:
        for row in csv.DictReader(handle):
            n = int(row["n"])
            rank = int(row["plot_rank"])
            bit_rows[(n, rank)].append((int(row["phase"]), int(row["bit"])))
            if row["bridge_phase"]:
                bridge_rows[(n, rank)].append((int(row["bridge_phase"]), int(row["bridge_height"])))

    bit_matrices = {}
    bridge_matrices = {}
    for n in sorted({key[0] for key in bit_rows}):
        ranks = sorted(rank for row_n, rank in bit_rows if row_n == n)
        bit_matrices[n] = np.asarray(
            [[value for _, value in sorted(bit_rows[(n, rank)])] for rank in ranks],
            dtype=float,
        )
        bridge_matrices[n] = np.asarray(
            [[value for _, value in sorted(bridge_rows[(n, rank)])] for rank in ranks],
            dtype=float,
        )
    return bit_matrices, bridge_matrices


def build_bit_figure(n: int, matrix: np.ndarray) -> figure:
    """Return a canonical-alignment bit raster for one finite row."""
    height = matrix.shape[0]
    width = 1500 if n >= 1000 else 1100
    plot = figure(
        width=width,
        height=520,
        x_range=Range1d(0, n),
        y_range=Range1d(height, 0),
        title=f"Median-zone bit sequences at n={n} — canonical root; rows ordered by floor",
        toolbar_location=None,
    )
    mapper = LinearColorMapper(palette=(Cividis256[18], Cividis256[225]), low=0, high=1)
    plot.image(image=[matrix], x=0, y=0, dw=n, dh=height, color_mapper=mapper)
    color_bar = ColorBar(
        color_mapper=mapper,
        ticker=BasicTicker(desired_num_ticks=2),
        title="bit",
        title_text_color=FOREGROUND,
        major_label_text_color=MUTED,
        major_tick_line_color=GRID,
        bar_line_color=GRID,
    )
    plot.add_layout(color_bar, "right")
    plot.xaxis.axis_label = "cyclic bit position"
    plot.yaxis.axis_label = "selected median-zone word (low → high floor)"
    style_plot(plot)
    plot.grid.visible = False
    return plot


def build_bridge_figure(n: int, matrix: np.ndarray) -> figure:
    """Return a bridge-height raster aligned by odd-step phase."""
    height, odd_steps = matrix.shape
    width = 1500 if n >= 1000 else 1100
    plot = figure(
        width=width,
        height=520,
        x_range=Range1d(0, odd_steps),
        y_range=Range1d(height, 0),
        title=f"Median-zone bridge heights at n={n} — same words and ordering",
        toolbar_location=None,
    )
    mapper = LinearColorMapper(palette=Cividis256, low=0, high=float(np.max(matrix)))
    plot.image(image=[matrix], x=0, y=0, dw=odd_steps, dh=height, color_mapper=mapper)
    color_bar = ColorBar(
        color_mapper=mapper,
        title="Lₚ",
        title_text_color=FOREGROUND,
        major_label_text_color=MUTED,
        major_tick_line_color=GRID,
        bar_line_color=GRID,
    )
    plot.add_layout(color_bar, "right")
    plot.xaxis.axis_label = "odd-step phase p"
    plot.yaxis.axis_label = "selected median-zone word (low → high floor)"
    style_plot(plot)
    plot.grid.visible = False
    return plot


def load_features() -> dict[int, dict[str, list[float]]]:
    """Load the complete median-zone feature table for plotting."""
    fields = ("bridge_q_mean", "green_root_mixture", "n_floor_ratio", "bridge_max_height")
    grouped: dict[int, dict[str, list[float]]] = {}
    with FEATURES.open(newline="") as handle:
        for row in csv.DictReader(handle):
            n = int(row["n"])
            values = grouped.setdefault(n, {field: [] for field in fields})
            for field in fields:
                values[field].append(float(row[field]))
    return grouped


def build_green_comparison(grouped: dict[int, dict[str, list[float]]]) -> figure:
    """Compare uniform dyadic averaging with the exact root Green mixture."""
    plot = figure(
        width=1050,
        height=700,
        title="Median-zone Green weighting versus uniform dyadic averaging",
        x_axis_label="Q₂(L) / u",
        y_axis_label="exact root mixture  Σₚ π₀(p) 2⁻ᴸᵖ",
        toolbar_location=None,
    )
    colors = Bright[7][: len(grouped)]
    low = math.inf
    high = -math.inf
    for color, n in zip(colors, sorted(grouped), strict=True):
        values = grouped[n]
        x = values["bridge_q_mean"]
        y = values["green_root_mixture"]
        low = min(low, min(x), min(y))
        high = max(high, max(x), max(y))
        source = ColumnDataSource({"x": x, "y": y})
        plot.scatter("x", "y", source=source, size=4, alpha=0.32, color=color, legend_label=f"n={n}")
    plot.line([low, high], [low, high], color=FOREGROUND, line_width=1.5, line_alpha=0.8, legend_label="identity")
    legend = plot.legend[0]
    plot.add_layout(legend, "right")
    plot.legend.location = "top_left"
    plot.legend.background_fill_color = BACKGROUND
    plot.legend.label_text_color = FOREGROUND
    plot.legend.border_line_color = GRID
    style_plot(plot)
    return plot


def load_level_summary() -> dict[int, dict[str, list[float]]]:
    """Load the rowwise low-height contact summaries."""
    fields = ("height", "weighted_mean_contribution")
    grouped: dict[int, dict[str, list[float]]] = {}
    with LEVELS.open(newline="") as handle:
        for row in csv.DictReader(handle):
            n = int(row["n"])
            values = grouped.setdefault(n, {field: [] for field in fields})
            for field in fields:
                values[field].append(float(row[field]))
    return grouped


def build_low_height_contributions(grouped: dict[int, dict[str, list[float]]]) -> figure:
    """Show the layer-cake contributions whose sum is the bridge dyadic mass."""
    plot = figure(
        width=1050,
        height=650,
        title="Median-zone bridge mass is concentrated at fixed low heights",
        x_axis_label="height threshold h",
        y_axis_label="2⁻ʰ E[Nₕ], where Nₕ = #{p : Lₚ < h}",
        y_axis_type="log",
        toolbar_location=None,
    )
    colors = Bright[7][: len(grouped)]
    dashes = ("solid", "dashed", "dotdash")
    for index, (color, n) in enumerate(zip(colors, sorted(grouped), strict=True)):
        values = grouped[n]
        x = values["height"]
        y = values["weighted_mean_contribution"]
        partial_mass = sum(y)
        source = ColumnDataSource({"x": x, "y": y})
        label = f"n={n}; Σ={partial_mass:.2f}"
        plot.line(
            "x",
            "y",
            source=source,
            color=color,
            line_width=2.5,
            line_dash=dashes[index % len(dashes)],
            legend_label=label,
        )
        plot.scatter("x", "y", source=source, color=color, size=6, marker=("circle", "square", "triangle")[index])
    legend = plot.legend[0]
    plot.add_layout(legend, "right")
    plot.legend.location = "top_left"
    plot.legend.background_fill_color = BACKGROUND
    plot.legend.label_text_color = FOREGROUND
    plot.legend.border_line_color = GRID
    style_plot(plot)
    return plot


def main() -> None:
    bit_matrices, bridge_matrices = load_profiles()
    for n, matrix in bit_matrices.items():
        export_figure(build_bit_figure(n, matrix), OUTPUT_DIR / f"median_zone_bits_n{n}.png")
        export_figure(build_bridge_figure(n, bridge_matrices[n]), OUTPUT_DIR / f"median_zone_bridge_n{n}.png")
    export_figure(build_green_comparison(load_features()), OUTPUT_DIR / "median_zone_green_weighting.png")
    export_figure(
        build_low_height_contributions(load_level_summary()),
        OUTPUT_DIR / "median_zone_low_height_contributions.png",
    )


if __name__ == "__main__":
    main()
