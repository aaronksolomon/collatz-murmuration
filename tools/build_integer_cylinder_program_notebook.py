"""Build the explanatory integer-cylinder-program notebook."""

from __future__ import annotations

import json
from pathlib import Path

import nbformat
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook

NOTEBOOK_PATH = Path("notebooks/nb cycles/integer_cylinder_program_explainer.ipynb")
SUMMARY_DATA_PATH = Path("data/integer_cylinder_program_summary.json")


SUMMARY_DATA = {
    "source_reports": [
        "working_data/cylinder_supply/two_sided_cylinder_lift_317_184_H6_30k_seed20260605.md",
        "working_data/cylinder_supply/two_sided_cylinder_lift_317_190_H6_50k_seed20260605.md",
        "working_data/cylinder_supply/cylinder_residue_supply_h6_named_1k_controls_seed20260605.md",
        "working_data/cylinder_supply/cylinder_integer_bias_danger_317_184_30k_seed202606062.md",
        "working_data/cylinder_supply/cylinder_integer_bias_danger_317_190_50k_seed202606063.md",
        "working_data/cylinder_supply/cylinder_visibility_bias_317_184_floor12_30k_sym2k_seed202606062.md",
        "working_data/cylinder_supply/cylinder_visibility_bias_317_190_floor12_50k_sym2k_seed202606063.md",
        "working_data/cylinder_supply/correction_budget_bounds_panel_65_401_50k_seed20260606.md",
        "working_data/supply/supply_floor_trend_current.md",
    ],
    "supply_floor": [
        {"row": "(65,41)", "n": 65, "matched": 1081, "top": 0.591, "q90": 0.441, "m": 16},
        {"row": "(149,94)", "n": 149, "matched": 6011, "top": 0.400, "q90": 0.239, "m": 33},
        {"row": "(233,147)", "n": 233, "matched": 213, "top": 0.188, "q90": 0.174, "m": 53},
        {"row": "(317,200)", "n": 317, "matched": 12, "top": 0.176, "q90": None, "m": 70},
        {"row": "(400,251)", "n": 400, "matched": 18, "top": 0.078, "q90": 0.076, "m": 98},
        {"row": "(402,253)", "n": 402, "matched": 1, "top": 0.053, "q90": 0.053, "m": 88},
    ],
    "cylinder_lift": [
        {
            "label": "190 loss<=3 top",
            "row": "(317,190)",
            "incoming_ones": 1,
            "supply": 243,
            "lift": 2016.6,
        },
        {
            "label": "190 all top",
            "row": "(317,190)",
            "incoming_ones": 2,
            "supply": 81,
            "lift": 1435.0,
        },
        {
            "label": "190 floor>=0.1",
            "row": "(317,190)",
            "incoming_ones": 1,
            "supply": 243,
            "lift": 1272.2,
        },
        {
            "label": "190 loss<=3 2nd",
            "row": "(317,190)",
            "incoming_ones": 2,
            "supply": 81,
            "lift": 1232.4,
        },
        {
            "label": "184 loss<=3.5",
            "row": "(317,184)",
            "incoming_ones": 1,
            "supply": 243,
            "lift": 1058.7,
        },
        {
            "label": "184 all top",
            "row": "(317,184)",
            "incoming_ones": 2,
            "supply": 81,
            "lift": 561.7,
        },
        {
            "label": "184 loss<=3",
            "row": "(317,184)",
            "incoming_ones": 1,
            "supply": 243,
            "lift": 529.2,
        },
        {
            "label": "184 floor>=0.15",
            "row": "(317,184)",
            "incoming_ones": 2,
            "supply": 81,
            "lift": 305.5,
        },
    ],
    "same_cylinder": [
        {
            "spec": "184 010000->1101011111",
            "int_n": 24,
            "sym_n": 3483,
            "int_loss3": 0.7917,
            "sym_loss3": 0.0178,
            "int_floor15": 0.0,
            "sym_floor15": 0.004881,
        },
        {
            "spec": "184 011000->1111010101",
            "int_n": 36,
            "sym_n": 192,
            "int_loss3": 1.0,
            "sym_loss3": 0.2552,
            "int_floor15": 1.0,
            "sym_floor15": 0.08333,
        },
        {
            "spec": "190 100000->1100101010",
            "int_n": 12,
            "sym_n": 2767,
            "int_loss3": 0.75,
            "sym_loss3": 0.03325,
            "int_floor15": 0.0,
            "sym_floor15": 0.01482,
        },
        {
            "spec": "190 011000->1111000101",
            "int_n": 11,
            "sym_n": 615,
            "int_loss3": 1.0,
            "sym_loss3": 0.1724,
            "int_floor15": 0.0,
            "sym_floor15": 0.08943,
        },
        {
            "spec": "184 110000->1111000001",
            "int_n": 29,
            "sym_n": 278,
            "int_loss3": 0.0,
            "sym_loss3": 0.0,
            "int_floor15": 0.0,
            "sym_floor15": 0.0,
        },
        {
            "spec": "190 101000->1011100001",
            "int_n": 16,
            "sym_n": 283,
            "int_loss3": 0.0,
            "sym_loss3": 0.0,
            "int_floor15": 0.0,
            "sym_floor15": 0.0,
        },
    ],
    "entry_scale": [
        {
            "spec": "184 A",
            "full": "001000 -> 1110011000",
            "integer": 43.84,
            "rooted": 316.0,
            "offset": 316.1,
            "integer_q90": 45.08,
            "rooted_q90": 316.9,
            "offset_q90": 316.8,
        },
        {
            "spec": "184 B",
            "full": "110000 -> 1111000001",
            "integer": 64.51,
            "rooted": 316.4,
            "offset": 316.2,
            "integer_q90": 71.03,
            "rooted_q90": 316.9,
            "offset_q90": 316.9,
        },
        {
            "spec": "184 C",
            "full": "010000 -> 1101011111",
            "integer": 67.77,
            "rooted": 315.9,
            "offset": 316.1,
            "integer_q90": 88.30,
            "rooted_q90": 316.8,
            "offset_q90": 316.8,
        },
        {
            "spec": "184 D",
            "full": "011000 -> 1111010101",
            "integer": 53.48,
            "rooted": 316.0,
            "offset": 316.1,
            "integer_q90": 56.27,
            "rooted_q90": 316.9,
            "offset_q90": 316.9,
        },
        {
            "spec": "190 A",
            "full": "100000 -> 1100101010",
            "integer": 43.57,
            "rooted": 315.9,
            "offset": 315.8,
            "integer_q90": 47.55,
            "rooted_q90": 316.8,
            "offset_q90": 316.8,
        },
        {
            "spec": "190 B",
            "full": "101000 -> 1011100001",
            "integer": 55.46,
            "rooted": 315.9,
            "offset": 315.8,
            "integer_q90": 61.12,
            "rooted_q90": 316.9,
            "offset_q90": 316.9,
        },
        {
            "spec": "190 C",
            "full": "011000 -> 1111000101",
            "integer": 38.31,
            "rooted": 316.3,
            "offset": 315.9,
            "integer_q90": 41.93,
            "rooted_q90": 316.9,
            "offset_q90": 316.9,
        },
    ],
    "correction_budget": [
        {
            "row": "(65,41)",
            "n": 65,
            "matched": 112417,
            "top_xi_r": 0.08488,
            "floor_top": 0.8521,
        },
        {
            "row": "(149,94)",
            "n": 149,
            "matched": 3402,
            "top_xi_r": 0.09971,
            "floor_top": 0.4764,
        },
        {
            "row": "(233,147)",
            "n": 233,
            "matched": 95,
            "top_xi_r": 0.0002605,
            "floor_top": 0.1884,
        },
        {
            "row": "(317,200)",
            "n": 317,
            "matched": 3,
            "top_xi_r": 0.000003852,
            "floor_top": 0.1235,
        },
    ],
    "approaches": [
        {
            "route": "raw two-sided residue supply",
            "what_it_tested": "Does the cylinder have more algebraic root residues?",
            "status": "negative control",
            "next_use": "keep as baseline only",
        },
        {
            "route": "same-cylinder integer bias",
            "what_it_tested": "Given the same rooted cylinder, do integer completions differ?",
            "status": "positive",
            "next_use": "condition all future comparisons this way",
        },
        {
            "route": "finite-window lower bound",
            "what_it_tested": "Does prefix visibility alone explain the lift?",
            "status": "partial / insufficient",
            "next_use": "use lower bound as one feature, not whole model",
        },
        {
            "route": "entry-scale sieve",
            "what_it_tested": "Is first visible parity-cylinder entry at seed scale?",
            "status": "strong positive",
            "next_use": "build modular DP / automaton counts",
        },
        {
            "route": "correction budget",
            "what_it_tested": "Can supplied windows provide enough Xi/R for closure?",
            "status": "parallel filter",
            "next_use": "combine after supply mechanism is modeled",
        },
    ],
}


