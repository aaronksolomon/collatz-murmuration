#!/usr/bin/env python3
"""Generate the Smith-normal-form primer figure for the IA V2 explainer.

Run:
    uv run python tools/generate_ia_v2_snf_primer.py

The diagram keeps three logically distinct pieces visible:

1. the quotient geometry of a two-dimensional toy lattice;
2. an exact unimodular Smith reduction of that toy matrix; and
3. the separate ML-R4 conclusion for the physical ``(5, 3)`` operator.

The PNG is exported with a fresh Chrome driver, as required for research
figures in this repository.
"""

from __future__ import annotations

from pathlib import Path
from typing import TypeAlias

from bokeh.io import export_png
from bokeh.models import Arrow, Label, MathText, TeX, VeeHead
from bokeh.plotting import figure
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

ROOT = Path(__file__).parent.parent
OUTPUT_PATH = ROOT / "docs" / "explanations" / "ia-v2-explainer" / "figures" / "fig_snf_steps.png"

Matrix: TypeAlias = tuple[tuple[int, ...], ...]
LabelText: TypeAlias = str | MathText

CANVAS = "#0B1016"
PANEL = "#121C26"
PANEL_ALT = "#101923"
INK = "#F4F7FA"
MUTED = "#AEBBC8"
GRID = "#33414E"
CYAN = "#4CC9F0"
GOLD = "#F9C74F"
ORANGE = "#F8961E"
GREEN = "#90BE6D"
VIOLET = "#C7A9FF"
CORAL = "#F07178"

COSET_COLORS = (CYAN, GOLD, ORANGE, GREEN, VIOLET)
COSET_MARKERS = ("circle", "square", "triangle", "diamond", "inverted_triangle")

TOY_MATRIX: Matrix = ((-3, 2), (2, -3))
SMITH_STEPS: tuple[Matrix, ...] = (
    TOY_MATRIX,
    ((-1, -1), (2, -3)),
    ((1, 1), (2, -3)),
    ((1, 1), (0, -5)),
    ((1, 0), (0, -5)),
    ((1, 0), (0, 5)),
)
PHYSICAL_MATRIX: Matrix = (
    (-3, 2, 0, 0, 0),
    (0, -3, 2, 0, 0),
    (0, 0, -1, 2, 0),
    (0, 0, 0, -3, 2),
    (2, 0, 0, 0, -1),
)
PHYSICAL_SMITH: Matrix = (
    (1, 0, 0, 0, 0),
    (0, 1, 0, 0, 0),
    (0, 0, 1, 0, 0),
    (0, 0, 0, 1, 0),
    (0, 0, 0, 0, 5),
)


def add_label(
    plot: object,
    x: float,
    y: float,
    text: LabelText,
    *,
    size: int = 20,
    color: str = INK,
    align: str = "center",
    style: str = "normal",
    baseline: str = "middle",
    background: str | None = None,
) -> None:
    """Add a consistently styled canvas label."""
    kwargs: dict[str, object] = {
        "x": x,
        "y": y,
        "text": text,
        "text_align": align,
        "text_baseline": baseline,
        "text_font": "Helvetica",
        "text_font_size": f"{size}px",
        "text_font_style": style,
        "text_color": color,
    }
    if background is not None:
        kwargs.update(
            {
                "background_fill_color": background,
                "background_fill_alpha": 0.92,
                "border_line_color": GRID,
                "border_line_alpha": 0.9,
            }
        )
    plot.add_layout(Label(**kwargs))


def add_panel(plot: object, *, x: float, y: float, width: float, height: float, fill: str = PANEL) -> None:
    """Draw a dark bordered panel."""
    plot.rect(
        x=x,
        y=y,
        width=width,
        height=height,
        fill_color=fill,
        fill_alpha=1.0,
        line_color=GRID,
        line_width=2.0,
    )


def add_arrow(
    plot: object,
    *,
    x_start: float,
    y_start: float,
    x_end: float,
    y_end: float,
    color: str = MUTED,
    width: float = 2.2,
    head_size: int = 14,
) -> None:
    """Draw a directed relation on the common canvas."""
    plot.add_layout(
        Arrow(
            end=VeeHead(size=head_size, fill_color=color, line_color=color),
            x_start=x_start,
            y_start=y_start,
            x_end=x_end,
            y_end=y_end,
            line_color=color,
            line_width=width,
        )
    )


