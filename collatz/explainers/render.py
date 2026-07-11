"""Bokeh figure factories and display helpers for the Layer 0/1/2 explainer notebooks.

All figure factories accept a *theme* keyword (``DARK`` or ``LIGHT``) so the
same call works for both dark notebook backgrounds and light document export.
Colors are drawn from an Okabe-Ito colorblind-safe palette; every semantic role
also has a secondary visual cue (line style or marker shape) so figures remain
interpretable without color.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Literal

import pandas as pd
from bokeh.models import Label, Span
from bokeh.plotting import figure as _bokeh_figure

from collatz.ab_green import ab_cocycle_profile
from collatz.cycles import ab_counts, canonical_parity_vector, cycle_coordinate_vector, uniform_ab_parity_vector
from collatz.display_utils import style_research_table

_LOG2_3 = math.log2(3)   # ≈ 1.58496

ThemeKey = Literal["dark", "light"]


# ── Theme ─────────────────────────────────────────────────────────────────────

@dataclass(frozen=True)
class ExplainerTheme:
    """Color specification for one viewing mode (dark or light background).

    Hues are drawn from the Okabe-Ito colorblind-safe palette.  Luminance is
    adjusted per background so every role meets WCAG 3:1 contrast for graphical
    elements.  Every role also has a secondary visual cue (see render.py header).
    """
    bg: str           # figure background and border
    axis_text: str    # axis labels, tick labels, title
    grid: str         # grid line color (decorative)
    orbit: str        # primary profile / trajectory line  — solid 2px
    ab_floor: str     # AB floor marker / AB block         — dashed 1.5px / square
    valley: str       # valley / minimum marker            — circle ⌀10px
    active: str       # active phase / highlighted element — triangle ▲
    forbidden: str    # forbidden arc / obstruction zone   — shaded fill
    walk: str         # centered walk line                 — dotted 2px
    root: str         # endpoint root marker               — diamond ◆


DARK = ExplainerTheme(
    bg="#1a1a2e",   axis_text="white",   grid="#2a2a2a",
    orbit="#56B4E9",     # sky blue      CR vs dark: 8.2
    ab_floor="#44C68A",  # bright green  CR vs dark: 8.7
    valley="#FF7F3F",    # bright vermillion CR: 7.5
    active="#F5C842",    # bright amber  CR: 11.9
    forbidden="#D98CE0", # bright purple CR: 7.9
    walk="#5B9CF6",      # light indigo  CR: 6.8
    root="#FFB347",      # light orange  CR: 10.6
)

LIGHT = ExplainerTheme(
    bg="#f8f8f8",   axis_text="#111111", grid="#dddddd",
    orbit="#0072B2",     # deep blue     CR vs light: 4.9
    ab_floor="#007A52",  # deep green    CR: 5.1
    valley="#B84A00",    # dark vermillion CR: 4.9
    active="#A07800",    # dark amber    CR: 3.8  (triangle secondary cue)
    forbidden="#8E3FA0", # deep purple   CR: 5.9
    walk="#2855A0",      # deep indigo   CR: 6.8
    root="#C06010",      # dark orange   CR: 4.0  (diamond secondary cue)
)


def _t(theme: ExplainerTheme | ThemeKey) -> ExplainerTheme:
    """Resolve a theme key or instance to an ExplainerTheme."""
    if isinstance(theme, str):
        return DARK if theme == "dark" else LIGHT
    return theme


# ── Core utilities ────────────────────────────────────────────────────────────

def apply_explainer_theme(p, theme: ExplainerTheme | ThemeKey = DARK):
    """Apply background, axis, and grid colors from *theme* to a Bokeh figure."""
    t = _t(theme)
    p.background_fill_color = t.bg
    p.border_fill_color = t.bg
    p.grid.grid_line_color = t.grid
    p.axis.axis_line_color = t.axis_text
    p.axis.major_label_text_color = t.axis_text
    p.axis.minor_tick_line_color = t.axis_text
    p.axis.major_tick_line_color = t.axis_text
    p.axis.axis_label_text_color = t.axis_text
    p.title.text_color = t.axis_text
    p.title.text_font_size = "11pt"
    p.title.text_font_style = "normal"
    return p


def make_figure(
    title: str,
    *,
    w: int,
    h: int,
    theme: ExplainerTheme | ThemeKey = DARK,
    **kwargs,
):
    """Return a themed Bokeh figure with pan/zoom/save tools."""
    p = _bokeh_figure(
        title=title, width=w, height=h,
        tools="pan,wheel_zoom,reset,save",
        **kwargs,
    )
    apply_explainer_theme(p, theme)
    return p


def style_explainer_table(
    frame: pd.DataFrame,
    caption: str | None = None,
):
    """Return a pandas Styler formatted for explainer notebooks."""
    styler = style_research_table(frame, hide_index=True, min_width_px=90)
    styler = styler.set_table_styles(
        [
            {"selector": "th", "props": [
                ("font-size", "12px"), ("background-color", "#1a1a2e"),
                ("color", "white"), ("padding", "6px 10px"),
            ]},
            {"selector": "td", "props": [
                ("font-size", "11px"), ("padding", "4px 10px"),
            ]},
        ],
        overwrite=False,
    )
    if caption:
        styler = styler.set_caption(caption)
    return styler


# ── Layer 0 figure factories ──────────────────────────────────────────────────

def _parse_ab_blocks(word: tuple[int, ...]) -> list[tuple[str, int, int]]:
    """Return (block_type, start, end) for each A or B block in *word*."""
    bits = list(word)
    n = len(bits)
    blocks: list[tuple[str, int, int]] = []
    j = 0
    while j < n:
        if j + 2 < n and bits[j] == 1 and bits[j + 1] == 1 and bits[j + 2] == 0:
            blocks.append(("B", j, j + 3))
            j += 3
        elif j + 1 < n and bits[j] == 1 and bits[j + 1] == 0:
            blocks.append(("A", j, j + 2))
            j += 2
        else:
            j += 1  # guard: should not reach for valid AB words


    return blocks


def ab_word_diagram(
    n: int,
    u: int,
    *,
    theme: ExplainerTheme | ThemeKey = DARK,
):
    """Return a Bokeh figure showing the AB word as color-coded A/B blocks.

    A single row of bit squares is drawn at a fixed y level; brightness encodes
    bit value (bright = 1, dim = 0).  Color encodes block type: A-blocks in
    *orbit*, B-blocks in *ab_floor*.  Block brackets and labels sit above the
    row.  Valley positions are marked with inverted triangles below.
    """
    t = _t(theme)
    word = canonical_parity_vector(uniform_ab_parity_vector(n, u))
    blocks = _parse_ab_blocks(word)
    a_count, b_count = ab_counts(n, u)

    p = make_figure(
        f"AB word — row ({n}, {u})   [a = {a_count} A-blocks,  b = {b_count} B-blocks]",
        w=700, h=200, theme=t,
        x_range=(-0.5, n - 0.5),
        y_range=(-0.6, 2.0),
    )
    p.yaxis.visible = False
    p.xaxis.axis_label = "phase index  j"

    # ── precompute block color per bit position ───────────────────────────────
    bit_color = [t.orbit] * n          # default: A-block color
    for btype, start, end in blocks:
        if btype == "B":
            for j in range(start, end):
                bit_color[j] = t.ab_floor

    # ── single row of bit squares ─────────────────────────────────────────────
    for j, bit in enumerate(word):
        p.quad(
            left=j - 0.42, right=j + 0.42,
            top=0.9, bottom=0.1,
            fill_color=bit_color[j],
            fill_alpha=0.85 if bit == 1 else 0.18,
            line_color=bit_color[j], line_width=0.8,
        )
        p.add_layout(Label(
            x=j, y=0.28, text=str(bit),
            text_color=t.axis_text,
            text_font_size="9pt", text_align="center",
            x_units="data", y_units="data",
            background_fill_alpha=0,
        ))

    # ── block brackets above the row ──────────────────────────────────────────
    first_a = first_b = True
    for btype, start, end in blocks:
        color = t.orbit if btype == "A" else t.ab_floor
        mid = (start + end - 1) / 2
        lx, rx = start - 0.35, end - 0.65
        # horizontal bracket
        p.line([lx, rx], [1.15, 1.15], line_color=color, line_width=1.5)
        # end ticks
        p.line([lx, lx], [1.05, 1.15], line_color=color, line_width=1.0)
        p.line([rx, rx], [1.05, 1.15], line_color=color, line_width=1.0)
        # block label — transparent background so it sits cleanly on dark bg
        p.add_layout(Label(
            x=mid, y=1.22, text=btype,
            text_color=color, text_font_size="9pt", text_align="center",
            x_units="data", y_units="data",
            background_fill_alpha=0,
        ))
        # legend: one entry per block type
        if btype == "A" and first_a:
            p.quad(left=[0], right=[0], top=[0], bottom=[0],
                   fill_color=color, fill_alpha=0.75, line_color=color,
                   legend_label="A = (1,0)  one odd + one even")
            first_a = False
        elif btype == "B" and first_b:
            p.quad(left=[0], right=[0], top=[0], bottom=[0],
                   fill_color=color, fill_alpha=0.75, line_color=color,
                   legend_label="B = (1,1,0)  two odd + one even")
            first_b = False

    # ── valley markers below the row ─────────────────────────────────────────
    valleys = [j for j in range(n) if word[(j - 1) % n] == 0 and word[j] == 1]
    p.scatter(
        valleys, [-0.3] * len(valleys),
        marker="inverted_triangle", size=8,
        color=t.valley, legend_label="valley (0→1 transition)",
    )

    _style_legend(p, t, location="below")
    return p


def ab_profile_plot(
    n: int,
    u: int,
    *,
    theme: ExplainerTheme | ThemeKey = DARK,
):
    """Return a Bokeh figure of the AB cyclic profile x_j for row (n, u).

    The orbit line is drawn solid (primary cue: *orbit* color + solid).
    The floor m_A is a dashed line (*ab_floor* color + dash = secondary cue).
    Valley minima are circle markers (*valley* color + circle = secondary cue).
    """
    t = _t(theme)
    word = uniform_ab_parity_vector(n, u)
    coords = cycle_coordinate_vector(word)
    ys = [float(x) for x in coords]
    floor_val = min(ys)
    valley_js = [j for j, y in enumerate(ys) if y == floor_val]

    p = make_figure(
        f"AB cyclic profile  x_j — row ({n}, {u})   [floor  m_A ≈ {floor_val:.4f}]",
        w=700, h=320, theme=t,
        x_axis_label="phase index  j",
        y_axis_label="x_j",
    )
    p.line(
        list(range(n)), ys,
        line_width=2, color=t.orbit,
        legend_label="AB profile  x_j  (solid)",
    )
    # Floor — dashed line (secondary cue: dash style distinguishes from profile)
    p.add_layout(Span(
        location=floor_val, dimension="width",
        line_color=t.ab_floor, line_dash="dashed", line_width=1.5,
    ))
    p.add_layout(Label(
        x=1, y=floor_val,
        text=f" floor  m_A ≈ {floor_val:.3f}",
        text_color=t.ab_floor, text_font_size="9pt",
        x_units="data", y_units="data",
    ))
    # Valley markers — circles (secondary cue: shape)
    p.scatter(
        valley_js, [floor_val] * len(valley_js),
        size=10, color=t.valley, marker="circle",
        legend_label=f"valley  j = {valley_js[0] if len(valley_js) == 1 else valley_js}",
    )
    _style_legend(p, t, location="below")
    return p


def survivor_strip_diagram(
    *,
    n_max: int = 200,
    theme: ExplainerTheme | ThemeKey = DARK,
):
    """Return a Bokeh figure of the (n, u) plane with the critical line.

    All valid rows (D > 0) are plotted in a muted color.  The top row
    u = ⌊n/log₂3⌋ (minimum excess ε, most dangerous) is highlighted.
    The critical line u = n/log₂3 marks where D = 0.
    """
    t = _t(theme)

    ns_all, us_all = [], []
    ns_top, us_top = [], []

    for n in range(3, n_max + 1):
        u_top = int(n / _LOG2_3)
        for u in range(1, u_top + 1):
            if (1 << n) - 3**u > 0:
                ns_all.append(n)
                us_all.append(u)
        if u_top >= 1 and (1 << n) - 3**u_top > 0:
            ns_top.append(n)
            us_top.append(u_top)

    ns_line = list(range(3, n_max + 1))
    us_line = [n / _LOG2_3 for n in ns_line]

    p = make_figure(
        "The (n, u) parameter plane — valid rows and the critical line",
        w=700, h=400, theme=t,
        x_axis_label="word length  n",
        y_axis_label="one-count  u",
    )
    # All valid rows — muted dots
    p.scatter(
        ns_all, us_all, size=2, color=t.grid, alpha=0.6,
        legend_label="valid rows  D > 0",
    )
    # Top row — highlighted (orbit color + larger size = secondary cue: size)
    p.scatter(
        ns_top, us_top, size=5, color=t.orbit, alpha=0.9,
        legend_label="top row  u = ⌊n/log₂3⌋  (smallest ε)",
    )
    # Critical line — dashed (secondary cue: dash style)
    p.line(
        ns_line, us_line,
        line_width=1.5, color=t.valley, line_dash="dashed",
        legend_label="critical line  u = n/log₂3  (D = 0 boundary)",
    )
    _style_legend(p, t, location="below")
    return p


def survivor_floor_diagram(
    *,
    n_max_grid: int = 80,
    theme: ExplainerTheme | ThemeKey = DARK,
):
    """Two-panel figure illustrating Archimedean Narrowing.

    Left:  (n, u) dot grid colored by floor status (m_A ≥ 1 or < 1).
    Right: log-log plot of ε_min = n/u − log₂3 for top rows from n = 5
           to the Barina bound 2^71, showing the ~1/n decay of the strip width.
    """
    from bokeh.layouts import row as bk_row

    t = _t(theme)

    # ── left panel: classify every valid AB row by floor status ──────────────
    ns_survive, us_survive = [], []
    ns_elim, us_elim = [], []

    for n in range(5, n_max_grid + 1):
        for u in range(1, n):
            if (1 << n) - 3**u <= 0:
                continue
            # AB decomposition: a = 2n−3u ≥ 1, b = 2u−n ≥ 1
            if 2 * n - 3 * u < 1 or 2 * u - n < 1:
                continue
            try:
                word = uniform_ab_parity_vector(n, u)
                coords = cycle_coordinate_vector(word)
                if min(coords) >= 1:   # exact Fraction comparison
                    ns_survive.append(n)
                    us_survive.append(u)
                else:
                    ns_elim.append(n)
                    us_elim.append(u)
            except Exception:
                pass

    ns_crit = list(range(5, n_max_grid + 1))
    us_crit = [n / _LOG2_3 for n in ns_crit]

    p_left = make_figure(
        f"Which AB rows survive the floor test?  (n ≤ {n_max_grid})",
        w=480, h=420, theme=t,
        x_axis_label="word length  n",
        y_axis_label="one-count  u",
    )
    p_left.scatter(ns_elim, us_elim, size=3, color=t.orbit, alpha=0.55,
                   marker="circle", legend_label="m_A < 1  (floor eliminates)")
    p_left.scatter(ns_survive, us_survive, size=5, color=t.valley, alpha=0.9,
                   marker="square", legend_label="m_A ≥ 1  (survives)")
    p_left.line(ns_crit, us_crit, line_width=1.5, color=t.axis_text,
                line_dash="dashed", legend_label="critical line  (D = 0)")
    _style_legend(p_left, t, location="below")

    # ── right panel: ε_min vs n, log-log, n up to Barina bound 2^71 ──────────
    # Use Python Decimal (prec=50) so ε is accurate all the way to n = 2^71.
    # float64 loses all precision for ε at n ≳ 10^16; Decimal gives ~30 sig-figs throughout.
    from decimal import Decimal, getcontext
    getcontext().prec = 50
    _LOG2_3_DEC = Decimal(3).ln() / Decimal(2).ln()
    _N_BARINA = 2.0 ** 71   # ≈ 2.36 × 10^21

    ns_eps: list[float] = []
    eps_vals: list[float] = []
    n_f = 5.0
    while n_f <= _N_BARINA * 1.01:
        n_int = int(n_f)
        n_dec = Decimal(n_int)
        u = int(n_dec / _LOG2_3_DEC)
        if u >= 1:
            eps = float(n_dec / Decimal(u) - _LOG2_3_DEC)
            if eps > 0:
                ns_eps.append(float(n_int))
                eps_vals.append(eps)
        n_f *= 1.18   # ~log-spaced; ~290 points across 21 decades

    # Analytical reference: ε ~ log₂3 / n, drawn from n=5 to Barina bound
    n_trend = [5.0, _N_BARINA]
    eps_trend = [_LOG2_3 / 5.0, _LOG2_3 / _N_BARINA]

    p_right = make_figure(
        "Strip width ε = n/u − log₂3  (log-log)",
        w=580, h=420, theme=t,
        x_axis_label="word length  n",
        y_axis_label="excess  ε",
        x_axis_type="log",
        y_axis_type="log",
    )
    p_right.scatter(ns_eps, eps_vals, size=3, color=t.orbit, alpha=0.6,
                    legend_label="ε_min  (u = ⌊n/log₂3⌋)")
    p_right.line(n_trend, eps_trend, line_width=1.5, color=t.ab_floor,
                 line_dash="dashed", legend_label="~ log₂3 / n  (slope −1)")

    barina_span = Span(location=_N_BARINA, dimension="height",
                       line_color=t.valley, line_width=1.5, line_dash="dotted")
    p_right.add_layout(barina_span)
    p_right.add_layout(Label(
        x=_N_BARINA * 1.5, y=0.3,
        x_units="data", y_units="data",
        text="Barina\nn ≤ 2⁷¹",
        text_color=t.valley, text_font_size="9pt",
    ))

    # Extend x-axis to show the Barina mark comfortably
    p_right.x_range.start = 3.0
    p_right.x_range.end = _N_BARINA * 8.0

    _style_legend(p_right, t, location="below")

    return bk_row(p_left, p_right)


# ── Layer 1 figure factories ──────────────────────────────────────────────────

def support_gap_bar(
    n: int,
    u: int,
    *,
    theme: ExplainerTheme | ThemeKey = DARK,
):
    """Return a Bokeh figure showing the support-gap sequence g_j for row (n, u).

    Bars are colored by gap value: g=1 in *orbit* (dim), g=2 in *ab_floor* (bright).
    The phase threshold θ = 1−s is overlaid as a dashed horizontal rule on a
    companion strip showing θ_j fractional phases.
    """
    from collatz.explainers.rotation import support_gaps, fractional_phases
    from bokeh.layouts import column as bk_col

    t = _t(theme)
    gaps = support_gaps(n, u)
    phases = fractional_phases(n, u)
    r = n / u
    s = r - 1
    threshold = 1.0 - s   # gap=2 iff θ_j ≥ threshold

    # ── top panel: gap bars ──────────────────────────────────────────────────
    p_top = make_figure(
        f"Support-gap sequence  g_j — row ({n}, {u})",
        w=720, h=180, theme=t,
        x_range=(-0.5, u - 1.5),
        y_range=(0.5, 2.7),
        x_axis_label="gap index  j",
        y_axis_label="gap  g_j",
    )
    p_top.yaxis.ticker = [1, 2]
    for j, g in enumerate(gaps):
        color = t.ab_floor if g == 2 else t.orbit
        alpha = 0.85 if g == 2 else 0.45
        p_top.quad(
            left=j - 0.38, right=j + 0.38,
            top=g, bottom=0,
            fill_color=color, fill_alpha=alpha,
            line_color=color, line_width=0.5,
        )
    # dummy legend entries
    p_top.quad(left=[0], right=[0], top=[0], bottom=[0],
               fill_color=t.ab_floor, fill_alpha=0.85, line_color=t.ab_floor,
               legend_label="g = 2  (long gap)")
    p_top.quad(left=[0], right=[0], top=[0], bottom=[0],
               fill_color=t.orbit, fill_alpha=0.45, line_color=t.orbit,
               legend_label="g = 1  (short gap)")
    _style_legend(p_top, t, location="right")

    # ── bottom panel: fractional phases with threshold ────────────────────────
    p_bot = make_figure(
        f"Fractional phases  θ_j = {{j·r}} — threshold at 1−s = {threshold:.4f}",
        w=720, h=160, theme=t,
        x_range=p_top.x_range,
        y_range=(-0.05, 1.05),
        x_axis_label="gap index  j",
        y_axis_label="θ_j",
    )
    # threshold line
    p_bot.add_layout(Span(
        location=threshold, dimension="width",
        line_color=t.valley, line_dash="dashed", line_width=1.5,
    ))
    p_bot.add_layout(Label(
        x=u - 1.5, y=threshold + 0.03,
        text=f"1−s = {threshold:.3f}",
        text_color=t.valley, text_font_size="8pt", text_align="right",
        x_units="data", y_units="data", background_fill_alpha=0,
    ))
    for j, (th, g) in enumerate(zip(phases[:-1], gaps)):
        color = t.ab_floor if g == 2 else t.orbit
        p_bot.scatter([j], [th], size=7, color=color, marker="circle")

    return bk_col(p_top, p_bot)


def rotation_circle(
    n: int,
    u: int,
    *,
    theme: ExplainerTheme | ThemeKey = DARK,
):
    """Return a Bokeh unit-circle figure showing fractional phases θ_j.

    Points are colored by gap value. The arc [1−s, 1) where g=2 is shaded.
    The gap-2 threshold is labeled. Shows how gap words correspond to arcs.
    """
    from collatz.explainers.rotation import fractional_phases, support_gaps
    import numpy as np

    t = _t(theme)
    phases = fractional_phases(n, u)
    gaps = support_gaps(n, u)
    r_val = n / u
    s = r_val - 1
    threshold = 1.0 - s   # gap-2 arc: [threshold, 1.0)

    p = make_figure(
        f"Rotation circle — row ({n}, {u})   [r = {r_val:.4f}]",
        w=420, h=420, theme=t,
        x_range=(-1.35, 1.35),
        y_range=(-1.35, 1.35),
    )
    p.xaxis.visible = False
    p.yaxis.visible = False
    p.grid.grid_line_color = None

    # unit circle
    theta = list(range(361))
    p.line(
        [math.cos(math.radians(a)) for a in theta],
        [math.sin(math.radians(a)) for a in theta],
        line_color=t.grid, line_width=1.5,
    )

    # gap-2 arc shading: [threshold, 1) ≡ angles [360*threshold, 360)
    a_start = 360.0 * threshold
    arc_angles = [a for a in range(int(a_start), 361)]
    if arc_angles:
        ax = [math.cos(math.radians(a)) for a in arc_angles]
        ay = [math.sin(math.radians(a)) for a in arc_angles]
        ax_fill = [0] + ax + [0]
        ay_fill = [0] + ay + [0]
        p.patch(ax_fill, ay_fill, fill_color=t.ab_floor, fill_alpha=0.15,
                line_color=None)
    # arc boundary radii
    for angle_frac in [threshold, 1.0]:
        a_rad = 2 * math.pi * angle_frac
        p.line([0, math.cos(a_rad)], [0, math.sin(a_rad)],
               line_color=t.valley, line_dash="dashed", line_width=1.0)

    # label the threshold
    a_label = 2 * math.pi * threshold
    p.add_layout(Label(
        x=1.1 * math.cos(a_label), y=1.1 * math.sin(a_label),
        text=f"1−s\n= {threshold:.3f}",
        text_color=t.valley, text_font_size="8pt", text_align="center",
        x_units="data", y_units="data", background_fill_alpha=0,
    ))

    # plot θ_j points
    for j, (th, g) in enumerate(zip(phases[:-1], gaps)):
        angle = 2 * math.pi * th
        color = t.ab_floor if g == 2 else t.orbit
        p.scatter(
            [math.cos(angle)], [math.sin(angle)],
            size=8, color=color, marker="circle",
        )

    # legend via dummy scatter
    p.scatter([0], [0], size=8, color=t.ab_floor, marker="circle",
              legend_label="g = 2  (θ_j ≥ 1−s)")
    p.scatter([0], [0], size=8, color=t.orbit, marker="circle",
              legend_label="g = 1  (θ_j < 1−s)")
    _style_legend(p, t, location="below")
    return p


def wall_neighborhood_diagram(
    n: int,
    u: int,
    *,
    theme: ExplainerTheme | ThemeKey = DARK,
):
    """Return a Bokeh figure showing the wall-neighborhood depth partition.

    Horizontal axis: determinant depth δ = Jn − Pu.
    Three colored zones: 2122121 (left), 2212121 (center), 2212122 (right).
    Dots show the actual depth of each j in the support-adjacent range.
    """
    from collatz.explainers.rotation import integer_depth, wall_zone

    t = _t(theme)
    M = 8 * u - 5 * n
    left_wall = 3 * u - 2 * n    # left edge of 2122121
    right_wall = 5 * u - 3 * n   # right edge of 2212122

    p = make_figure(
        f"Wall-neighborhood depth partition — row ({n}, {u})   [M = {M}]",
        w=720, h=260, theme=t,
        x_range=(left_wall - 2, right_wall + 2),
        y_range=(-0.5, 1.5),
        x_axis_label="determinant depth  δ = Jn − Pu",
    )
    p.yaxis.visible = False

    zone_colors = {
        "2122121": t.walk,
        "2212121": t.ab_floor,
        "2212122": t.active,
    }
    zone_ranges = [
        ("2122121", left_wall, 0),
        ("2212121", 0,         M),
        ("2212122", M,         right_wall),
    ]
    for word, lo, hi in zone_ranges:
        color = zone_colors[word]
        p.quad(left=lo, right=hi, top=1.2, bottom=-0.2,
               fill_color=color, fill_alpha=0.18,
               line_color=color, line_alpha=0.4, line_width=1)
        p.add_layout(Label(
            x=(lo + hi) / 2, y=0.9, text=word,
            text_color=color, text_font_size="8pt", text_align="center",
            x_units="data", y_units="data", background_fill_alpha=0,
        ))

    # wall lines
    for x_val, label in [(0, "δ=0\n(left wall)"), (M, f"δ=M\n(right wall)")]:
        p.add_layout(Span(location=x_val, dimension="height",
                          line_color=t.axis_text, line_dash="solid", line_width=1))
        p.add_layout(Label(
            x=x_val, y=1.25, text=label,
            text_color=t.axis_text, text_font_size="7pt", text_align="center",
            x_units="data", y_units="data", background_fill_alpha=0,
        ))

    # scatter actual depths for support-adjacent j
    for j in range(1, 2 * n):
        d = integer_depth(j, n, u)
        if left_wall - 1 <= d <= right_wall + 1:
            zone = wall_zone(j, n, u)
            color = zone_colors.get(zone, t.grid)
            p.scatter([d], [0.5], size=9, color=color, marker="circle", alpha=0.8)

    for word, color in zone_colors.items():
        p.scatter([0], [-5], size=9, color=color, marker="circle",
                  legend_label=word)
    _style_legend(p, t, location="below")
    return p


def semiconvergent_chain_diagram(
    n0: int,
    u0: int,
    depth: int = 8,
    *,
    theme: ExplainerTheme | ThemeKey = DARK,
):
    """Return a Bokeh figure: left = ε_k vs k, right = M_k vs k.

    ε_k = n_k/u_k − log₂3 is the excess from the critical ratio.
    The Bézout relation QA − PB = 1 forces dε/dk < 0, so the chain
    approaches (but cannot reach) the critical line from above.
    """
    from bokeh.layouts import row as bk_row
    from collatz.explainers.rotation import semiconvergent_chain, cf_parent, main_cylinder_width

    t = _t(theme)
    chain = semiconvergent_chain(n0, u0, depth)
    ns = [r[0] for r in chain]
    us = [r[1] for r in chain]
    Ms = [main_cylinder_width(n, u) for n, u in chain]
    ks = list(range(len(chain)))
    epsilons = [n / u - _LOG2_3 for n, u in chain]

    # ── left: ε_k = n_k/u_k − log₂3  vs  k ─────────────────────────────────
    eps_min = min(epsilons)
    eps_max = max(epsilons)
    eps_pad = (eps_max - eps_min) * 0.15 or abs(eps_max) * 0.15 or 1e-4
    p_left = make_figure(
        "Excess  ε_k = n_k/u_k − log₂3",
        w=400, h=360, theme=t,
        x_axis_label="chain index  k",
        y_axis_label="ε_k",
        x_range=(-0.5, depth + 0.5),
        y_range=(eps_min - eps_pad, eps_max + eps_pad),
    )
    p_left.add_layout(Span(location=0, dimension="width",
                           line_color=t.valley, line_width=1.5, line_dash="dashed"))
    p_left.line(ks, epsilons, line_color=t.orbit, line_width=2,
                legend_label="ε_k  (decreasing toward P/Q − log₂3)")
    p_left.scatter(ks, epsilons, size=8, color=t.orbit, marker="circle")
    for k, eps in enumerate(epsilons):
        p_left.add_layout(Label(
            x=k + 0.1, y=eps,
            text=f"{eps:.4f}", text_color=t.axis_text,
            text_font_size="7pt", background_fill_alpha=0,
            x_units="data", y_units="data",
        ))
    _style_legend(p_left, t, location="above")

    # ── right: M_k vs k ──────────────────────────────────────────────────────
    p_right = make_figure(
        "Cylinder width  M_k = 8u_k − 5n_k",
        w=360, h=360, theme=t,
        x_axis_label="chain index  k",
        y_axis_label="M_k",
        x_range=(-0.5, depth + 0.5),
    )
    p_right.line(ks, Ms, line_color=t.ab_floor, line_width=2,
                 legend_label="M_k  (linear growth)")
    p_right.scatter(ks, Ms, size=8, color=t.ab_floor, marker="circle")
    p_right.add_layout(Span(location=0, dimension="width",
                            line_color=t.axis_text, line_width=1, line_dash="dashed"))
    _style_legend(p_right, t, location="below")

    return bk_row(p_left, p_right)


def threshold_coding_diagram(
    n: int,
    u: int,
    *,
    theme: ExplainerTheme | ThemeKey = DARK,
):
    """Return a Bokeh figure showing fractional phases θ_j on [0,1) with gap coding.

    The threshold 1−s separates the gap=1 region (left) from gap=2 (right).
    Each orbit point θ_j is placed as a dot colored by its gap value.
    """
    from collatz.explainers.rotation import fractional_phases, support_gaps

    t = _t(theme)
    phases = fractional_phases(n, u)
    gaps = support_gaps(n, u)
    s = (n - u) / u
    threshold = 1.0 - s

    p = make_figure(
        f"Rotation coding — row ({n}, {u})   [threshold 1−s = {threshold:.4f}]",
        w=720, h=180, theme=t,
        x_range=(-0.03, 1.03),
        y_range=(-0.6, 1.5),
        x_axis_label="fractional phase  θ",
    )
    p.yaxis.visible = False

    # background shading for gap-1 and gap-2 regions
    p.quad(left=0, right=threshold, top=1.15, bottom=-0.45,
           fill_color=t.orbit, fill_alpha=0.08, line_color=None)
    p.quad(left=threshold, right=1, top=1.15, bottom=-0.45,
           fill_color=t.ab_floor, fill_alpha=0.12, line_color=None)

    # threshold line
    p.add_layout(Span(
        location=threshold, dimension="height",
        line_color=t.valley, line_dash="dashed", line_width=2,
    ))
    p.add_layout(Label(
        x=threshold, y=1.22, text=f"1−s = {threshold:.3f}",
        text_color=t.valley, text_font_size="9pt", text_align="center",
        x_units="data", y_units="data", background_fill_alpha=0,
    ))

    # region labels
    p.add_layout(Label(
        x=threshold / 2, y=0.78, text="gap = 1",
        text_color=t.orbit, text_font_size="10pt", text_align="center",
        x_units="data", y_units="data", background_fill_alpha=0,
    ))
    p.add_layout(Label(
        x=(threshold + 1) / 2, y=0.78, text="gap = 2",
        text_color=t.ab_floor, text_font_size="10pt", text_align="center",
        x_units="data", y_units="data", background_fill_alpha=0,
    ))

    # θ_j dots
    for j, (th, g) in enumerate(zip(phases[:-1], gaps)):
        color = t.ab_floor if g == 2 else t.orbit
        p.scatter([th], [0.4], size=9, color=color, marker="circle", alpha=0.85)

    p.scatter([0], [-5], size=9, color=t.ab_floor, marker="circle",
              legend_label="θ_j ≥ 1−s  →  gap = 2")
    p.scatter([0], [-5], size=9, color=t.orbit, marker="circle",
              legend_label="θ_j < 1−s  →  gap = 1")
    _style_legend(p, t, location="below")
    return p


def cylinder_arc_diagram(
    n: int,
    u: int,
    *,
    theme: ExplainerTheme | ThemeKey = DARK,
):
    """Return a Bokeh figure showing the cylinder arc I_{2212121}(s) = [s, 3-4s).

    x-axis: rotation rate s ∈ (½, ⅗). y-axis: θ-value boundaries of the arc.
    The shaded band is the arc; the example row (n, u) is marked.
    Width = 3−5s = M/u shrinks to zero as s → 3/5.
    """
    t = _t(theme)
    s_ex = (n - u) / u
    M_ex = 8 * u - 5 * n

    s_vals = [0.50 + i * 0.001 for i in range(101)]
    low = s_vals
    high = [3.0 - 4.0 * sv for sv in s_vals]

    # build a closed patch for the shaded band
    xs_fill = s_vals + list(reversed(s_vals))
    ys_fill = high + list(reversed(low))

    p = make_figure(
        "Cylinder arc  I₋{2212121}(s) = [s, 3−4s)   for s ∈ (½, ⅗)",
        w=600, h=320, theme=t,
        x_range=(0.475, 0.625),
        y_range=(0.42, 1.06),
        x_axis_label="rotation rate  s = (n−u)/u",
        y_axis_label="θ boundary value",
    )

    p.patch(xs_fill, ys_fill, fill_color=t.ab_floor, fill_alpha=0.22, line_color=None)
    p.line(s_vals, low, line_color=t.orbit, line_width=2,
           legend_label="left wall: θ = s")
    p.line(s_vals, high, line_color=t.active, line_width=2,
           legend_label="right wall: θ = 3−4s")

    # mark our example row
    low_ex = s_ex
    high_ex = 3.0 - 4.0 * s_ex
    p.add_layout(Span(
        location=s_ex, dimension="height",
        line_color=t.valley, line_dash="dashed", line_width=1.5,
    ))
    p.scatter([s_ex], [(low_ex + high_ex) / 2], size=10,
              color=t.valley, marker="diamond")
    p.add_layout(Label(
        x=s_ex + 0.004, y=high_ex + 0.01,
        text=f"s={s_ex:.4f}  (n={n}, u={u})\nM={M_ex}",
        text_color=t.valley, text_font_size="8pt",
        x_units="data", y_units="data", background_fill_alpha=0,
    ))

    _style_legend(p, t, location="below")
    return p


def ab_beatty_alignment_diagram(
    n: int,
    u: int,
    *,
    theme: ExplainerTheme | ThemeKey = DARK,
):
    """Return a Bokeh figure showing A(n,u) built from Beatty support positions.

    The n phase positions are drawn as squares.  1-positions (support) are
    bright; 0-positions (gaps) are dimmed.  Gap brackets above the row are
    labeled A (gap = 1) or B (gap = 2).  For n ≤ 30, Beatty index j labels
    appear below each support position.
    """
    from collatz.explainers.rotation import beatty_support, support_gaps

    t = _t(theme)
    sigma = beatty_support(n, u)
    gaps = support_gaps(n, u)
    support_set = set(sigma)

    # Assign each phase position to the block that starts there or contains it.
    block_color: list[str] = [t.grid] * n
    for idx, (qj, g) in enumerate(zip(sigma[:-1], gaps)):
        col = t.ab_floor if g == 2 else t.orbit
        for pos in range(qj, sigma[idx + 1]):
            block_color[pos] = col
    # Last block (from sigma[-1] to end): color as its gap type (wrap ignored)
    for pos in range(sigma[-1], n):
        block_color[pos] = t.orbit  # single-step tail, always A-type

    fig_w = min(900, max(700, n * 13))
    p = make_figure(
        f"A(n,u) phase-line construction — row ({n}, {u})",
        w=fig_w, h=230, theme=t,
        x_range=(-0.8, n - 0.2),
        y_range=(-1.0, 2.1),
    )
    p.yaxis.visible = False
    p.xaxis.axis_label = "phase position  k"

    sq = 0.42
    for k in range(n):
        is_supp = k in support_set
        col = block_color[k]
        alpha = 0.85 if is_supp else 0.18
        p.quad(
            left=k - sq, right=k + sq,
            top=0.82, bottom=0.18,
            fill_color=col, fill_alpha=alpha,
            line_color=col, line_width=0.5,
        )

    # Beatty index labels below support positions (only for small n)
    if n <= 30:
        for j_idx, qj in enumerate(sigma):
            p.add_layout(Label(
                x=qj, y=-0.36, text=f"j={j_idx}",
                text_color=t.axis_text, text_font_size="7pt", text_align="center",
                x_units="data", y_units="data", background_fill_alpha=0,
            ))

    # Gap brackets above the row
    small = n <= 60
    for idx, (qj, g) in enumerate(zip(sigma[:-1], gaps)):
        qj_next = sigma[idx + 1]
        btype = "B" if g == 2 else "A"
        col = t.ab_floor if g == 2 else t.orbit
        lx, rx = qj - 0.35, qj_next - 0.65
        p.line([lx, rx], [1.08, 1.08], line_color=col, line_width=1.2)
        p.line([lx, lx], [0.98, 1.08], line_color=col, line_width=0.8)
        p.line([rx, rx], [0.98, 1.08], line_color=col, line_width=0.8)
        if small:
            mid = (qj + qj_next - 1) / 2
            fs = "8pt" if n <= 30 else "6pt"
            p.add_layout(Label(
                x=mid, y=1.16, text=btype,
                text_color=col, text_font_size=fs, text_align="center",
                x_units="data", y_units="data", background_fill_alpha=0,
            ))

    p.quad(left=[0], right=[0], top=[0], bottom=[0],
           fill_color=t.ab_floor, fill_alpha=0.85, line_color=t.ab_floor,
           legend_label="B-block  (gap = 2)  →  letter B")
    p.quad(left=[0], right=[0], top=[0], bottom=[0],
           fill_color=t.orbit, fill_alpha=0.85, line_color=t.orbit,
           legend_label="A-block  (gap = 1)  →  letter A")
    p.quad(left=[0], right=[0], top=[0], bottom=[0],
           fill_color=t.grid, fill_alpha=0.20, line_color=t.grid,
           legend_label="0-bit  (gap position)")
    _style_legend(p, t, location="below")
    return p


def ab_necklace_diagram(
    n: int,
    u: int,
    j0: int = 0,
    *,
    theme: ExplainerTheme | ThemeKey = DARK,
):
    """Return a Bokeh circle figure showing A(n,u) as a necklace.

    The n phase positions sit equally spaced around the unit circle (position 0
    at the top, clockwise).  Support positions (1-bits, i.e. Beatty positions)
    are large bright dots; 0-bit gap positions are small dim dots.  A/B block
    labels appear outside the arc between consecutive support positions.  A star
    at sigma[j0] marks the chosen root, with a dashed arrow from the centre.
    Best used with n ≤ 25 for readable position labels; for larger n only the
    block labels are shown.
    """
    from collatz.explainers.rotation import beatty_support, support_gaps

    t = _t(theme)
    sigma = beatty_support(n, u)
    gaps = support_gaps(n, u)
    support_set = set(sigma)

    def _xy(k: int) -> tuple[float, float]:
        angle = 2 * math.pi * k / n - math.pi / 2   # 0 at top, clockwise
        return math.cos(angle), math.sin(angle)

    p = make_figure(
        f"A(n,u) necklace — ({n}, {u})   root = q_{{j₀={j0}}} = {sigma[j0]}",
        w=480, h=480, theme=t,
        x_range=(-1.65, 1.65),
        y_range=(-1.65, 1.65),
    )
    p.xaxis.visible = False
    p.yaxis.visible = False
    p.grid.grid_line_color = None

    # Background ring
    ring_a = [2 * math.pi * i / 360 for i in range(361)]
    p.line([math.cos(a) for a in ring_a], [math.sin(a) for a in ring_a],
           line_color=t.grid, line_width=1.2)

    # Position dots
    show_pos_labels = n <= 22
    for k in range(n):
        x, y = _xy(k)
        is_supp = k in support_set
        col = t.orbit if is_supp else t.axis_text
        alpha = 0.85 if is_supp else 0.22
        sz = 12 if is_supp else 6
        p.scatter([x], [y], size=sz, color=col, alpha=alpha, marker="circle")
        if show_pos_labels:
            lx, ly = 1.18 * x, 1.18 * y
            p.add_layout(Label(
                x=lx, y=ly, text=str(k),
                text_color=t.axis_text, text_font_size="7pt", text_align="center",
                x_units="data", y_units="data", background_fill_alpha=0,
            ))

    # Block labels between consecutive support positions
    show_block_labels = n <= 55
    for idx, (qj, g) in enumerate(zip(sigma[:-1], gaps)):
        qj_next = sigma[idx + 1]
        mid_frac = (qj + qj_next) / 2.0
        angle_mid = 2 * math.pi * mid_frac / n - math.pi / 2
        btype = "B" if g == 2 else "A"
        col = t.ab_floor if g == 2 else t.orbit
        if show_block_labels:
            lx = 1.38 * math.cos(angle_mid)
            ly = 1.38 * math.sin(angle_mid)
            p.add_layout(Label(
                x=lx, y=ly, text=btype,
                text_color=col, text_font_size="9pt", text_align="center",
                text_font_style="bold",
                x_units="data", y_units="data", background_fill_alpha=0,
            ))

    # Root marker
    rx, ry = _xy(sigma[j0])
    p.scatter([rx], [ry], size=18, color=t.active, marker="star", alpha=0.95,
              legend_label=f"root  q_j₀  (j₀={j0}, pos={sigma[j0]})")
    p.line([0, 0.72 * rx], [0, 0.72 * ry],
           line_color=t.active, line_width=1.5, line_dash="dashed")

    # Dummy legend entries for dots
    p.scatter([0], [-5], size=12, color=t.orbit, marker="circle", alpha=0.85,
              legend_label="1-bit  (support position q_j)")
    p.scatter([0], [-5], size=6, color=t.axis_text, marker="circle", alpha=0.22,
              legend_label="0-bit  (gap position)")
    _style_legend(p, t, location="below")
    return p


def _style_legend(p, t: ExplainerTheme, *, location: str = "below") -> None:
    """Style the legend and move it outside the plot area.

    *location* must be a panel position: 'below', 'right', 'above', or 'left'.
    Legends must never sit inside the plot area where they clip data.
    """
    legend = p.legend[0]
    legend.background_fill_color = t.bg
    legend.label_text_color = t.axis_text
    legend.border_line_color = t.grid
    legend.orientation = "horizontal" if location in ("below", "above") else "vertical"
    p.add_layout(legend, location)
