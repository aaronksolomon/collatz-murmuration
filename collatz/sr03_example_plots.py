"""Trajectory maps for the SR03 supplement to ia-closure-geometry.ipynb."""

from __future__ import annotations

from fractions import Fraction
from math import log2

from bokeh.layouts import column
from bokeh.models import ColumnDataSource, HoverTool, Legend, LegendItem, Span

from collatz.closure_geometry_plots import BG, BLUE, FG, GOLD, GRID, ORANGE, PURPLE, panel
from collatz.sr03_examples import (
    TrajectoryExample,
    odd_run_fractions,
    rational_profile,
    return_precision,
)

COLORS = (BLUE, ORANGE, PURPLE, GOLD)
DASHES = ("solid", "dashed", "dotdash", "dotted")


def _legend(plot, items):
    legend = Legend(
        items=[LegendItem(label=label, renderers=[glyph]) for label, glyph in items],
        orientation="vertical",
        background_fill_color=BG,
        label_text_color=FG,
        border_line_color=GRID,
        label_text_font_size="10px",
        click_policy="hide",
    )
    plot.add_layout(legend, "below")


def _indices(example: TrajectoryExample, cap: int = 2400) -> list[int]:
    """Thin only the display; preserve every run seam, endpoint and true minimum."""
    n = len(example.word)
    stride = max(1, (n + cap - 1) // cap)
    minimum = min(range(n + 1), key=example.values.__getitem__)
    return sorted(set(range(0, n + 1, stride)) | {0, n, minimum} | set(example.seams))


def _data(example: TrajectoryExample, indices: list[int]) -> ColumnDataSource:
    height = log2(example.start)
    q_values = [return_precision(example.start, example.values[i])[1] if i else float("nan") for i in indices]
    return ColumnDataSource(
        dict(
            step=indices,
            time=[i / len(example.word) for i in indices],
            bits=[log2(example.values[i]) for i in indices],
            height=[log2(example.values[i]) / height for i in indices],
            q=q_values,
        )
    )


def profile_panel(examples: tuple[TrajectoryExample, ...], title: str):
    p = panel(title, "fraction of the specified history, k / n", "log₂ Xₖ / log₂ X₀", height=360)
    p.add_layout(Span(location=1, dimension="width", line_color=FG, line_dash="dotted"))
    items = []
    for i, example in enumerate(examples):
        color = COLORS[i % len(COLORS)]
        source = _data(example, _indices(example))
        glyph = p.line("time", "height", source=source, color=color, line_width=2, line_dash=DASHES[i % len(DASHES)])
        ends = _data(example, [0, len(example.word)])
        p.scatter("time", "height", source=ends, color=color, size=7, marker="square")
        seams = _data(example, list(example.seams))
        p.scatter("time", "height", source=seams, color=color, size=6, marker="circle")
        p.add_tools(
            HoverTool(
                renderers=[glyph],
                tooltips=[
                    ("step", "@step"),
                    ("height, bits", "@bits{0.000}"),
                    ("height / start height", "@height{0.0000}"),
                    ("selected Q(k)", "@q{0.000000}"),
                ],
            )
        )
        items.append((f"{example.name}; start {log2(example.start):,.1f} bits", glyph))
    _legend(p, items)
    return p


def quality_panel(examples: tuple[TrajectoryExample, ...], title: str = "Return precision at each selected time"):
    p = panel(title, "fraction of the specified history, k / n", "Q(k) = log₂(X₀ / |Xₖ − X₀|) / log₂ X₀", height=360)
    p.add_layout(Span(location=0, dimension="width", line_color=GRID))
    # Q=1 means an error of one integer unit. Exact closure has infinite Q.
    unit = p.line([0, 1], [1, 1], color=FG, line_dash="dotted", line_width=1)
    items = [("Q = 1: one-unit error (exact closure would be infinite)", unit)]
    for i, example in enumerate(examples):
        source = _data(example, [j for j in _indices(example) if j])
        glyph = p.line(
            "time", "q", source=source, color=COLORS[i % len(COLORS)], line_width=2, line_dash=DASHES[i % len(DASHES)]
        )
        q = example.endpoint_precision[1]
        p.scatter([1], [q], marker="square", size=9, color=COLORS[i % len(COLORS)])
        items.append((f"{example.name}; Q_end = {q:.6f}", glyph))
        p.add_tools(HoverTool(renderers=[glyph], tooltips=[("step", "@step"), ("Q(k)", "@q{0.000000}")]))
    _legend(p, items)
    return p


def family_view(examples: tuple[TrajectoryExample, ...], title: str):
    """Actual height profiles and the identical witnesses' selected precision."""
    return column(profile_panel(examples, title), quality_panel(examples))


def root_comparison_view(example: TrajectoryExample):
    """The same word's positive rational cycle and its actual native integer path."""
    rational = rational_profile(example)
    p = panel(
        "Same word: rational closure versus its native integer entrance", "shortcut step k", "log₂ state", height=330
    )
    steps = list(range(len(example.word) + 1))
    native = p.line(steps, [log2(v) for v in example.values], color=BLUE, line_width=2)
    root = p.line(
        steps,
        [log2(v.numerator) - log2(v.denominator) for v in rational],
        color=PURPLE,
        line_width=2,
        line_dash="dashed",
    )
    p.add_layout(Span(location=log2(example.start), dimension="width", line_color=BLUE, line_dash="dotted"))
    root_bits = log2(rational[0].numerator) - log2(rational[0].denominator)
    p.add_layout(Span(location=root_bits, dimension="width", line_color=PURPLE, line_dash="dotted"))
    _legend(
        p,
        [
            (f"native integer history · start {log2(example.start):.2f} bits", native),
            (f"rational closed profile · root {root_bits:.2f} bits", root),
        ],
    )
    return p


def merger_view(a: TrajectoryExample, b: TrajectoryExample, merger: int):
    p = panel(
        f"First merger at step {merger}; exact source gap {b.start - a.start}",
        "shortcut step k (prefix zoom)",
        "log₂ Xₖ − log₂ X₀ of path A",
        height=300,
    )
    stop = min(len(a.word), merger + 4)
    items = []
    for example, color, dash in ((a, BLUE, "solid"), (b, ORANGE, "dashed")):
        indices = list(range(stop + 1))
        source = ColumnDataSource(dict(step=indices, height=[log2(example.values[j]) - log2(a.start) for j in indices]))
        glyph = p.line("step", "height", source=source, color=color, line_dash=dash, line_width=2)
        p.scatter("step", "height", source=source, color=color, size=6)
        items.append((example.name, glyph))
    p.add_layout(Span(location=merger, dimension="height", line_color=FG, line_dash="dotted"))
    _legend(p, items)
    return column(
        profile_panel((a, b), "Two distinct integer starts, then one identical future"),
        p,
        quality_panel((a, b), "A shared endpoint is still a low-quality return to either source"),
    )


def comparison_table(examples: tuple[TrajectoryExample, ...]):
    """Display-only summary; Q_window is bounded to this history, never Q*."""
    import pandas as pd

    rows = []
    for e in examples:
        p, q = e.endpoint_precision
        error = e.error
        best = min(abs(x - e.start) for x in e.values[1:])
        height = log2(e.start)
        root = e.root
        rows.append(
            {
                "case": e.name,
                "n": len(e.word),
                "u": e.word.count("1"),
                "start bits": round(height, 3),
                "min height / start": round(log2(min(e.values)) / height, 6),
                "relative endpoint error": float(Fraction(error, e.start)),
                "P_end bits": round(p, 6),
                "Q_end": round(q, 8),
                "Q_window": round((height - log2(best)) / height, 8) if best else float("inf"),
                "root sign": "+" if root > 0 else "−",
                "odd-run fractions": tuple(round(v, 5) for v in odd_run_fractions(e)),
            }
        )
    return pd.DataFrame(rows).set_index("case")