def draw_matrix(
    plot: object,
    matrix: Matrix,
    *,
    center_x: float,
    center_y: float,
    cell_width: float,
    cell_height: float,
    font_size: int,
    color: str = INK,
    highlight_last: bool = False,
) -> None:
    """Draw an integer matrix with explicit brackets."""
    row_count = len(matrix)
    column_count = len(matrix[0])
    matrix_width = column_count * cell_width
    matrix_height = row_count * cell_height
    left = center_x - matrix_width / 2 - 0.8
    right = center_x + matrix_width / 2 + 0.8
    bottom = center_y - matrix_height / 2 - 0.45
    top = center_y + matrix_height / 2 + 0.45
    hook = 1.1

    plot.line([left, left], [bottom, top], line_color=color, line_width=2.4)
    plot.line([left, left + hook], [top, top], line_color=color, line_width=2.4)
    plot.line([left, left + hook], [bottom, bottom], line_color=color, line_width=2.4)
    plot.line([right, right], [bottom, top], line_color=color, line_width=2.4)
    plot.line([right - hook, right], [top, top], line_color=color, line_width=2.4)
    plot.line([right - hook, right], [bottom, bottom], line_color=color, line_width=2.4)

    for row_index, row in enumerate(matrix):
        y = center_y + ((row_count - 1) / 2 - row_index) * cell_height
        for column_index, value in enumerate(row):
            x = center_x + (column_index - (column_count - 1) / 2) * cell_width
            is_last_entry = row_index == row_count - 1 and column_index == column_count - 1
            entry_color = GOLD if highlight_last and is_last_entry else color
            add_label(
                plot,
                x,
                y,
                str(value).replace("-", "−"),
                size=font_size,
                color=entry_color,
                style="bold" if entry_color == GOLD else "normal",
            )


def lattice_to_canvas(x: int, y: int) -> tuple[float, float]:
    """Map lattice coordinates into the square plotting region."""
    return 43.0 + 5.8 * x, 70.8 + 5.8 * y


