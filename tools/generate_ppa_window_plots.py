#!/usr/bin/env python3
"""Build and export Bokeh plots for the PPA modular-window notebook.

Run, for example:

    uv run python tools/generate_ppa_window_plots.py --n 12 --u 7 --z 5

The notebook imports the same loaders and plot builders, so its interactive
figures and the standalone PNG exports use one implementation.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import pandas as pd
from bokeh.io import export_png
from bokeh.layouts import column, gridplot
from bokeh.models import ColumnDataSource, HoverTool, Range1d
from bokeh.palettes import Colorblind8
from bokeh.plotting import figure
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from collatz.plateau_windows import analyze_plateau_windows

ROOT = Path(__file__).parent.parent
DEFAULT_DATA = ROOT / "working_data" / "plateau-polynomial-atlas" / "PPA-p1-01_profiles.csv"
DEFAULT_OUTPUT = ROOT / "working_data" / "plateau-polynomial-atlas" / "plots"

BACKGROUND = "#111418"
FOREGROUND = "#E6E6E6"
MUTED = "#A7ADB5"
GRID = "#343A40"
SERIES_COLORS = (Colorblind8[0], Colorblind8[1], Colorblind8[3], Colorblind8[4])
MARKERS = ("circle", "triangle", "square", "diamond")


def available_rows(data_path: Path) -> pd.DataFrame:
    """Return the distinct row coordinates present in a PPA profile CSV."""
    frame = pd.read_csv(data_path, usecols=("n", "u", "z", "ordinal"))
    return (
        frame.groupby(["n", "u", "z"], as_index=False)
        .agg(profiles=("ordinal", "count"))
        .sort_values(["n", "u", "z"])
        .reset_index(drop=True)
    )


def load_row_frame(data_path: Path, *, n: int, u: int, z: int) -> pd.DataFrame:
    """Load one exact PPA row and append modular-window diagnostics."""
    if n != u + z:
        raise ValueError("require n = u + z")
    frame = pd.read_csv(data_path)
    frame = frame.loc[(frame["n"] == n) & (frame["u"] == u) & (frame["z"] == z)].copy()
    if frame.empty:
        raise ValueError(f"row {(n, u, z)} is absent from {data_path}")

    diagnostics = []
    for row in frame.itertuples(index=False):
        bridge = tuple(json.loads(row.bridge))
        item = analyze_plateau_windows(bridge, u=u, z=z)
        if item.plateau_count != int(row.k_plateau):
            raise ArithmeticError(f"window identity failed for ordinal {row.ordinal}")
        diagnostics.append(item)

    frame["word_int"] = frame["word"].map(lambda value: int(str(value), 2))
    frame["inverse_step"] = [item.step for item in diagnostics]
    frame["local_defect_support"] = [item.local_support_count for item in diagnostics]
    frame["active_windows"] = [item.active_window_count for item in diagnostics]
    frame["cancelled_windows"] = [item.cancellation_count for item in diagnostics]
    frame["window_l1"] = [item.window_l1 for item in diagnostics]
    frame["defect_vector"] = [str(item.defect) for item in diagnostics]
    frame["window_starts"] = [str(item.window_starts) for item in diagnostics]
    frame["window_sums"] = [str(item.window_sums) for item in diagnostics]
    frame["word"] = frame["word"].astype(str).str.zfill(n)
    return frame.sort_values("word_int").reset_index(drop=True)


def style_plot(plot: Any) -> None:
    """Apply the established dark research-plot styling."""
    plot.background_fill_color = BACKGROUND
    plot.border_fill_color = BACKGROUND
    plot.outline_line_color = GRID
    plot.title.text_color = FOREGROUND
    plot.title.text_font_size = "14px"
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
    plot.toolbar.logo = None


def _source(frame: pd.DataFrame) -> ColumnDataSource:
    fields = (
        "word",
        "word_int",
        "k_plateau",
        "local_defect_support",
        "active_windows",
        "cancelled_windows",
        "window_l1",
        "word_one_runs",
        "height",
        "bridge",
        "defect_vector",
        "window_starts",
        "window_sums",
    )
    return ColumnDataSource(frame.loc[:, fields])


def _hover() -> HoverTool:
    return HoverTool(
        tooltips=[
            ("word", "@word"),
            ("binary integer", "@word_int{0}"),
            ("K(L)", "@k_plateau{0}"),
            ("supp(∇L)", "@local_defect_support{0}"),
            ("active windows", "@active_windows{0}"),
            ("cancelled windows", "@cancelled_windows{0}"),
            ("Σ|Wₛ|", "@window_l1{0}"),
            ("one-runs", "@word_one_runs{0}"),
            ("height", "@height{0}"),
            ("∇L", "@defect_vector"),
            ("window starts", "@window_starts"),
            ("Wₛ", "@window_sums"),
        ]
    )


def build_word_order_plot(frame: pd.DataFrame, *, n: int, u: int, z: int):
    """Return four linked Bokeh panels in canonical binary-integer order."""
    source = _source(frame)
    x_range = Range1d(float(frame["word_int"].min()), float(frame["word_int"].max()))
    step = pow(z, -1, u)
    panels = []
    specifications = (
        ("k_plateau", "K(L)", "Knight plateau count", SERIES_COLORS[0], MARKERS[0]),
        (
            "local_defect_support",
            "# supp(∇L)",
            "Nonzero temporal bridge defects",
            SERIES_COLORS[1],
            MARKERS[1],
        ),
        ("active_windows", "active", f"Active length-{step} windows", SERIES_COLORS[2], MARKERS[2]),
        (
            "cancelled_windows",
            "cancelled",
            f"Active length-{step} windows with zero signed sum",
            SERIES_COLORS[3],
            MARKERS[3],
        ),
    )
    for index, (field, y_label, title, color, marker) in enumerate(specifications):
        maximum = max(1, int(frame[field].max()))
        plot = figure(
            width=1120,
            height=190,
            x_range=x_range,
            y_range=Range1d(-0.35, maximum + 0.65),
            title=f"{title} — row (n,u,z)=({n},{u},{z}), s={step}",
            tools="pan,wheel_zoom,box_zoom,reset,save,tap",
            active_scroll="wheel_zoom",
        )
        plot.line("word_int", field, source=source, color=color, line_width=1.6, alpha=0.75)
        renderer = plot.scatter(
            "word_int",
            field,
            source=source,
            color=color,
            marker=marker,
            size=7,
            alpha=0.9,
            selection_color=FOREGROUND,
            nonselection_alpha=0.35,
        )
        hover = _hover()
        hover.renderers = [renderer]
        plot.add_tools(hover)
        plot.yaxis.axis_label = y_label
        if index == len(specifications) - 1:
            plot.xaxis.axis_label = "canonical rooted word interpreted as a binary integer"
        else:
            plot.xaxis.visible = False
        style_plot(plot)
        panels.append(plot)
    return column(*panels)


def build_relation_plot(frame: pd.DataFrame, *, n: int, u: int, z: int):
    """Return linked scatter panels comparing K with intermediary quantities."""
    source = _source(frame)
    step = pow(z, -1, u)
    fields = (
        ("local_defect_support", "# supp(∇L)", SERIES_COLORS[1], MARKERS[1]),
        ("active_windows", f"active length-{step} windows", SERIES_COLORS[2], MARKERS[2]),
        ("cancelled_windows", f"cancelled length-{step} windows", SERIES_COLORS[3], MARKERS[3]),
        ("window_l1", "Σ|Wₛ|", SERIES_COLORS[0], MARKERS[0]),
    )
    plots = []
    for field, x_label, color, marker in fields:
        plot = figure(
            width=545,
            height=380,
            title=f"K(L) versus {x_label} — ({n},{u},{z})",
            tools="pan,wheel_zoom,box_zoom,reset,save,tap",
            active_scroll="wheel_zoom",
        )
        renderer = plot.scatter(
            field,
            "k_plateau",
            source=source,
            color=color,
            marker=marker,
            size=9,
            alpha=0.72,
            selection_color=FOREGROUND,
            nonselection_alpha=0.25,
        )
        hover = _hover()
        hover.renderers = [renderer]
        plot.add_tools(hover)
        plot.xaxis.axis_label = x_label
        plot.yaxis.axis_label = "K(L)"
        style_plot(plot)
        plots.append(plot)
    return gridplot([plots[:2], plots[2:]], merge_tools=False)


def make_driver() -> webdriver.Chrome:
    """Create a fresh headless Chrome driver for one export."""
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    return webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)


def export_figure(layout, path: Path) -> None:
    """Export one Bokeh layout with an isolated browser session."""
    path.parent.mkdir(parents=True, exist_ok=True)
    driver = make_driver()
    try:
        export_png(layout, filename=path, webdriver=driver)
    finally:
        driver.quit()
    print(path, flush=True)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_DATA)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--n", type=int, default=12)
    parser.add_argument("--u", type=int, default=7)
    parser.add_argument("--z", type=int, default=5)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    frame = load_row_frame(args.input, n=args.n, u=args.u, z=args.z)
    stem = f"PPA-n{args.n}-u{args.u}"
    export_figure(
        build_word_order_plot(frame, n=args.n, u=args.u, z=args.z),
        args.output_dir / f"{stem}-word-order.png",
    )
    export_figure(
        build_relation_plot(frame, n=args.n, u=args.u, z=args.z),
        args.output_dir / f"{stem}-relations.png",
    )


if __name__ == "__main__":
    main()
