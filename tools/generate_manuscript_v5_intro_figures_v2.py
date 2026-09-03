#!/usr/bin/env python3
"""Generate the two proposed manuscript-v5 v2 introduction figures.

Run:
    uv run python tools/generate_manuscript_v5_intro_figures_v2.py

The mathematical data are constructed independently of Bokeh so the exact
bridge, profile, and boundary coordinates can be tested without a renderer.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from math import floor
from pathlib import Path
from typing import Any

ROOT = Path(__file__).parent.parent
OUTPUT_DIR = ROOT / "docs" / "research" / "integer-admissibility" / "manuscript-v5" / "new-introduction-v2"
BRIDGE_OUTPUT = OUTPUT_DIR / "fig01_canonical_bridge.png"
BOUNDARY_OUTPUT = OUTPUT_DIR / "fig02_profile_boundary.png"
ZENODO_OUTPUT_DIR = ROOT / "output" / "zenodo"
ZENODO_BOUNDARY_OUTPUT = ZENODO_OUTPUT_DIR / "profile-boundary-1000.png"
RELEASE_METADATA = ROOT / "docs" / "research" / "integer-admissibility" / "manuscript-v5" / "release.json"

N = 8
U = 5
EXAMPLE_BRIDGE = (0, 0, 1, 0, 1, 0)

INK = "#202020"
MUTED = "#666666"
GRID = "#D8D8D8"
BLUE = "#0072B2"
ORANGE = "#D55E00"
PALE_BLUE = "#DCEAF4"
WHITE = "#FFFFFF"
SUBSCRIPT = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")


@dataclass(frozen=True)
class BridgeFigureData:
    """Exact cumulative-path data for one canonical bridge."""

    n: int
    u: int
    mechanical: tuple[int, ...]
    bridge: tuple[int, ...]
    cumulative: tuple[int, ...]
    gaps: tuple[int, ...]


@dataclass(frozen=True)
class ProfileBoundaryData:
    """Exact residue-profile and boundary data."""

    residues_by_time: tuple[int, ...]
    time_by_residue: tuple[int, ...]
    heights: tuple[int, ...]
    profile: tuple[int, ...]
    boundary_by_power: tuple[int, ...]
    plateaux: tuple[tuple[int, int], ...]


def bridge_figure_data(
    n: int = N,
    u: int = U,
    bridge: tuple[int, ...] = EXAMPLE_BRIDGE,
) -> BridgeFigureData:
    """Return validated mechanical and cumulative paths for ``bridge``."""
    if not 0 < u < n:
        raise ValueError("expected 0 < u < n")
    if len(bridge) != u + 1:
        raise ValueError(f"bridge must have {u + 1} entries")
    if bridge[0] != 0 or bridge[-1] != 0:
        raise ValueError("bridge endpoints must be zero")
    if any(height < 0 for height in bridge):
        raise ValueError("bridge heights must be nonnegative")

    z = n - u
    mechanical = tuple(floor(t * z / u) for t in range(u + 1))
    cumulative = tuple(mechanical[t] - bridge[t] for t in range(u + 1))
    gaps = tuple(cumulative[t + 1] - cumulative[t] for t in range(u))
    if any(gap < 0 for gap in gaps):
        raise ValueError("bridge violates the legal-rise condition")
    if sum(gaps) != z:
        raise ValueError("zero gaps do not have total n-u")

    return BridgeFigureData(n, u, mechanical, bridge, cumulative, gaps)


def profile_boundary_data(
    n: int = N,
    u: int = U,
    bridge: tuple[int, ...] = EXAMPLE_BRIDGE,
) -> ProfileBoundaryData:
    """Return the exact coprime residue profile and boundary coefficients."""
    bridge_data = bridge_figure_data(n, u, bridge)
    z = n - u
    residues = tuple((t * z) % u for t in range(u))
    if len(set(residues)) != u:
        raise ValueError("residue order is not a permutation")

    inverse = [0] * u
    for t, residue in enumerate(residues):
        inverse[residue] = t
    heights = tuple(bridge_data.bridge[inverse[r]] for r in range(u))
    maximum = max(heights)
    profile = tuple(2 ** (maximum - height) for height in heights)

    boundary = [0] * u
    boundary[0] = 2 * profile[0] - profile[-1]
    for residue in range(1, u):
        boundary[u - residue] = profile[residue] - profile[residue - 1]

    starts = [0]
    starts.extend(residue for residue in range(1, u) if heights[residue] != heights[residue - 1])
    plateaux = tuple(
        (start, starts[index + 1] - 1 if index + 1 < len(starts) else u - 1) for index, start in enumerate(starts)
    )
    if sum(value != 0 for value in boundary) != len(plateaux):
        raise ValueError("boundary support does not equal the plateau count")

    return ProfileBoundaryData(
        residues,
        tuple(inverse),
        heights,
        profile,
        tuple(boundary),
        plateaux,
    )


def _style_plot(plot: Any) -> None:
    """Apply a restrained print-oriented style."""
    plot.background_fill_color = WHITE
    plot.border_fill_color = WHITE
    plot.outline_line_color = INK
    plot.title.text_color = INK
    plot.title.text_font = "Times"
    plot.title.text_font_size = "18px"
    plot.title.text_font_style = "normal"
    plot.xaxis.axis_label_text_color = INK
    plot.yaxis.axis_label_text_color = INK
    plot.xaxis.axis_label_text_font = "Times"
    plot.yaxis.axis_label_text_font = "Times"
    plot.xaxis.axis_label_text_font_size = "15px"
    plot.yaxis.axis_label_text_font_size = "15px"
    plot.xaxis.major_label_text_color = INK
    plot.yaxis.major_label_text_color = INK
    plot.xaxis.major_label_text_font = "Times"
    plot.yaxis.major_label_text_font = "Times"
    plot.xaxis.major_label_text_font_size = "13px"
    plot.yaxis.major_label_text_font_size = "13px"
    plot.xaxis.axis_line_color = INK
    plot.yaxis.axis_line_color = INK
    plot.xaxis.major_tick_line_color = INK
    plot.yaxis.major_tick_line_color = INK
    plot.grid.grid_line_color = GRID
    plot.grid.grid_line_alpha = 0.65


def build_bridge_figure() -> Any:
    """Build Figure 1: canonical bridge and zero-gap recovery."""
    from bokeh.models import (
        Arrow,
        FixedTicker,
        Label,
        Legend,
        LegendItem,
        Range1d,
        VeeHead,
    )
    from bokeh.plotting import figure

    data = bridge_figure_data()
    plot = figure(
        width=1200,
        height=500,
        x_range=Range1d(-0.2, data.u + 0.45),
        y_range=Range1d(-0.35, data.n - data.u + 0.45),
        title="Mechanical reference and canonical bridge on (n,u,z)=(8,5,3)",
        toolbar_location=None,
        min_border_left=85,
        min_border_right=45,
        min_border_bottom=75,
    )
    _style_plot(plot)
    plot.xaxis.axis_label = "odd-phase index t"
    plot.yaxis.axis_label = "cumulative number of zero phases"
    plot.xaxis.ticker = FixedTicker(ticks=list(range(data.u + 1)))
    plot.yaxis.ticker = FixedTicker(ticks=list(range(data.n - data.u + 1)))

    time = list(range(data.u + 1))
    mechanical_x = time
    mechanical_y = list(data.mechanical)
    canonical_x = time
    canonical_y = list(data.cumulative)
    mechanical_line = plot.step(
        mechanical_x,
        mechanical_y,
        mode="after",
        line_color=MUTED,
        line_width=3.2,
        line_dash="dashed",
    )
    mechanical_markers = plot.scatter(
        mechanical_x,
        mechanical_y,
        marker="circle",
        size=10,
        fill_color=WHITE,
        line_color=MUTED,
        line_width=1.7,
    )
    canonical_line = plot.step(
        canonical_x,
        canonical_y,
        mode="after",
        line_color=BLUE,
        line_width=2.2,
    )
    canonical_markers = plot.scatter(
        canonical_x,
        canonical_y,
        marker="square",
        size=8,
        fill_color=WHITE,
        line_color=BLUE,
        line_width=1.9,
    )

    legend = Legend(
        items=[
            LegendItem(
                label="Mechanical path  A(t)",
                renderers=[mechanical_line, mechanical_markers],
            ),
            LegendItem(
                label="Canonical path  P(t)",
                renderers=[canonical_line, canonical_markers],
            ),
        ],
        location="top_left",
        label_text_color=INK,
        label_text_font="Times",
        label_text_font_size="13px",
        background_fill_color=WHITE,
        border_line_color=GRID,
        padding=10,
        spacing=8,
    )
    plot.add_layout(legend)

    for t, height in enumerate(data.bridge):
        if height == 0:
            continue
        arrow_x = t + 0.20
        lower_y = canonical_y[t] + 0.06
        upper_y = mechanical_y[t] - 0.06
        plot.add_layout(
            Arrow(
                x_start=arrow_x,
                y_start=lower_y,
                x_end=arrow_x,
                y_end=upper_y,
                start=VeeHead(size=8, fill_color=INK, line_color=INK),
                end=VeeHead(size=8, fill_color=INK, line_color=INK),
                line_color=INK,
                line_width=1.2,
            )
        )
        plot.add_layout(
            Label(
                x=arrow_x + 0.12,
                y=(lower_y + upper_y) / 2,
                text=f"L{str(t).translate(SUBSCRIPT)}={height}",
                text_color=INK,
                text_font="Times",
                text_font_size="13px",
                text_baseline="middle",
            )
        )

    plot.add_layout(
        Label(
            x=0.08,
            y=0.12,
            text="canonical root  t=0",
            text_color=INK,
            text_font="Times",
            text_font_size="12px",
        )
    )

    for t, gap in enumerate(data.gaps):
        plot.add_layout(
            Label(
                x=t + 0.50,
                y=-0.22,
                text=f"γ{str(t).translate(SUBSCRIPT)}={gap}",
                text_align="center",
                text_color=MUTED,
                text_font="Times",
                text_font_size="12px",
            )
        )
    return plot


def build_profile_boundary_figure() -> Any:
    """Build Figure 2: residue-ordered profile and sparse boundary."""
    from bokeh.layouts import row
    from bokeh.models import FixedTicker, Label, Range1d
    from bokeh.plotting import figure

    data = profile_boundary_data()
    residue = list(range(U))

    profile_plot = figure(
        width=710,
        height=500,
        x_range=Range1d(-0.55, U - 0.45),
        y_range=Range1d(-0.45, max(data.profile) + 0.75),
        title="(a) Residue-ordered dyadic profile",
        toolbar_location=None,
        min_border_left=75,
        min_border_bottom=90,
    )
    _style_plot(profile_plot)
    profile_plot.yaxis.axis_label = "profile coefficient dᵣ"
    profile_plot.xaxis.ticker = FixedTicker(ticks=residue)
    profile_plot.xaxis.major_label_overrides = {r: f"r={r}  (t={data.time_by_residue[r]})" for r in residue}
    profile_plot.yaxis.ticker = FixedTicker(ticks=[0, 1, 2])
    step_edges = [index - 0.5 for index in range(U + 1)]
    step_values = [*data.profile, data.profile[-1]]
    profile_plot.step(
        step_edges,
        step_values,
        mode="after",
        line_color=BLUE,
        line_width=3.0,
    )
    profile_plot.scatter(
        residue,
        data.profile,
        marker="circle",
        size=7,
        fill_color=WHITE,
        line_color=BLUE,
        line_width=1.8,
    )
    for r, (height, value) in enumerate(zip(data.heights, data.profile, strict=True)):
        profile_plot.add_layout(
            Label(
                x=r,
                y=value + 0.10,
                text=f"d={value}, H={height}",
                text_align="center",
                text_color=INK,
                text_font="Times",
                text_font_size="12px",
            )
        )
    for index, (start, end) in enumerate(data.plateaux, start=1):
        profile_plot.segment(
            x0=[start - 0.35],
            y0=[-0.13],
            x1=[end + 0.35],
            y1=[-0.13],
            line_color=INK,
            line_width=2.2,
        )
        profile_plot.add_layout(
            Label(
                x=(start + end) / 2,
                y=-0.31,
                text=f"plateau {index}",
                text_align="center",
                text_color=MUTED,
                text_font="Times",
                text_font_size="11px",
            )
        )

    boundary_plot = figure(
        width=490,
        height=500,
        x_range=Range1d(-0.55, U - 0.45),
        y_range=Range1d(-1.55, 2.75),
        title="(b) Sparse boundary polynomial",
        toolbar_location=None,
        min_border_left=75,
        min_border_right=35,
        min_border_bottom=90,
    )
    _style_plot(boundary_plot)
    boundary_plot.yaxis.axis_label = "coefficient of Q_L"
    boundary_plot.xaxis.axis_label = "monomial exponent k"
    boundary_plot.xaxis.ticker = FixedTicker(ticks=residue)
    boundary_plot.xaxis.major_label_overrides = {k: f"k={k}" for k in residue}
    boundary_plot.yaxis.ticker = FixedTicker(ticks=[-1, 0, 1, 2])
    boundary_plot.grid.grid_line_alpha = 0.35

    positive_x = [k for k, value in enumerate(data.boundary_by_power) if value > 0]
    positive_y = [data.boundary_by_power[k] for k in positive_x]
    negative_x = [k for k, value in enumerate(data.boundary_by_power) if value < 0]
    negative_y = [data.boundary_by_power[k] for k in negative_x]
    zero_x = [k for k, value in enumerate(data.boundary_by_power) if value == 0]
    boundary_plot.vbar(
        x=positive_x,
        top=positive_y,
        width=0.65,
        fill_color=PALE_BLUE,
        line_color=BLUE,
        line_width=1.8,
    )
    boundary_plot.vbar(
        x=negative_x,
        top=negative_y,
        width=0.65,
        fill_color="#F4DED5",
        line_color=ORANGE,
        line_width=1.8,
    )
    boundary_plot.segment(
        x0=[power - 0.12 for power in zero_x],
        y0=[0] * len(zero_x),
        x1=[power + 0.12 for power in zero_x],
        y1=[0] * len(zero_x),
        line_color=MUTED,
        line_width=2.4,
    )
    boundary_plot.segment(
        x0=[2.88],
        y0=[2.48],
        x1=[3.12],
        y1=[2.48],
        line_color=MUTED,
        line_width=2.4,
    )
    boundary_plot.add_layout(
        Label(
            x=3.15,
            y=2.48,
            text="zero coefficient",
            text_align="left",
            text_baseline="middle",
            text_color=MUTED,
            text_font="Times",
            text_font_size="11px",
        )
    )
    annotations = {
        0: (2.12, "q₀ = 2d₀ − d₄", "center"),
        2: (1.12, "q₂ = d₃ − d₂", "center"),
        4: (-1.30, "q₄ = d₁ − d₀", "center"),
    }
    for power, (y, text, alignment) in annotations.items():
        boundary_plot.add_layout(
            Label(
                x=power,
                y=y,
                text=text,
                text_align=alignment,
                text_color=INK,
                text_font="Times",
                text_font_size="11px",
            )
        )
    boundary_plot.add_layout(
        Label(
            x=0.15,
            y=2.45,
            text="Q_L = 2 + 0X + X² + 0X³ − X⁴",
            text_color=INK,
            text_font="Times",
            text_font_size="14px",
        )
    )
    return row(profile_plot, boundary_plot, spacing=0, background=WHITE)


def _make_driver() -> Any:
    """Create one fresh Chrome driver for one figure export."""
    from selenium import webdriver
    from selenium.webdriver.chrome.service import Service

    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--force-device-scale-factor=3")
    return webdriver.Chrome(service=Service(), options=options)


def _export_png(figure: Any, path: Path, *, scale_factor: float = 2.0) -> None:
    """Export one figure using its own Chrome session."""
    from bokeh.io import export_png

    path.parent.mkdir(parents=True, exist_ok=True)
    driver = _make_driver()
    try:
        export_png(
            figure,
            filename=path,
            webdriver=driver,
            scale_factor=scale_factor,
        )
    finally:
        driver.quit()
    print(path, flush=True)


def update_sha256_manifest(path: Path, manifest: Path) -> None:
    """Add or replace one file's entry in a flat SHA-256 manifest."""
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    new_entry = f"{digest}  {path.name}"
    lines = manifest.read_text(encoding="utf-8").splitlines() if manifest.exists() else []
    retained = [line for line in lines if not line.endswith(f"  {path.name}")]
    manifest.write_text("\n".join([*retained, new_entry]) + "\n", encoding="utf-8")
    print(manifest, flush=True)


def build_zenodo_boundary_artifact() -> None:
    """Build the 1000-pixel Zenodo description derivative of Figure 2."""
    _export_png(
        build_profile_boundary_figure(),
        ZENODO_BOUNDARY_OUTPUT,
        scale_factor=5 / 6,
    )
    release = json.loads(RELEASE_METADATA.read_text(encoding="utf-8"))
    manifest = ZENODO_OUTPUT_DIR / f"collatz-boundary-v{release['version']}.sha256"
    update_sha256_manifest(ZENODO_BOUNDARY_OUTPUT, manifest)


def main() -> None:
    _export_png(build_bridge_figure(), BRIDGE_OUTPUT)
    _export_png(build_profile_boundary_figure(), BOUNDARY_OUTPUT)
    build_zenodo_boundary_artifact()


if __name__ == "__main__":
    main()
