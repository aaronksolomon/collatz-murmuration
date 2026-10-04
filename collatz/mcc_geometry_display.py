"""Geometry-first MCC views; exact states reuse the existing arithmetic model.

Rendering imports are lazy. The standalone callbacks handle only the supplied
finite parent, with no ideal enumeration, sampling, or research collection.
"""

from __future__ import annotations

from typing import Any

from collatz.mcc import Ideal, Row, ideal_from_gaps


def geometry_examples() -> tuple[tuple[str, Ideal], ...]:
    """Three fixed teaching examples, not a population of cycle candidates."""
    small = Row(9, 5)
    control = Row(13, 8)
    large = Row(27, 17)
    return (
        ("Six cells · (9,5)", Ideal(small, small.U[:-1] + (0,))),
        ("OAC-R24 · (13,8)", Ideal(control, (0, 0, 1, 1, 2, 2, 2, 3, 0))),
        ("72 cells · (27,17)", Ideal(large, large.U[:-1] + (0,))),
    )


def selection_ideal(parent: Ideal, gaps: list[int], *, remove: bool) -> Ideal:
    """Build the generated lower ideal or delete the generated upper filter."""
    cells = {cell.gap: cell for cell in parent.cells}
    if any(gap not in cells for gap in gaps):
        raise ValueError("Select cells inside the supplied parent")
    seeds = [cells[gap] for gap in gaps]
    if remove:
        kept = [c.gap for c in parent.cells if not any(c.a <= s.a and c.b <= s.b for s in seeds)]
    else:
        kept = [c.gap for c in parent.cells if any(c.a >= s.a and c.b >= s.b for s in seeds)]
    return ideal_from_gaps(parent.row, kept)


_UPDATE = """
const parentWord = parentState.data.word[0];
const parentL = parentState.data.heights[0];
const parentMass = parentState.data.mass[0];
const d = cells.data;
const selected = cells.selected.indices.filter(i => d.inside[i]);
if (selected.length !== cells.selected.indices.length) {
    cells.selected.indices = selected;
    return;
}
const remove = mode.active === 1;
const kept = d.a.map((a, i) => {
    if (!d.inside[i]) return false;
    const reached = selected.some(j => remove
        ? a <= d.a[j] && d.b[i] <= d.b[j]
        : a >= d.a[j] && d.b[i] >= d.b[j]);
    return remove ? !reached : reached;
});
const heights = Array(u + 1).fill(0);
let resultMass = 0n;
for (let i = 0; i < kept.length; ++i) {
    if (kept[i]) {
        heights[d.t[i]] = Math.max(heights[d.t[i]], d.h[i]);
        resultMass += BigInt(d.mass[i]);
    }
    d.color[i] = !d.inside[i] ? outside : kept[i] ? retained : remove ? removed : outside;
    d.ink[i] = d.inside[i] && (kept[i] || remove) ? dark : light;
    d.status[i] = !d.inside[i] ? "outside parent"
        : kept[i] ? "in result" : remove ? "removed filter" : "not yet included";
    d.label[i] = labels.value === "Coordinates" ? `(${d.a[i]},${d.b[i]})` : d.mass[i];
}
cells.change.emit();
let word = "";
let rho = 0n;
for (let t = 0; t < u; ++t) {
    word += "1" + "0".repeat(U[t+1] - U[t] + heights[t] - heights[t+1]);
    rho += (2n ** BigInt(t + U[t] - heights[t])) * (3n ** BigInt(u - 1 - t));
}
const chosenA = new Set(selected.map(i => d.a[i]));
const chosenB = new Set(selected.map(i => d.b[i]));
const words = [reference, parentWord, word];
const wd = {x: [], y: [], bit: [], color: [], ink: [], symbol: [], position: [], row: []};
words.forEach((w, row) => {
    let zeros = 0, ones = 0;
    [...w].forEach((bit, x) => {
        if (bit === "0") ++zeros; else ++ones;
        const b = u - ones + 1;
        const highlight = row === 0 && (bit === "0" ? chosenA.has(zeros) : chosenB.has(b));
        wd.x.push(x); wd.y.push(2-row); wd.bit.push(bit);
        wd.color.push(highlight ? removed : bit === "1" ? retained : outside);
        wd.ink.push(highlight || bit === "1" ? dark : light);
        wd.symbol.push(bit === "0" ? `zero ${zeros} from left` : `one ${b} from right`);
        wd.position.push(x); wd.row.push(["Reference", "Parent", "Result"][row]);
    });
});
bits.data = wd;
bridge.data = {t: Array.from({length:u+1}, (_,i)=>i), result: heights, parent: parentL};
const delta = BigInt(parentMass) - resultMass;
const determinant = BigInt(D);
const phase = rho % determinant;
const proper = kept.some(Boolean) && delta > 0n;
const neutrality = !remove ? "" : delta === 0n ? "No removal selected."
    : !proper ? "Whole parent removed; this is not a proper descent witness."
    : delta % determinant === 0n ? "Proper neutral filter: parent and result have the same phase."
    : "Proper nonneutral filter.";
summary.text = `<b>Result mass:</b> ${resultMass} · <b>ρ:</b> ${rho} · <b>ρ mod D:</b> ${phase}`
    + `<br><b>Removed from parent:</b> ${delta} · <b>removed mass mod D:</b> ${delta % determinant}`
    + `<br>${neutrality} ${phase === 0n ? "Result has an integer root." : "Result has a noninteger rational root."}`;
const chosen = selected.map(i => `(${d.a[i]},${d.b[i]})`).join(", ") || "none";
detail.text = `<b>Selected cells:</b> ${chosen}. `
    + (remove ? "Orange cells are the required upper filter; blue cells remain."
              : "Blue cells are the required lower ideal; gray cells are not included.");
scope.text = `<b>Starting parent word:</b> <code>${parentWord}</code>`
    + `<br><b>(n,u,z)=(${reference.length},${u},${reference.length-u}) · D=${D}</b>`
    + ` · ${d.inside.filter(Boolean).length} parent cells / ${d.a.length} ambient cells`
    + ` · parent mass ${parentMass} · parent ρ mod D = ${parentState.data.phase[0]}.`
    + `<br>Both modes operate inside this parent. Gray cells outside it are unavailable; `
    + `choose a larger parent to use them.`;
"""


