"""Bokeh views for the manuscript-v5 boundary explorer notebook."""

from __future__ import annotations

from bokeh.layouts import column
from bokeh.models import ColumnDataSource, HoverTool, LinearAxis, Range1d
from bokeh.palettes import Colorblind8
from bokeh.plotting import figure

from collatz.v5_boundary import V5BoundaryState, v5_phase_rows

BACKGROUND = "#111418"
FOREGROUND = "#E6E6E6"
MUTED = "#A7ADB5"
GRID = "#343A40"
WORD_COLOR = Colorblind8[0]
BRIDGE_COLOR = Colorblind8[1]
PROFILE_COLOR = Colorblind8[3]
BOUNDARY_COLOR = Colorblind8[4]


def _style(plot) -> None:
    plot.background_fill_color = BACKGROUND
    plot.border_fill_color = BACKGROUND
    plot.outline_line_color = GRID
    plot.title.text_color = FOREGROUND
    plot.title.text_font_size = "13px"
    plot.title.text_font_style = "normal"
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


def _phase_source(state: V5BoundaryState) -> ColumnDataSource:
    rows = v5_phase_rows(state)
    return ColumnDataSource({key: [row[key] for row in rows] for key in rows[0]})


def build_v5_coordinate_stack(state: V5BoundaryState):
    """Return linked physical, temporal, residue, and boundary panels."""
    phase_source = _phase_source(state)

    word_plot = figure(
        title="Canonical rooted word w(L)",
        width=920,
        height=155,
        x_range=Range1d(-0.6, state.n - 0.4),
        y_range=Range1d(-0.2, 1.25),
        tools="tap,box_select,reset,save",
    )
    _style(word_plot)
    word_plot.yaxis.visible = False
    word_plot.xaxis.axis_label = "physical position j"
    word_source = ColumnDataSource(
        {
            "j": list(range(state.n)),
            "bit": list(state.w),
            "alpha": [0.9 if bit else 0.14 for bit in state.w],
        }
    )
    word_plot.rect(
        x="j",
        y=0.5,
        width=0.82,
        height=0.82,
        source=word_source,
        fill_color=WORD_COLOR,
        fill_alpha="alpha",
        line_color=WORD_COLOR,
    )
    word_plot.text(
        x="j",
        y=0.5,
        text="bit",
        source=word_source,
        text_align="center",
        text_baseline="middle",
        text_color=FOREGROUND,
    )
    word_plot.scatter(
        x="j_t",
        y=1.05,
        source=phase_source,
        marker="triangle",
        size=10,
        color=BOUNDARY_COLOR,
        selection_color=FOREGROUND,
        nonselection_alpha=0.35,
    )
    word_plot.add_tools(HoverTool(tooltips=[("t", "@t"), ("j_t", "@j_t"), ("r_t", "@r_t")]))

    temporal_plot = figure(
        title="Odd-phase bridge: A(t), P(t), and L_t = A(t) - P(t)",
        width=920,
        height=245,
        x_range=Range1d(-0.25, state.u + 0.25),
        tools="tap,box_select,reset,save",
    )
    _style(temporal_plot)
    temporal_plot.xaxis.axis_label = "odd-phase index t"
    temporal_plot.yaxis.axis_label = "height"
    endpoints = list(range(state.u + 1))
    temporal_plot.step(endpoints, state.A, mode="after", color=PROFILE_COLOR, line_width=2, line_dash="dashed")
    temporal_plot.step(endpoints, state.P, mode="after", color=MUTED, line_width=2, line_dash="dotted")
    temporal_plot.line(endpoints, state.L, color=BRIDGE_COLOR, line_width=2)
    temporal_plot.scatter(
        x="t",
        y="L_t",
        source=phase_source,
        marker="circle",
        size=9,
        color=BRIDGE_COLOR,
        selection_color=FOREGROUND,
        nonselection_alpha=0.35,
    )
    temporal_plot.add_tools(
        HoverTool(
            tooltips=[
                ("t", "@t"),
                ("L_t", "@L_t"),
                ("gamma_t", "@gamma_t"),
                ("a_t", "@a_t"),
                ("r_t", "@r_t"),
            ]
        )
    )

    residue_plot = figure(
        title="Residue order: H_r and dyadic profile d_r",
        width=920,
        height=245,
        x_range=Range1d(-0.35, state.u - 0.65),
        tools="tap,box_select,reset,save",
    )
    _style(residue_plot)
    residue_plot.xaxis.axis_label = "residue rank r"
    residue_plot.yaxis.axis_label = "H_r"
    residue_plot.step(list(range(state.u)), state.H, mode="after", color=BRIDGE_COLOR, line_width=2)
    residue_plot.scatter(
        x="r_t",
        y="H_r_t",
        source=phase_source,
        marker="circle",
        size=9,
        color=BRIDGE_COLOR,
        selection_color=FOREGROUND,
        nonselection_alpha=0.35,
    )
    residue_plot.extra_y_ranges = {"d": Range1d(0, max(state.d) * 1.35)}
    residue_plot.add_layout(LinearAxis(y_range_name="d", axis_label="d_r"), "right")
    _style(residue_plot)
    residue_plot.line(
        list(range(state.u)),
        state.d,
        y_range_name="d",
        color=PROFILE_COLOR,
        line_width=2,
        line_dash="dashed",
    )
    residue_plot.scatter(
        x="r_t",
        y="d_r_t",
        source=phase_source,
        y_range_name="d",
        marker="square",
        size=8,
        color=PROFILE_COLOR,
        selection_color=FOREGROUND,
        nonselection_alpha=0.35,
    )
    residue_plot.add_tools(HoverTool(tooltips=[("r", "@r_t"), ("t(r)", "@t"), ("H_r", "@H_r_t"), ("d_r", "@d_r_t")]))

    boundary_plot = figure(
        title="Boundary coefficients [X^e]Q_L and their temporal pullback q_t",
        width=920,
        height=235,
        x_range=Range1d(-0.35, state.u - 0.65),
        tools="tap,box_select,reset,save",
    )
    _style(boundary_plot)
    boundary_plot.xaxis.axis_label = "polynomial degree e = u - 1 - r_t"
    boundary_plot.yaxis.axis_label = "[X^e]Q_L"
    boundary_plot.segment(x0="e_t", y0=0, x1="e_t", y1="q_t", source=phase_source, color=BOUNDARY_COLOR)
    boundary_plot.scatter(
        x="e_t",
        y="q_t",
        source=phase_source,
        marker="diamond",
        size=11,
        color=BOUNDARY_COLOR,
        selection_color=FOREGROUND,
        nonselection_alpha=0.35,
    )
    boundary_plot.add_tools(HoverTool(tooltips=[("e_t", "@e_t"), ("q_t", "@q_t"), ("t", "@t"), ("r_t", "@r_t")]))

    return column(word_plot, temporal_plot, residue_plot, boundary_plot, sizing_mode="scale_width")
