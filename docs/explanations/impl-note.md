# Explainer Notebook Series — Implementation Note

**Date:** 2026-07-06
**Author:** Aaron K. Solomon
**Status:** Working draft — governs design decisions for the Layer 0/1/2 explainer notebooks

---

## 1. Goal and Principles

Build three interactive explainer notebooks (`layer0`, `layer1`, `layer2`). These are the
primary artifacts; standalone markdown docs are derived from them after the notebooks are clean.

### 1.1 Audience and Tone

**Audience:** Professional adults with a science or mathematics background. Undergraduate
mathematics (calculus, linear algebra, discrete math, basic number theory) is assumed without
preamble. Graduate-level background is not assumed.

**These are explanation documents, not educational ones.** The distinction matters:
an educational document builds concepts from scratch for a learner. An explanation document
communicates what has been done and why to a reader who already has the tools to follow the
argument. Definitions appear to fix notation, not to teach. Proofs are sketched for
transparency, not constructed step-by-step for a student audience.

**Tone:** Direct and technical. Write as if presenting results to a colleague in a related
field — someone who will find condescension more off-putting than density. Avoid phrases that
signal the reader needs help following along ("Notice that…", "Recall that…", "It is easy
to see…", "The goal is to…", sentences that re-explain what the immediately preceding
equation already states). Terms may appear in a sentence before they are formally defined if
context makes their meaning clear.

**Design principles:**

1. **Code as explanation.** Every function visible in a notebook cell should be short,
   named clearly, and readable without context. Larger or more technical computations live
   in an external module and are imported — the notebook cell becomes a one-liner call.
   Code blocks in the notebook demonstrate ideas, not implementation details.

2. **Reuse first, build second.** The existing `collatz` package already covers parity
   words, cyclic profiles, AB words, cocycle profiles, CF convergents, and Bokeh themes.
   Audit what exists before writing anything new. New code is written only for concepts
   not yet in the package.

3. **Bokeh throughout.** All interactive and inline figures use Bokeh. No matplotlib in
   the explainer notebooks (matplotlib stays in `plot_utils.py` for non-explainer work).
   Establish the visual style in a single `theme` module and apply it everywhere.

4. **Legends always outside the plot area.** Every figure factory must call
   `p.add_layout(legend, position)` where `position` is `'below'`, `'right'`, `'above'`,
   or `'left'`. Legends must never float inside the plot area where they clip data or
   overlap renderers. Use `orientation="horizontal"` for `'below'`/`'above'` panels.
   The `_style_legend(p, t, location=...)` helper in `render.py` enforces this.

4. **Uniform table display.** All data tables use pandas `DataFrame` styled via
   `display_utils.style_research_table` or the new explainer variant of it. No raw
   `print` dumps in final cells.

5. **Notebook size discipline.** Keep computation cells short. If a function is more than
   ~15 lines of body, it belongs in the external module. For new explainer notebooks,
   reproducible Bokeh figure outputs may be omitted
   at creation. Preserve existing outputs unless an output-cleanup pass is
   explicitly authorized; regenerate figures from saved data without silently
   launching new research.

---

## 2. Existing Code to Reuse

### 2.1 Core mathematics — `collatz/`

| Module | What it provides | Explainer use |
|---|---|---|
| `cycles.py` | `cyclic_numerator`, `cyclic_rotations`, `cycle_coordinate_vector`, `canonical_parity_vector` | AB word profile in all three notebooks |
| `cycles.py` | `ab_word` (if present) or `abtree.ab_cocycle_profile` | AB word construction in Layer 0 |
| `ab_green.py` | `ab_cocycle_profile`, `cyclic_cocycle_profile`, `cocycle_defect` | Layer 0 AB profile; Layer 2 Green response |
| `cycle_bounds.py` | `convergents_and_semiconvergents`, `log2_three_bounds` | Layer 1 CF tree; Layer 0 threshold |
| `math_utils.py` | Basic arithmetic helpers | Throughout |

### 2.2 Display — `collatz/display_utils.py` and `collatz/plot_utils.py`