_SET_PARENT = r"""
let word = action === "preset" ? presets.value : action === "result"
    ? bits.data.bit.filter((v,i)=>bits.data.y[i]===0).join("") : entry.value.replace(/\s/g, "");
if (action === "preset" && !word) return;
if (!/^[01]+$/.test(word) || word.length !== n || [...word].filter(b=>b==="1").length !== u) {
    error.text = `<b>Parent unchanged:</b> enter ${n} bits containing exactly ${u} ones.`;
    return;
}
const positions = [...word].flatMap((bit,i)=>bit === "1" ? [i] : []);
const L = positions.map((p,t)=>t+U[t]-p).concat([0]);
if (L[0] !== 0 || L.some((h,t)=>h<0 || h>U[t])) {
    error.text = "<b>Parent unchanged:</b> this rotation is outside the displayed bridge normalization. "
        + "Start with 1 and place each one no later than the corresponding reference one; try another rotation.";
    return;
}
let mass = 0n, rho = 0n;
cells.data.inside = cells.data.t.map((t,i)=>cells.data.h[i] <= L[t]);
cells.data.inside.forEach((inside,i)=> { if (inside) mass += BigInt(cells.data.mass[i]); });
for (let t=0;t<u;++t) rho += (2n**BigInt(positions[t]))*(3n**BigInt(u-1-t));
entry.value = word;
error.text = "";
cells.selected.indices = [];
parentState.data = {word:[word], heights:[L], mass:[mass.toString()], phase:[(rho % BigInt(D)).toString()]};
presets.value = "";
"""