def draw_lattice_panel(plot: object) -> None:
    """Draw the toy image lattice, a fundamental cell, and all five cosets."""
    add_panel(plot, x=47, y=75.5, width=86, height=65)
    add_label(plot, 7, 104.2, "TOY QUOTIENT GEOMETRY", size=18, color=CYAN, align="left", style="bold")
    add_label(
        plot,
        7,
        100.7,
        "Aℤ² ⊂ ℤ²,   A = [[−3, 2], [2, −3]]",
        size=24,
        align="left",
        style="bold",
    )

    for coordinate in range(-4, 5):
        x0, _ = lattice_to_canvas(coordinate, -4)
        _, y0 = lattice_to_canvas(-4, coordinate)
        plot.line([x0, x0], [47.6, 94.0], line_color=GRID, line_width=1.0, line_alpha=0.72)
        plot.line([19.8, 66.2], [y0, y0], line_color=GRID, line_width=1.0, line_alpha=0.72)
        add_label(plot, x0, 45.4, str(coordinate).replace("-", "−"), size=14, color=MUTED)
        add_label(plot, 17.6, y0, str(coordinate).replace("-", "−"), size=14, color=MUTED)

    plot.line([19.8, 66.2], [70.8, 70.8], line_color=MUTED, line_width=1.8)
    plot.line([43.0, 43.0], [47.6, 94.0], line_color=MUTED, line_width=1.8)
    add_label(plot, 68.0, 70.8, "x", size=17, color=MUTED)
    add_label(plot, 43.0, 96.0, "y", size=17, color=MUTED)

    vertices = ((0, 0), (-3, 2), (-1, -1), (2, -3))
    polygon_x, polygon_y = zip(*(lattice_to_canvas(x, y) for x, y in vertices), strict=True)
    plot.patch(
        polygon_x,
        polygon_y,
        fill_color=GOLD,
        fill_alpha=0.12,
        hatch_pattern="/",
        hatch_color=GOLD,
        hatch_alpha=0.18,
        line_alpha=0,
    )
    for first, second, dash in (
        (vertices[0], vertices[1], "solid"),
        (vertices[0], vertices[3], "solid"),
        (vertices[1], vertices[2], "dashed"),
        (vertices[3], vertices[2], "dashed"),
    ):
        first_x, first_y = lattice_to_canvas(*first)
        second_x, second_y = lattice_to_canvas(*second)
        plot.line(
            [first_x, second_x],
            [first_y, second_y],
            line_color=GOLD,
            line_width=3.0,
            line_dash=dash,
        )

    for residue in range(5):
        coordinates = [(x, y) for x in range(-4, 5) for y in range(-4, 5) if (x - y) % 5 == residue]
        xs, ys = zip(*(lattice_to_canvas(x, y) for x, y in coordinates), strict=True)
        plot.scatter(
            xs,
            ys,
            marker=COSET_MARKERS[residue],
            size=12 if residue else 14,
            fill_color=COSET_COLORS[residue],
            fill_alpha=0.9,
            line_color=INK,
            line_alpha=0.9,
            line_width=1.1,
        )

    origin_x, origin_y = lattice_to_canvas(0, 0)
    for vector, label, label_offset in (
        ((-3, 2), "v₁ = (−3, 2)", (-1.0, 2.7)),
        ((2, -3), "v₂ = (2, −3)", (1.0, -2.9)),
    ):
        vector_x, vector_y = lattice_to_canvas(*vector)
        add_arrow(
            plot,
            x_start=origin_x,
            y_start=origin_y,
            x_end=vector_x,
            y_end=vector_y,
            color=GOLD,
            width=2.8,
            head_size=16,
        )
        add_label(
            plot,
            vector_x + label_offset[0],
            vector_y + label_offset[1],
            label,
            size=16,
            color=GOLD,
            background=PANEL,
        )

    representatives = ((0, 0), (0, -1), (-2, 1), (1, -2), (-1, 0))
    representative_offsets = {
        0: (2.4, 2.1),
        1: (2.4, -1.7),
        2: (-2.8, 2.2),
        3: (2.6, -1.8),
        4: (-2.7, -1.9),
    }
    for x, y in representatives:
        residue = (x - y) % 5
        point_x, point_y = lattice_to_canvas(x, y)
        plot.scatter(
            [point_x],
            [point_y],
            marker=COSET_MARKERS[residue],
            size=23,
            fill_color=COSET_COLORS[residue],
            line_color=INK,
            line_width=2.5,
        )
        offset_x, offset_y = representative_offsets[residue]
        add_label(
            plot,
            point_x + offset_x,
            point_y + offset_y,
            f"r={residue}",
            size=17,
            color=COSET_COLORS[residue],
            style="bold",
            background=PANEL,
        )

    add_label(plot, 21.0, 97.0, "half-open fundamental cell", size=16, color=GOLD, align="left", style="bold")
    add_label(plot, 21.0, 44.2, "area = |det A| = 5  ⇒  index 5", size=19, color=GOLD, align="left")

    add_label(plot, 70.7, 94.8, "Coset coordinate", size=20, align="left", style="bold")
    add_label(plot, 70.7, 91.4, "r = x − y  (mod 5)", size=18, color=MUTED, align="left")
    for residue in range(5):
        y = 86.7 - 5.2 * residue
        plot.scatter(
            [73.0],
            [y],
            marker=COSET_MARKERS[residue],
            size=17,
            fill_color=COSET_COLORS[residue],
            line_color=INK,
            line_width=1.3,
        )
        label = f"r={residue}"
        if residue == 0:
            label += "   (= Aℤ²)"
        add_label(plot, 76.0, y, label, size=18, color=COSET_COLORS[residue], align="left")
    add_label(plot, 70.7, 59.3, "shape + label encode each class", size=16, color=MUTED, align="left")
    add_label(plot, 70.7, 54.2, "five residues = five cosets", size=18, color=INK, align="left", style="bold")
    add_label(plot, 70.7, 49.8, "ℤ²/Aℤ² ≅ ℤ/5ℤ", size=21, color=CYAN, align="left", style="bold")


