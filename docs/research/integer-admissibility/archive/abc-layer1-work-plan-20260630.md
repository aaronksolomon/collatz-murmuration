# ABC Program — Layer 1 / Layer 1.5 Work Plan

Date: 2026-06-30  
Status: implementation-facing validation and data collection plan

## Purpose

This document is the working plan for the ABC program Layer 1 / Layer 1.5
effort.

Layer 1 studies the pure AB/Beatty geometry of the minimax word: support, gap
word, local factors, active phases, and Ostrowski-style symbolic descriptors.

Layer 1.5 packages that geometry into a finite symbolic interface usable by the
carry / selector / corridor layers.

The high-level research goal is unchanged:

```text
Layer 1 / 1.5:
  enumerate, classify, and eventually certify the AB/Sturmian symbolic inputs
  that the carry / selector layers can actually see.

Layer C:
  show that those symbolic inputs cannot remain integer-admissible.
```

What has changed is the implementation posture.  The main Layer 1.5 probe
surface already exists.  The near-term job is not to design another large tool
from scratch.  It is to validate conventions, collect durable datasets, and
compress the observed language into theorem-facing classes.

The practical pipeline is now:

```text
implemented reports
  -> reproducible CSV artifacts
  -> stabilized symbolic classes
  -> narrow carry-interface families
  -> exact follow-up rows
  -> theorem-facing certification targets
```

## Scope: Layer 0 survivor band

This Layer 1 / 1.5 work should be scoped to the rows not already discharged by
Layer 0 / the canonical cycle-bound proof.

Write

```math
z = n-u,
\qquad
\varepsilon(n,u) = n-u\log_2 3.
```

The Direct AB Envelope and Barina basin verification exclude AB-supported rows
with

```math
\varepsilon(n,u) > \frac{z}{2^{71}}.
```

So the theorem-facing Layer 1 / 1.5 regime is the near-critical survivor band

```math
0 < \varepsilon(n,u) \le \frac{z}{2^{71}}.
```

Rows outside this band remain useful as controls, regression rows, and broad
regime-map data, but they should not dominate the Layer 1.5 classification
effort.

## Current tool surface

Primary references:

- `docs/research/integer-admissibility/abc-program-directions.md`
- `docs/research/integer-admissibility/ab-layer0-work.md`
- `working_data/ab_layer0_result_summary_20260630.md`
- `docs/research/integer-admissibility/ab-sturmian-n1024-baseline-2026-06-29.md`
- `working_data/ab_sturmian_survey_1024_2048_report_20260629.md`
- `docs/research/integer-admissibility/ab-sturmian-layer-design.md`

Primary tool:

```text
tools/probe_ab_sturmian_layer.py
```

Implemented report surface:

```text
ab-sturmian-foundation
ab-local-factor-language
ab-terminal-factor-exhaustion
ab-active-phase-support
ab-active-phase-summary
ab-factor-carry-interface
ab-row-cn-scan
```

`ab-active-phase-summary` and `ab-row-cn-scan` should now be treated as first
class sweep reports, not side diagnostics.

## Representation contract

The current report-facing AB support convention is

```math
q_j = \left\lfloor \frac{jn}{u} \right\rfloor,
\qquad j=0,\ldots,u-1,
```

with gap word

```math
g_j = q_{j+1} - q_j.
```

The current terminal-factor convention is inherited from the floor-phase carry
core, with terminal index `J` satisfying

```math
q_J < m \le q_{J+1}.
```

The current active-phase reports use the exact centered active-cell machinery
already used in the L5 selector route.  In particular, the active report is not
a proxy support-state atlas; it enumerates exact active cells indexed by

```text
row (n,u), entrance b, phase p.
```

The first task is to validate that all reports use these conventions
consistently and without silent rotation, reversal, wrap, or off-by-one drift.

## What Is Already Known

Current facts from existing runs:

- `ab-active-phase-summary` on the positive-`D` catalog slice with nominal
  `max_n=1024` is already fast enough for routine exploratory use.
- The exact slice currently tops out at row `(485,306)`, not an actual
  `n=1024` positive-`D` catalog row.
- Harmful-middle occupancy is rare in the current baseline.
- The large-row `positive-d-grid` survey suggests the interesting geometry is
  concentrated near the positive-`D` boundary and may disappear deep in the
  interior at theorem-facing gate `C=10`.
- Layer 0 now has a credible, independent off-critical line of attack, so Layer
  1.5 should not spend most of its energy on rows that Layer 0 is likely to
  remove anyway.

This shifts the implementation plan away from "build more report surface" and
toward "collect the right datasets and isolate the few symbolic regimes that
actually matter."

## Working strategy

Use three tracks.

### Track A — Catalog stabilization

Purpose:

```text
Measure how the certified report language grows on the current positive-D
catalog rows, where exact cross-report comparison is easiest.
```

Default reports:

