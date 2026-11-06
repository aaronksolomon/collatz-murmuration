"""Simple Bokeh figures for the integer-closure notebook; no widgets or exports."""

from __future__ import annotations

from fractions import Fraction
from math import log, log1p, log2

import numpy as np
from bokeh.layouts import column, row
from bokeh.models import BoxAnnotation, ColumnDataSource, HoverTool, Label, Legend, LegendItem, Range1d, Span
from bokeh.plotting import figure

from collatz.closure_geometry import (
    NativePath,
    address,
    band_cells,
    bits,
    branch_path,
    cnr4_start,
    cnr5_scale,
    exact_label,
    fragment_envelopes,
    precision,
    prefix_lifts,
    rational_cycle,
    split_integer_pieces,
)
from collatz.cycles import affine_for_parity_vector

BG, FG, GRID = "#111418", "#e6e6e6", "#343a40"
BLUE, ORANGE, GREEN, PURPLE, GOLD = "#56b4e9", "#e69f00", "#009e73", "#cc79a7", "#f0e442"
PALETTE = (BLUE, ORANGE, GREEN, PURPLE, GOLD, "#999999", "#0072b2", "#d55e00", "#bbbbbb")


def panel(title: str, x: str, y: str, width: int = 880, height: int = 300, **kwargs):
    p = figure(title=title, width=width, height=height, tools="pan,wheel_zoom,box_zoom,reset,save", **kwargs)
    p.background_fill_color = p.border_fill_color = BG
    p.outline_line_color = GRID
    p.title.text_color = FG
    p.title.text_font_size = "12px"
    p.title.text_font_style = "normal"
    p.xaxis.axis_label, p.yaxis.axis_label = x, y
    p.axis.axis_label_text_color = p.axis.major_label_text_color = FG
    p.axis.axis_line_color = p.axis.major_tick_line_color = GRID
    p.grid.grid_line_color, p.grid.grid_line_alpha = GRID, 0.35
    p.toolbar.logo = None
    return p


def legend(p, items: list[tuple[str, object]]) -> None:
    lg = Legend(items=[LegendItem(label=label, renderers=[glyph]) for label, glyph in items])
    lg.background_fill_color = BG
    lg.label_text_color = FG
    lg.border_line_color = GRID
    lg.label_text_font_size = "10px"
    lg.orientation = "horizontal"
    lg.click_policy = "hide"
    p.add_layout(lg, "below")


def note(p, x: float, y: float, text: str, color: str = FG) -> None:
    p.add_layout(Label(x=x, y=y, text=text, text_color=color, text_font_size="10px"))


def affine_address_view(word: str):
    if len(word) > 32:
        return scaled_address_view(word)
    aff = affine_for_parity_vector(bits(word))
    profile = rational_cycle(word)
    root = profile[0]
    residue, modulus = address(word)
    starts = [residue + modulus * k for k in range(3) if residue + modulus * k > 0]
    hi = max(float(root) * 1.2, starts[-1] * 1.06)
    x = np.linspace(0, hi, 120)
    slope, offset = aff.coefficient / aff.denominator, aff.offset / aff.denominator
    p = panel("A · One fixed word: affine closure and its native addresses", "entrance X", "endpoint Y")
    diag = p.line(x, x, color=FG, line_dash="dashed", line_width=1.5)
    curve = p.line(x, slope * x + offset, color=BLUE, line_width=2)
    y = [branch_path(word, s)[-1] for s in starts]
    source = ColumnDataSource(
        dict(
            x=list(map(float, starts)),
            y=list(map(float, y)),
            entrance=list(map(str, starts)),
            exact=[str(v) for v in y],
            q_end=[_endpoint_q_label(x, int(v)) for x, v in zip(starts, y)],
        )
    )
    dots = p.scatter("x", "y", source=source, color=ORANGE, marker="square", size=10)
    star = p.scatter([float(root)], [float(root)], marker="diamond", color=PURPLE, size=13)
    p.add_tools(
        HoverTool(
            renderers=[dots],
            tooltips=[("native X (exact)", "@entrance"), ("integer endpoint", "@exact"), ("Q_end", "@q_end")],
        )
    )
    legend(p, [("Y=X", diag), ("prescribed endpoint", curve), ("native lifts", dots), (f"rational root {root}", star)])
    zoom = panel(
        "Closure zoom · Integer ticks are not all native addresses", "X near the fixed point", "Y − X", height=235
    )
    lo, hi = max(0, float(root) - 4), float(root) + 4
    xx = np.linspace(lo, hi, 90)
    zline = zoom.line(xx, (slope - 1) * xx + offset, color=BLUE, line_width=2)
    zoom.add_layout(Span(location=0, dimension="width", line_color=FG, line_dash="dashed"))
    ints = list(range(int(lo), int(hi) + 1))
    zoom.scatter(ints, [(slope - 1) * i + offset for i in ints], color=FG, fill_alpha=0, size=8)
    zoom.scatter([float(root)], [0], marker="diamond", color=PURPLE, size=12)
    eligible = [i for i in ints if i > 0 and i % modulus == residue]
    zoom.scatter(eligible, [(slope - 1) * i + offset for i in eligible], marker="square", color=ORANGE, size=10)
    legend(zoom, [(f"native condition: X = {residue} mod {modulus}", zline)])
    return column(p, zoom)