def draw_physical_panel(plot: object) -> None:
    """Draw the separate physical operator and ML-R4 bridge."""
    add_panel(plot, x=135, y=75.5, width=82, height=65, fill=PANEL_ALT)
    add_label(
        plot,
        97,
        104.2,
        "PHYSICAL BRIDGE — SEPARATE 5×5 STATEMENT",
        size=18,
        color=CORAL,
        align="left",
        style="bold",
    )
    add_label(
        plot,
        97,
        100.7,
        TeX(text=r"(n,u)=(5,3),\qquad w=(1,1,0,1,0)"),
        size=23,
        align="left",
        style="bold",
    )
    add_label(plot, 98.2, 91.2, TeX(text=r"A_w="), size=21, align="left", style="bold")
    draw_matrix(
        plot,
        PHYSICAL_MATRIX,
        center_x=113.0,
        center_y=80.5,
        cell_width=3.5,
        cell_height=4.0,
        font_size=20,
    )

    add_arrow(plot, x_start=125.0, y_start=80.5, x_end=141.2, y_end=80.5, color=CORAL, width=3.0, head_size=17)
    add_label(plot, 133.1, 86.3, "ML–R4", size=21, color=CORAL, style="bold")
    add_label(plot, 133.1, 76.0, "cyclic Smith theorem", size=17, color=MUTED)

    add_label(
        plot,
        157.0,
        94.0,
        TeX(text=r"\operatorname{SNF}(A_w)"),
        size=21,
        align="center",
        style="bold",
    )
    draw_matrix(
        plot,
        PHYSICAL_SMITH,
        center_x=157.0,
        center_y=80.5,
        cell_width=3.5,
        cell_height=4.0,
        font_size=20,
        highlight_last=True,
    )

    plot.rect(
        x=111.5,
        y=58.2,
        width=29.0,
        height=8.0,
        fill_color=CANVAS,
        fill_alpha=0.72,
        line_color=GOLD,
        line_width=2.0,
    )
    add_label(plot, 111.5, 60.2, TeX(text=r"\det A_w=+5"), size=19, color=GOLD, style="bold")
    add_label(
        plot,
        111.5,
        56.4,
        TeX(text=r"[\mathbb{Z}^5:A_w\mathbb{Z}^5]=5"),
        size=18,
        color=INK,
    )

    plot.rect(
        x=158.5,
        y=58.2,
        width=30.0,
        height=8.0,
        fill_color=CANVAS,
        fill_alpha=0.72,
        line_color=CORAL,
        line_width=2.0,
    )
    add_label(plot, 158.5, 60.2, "ML–R4 fixes the Smith type", size=17, color=CORAL, style="bold")
    add_label(
        plot,
        158.5,
        56.4,
        TeX(text=r"\operatorname{coker}(A_w)\cong\mathbb{Z}/5\mathbb{Z}"),
        size=19,
        color=INK,
    )

    add_label(
        plot,
        135.0,
        51.0,
        "Determinant alone does not fix Smith type in general",
        size=19,
        color=INK,
        style="bold",
    )
    add_label(
        plot,
        135.0,
        48.0,
        "diag(1,4) → ℤ/4ℤ     •     diag(2,2) → (ℤ/2ℤ)²     (both determinant 4)",
        size=18,
        color=MUTED,
    )
    add_label(
        plot,
        135.0,
        45.0,
        "Here ML–R4 supplies the invariant factors; the toy lattice is not the physical operator.",
        size=18,
        color=CORAL,
        style="bold",
    )