- `ab-sturmian-foundation`
- `ab-local-factor-language`
- `ab-terminal-factor-exhaustion`
- `ab-active-phase-summary`
- `ab-factor-carry-interface`

Default settings:

- row source: `catalog`
- filter: `--positive-d-only`
- summary, not full support, for broad active sweeps
- factor radii: `4,6,8`
- active stride: `8`

Use `ab-active-phase-support` only for focused follow-up rows, not as the
default wide-sweep artifact.

### Track B — Boundary/interior regime map

Purpose:

```text
Map where active cells appear, disappear, or remain massively safe on true
positive-D rows outside the sparse convergent catalog.
```

Default report:

- `ab-row-cn-scan`

Default settings:

- row source: `positive-d-grid`
- centered gate: `10`
- floor gate: `3/20`
- stride: `32` for boundary-offset series, `64+` for coarse scans

The main variables are:

- boundary row `u_{\max}(n) = \lfloor n / \log_2 3 \rfloor`
- boundary offset `\Delta = u_{\max}(n)-u`
- row size `n`

This is now the right wide-sweep surface for testing the practical question:

```text
how quickly does the active-cell / selector geometry collapse away from the
critical edge?
```

### Track C — Exact follow-up rows

Purpose:

```text
Extract full exact descriptors only for the rows that remain interesting after
Tracks A and B.
```

Default triggers:

- harmful-middle occupancy detected
- negative selector gap detected
- new terminal class first appears
- new carry-interface family first appears
- boundary rows whose summary remains unexpectedly close to zero gap

Default report:

- `ab-active-phase-support` with `--entrance-stride 1`

Known initial follow-up rows:

- `(485,306)` from the current baseline
- any row first flagged by the boundary-offset series

## Artifact conventions

Follow repo conventions:

- write durable machine-readable outputs to `working_data/`, especially `.csv`
- keep one maintained summary note for this probe topic
- for detached jobs, use `screen -dmS NAME /bin/zsh SCRIPT`
- redirect stdout and stderr to `working_data/*.stdout.log` and
  `working_data/*.stderr.log`
- record session name, exact script path, log paths, output locations, and a
  status-check command in the summary note

For this topic, use these output families:

```text
working_data/abc_layer1_catalog/
working_data/abc_layer1_boundary/
working_data/abc_layer1_exact/
working_data/abc_layer1_summary_20260630.md
```

## Initial run matrix

The first run matrix should be modestly wide, not implementation-heavy.

### A. Catalog stabilization batch

Run on the positive-`D` catalog with:

- `max_n in {1024, 2048, 5000}` for `ab-active-phase-summary`
- `max_n = 5000` for foundation and local/carry interface snapshots
- `max_n_list = 1024,2048,5000` for terminal-factor exhaustion

Deliverables:

- class counts by cutoff
- stable gap/factor language snapshots
- active summary histograms by cutoff
- carry-interface family tables

### B. Boundary-offset row-cn series

Run `ab-row-cn-scan` on selected positive-`D` boundary rows and a small set of
interior offsets.

Default row family:

```text
n in {1024, 1280, 1536, 1792, 2048, 2560, 3072, 3584, 4096, 5120, 6144, 7168, 8192}
u = u_max(n) - Delta
Delta in {0, 32, 64, 128}
```

This is the right current compromise:

- wide enough to test the boundary/interior story
- still detached-job friendly
- entirely within existing tooling

### C. Exact row follow-up

Do not launch a large exact-support batch immediately.  Start exact stride-1
support dumps only after the summary and row-cn series identify which rows are
actually exceptional.

## What Not To Do Yet

- do not build a new monolithic Layer 1 tool before exhausting the current
  report surface
- do not default to stride-1 active support dumps for wide runs
- do not let broad interior positive-`D` scans replace the theorem-facing
  survivor-band question
- do not treat catalog-only stabilization as the whole story; the
  `positive-d-grid` row-cn surface is now essential

## Immediate deliverables

The next useful outputs are:

1. one catalog summary note linking the CSV snapshots;
2. one boundary-offset summary note linking the row-cn CSV series;
3. exact follow-up rows only for flagged cases;
4. a short theorem-facing read:

```text
which symbolic classes keep appearing,
which classes appear to stabilize,
which rows still exhibit nontrivial active geometry,
and whether that geometry is confined to a very thin boundary regime.
```

---

## Preserved Detailed Directions

The sections below preserve the earlier implementation-facing directions that
were already drafted.  They remain useful as the detailed checklist beneath the
 shorter top-level plan above.

## Current Baseline

Baseline file:

```text
docs/research/integer-admissibility/ab-sturmian-n1024-baseline-2026-06-29.md
```

Caution: this is an implementation/report baseline, not yet the final
theorem-regime survivor-band dataset.  Future batches should always say whether
they are run over:

```text
the full positive-D catalog slice
the AB-supported strip
the Layer 0 survivor band
explicit off-critical controls
```

Known summary from the current baseline:

- nominal cutoff: `n <= 1024`
- actual positive-`D` catalog slice reaches row `(485,306)`
- positive-`D` catalog rows in the slice: `11`
- `ab-active-phase-summary`, `entrance_stride=8`:
  - sampled entrances: `223`
  - exact active cells represented: `225`
  - harmful-middle-nonempty cells: `2`
  - dominant window type: `center-to-cap`
  - dominant corridor type: `singleton-residue`
  - worst selector gap: `-1670` at row `(485,306)`, entrance `88`,
    worst phase `86`
- stride comparison shows close-to-linear scaling and stable throughput near
  `108` to `116` entrances/sec

Immediate interpretation:

```text
The exact active-phase machinery is already fast enough for routine exploratory
sweeps.

The qualitative picture is sparse: harmful-middle occupancy is rare.

The next task is to explain the possible AB/Sturmian states, not merely count
them.
```


## Validation Targets

### V1 — Cross-report convention check

Goal:

```text
Verify that support, gap word, terminal index, active phase, and carry-interface
reports use the same row and phase conventions.
```

Checks:

```text
Every local factor emitted by ab-active-phase-support appears in
ab-sturmian-foundation.

Every terminal factor emitted by ab-terminal-factor-exhaustion appears in
ab-local-factor-language.

Every carry-interface factor class joins to one or more terminal/local-factor
rows.

Every harmful-middle active cell has a foundation/local-factor descriptor.

Every row key is normalized as (n,u), not mixed with a row id or catalog index.
```

Potential failure modes:

```text
phase p used where support index j is expected
terminal J off by one at q_J < m <= q_{J+1}
cyclic wrap gap omitted or doubled
active-phase local context centered at p instead of the corresponding support
coordinate
silent rotation/reversal normalization
```

### V2 — Gap alphabet and count identities

In the theorem slope window, test whether the support gap alphabet is exactly
`{1,2}`.

Expected identities when the gap alphabet is `{1,2}`:

```math
\#\{j:g_j=1\} = 2u-n,
\qquad
\#\{j:g_j=2\} = n-u.
```

Data to collect:

```text
n,u,min_gap,max_gap,gap_alphabet,count_gap_1,count_gap_2,count_other
```

### V3 — Local factor language stabilization

For radii `r = 1,2,3,4,5,6`, track factor classes by cutoff.

Core questions:

1. Do local factor counts stabilize as cutoff grows?
2. Do they stabilize by continued-fraction prefix rather than by row size?
3. Which local factors appear in terminal contexts?
4. Which local factors appear in active contexts?
5. Which local factors support harmful-middle cells?

### V4 — Terminal factor exhaustion

Track terminal classes by cutoff, factor radius, and CF-prefix depth.

Core questions:

1. How many terminal classes occur as `max_n` increases?
2. Do new terminal classes eventually stop appearing for fixed radius and CF
   depth?
3. Which terminal classes map to Lemma F bad-state families?
4. Are the rare harmful-middle cells concentrated in specific terminal classes?
5. Does terminal behavior appear simpler or harder than nonterminal active
   cap-cell behavior?

### V5 — Active cap-cell class stabilization

Track exact active cells by row, entrance, and phase.

Core questions:

1. How many active descriptor families appear as cutoff grows?
2. Which families have negative selector gaps?
3. Which families have harmful-middle-nonempty cells?
4. Which families require full stride-1 entrance scanning?
5. Which families are already visible at stride `8` or `16`?

### V6 — Carry-interface family stabilization

Track the join from AB/Sturmian factor classes to
`build_branch_repel_core(...)` node and edge families.

Core questions:

1. Which terminal/local factor classes map to which carry-state families?
2. Are there new carry-interface families beyond the `n=1024` baseline?
3. Does each AB/Sturmian class map to a unique carry family or to multiple
   families?
4. Are harmful-middle cases concentrated in a small carry-interface frontier?
5. Which carry families require theorem-level symbolic proof extraction?


## Proof-Facing Compression Questions

The current data-collection program should be judged by whether it sharpens the
following questions:

1. Does the local AB/Sturmian factor language stabilize in a small finite list
   for the survivor regime?
2. Does the terminal factor language stabilize even faster than the full local
   language?
3. Are harmful-middle or negative-gap cases confined to a tiny class frontier?
4. Can the carry interface be compressed to a small finite family indexed by
   terminal/local descriptors?
5. Does the boundary/interior `row-cn` split point toward a theorem of the form
   "off critical, active cells disappear or are uniformly safe"?

## Exit Criteria For The Present Layer 1.5 Round

This work round should count as successful if it produces:

1. one validated cross-report convention check;
2. one maintained summary note linking the catalog CSV artifacts;
3. one maintained summary note linking the boundary/interior `row-cn` artifacts;
4. one short exact-row ledger for the genuinely exceptional rows;
5. one theorem-facing compression memo describing which symbolic families still
   appear to matter after the new runs.