| Symbol | What it provides |
|---|---|
| `apply_cycle_dark_theme(p)` | Standard dark Bokeh theme; reuse as-is in explainer figures |
| `CYCLE_DARK_BG`, `CYCLE_AXIS_COLOR`, `CYCLE_LINE_COLOR`, `CYCLE_MIN_COLOR`, `CYCLE_MAX_COLOR`, `CYCLE_GAP_COLOR` | Color palette; extend with explainer-specific colors |
| `plot_cycle_profile(seq)` | Ready-made cyclic profile plot; use directly in Layer 0/1 |
| `plot_cycle_sawtooth(b_ab)` | AB sawtooth view; use in Layer 0 |
| `style_research_table(frame)` | Base pandas Styler for data tables; extend for explainers |

### 2.3 Probe data

Some Layer 2 figures need specific row data (parent-anchor constants, reflected cut indices,
centered walk arrays) that are most cleanly sourced from existing probe scripts. Where probe
output CSVs are already in `working_data/abc_layer2/`, load them directly rather than
recomputing. For small demonstration rows (n ≤ ~200) compute fresh in-notebook.

---

## 3. New Code — `collatz/explainers/`

Create a new subpackage `collatz/explainers/` with the modules below. Each module is
imported by one or more explainer notebooks. Functions are short, typed, and documented
with a one-line docstring stating what they return (not how they work — that goes in the
notebook prose).

### 3.1 `collatz/explainers/rotation.py`

Rotation coding and cylinder interval machinery for Layer 1 figures.

```
beatty_support(n, u)              → list[int]           # σ_j = floor(j*n/u) for j=0..u-1
support_gaps(n, u)                → list[int]           # g_j = σ_{j+1} - σ_j, values in {1,2}
fractional_phases(n, u)           → list[float]         # {j * n/u mod 1} for j=0..u-1
cf_parent(n, u)                   → tuple[int,int]      # (P, Q_par) with Q_par*n - P*u = 1
active_phase(n, u)                → int                 # p = P + 2
semiconvergent_chain(n0,u0,depth) → list[tuple[int,int]]# rows (n_k, u_k) for k=0..depth
cylinder_interval(word, s)        → tuple[float,float]  # (A_w(s), B_w(s)) for a gap word
wall_depth(j, n, u)               → int                 # δ = (j-1)*n - (p-2)*u
main_cylinder_width(n, u)         → int                 # M = 8u - 5n
```

Wraps / extends `cycle_bounds.convergents_and_semiconvergents`; does not duplicate it.

### 3.2 `collatz/explainers/christoffel.py`

Binary run-skeleton and centered walk machinery for Layer 2 figures.

```
ab_run_skeleton(n, u)             → list[int]           # c_i in {0,1}; len = 2n-3u
centered_walk(c, lambda_star)     → list[float]         # C_j cumulative; C_0=0
lambda_star()                     → float               # ρ* = log(4/3)/log(9/8)
endpoint_root_set(c)              → list[int]           # indices i with C_{i+m} < C_{i+t} for all 0<t<m
is_endpoint_root(c, i)            → bool
reflected_cut_index(n, u, h)      → int                 # run index i_h for entrance offset h
```

### 3.3 `collatz/explainers/layer2.py`

Active interval, clearance, and three-term decomposition for Layer 2 computations.

```
ab_floor(n, u)                    → Fraction            # m_A from ab_cocycle_profile
parent_anchor_constants(n, u)     → tuple               # (Pi_star, C_star)
clearance_psi(n, u, h)            → float               # Ψ(h) = μ*m_A - x_2 - χ
three_term_decomposition(n, u, h) → dict                # {G_prof, sigma_delta, T_drift, Psi}
forbidden_arc_radius(n, u)        → float               # R = max_{L in D} {L*alpha}
dangerous_lengths(n, u)           → list[int]           # L in D (affine-barrier set)
```

Wraps `ab_green.ab_cocycle_profile` and the segment transport routines already in probe
scripts; extracts just what the explainer notebook needs.

### 3.4 `collatz/explainers/render.py`

