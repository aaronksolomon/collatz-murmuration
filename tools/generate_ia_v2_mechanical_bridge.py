#!/usr/bin/env python3
"""Generate the IA V2 mechanical-reference and legal-bridge figure.

Run:
    uv run python tools/generate_ia_v2_mechanical_bridge.py
"""

from __future__ import annotations

from dataclasses import dataclass
from math import floor
from pathlib import Path

from bokeh.io import export_png
from bokeh.layouts import column
from bokeh.models import FixedTicker, Label, Legend, LegendItem, Range1d, Title
from bokeh.plotting import figure
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

ROOT = Path(__file__).parent.parent
OUTPUT_PATH = ROOT / "docs" / "explanations" / "ia-v2-explainer" / "figures" / "fig_mechanical_legal_bridges.png"

BACKGROUND = "#070707"
FOREGROUND = "#FFFFFF"
GRID = "#2A2A2A"
MUTED = "#A7B0C0"
REFERENCE = "#7EC8E3"
EXAMPLE = "#C678DD"
CLUMPED = "#E5C07B"

N = 8
U = 5
BRIDGES = (
    ("Mechanical reference", (0, 0, 0, 0, 0, 0), REFERENCE, "dashed", "circle", -0.035, 0.06),
    ("Example 3.6", (0, 0, 1, 0, 1, 0), EXAMPLE, "dotdash", "triangle", 0.0, 0.0),
    ("Clumped legal bridge", (0, 0, 1, 1, 2, 0), CLUMPED, "dotted", "square", 0.035, -0.06),
)


@dataclass(frozen=True)
class BridgeData:
    """Derived word data for one legal bridge."""

    bridge: tuple[int, ...]
    cumulative_zeros: tuple[int, ...]
    gaps: tuple[int, ...]
    odd_positions: tuple[int, ...]
    word: tuple[int, ...]


def mechanical_profile(n: int, u: int) -> tuple[int, ...]:
    """Return the cumulative mechanical zero count before each odd step."""
    if not 0 < u < n:
        raise ValueError("expected 0 < u < n")
    z = n - u
    return tuple(floor(t * z / u) for t in range(u + 1))


def bridge_data(n: int, u: int, bridge: tuple[int, ...]) -> BridgeData:
    """Validate a legal bridge and return its gap path and rooted word."""
    if len(bridge) != u + 1:
        raise ValueError(f"bridge must contain {u + 1} entries")
    if bridge[0] != 0 or bridge[-1] != 0:
        raise ValueError("bridge endpoints must be zero")
    if any(height < 0 for height in bridge):
        raise ValueError("bridge heights must be nonnegative")

    mechanical = mechanical_profile(n, u)
    increments = tuple(mechanical[t + 1] - mechanical[t] for t in range(u))
    if any(bridge[t + 1] > bridge[t] + increments[t] for t in range(u)):
        raise ValueError("bridge violates the legal-rise inequality")

    cumulative = tuple(mechanical[t] - bridge[t] for t in range(u + 1))
    gaps = tuple(cumulative[t + 1] - cumulative[t] for t in range(u))
    if any(gap < 0 for gap in gaps):
        raise ValueError("legal bridge produced a negative zero gap")

    odd_positions = tuple(t + cumulative[t] for t in range(u))
    word = [0] * n
    for position in odd_positions:
        if not 0 <= position < n or word[position]:
            raise ValueError("bridge did not produce distinct in-range odd positions")
        word[position] = 1
    return BridgeData(bridge, cumulative, gaps, odd_positions, tuple(word))


def style_plot(plot: figure) -> None:
    """Apply the explainer's dark, high-contrast plotting style."""
    plot.background_fill_color = BACKGROUND
    plot.border_fill_color = BACKGROUND
    plot.outline_line_color = GRID
    plot.title.text_color = FOREGROUND
    plot.title.text_font_size = "16px"
    plot.title.text_font_style = "bold"
    plot.xaxis.axis_label_text_color = FOREGROUND
    plot.yaxis.axis_label_text_color = FOREGROUND
    plot.xaxis.major_label_text_color = MUTED
    plot.yaxis.major_label_text_color = MUTED
    plot.xaxis.axis_line_color = GRID
    plot.yaxis.axis_line_color = GRID
    plot.xaxis.major_tick_line_color = GRID
    plot.yaxis.major_tick_line_color = GRID
    plot.grid.grid_line_color = GRID
    plot.grid.grid_line_alpha = 0.45


