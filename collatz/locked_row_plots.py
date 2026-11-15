"""Fixed saved-prefix geometry for the two minimum-locked row certificates."""

from __future__ import annotations

import json
from fractions import Fraction
from math import log2
from pathlib import Path

from bokeh.layouts import column
from bokeh.models import ColumnDataSource, HoverTool, Range1d, Span

from collatz.locked_rows import CompletionBounds, LockedRow
from collatz.word_alignment_plots import COLORS, FG, legend, panel


def prefix_view(row: LockedRow, witness: dict, title: str):
    bounds = CompletionBounds(row)
    m = witness["m"]
    x = m
    s = 0
    xs = []
    lows = []
    highs = []
    walk = []
    quality = []
    completion_position = []
    for j in range(witness["j"] + 1):
        xs.append(log2(x / m))
        walk.append(s * log2(3) - j)
        quality.append((log2(m) - log2(abs(x - m))) / log2(m) if x != m else float("nan"))
        b = bounds.check(m, j, s, x)
        if b["feasible"]:
            completion_position.append(float(Fraction(b["residual"] - b["lower"], b["upper"] - b["lower"])))
            v = row.u - s
            a = Fraction((m << (row.n - j)) - b["upper"], 3**v)
            z = Fraction((m << (row.n - j)) - b["lower"], 3**v)
            lows.append(log2(max(Fraction(m), a) / m))
            highs.append(log2(z / m) if z > 0 else float("nan"))
        else:
            completion_position.append(float("nan"))
            lows.append(float("nan"))
            highs.append(float("nan"))
        if j < witness["j"]:
            bit = int(witness["word"][j])
            if bit != x % 2:
                raise ValueError("Saved witness parity mismatch")
            s += bit
            x = (3 * x + 1) // 2 if bit else x // 2
    if (x, s) != (witness["x"], witness["s"]):
        raise ValueError("Saved endpoint mismatch")
    source = ColumnDataSource(
        dict(
            j=list(range(len(xs))),
            actual=xs,
            low=lows,
            high=highs,
            walk=walk,
            q=quality,
            completion=completion_position,
        )
    )
    p = panel(title, "observed shortcut prefix length j", "log₂(state / proposed minimum)")
    band = p.varea(x="j", y1="low", y2="high", source=source, fill_color=COLORS[2], fill_alpha=0.2)
    lower = p.line("j", "low", source=source, color=COLORS[2], line_dash="dashed")
    p.line("j", "high", source=source, color=COLORS[2], line_dash="dashed")
    actual = p.line("j", "actual", source=source, color=COLORS[0], line_width=2)
    p.scatter([witness["j"]], [xs[-1]], color=COLORS[1], marker="square", size=9)
    p.add_layout(Span(location=0, dimension="width", line_color=FG, line_dash="dotted"))
    p.add_tools(
        HoverTool(
            renderers=[actual],
            tooltips=[
                ("prefix j", "@j"),
                ("relative height, bits", "@actual{0.000}"),
                ("prefix endpoint Q(j)", "@q{0.0000}"),
            ],
        )
    )
    legend(
        p,
        [
            (f"actual prefix from m={m}; failure at j={witness['j']}", actual),
            ("necessary completion corridor (rational bounds, not integer attainment)", band),
            ("corridor edges; clipped below by minimum requirement", lower),
        ],
    )
    q = panel(
        "Cumulative multiplication and division from the same start",
        "observed shortcut prefix length j",
        "aⱼ log₂3 − j (multiplicative height)",
    )
    g = q.line("j", "walk", source=source, color=COLORS[3], line_width=2)
    q.add_layout(Span(location=0, dimension="width", line_color=FG, line_dash="dotted"))
    q.scatter([witness["j"]], [walk[-1]], color=COLORS[1], marker="square", size=9)
    legend(q, [("a true minimum-locked cycle must stay strictly above zero at every proper prefix", g)])
    if witness["reason"] in ("upper", "lower"):
        q = panel(
            "Required correction versus every permitted completion",
            "observed shortcut prefix length j",
            "Completion position (1 = maximum)",
        )
        spread = max(completion_position) - min(completion_position)
        margin = max(0.002, 0.08 * spread)
        q.y_range = Range1d(min(completion_position) - margin, max(completion_position) + margin)
        q.varea(x=[0, witness["j"]], y1=[0, 0], y2=[1, 1], fill_color=COLORS[2], fill_alpha=0.15)
        g = q.line("j", "completion", source=source, color=COLORS[0], line_width=2)
        q.scatter([witness["j"]], [completion_position[-1]], color=COLORS[1], marker="square", size=9)
        q.add_layout(Span(location=1, dimension="width", line_color=FG, line_dash="dashed"))
        q.add_layout(Span(location=0, dimension="width", line_color=FG, line_dash="dashed"))
        legend(q, [("only [0,1] is permitted; exceeding 1 needs more correction than any allowed suffix supplies", g)])
    return column(p, q)


def saved_views(receipt: Path) -> dict:
    packet = json.loads(receipt.read_text())
    views = {}
    for report in packet["rows"]:
        row = LockedRow(report["n"], report["u"], *report["lower_neighbor"])
        if row.n == 485:
            views["common-last"] = prefix_view(
                row, report["hardest"][0], "Both rows: the same last surviving prefix drops below its proposed minimum"
            )
        upper = next(w for w in report["selected"] if w["reason"] == "upper")
        views[f"corridor-{row.n}"] = prefix_view(
            row,
            upper,
            f"Row {row.n}/{row.u}: the native path exits its completion corridor while still above its start",
        )
    return views