Bokeh figure factories for all explainer-specific visualizations. Each function returns a
Bokeh `figure` object (or `gridplot` layout) ready for `show()`. The notebook cell is a
one-liner; all rendering logic lives here. Every factory accepts a `theme` keyword
(`"dark"` or `"light"`) with default `"dark"` for notebooks; pass `"light"` when exporting
figures for the standalone markdown docs.

```
make_figure(title, *, w, h, theme)                      → figure  # base factory
apply_explainer_theme(p, theme)                         → figure  # apply bg/axis/grid
rotation_circle(n, u, *, theme, highlight_cylinder=True)→ figure
support_gap_bar(n, u, *, theme)                         → figure
cf_tree_diagram(n, u, depth=4, *, theme)                → figure
ab_profile_plot(n, u, *, theme)                         → figure  # wraps plot_cycle_profile
survivor_strip_diagram(n_range, *, theme)               → figure
centered_walk_plot(c, root=None, *, theme)              → figure
forbidden_arc_diagram(n, u, h, *, theme)                → figure
run_skeleton_graph(n, u, *, theme)                      → figure
valley_band_demo(n, u, *, theme)                        → figure
```

### 3.5 `collatz/explainers/__init__.py`

Re-exports the most commonly used symbols so notebooks can do a single import:

```python
from collatz.explainers import (
    beatty_support, support_gaps, fractional_phases,
    cf_parent, active_phase, main_cylinder_width,
    ab_run_skeleton, centered_walk, endpoint_root_set,
    ab_floor, clearance_psi, forbidden_arc_radius,
    rotation_circle, support_gap_bar, centered_walk_plot,
    forbidden_arc_diagram, ab_profile_plot,
    DARK, LIGHT,   # theme sentinels
)
```

---

## 4. Display Standards

### 4.1 Color palette — design rationale

**Requirements:**
1. Distinguishable under deuteranopia, protanopia, and tritanopia (the three main forms of
   color vision deficiency, collectively affecting ~8–10% of the male population).
2. Sufficient contrast against both dark notebook backgrounds and light document backgrounds.
3. No semantic distinction relies on color alone — every role also has a secondary visual cue
   (line style, marker shape, or fill pattern).

**Hue source — Okabe-Ito / `bokeh.palettes.Colorblind[8]`.**
This palette was designed to be distinguishable under all common color vision deficiencies
by separating roles across hue AND luminance. Hues are drawn from it and kept stable across
both themes; only luminance is adjusted per background.

**WCAG contrast targets.**
For standalone color elements (color is the only cue): 4.5:1 (WCAG AA, `1.4.3`).
For elements always paired with a secondary cue (shape or line style): 3:1 minimum
(WCAG graphical elements, `1.4.11`). Grid and decorative lines are exempt.

**Dual palette — same hue, luminance-shifted per background.**
Contrast ratios measured against `#070707` (dark) and `#f8f8f8` (light).

| Semantic role       | Dark-bg color | CR:dark | Light-bg color | CR:light | Secondary cue     |
|---|---|---|---|---|---|
| Orbit / profile     | `#56B4E9` sky blue   | 8.2 ✓ | `#0072B2` deep blue    | 4.9 ✓ | solid line         |
| AB floor / marker   | `#44C68A` bright green | 8.7 ✓ | `#007A52` deep green | 5.1 ✓ | dashed line / square |
| Valley / minimum    | `#FF7F3F` bright vermillion | 7.5 ✓ | `#B84A00` dark vermillion | 4.9 ✓ | circle marker |
| Active phase        | `#F5C842` bright amber | 11.9 ✓ | `#A07800` dark amber | 3.8 ~ | triangle marker ‡ |
| Forbidden arc       | `#D98CE0` bright purple | 7.9 ✓ | `#8E3FA0` deep purple | 5.9 ✓ | shaded fill        |
| Centered walk       | `#5B9CF6` light indigo | 6.8 ✓ | `#2855A0` deep indigo | 6.8 ✓ | dotted line        |
| Endpoint root       | `#FFB347` light orange | 10.6 ✓ | `#C06010` dark orange | 4.0 ~ | diamond marker ‡  |
| Grid / decorative   | `#2a2a2a` near-black | — | `#cccccc` light gray | — | decorative only    |

