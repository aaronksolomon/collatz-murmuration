"""Render the recorded MCC control spectra and factor tests; no new search."""

from __future__ import annotations

import argparse
import csv
import html
import json
from math import ceil
from pathlib import Path
from typing import Any


def records(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text().splitlines() if line]


def style(plot: Any) -> None:
    plot.background_fill_color = "#111418"
    plot.border_fill_color = "#111418"
    plot.outline_line_color = "#343A40"
    plot.title.text_color = "#E6E6E6"
    plot.axis.axis_label_text_color = "#E6E6E6"
    plot.axis.major_label_text_color = "#B8C1CB"
    plot.grid.grid_line_color = "#343A40"
    plot.grid.grid_line_alpha = 0.4
    if plot.legend:
        legend = plot.legend[0]
        plot.add_layout(legend, "right")
        legend.background_fill_color = "#111418"
        legend.label_text_color = "#E6E6E6"


def build(probe: Path) -> tuple[list[Any], str]:
    from bokeh.models import ColumnDataSource, FixedTicker, HoverTool
    from bokeh.plotting import figure

    parents = records(probe / "parents.jsonl")
    selected = {r["parent_id"]: r for r in parents if r["event"] == "selection" and not r["duplicate"]}
    completed = {r["parent_id"]: r for r in parents if r["event"] == "completion" and r["status"] == "complete"}
    children = records(probe / "children.jsonl")
    levels = records(probe / "dx_levels.jsonl")
    points: dict[str, list[Any]] = {key: [] for key in ("x", "y", "mass", "profile", "phase")}
    hits: dict[str, list[Any]] = {key: [] for key in points}
    labels = {
        key: f"{r['label']} ({completed[key]['child_ordinal']} children)"
        for key, r in selected.items()
        if key in completed
    }
    for child in children:
        parent_id = child["parent_id"]
        if parent_id not in completed or not child["proper"]:
            continue
        stride = ceil(completed[parent_id]["child_ordinal"] / 1500)
        if not child["neutral"] and child["ordinal"] % stride:
            continue
        target = hits if child["neutral"] else points
        values = (
            child["removed_mass"] / selected[parent_id]["D"],
            parent_id,
            str(child["removed_mass"]),
            str(child["L"]),
            str(child["phase"]),
        )
        for key, value in zip(target, values, strict=True):
            target[key].append(value)
    spectrum = figure(
        width=1080,
        height=max(340, 60 * len(completed) + 160),
        title="Legal-child mass overview (display thinned to at most 1,500 points per parent)",
        x_axis_label="Removed mass / D (integer coordinates are neutral targets)",
        y_axis_label="Completed parent",
        tools="pan,wheel_zoom,box_zoom,reset,save",
    )
    spectrum.scatter(
        "x",
        "y",
        source=ColumnDataSource(points),
        marker="dash",
        size=10,
        color="#56B4E9",
        alpha=0.45,
        legend_label="Legal proper child",
    )
    target_x, target_y = [], []
    for parent_id in completed:
        for m in range(1, selected[parent_id]["targets"] + 1):
            target_x.append(m)
            target_y.append(parent_id)
    spectrum.scatter(
        target_x,
        target_y,
        marker="circle",
        size=12,
        fill_alpha=0,
        line_color="#E69F00",
        line_width=2,
        legend_label="Every mD target",
    )
    spectrum.scatter(
        "x",
        "y",
        source=ColumnDataSource(hits),
        marker="diamond",
        size=11,
        color="#F0E442",
        legend_label="Exact neutral hit",
    )
    spectrum.yaxis.ticker = FixedTicker(ticks=sorted(labels))
    spectrum.yaxis.major_label_overrides = labels
    spectrum.add_tools(
        HoverTool(tooltips=[("mass/D", "@x"), ("exact mass", "@mass"), ("child", "@profile"), ("phase", "@phase")])
    )
    style(spectrum)

    eligible = [key for key in completed if selected[key]["eligible"]]
    chosen = next(
        (key for key in eligible if completed[key]["all_targets_fail"]),
        eligible[0] if eligible else next(iter(completed), None),
    )
    figures = [spectrum]
    if chosen is not None:
        tested = [r for r in levels if r["parent_id"] == chosen and r["tested"]]
        factor = figure(
            width=1080,
            height=340,
            title=f"Actual factor test: {selected[chosen]['label']}",
            x_axis_label="Effective-height cutoff h",
            y_axis_label="Number of physical starts / factors",
            tools="pan,wheel_zoom,box_zoom,reset,save",
        )
        x = [r["height"] for r in tested]
        for key, label, color, marker, dash in (
            ("starts", "Selected physical starts", "#56B4E9", "circle", "solid"),
            ("distinct_factors", "Distinct parity factors", "#E69F00", "x", "dashed"),
        ):
            y = [len(r[key]) if key == "starts" else r[key] for r in tested]
            factor.line(x, y, color=color, line_dash=dash, legend_label=label)
            factor.scatter(x, y, color=color, marker=marker, size=10)
        style(factor)
        figures.extend((gap_plot(completed[chosen], selected[chosen]), factor))

    return figures, tables(probe, selected, completed)


