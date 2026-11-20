"""Bokeh views of fixed SR04 native examples; plotting stays out of arithmetic."""

from __future__ import annotations

from math import log2

from bokeh.layouts import column
from bokeh.models import Arrow, BoxAnnotation, ColumnDataSource, Div, HoverTool, NormalHead, Span

from collatz.closure_geometry_plots import BLUE, FG, GOLD, ORANGE, PURPLE, legend, panel
from collatz.sr04_alignment import alignment_example, phase_windows, seam_paths


def caption(text: str) -> Div:
    return Div(text=text, width=870, styles={"color": FG, "font-size": "14px", "line-height": "1.5"})


def root_alignment_view():
    e = alignment_example()
    p = panel(
        "Same word and source ordering — very different physical scales",
        "Chronological step (485 actual transitions)",
        "Height: log₂(state)",
        height=440,
    )
    xs = list(range(486))
    data = ColumnDataSource(
        {"step": xs, "integer": [log2(v) for v in e.states], "rational": [log2(v) for v in e.roots]}
    )
    a = p.line("step", "integer", source=data, color=BLUE, line_width=2)
    b = p.line("step", "rational", source=data, color=PURPLE, line_width=2, line_dash="dashed")
    p.add_layout(Span(location=e.cut, dimension="height", line_color=GOLD, line_dash="dotted"))
    p.scatter([e.cut], [log2(e.states[e.cut])], color=GOLD, marker="diamond", size=10)
    p.scatter([e.cut], [log2(e.roots[e.cut])], color=GOLD, marker="diamond", size=10)
    p.add_tools(
        HoverTool(
            tooltips=[
                ("step", "@step"),
                ("integer height", "@integer{0.000}"),
                ("rational height", "@rational{0.000}"),
            ],
            renderers=[a],
        )
    )
    legend(p, [("actual integer trajectory", a), ("closed rational branch profile", b)])
    q = panel(
        "Root fraction across this observed history (a magnified view)",
        "Chronological step",
        "Rational / integer state (ppm)",
        height=270,
    )
    fractions = [float(r / v) * 1e6 for r, v in zip(e.roots, e.states, strict=True)]
    q.line(xs, fractions, color=PURPLE, line_width=2)
    q.add_layout(Span(location=e.cut, dimension="height", line_color=GOLD, line_dash="dotted"))
    return column(
        caption(
            "<b>SRRA-R1/R2 · actual ONYX path.</b> Equal source ordering does not mean "
            "equal scale. The gold cut at step 439 is the minimum of both profiles."
        ),
        p,
        q,
        caption(
            f"Entrance = {e.states[0]:,}; root ≈ {float(e.roots[0]):,.3f}. "
            f"Root / entrance = {float(e.ratio) * 1e6:.6f} ppm; "
            f"P_align = {e.bonus * 1e6:.6f} millionths of a bit. "
            "Exact alignment would require 1,000,000 ppm. The lower axis is zoomed; "
            "its small fluctuations are not a strong return."
        ),
    )


