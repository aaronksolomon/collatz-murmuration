#!/usr/bin/env python3
"""Render the RLL 1/49 hard pair as aligned expanded parity bits."""

from __future__ import annotations

import csv
import json
from pathlib import Path

from bokeh.io import export_png
from bokeh.models import Legend, LegendItem, Range1d
from bokeh.plotting import figure
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

INPUT_CSV = Path("working_data/local_ladder/rll_ordinal_adversarial_20260714.csv")
OUTPUT_PATH = Path("working_data/local_ladder/rll_ordinal_hard_pair_pattern_20260714.png")
BLOCK_SIZE = 64

BACKGROUND = "#171A21"
FOREGROUND = "#F1F4F8"
MUTED = "#AAB4C3"
ZERO = "#313844"
X_ONE = "#4C9BE8"
Y_ONE = "#E6A13A"
DIFFERENCE = "#B678D4"
GRID = "#202630"


def load_hard_pair() -> tuple[list[int], list[int]]:
    """Load the maximum-checkpoint pair in row (256, 150)."""
    with INPUT_CSV.open(newline="") as handle:
        rows = [row for row in csv.DictReader(handle) if row["event"] == "hard_case" and row["u"] == "256"]
    row = max(rows, key=lambda item: int(item["exchanges_checked"]))
    return json.loads(row["x"]), json.loads(row["y"])


def expand_bits(gaps: list[int]) -> str:
    """Expand ``g_i`` as one bit followed by ``g_i`` zero bits."""
    return "".join("1" + "0" * gap for gap in gaps)


def build_figure():
    x_gaps, y_gaps = load_hard_pair()
    x_bits = expand_bits(x_gaps)
    y_bits = expand_bits(y_gaps)
    if len(x_bits) != 406 or len(y_bits) != 406:
        raise RuntimeError("unexpected expanded bit length")

    blocks = (len(x_bits) + BLOCK_SIZE - 1) // BLOCK_SIZE
    plot = figure(
        width=1800,
        height=980,
        x_range=Range1d(-8, BLOCK_SIZE + 1),
        y_range=Range1d(-1, blocks * 4 + 1.5),
        toolbar_location=None,
        title="1/49 hard pair — expanded parity-bit alignment",
    )
    plot.background_fill_color = BACKGROUND
    plot.border_fill_color = BACKGROUND
    plot.outline_line_color = None
    plot.title.text_color = FOREGROUND
    plot.title.text_font_size = "20pt"
    plot.title.text_font_style = "normal"
    plot.min_border_left = 80
    plot.min_border_right = 190
    plot.min_border_top = 65
    plot.min_border_bottom = 30
    plot.xaxis.visible = False
    plot.yaxis.visible = False
    plot.xgrid.visible = False
    plot.ygrid.visible = False

    for block in range(blocks):
        start = block * BLOCK_SIZE
        stop = min(start + BLOCK_SIZE, len(x_bits))
        base_y = (blocks - 1 - block) * 4
        positions = list(range(stop - start))
        x_slice = x_bits[start:stop]
        y_slice = y_bits[start:stop]

        for lane, bits, one_color in (
            (base_y + 2.4, x_slice, X_ONE),
            (base_y + 1.4, y_slice, Y_ONE),
        ):
            colors = [one_color if bit == "1" else ZERO for bit in bits]
            plot.rect(
                x=positions,
                y=[lane] * len(positions),
                width=0.92,
                height=0.82,
                fill_color=colors,
                line_color=GRID,
                line_width=0.5,
            )
            plot.text(
                x=positions,
                y=[lane] * len(positions),
                text=list(bits),
                text_align="center",
                text_baseline="middle",
                text_color=FOREGROUND,
                text_font_size="7pt",
            )

        different = [left != right for left, right in zip(x_slice, y_slice)]
        diff_positions = [position for position, value in enumerate(different) if value]
        plot.rect(
            x=positions,
            y=[base_y + 0.4] * len(positions),
            width=0.92,
            height=0.42,
            fill_color=[DIFFERENCE if value else ZERO for value in different],
            fill_alpha=[0.95 if value else 0.28 for value in different],
            line_color=None,
        )
        plot.text(
            x=diff_positions,
            y=[base_y + 0.4] * len(diff_positions),
            text=["×"] * len(diff_positions),
            text_align="center",
            text_baseline="middle",
            text_color=FOREGROUND,
            text_font_size="7pt",
        )

        plot.text(
            x=[-6.8, -6.8, -6.8],
            y=[base_y + 2.4, base_y + 1.4, base_y + 0.4],
            text=["x", "y", "diff"],
            text_align="left",
            text_baseline="middle",
            text_color=[X_ONE, Y_ONE, DIFFERENCE],
            text_font_size="9pt",
        )
        plot.text(
            x=[0],
            y=[base_y + 3.12],
            text=[f"positions {start}–{stop - 1}"],
            text_align="left",
            text_baseline="middle",
            text_color=MUTED,
            text_font_size="8pt",
        )

    x_marker = plot.scatter(x=[-100], y=[-100], marker="square", size=14, color=X_ONE)
    y_marker = plot.scatter(x=[-100], y=[-100], marker="square", size=14, color=Y_ONE)
    diff_marker = plot.scatter(x=[-100], y=[-100], marker="square", size=14, color=DIFFERENCE)
    zero_marker = plot.scatter(x=[-100], y=[-100], marker="square", size=14, color=ZERO)
    legend = Legend(
        items=[
            LegendItem(label="x bit = 1", renderers=[x_marker]),
            LegendItem(label="y bit = 1", renderers=[y_marker]),
            LegendItem(label="x ≠ y", renderers=[diff_marker]),
            LegendItem(label="bit = 0", renderers=[zero_marker]),
        ],
        location="top_left",
        label_text_color=FOREGROUND,
        background_fill_color=BACKGROUND,
        background_fill_alpha=1,
        border_line_color=ZERO,
        title="Encoding",
        title_text_color=MUTED,
    )
    plot.add_layout(legend, "right")
    return plot


def make_driver() -> webdriver.Chrome:
    """Create a fresh Chrome driver for this figure export."""
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    return webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options,
    )


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    driver = make_driver()
    try:
        export_png(build_figure(), filename=OUTPUT_PATH, webdriver=driver)
    finally:
        driver.quit()
    print(OUTPUT_PATH)


if __name__ == "__main__":
    main()