def scaled_address_view(word: str):
    """Separate modulus-scale addresses from unit-scale root geometry."""
    aff = affine_for_parity_vector(bits(word))
    root = rational_cycle(word)[0]
    residue, modulus = address(word)
    first = residue or modulus
    starts = [first + j * modulus for j in range(3)]
    ends = [branch_path(word, x)[-1] for x in starts]
    slope = Fraction(aff.coefficient, aff.denominator)
    p = panel(
        f"{len(word)} bits · Native addresses on the modulus scale",
        "entrance X / 2ⁿ",
        "endpoint Y / 2ⁿ",
        width=440,
    )
    xx = np.linspace(0, float(Fraction(starts[-1], modulus)) * 1.08, 100)
    diag = p.line(xx, xx, color=FG, line_dash="dashed")
    line = p.line(xx, float(slope) * xx + float(Fraction(aff.offset, modulus**2)), color=BLUE, line_width=2)
    source = ColumnDataSource(
        dict(
            x=[float(Fraction(x, modulus)) for x in starts],
            y=[float(y / modulus) for y in ends],
            start=list(map(str, starts)),
            end=list(map(str, ends)),
            q_end=[_endpoint_q_label(x, int(y)) for x, y in zip(starts, ends)],
        )
    )
    dots = p.scatter("x", "y", source=source, marker="square", size=10, color=ORANGE)
    p.scatter([float(root / modulus)], [float(root / modulus)], marker="diamond", color=PURPLE, size=12)
    p.add_tools(
        HoverTool(
            renderers=[dots],
            tooltips=[("native start, exact", "@start"), ("endpoint, exact", "@end"), ("Q_end", "@q_end")],
        )
    )
    legend(p, [("Y=X", diag), ("endpoint line", line), ("native lifts", dots)])
    note(
        p,
        0.08,
        float(slope) * float(Fraction(starts[-1], modulus)) * 0.85,
        "Rational root is near the origin at this scale",
    )

    base = root.numerator // root.denominator
    root_offset = root - base
    q = panel("Unit-scale zoom around the SAME rational root", "X − floor(X*)", "endpoint error Y−X", width=440)
    offsets = list(range(-3, 6))
    residuals = [(slope - 1) * (Fraction(t) - root_offset) for t in offsets]
    line = q.line(offsets, list(map(float, residuals)), color=BLUE, line_width=2)
    nearby = ColumnDataSource(
        dict(
            x=offsets,
            y=list(map(float, residuals)),
            start=[str(base + t) for t in offsets],
            error=list(map(str, residuals)),
        )
    )
    ints = q.scatter("x", "y", source=nearby, size=8, line_color=FG, fill_alpha=0)
    q.add_tools(
        HoverTool(renderers=[ints], tooltips=[("integer start", "@start"), ("prescribed error, exact", "@error")])
    )
    root_dot = q.scatter([float(root_offset)], [0], marker="diamond", color=PURPLE, size=12)
    q.add_layout(Span(location=0, dimension="width", line_color=FG, line_dash="dashed"))
    eligible = [i for i in offsets if base + i > 0 and (base + i) % modulus == residue]
    q.scatter(
        eligible, [float((slope - 1) * (i - root_offset)) for i in eligible], marker="square", color=ORANGE, size=10
    )
    legend(q, [("ordinary integer starts", ints), ("rational root", root_dot)])
    return row(p, q)