def build_path_plot() -> figure:
    """Build the shared cumulative-zero path comparison."""
    plot = figure(
        width=1180,
        height=470,
        x_range=Range1d(-0.15, U + 0.15),
        y_range=Range1d(-0.2, N - U + 0.35),
        title="Legal bridges are paths below the mechanical reference — row (8,5)",
        toolbar_location=None,
        min_border_left=80,
    )
    plot.add_layout(
        Title(
            text="Paths are nudged slightly in both directions; white rings mark the exact shared endpoints.",
            text_color=MUTED,
            text_font_size="12px",
        ),
        "above",
    )
    plot.xaxis.axis_label = "odd-step index t"
    plot.yaxis.axis_label = "zeros seen before odd step t"
    plot.xaxis.ticker = FixedTicker(ticks=list(range(U + 1)))
    plot.yaxis.ticker = FixedTicker(ticks=list(range(N - U + 1)))
    style_plot(plot)

    legend_items: list[LegendItem] = []
    for name, bridge, color, dash, marker, x_offset, y_offset in BRIDGES:
        data = bridge_data(N, U, bridge)
        displayed_x = tuple(t + x_offset for t in range(U + 1))
        displayed_y = tuple(value + y_offset for value in data.cumulative_zeros)
        line = plot.step(
            displayed_x,
            displayed_y,
            mode="after",
            line_color=color,
            line_width=2.4,
            line_dash=dash,
        )
        plot.scatter(
            displayed_x,
            displayed_y,
            marker=marker,
            size=9,
            fill_color=BACKGROUND,
            line_color=color,
            line_width=2,
        )
        legend_items.append(LegendItem(label=f"{name}: L={bridge}", renderers=[line]))

    annotations = (
        (2.12, 0.47, EXAMPLE, "exact gap  L₂=1"),
        (4.12, 0.52, CLUMPED, "exact gap  L₄=2"),
    )
    for label_x, label_y, color, text in annotations:
        plot.add_layout(
            Label(
                x=label_x,
                y=label_y,
                text=text,
                background_fill_color=BACKGROUND,
                background_fill_alpha=0.9,
                border_line_color=color,
                border_line_alpha=0.8,
                text_color=color,
                text_font_size="11px",
                text_font_style="bold",
                text_baseline="middle",
            )
        )

    plot.scatter(
        [0, U],
        [0, N - U],
        marker="circle",
        size=16,
        fill_alpha=0,
        line_color=FOREGROUND,
        line_width=1.5,
    )

    legend = Legend(
        items=legend_items,
        location="top_left",
        label_text_color=FOREGROUND,
        background_fill_color=BACKGROUND,
    )
    legend.border_line_color = GRID
    legend.spacing = 8
    legend.padding = 10
    plot.add_layout(legend, "right")
    return plot


def build_word_plot() -> figure:
    """Build aligned binary-word strips for the same three paths."""
    plot = figure(
        width=1180,
        height=300,
        x_range=Range1d(-0.5, N - 0.5),
        y_range=Range1d(-0.65, 2.65),
        title="The same three objects as rooted binary words",
        toolbar_location=None,
        min_border_left=270,
        min_border_right=245,
    )
    plot.xaxis.axis_label = "branch position j"
    plot.xaxis.ticker = FixedTicker(ticks=list(range(N)))
    plot.yaxis.ticker = FixedTicker(ticks=[0, 1, 2])
    plot.yaxis.major_label_overrides = {
        2: "mechanical  L=(0,0,0,0,0,0)",
        1: "Example 3.6  L=(0,0,1,0,1,0)",
        0: "clumped  L=(0,0,1,1,2,0)",
    }
    style_plot(plot)
    plot.ygrid.visible = False

    for y, (_, bridge, color, _, _, _, _) in zip((2, 1, 0), BRIDGES, strict=True):
        data = bridge_data(N, U, bridge)
        for position, bit in enumerate(data.word):
            plot.rect(
                x=[position],
                y=[y],
                width=0.82,
                height=0.62,
                fill_color=color if bit else BACKGROUND,
                fill_alpha=0.78 if bit else 1.0,
                line_color=color,
                line_width=1.7,
            )
            plot.text(
                x=[position],
                y=[y],
                text=[str(bit)],
                text_align="center",
                text_baseline="middle",
                text_color=FOREGROUND if bit else MUTED,
                text_font_size="12px",
                text_font_style="bold" if bit else "normal",
            )
    return plot


def build_figure():
    """Return the complete two-panel explainer figure."""
    return column(build_path_plot(), build_word_plot(), spacing=12, background=BACKGROUND)


def make_driver() -> webdriver.Chrome:
    """Create a fresh headless Chrome driver for this figure export."""
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    return webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)


def export_figure(path: Path = OUTPUT_PATH) -> None:
    """Export the figure with a fresh Chrome session and print its path."""
    path.parent.mkdir(parents=True, exist_ok=True)
    driver = make_driver()
    try:
        export_png(build_figure(), filename=path, webdriver=driver)
    finally:
        driver.quit()
    print(path, flush=True)


def main() -> None:
    export_figure()


if __name__ == "__main__":
    main()