‡ Active phase and endpoint root are marginally below 4.5:1 on light backgrounds but are
always rendered with a distinctive marker shape (triangle, diamond) in addition to color,
satisfying the 3:1 graphical-elements standard with a secondary distinguishing cue.

**Note on the existing `CYCLE_*` palette** (`plot_utils.py`): it will not be changed.
The explainer palette is distinct and lives entirely in `collatz/explainers/render.py`.
The two palettes co-exist; notebooks import from `collatz.explainers`.

### 4.2 Theme objects

Two named theme objects are defined in `render.py` and exported as `DARK` and `LIGHT`:

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class ExplainerTheme:
    bg:          str   # figure and border background
    axis_text:   str   # axis labels, tick labels, title
    grid:        str   # grid line color
    # semantic data colors:
    orbit:       str
    ab_floor:    str
    valley:      str
    active:      str
    forbidden:   str
    walk:        str
    root:        str

DARK = ExplainerTheme(
    bg="#070707", axis_text="white", grid="#2a2a2a",
    orbit="#56B4E9", ab_floor="#44C68A", valley="#FF7F3F",
    active="#F5C842", forbidden="#D98CE0", walk="#5B9CF6", root="#FFB347",
)

LIGHT = ExplainerTheme(
    bg="#f8f8f8", axis_text="#111111", grid="#dddddd",
    orbit="#0072B2", ab_floor="#007A52", valley="#B84A00",
    active="#A07800", forbidden="#8E3FA0", walk="#2855A0", root="#C06010",
)
```

`apply_explainer_theme(p, theme)` applies `theme.bg`, `theme.axis_text`, and `theme.grid`
to the figure and returns it. All figure factories call this internally.

### 4.3 Secondary visual cues — mandatory table

Every semantic role uses a secondary distinguishing feature so figures remain interpretable
by someone who cannot distinguish any of the colors.

| Role            | Color (theme-adjusted) | Line style  | Marker shape | Fill |
|---|---|---|---|---|
| Orbit / profile | orbit                  | solid 2px   | —            | —    |
| AB floor        | ab_floor               | dashed 1.5px| square       | —    |
| Valley / min    | valley                 | —           | circle ⌀8px  | —    |
| Active phase    | active                 | —           | triangle ▲   | —    |
| Forbidden arc   | forbidden              | —           | —            | 30% alpha fill |
| Centered walk   | walk                   | dotted 2px  | —            | —    |
| Endpoint root   | root                   | —           | diamond ◆    | —    |

Minimum line width: 1.5px for secondary lines, 2px for primary data lines.
Minimum marker size: 8px (screen), scaled up for doc export.

### 4.4 Figure size standards

- Inline concept figure: `width=700, height=320`
- Circle / square diagram (rotation circle, forbidden arc): `width=480, height=480`
- Wide data figure (support-gap bar, sawtooth): `width=900, height=300`
- Staircase / walk figure: `width=800, height=360`
- Full-page layout: `width=960, height=540`

### 4.2 Table display

All tables use `display_utils.style_research_table` or this explainer variant:

```python
def style_explainer_table(frame, caption=None):
    """Larger font, no index, optional caption for explainer notebooks."""
    styler = style_research_table(frame, hide_index=True, min_width_px=90)
    styler = styler.set_table_styles([
        {"selector": "th", "props": [("font-size", "12px"), ("background-color", "#1a1a2e"),
                                     ("color", "white"), ("padding", "6px 10px")]},
        {"selector": "td", "props": [("font-size", "11px"), ("padding", "4px 10px")]},
    ], overwrite=False)
    if caption:
        styler = styler.set_caption(caption)
    return styler
