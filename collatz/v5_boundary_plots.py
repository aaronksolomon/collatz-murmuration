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


def build_v5_bridge_plot(state: V5BoundaryState):
    """Plot the manuscript's cumulative paths with bridge-height segments."""
    from bokeh.models import FixedTicker, Legend, LegendItem

    plot = figure(
        title=f"Mechanical reference and canonical bridge: (n,u,z)=({state.n},{state.u},{state.z})",
        width=900,
        height=360,
        tools="",
        toolbar_location=None,
        x_axis_label="odd-phase index t",
        y_axis_label="cumulative zero count",
    )
    _style(plot)
    time = list(range(state.u + 1))
    mechanical = plot.step(time, state.A, mode="after", color=MUTED, line_dash="dashed", line_width=2)
    plot.scatter(time, state.A, marker="circle", color=MUTED, size=7)
    cumulative = plot.step(time, state.P, mode="after", color=WORD_COLOR, line_width=2)
    plot.scatter(time, state.P, marker="square", color=WORD_COLOR, size=7)
    bridge = plot.segment(time, state.P, time, state.A, color=BRIDGE_COLOR, line_width=3)
    plot.text(
        time,
        [(a + p) / 2 for a, p in zip(state.A, state.P)],
        text=[f" L={height}" if height else "" for height in state.L],
        text_color=FOREGROUND,
        text_font_size="10px",
        x_offset=5,
    )
    plot.xaxis.ticker = FixedTicker(ticks=time)
    plot.yaxis.ticker = FixedTicker(ticks=list(range(state.z + 1)))
    legend = Legend(
        items=[
            LegendItem(label="A(t): mechanical", renderers=[mechanical]),
            LegendItem(label="P(t): selected word", renderers=[cumulative]),
            LegendItem(label="L_t = A(t) − P(t)", renderers=[bridge]),
        ],
        orientation="horizontal",
    )
    legend.label_text_color = FOREGROUND
    legend.background_fill_color = BACKGROUND
    plot.add_layout(legend, "below")
    return plot


def build_v5_profile_boundary_plot(state: V5BoundaryState):
    """Return a noninteractive profile and boundary pair like manuscript Figure 2."""
    from bokeh.layouts import row
    from bokeh.models import FixedTicker

    indices = list(range(state.u))
    panel_width = max(500, 65 * state.u)
    profile = figure(
        title=f"Residue-ordered dyadic profile: {state.K} plateaux",
        width=panel_width,
        height=370,
        tools="",
        toolbar_location=None,
        x_range=Range1d(-0.6, state.u - 0.4),
        y_range=Range1d(-0.25 * max(state.d), 1.4 * max(state.d)),
        x_axis_label="residue r (original phase t)",
        y_axis_label="dᵣ = 2^(M − Hᵣ)",
    )
    _style(profile)
    edges = [r - 0.5 for r in range(state.u + 1)]
    profile.step(edges, [*state.d, state.d[-1]], mode="after", color=WORD_COLOR, line_width=3)
    profile.scatter(indices, state.d, color=WORD_COLOR, marker="circle", size=8)
    profile.text(
        indices,
        state.d,
        text=[f"d={d}, H={h}" for d, h in zip(state.d, state.H)],
        y_offset=10,
        text_align="center",
        text_color=FOREGROUND,
        text_font_size="10px",
    )
    starts = [0, *(r for r in range(1, state.u) if state.H[r] != state.H[r - 1])]
    ends = [*starts[1:], state.u]
    profile.segment(
        [s - 0.35 for s in starts],
        [-0.10 * max(state.d)] * len(starts),
        [e - 0.65 for e in ends],
        [-0.10 * max(state.d)] * len(starts),
        color=MUTED,
        line_width=3,
    )
    profile.xaxis.ticker = FixedTicker(ticks=indices)
    profile.xaxis.major_label_overrides = {r: f"{r} (t={state.t_of_r[r]})" for r in indices}

    low, high = min(0, *state.Q_L), max(state.Q_L)
    margin = max(1, high - low) * 0.25
    boundary = figure(
        title="Boundary coefficients: Q_L = [(X − 1)V_L] at Xᵘ = 2",
        width=panel_width,
        height=370,
        tools="",
        toolbar_location=None,
        x_range=Range1d(-0.6, state.u - 0.4),
        y_range=Range1d(low - margin, high + margin),
        x_axis_label="polynomial degree e",
        y_axis_label="[Xᵉ]Q_L",
    )
    _style(boundary)
    boundary.vbar(indices, width=0.6, top=state.Q_L, color=WORD_COLOR, fill_alpha=0.45)
    boundary.scatter(indices, state.Q_L, marker="diamond", size=7, color=BOUNDARY_COLOR)
    boundary.text(
        indices,
        state.Q_L,
        text=[str(q) for q in state.Q_L],
        y_offset=9,
        text_align="center",
        text_color=FOREGROUND,
        text_font_size="11px",
    )
    boundary.line([-0.5, state.u - 0.5], [0, 0], color=MUTED, line_dash="dotted")
    boundary.xaxis.ticker = FixedTicker(ticks=indices)
    return row(profile, boundary)
