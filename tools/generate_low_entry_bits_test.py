#!/usr/bin/env python3
"""Generate a compact cell-based prototype for Figure 9.

Run:
    uv run python tools/generate_low_entry_bits_test.py

The prototype is intentionally separate from the published explainer figure.
It tests whether aligned bit cells, hatching, labels, and the cap boundary remain
clear after Bokeh exports the diagram to a fixed PNG.
"""

from __future__ import annotations

from pathlib import Path

from bokeh.io import export_png
from bokeh.models import Label
from bokeh.plotting import figure
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

ROOT = Path(__file__).parent.parent
OUTPUT_PATH = ROOT / "working_data" / "fig9_low_entry_bit_cells_test.png"

N = 12
CAP = 4
Q_AT_CAP = 13

FREE_FILL = "#E8E8E8"
FREE_LINE = "#737373"
FORCED_FILL = "#4C78A8"
FORCED_LINE = "#2F5D8A"
INK = "#242424"
MUTED = "#666666"
WHITE = "#FFFFFF"


def shortcut_step(value: int) -> int:
    """Apply one parity-determined shortcut Collatz step."""
    if value % 2 == 0:
        return value // 2
    return (3 * value + 1) // 2


def itinerary_bits(start: int, length: int) -> tuple[int, ...]:
    """Return the shortcut parity itinerary of ``start``."""
    bits: list[int] = []
    value = start
    for _ in range(length):
        bits.append(value % 2)
        value = shortcut_step(value)
    return tuple(bits)


def add_label(plot: figure, x: float, y: float, text: str, **kwargs: object) -> None:
    """Add a centered label with consistent defaults."""
    defaults = {
        "text_align": "center",
        "text_baseline": "middle",
        "text_font_size": "15px",
        "text_color": INK,
    }
    defaults.update(kwargs)
    plot.add_layout(Label(x=x, y=y, text=text, **defaults))


def add_cell(
    plot: figure,
    *,
    position: int,
    y: float,
    text: str,
    forced: bool,
) -> None:
    """Draw one bit cell with status encoded redundantly by fill and hatch."""
    x = position + 0.5
    plot.rect(
        x=x,
        y=y,
        width=0.88,
        height=0.82,
        fill_color=FORCED_FILL if forced else FREE_FILL,
        fill_alpha=0.88 if forced else 1.0,
        hatch_pattern=None if forced else "/",
        hatch_color=FREE_LINE,
        hatch_alpha=0.22,
        line_color=FORCED_LINE if forced else FREE_LINE,
        line_width=2.0,
    )
    add_label(
        plot,
        x,
        y,
        text,
        text_font_size="22px",
        text_font_style="bold",
        text_color=WHITE if forced else INK,
    )


def build_figure() -> figure:
    """Return the 12-cell, cap-4 Figure 9 prototype."""
    suffix = itinerary_bits(Q_AT_CAP, N - CAP)
    plot = figure(
        width=1200,
        height=560,
        x_range=(-2.0, 12.7),
        y_range=(-0.45, 4.55),
        title="Low entry as aligned bit cells (prototype: n = 12, B = 4)",
        toolbar_location=None,
        background_fill_color=WHITE,
        border_fill_color=WHITE,
        outline_line_color=None,
        min_border_left=25,
        min_border_right=25,
        min_border_top=65,
        min_border_bottom=25,
    )
    plot.axis.visible = False
    plot.grid.visible = False
    plot.title.text_font_size = "22px"
    plot.title.text_font_style = "bold"
    plot.title.align = "center"

    word_y = 2.90
    address_y = 1.55

    add_label(plot, -0.75, 3.72, "position j", text_font_size="15px", text_color=MUTED)
    for position in range(N):
        add_label(plot, position + 0.5, 3.72, str(position), text_font_size="15px", text_color=MUTED)

    add_label(plot, -0.75, word_y, "word  w", text_font_size="19px", text_font_style="bold")
    add_label(plot, -0.75, address_y, "address  ℓ", text_font_size="19px", text_font_style="bold")

    for position in range(N):
        forced = position >= CAP
        word_text = str(suffix[position - CAP]) if forced else "■"
        address_text = "0" if forced else "■"
        add_cell(plot, position=position, y=word_y, text=word_text, forced=forced)
        add_cell(plot, position=position, y=address_y, text=address_text, forced=forced)
        if forced:
            plot.line(
                [position + 0.5, position + 0.5],
                [address_y + 0.43, word_y - 0.43],
                line_color=FORCED_LINE,
                line_alpha=0.28,
                line_width=1.5,
            )

    plot.line(
        [CAP, CAP],
        [0.92, 3.48],
        line_color=INK,
        line_width=2.5,
        line_dash="dashed",
    )
    add_label(plot, CAP, 3.98, "cap B = 4", text_font_size="16px", text_font_style="bold")

    plot.line([0.08, CAP - 0.08], [4.18, 4.18], line_color=FREE_LINE, line_width=2)
    plot.line([0.08, 0.08], [4.05, 4.18], line_color=FREE_LINE, line_width=2)
    plot.line([CAP - 0.08, CAP - 0.08], [4.05, 4.18], line_color=FREE_LINE, line_width=2)
    add_label(plot, CAP / 2, 4.37, "unconstrained prefix", text_font_size="14px", text_color=MUTED)

    plot.line([CAP + 0.08, N - 0.08], [4.18, 4.18], line_color=FORCED_LINE, line_width=2)
    plot.line([CAP + 0.08, CAP + 0.08], [4.05, 4.18], line_color=FORCED_LINE, line_width=2)
    plot.line([N - 0.08, N - 0.08], [4.05, 4.18], line_color=FORCED_LINE, line_width=2)
    add_label(
        plot,
        (CAP + N) / 2,
        4.37,
        "forced region  j ≥ B",
        text_font_size="14px",
        text_color=FORCED_LINE,
        text_font_style="bold",
    )

    add_label(
        plot,
        8.0,
        0.73,
        "ℓ[j] = 0  ⇒  w[j] is the parity of q[j]  ⇒  q[j+1] is one shortcut Collatz step",
        text_font_size="16px",
        text_font_style="bold",
    )
    add_label(
        plot,
        8.0,
        0.32,
        "Shown suffix: the 8-step integer itinerary starting at q[B] = 13",
        text_font_size="14px",
        text_color=MUTED,
        text_font_style="italic",
    )
    add_label(
        plot,
        1.95,
        0.53,
        "■ = unspecified bit (not fixed by low entry)",
        text_font_size="14px",
        text_color=MUTED,
    )
    return plot


def make_driver() -> webdriver.Chrome:
    """Return a fresh headless Chrome driver for this export."""
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    return webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options,
    )


def main() -> None:
    """Export the prototype and print its path."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    driver = make_driver()
    try:
        export_png(build_figure(), filename=OUTPUT_PATH, webdriver=driver)
    finally:
        driver.quit()
    print(OUTPUT_PATH)


if __name__ == "__main__":
    main()