def build_geometry_view(parent: Ideal) -> Any:
    """Linked cell, word and bridge views with browser-local exact arithmetic."""
    from bokeh.layouts import column, row
    from bokeh.models import (
        Arrow,
        Button,
        ColumnDataSource,
        CustomJS,
        Div,
        FixedTicker,
        HoverTool,
        RadioButtonGroup,
        Select,
        TapTool,
        TextInput,
        VeeHead,
    )
    from bokeh.plotting import figure

    from collatz.mcc_plots import BACKGROUND, FOREGROUND, GRID, MUTED, REMOVED, RETAINED

    r = parent.row
    reference = Ideal(r, (0,) * (r.u + 1))
    full = Ideal(r, r.U[:-1] + (0,))
    parent_state = ColumnDataSource(
        dict(word=[parent.word], heights=[list(parent.L)], mass=[str(parent.mass)], phase=[str(parent.phase)]),
        name=f"parent-{r.n}-{r.u}",
    )
    entry = TextInput(
        title="Starting parent word · editable",
        value=parent.word,
        name=f"parent-entry-{r.n}-{r.u}",
        sizing_mode="stretch_width",
    )
    apply_parent = Button(label="Apply word", width=110, name=f"parent-apply-{r.n}-{r.u}")
    options = [("", "Choose a parent…"), (parent.word, "Restore starting preset")]
    if full.word != parent.word:
        options.append((full.word, "Full ambient parent · all cells"))
    options.append((reference.word, "Reference word · empty ideal"))
    presets = Select(title="Parent presets", value="", options=options, width=260, name=f"parent-presets-{r.n}-{r.u}")
    use_result = Button(label="Use result as starting parent", width=230, name=f"parent-result-{r.n}-{r.u}")
    error = Div(text="", name=f"parent-error-{r.n}-{r.u}")
    cell_list = r.cells
    data: dict[str, list[Any]] = {
        key: [] for key in ("a", "b", "t", "h", "mass", "inside", "color", "ink", "status", "label", "crossing")
    }
    for c in cell_list:
        inside = c.gap in parent.gaps
        for key, value in {
            "a": c.a,
            "b": c.b,
            "t": c.t,
            "h": c.h,
            "mass": str(c.mass),
            "inside": inside,
            "color": RETAINED if inside else GRID,
            "ink": BACKGROUND if inside else FOREGROUND,
            "status": "in result" if inside else "outside parent",
            "label": f"({c.a},{c.b})",
            "crossing": f"zero {c.a} from left; one {c.b} from right; bridge t={c.t}, h={c.h}",
        }.items():
            data[key].append(value)
    cells = ColumnDataSource(data, name=f"cells-{r.n}-{r.u}")
    mode = RadioButtonGroup(
        labels=["Build a word · prerequisites", "Remove a filter · dependents"], active=1, name=f"mode-{r.n}-{r.u}"
    )
    labels = Select(title="Cell labels", value="Coordinates", options=["Coordinates", "Masses"], width=180)
    clear = Button(label="Clear selection", width=140)
    summary = Div(
        text=(
            f"<b>Result mass:</b> {parent.mass} · <b>ρ:</b> {parent.rho} · "
            f"<b>ρ mod D:</b> {parent.phase}<br><b>Removed from parent:</b> 0 · "
            "<b>removed mass mod D:</b> 0<br>No removal selected. "
            "Result has a noninteger rational root."
        )
    )
    detail = Div(text="<b>Selected cells:</b> none. Blue cells are the supplied parent.")

    def plot(title: str, height: int) -> Any:
        p = figure(title=title, height=height, sizing_mode="stretch_width", tools="reset,save")
        p.background_fill_color = p.border_fill_color = BACKGROUND
        p.outline_line_color = GRID
        p.title.text_color = FOREGROUND
        p.axis.axis_label_text_color = FOREGROUND
        p.axis.major_label_text_color = MUTED
        p.axis.axis_line_color = GRID
        p.grid.grid_line_alpha = 0.15
        p.toolbar.logo = None
        return p

    summary.name = f"summary-{r.n}-{r.u}"
    graph = plot("Cell poset · arrows point from prerequisites to dependents", 680 if r.u > 8 else 350)
    graph.x_range.start, graph.x_range.end = 0.35, max(c.a for c in cell_list) + 0.65
    graph.y_range.start, graph.y_range.end = 0.35, max(c.b for c in cell_list) + 0.65
    graph.xaxis.axis_label = "a · zero counted from the left"
    graph.yaxis.axis_label = "b · one counted from the right"
    graph.xaxis.ticker = FixedTicker(ticks=sorted({c.a for c in cell_list}))
    graph.yaxis.ticker = FixedTicker(ticks=sorted({c.b for c in cell_list}))
    positions = {c.gap: (c.a, c.b) for c in cell_list}
    for start, end in r.edges:
        a, b = positions[start]
        x, y = positions[end]
        graph.add_layout(
            Arrow(
                x_start=a,
                y_start=b,
                x_end=x + 0.27 * (a - x),
                y_end=y + 0.27 * (b - y),
                line_color=MUTED,
                line_alpha=0.6,
                end=VeeHead(size=7, fill_color=MUTED, line_color=MUTED),
            )
        )
    nodes = graph.rect(
        "a",
        "b",
        source=cells,
        width=58,
        height=28,
        width_units="screen",
        height_units="screen",
        fill_color="color",
        line_color=MUTED,
        nonselection_fill_alpha=1,
        nonselection_line_alpha=1,
        selection_line_color=FOREGROUND,
        selection_line_width=3,
    )
    graph.text(
        "a",
        "b",
        text="label",
        source=cells,
        text_align="center",
        text_baseline="middle",
        text_font_size="10px",
        text_color="ink",
        nonselection_text_alpha=1,
    )
    graph.add_tools(
        TapTool(renderers=[nodes], mode="toggle"),
        HoverTool(renderers=[nodes], tooltips=[("Crossing", "@crossing"), ("Mass", "@mass"), ("State", "@status")]),
    )
    graph.toolbar.active_tap = graph.select_one(TapTool)

    word_data: dict[str, list[Any]] = {k: [] for k in ("x", "y", "bit", "color", "ink", "symbol", "position", "row")}
    for idx, word in enumerate((reference.word, parent.word, parent.word)):
        zeros = ones = 0
        for x, bit in enumerate(word):
            zeros += bit == "0"
            ones += bit == "1"
            values = {
                "x": x,
                "y": 2 - idx,
                "bit": bit,
                "color": RETAINED if bit == "1" else GRID,
                "ink": BACKGROUND if bit == "1" else FOREGROUND,
                "symbol": f"zero {zeros} from left" if bit == "0" else f"one {r.u - ones + 1} from right",
                "position": x,
                "row": ("Reference", "Parent", "Result")[idx],
            }
            for key, value in values.items():
                word_data[key].append(value)
    bits = ColumnDataSource(word_data, name=f"bits-{r.n}-{r.u}")
    words = plot("Words · reference highlights identify the selected zeros and ones", 195)
    words.x_range.start, words.x_range.end = -0.7, r.n - 0.3
    words.y_range.start, words.y_range.end = -0.6, 2.6
    rects = words.rect("x", "y", width=0.88, height=0.7, fill_color="color", line_color=MUTED, source=bits)
    words.text("x", "y", text="bit", source=bits, text_align="center", text_baseline="middle", text_color="ink")
    words.add_tools(
        HoverTool(
            renderers=[rects], tooltips=[("Word", "@row"), ("Symbol", "@symbol"), ("Position (from zero)", "@position")]
        )
    )
    words.yaxis.ticker = FixedTicker(ticks=[0, 1, 2])
    words.yaxis.major_label_overrides = {0: "Result", 1: "Parent", 2: "Reference"}
    words.xaxis.axis_label = "Physical bit position"

    bridge = ColumnDataSource(dict(t=list(range(r.u + 1)), parent=list(parent.L), result=list(parent.L)))
    heights = plot("Bridge · displacement of each one from the reference", 220)
    heights.line("t", "parent", source=bridge, line_color=MUTED, line_dash="dashed", legend_label="Parent")
    heights.line("t", "result", source=bridge, line_color=RETAINED, line_width=3, legend_label="Result")
    heights.scatter("t", "result", source=bridge, color=RETAINED, size=6)
    heights.xaxis.axis_label = "Odd phase t · t=0 is the first one; t=u is the endpoint"
    heights.yaxis.axis_label = "Leftward displacement L(t)"
    heights.y_range.start = -0.2
    heights.y_range.end = max(r.U[:-1]) + 0.5
    heights.legend.background_fill_color = BACKGROUND
    heights.legend.label_text_color = FOREGROUND
    legend = heights.legend[0]
    heights.add_layout(legend, "right")

    scope = Div(
        text=(
            f"<b>Starting parent word:</b> <code>{parent.word}</code><br>"
            f"<b>(n,u,z)=({r.n},{r.u},{r.z}) · D={r.D:,}</b> · "
            f"{len(parent.cells)} parent cells / {len(r.cells)} ambient cells · "
            f"parent mass {parent.mass:,} · parent ρ mod D = {parent.phase:,}.<br>"
            "Both modes operate inside this parent. Gray cells outside it are unavailable; "
            "choose a larger parent to use them."
        )
    )
    callback = CustomJS(
        args=dict(
            cells=cells,
            bits=bits,
            bridge=bridge,
            summary=summary,
            detail=detail,
            mode=mode,
            labels=labels,
            u=r.u,
            U=list(r.U),
            D=str(r.D),
            parentState=parent_state,
            scope=scope,
            reference=reference.word,
            retained=RETAINED,
            removed=REMOVED,
            outside=GRID,
            dark=BACKGROUND,
            light=FOREGROUND,
        ),
        code=_UPDATE,
    )
    cells.selected.js_on_change("indices", callback)
    mode.js_on_change("active", callback)
    labels.js_on_change("value", callback)
    parent_state.js_on_change("data", callback)
    parent_args = dict(
        parentState=parent_state,
        cells=cells,
        bits=bits,
        entry=entry,
        error=error,
        presets=presets,
        U=list(r.U),
        u=r.u,
        n=r.n,
        D=str(r.D),
    )
    apply_parent.js_on_click(CustomJS(args={**parent_args, "action": "word"}, code=_SET_PARENT))
    use_result.js_on_click(CustomJS(args={**parent_args, "action": "result"}, code=_SET_PARENT))
    presets.js_on_change("value", CustomJS(args={**parent_args, "action": "preset"}, code=_SET_PARENT))
    clear.js_on_click(CustomJS(args=dict(cells=cells), code="cells.selected.indices = [];"))
    return column(
        scope,
        row(entry, apply_parent, sizing_mode="stretch_width"),
        row(presets, use_result),
        error,
        mode,
        row(labels, clear),
        detail,
        graph,
        summary,
        words,
        heights,
        sizing_mode="stretch_width",
    )


def geometry_explorer() -> Any:
    """Three independent panels; selections and arithmetic stay in the browser."""
    from bokeh.models import TabPanel, Tabs

    return Tabs(
        tabs=[TabPanel(title=name, child=build_geometry_view(parent)) for name, parent in geometry_examples()],
        sizing_mode="stretch_width",
    )