```

This goes in `collatz/explainers/render.py` alongside the figure factories.

### 4.3 Notebook structure template

Every explainer notebook follows this cell order:

```
[markdown]  Title, audience note, date, one-paragraph summary
[code]      Standard imports (collatz.explainers, bokeh output_notebook, pandas)
[code]      output_notebook(); set up EXPL_THEME confirmation cell
[markdown]  § 1. ... (first topic)
[markdown]  Prose explanation
[code]      Short demonstration or figure call
[markdown]  § 2. ...
...
[markdown]  Summary and what comes next (pointer to next notebook)
```

No bare `print` in final notebook state — use `display(style_explainer_table(df))` or
`show(figure)`. Computation cells that produce intermediate values use `display(value)`
if the value is worth showing, otherwise no output.

---

## 5. Data Sources by Layer

### Layer 0

All data computed fresh in-notebook from `cycles.py` and `cycle_bounds.py`. Row sizes
are small (n up to a few hundred) so no CSV loading needed. The Barina threshold
(2^71) is a literal constant.

### Layer 1

Small rows: compute fresh. For the CF tree diagram, use `cycle_bounds.convergents_and_semiconvergents`
directly. The semiconvergent chain for a chosen seed row is short enough to compute inline.

### Layer 2

- Three-term decomposition on small rows (n ≤ 200): compute fresh via `layer2.py`.
- Centered walk and endpoint-root data for demonstration rows: compute fresh via
  `christoffel.py`.
- For larger rows or audit panels used as evidence, load from existing probe CSVs in
  `working_data/abc_layer2/` using `pandas.read_csv`. Identify the specific CSVs needed
  during notebook development and document them in the notebook header cell.

---

## 6. File Layout

```
collatz/
  explainers/
    __init__.py
    rotation.py       ← Layer 1 mathematics
    christoffel.py    ← Layer 2 run skeleton / walk
    layer2.py         ← Layer 2 clearance / interval / arc
    render.py         ← Bokeh figure factories + table helper + EXPL_THEME

notebooks/
  nb explainers/
    layer0_archimedean_narrowing.ipynb          ← complete
    layer1_sturmian_cylinder_mechanics.ipynb    ← complete
    layer2a_affine_transport.ipynb              ← planned
    layer2b_integer_shadow_pinning.ipynb        ← planned
    layer2c_centered_defect_fence.ipynb         ← planned
    layer2d_endpoint_root_closure.ipynb         ← planned

docs/explanations/
    impl-note.md                    ← this file
    integer-admissibility-explainer.md        ← existing (big-picture reference)
    d1-d3-routing-explainer.md      ← existing
    layer2a-affine-transport.md     ← baseline explainer draft
    layer2b-integer-shadow-pinning.md  ← baseline explainer draft
    layer2c-centered-defect-fence.md   ← baseline explainer draft
    layer2d-endpoint-root-closure.md   ← baseline explainer draft