def gap_plot(completion: dict[str, Any], parent: dict[str, Any]) -> Any:
    from bokeh.models import ColumnDataSource, HoverTool, Span
    from bokeh.plotting import figure

    plot = figure(
        width=1080,
        height=380,
        title=f"Exact nearest legal masses: {parent['label']}",
        x_axis_label="Candidate multiplier m",
        y_axis_label="Signed distance (M−mD) / D",
        tools="pan,wheel_zoom,box_zoom,reset,save",
    )
    for side, color, marker in (("below", "#56B4E9", "inverted_triangle"), ("above", "#E69F00", "triangle")):
        rows = [r for r in completion["target_records"].values() if r[side] is not None]
        source = ColumnDataSource(
            dict(
                m=[r["m"] for r in rows],
                distance=[r[side]["signed_defect"] / parent["D"] for r in rows],
                exact=[str(r[side]["signed_defect"]) for r in rows],
            )
        )
        plot.scatter(
            "m", "distance", source=source, marker=marker, size=10, color=color, legend_label=f"Nearest {side} target"
        )
    exact = [r["m"] for r in completion["target_records"].values() if r["hits"]]
    if exact:
        plot.scatter(
            exact, [0] * len(exact), color="#F0E442", marker="diamond", size=12, legend_label="Exact neutral hit"
        )
    plot.add_layout(Span(location=0, dimension="width", line_color="#B8C1CB", line_dash="dashed"))
    plot.add_tools(HoverTool(tooltips=[("m", "@m"), ("exact signed defect", "@exact")]))
    style(plot)
    return plot


def tables(probe: Path, selected: dict[int, Any], completed: dict[int, Any]) -> str:

    rows = []
    for parent_id, parent in selected.items():
        final = completed.get(parent_id)
        values = (
            parent["label"],
            parent["phase"],
            parent["targets"],
            parent["cell_gcd"],
            parent["dx_active"],
            parent["dx_pass"],
            parent["eligible"],
            final["child_ordinal"] if final else "not complete",
            final["neutral_children"] if final else "undecided",
        )
        rows.append("<tr>" + "".join(f"<td>{html.escape(str(v))}</td>" for v in values) + "</tr>")
    columns = (
        "Parent",
        "Phase",
        "Targets",
        "Cell gcd",
        "DX active",
        "DX passes",
        "Eligible",
        "Children",
        "Neutral children",
    )
    table = (
        "<table><thead><tr>"
        + "".join(f"<th>{c}</th>" for c in columns)
        + "</tr></thead><tbody>"
        + "".join(rows)
        + "</tbody></table>"
    )
    with (probe / "targets.csv").open(newline="") as handle:
        targets = list(csv.DictReader(handle))
    target_rows = []
    for target in targets:
        distances = []
        for side in ("below", "above"):
            item = json.loads(target[side])
            distances.append(item["signed_defect"] if item else "absent")
        values = (selected[int(target["parent_id"])]["label"], target["m"], target["hits"], *distances)
        target_rows.append("<tr>" + "".join(f"<td>{html.escape(str(v))}</td>" for v in values) + "</tr>")
    table += (
        "<h3>Exact target gaps</h3><table><tr><th>Parent</th><th>m</th><th>Hits</th>"
        "<th>Nearest below: M−mD</th><th>Nearest above: M−mD</th></tr>" + "".join(target_rows) + "</table>"
    )
    return table


def main() -> None:
    from bokeh.embed import file_html
    from bokeh.io import export_png
    from bokeh.layouts import column
    from bokeh.models import Div
    from bokeh.resources import INLINE

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--probe", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--png", action="store_true")
    parser.add_argument("--chromedriver", type=Path, help="Use an existing local driver without a manager lookup")
    parser.add_argument(
        "--allow-driver-version-mismatch",
        action="store_true",
        help="Explicitly allow a locally smoke-tested Chrome/driver mismatch; requires --png and --chromedriver",
    )
    args = parser.parse_args()
    if args.allow_driver_version_mismatch and (not args.png or args.chromedriver is None):
        parser.error("--allow-driver-version-mismatch requires --png and an explicit --chromedriver")
    args.output.mkdir(parents=True, exist_ok=True)
    figures, table = build(args.probe)
    intro = Div(
        text="<h2>Joint descent-failure controls</h2><p>Finite nonzero-phase controls only. "
        "Passing these necessary integer-cycle tests does not establish integrality. "
        "Only completed child enumerations appear in the spectrum; both boundary children are excluded. "
        "The overview deterministically thins displayed children and retains every neutral hit. "
        "Target-gap plots and tables use the full enumerations.</p>" + table,
        width=1040,
        styles={"color": "#E6E6E6", "background-color": "#111418"},
    )
    output = args.output / "barrier.html"
    output.write_text(file_html(column(*figures, intro), INLINE, "MCC common-parent controls"))
    print(output, flush=True)
    if args.png:
        from selenium import webdriver
        from selenium.webdriver.chrome.service import Service

        for number, plot in enumerate(figures, start=1):
            options = webdriver.ChromeOptions()
            for option in (
                "--headless=new",
                "--disable-gpu",
                "--disable-background-networking",
                "--disable-component-update",
                "--no-first-run",
                "--disable-sync",
                "--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE localhost",
            ):
                options.add_argument(option)
            service_args = ["--disable-build-check"] if args.allow_driver_version_mismatch else []
            service = (
                Service(
                    executable_path=str(args.chromedriver),
                    service_args=service_args,
                    log_output=str(args.output / f"barrier-{number:02d}.driver.log"),
                )
                if args.chromedriver
                else Service()
            )
            with webdriver.Chrome(options=options, service=service) as driver:
                driver.execute_cdp_cmd("Network.enable", {})
                driver.execute_cdp_cmd("Network.setBlockedURLs", {"urls": ["http://*", "https://*"]})
                path = args.output / f"barrier-{number:02d}.png"
                export_png(plot, filename=str(path), webdriver=driver, timeout=30)
                print(path, flush=True)


if __name__ == "__main__":
    main()