def _endpoint_q_label(start: int, endpoint: int) -> str:
    if start == endpoint:
        return "EXACT RETURN (outside finite Q)"
    if start <= 1:
        return "Q requires X>1"
    return f"{precision(start, abs(endpoint - start))[1]:.6f}"


def endpoint_precision_view(words: tuple[str, ...]):
    """Q at the chosen word endpoint, for the same three native lifts per word."""
    p = panel(
        "Endpoint precision · The same normalization as Q*, at one chosen time",
        "starting scale B = log₂ X",
        "normalized endpoint precision Q_end",
        width=880,
        height=310,
    )
    q = panel(
        "Precision in bits · Q_end is the slope P_end / B",
        "starting scale B = log₂ X",
        "endpoint precision P_end, bits",
        width=880,
        height=310,
    )
    entries, bit_entries, all_b, all_p, all_q = [], [], [], [], []
    exact, outside = 0, 0
    for i, word in enumerate(words):
        residue, modulus = address(word)
        first = residue or modulus
        records = []
        for j in range(3):
            x = first + j * modulus
            y = branch_path(word, x)[-1]
            error = abs(int(y) - x)
            if error == 0:
                exact += 1
                continue
            if x <= 1:
                outside += 1
                continue
            bits_kept, quality = precision(x, error)
            records.append((log2(x), bits_kept, quality, str(x), str(y), str(error)))
        if not records:
            continue
        source = ColumnDataSource(dict(zip(("B", "P", "Q", "start", "end", "error"), map(list, zip(*records)))))
        color = PALETTE[i % len(PALETTE)]
        marker = ("circle", "diamond", "square")[i % 3]
        dots = p.scatter("B", "Q", source=source, color=color, marker=marker, size=11)
        bit_dots = q.scatter("B", "P", source=source, color=color, marker=marker, size=11)
        for plot, glyph in ((p, dots), (q, bit_dots)):
            plot.add_tools(
                HoverTool(
                    renderers=[glyph],
                    tooltips=[
                        ("exact start", "@start"),
                        ("exact endpoint", "@end"),
                        ("exact error", "@error"),
                        ("start scale, bits", "@B{0.000}"),
                        ("precision, bits", "@P{0.000}"),
                        ("Q_end", "@Q{0.000000}"),
                    ],
                )
            )
        label = f"{len(word)} bits / {word.count('1')} odd steps: 3 native lifts"
        entries.append((label, dots))
        bit_entries.append((label, bit_dots))
        all_b.extend(source.data["B"])
        all_p.extend(source.data["P"])
        all_q.extend(source.data["Q"])
    xmax = max(all_b, default=1) * 1.08
    p.x_range = q.x_range = Range1d(0, xmax)
    p.y_range = Range1d(min([0, *all_q]) - 0.05, max([1, *all_q]) + 0.08)
    p.add_layout(Span(location=1, dimension="width", line_color=FG, line_dash="dashed"))
    note(p, xmax * 0.03, 1.015, "Q_end = 1: error of one integer unit; exact return is a separate case")
    legend(p, entries)
    ymax = max([5, *all_p]) * 1.25
    q.y_range = Range1d(min([0, *all_p]) - 0.1, ymax)
    for slope, dash, color in ((1.0, "dashed", FG), (0.1, "dotted", PURPLE), (0.01, "dotdash", GREEN)):
        end = min(xmax, ymax / slope)
        q.line([0, end], [0, slope * end], color=color, line_dash=dash)
        note(q, end * 0.77, slope * end * 0.82, f"Q_end={slope:g}", color=color)
    legend(q, bit_entries)
    if exact or outside:
        note(p, xmax * 0.03, 0.86, f"Not assigned finite Q: {exact} exact returns; {outside} starts ≤1")
    return column(p, q)


