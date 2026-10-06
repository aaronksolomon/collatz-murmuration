"""Display saved endpoint-control failures and arithmetic capacity; no new search."""

from __future__ import annotations

import argparse
import html
import json
from collections import Counter
from pathlib import Path
from typing import Any

from tools.generate_mcc_barrier import records, style


def load(probe: Path) -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    summary = json.loads((probe / "summary.json").read_text())
    parent_rows = records(probe / "parents.jsonl")
    parents = sorted((row for row in parent_rows if row["event"] == "preflight"), key=lambda row: row["parent_id"])
    complete = {row["parent_id"]: row for row in parent_rows if row["event"] == "completion"}
    trials = records(probe / "trials.jsonl")
    counts = dict(Counter(row["classification"] for row in trials))
    if summary["status"] != "complete" or len(parents) != 11 or len(trials) != 963:
        raise ValueError("Expected the complete saved eleven-parent, 963-trial endpoint panel")
    if counts != {"first_word_failure": 962, "fixed_match": 1}:
        raise ValueError("Saved classifications disagree with the completed panel")
    for parent in parents:
        pid = parent["parent_id"]
        subset = [row for row in trials if row["parent_id"] == pid]
        if sorted(row["m"] for row in subset) != list(range(1, parent["M"] + 1)):
            raise ValueError("Saved multiplier interval is incomplete or duplicated")
        if complete[pid]["status"] != "complete" or complete[pid]["counts"] != dict(
            Counter(row["classification"] for row in subset)
        ):
            raise ValueError("Parent completion counters disagree")
        parent["completion"] = complete[pid]
        parent["display"] = f"({parent['n']},{parent['u']}) · " + (
            parent["label"] if parent["control"] else f"c={parent['c']}"
        )
        parent["capacity_trials"] = sum(row["capacity"]["nonclosing_capacity"] for row in subset)
        parent["capacity_pairs"] = sum(row["capacity"]["nonzero_count"] for row in subset)
        parent["max_failure"] = max((row["first_bad"] or 0 for row in subset), default=0)
        parent["matched"] = sum(row["matched"] for row in subset)
        parent["nonclosing"] = sum(row["classification"] == "nonempty_nonclosing_match" for row in subset)
        parent["fixed"] = sum(row["fixed"] for row in subset)
    totals = dict(
        parents=len(parents),
        trials=len(trials),
        classifications=counts,
        capacity_trials=sum(parent["capacity_trials"] for parent in parents),
        nonzero_defect_pairs=sum(parent["capacity_pairs"] for parent in parents),
        landing_slots=sum(parent["completion"]["landing_slots"] for parent in parents),
    )
    if summary["trials"] != totals["trials"] or summary["parents_complete"] != totals["parents"]:
        raise ValueError("Saved summary counters disagree")
    return parents, trials, totals


def depth_plot(parents: list[dict], trials: list[dict]) -> Any:
    from bokeh.models import ColorBar, ColumnDataSource, HoverTool, LabelSet, LinearColorMapper
    from bokeh.palettes import Viridis256
    from bokeh.plotting import figure

    labels = {row["parent_id"]: row["display"] for row in parents}
    failures = [row for row in trials if row["first_bad"] is not None]
    source = ColumnDataSource(
        dict(
            m=[row["m"] for row in failures],
            parent=[labels[row["parent_id"]] for row in failures],
            depth=[row["first_bad"] for row in failures],
            failure=[row["failure"] for row in failures],
            prefix=[row["prefix"] for row in failures],
            capacity=[row["capacity"]["nonzero_count"] for row in failures],
        )
    )
    mapper = LinearColorMapper(palette=Viridis256, low=min(source.data["depth"]), high=max(source.data["depth"]))
    plot = figure(
        width=1230,
        height=610,
        y_range=list(reversed(list(labels.values()))),
        x_range=(0, max(row["M"] for row in parents) + 32),
        title="Where each bounded rational trial first fails",
        x_axis_label="Candidate multiplier m · every registered trial shown",
        tools="pan,wheel_zoom,box_zoom,reset,save",
        toolbar_location="above",
    )
    glyph = plot.rect(
        "m",
        "parent",
        source=source,
        width=0.92,
        height=0.60,
        fill_color={"field": "depth", "transform": mapper},
        line_color=None,
    )
    plot.add_tools(
        HoverTool(
            renderers=[glyph],
            tooltips=[
                ("parent", "@parent"),
                ("m", "@m"),
                ("first failure N", "@depth"),
                ("barrier", "@failure"),
                ("observed prefix", "@prefix"),
                ("allowed nonzero defects", "@capacity"),
            ],
        )
    )
    maxima = ColumnDataSource(
        dict(
            m=[row["M"] + 2 for row in parents],
            parent=[row["display"] for row in parents],
            text=[f"max N={row['max_failure']}" for row in parents],
        )
    )
    plot.add_layout(
        LabelSet(
            x="m",
            y="parent",
            text="text",
            source=maxima,
            text_font_size="9px",
            text_color="#E6E6E6",
            text_baseline="middle",
        )
    )
    fixed = [row for row in trials if row["fixed"]]
    fixed_source = ColumnDataSource(
        dict(m=[row["m"] for row in fixed], parent=[labels[row["parent_id"]] for row in fixed])
    )
    marker = plot.scatter(
        "m",
        "parent",
        source=fixed_source,
        marker="diamond",
        size=17,
        fill_color="#F0E442",
        line_color="#FFFFFF",
        legend_label="Known fixed return",
    )
    plot.add_tools(
        HoverTool(
            renderers=[marker], tooltips=[("parent", "@parent"), ("m", "@m"), ("outcome", "fixed; not a failure depth")]
        )
    )
    style(plot)
    plot.add_layout(
        ColorBar(
            color_mapper=mapper,
            title="First-failure depth N",
            orientation="horizontal",
            width=480,
            height=12,
            background_fill_color="#111418",
            title_text_color="#E6E6E6",
            major_label_text_color="#B8C1CB",
        ),
        "below",
    )
    plot.ygrid.grid_line_alpha = 0.25
    return plot