def native_seam_view():
    e = alignment_example()
    actual, prescribed = seam_paths(e)
    xs = list(range(len(actual)))
    p = panel(
        "The observed suffix is native; the wrap need not be",
        "Steps after the canonical minimum (original step 439)",
        "Height: log₂(state)",
        height=420,
    )
    p.add_layout(BoxAnnotation(left=0, right=46, fill_color=BLUE, fill_alpha=0.06))
    p.add_layout(BoxAnnotation(left=46, fill_color=ORANGE, fill_alpha=0.06))
    a = p.line(xs, [log2(v) for v in actual], color=BLUE, line_width=3)
    b = p.line(xs, [log2(v) for v in prescribed], color=ORANGE, line_width=2, line_dash="dashed")
    p.add_layout(Span(location=e.seam, dimension="height", line_color=GOLD, line_dash="dotted"))
    legend(p, [("actual integer continuation", a), ("prescribed rotated word (not native after wrap)", b)])
    q = panel(
        "Numerical separation appears at the first different branch",
        "Steps after the same minimum",
        "log₂(actual / prescribed state)",
        height=270,
    )
    q.line(xs, [log2(a / b) for a, b in zip(actual, prescribed, strict=True)], color=ORANGE, line_width=2)
    q.add_layout(Span(location=0, dimension="width", line_color=FG, line_dash="dashed"))
    q.add_layout(Span(location=e.seam, dimension="height", line_color=GOLD, line_dash="dotted"))
    return column(
        caption(
            "<b>SRRA-R2 · the same actual integer cut.</b> Solid and dashed curves "
            "coincide for all 46 observed suffix steps. Thereafter the dashed curve applies "
            "the former prefix as prescribed branches; it is a rational-valued control."
        ),
        p,
        q,
        caption(
            "Miss E = 12,005,159 is odd, so v₂(E) = 0 and h = 46 + 0 = 46. "
            "At the wrap, the endpoint is even while the original entrance was odd: "
            "the next branch differs, and the states separate at step 47. "
            "This illustrates the history gate; this weakly aligned example does not "
            "satisfy the quarter-alignment hypothesis of SRRA-R4."
        ),
    )


def phase_return_view():
    rows = phase_windows()
    p = panel(
        "One actual orbit leaves and re-enters the 485/306 row",
        "Window offset along the fixed seed trajectory",
        "Odd inputs in the 485-step window",
        height=300,
    )
    p.step([r["offset"] for r in rows], [r["count"] for r in rows], mode="after", color=BLUE, line_width=2)
    p.scatter([r["offset"] for r in rows], [r["count"] for r in rows], color=BLUE, size=6)
    p.yaxis.ticker = [304, 305, 306, 307]
    p.add_layout(Span(location=306, dimension="width", line_color=FG, line_dash="dashed"))
    eligible = [r for r in rows if r["count"] == 306]
    q = panel(
        "At eligible returns: tiny, genuine alignment gains and losses",
        "Same window offset (only count-306 values are scored)",
        "Root alignment (millionths of a bit)",
        height=370,
    )
    q.x_range = p.x_range
    data = ColumnDataSource({key: [r[key] for r in eligible] for key in eligible[0]})
    points = q.scatter("offset", "bonus_microbits", source=data, color=PURPLE, size=9)
    q.add_tools(
        HoverTool(
            tooltips=[
                ("offset", "@offset"),
                ("entrance", "@start{0,0}"),
                ("P_align (µbits)", "@bonus_microbits{0.000000}"),
            ],
            renderers=[points],
        )
    )
    items = []
    for lo, hi, color, label in [(5, 7, ORANGE, "307 excursion: worse"), (12, 14, BLUE, "305 excursion: better")]:
        a, b = rows[lo], rows[hi]
        line = q.line(
            [lo, hi], [a["bonus_microbits"], b["bonus_microbits"]], color=color, line_width=3, line_dash="dashed"
        )
        q.add_layout(
            Arrow(
                x_start=lo,
                y_start=a["bonus_microbits"],
                x_end=hi,
                y_end=b["bonus_microbits"],
                line_alpha=0,
                end=NormalHead(size=10, fill_color=color, line_color=color),
            )
        )
        items.append((label, line))
    legend(q, items)
    return column(
        caption(
            "<b>SRRA-R7/R8 · fixed native seed 9,780,657,630.</b> Moving a window changes "
            "the word and its own rational root. Wrong-count windows are shown above, "
            "but are deliberately not scored using the count-306 baseline below."
        ),
        p,
        q,
        caption(
            "Read each dashed arrow left to right. A downward count excursion can improve "
            "alignment; an upward excursion worsens it. Both are actually attained here. "
            "The total bonus is only about 6.7 millionths of a bit: visible movement in this "
            "zoom does not establish strong alignment or indefinitely repeatable gains."
        ),
    )


def sr04_views() -> dict[str, object]:
    return {
        "sr04-root-alignment": root_alignment_view(),
        "sr04-native-seam": native_seam_view(),
        "sr04-phase-returns": phase_return_view(),
    }