def prefix_address_view(word: str):
    """Nested prefix admission beside a full native path and its rational control."""
    reference = rational_cycle(word)
    root = reference[0]
    starts = prefix_lifts(word)
    errors = [abs(x - root) for x in starts]
    if any(e == 0 for e in errors):
        raise ValueError("Use a nonintegral rational root for the admission-distance illustration.")
    source = ColumnDataSource(
        dict(
            k=list(range(1, len(word) + 1)),
            distance=[log2(e.numerator) - log2(e.denominator) for e in errors],
            start=list(map(str, starts)),
            error=list(map(str, errors)),
        )
    )
    p = panel(
        "Requiring longer prefixes pushes admitted starts away",
        "number of prescribed bits k",
        "log₂ distance to the full-word root",
        width=440,
        height=320,
    )
    line = p.step("k", "distance", source=source, mode="after", color=ORANGE, line_width=2)
    dots = p.scatter("k", "distance", source=source, color=ORANGE, size=4)
    p.add_tools(
        HoverTool(
            renderers=[dots],
            tooltips=[("depth", "@k"), ("closest admitted start", "@start"), ("distance, exact", "@error")],
        )
    )
    legend(p, [("one fixed rational target; nested native classes", line)])

    native = branch_path(word, starts[-1])
    phases = list(range(len(word) + 1))
    q = panel(
        "The same 100-step grammar at very different heights"
        if len(word) == 100
        else "Same grammar, different heights",
        "physical phase j",
        "numerical height log₂(state)",
        width=440,
        height=320,
    )
    source = ColumnDataSource(
        dict(
            j=phases,
            native=[log2(x.numerator) - log2(x.denominator) for x in native],
            rational=[log2(x.numerator) - log2(x.denominator) for x in reference],
            n_exact=list(map(str, native)),
            r_exact=list(map(str, reference)),
        )
    )
    a = q.line("j", "native", source=source, color=ORANGE, line_width=2)
    b = q.line("j", "rational", source=source, color=PURPLE, line_dash="dashed", line_width=2)
    q.scatter(
        [0, len(word)],
        [float(source.data["native"][0]), float(source.data["native"][-1])],
        color=ORANGE,
        marker="square",
        size=8,
    )
    q.add_tools(
        HoverTool(
            renderers=[a, b], tooltips=[("phase", "@j"), ("native state", "@n_exact"), ("rational state", "@r_exact")]
        )
    )
    legend(q, [("native integer path", a), ("rational closed profile", b)])
    return row(p, q)


def path_view(path: NativePath, label: str = "native integer path", view_steps: int = 80):
    values = path.values[: view_steps + 1]
    js = list(range(len(values)))
    start = path.values[0]
    logs = [log2(x) for x in values]
    a, delta, corr, correction = 0, [0.0], [0.0], 0.0
    for j, x in enumerate(values[:-1]):
        a += x % 2
        correction += log1p(1 / (3 * x)) if x % 2 else 0
        delta.append((j + 1) * log(2) - a * log(3))
        corr.append(correction)
    source = ColumnDataSource(
        dict(
            j=js,
            height=logs,
            value=[exact_label(x) for x in values],
            delta=delta,
            corr=corr,
            ratio=[log(x) - log(start) for x in values],
        )
    )
    p = panel(f"B · {label} — first {len(values) - 1} transitions", "shortcut time j", "numerical height log₂(xⱼ)")
    line = p.line("j", "height", source=source, color=BLUE, line_width=2)
    dots = p.scatter("j", "height", source=source, color=BLUE, size=5)
    p.add_layout(Span(location=log2(start), dimension="width", line_color=FG, line_dash="dashed"))
    closest, error = path.closest
    marks = [("native states", line)]
    if closest < len(values):
        glyph = p.scatter([closest], [logs[closest]], marker="diamond", color=ORANGE, size=13)
        scope = "all-time closest" if path.exhausted else "window closest"
        marks.append((f"{scope}; E={exact_label(error)}", glyph))
    first = next((j for j in range(1, len(values)) if values[j] < start), None)
    if first is not None:
        glyph = p.scatter([first], [logs[first]], marker="triangle", color=PURPLE, size=11)
        marks.append(("first numerical descent", glyph))
    p.add_tools(HoverTool(renderers=[dots], tooltips=[("j", "@j"), ("state; huge values summarized", "@value")]))
    legend(p, marks)
    q = panel(
        "Same path · Return requires correction S to match detuning δ",
        "shortcut time j",
        "natural logarithmic units",
        height=270,
        x_range=p.x_range,
    )
    d = q.line("j", "delta", source=source, color=PURPLE, line_dash="dashed", line_width=2)
    s = q.line("j", "corr", source=source, color=GREEN, line_width=2)
    r = q.line("j", "ratio", source=source, color=ORANGE, line_width=2)
    q.add_layout(Span(location=0, dimension="width", line_color=FG, line_alpha=0.4))
    legend(q, [("δ = j ln2 − a ln3", d), ("S: accumulated odd-source correction", s), ("S−δ = ln(xⱼ/X)", r)])
    return column(p, q)