```

Tests for the new `collatz/explainers/` code go in `tests/test_explainers.py`.
Test only the pure-math functions (rotation, christoffel, layer2 modules) — not the
Bokeh rendering functions.

---

## 7. Build Order and Status

**Completed:**
1. ✅ Scaffolded `collatz/explainers/` with `__init__.py`, `rotation.py`, `render.py`.
2. ✅ Implemented and tested `rotation.py` (beatty_support, support_gaps, cf_parent, active_phase, semiconvergent_chain, main_cylinder_width, integer_depth, wall_zone, etc.).
3. ✅ Implemented `render.py` — DARK/LIGHT themes, all Layer 0/1 figure factories, table helper.
4. ✅ Built Layer 0 notebook (`layer0_archimedean_narrowing.ipynb`) — complete.
5. ✅ Built Layer 1 notebook (`layer1_sturmian_cylinder_mechanics.ipynb`) — complete.

**Layer 2 — In progress:**
6. Write baseline explainer .md documents for each of the four Layer 2 notebooks (see §11).
7. Implement `christoffel.py` — run skeleton, centered walk, endpoint-root set.
8. Implement `layer2.py` — transport formula, Green kernel, clearance decomposition.
9. Extend `render.py` with Layer 2 figure factories.
10. Build Layer 2 notebooks in order: 2a → 2b → 2c → 2d.
11. Add `tests/test_explainers.py` for christoffel.py and layer2.py.
12. Convert notebooks to standalone docs.

---

## 8. Resolved Design Decisions

- **CF tree HoverTool**: plan for `HoverTool` showing convergent values on mouse-over
  in the CF tree diagram. Implement if it fits naturally during Layer 1 build; skip if
  it adds complexity without clarity.

- **Interactive widgets**: add `ipywidgets` as a project dependency (optional group,
  alongside the existing notebook/visualization extras). Use sliders and dropdowns
  throughout the explainer notebooks — row selection, depth parameters, entrance offset h,
  theme toggle. Every interactive figure should have a widget-driven version as the
  primary form and a static fallback for the exported doc.

- **Doc export**: use `bokeh.export_png` for all figure exports when converting notebooks
  to standalone markdown docs. This requires either `selenium` or `playwright` in the
  environment; add `playwright` to the optional visualization dependency group (lighter
  than selenium for this use case). Export resolution: 2× pixel ratio for sharp rendering
  in docs.

## 10. Notebook Testing Protocol

After any edit to a notebook or to `collatz/explainers/`, run the full protocol below before committing.

### 10.1 Required steps

1. **Run all cells in order** — use *Kernel → Restart Kernel and Run All Cells* (not incremental execution). Every cell must complete without raising an exception.

2. **Verify all markdown cells render** — scroll through the notebook and confirm no KaTeX parse-error banner appears beneath any markdown cell. Pay particular attention to:
   - Math delimiters: `$...$` for inline, `$$...$$` for display.
   - Subscripts with command arguments: use braces, e.g. `$\varepsilon_{\min}$` not `$\varepsilon_\min$`.
   - Subscripts with `\mathrm`: use braces, e.g. `$m_{\mathrm{A}}$` not `$m_\mathrm{A}$`.

3. **Verify all figures display** — each `show(...)` or `display(HTML(...))` cell must produce a visible Bokeh figure with correct theming (dark background, labeled axes, legend).

4. **Verify all tables display** — each `display(style_explainer_table(...))` cell must produce a styled table with visible header and data rows.

5. **Verify the interactive widget (§5)** — change the dropdown selection at least twice and confirm the word diagram and profile plot update without error.

### 10.2 Known pitfalls

| Symptom | Likely cause | Fix |
|---|---|---|
| `ImportError` on a function name | New function not exported from `collatz/explainers/__init__.py` | Add to both the `from ... import (...)` block and `__all__` |
| `ValueError` inside a list comprehension | Function raises instead of returning a sentinel on invalid input | Pre-filter with algebraic conditions (`2n−3u ≥ 1`, `2u−n ≥ 1`, `D > 0`) instead of catching inside the comprehension |
| KaTeX parse error banner | Unbraced command in subscript (e.g. `_\min`, `_\mathrm{...}` without outer `{}`) | Wrap subscript content in `{...}` |
| Interactive widget shows no output | `bokeh.io.show()` inside `widgets.Output()` (unreliable) | Use `bokeh.embed.components()` + `IPython.display.HTML()` instead |
| Log-axis figure blank or missing points | `ε ≤ 0` or `NaN` values passed to log-scale renderer | Filter with `if eps > 0` before appending |
| Inaccurate ε for large n | `float64` subtraction cancellation at n ≳ 10^15 | Use `decimal.Decimal` with `prec=50` for ε computation |

---

## 9. Context Note

These explainers document a proof of the Collatz cycle subproblem: that there are no
non-trivial positive integer cycles under the accelerated Collatz map. The core obstruction
chain — Layer 0 Archimedean narrowing through Layer 2 Sturmian/Christoffel integer
constraints — is complete. Notably, the proof closed without requiring the selector-alignment
crux (τ ≥ W) that earlier proof outlines (v4-frozen) treated as the central open problem.
No hard-band candidates survive; the argument is more mechanical than originally anticipated,
running entirely through Green kernel transport and reflected endpoint-root exclusion.

The Collatz conjecture is one of mathematics' most celebrated unsolved problems. Ruling
out non-trivial cycles is one of its two main sub-problems (the other being divergence).
The explainers should convey both the mathematical substance and the significance of what
has been accomplished: a complete geometric obstruction argument reducing the problem to a
finite combinatorial skeleton, solved through layered Archimedean, Sturmian, and
Christoffel mechanics.

---

## 11. Layer 2 Notebook Series — Scope and Content Plan

Layer 2 proves that no integer can cycle, given the structural address delivered by Layer 1
(active phase p = P+2, depth δ = 1 at forcing index j = Q+1). The argument splits naturally
into four notebooks, each self-contained but building on the previous.

**Prerequisites shared across all four notebooks** (not re-derived; stated and referenced):
- Parity words, cycle equation, cyclic numerator ρ(w) — Layer 0
- AB word, AB minimax theorem, floor coordinate m_A, cyclic profile X_t — Layer 0
- Support-gap rotation coding, cylinder structure, CF parent, active phase p — Layer 1

### 11.1 Notebook 2a — Affine Transport and the Green Kernel

*The algebraic engine.*

Every Collatz step is an affine map. Composing these maps along a parity word produces
the transport formula: an entrance value Q at phase b maps to a specific rational q_t(Q)
at any later phase t. The binary run decomposition of the AB word converts this into a
recurrence over run blocks — the recurrence at the core of all Layer 2 arguments.

The two-arc Green kernel K_h measures the signed deviation between the integer shadow and
the AB profile under transport to the active phase. Gate-gap algebra (GG-1/2/3) expresses
K_h as a sum of arc-level contributions. The profile response equations show how K_h
responds to changes in the entrance value.

Key objects: segment parameters (ℓ_t, o_t, c_t), transport formula q_t(Q), binary run blocks,
run-level recurrence, two-arc Green kernel K_h, gate-gap algebra, clearance decomposition.

### 11.2 Notebook 2b — Integer Shadow Pinning

*From an integer cycle to a single fixed value.*

Layer 1 pins the active phase. This notebook pins the entrance value itself. The triangular
address of a parity word encodes a 2-adic suffix structure: when the cycle's minimum root
is small (the low-entry condition), the address bits vanish on a long suffix, and the
shadow on that suffix follows an exact recurrence. The recurrence has a unique 2-adic
fixed point — the suffix singleton r₂(s) — determined entirely by the suffix parity sequence.

The global shadow identity X_t = q_t + A_t·E links the fixed-coordinate profile to the
integer shadow via the lift E. Integer cycles force E = 0 (lift-zero), collapsing
X_t = q_t everywhere on the cycle.

Key objects: triangular address bits ℓ_t, low-entry supply (L2B), zero-address suffix,
suffix singleton r₂(s), global shadow identity, lift E, lift-zero branch.

### 11.3 Notebook 2c — Centered Defect, Source Dominance, and the Fence

*Why the pinned integer can't stay close to the AB profile.*

The centered negative defect G_A^-(w) measures how far the orbit deviates below the AB
envelope. The AB stability cell (floor gate: m(w) ≥ f·m_A; defect gate: G_A^- ≤ σ) is
the region where integer candidates must live. The pullback fence is the phase-by-phase
lower bound the pinned singleton must satisfy everywhere simultaneously.

The backward product source dominance lemma (L2-F24) proves the reflected transport
product is always ≥ 1. The reflected transport orientation lemma (L2-F26) forces a
one-sided sign on the Green kernel at the active phase. Together these establish that the
fence is always exceeded by the AB profile — the integer shadow cannot stay inside
the stability cell.

Key objects: centered defect G_A^-, AB stability cell, pullback fence, backward product
source dominance (L2-F24), reflected transport orientation (L2-F26), finite anchor table.

### 11.4 Notebook 2d — Endpoint Root and the Closure

*The final exclusion argument.*

The endpoint-root set E_ρ* identifies the specific AB phases where the profile achieves
its true minimum — the phases where the stability cell constraint is sharpest. Binary
skeleton compression reduces the full orbit to a run-level Sturmian/Christoffel structure
at these phases. The maximin suffix-clearance criterion (via lower-approximant critical
windows) locates the unique reflected cut at which the integer shadow would need to land.

The closure shows that no hard-band candidates survive: reflected transport orientation
(L2-F26) excludes all candidate entrance values from the endpoint-root band. The
contradiction is assembled: the pinned singleton r₂(s) cannot simultaneously satisfy
the fence lower bound and avoid the reflected orientation exclusion at the active phase.

Key objects: endpoint-root set E_ρ*, binary skeleton compression, maximin suffix-clearance,
lower-approximant critical pairs, reflected cut index, the closure argument, no hard-band
candidates result.
