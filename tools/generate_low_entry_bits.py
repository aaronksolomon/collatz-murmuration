#!/usr/bin/env python3
"""Generate the static low-entry bit-field diagram for the IA explainer.

Run:
    uv run python tools/generate_low_entry_bits.py

The PNG is written to both explainer image directories.  Each export uses a
fresh Chrome driver, matching the repository rendering rule for Bokeh figures.
"""

from __future__ import annotations

from pathlib import Path

from bokeh.io import export_png
from bokeh.models import Arrow, Label, VeeHead
from bokeh.plotting import figure
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

ROOT = Path(__file__).parent.parent
OUTPUT_DIRS = (
    ROOT / "docs" / "explanations" / "integer_admissibility_explainer",
    ROOT / "docs" / "integer_admissibility_explainer",
)
OUTPUT_NAME = "fig9_low_entry_bits.png"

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


def add_label(plot: figure, x: float, y: float, text: str, **kwargs: object) -> None:
    """Add a centered label with consistent defaults."""
    defaults = {
        "text_align": "center",
        "text_baseline": "middle",
        "text_font_size": "14px",
        "text_color": INK,
    }
    defaults.update(kwargs)
    plot.add_layout(Label(x=x, y=y, text=text, **defaults))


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


def add_cell(
    plot: figure,
    *,
    position: int,
    y: float,
    text: str,
    forced: bool,
) -> None:
    """Draw one bit cell with status encoded by fill and hatching."""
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


def add_box(plot: figure, *, y: float, color: str, lines: tuple[str, str]) -> None:
    """Draw one directly labeled implication box."""
    plot.rect(
        x=6,
        y=y,
        width=9.4,
        height=0.72,
        fill_color=WHITE,
        line_color=color,
        line_width=2.5,
    )
    add_label(plot, 6, y + 0.13, lines[0], text_font_size="16px", text_font_style="bold")
    add_label(plot, 6, y - 0.16, lines[1], text_font_size="15px")


def build_figure() -> figure:
    """Return aligned bit cells and the low-entry implication chain."""
    suffix = itinerary_bits(Q_AT_CAP, N - CAP)
    plot = figure(
        width=1200,
        height=1000,
        x_range=(-2.0, 12.7),
        y_range=(-0.1, 9.45),
        title="Low entry: aligned address bits and the forced integer itinerary",
        toolbar_location=None,
        background_fill_color=WHITE,
        border_fill_color=WHITE,
        outline_line_color=None,
        min_border_left=30,
        min_border_right=30,
        min_border_top=60,
        min_border_bottom=25,
    )
    plot.axis.visible = False
    plot.grid.visible = False
    plot.title.text_font_size = "22px"
    plot.title.text_font_style = "bold"
    plot.title.align = "center"

    word_y = 7.25
    address_y = 5.92

    add_label(plot, -0.75, 8.08, "position j", text_font_size="15px", text_color=MUTED)
    for position in range(N):
        add_label(plot, position + 0.5, 8.08, str(position), text_font_size="15px", text_color=MUTED)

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

    plot.line([CAP, CAP], [5.30, 7.84], line_color=INK, line_width=2.5, line_dash="dashed")
    add_label(plot, CAP, 8.42, "cap B = 4", text_font_size="16px", text_font_style="bold")

    plot.line([0.08, CAP - 0.08], [8.67, 8.67], line_color=FREE_LINE, line_width=2)
    plot.line([0.08, 0.08], [8.54, 8.67], line_color=FREE_LINE, line_width=2)
    plot.line([CAP - 0.08, CAP - 0.08], [8.54, 8.67], line_color=FREE_LINE, line_width=2)
    add_label(plot, CAP / 2, 8.88, "unconstrained prefix", text_font_size="14px", text_color=MUTED)

    plot.line([CAP + 0.08, N - 0.08], [8.67, 8.67], line_color=FORCED_LINE, line_width=2)
    plot.line([CAP + 0.08, CAP + 0.08], [8.54, 8.67], line_color=FORCED_LINE, line_width=2)
    plot.line([N - 0.08, N - 0.08], [8.54, 8.67], line_color=FORCED_LINE, line_width=2)
    add_label(
        plot,
        (CAP + N) / 2,
        8.88,
        "forced region  j ≥ B",
        text_font_size="14px",
        text_color=FORCED_LINE,
        text_font_style="bold",
    )

    add_label(
        plot,
        8,
        5.18,
        "Illustrative suffix: the 8-step integer itinerary beginning at q[B] = 13",
        text_font_size="14px",
        text_color=MUTED,
        text_font_style="italic",
    )
    add_label(plot, 1.95, 5.18, "■ = unspecified bit", text_font_size="14px", text_color=MUTED)

    add_label(plot, 6, 4.72, "What low entry forces", text_font_size="18px", text_font_style="bold")
    centers = (4.08, 3.12, 2.16, 1.20)
    colors = (FORCED_LINE, FORCED_LINE, "#E6AB02", FORCED_LINE)
    labels = (
        ("Low entry", "R < 2ᴮ"),
        ("Zero address tail", "ℓ[j] = 0 for j ≥ B"),
        ("Parity match", "w[j] ≡ q[j]  (mod 2)"),
        ("Forced integer suffix", "apply T₀ to even q[j] and T₁ to odd q[j]"),
    )
    for y, color, lines in zip(centers, colors, labels, strict=True):
        add_box(plot, y=y, color=color, lines=lines)

    for upper, lower in zip(centers, centers[1:]):
        plot.add_layout(
            Arrow(
                end=VeeHead(size=13, fill_color=INK, line_color=INK),
                x_start=6,
                y_start=upper - 0.38,
                x_end=6,
                y_end=lower + 0.38,
                line_color=INK,
                line_width=1.8,
            )
        )

    add_label(
        plot,
        6,
        0.46,
        "Gray hatch = unspecified; blue fill = forced. Numerals give the bit values.",
        text_font_size="14px",
        text_color=MUTED,
    )
    return plot


def make_driver() -> webdriver.Chrome:
    """Return a fresh headless Chrome driver for one export."""
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    return webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options,
    )


def export_to(path: Path) -> None:
    """Export the diagram with a fresh driver and print the saved path."""
    path.parent.mkdir(parents=True, exist_ok=True)
    driver = make_driver()
    try:
        export_png(build_figure(), filename=path, webdriver=driver)
    finally:
        driver.quit()
    print(path)


def main() -> None:
    for directory in OUTPUT_DIRS:
        export_to(directory / OUTPUT_NAME)


if __name__ == "__main__":
    main()