def word_coordinates_view(word: str):
    w = bits(word)
    n, u = len(w), sum(w)
    cumulative = np.cumsum([0, *w]).tolist()
    walk = [u * j - n * cumulative[j] for j in range(n)]
    cut = max(range(n), key=lambda j: walk[j])
    rotated = word[cut:] + word[:cut]
    profile = rational_cycle(rotated)
    pos = [j for j, bit in enumerate(rotated) if bit == "1"]
    reference = [n * j // u for j in range(u)]
    advancement = [b - p for b, p in zip(reference, pos)]
    source = ColumnDataSource(
        dict(
            odd=list(range(u)),
            p=pos,
            b=reference,
            d=advancement,
            rank=[u - (n * j % u) for j in range(u)],
            value=[str(profile[p]) for p in pos],
        )
    )
    p = panel(
        "Symbolic height · Canonical positions beneath their reference",
        "odd index j",
        "physical bit position",
        width=440,
    )
    actual = p.line("odd", "p", source=source, color=BLUE, line_width=2)
    ref = p.line("odd", "b", source=source, color=FG, line_dash="dashed")
    p.segment("odd", "p", "odd", "b", source=source, color=ORANGE, line_width=4)
    p.scatter("odd", "p", source=source, color=BLUE, size=8)
    legend(p, [("actual pⱼ", actual), ("reference floor(nj/u)", ref)])
    q = panel("The SAME odd states in canonical-rank order", "rank s(j)", "advancement bⱼ − pⱼ", width=440)
    dots = q.scatter("rank", "d", source=source, marker="diamond", size=11, color=ORANGE)
    q.add_tools(
        HoverTool(renderers=[dots], tooltips=[("odd index", "@odd"), ("rational state", "@value"), ("advance", "@d")])
    )
    legend(q, [("rational reference profile, not integer cycle", dots)])
    return row(p, q)


def band_view(minimum: int, depth: int):
    cells = band_cells(minimum, depth)
    x = np.linspace(1, 2, 250, endpoint=False)
    threshold = (4 * minimum - 1) / (3 * minimum)
    y = np.where(x < threshold, (3 * x + 1 / minimum) / 2, (3 * x + 1 / minimum) / 4)
    p = panel(f"C · Forced internal band map, m={minimum}", "x/m", "Fₘ(x)/m", width=440)
    low = x < threshold
    p.line(x[low], y[low], color=BLUE, line_width=3)
    p.line(x[~low], y[~low], color=ORANGE, line_width=3)
    p.line([1, 2], [1, 2], color=FG, line_dash="dashed")
    note(p, 1.04, 1.05, "+1 retained; image gap = 1/4")
    q = panel(
        f"Depth {depth}: {len(cells)} source cells share one image band",
        "numerical value / m",
        "source → image",
        width=440,
        y_range=Range1d(-0.3, 1.3),
    )
    q.yaxis.ticker = [0, 1]
    q.yaxis.major_label_overrides = {0: "source", 1: "image"}
    for i, cell in enumerate(cells):
        color = PALETTE[i % len(PALETTE)]
        lo, hi = cell.image
        q.line([float(cell.lo / minimum), float(cell.hi / minimum)], [0, 0], color=color, line_width=7)
        q.line([float(lo / minimum), float(hi / minimum)], [1, 1], color=color, line_width=7)
        xs = cell.eligible()
        # Illustrative finite dots only; capacities use every eligible source.
        shown = xs[:80]
        ys = [cell.scale * v + cell.offset for v in shown]
        q.segment(
            [v / minimum for v in shown],
            [0] * len(shown),
            [float(v / minimum) for v in ys],
            [1] * len(shown),
            color=color,
            line_alpha=0.35,
        )
        q.scatter([v / minimum for v in shown], [0] * len(shown), color=color, size=5)
    note(q, 1.01, 1.14, "Dots are eligible integers, NOT cycle visits")
    gap = panel(
        "Image-gap zoom · Ordinary units reveal what normalization hides",
        "image value − 3m/2",
        "",
        height=180,
        x_range=Range1d(-0.5, 1.25),
        y_range=Range1d(0.5, 1.5),
    )
    gap.yaxis.visible = False
    gap.ygrid.visible = False
    gap.add_layout(BoxAnnotation(left=0.25, right=0.5, fill_color=FG, fill_alpha=0.12))
    gap.line([-0.5, 0.25], [1, 1], color=ORANGE, line_width=6)
    gap.scatter([0.25], [1], size=10, fill_color=BG, line_color=ORANGE, line_width=2)
    blue_end = min(1.25, minimum / 2)
    gap.line([0.5, blue_end], [1, 1], color=BLUE, line_width=6)
    gap.scatter([0.5], [1], size=10, color=BLUE)
    if blue_end < 1.25:
        gap.scatter([blue_end], [1], size=10, fill_color=BG, line_color=BLUE, line_width=2)
    note(gap, -0.45, 1.2, "(3x+1)/4 image")
    note(gap, 0.60, 1.2, "(3x+1)/2 image")
    note(gap, 0.27, 0.68, "gap 1/4")
    return column(row(p, q), gap)


def rank_view(canonical: int = 915263):
    if canonical < 914000 or canonical > 933143:
        raise ValueError("Use the licensed high-root range 914000<=c<=933143.")
    ranks = np.arange(1, 6598)
    ratio = 2.0 ** (-ranks / 6597) * (canonical + 2203) / (canonical - 952)
    p = panel(
        "High clean states fit only near the canonical seam",
        "canonical rank s",
        "clean upper / required high threshold",
        width=440,
    )
    line = p.line(ranks, ratio, color=BLUE, line_width=2)
    p.add_layout(Span(location=1, dimension="width", line_color=FG, line_dash="dashed"))
    p.add_layout(BoxAnnotation(left=1, right=32, fill_color=ORANGE, fill_alpha=0.25))
    legend(p, [("threshold ratio; c≥914000 guard", line)])
    q = panel(
        "The remaining visits pay canonical advancement",
        "rank s",
        "defect lower bound per advanced slot",
        width=440,
    )
    price = 1 / 12 + np.log(2) * ranks / (12 * 6597)
    curve = q.line(ranks, price, color=PURPLE, line_width=2)
    q.add_layout(BoxAnnotation(left=33, right=889, fill_color=PURPLE, fill_alpha=0.2))
    legend(q, [("shading: cheapest 857 ranks (envelope only)", curve)])
    return row(p, q)


def fragment_view():
    plots = []
    for a, b in [(18, 12), (19, 11), (19, 12)]:
        ua, ub, error = fragment_envelopes(a, b)
        dx, dy = float(ua - 5476), float(ub - 4980)
        p = panel(
            f"D · {a + b} pieces: a={a}, b={b}",
            "A length − 5476",
            "B length − 4980",
            width=293,
            height=320,
            x_range=Range1d(-260, 260),
            y_range=Range1d(-260, 260),
        )
        p.add_layout(BoxAnnotation(right=dx, top=dy, fill_color=BLUE, fill_alpha=0.18))
        demand = p.line([-error, error], [error, -error], color=ORANGE, line_width=4)
        p.add_layout(Span(location=dx, dimension="height", line_color=BLUE, line_dash="dashed"))
        p.add_layout(Span(location=dy, dimension="width", line_color=BLUE, line_dash="dashed"))
        if a + b == 31:
            p.scatter([0], [0], marker="circle", color=FG, fill_alpha=0, size=14, line_width=2)
        note(p, -240, 210, f"A cap offset {dx:.1f}")
        note(p, -240, 175, f"B cap offset {dy:.1f}")
        legend(p, [("orange: linked length demand", demand)])
        plots.append(p)
    return row(*plots)


def seams_view(word: str, cut: int):
    reference = rational_cycle(word)
    pieces = split_integer_pieces(word, cut)
    p = panel("E · Two native integer pieces; exact seam still unpaid", "physical phase", "numerical value", width=530)
    ref = p.line(list(range(len(reference))), list(map(float, reference)), color=FG, line_dash="dashed", line_width=2)
    items = [("rational closed reference", ref)]
    for i, (start, piece) in enumerate(zip([0, cut], pieces)):
        phases = list(range(start, start + len(piece)))
        line = p.line(phases, list(map(float, piece)), color=PALETTE[i], line_width=3)
        p.scatter(phases, list(map(float, piece)), color=PALETTE[i], size=6)
        items.append((f"native integer piece {i + 1}", line))
    legend(p, items)
    q = panel("A paid seam lies on the diagonal", "actual piece endpoint", "next assigned entrance", width=350)
    endpoints = [pieces[0][-1], pieces[1][-1]]
    entrances = [pieces[1][0], pieces[0][0]]
    hi = max(map(float, endpoints + entrances)) * 1.15
    q.line([0, hi], [0, hi], color=FG, line_dash="dashed")
    for i, (x, y) in enumerate(zip(endpoints, entrances)):
        q.scatter([float(x)], [float(y)], color=PALETTE[i], marker="diamond", size=13)
        note(q, float(x) - hi * 0.15, float(y) + hi * 0.04, f"residual {y - x}")
    return row(p, q)


def relation_view():
    p = panel("FR lens · Native source and image are correlated", "integer source x", "endpoint T₁₁(x)", width=440)
    xs = list(range(3, 64, 4))
    ys = [(9 * x + 5) // 4 for x in xs]
    p.add_layout(BoxAnnotation(left=xs[0], right=xs[-1], bottom=ys[0], top=ys[-1], fill_color=PURPLE, fill_alpha=0.12))
    line = p.line(xs, ys, color=BLUE, line_width=2)
    dots = p.scatter(xs, ys, color=BLUE, marker="square", size=7)
    legend(p, [("exact two-odd-step pairs", line), ("box is the independent relaxation", dots)])
    q = panel(
        "CR lens · Convex agreement can lose discrete support",
        "first projected coordinate",
        "second projected coordinate",
        width=440,
    )
    vertices = [(0, 0), (4, 0), (4, 3), (0, 3)]
    q.patch([0, 4, 4, 0], [0, 0, 3, 3], fill_color=PURPLE, fill_alpha=0.12, line_color=PURPLE)
    points = q.scatter(*zip(*vertices), color=BLUE, size=10)
    q.line([2, 2], [-0.3, 3.3], color=ORANGE, line_dash="dashed", line_width=2)
    q.scatter([2], [1.5], marker="circle", size=13, fill_alpha=0, line_color=ORANGE, line_width=2)
    note(q, 0.15, 2.65, "Schematic support, not a CR17 fixture")
    legend(q, [("discrete supports; slice has only convex points", points)])
    return row(p, q)


def precision_view(path: NativePath):
    start = path.values[0]
    if start <= 2:
        raise ValueError("The precision scene uses X>2.")
    errors = [abs(x - start) for x in path.values[1:]]
    best, records, times = errors[0], [], []
    for j, error in enumerate(errors, 1):
        if j == 1 or error < best:
            times.append(j)
            records.append(error)
            best = error
    p = panel(
        "F · Every improvement in the observed closest return", "shortcut time", "normalized precision Q", width=440
    )
    valid = [(t, e) for t, e in zip(times, records) if e > 0]
    ps = [precision(start, e)[1] for _, e in valid]
    line_times, line_values = [t for t, _ in valid], list(ps)
    if valid and records[-1] > 0 and line_times[-1] < len(errors):
        line_times.append(len(errors))
        line_values.append(ps[-1])
    line = p.step(line_times, line_values, mode="after", color=BLUE, line_width=2)
    p.scatter([t for t, _ in valid], ps, color=ORANGE, marker="diamond", size=9)
    if 0 in records:
        note(p, times[-1], 0, "EXACT RETURN (not a finite Q)")
    scope = "all future exhausted by repeat" if path.exhausted else "finite horizon; Q* may be higher"
    legend(p, [(scope, line)])
    q = panel(
        "One certified family: precision stays near 3 bits",
        "start size B = log₂ X",
        "precision P = log₂(X/E*)",
        width=440,
        x_axis_type="log",
    )
    starts = [cnr4_start(r) for r in range(2, 9)]
    bs = [log2(x) for x in starts]
    pp = [precision(x, (x + 7) // 8)[0] for x in starts]
    curve = q.line(bs, pp, color=GREEN, line_width=2)
    q.scatter(bs, pp, color=GREEN, size=7)
    q.add_layout(Span(location=3, dimension="width", line_color=FG, line_dash="dashed"))
    legend(q, [("CNR4: E*=(X+7)/8; Q*=P/B→0", curve)])
    return row(p, q)


def precision_scale_view(pairs: tuple[tuple[int, int], ...]):
    rows = [cnr5_scale(a, r) for a, r in pairs]
    bs = [r["B"] for r in rows]
    pp = [r["P"] for r in rows]
    top = max(bs) * 3
    p = panel(
        "Changing-word CNR5: more precision, far greater start size",
        "B = log₂ X (logarithmic axis)",
        "P = log₂(X/E*) (logarithmic axis)",
        x_axis_type="log",
        y_axis_type="log",
        height=370,
    )
    p.x_range = Range1d(1, top)
    p.y_range = Range1d(1, top)
    xs = np.geomspace(1, top, 120)
    d = p.line(xs, xs, color=FG, line_dash="dashed")
    tenth = p.line(xs, 0.1 * xs, color=PURPLE, line_dash="dotted")
    source = ColumnDataSource(
        dict(
            B=bs,
            P=pp,
            r=[r["r"] for r in rows],
            Q=[f"{r['Q']:.3e}" for r in rows],
            upper=[f"{r['family_upper']:.3e}" for r in rows],
        )
    )
    curve = p.line("B", "P", source=source, color=ORANGE, line_width=2)
    dots = p.scatter("B", "P", source=source, color=ORANGE, marker="diamond", size=10)
    p.add_tools(
        HoverTool(
            renderers=[dots], tooltips=[("r", "@r"), ("Q* approx", "@Q"), ("source-bound display (approx B)", "@upper")]
        )
    )
    legend(
        p, [("Q=1: unit integer error", d), ("Q=0.1", tenth), ("CNR5 family only; analytic scale coordinates", curve)]
    )
    zoom = panel(
        "Precision zoom · The orange points DO improve, on a very different scale",
        "B = log₂ X (logarithmic axis, same as above)",
        "precision P, in bits (linear axis)",
        x_axis_type="log",
        x_range=p.x_range,
        y_range=Range1d(0, max(pp) * 1.25),
        height=250,
    )
    zoom.line("B", "P", source=source, color=ORANGE, line_width=2)
    dots = zoom.scatter("B", "P", source=source, color=ORANGE, marker="diamond", size=10)
    zoom.add_tools(HoverTool(renderers=[dots], tooltips=[("r", "@r"), ("P approx, bits", "@P"), ("Q* approx", "@Q")]))
    return column(p, zoom)


def basin_view(basin_floor: int | None):
    lo, hi = 4255, 915263
    p = panel(
        "SR numerical roots · A narrow root band is not a peak bound",
        "global numerical minimum m",
        "canonical root c",
        height=330,
    )
    p.patch([lo, hi, hi - 936, lo], [lo, hi, hi, lo + 936], fill_color=BLUE, line_color=BLUE, fill_alpha=0.4)
    p.line([lo, hi], [lo, hi], color=FG, line_dash="dashed")
    if basin_floor is not None:
        if basin_floor < 1:
            raise ValueError("Use a positive hypothetical basin floor, or None.")
        p.add_layout(BoxAnnotation(right=basin_floor, fill_color=PURPLE, fill_alpha=0.2))
        note(p, lo, hi * 0.88, f"CONDITIONAL overlay: all x ≤ {basin_floor} converge")
    else:
        note(p, lo, hi * 0.88, "No basin imported (default SR hypothetical)")
    q = panel("Zoom: native root spacing inside the band", "m", "c−m", width=440, height=260)
    mm = [70003 + 4 * k for k in range(12) if (70003 + 4 * k) % 3]
    # These are necessary residue/gap candidates, never asserted cycles.
    xx = []
    yy = []
    for m in mm:
        for gap in range(0, 45, 4):
            if (m + gap) % 12 in (7, 11):
                xx.append(m)
                yy.append(gap)
    dots = q.scatter(xx, yy, color=BLUE, size=6)
    legend(q, [("residue candidates only; attachment unpaid", dots)])
    r = panel("No theorem here caps the peak", "phase (schematic)", "numerical height / minimum", width=440, height=260)
    r.line([0, 1, 2], [1, 4, 1.2], color=FG, line_dash="dashed")
    r.line([0, 1, 2], [1, 9, 1.2], color=PURPLE, line_dash="dotted")
    note(r, 0.05, 8, "Schematic excursions; no claimed native paths")
    return column(p, row(q, r))