def md(source: str):
    """Return a markdown cell."""
    return new_markdown_cell(source.strip() + "\n")


def code(source: str):
    """Return a code cell."""
    return new_code_cell(source.strip() + "\n")


cells = [
    md(
        r"""
# Integer Cylinder Program: An Explanatory Notebook

**Status.** Working research notebook.  It is meant to explain the current
integer cylinder program and the structure behind the probes, not to be the
source of truth for reusable code.

The notebook builds the logic in layers:

1. parity words as affine cylinders;
2. Haar / reciprocal-prefix cascades and the AB floor;
3. integer supply and row-scale evidence;
4. rooted two-sided cylinders and Lemma D;
5. same-cylinder bias and the current entry-scale reframe;
6. correction-budget filters and alternate routes.

Plots use Bokeh at about `800 x 400`, with legends outside the plot region and
colorblind-safer colors plus line dashes where several curves appear.
"""
    ),
    md(
        r"""
## How To Read This Notebook

The program is not one lemma.  It is a chain of filters.  A dangerous cycle word
would have to pass all of them:

```text
row supply
  -> fixed-row Haar / AB floor
  -> integer rooted-cylinder supply
  -> same-cylinder low-loss tail
  -> one-sided entry-scale residue
  -> correction-budget / cycle-closure scale
```

The main current turn is the entry-scale step.  Same-cylinder integer bias is
real in the probes, but symbolic words in the same canonical rooted cylinders
usually have their first visible one-sided entry near the full modulus scale
`2^n`.  Actual integer windows enter at seed scale.  That is a much sharper
object than raw cylinder frequency.
"""
    ),
    code(
        r"""
from __future__ import annotations

import math
import json
import random
import sys
from itertools import accumulate
from pathlib import Path

import pandas as pd
from IPython.display import display

PROJECT_ROOT = next(
    (path for path in (Path.cwd(), *Path.cwd().parents) if (path / "pyproject.toml").exists()),
    Path.cwd(),
)
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from bokeh.io import output_notebook, show
from bokeh.models import ColumnDataSource, HoverTool, NumeralTickFormatter
from bokeh.plotting import figure
from bokeh.resources import INLINE
from bokeh.transform import dodge

from collatz.bridge_analysis import (
    minimum_reciprocal_prefix_weight,
    rooted_reciprocal_prefix_contributions,
)
from collatz.cycles import (
    cycle_denominator,
    cyclic_numerator,
    uniform_ab_parity_vector,
)
from tools.probe_cylinder_visibility_bias import visibility_entry
from tools.probe_symbolic_floor_structure import random_fixed_row_word
from tools.probe_weighted_recovery_profiles import ab_profile_context, profile_word, rotate

pd.options.display.max_columns = 30
output_notebook(resources=INLINE, hide_banner=True)

SUMMARY_DATA_PATH = PROJECT_ROOT / "data" / "integer_cylinder_program_summary.json"
with SUMMARY_DATA_PATH.open("r", encoding="utf-8") as handle:
    SUMMARY_DATA = json.load(handle)
"""
    ),
    code(
        r"""
PLOT_WIDTH = 800
PLOT_HEIGHT = 400

OKABE_ITO = {
    "blue": "#0072B2",
    "orange": "#E69F00",
    "green": "#009E73",
    "red": "#D55E00",
    "purple": "#CC79A7",
    "sky": "#56B4E9",
    "black": "#000000",
    "grey": "#6A6A6A",
}

LINE_DASHES = ["solid", "dashed", "dotdash", "dotted"]


def style_plot(plot):
    # Apply one consistent explanatory-plot style.
    plot.background_fill_color = "#ffffff"
    plot.border_fill_color = "#ffffff"
    plot.grid.grid_line_color = "#d7d7d7"
    plot.grid.grid_line_alpha = 0.7
    plot.axis.axis_label_text_font_size = "11pt"
    plot.axis.major_label_text_font_size = "10pt"
    plot.title.text_font_size = "12pt"
    return plot


def move_legend_right(plot):
    # Move an existing legend outside the plot frame.
    if plot.legend:
        legend = plot.legend[0]
        plot.add_layout(legend, "right")
        plot.legend.location = "center"
        plot.legend.click_policy = "hide"


def bit_string(word):
    return "".join(str(bit) for bit in word)
"""
    ),
    md(
        r"""
## Layer 1: Parity Words Are Affine Cylinders

Fix a parity word `$b=(b_0,\ldots,b_{n-1})$`.  The accelerated Collatz branch
applies:

```math
T_0(x)=x/2,\qquad T_1(x)=(3x+1)/2.
```

Every prefix is affine:

```math
x_j=\frac{3^{u_j}x+c_j}{2^j}.
```

The full word determines one parity cylinder:

```text
x == r_b mod 2^n.
```

For a chosen visibility floor `$F$`, all prefix floor constraints collapse to
one lower bound:

```math
L_F(b)=\max_j\left\lceil\frac{F2^j-c_j}{3^{u_j}}\right\rceil.
```

The first visible one-sided entry is then the first number at or above
`$L_F(b)$` in that residue class.  This entry scale is now the key diagnostic.
"""
    ),
    code(
        r"""
toy_words = [
    ("10", (1, 0)),
    ("1100", (1, 1, 0, 0)),
    ("1010", (1, 0, 1, 0)),
]
toy_rows = []
for label, word in toy_words:
    entry = visibility_entry(word, start_min=1, start_max=128, floor_value=1)
    toy_rows.append(
        {
            "word": label,
            "n": len(word),
            "D=2^n-3^u": cycle_denominator(word),
            "rho": cyclic_numerator(word),
            "floor entry": entry.floor_entry,
            "visible starts in [1,128)": entry.interval_count,
        }
    )

display(pd.DataFrame(toy_rows))
"""
    ),
    md(
        r"""
## Layer 2: Haar Cascade And The AB Floor

At a fixed row `(n,u)`, cyclic rotations give different rooted cycle
coordinates.  The reciprocal-prefix weight is the useful normalized proxy:

```math
W_r(b)=\sum_{j:b_{r+j}=1}\frac{1}{P_{r,j+1}},
\qquad
P_{r,j}=\frac{3^{u_{r,j}}}{2^j}.
```

The best root is the Haar/local minimum.  The AB or balanced word is the row's
high-floor reference.  The quantity used throughout the probes is:

```text
floor ratio = min_r W_r(word) / min_r W_r(AB).
```

The plot below shows cumulative reciprocal-prefix mass at the minimum root.
AB reaches the reference height efficiently and evenly.  Clustered words can
have long early deficits; the final height is the fixed-row floor ratio.
"""
    ),
    code(
        r"""
def rooted_cumulative_profile(word, *, ab_weight, ab_prefixes):
    profile = profile_word(word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)
    rooted = rotate(word, profile.minimum_root)
    cumulative = tuple(accumulate(rooted_reciprocal_prefix_contributions(rooted)))
    return {
        "rooted": rooted,
        "profile": profile,
        "x": list(range(1, len(word) + 1)),
        "y": [value / ab_weight for value in cumulative],
    }


row = (65, 41)
ab_word = uniform_ab_parity_vector(*row)
ab_weight, ab_prefixes = ab_profile_context(ab_word)
rng = random.Random(20260606)
sample_word = random_fixed_row_word(row, rng)
clustered_word = tuple([1] * row[1] + [0] * (row[0] - row[1]))

profiles = {
    "AB balanced": rooted_cumulative_profile(ab_word, ab_weight=ab_weight, ab_prefixes=ab_prefixes),
    "sampled fixed row": rooted_cumulative_profile(
        sample_word, ab_weight=ab_weight, ab_prefixes=ab_prefixes
    ),
    "clustered ones": rooted_cumulative_profile(
        clustered_word, ab_weight=ab_weight, ab_prefixes=ab_prefixes
    ),
}

p = figure(
    width=PLOT_WIDTH,
    height=PLOT_HEIGHT,
    title="Rooted Haar Cascade: Cumulative Mass Relative To AB",
    x_axis_label="rooted step",
    y_axis_label="cumulative mass / AB floor",
    toolbar_location="above",
)
style_plot(p)
for index, (label, data) in enumerate(profiles.items()):
    p.line(
        data["x"],
        data["y"],
        line_width=2.5,
        color=[OKABE_ITO["blue"], OKABE_ITO["orange"], OKABE_ITO["green"]][index],
        line_dash=LINE_DASHES[index],
        legend_label=label,
    )
p.line([1, row[0]], [1, 1], color=OKABE_ITO["grey"], line_dash="dotted", legend_label="AB floor")
p.add_tools(HoverTool(tooltips=[("step", "$x"), ("relative mass", "$y{0.000}")]))
move_legend_right(p)
show(p)
"""
    ),
    code(
        r"""
haar_table = []
for label, data in profiles.items():
    word = data["rooted"]
    haar_table.append(
        {
            "case": label,
            "minimum root": data["profile"].minimum_root,
            "floor ratio": round(minimum_reciprocal_prefix_weight(word) / ab_weight, 4),
            "weighted loss bits": round(data["profile"].weighted_loss_bits, 4),
            "lead zero steps": data["profile"].lead_zero_steps,
            "max zero run": data["profile"].max_zero_run,
        }
    )

display(pd.DataFrame(haar_table))
"""
    ),
    md(
        r"""
## Layer 3: Integer Supply And The AB-Floor Trend

The broad integer-supply picture is not arbitrary.  At row scale, observed
windows follow the expected large-deviation pattern closely enough that row
supply is not the mysterious part.

The harder trend is the AB floor available among actual supplied windows.  As
rows grow, the best observed floor ratios fall.  This is not a theorem, but it
is the empirical background for why we need sharper cylinder and correction
filters.
"""
    ),
    code(
        r"""
supply_floor_rows = SUMMARY_DATA["supply_floor"]
supply_floor = pd.DataFrame(supply_floor_rows)
display(supply_floor)

p = figure(
    width=PLOT_WIDTH,
    height=PLOT_HEIGHT,
    title="Observed AB-Floor Ratios In Supplied Windows",
    x_axis_label="row length n",
    y_axis_label="AB-floor ratio",
    toolbar_location="above",
)
style_plot(p)
source = ColumnDataSource(supply_floor)
p.line("n", "top", source=source, color=OKABE_ITO["blue"], line_width=2.5, legend_label="top")
p.scatter("n", "top", source=source, color=OKABE_ITO["blue"], size=8)
q90 = supply_floor.dropna(subset=["q90"])
q90_source = ColumnDataSource(q90)
p.line(
    "n",
    "q90",
    source=q90_source,
    color=OKABE_ITO["orange"],
    line_dash="dashed",
    line_width=2.5,
    legend_label="q90",
)
p.scatter("n", "q90", source=q90_source, color=OKABE_ITO["orange"], marker="square", size=8)
p.add_tools(HoverTool(tooltips=[("row", "@row"), ("matched", "@matched"), ("top", "@top")]))
move_legend_right(p)
show(p)
"""
    ),
    md(
        r"""
## Layer 4: Rooted Two-Sided Cylinders And Lemma D

A one-sided prefix cylinder is too weak.  The live object is a Haar-rooted
two-sided cylinder:

```text
incoming block before the Haar root
  + outgoing block after the Haar root.
```

Empirically, some joint cylinders are supplied by integer trajectories far more
often than uniform fixed-row symbolic sampling predicts.  This is candidate
Lemma D:

```text
integer tree supply is not equidistributed over rooted two-sided cylinders.
```

The first easy explanation failed: the raw algebraic residue supply of these
cylinders is mostly determined by how many odd bits are in the incoming block,
not by the observed lift.
"""
    ),
    code(
        r"""
cylinder_lift_rows = SUMMARY_DATA["cylinder_lift"]
cylinder_lift = pd.DataFrame(cylinder_lift_rows)
display(cylinder_lift)

p = figure(
    width=PLOT_WIDTH,
    height=PLOT_HEIGHT,
    title="Named H6 Cylinder Lift Is Not Raw Residue Supply",
    x_axis_label="common-box residue supply",
    y_axis_label="observed lift",
    toolbar_location="above",
)
style_plot(p)
for marker, row_label, color in [
    ("circle", "(317,184)", OKABE_ITO["blue"]),
    ("square", "(317,190)", OKABE_ITO["orange"]),
]:
    sub = cylinder_lift[cylinder_lift["row"] == row_label]
    p.scatter(
        "supply",
        "lift",
        source=ColumnDataSource(sub),
        marker=marker,
        size=11,
        color=color,
        legend_label=row_label,
    )
p.add_tools(
    HoverTool(
        tooltips=[
            ("label", "@label"),
            ("incoming ones", "@incoming_ones"),
            ("supply", "@supply"),
            ("lift", "@lift{0.0}"),
        ]
    )
)
move_legend_right(p)
show(p)
"""
    ),
    md(
        r"""
## Layer 5: Same-Cylinder Integer Bias

After conditioning on the same canonical rooted cylinder, actual integer
windows still differ from symbolic completions.

This matters because it avoids a false positive: maybe a cylinder has high lift
only because it is easy to realize.  The same-cylinder test asks a cleaner
question:

```text
inside this exact rooted cylinder,
does integer supply choose different completions than uniform symbolic supply?
```

The answer is yes for the important named cylinders.  Integer records have much
higher low-loss rates in several cases.  Some neutral cylinders remain, which
is good: the effect is structured, not just a reporting artifact.
"""
    ),
    code(
        r"""
same_cylinder_rows = SUMMARY_DATA["same_cylinder"]
same_cylinder = pd.DataFrame(same_cylinder_rows)
display(same_cylinder)

labels = list(same_cylinder["spec"])
source = ColumnDataSource(same_cylinder)
p = figure(
    x_range=labels,
    width=PLOT_WIDTH,
    height=PLOT_HEIGHT,
    title="Same-Cylinder Low-Loss Rate: Integer vs Symbolic",
    x_axis_label="named rooted cylinder",
    y_axis_label="rate of loss <= 3",
    toolbar_location="above",
)
style_plot(p)
p.vbar(
    x=dodge("spec", -0.18, range=p.x_range),
    top="int_loss3",
    width=0.32,
    source=source,
    color=OKABE_ITO["blue"],
    legend_label="integer",
)
p.vbar(
    x=dodge("spec", 0.18, range=p.x_range),
    top="sym_loss3",
    width=0.32,
    source=source,
    color=OKABE_ITO["orange"],
    legend_label="symbolic",
)
p.xaxis.major_label_orientation = 1.0
p.add_tools(HoverTool(tooltips=[("spec", "@spec"), ("int n", "@int_n"), ("sym n", "@sym_n")]))
move_legend_right(p)
show(p)
"""
    ),
    md(
        r"""
## Layer 6: Finite-Window Visibility And The Entry-Scale Reframe

The visibility lower bound was the missing intermediate law:

```text
uniform fixed-row symbolic law
  -> exact finite-window visibility law
  -> actual forward trajectory-window law
```

The first lower-bound probe taught us what not to do.  Raw visible-start counts
can saturate or become residue-position dominated.  The more useful object is
the one-sided entry:

```text
first x >= L_F(b) with x == r_b mod 2^n.
```

The surprise is the scale gap.  In same-cylinder comparisons at length 317,
integer windows have first entries at actual seed scale.  Symbolic completions
in the same canonical cylinder, even after matching integer Haar-root offsets,
still have first entries near `2^316`.
"""
    ),
    code(
        r"""
entry_scale_rows = SUMMARY_DATA["entry_scale"]
entry_scale = pd.DataFrame(entry_scale_rows)
display(entry_scale)

labels = list(entry_scale["spec"])
source = ColumnDataSource(entry_scale)
p = figure(
    x_range=labels,
    width=PLOT_WIDTH,
    height=PLOT_HEIGHT,
    title="First Visible Entry Scale In Same Rooted Cylinders",
    x_axis_label="named rooted cylinder",
    y_axis_label="entry bits q50",
    toolbar_location="above",
)
style_plot(p)
p.vbar(
    x=dodge("spec", -0.25, range=p.x_range),
    top="integer",
    width=0.22,
    source=source,
    color=OKABE_ITO["blue"],
    legend_label="integer observed",
)
p.vbar(
    x=dodge("spec", 0.0, range=p.x_range),
    top="rooted",
    width=0.22,
    source=source,
    color=OKABE_ITO["orange"],
    legend_label="symbolic rooted",
)
p.vbar(
    x=dodge("spec", 0.25, range=p.x_range),
    top="offset",
    width=0.22,
    source=source,
    color=OKABE_ITO["green"],
    legend_label="symbolic offset-matched",
)
p.xaxis.major_label_orientation = 1.0
p.add_tools(
    HoverTool(
        tooltips=[
            ("cylinder", "@full"),
            ("integer q50/q90", "@integer{0.0}/@integer_q90{0.0}"),
            ("rooted q50/q90", "@rooted{0.0}/@rooted_q90{0.0}"),
            ("offset q50/q90", "@offset{0.0}/@offset_q90{0.0}"),
        ]
    )
)
move_legend_right(p)
show(p)
"""
    ),
    md(
        r"""
## Layer 7: Lemma Structures And The Correction Budget

The candidate lemma stack is:

| lemma | role | current state |
|---|---|---|
| A | row supply is Bernoulli / large-deviation first order | stable empirical background |
| B | conditional local-minimum count `$m$` is fixed-row-like | no hidden AB alternation found |
| C | high floor is low Haar loss | symbolic route, still useful |
| D | integer supply has rooted cylinder concentration | live, now entry-scale refined |
| E | favored cylinders do not support enough dangerous low-loss tail | hard target |

The current practical replacement for a naive Lemma D is a combined channel:

```text
rooted cylinder / integer-tree measure
  + conditioned Haar low-loss tail
  + low-rho displacement control
  + entry-scale residue sieve
  + correction-budget filter
```

The correction-budget layer asks a different question from cylinder supply:
even if a high-floor word is supplied, can it carry enough additive correction
for cycle closure?  The plotted `Xi/R` maxima are still below `1` in these
integer scans.
"""
    ),
    code(
        r"""
correction_rows = SUMMARY_DATA["correction_budget"]
correction = pd.DataFrame(correction_rows)
display(correction)

p = figure(
    width=PLOT_WIDTH,
    height=PLOT_HEIGHT,
    title="Correction Budget: Top Observed Xi/R Remains Below Closure",
    x_axis_label="row length n",
    y_axis_label="top Xi/R (log scale)",
    y_axis_type="log",
    toolbar_location="above",
)
style_plot(p)
source = ColumnDataSource(correction)
p.line(
    "n",
    "top_xi_r",
    source=source,
    color=OKABE_ITO["blue"],
    line_dash="solid",
    line_width=2.5,
    legend_label="top Xi/R",
)
p.scatter("n", "top_xi_r", source=source, color=OKABE_ITO["blue"], size=9)
p.line(
    [60, 330],
    [1, 1],
    color=OKABE_ITO["red"],
    line_dash="dashed",
    legend_label="cycle closure Xi/R=1",
)
p.yaxis.formatter = NumeralTickFormatter(format="0.0e")
p.add_tools(
    HoverTool(tooltips=[("row", "@row"), ("matched", "@matched"), ("top Xi/R", "@top_xi_r")])
)
move_legend_right(p)
show(p)
"""
    ),
    md(
        r"""
## Current Synthesis

The useful reframe is:

```text
integer trajectories do not merely prefer a rooted cylinder.
They prefer a rooted cylinder at an unusually low one-sided entry residue.
```

This explains why naive symbolic sampling misses the effect.  A random
length-317 word in a fixed parity class naturally enters around the full
`2^317` modulus scale.  The integer windows in the named cylinders enter at
observed seed scale, around `2^38` to `2^90`.

That is both good and hard:

- good, because it is real structure rather than noise;
- hard, because the event is hundreds of bits below the symbolic residue scale;
- actionable, because it suggests a finite automaton / dynamic program over
  parity residues, Haar-root constraints, and entry-scale caps.
"""
    ),
    code(
        r"""
display(pd.DataFrame(SUMMARY_DATA["approaches"]).rename(
    columns={"what_it_tested": "what it tested", "next_use": "next use"}
))
"""
    ),
    md(
        r"""
## Reproducibility Hooks

The notebook loads a small curated summary from:

```text
data/integer_cylinder_program_summary.json
```

That file is generated by:

```bash
uv run python tools/build_integer_cylinder_program_notebook.py
```

The current source reports are:

```text
working_data/cylinder_supply/two_sided_cylinder_lift_317_184_H6_30k_seed20260605.md
working_data/cylinder_supply/two_sided_cylinder_lift_317_190_H6_50k_seed20260605.md
working_data/cylinder_supply/cylinder_residue_supply_h6_named_1k_controls_seed20260605.md
working_data/cylinder_supply/cylinder_integer_bias_danger_317_184_30k_seed202606062.md
working_data/cylinder_supply/cylinder_integer_bias_danger_317_190_50k_seed202606063.md
working_data/cylinder_supply/cylinder_visibility_bias_317_184_floor12_30k_sym2k_seed202606062.md
working_data/cylinder_supply/cylinder_visibility_bias_317_190_floor12_50k_sym2k_seed202606063.md
working_data/cylinder_supply/correction_budget_bounds_panel_65_401_50k_seed20260606.md
```

The two newest entry-scale probes need the fixed-floor convention:

```bash
uv run python tools/probe_cylinder_visibility_bias.py \
  --row 317,184 --scan 38:96:30000 --stop-floor-bits 12 \
  --symbolic-samples 2000 \
  --output working_data/cylinder_visibility_bias_317_184_floor12_30k_sym2k_seed202606062.md \
  --seed 202606062

uv run python tools/probe_cylinder_visibility_bias.py \
  --row 317,190 --scan 38:96:50000 --stop-floor-bits 12 \
  --symbolic-samples 2000 \
  --output working_data/cylinder_visibility_bias_317_190_floor12_50k_sym2k_seed202606063.md \
  --seed 202606063
```

The next notebook-worthy visual should come from the modular/automaton count:
for fixed `(C,B)`, estimate or exactly count

```text
Pr_symbolic(first visible entry <= 2^B
            and canonical rooted cylinder = C
            and low Haar loss / high floor).
```
"""
    ),
]


def main() -> None:
    """Write the notebook."""
    SUMMARY_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    SUMMARY_DATA_PATH.write_text(
        json.dumps(SUMMARY_DATA, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    NOTEBOOK_PATH.parent.mkdir(parents=True, exist_ok=True)
    notebook = new_notebook(
        cells=cells,
        metadata={
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            },
            "language_info": {
                "name": "python",
                "pygments_lexer": "ipython3",
            },
        },
    )
    nbformat.write(notebook, NOTEBOOK_PATH)
    print(f"wrote {SUMMARY_DATA_PATH}")
    print(f"wrote {NOTEBOOK_PATH}")


if __name__ == "__main__":
    main()