def capacity_plot(parents: list[dict]) -> Any:
    from bokeh.models import ColumnDataSource, HoverTool
    from bokeh.plotting import figure

    source = ColumnDataSource(
        dict(
            parent=[row["display"] for row in parents],
            capacity=[row["capacity_trials"] for row in parents],
            pairs=[row["capacity_pairs"] for row in parents],
            M=[row["M"] for row in parents],
            matched=[row["matched"] for row in parents],
            nonclosing=[row["nonclosing"] for row in parents],
            fixed=[row["fixed"] for row in parents],
        )
    )
    plot = figure(
        width=1230,
        height=570,
        y_range=list(reversed(source.data["parent"])),
        x_range=(-4, max(source.data["M"]) + 8),
        title="Arithmetic capacity remains; no nonclosing matched return is realized",
        x_axis_label="Number of bounded multipliers · bars are necessary arithmetic capacity only",
        tools="pan,wheel_zoom,box_zoom,reset,save",
        toolbar_location="above",
    )
    bars = plot.hbar(
        y="parent",
        right="capacity",
        source=source,
        height=0.55,
        color="#56B4E9",
        alpha=0.8,
        legend_label="Allows a nonzero defect",
    )
    observed = plot.scatter(
        "nonclosing",
        "parent",
        source=source,
        marker="circle",
        size=11,
        color="#E69F00",
        legend_label="Nonclosing two-bit match",
    )
    fixed_rows = [row for row in parents if row["fixed"]]
    fixed_source = ColumnDataSource(
        dict(parent=[row["display"] for row in fixed_rows], fixed=[row["fixed"] for row in fixed_rows])
    )
    plot.scatter(
        "fixed",
        "parent",
        source=fixed_source,
        marker="diamond",
        size=15,
        color="#F0E442",
        line_color="#FFFFFF",
        legend_label="Known fixed return",
    )
    plot.add_tools(
        HoverTool(
            renderers=[bars, observed],
            tooltips=[
                ("parent", "@parent"),
                ("all bounded multipliers", "@M"),
                ("with arithmetic capacity", "@capacity"),
                ("allowed (m,d) pairs", "@pairs"),
                ("nonclosing matches", "@nonclosing"),
                ("fixed matches", "@fixed"),
            ],
        )
    )
    style(plot)
    return plot


def table(parents: list[dict]) -> str:
    headings = (
        "Parent",
        "M",
        "S / 2ⁿ",
        "E / 2ⁿ",
        "Cap cert.",
        "Capacity m",
        "Capacity (m,d)",
        "Max failure N",
        "Matched",
        "Landing slots",
    )
    body = []
    for parent in parents:
        values = (
            parent["display"],
            parent["M"],
            f"{parent['S'] / 2 ** parent['n']:.3f}",
            f"{parent['E'] / 2 ** parent['n']:.3f}",
            parent["cap_certificate"],
            parent["capacity_trials"],
            parent["capacity_pairs"],
            parent["max_failure"],
            parent["matched"],
            parent["completion"]["landing_slots"],
        )
        body.append("<tr>" + "".join(f"<td>{html.escape(str(value))}</td>" for value in values) + "</tr>")
    return (
        "<table><thead><tr>"
        + "".join(f"<th>{heading}</th>" for heading in headings)
        + "</tr></thead><tbody>"
        + "".join(body)
        + "</tbody></table>"
    )