def draw_reduction_panel(plot: object) -> None:
    """Draw every exact unimodular step in the toy Smith reduction."""
    add_panel(plot, x=90, y=21.5, width=172, height=35, fill=PANEL_ALT)
    add_label(
        plot,
        7,
        36.7,
        "EXACT SMITH REDUCTION OF THE TOY MATRIX",
        size=18,
        color=GOLD,
        align="left",
        style="bold",
    )
    add_label(plot, 173, 36.7, "all arrows are unimodular", size=16, color=MUTED, align="right")

    top_centers = ((26.0, 29.0), (82.5, 29.0), (139.0, 29.0))
    bottom_centers = ((139.0, 12.6), (82.5, 12.6), (26.0, 12.6))
    centers = top_centers + bottom_centers
    for index, (matrix, (center_x, center_y)) in enumerate(zip(SMITH_STEPS, centers, strict=True)):
        if index == len(SMITH_STEPS) - 1:
            plot.rect(
                x=center_x,
                y=center_y,
                width=15.0,
                height=10.5,
                fill_color=GOLD,
                fill_alpha=0.08,
                line_color=GOLD,
                line_width=2.0,
            )
        draw_matrix(
            plot,
            matrix,
            center_x=center_x,
            center_y=center_y,
            cell_width=4.2,
            cell_height=4.0,
            font_size=22,
            highlight_last=index == len(SMITH_STEPS) - 1,
        )
        add_label(
            plot,
            center_x,
            center_y - 6.2,
            "Smith form" if index == len(SMITH_STEPS) - 1 else f"M{index}",
            size=14,
            color=GOLD if index == len(SMITH_STEPS) - 1 else MUTED,
            style="bold" if index == len(SMITH_STEPS) - 1 else "normal",
        )

    add_arrow(plot, x_start=34.0, y_start=29.0, x_end=74.0, y_end=29.0, color=GOLD)
    add_label(plot, 54.0, 32.3, "R₁ ← R₁ + R₂", size=19, color=GOLD, style="bold")
    add_arrow(plot, x_start=90.5, y_start=29.0, x_end=131.0, y_end=29.0, color=GOLD)
    add_label(plot, 110.7, 32.3, "R₁ ← −R₁", size=19, color=GOLD, style="bold")

    add_arrow(plot, x_start=139.0, y_start=23.4, x_end=139.0, y_end=18.2, color=GOLD)
    add_label(plot, 151.0, 20.8, "R₂ ← R₂ − 2R₁", size=18, color=GOLD, style="bold")

    add_arrow(plot, x_start=131.0, y_start=12.6, x_end=90.5, y_end=12.6, color=GOLD)
    add_label(plot, 110.7, 16.0, "C₂ ← C₂ − C₁", size=19, color=GOLD, style="bold")
    add_arrow(plot, x_start=74.0, y_start=12.6, x_end=34.0, y_end=12.6, color=GOLD)
    add_label(plot, 54.0, 16.0, "R₂ ← −R₂", size=19, color=GOLD, style="bold")

    add_label(
        plot,
        90.0,
        6.2,
        "The reduction—not the determinant alone—gives diag(1,5), hence ℤ²/Aℤ² ≅ ℤ/5ℤ.",
        size=18,
        color=INK,
    )


def validate_data() -> None:
    """Guard the exact matrices and residue representatives used by the graphic."""
    assert TOY_MATRIX[0][0] * TOY_MATRIX[1][1] - TOY_MATRIX[0][1] * TOY_MATRIX[1][0] == 5
    assert SMITH_STEPS[-1] == ((1, 0), (0, 5))
    assert {((x - y) % 5) for x, y in ((0, 0), (0, -1), (-2, 1), (1, -2), (-1, 0))} == set(range(5))


def build_figure() -> object:
    """Build the complete three-part explanatory figure."""
    validate_data()
    plot = figure(
        width=1800,
        height=1220,
        x_range=(0, 180),
        y_range=(0, 122),
        toolbar_location=None,
        background_fill_color=CANVAS,
        border_fill_color=CANVAS,
        outline_line_color=None,
        min_border=0,
    )
    plot.axis.visible = False
    plot.grid.visible = False

    add_label(
        plot,
        90,
        117.2,
        "Smith normal form: quotient geometry, exact reduction, and the physical operator",
        size=34,
        style="bold",
    )
    add_label(
        plot,
        90,
        112.6,
        "The two-dimensional lattice is a model; the (5,3) conclusion is the separate theorem ML–R4.",
        size=20,
        color=MUTED,
    )

    draw_lattice_panel(plot)
    draw_physical_panel(plot)
    draw_reduction_panel(plot)
    return plot


def make_driver() -> webdriver.Chrome:
    """Return a fresh headless Chrome driver for the single export."""
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    return webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options,
    )


def export_figure(path: Path) -> None:
    """Export the figure with a fresh driver and print the saved path."""
    path.parent.mkdir(parents=True, exist_ok=True)
    driver = make_driver()
    try:
        export_png(build_figure(), filename=path, webdriver=driver)
    finally:
        driver.quit()
    print(path)


def main() -> None:
    export_figure(OUTPUT_PATH)


if __name__ == "__main__":
    main()