def export_figures(figures: list[Any], output: Path, driver_path: Path, allow_mismatch: bool) -> None:
    from bokeh.io import export_png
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
        service = Service(
            executable_path=str(driver_path),
            service_args=["--disable-build-check"] if allow_mismatch else [],
            log_output=str(output / f"endpoint-{number:02d}.driver.log"),
        )
        with webdriver.Chrome(options=options, service=service) as driver:
            driver.execute_cdp_cmd("Network.enable", {})
            driver.execute_cdp_cmd("Network.setBlockedURLs", {"urls": ["http://*", "https://*"]})
            path = output / f"endpoint-{number:02d}.png"
            export_png(plot, filename=str(path), webdriver=driver, timeout=30)
            print(path, flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--probe", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--chromedriver", type=Path)
    parser.add_argument("--allow-driver-version-mismatch", action="store_true")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    parents, trials, totals = load(args.probe)
    print(json.dumps(totals, sort_keys=True), flush=True)
    if args.check_only:
        return
    if args.allow_driver_version_mismatch and not args.chromedriver:
        parser.error("A version-mismatch opt-in requires an explicit local driver")
    names = [
        "endpoint-controls.html",
        "endpoint-01.png",
        "endpoint-02.png",
        "endpoint-01.driver.log",
        "endpoint-02.driver.log",
    ]
    if any((args.output / name).exists() for name in names):
        raise FileExistsError("Refusing to overwrite endpoint display artifacts")
    render(parents, trials, totals, args)


def render(parents: list[dict], trials: list[dict], totals: dict, args: argparse.Namespace) -> None:
    from bokeh.embed import file_html
    from bokeh.layouts import column
    from bokeh.models import Div
    from bokeh.resources import INLINE

    figures = [depth_plot(parents, trials), capacity_plot(parents)]
    intro = Div(
        text=(
            "<h2>Endpoint controls: capacity without nonclosing survivors</h2>"
            "<p>Eleven nonzero-phase rational parents, all 963 bounded multipliers. "
            "962 trials fail during their first word; the known carry-5 trial returns exactly. "
            "No nonclosing match or available parent landing slot occurs in this panel.</p>"
            f"<p>{totals['capacity_trials']} multipliers nevertheless allow at least one nonzero integer defect "
            "in the exposure interval. Arithmetic capacity does not attain a legal child. "
            "The second panel compares those multipliers with actual matched returns; "
            "the fixed control is shown separately. Hover for exact recorded prefixes and counts.</p>"
            "<p>These controls do not represent positive integer-cycle parents or test MCC.</p>"
        ),
        width=1190,
    )
    full_table = Div(
        text="<h3>Complete parent panel</h3>"
        + table(parents)
        + "<p>Cap cert. is the recorded uniform cap certificate; None means not recorded. "
        "Capacity (m,d) counts nonzero defects allowed by the arithmetic interval, not attained children. "
        "Mass ratios are rounded for display; all multiplier and failure counts are exact.</p>",
        width=1190,
    )
    for block in (intro, full_table):
        block.styles = {"color": "#E6E6E6", "background-color": "#111418"}
    template = """{% block preamble %}<style>
    body { background:#111418; color:#E6E6E6; font-family:system-ui,sans-serif; margin:24px; }
    table { border-collapse:collapse; font-size:12px; width:100%; }
    th,td { padding:7px 9px; text-align:right; border-bottom:1px solid #343A40; }
    th:first-child,td:first-child { text-align:left; } th { color:#B8C1CB; }
    p { line-height:1.5; }
    </style>{% endblock %}"""
    args.output.mkdir(parents=True, exist_ok=True)
    path = args.output / "endpoint-controls.html"
    path.write_text(file_html(column(intro, *figures, full_table), INLINE, "MCC endpoint controls", template=template))
    print(path, flush=True)
    if args.chromedriver:
        export_figures(figures, args.output, args.chromedriver, args.allow_driver_version_mismatch)


if __name__ == "__main__":
    main()
