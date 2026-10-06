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

Documentation cadence for alternating theory/code turns:

- `abc-layer1-work.md` is theory-facing and serves as the request surface for
  theory-directed follow-up
- keep one code-side ledger markdown file per code turn in `working_data/`
- each turn ledger should link the exact raw `.csv` outputs, logs, scripts, and
  any prior turn ledger it extends
- keep the operational topic summary note as a stable cross-run index when a
  run family spans multiple turns

Recommended naming pattern:

```text
working_data/<theory_facing_work_title>_session_YYYYMMDD_01.md
working_data/<theory_facing_work_title>_session_YYYYMMDD_02.md
working_data/<theory_facing_work_title>_summary_YYYYMMDD.md
```

For this topic, that means names such as:

```text
working_data/abc_layer1_session_20260630_01.md
working_data/abc_layer1_session_20260701_01.md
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

---

## Append-Only Update: First Sweep Read — 2026-06-30

The first sweep suggests a sharper theorem-facing focus for Layer 1 / 1.5.
The broad finite-language program remains valid, but the current data points
first toward boundary-layer collapse and a small number of exact survivor
families.

The working hypothesis is:

```text
Nontrivial active/carry geometry is concentrated very near the positive-D
boundary u_max(n) = floor(n / log_2 3).  A small positive offset
Delta = u_max(n)-u may already remove sampled centered active cells or make the
row uniformly safe under the current gates.
```

Treat this as a research direction, not a theorem.

## Theorem-Facing Direction Based On Current Data

### T1 — Boundary-layer confinement

Use `ab-row-cn-scan` to test whether active geometry is confined to a thin
boundary layer near

```math
u = u_{\max}(n) = \left\lfloor \frac{n}{\log_2 3} \right\rfloor.
```

The next question is the fine frontier:

```text
For fixed n, at which Delta does sampled active geometry disappear?
```

The theorem-facing possibility is a statement of the form:

```text
In the theorem-regime survivor band, active/carry cells are confined to a
bounded boundary layer, or become uniformly safe beyond a small Delta threshold.
```

### T2 — Exact survivor families

The flagged exact rows so far appear much simpler than a broad local-language
search would suggest.  Track whether exact survivors repeatedly collapse to:

```text
one active phase,
one active local context,
center-to-cap window type,
short consecutive negative-selector-gap entrance block,
small carry-interface table,
no exact harmful-middle cells in the followed support dumps so far.
```

The proof-facing object may therefore be a small family atlas for boundary
survivors rather than a large automaton for all positive-D rows.

### T3 — Continued-fraction family signal

The recurring local context

```text
2-2-1-2-1-2-1
```

should be tracked across the apparent family

```text
(8,5), (65,41), (485,306), (1539,971), (4701,2966)
```

and any next rows in the same family exposed by the catalog.  The theorem-facing
question is whether this is a continued-fraction / semiconvergent family with a
stable active/carry certificate.

## Data Clarification Needed On Existing Dataset

### D1 — Harmful-middle reconciliation

Before using `harmful-middle` as a proof-facing class, reconcile summary-level
counts with exact support dumps.

Current ambiguity:

```text
active summaries report harmful-middle hits;
exact support dumps for followed flagged rows report zero exact harmful-middle
cells so far.
```

Clarify whether the summary hits are different rows, a different definition,
a stride/sample artifact, a row/phase convention mismatch, or a filtering issue.
Codex should choose the lightest repo-native way to locate the exact rows,
entrances, phases, and source files for all current harmful-middle hits.

### D2 — Meaning of no-active-cells-sampled

For boundary scans, distinguish:

```text
no entrances sampled,
entrances sampled but no centered active cells,
active cells existed but failed a gate,
or row skipped by filter.
```

Until this is clarified, use the cautious phrase:

```text
no sampled centered active cells under the current row-cn scan settings
```

not the stronger phrase:

```text
no active cells exist
```

### D3 — Row universe and boundary offset

Every summary claim should record the row universe actually scanned:

```text
positive-D catalog,
positive-D grid,
AB-supported strip,
Layer 0 survivor band,
or explicit control rows.
```

For boundary/interior claims, also record:

```text
u_max(n), Delta = u_max(n)-u, epsilon(n,u), z=n-u,
and whether the row lies in the Layer 0 survivor band.
```

## New Data Collection

Keep the next data collection theorem-facing and lightweight.  Let Codex choose
repo-native scripts, flags, and output schemas.

### N1 — Reconcile harmful-middle hits

Find all existing harmful-middle summary hits and verify them against exact
support where needed.  Output a compact ledger with enough information to know
whether the hit is genuine, definitional, sampled, or mismatched.

### N2 — Fine Delta frontier

Run the boundary scan first for small offsets:

```text
Delta in {0,1,2,3,4}
```

across representative `n` values already used in the first sweep.  Extend to
larger offsets only after the fine frontier is understood.

Primary theorem-facing question:

```text
How thin is the active boundary layer?
```

### N3 — Exact family atlas

Build a compact exact-row atlas for the apparent continued-fraction family:

```text
(8,5), (65,41), (485,306), (1539,971), (4701,2966)
```

Track only proof-relevant descriptors:

```text
continued-fraction prefix,
Delta,
active phase count,
active local contexts,
negative entrance block,
minimum selector gap,
window types,
carry-interface size/family,
exact harmful-middle count.
```

### N4 — Focused stride-1 only after screening

Do not run broad stride-1 support sweeps yet.  Use exact support only for rows
flagged by:

```text
harmful-middle reconciliation,
new negative-selector-gap family,
new carry-interface family,
unexpected active cells beyond the thin boundary layer,
or late-appearing terminal class.
```

### N5 — Maintain a short session ledger


Maintain a separate append-only summary note recording run purpose, row universe,
parameters, outputs, rare cases, and exact follow-up recommendations.

---

## Append-Only Update: Algebraic Mechanisms To Extract — 2026-07-01

The next theory task is to push the current data toward algebraic structure.
Additional data is secondary unless it tests a specific proposed mechanism.
Small rows are irrelevant as examples in themselves; they are useful only if
they expose the same transition process that appears in the true hot-row
regime.

The target regime remains the near-critical hot-row survivor regime, ultimately
with very large `n`, not the finite small-row catalog.  Treat rows such as
`(65,41)` as microscopes for transition dynamics only if they already display
the larger-row mechanism.

The current data suggests the large-row phenomenon is not primarily
`harmful-middle`.  It is a rigid negative-selector-gap boundary-family problem:
active cells survive near the positive-`D` boundary, appear to collapse quickly
as `Delta = u_max(n)-u` increases, and the exact survivor rows show a repeated
local/carry pattern.

## A. Candidate algebraic objects

### A1 — Continued-fraction / semiconvergent family

The first object to try is a continued-fraction family law for rows near

```math
\frac{n}{u} \approx \log_2 3.
```

The repeated row family

```text
(65,41), (485,306), (1539,971), (4701,2966)
```

should be studied as a possible semiconvergent or near-convergent family for
`log_2 3`, not as an arbitrary list of rows.

Theory question:

```text
Can the active survivor rows be parameterized by continued-fraction data of
log_2 3, with the active phase, local context, and entrance block expressed in
that coordinate system?
```

Useful quantities to express algebraically:

```text
n/u as a CF convergent or semiconvergent,
z = n-u,
epsilon = n-u log_2 3,
Delta = floor(n/log_2 3)-u,
active phase p,
negative entrance interval,
active local context,
carry-interface family.
```

A useful outcome would be a symbolic rule of the form:

```text
CF prefix / semiconvergent index
  -> AB local context
  -> active phase coordinate
  -> entrance interval coordinate
  -> carry-interface family.
```

### A2 — Ostrowski transition coordinates

Because the AB word is Sturmian/Beatty, local positions should be expressible
in Ostrowski numeration associated to the continued fraction of the slope.

Theory question:

```text
Is the repeated active local context caused by a bounded Ostrowski carry pattern
rather than by the literal row size?
```

The object to seek is a bounded transition rule on digits:

```text
Ostrowski digits of active phase / terminal index / entrance
  -> bounded carry transition
  -> one of a small number of carry-interface exits.
```

This would be much stronger than an empirical local-factor list, because a
bounded digit rule could plausibly survive into the hot-row regime.

### A3 — Return-word / substitution structure on the gap word

The repeated local context

```text
2-2-1-2-1-2-1
```

should be interpreted as a possible return-word or substitution shadow in the
Sturmian gap word.  The goal is not to count occurrences, but to identify the
renormalized word operation that produces the same active context across rows.

Theory question:

```text
Is the active local context selected by a return map of the Sturmian rotation,
and does that return map have a stable substitution description across the
observed survivor family?
```

Potential proof direction:

```text
show that the active phase lies in a fixed cylinder of the Sturmian shift under
a CF-renormalized coding; then prove the carry-interface behavior on that
cylinder.
```

### A4 — Affine transport cocycle over the AB word

The active reports already contain affine transport data.  Treat this not only
as numerical data, but as a cocycle over the AB/Sturmian word.

The expected form is something like:

```text
state_{j+1} = A(g_j) state_j + b(g_j)
```

or a finite residue/carry version of this over the gap alphabet.

Theory question:

```text
Can the centered active interval and carry residue be propagated by a small
matrix/affine cocycle whose products are controlled by the same Sturmian
renormalization as the gap word?
```

This would connect the AB layer to the carry layer without requiring a large
case-by-case language catalog.

### A5 — Stable two-exit carry graph

The exact survivor rows reportedly collapse to a small carry-interface table.
Treat this as a possible stable graph, not as a statistic.

Theory question:

```text
Is there a finite carry transition graph attached to the active Sturmian
cylinder, with exactly two stable exits or obstruction branches?
```

The desired object is:

```text
active local cylinder
  -> finite residue/carry graph
  -> two stable exits
  -> no persistent integer-admissible branch.
```

If this graph can be written independently of `n` after renormalization, it is a
candidate hot-row certificate.

### A6 — Boundary-layer inequality

The `Delta` behavior should be interpreted as an inequality problem, not merely
a scan result.

Theory question:

```text
Can one prove that, beyond a small positive Delta, the centered active interval
is empty or uniformly safe because the AB envelope/cap separation has a fixed
sign?
```

This would produce a structural decomposition:

```text
Delta >= Delta_0:
  active geometry disappears or is uniformly safe;

Delta < Delta_0:
  only boundary survivor families remain, handled by transition/carry
  certificates.
```

This is the most promising global architecture if the fine-Delta evidence
continues to hold.

## B. How to use row `(65,41)`

Row `(65,41)` should not be treated as meaningful because it is small.  It is
useful only if it is the first clean representative of the larger transition
space.

Use it as a microscope for exact symbolic calculations:

```text
1. write its AB support and gap word;
2. locate the active phase in support index, rotation coordinate, and Ostrowski
   coordinate;
3. identify the local cylinder producing 2-2-1-2-1-2-1;
4. compute the affine/carry transition across that local cylinder exactly;
5. compare the same coordinates against (485,306), (1539,971), and (4701,2966).
```

The test is not whether the rows have similar summaries.  The test is whether
the same transition expression, after renormalization, explains all of them.

If `(65,41)` fails this test, demote it to a toy row and remove it from the
main theorem-facing narrative.

## C. Desired theorem-facing compression

The current data should be pushed toward a statement of the following shape:

```text
For near-critical hot rows, either:

1. the row is off the active boundary layer, so active/carry cells are empty or
   uniformly safe by an envelope inequality; or

2. the row lies in a boundary survivor family controlled by CF/Ostrowski
   transition data, and the associated finite carry graph has no persistent
   integer-admissible branch.
```

This would turn the empirical Layer 1.5 program into an algebraic reduction:

```text
AB/Sturmian row data
  -> CF/Ostrowski transition coordinate
  -> active local cylinder
  -> affine/carry graph
  -> finite obstruction certificate.
```

## D. Theory work before asking for more data

Before requesting another broad run, attempt the following on the current data:

```text
1. express the survivor rows in continued-fraction / semiconvergent coordinates;
2. express the active phase and entrance interval in those coordinates;
3. determine whether 2-2-1-2-1-2-1 is a Sturmian cylinder selected by a return
   map;
4. write the carry-interface transition as a finite graph or affine cocycle on
   that cylinder;
5. decide whether Delta-boundary collapse can be formulated as a sign
   inequality involving epsilon, z, and the centered cap/envelope separation.
```

Only after this attempt should new data be requested, and only to test one of
these specific algebraic mechanisms.

---

The main finding is strong:

For the large survivor rows, the active phase is determined by a continued-fraction parent of log_2 3.
If the parent convergent is P/Q, then:
support index  j = Q + 1
support point  q_j = P + 1
active phase   p = P + 2

## Section D.1–D.2 First Theory Pass — 2026-07-01

This pass begins Section D items 1 and 2 using the current exact-family atlas.
The goal is to express the survivor rows, active phase, and entrance interval in
continued-fraction / semiconvergent coordinates before requesting more data.
Let $\alpha = \log_2 3$. The continued fraction begins:

```text
alpha = [1; 1, 1, 2, 2, 3, 1, 5, 2, 23, ...]

convergents:
  C_2 = 3/2
  C_3 = 8/5
  C_4 = 19/12
  C_5 = 65/41
  C_6 = 84/53
  C_7 = 485/306
  C_8 = 1054/665
```

The large exact-family rows and their CF structure:

```text
(65,41)     = C_5
(485,306)   = C_7
(1539,971)  = C_8 + C_7   (first intermediate after C_8)
(4701,2966) = 4*C_8 + C_7 (fourth intermediate after C_8)
```

Thus these rows are not merely close rational approximants. They are selected
from the convergent / intermediate-convergent tree of $\log_2 3$.

### D.1 — Survivor rows in CF / semiconvergent coordinates

For each survivor row, let the relevant CF parent be the immediate shorter
convergent that generates the observed active coordinate:

```text
row          parent convergent    row type
(65,41)      C_4 = 19/12         next convergent C_5
(485,306)    C_6 = 84/53         next convergent C_7
(1539,971)   C_8 = 1054/665      intermediate C_8 + C_7
(4701,2966)  C_8 = 1054/665      intermediate 4*C_8 + C_7
```

All four rows are boundary rows in the current scan coordinate:
$\Delta = \lfloor n / \log_2 3 \rfloor - u = 0$.

This supports the idea that the exact survivor family lives on the
positive-$\Delta$ boundary and is organized by continued-fraction
parents of $\log_2 3$.

### D.2 — Active phase and support coordinate

The active phase has a simple expression in terms of the parent convergent.
If the parent convergent is $C = P/Q$, then the observed active coordinate is:

- support index: $j = Q + 1$
- support point: $q_j = P + 1$
- active phase: $p = P + 2 = q_j + 1$

Checked against the current atlas:

```text
row          parent P/Q   j=Q+1   q_j=P+1   p=P+2
(65,41)      19/12        13      20         21
(485,306)    84/53        54      85         86
(1539,971)   1054/665     666     1055       1056
(4701,2966)  1054/665     666     1055       1056
```

The floor identity behind this is:

$$q_{Q+1} = \left\lfloor \frac{(Q+1)n}{u} \right\rfloor = P+1.$$

Equivalently, the observed rows satisfy the interval condition:

$$\frac{P+1}{Q+1} < \frac{n}{u} < \frac{P+2}{Q+1}.$$

This explains why the support point at index $Q+1$ is exactly $P+1$.

At this support index, the local gap context is the repeated cylinder
`2-2-1-2-1-2-1` for all four large exact-family rows.

This gives the first concrete algebraic compression:

```text
CF parent P/Q
  -> support index  Q+1
  -> support point  P+1
  -> active phase   P+2
  -> local cylinder 2-2-1-2-1-2-1
```

The active phase is therefore not an empirical row-specific anomaly. It is
apparently the point immediately after the support point immediately after the
parent numerator.

### Entrance interval in parent coordinates

The negative selector-gap entrance interval is naturally expressed as an
interval beginning at the active phase:

```text
row          active phase p    negative entrance interval    interval form
(65,41)      21                21..27                        p..p+6
(485,306)    86                86..96                        p..p+10
(1539,971)   1056              1056..1067                    p..p+11
(4701,2966)  1056              1056..1067                    p..p+11
```

Thus the entrance block is bounded and anchored at the same CF-parent active
coordinate: $\text{negative entrances} = p \,..\, p + L$, with small observed $L$.
The two largest current rows share the same parent convergent $C_8 = 1054/665$,
the same active phase $p = 1056$, and the same negative entrance interval
$1056..1067$.

This suggests that the entrance interval may be controlled by the parent
convergent/cylinder rather than by the full row size. If true, the hot-row
mechanism is a renormalized local transition rule, not a growing empirical
exception.

### Provisional theorem-facing mechanism

The current best algebraic formulation is:

> Boundary survivor rows are generated by selected convergents or intermediate
> convergents of $\alpha = \log_2 3$. For such a row, the active phase is
> determined by a CF parent $P/Q$ via $p = P+2$, with support index $j = Q+1$.
> At this coordinate the AB gap word lies in a fixed Sturmian cylinder
> `2-2-1-2-1-2-1`, and the negative selector-gap entrances form a bounded
> interval starting at $p$.

This is now the main candidate for a hot-row transition-space object.

### Immediate symbolic tasks, no new broad data

Before requesting further sweeps, try to derive:

1. why the support index $Q+1$ for parent $P/Q$ has $q_{Q+1} = P+1$ in these rows;
2. why the local gap cylinder at that index is `2-2-1-2-1-2-1`;
3. why the active phase is $p = q_{Q+1}+1 = P+2$;
4. whether the entrance interval length $L$ is determined by the same parent
   cylinder or by the carry-interface graph;
5. whether the carry-interface size 2 is the finite graph attached to this
   parent cylinder.

If these five points can be derived, the current empirical family becomes an
algebraic transition lemma rather than a heuristic pattern.

## Theoretical evaluation

This is more than a pattern match. It gives a plausible transition coordinate:

$$(P, Q) \mapsto (j, p) = (Q+1,\, P+2)$$

where $P/Q$ is a parent convergent of $\log_2 3$.

The strongest immediate algebraic fact is the floor identity:

$$q_{Q+1} = P+1.$$

That follows once the row $(n, u)$ satisfies:

$$\frac{P+1}{Q+1} < \frac{n}{u} < \frac{P+2}{Q+1}.$$

Then:

$$P+1 < (Q+1)\frac{n}{u} < P+2,$$

so

$$\left\lfloor (Q+1)\frac{n}{u} \right\rfloor = P+1.$$

This exactly matches the observed active support location.
The next theoretical target is to derive the gap cylinder `2-2-1-2-1-2-1`
from the same inequality/continued-fraction parent relation. That would move us

from “observed repeated local context” to “Sturmian cylinder forced by the CF
parent coordinate.”

---

## Append-Only Update: Section D.3 Cylinder Derivation — 2026-07-01

This pass addresses Section D.3:

```text
determine whether 2-2-1-2-1-2-1 is a Sturmian cylinder selected by a return map
```

The answer is yes for the determinant-one parent mechanism currently visible in
the exact survivor family.  The repeated local context is forced by a simple
rotation-cylinder condition.

Let

```math
r = \frac{n}{u},
\qquad
s = r-1,
\qquad
q_j = \lfloor jr \rfloor.
```

Since the survivor rows have `1 < r < 2`, the support gaps satisfy

```math
g_j = q_{j+1}-q_j
    = 1 + \mathbf{1}_{\{\{jr\}\ge 2-r\}}.
```

Equivalently, with

```math
T = 2-r = 1-s,
```

we have

```text
g_j = 2  iff  {jr} >= T
g_j = 1  iff  {jr} <  T
```

Thus every finite gap word is a rotation-cylinder condition on the phase

```math
\theta_j = \{jr\}.
```

### The cylinder for `2-2-1-2-1-2-1`

For slopes in the relevant range

```math
\frac32 < r < \frac85,
\qquad
\text{equivalently}
\qquad
\frac12 < s < \frac35,
```

the centered word

```text
g_{j-3},g_{j-2},g_{j-1},g_j,g_{j+1},g_{j+2},g_{j+3}
= 2-2-1-2-1-2-1
```

is equivalent to the interval condition

```math
s \le \theta_j < 3-4s.
```

Since `s = r-1`, this is also

```math
r-1 \le \theta_j < 7-4r.
```

So the repeated context is the Sturmian cylinder

```math
I_{2212121}(r) = [r-1,\;7-4r).
```

This interval is nonempty exactly when `r < 8/5`, which holds throughout the
near-`log_2 3` regime.

### Why the survivor rows land in the cylinder

Let `P/Q` be the continued-fraction parent associated to a survivor row `(n,u)`.
For the current exact survivor family, the parent relation is

```math
Qn - Pu = 1.
```

Checked examples:

```text
row          parent P/Q       Qn - Pu
(65,41)      19/12            1
(485,306)    84/53            1
(1539,971)   1054/665         1
(4701,2966)  1054/665         1
```

Take the active support index

```math
j = Q+1.
```

Then

```math
jr = (Q+1)\frac{n}{u}
   = \frac{Qn+n}{u}
   = \frac{Pu+1+n}{u}
   = P + \frac1u + r.
```

Therefore

```math
\theta_j
= \{jr\}
= \left\{P+\frac1u+r\right\}
= r-1+\frac1u
= s+\frac1u,
```

provided `s + 1/u < 1`, which holds in the current survivor rows.

To lie in the cylinder `I_{2212121}(r)`, we need

```math
s \le s+\frac1u < 3-4s.
```

The left inequality is automatic.  The right inequality is

```math
\frac1u < 3-5s.
```

Since

```math
s = \frac{n-u}{u},
```

we get

```math
3-5s = 3 - 5\frac{n-u}{u} = \frac{8u-5n}{u}.
```

Thus the cylinder condition becomes the exact integer inequality

```math
1 < 8u - 5n.
```

The observed margins are:

```text
row          8u - 5n
(65,41)      3
(485,306)    23
(1539,971)   73
(4701,2966)  223
```

So the cylinder inclusion is not fragile; the margin grows in the observed
large-row family.

### D.3 lemma candidate

The current determinant-one cylinder lemma is:

```text
If 3/2 < n/u < 8/5, Qn - Pu = 1, j = Q+1, and 8u - 5n > 1,
then the centered local gap context at j is exactly

2-2-1-2-1-2-1.
```

Equivalently:

```text
CF parent determinant relation Qn - Pu = 1
  -> active support index j = Q+1
  -> rotation phase theta_j = r-1 + 1/u
  -> theta_j lies in cylinder [r-1, 7-4r)
  -> local gap context is forced to be 2-2-1-2-1-2-1.
```

This turns the repeated local context from an empirical observation into a
forced Sturmian cylinder for the visible survivor family.

### Hot-row relevance

The condition

```math
8u - 5n > 1
```

is equivalent to

```math
\frac{n}{u} < \frac85 - \frac{1}{5u}.
```

Since

```math
\log_2 3 \approx 1.58496 < 1.6 = \frac85,
```

this condition has increasing room in the true hot-row regime, once the
row belongs to the same determinant-one parent mechanism.

### Remaining theoretical gap

This derivation proves cylinder selection for the currently observed
`Qn-Pu=1` survivor mechanism.  It does not yet prove that every hot-row survivor
must arise from this determinant class.

The next structural target is therefore:

```text
Any boundary survivor row that reaches the negative-selector-gap family must
arise from a CF parent P/Q with Qn - Pu = 1, or from a small finite list of
analogous determinant classes.
```

If that classification can be proved, the current family becomes part of a
structural transition-space theorem rather than an empirical atlas.

---

## Append-Only Update: Section D.4 Carry-Interface Cocycle — 2026-07-01

This pass begins Section D.4:

```text
write the carry-interface transition as a finite graph or affine cocycle on the
forced Sturmian cylinder
```

The current data is not yet enough to write the final carry graph explicitly,
because the report-specific transition constants should be read from the
existing `ab-factor-carry-interface` / `build_branch_repel_core(...)` outputs.
But the algebraic form of the graph can already be isolated.

The key normalization from D.1--D.3 is:

```text
parent convergent P/Q,
row (n,u) with Qn - Pu = 1,
active support index j = Q+1,
support point q_j = P+1,
active phase p = P+2,
forced local cylinder 2-2-1-2-1-2-1.
```

Thus all local carry data should be re-indexed by the entrance offset

```math
h = b-p,
```

not by the absolute entrance `b`.  In the current exact atlas, the negative
selector-gap blocks become bounded local intervals:

```text
row          p       negative b interval      h interval
(65,41)      21      21..27                   0..6
(485,306)    86      86..96                   0..10
(1539,971)   1056    1056..1067               0..11
(4701,2966)  1056    1056..1067               0..11
```

This suggests that the carry-interface is local in the coordinate `h`, and may
stabilize as a finite transition graph attached to the cylinder rather than to
the full row.

### D.4.1 — Affine cocycle form

The carry/transport layer should be represented as an affine cocycle over the
AB/Sturmian word.  Abstractly, each local symbol or support-gap macro-step has
an affine transition

```math
X_{t+1} = A_{\sigma_t} X_t + B_{\sigma_t},
```

where `sigma_t` is either an AB symbol or a support-gap macro-symbol.  In the
current forced cylinder, the relevant macro-word is

```text
2-2-1-2-1-2-1.
```

Therefore the local carry transport across the cylinder has the form

```math
X_{\mathrm{out}}
= A_{2212121} X_{\mathrm{in}} + B_{2212121},
```

where

```math
A_{2212121} = A_1 A_2 A_1 A_2 A_1 A_2 A_2
```

up to the report's chosen left/right composition convention, and

```math
B_{2212121}
= B_1
+ A_1 B_2
+ A_1A_2 B_1
+ A_1A_2A_1 B_2
+ \cdots.
```

The precise `A_g,B_g` values should be taken from the existing transport code,
not redefined here.  The theorem-facing point is that, once the cylinder is
forced, the carry transport is a fixed affine product.  It should not require a
new row-scale computation for each hot row.

### D.4.2 — Residue graph form

The exact carry interface should then be reduced modulo the natural modulus
already emitted by the active/carry reports.  In report notation this involves
transport parameters such as

```text
ell_p, o_p, c_p, Pi_p = 3^{o_p}
```

and the core branch/carry families built by `build_branch_repel_core(...)`.

The finite graph should be viewed as:

```text
node  = normalized entrance offset h plus a residue/carry state;
edge  = one affine transport step or one forced-cylinder product;
exit  = one of the carry-interface families already observed in the report.
```

The observed `carry-interface size = 2` in the exact survivor family suggests a
candidate two-exit graph:

```text
forced cylinder 2-2-1-2-1-2-1
  -> normalized entrance block h=0..L
  -> finite residue/carry graph
  -> two stable exit families.
```

This should be understood as a theorem target, not yet a proved graph.

### D.4.3 — What can be checked without new broad data

The current exact rows already allow a useful internal check.  For each row in

```text
(65,41), (485,306), (1539,971), (4701,2966)
```

translate every negative entrance `b` to `h=b-p`, then compare the
carry-interface records as functions of `h`.  The key question is:

```text
After normalizing by h=b-p and by the CF parent P/Q, do the carry-interface
records become identical or eventually identical across rows?
```

If yes, D.4 becomes a finite local graph lemma.  If no, the next question is
whether the differences are explained by the parent CF level, the determinant
class, or the entrance interval length `L`.

### D.4.4 — Candidate D.4 lemma form

A plausible theorem-facing statement is:

```text
For determinant-one boundary survivor rows with parent P/Q satisfying
Qn-Pu=1, the active coordinate p=P+2 lies in the forced cylinder
2-2-1-2-1-2-1.  In the normalized entrance coordinate h=b-p, the carry-interface
transition over this cylinder factors through a finite residue graph independent
of the ambient row size.  The observed graph has two exit families, and neither
supports a persistent integer-admissible branch.
```

This would extend the D.3 cylinder lemma from AB/Sturmian structure into the
carry layer.

### D.4.5 — Immediate symbolic reduction

The current reduction chain is now:

```text
Qn - Pu = 1
  -> j = Q+1
  -> theta_j = r-1+1/u
  -> local cylinder 2-2-1-2-1-2-1
  -> normalized entrance coordinate h=b-(P+2)
  -> fixed affine cylinder product
  -> finite two-exit carry graph candidate.
```

The remaining work is to identify the exact graph constants from the existing
carry-interface records, not to search for more local AB words.

---

## Append-Only Update: Section D.5 Delta-Boundary Sign Inequality — 2026-07-01

This pass begins Section D.5:

```text
decide whether Delta-boundary collapse can be formulated as a sign inequality
involving epsilon, z, and the centered cap/envelope separation
```

There is a clean first sign inequality.  It does not yet prove the exact
`row-cn` active-cell disappearance, but it gives the correct theorem-facing
coordinate for boundary collapse.

Let

```math
\alpha = \log_2 3,
\qquad
u_{\max}(n) = \left\lfloor \frac{n}{\alpha} \right\rfloor,
\qquad
\Delta = u_{\max}(n)-u.
```

Write

```math
\frac{n}{\alpha} = u_{\max}(n) + \phi_n,
\qquad 0 \le \phi_n < 1.
```

Then for a row at boundary offset `Delta`,

```math
u = u_{\max}(n)-\Delta,
```

and therefore

```math
\varepsilon(n,u)
= n-\alpha u
= \alpha\left(\Delta+\phi_n\right).
```

This is the basic boundary sign relation:

```text
moving one step into the positive-D interior increases epsilon by exactly
alpha = log_2 3, up to the fixed boundary fractional part phi_n.
```

Equivalently,

```math
\varepsilon(n,u_{\max}-\Delta)
= \varepsilon(n,u_{\max}) + \alpha\Delta.
```

Since

```math
z = n-u = n-u_{\max}+\Delta,
```

any slack of the form

```math
\mathcal{S}_\kappa(n,u) = \kappa z - \varepsilon(n,u)
```

changes by

```math
\mathcal{S}_\kappa(n,u_{\max}-\Delta)
= \mathcal{S}_\kappa(n,u_{\max})
  + \Delta(\kappa-\alpha).
```

Thus whenever `kappa < alpha`, the slack has a strictly negative Delta slope.
For the Layer 0 survivor-band gate

```math
\varepsilon(n,u) \le \frac{z}{2^{71}},
```

we have

```math
\kappa = 2^{-71} \ll \alpha.
```

So the survivor-band slack

```math
\mathcal{S}_{2^{-71}}(n,u)
= \frac{z}{2^{71}} - \varepsilon(n,u)
```

obeys

```math
\mathcal{S}_{2^{-71}}(n,u_{\max}-\Delta)
= \mathcal{S}_{2^{-71}}(n,u_{\max})
  - \Delta\left(\alpha-2^{-71}\right).
```

This is a strong monotone sign inequality.  Each unit of `Delta` decreases the
Layer 0 survivor slack by almost exactly `log_2 3`.

### Consequence for the survivor band

For any `Delta >= 1`,

```math
\varepsilon(n,u) \ge \alpha.
```

Thus a positive-Delta row can remain in the Layer 0 survivor band only if

```math
\alpha \le \frac{z}{2^{71}}.
```

Equivalently,

```math
z \ge \alpha 2^{71}.
```

Since in the near-critical regime

```math
z \approx n\left(1-\frac1\alpha\right),
```

this requires roughly

```math
n \gtrsim
\frac{\alpha 2^{71}}{1-1/\alpha}
\approx 1.0\times 10^{22}.
```

So below about `10^22`, the strict Layer 0 survivor band can only contain
`Delta=0` rows.  This is much stronger than the empirical `Delta=4` collapse
seen in small exploratory row-cn scans, but it applies specifically to the
Layer 0 theorem-facing survivor band.

### Interpretation

The boundary offset is not merely a geometric label.  It is an exact epsilon
penalty:

```text
Delta -> Delta+1 adds log_2 3 to epsilon,
while z only increases by 1.
```

Any cap/envelope slack of the general form

```math
\kappa z - \varepsilon
```

therefore collapses with Delta whenever

```math
\kappa < \log_2 3.
```

The Layer 0 gate has an extremely small `kappa`, so its Delta collapse is
immediate except at astronomically large row scale.

### Relation to row-cn boundary collapse

The current `row-cn` scans are not identical to the Layer 0 survivor-band gate.
They test centered active/carry behavior using separate row-cn thresholds.
However, D.5 suggests the form of the desired sign proof.

Look for a centered cap/envelope slack expressible or bounded as

```math
\mathcal{C}(n,u) \le A(n,u) - B\varepsilon(n,u),
```

where the positive `z`-dependence of `A` grows at most linearly with Delta and
with coefficient smaller than `B\alpha`.  Then

```math
\mathcal{C}(n,u_{\max}-\Delta)
\le \mathcal{C}(n,u_{\max}) - c\Delta
```

for some `c>0`, giving a genuine sign-based boundary-layer collapse.

The theorem-facing target is therefore:

```text
derive the centered active-cell slack as a quantity whose Delta derivative has
negative sign because epsilon increases by alpha per boundary step while the
compensating z/cap term grows too slowly.
```

### Candidate D.5 lemma form

A possible theorem-facing statement is:

```text
Let alpha = log_2 3 and Delta = floor(n/alpha)-u.  For any fixed n,
epsilon(n,u_max-Delta) = epsilon(n,u_max) + alpha Delta.  If the centered
active/cap slack is bounded above by kappa z - epsilon with kappa < alpha, then
that slack is strictly decreasing in Delta.  In particular, for the Layer 0
survivor-band slack z/2^71 - epsilon, every positive Delta loses almost alpha
units of slack per step, and positive-Delta survivor rows cannot occur until
z >= alpha 2^71.
```

This does not yet prove the full active-cell collapse used by `row-cn`, but it
identifies the sign mechanism that any such proof should exploit.

---

## Append-Only Update: Second Session Algebra — Determinant Windows — 2026-07-01

The second session strengthens the D.3--D.5 picture.  The determinant-one
mechanism is not just a handful of isolated rows.  It appears on whole
continued-fraction / semiconvergent chains, and positive `Delta` can be
understood as a controlled determinant perturbation.

This gives a more algebraic form of the boundary-layer collapse.

## E.1 — Determinant-one semiconvergent chains

Fix a continued-fraction parent

```math
\frac{P}{Q} \approx \log_2 3.
```

A semiconvergent chain has the form

```math
(n_k,u_k) = (A+kP,\;B+kQ),
```

where the seed satisfies

```math
QA-PB=1.
```

Then every row on the chain satisfies

```math
Qn_k-Pu_k
= Q(A+kP)-P(B+kQ)
= QA-PB
= 1.
```

Thus determinant-one is a chain invariant, not an accidental row property.

This explains why families such as

```text
(149,94), (233,147), (317,200), (401,253), (485,306)
```

can share the same D.3 mechanism: they lie on a common semiconvergent chain
with the same parent.  Likewise, the larger observed rows based on parent
`1054/665` should be read as part of a long determinant-one chain.

The theorem-facing object is therefore:

```text
CF parent P/Q
  + determinant-one semiconvergent chain
  -> fixed active coordinate p=P+2
  -> forced Sturmian cylinder
  -> stable active-side carry interface.
```

## E.2 — Delta as determinant perturbation

Let `(n,u)` be a boundary row satisfying

```math
Qn-Pu=1.
```

Move into the positive-D interior by replacing

```math
u \mapsto u_\Delta = u-\Delta.
```

Then the determinant relative to the same parent becomes

```math
Qn-Pu_\Delta
= Qn-P(u-\Delta)
= Qn-Pu+P\Delta
= 1+P\Delta.
```

So positive `Delta` changes the parent determinant from `1` to

```math
\delta_\Delta = 1+P\Delta.
```

This is a large perturbation even for `Delta=1` when the parent numerator `P`
is large.  This is the algebraic source of boundary collapse in the D.3
cylinder coordinate.

## E.3 — Generalized cylinder window

Let

```math
\delta = Qn-Pu,
\qquad
r = \frac{n}{u},
\qquad
s = r-1,
\qquad
j=Q+1.
```

Then

```math
jr
= (Q+1)\frac{n}{u}
= \frac{Qn+n}{u}
= \frac{Pu+\delta+n}{u}
= P + \frac{\delta}{u}+r.
```

Hence the rotation phase at the candidate active support index is

```math
\theta_j
= \{jr\}
= \left\{s+\frac{\delta}{u}\right\}.
```

The D.3 cylinder for

```text
2-2-1-2-1-2-1
```

is

```math
s \le \theta_j < 3-4s.
```

Since

```math
3-5s = \frac{8u-5n}{u},
```

define the cylinder margin

```math
M = 8u-5n.
```

Then the cylinder condition is equivalent to the Diophantine window condition

```math
\delta \in \bigcup_{m\ge 0}[mu,\;mu+M).
```

For the determinant-one boundary branch, `delta=1`, this reduces to the D.3
condition

```math
1 < M = 8u-5n.
```

For a positive-Delta row relative to the same parent,

```math
\delta_\Delta = 1+P\Delta,
\qquad
M_\Delta = 8(u-\Delta)-5n = M_0-8\Delta.
```

So the same parent cylinder can persist only if

```math
1+P\Delta
\in
\bigcup_{m\ge 0}[m(u-\Delta),\;m(u-\Delta)+M_\Delta).
```

In the no-wrap branch, this becomes

```math
1+P\Delta < M_0-8\Delta,
```

or equivalently

```math
(P+8)\Delta < M_0-1.
```

This is the sharper D.5 sign inequality suggested by the second session.

## E.4 — Semiconvergent depth threshold

Along the chain

```math
(n_k,u_k)=(A+kP,\;B+kQ),
```

the cylinder margin is

```math
M_k
= 8u_k-5n_k
= (8B-5A)+k(8Q-5P).
```

Since

```math
\frac{P}{Q} \approx \log_2 3 < \frac85,
```

we have

```math
8Q-5P>0.
```

So the cylinder margin grows linearly with semiconvergent depth `k`.

For positive `Delta`, the no-wrap cylinder survival condition is

```math
(P+8)\Delta < M_k-1.
```

Equivalently,

```math
k >
\frac{(P+8)\Delta + 1 - (8B-5A)}{8Q-5P}.
```

Asymptotically,

```math
\frac{P}{8Q-5P}
\approx
\frac{\alpha}{8-5\alpha},
\qquad \alpha=\log_2 3.
```

Numerically this is about `21.08`.  Thus the rough positive-Delta survival
threshold is

```text
Delta = 1 requires semiconvergent depth around 21 or larger;
Delta = 2 requires depth around 42 or larger;
Delta = 3 requires depth around 63 or larger;
Delta = 4 requires depth around 84 or larger.
```

This gives an algebraic explanation for the empirical wrinkle that `Delta > 0`
activity can sometimes persist thinly, while still collapsing rapidly in most
small or mid-depth scans.

Positive-Delta activity is not random; in this model it requires late enough
semiconvergents in a long partial-quotient block.

## E.5 — Normalized cylinder-survival function

Define

```math
W_k(\Delta)
= M_k-1-(P+8)\Delta.
```

Using the formula for `M_k`,

```math
W_k(\Delta)
= (8B-5A)-1
  + k(8Q-5P)
  - (P+8)\Delta.
```

In the no-wrap branch,

```text
same-cylinder survival is equivalent to W_k(Delta)>0.
```

This converts boundary-layer collapse into a linear Diophantine window problem:

```text
positive-Delta activity in the determinant-one cylinder requires the
semiconvergent index k to exceed a linear threshold in Delta.
```

## E.6 — Updated theorem-facing mechanism

The current algebraic picture is:

```text
D.3:
  determinant-one parent relation forces the active local cylinder.

D.4:
  active carry-interface appears stable after h=b-p normalization.

D.5 / E:
  positive Delta changes determinant from 1 to 1+PDelta while shrinking the
  cylinder margin by 8Delta.

Therefore:
  boundary collapse is controlled by a linear Diophantine window inequality,
  not merely by empirical disappearance.
```

The strongest current formula is

```math
(P+8)\Delta < M_k-1,
\qquad
M_k=(8B-5A)+k(8Q-5P).
```

This explains both sides of the second-session behavior:

```text
sharp collapse for ordinary shallow rows;
rare thin positive-Delta survival for sufficiently deep semiconvergents.
```

The next theorem-facing task is not a broad scan.  It is to determine whether
all hot-row active survivors must lie in one of these determinant-window
families, or in a small finite list of analogous determinant classes.

---

## Append-Only Update: Current Algebraic Checkpoint And Next Lemmas — 2026-07-01

The current strongest concrete result is the determinant-window mechanism.
It turns the repeated active context from an empirical pattern into an exact
Sturmian cylinder statement for determinant-one CF-parent rows, and it gives a
linear Diophantine window governing positive-`Delta` survival.

### F.1 — Established determinant-one cylinder result

Let

```math
r=\frac{n}{u},\qquad s=r-1,\qquad q_j=\lfloor jr\rfloor.
```

For `1<r<2`, the gap word satisfies

```math
g_j=q_{j+1}-q_j
=1+\mathbf{1}_{\{\{jr\}\ge 2-r\}}.
```

For slopes in the near-`log_2 3` range, the centered context

```text
2-2-1-2-1-2-1
```

is exactly the cylinder

```math
I_{2212121}(r)=[r-1,\;7-4r).
```

If a CF parent `P/Q` satisfies

```math
Qn-Pu=1,
```

then at `j=Q+1`,

```math
\theta_j=\{jr\}=r-1+\frac1u.
```

So the row lies in the cylinder whenever

```math
1<8u-5n.
```

This proves the visible determinant-one survivor family has a forced local
Sturmian context, not merely a repeated sampled context.

### F.2 — Positive-Delta determinant window

For a determinant-one boundary row, replacing `u` by `u-Delta` changes the
parent determinant by

```math
\delta_\Delta=1+P\Delta.
```

The cylinder margin changes by

```math
M_\Delta=8(u-\Delta)-5n=M_0-8\Delta.
```

In the no-wrap branch, same-cylinder survival requires

```math
(P+8)\Delta < M_0-1.
```

Along a semiconvergent chain

```math
(n_k,u_k)=(A+kP,\;B+kQ),
```

with `QA-PB=1`, the margin is

```math
M_k=(8B-5A)+k(8Q-5P).
```

Thus define

```math
W_k(\Delta)=(8B-5A)-1+k(8Q-5P)-(P+8)\Delta.
```

The no-wrap same-cylinder condition is

```math
W_k(\Delta)>0.
```

This is the current sharpest algebraic boundary-collapse law.

### F.3 — Concrete size implication for the `1054/665` parent

For parent

```math
P/Q=1054/665,
```

using seed

```math
(A,B)=(485,306),
```

we have

```math
M_k=23+50k.
```

For `Delta=4`, the no-wrap survival condition is

```math
(1054+8)4 < 23+50k-1,
```

so

```math
k\ge 85.
```

The corresponding row is

```math
(n,u)=(485+1054\cdot 85,\;306+665\cdot 85)=(90075,56831).
```

Thus a `Delta=4` same-cylinder survivor in this parent chain is not expected
until roughly row size `n=90075`.  The mechanism predicts delayed arrival,
not monotone disappearance.

### F.4 — Main next theorem target

The key remaining theorem-facing question is:

```text
Must every hot-row active survivor arise through a CF-parent determinant window?
```

A candidate classification lemma is:

```text
If a hot row has an active negative-gap survivor near a CF-parent coordinate
j=Q+1, then its determinant delta=Qn-Pu must lie in a cylinder window

  delta in [mu, mu+M),  M=8u-5n,

for one of finitely many wrap indices m.  The carry/selector constraints should
then force m=0, or reduce m>=1 to a finite list of exceptional determinant
classes.
```

If this lemma is proved, the active-survivor problem becomes a Diophantine
window problem rather than a broad AB/Sturmian language problem.

### F.5 — Blackboard proof route

The next algebraic attempt should be the converse of D.3:

```text
active survivor
  -> localization near a CF-parent coordinate j=Q+1
  -> determinant phase theta={s+delta/u}
  -> active cylinder condition
  -> determinant window delta in [mu,mu+M)
  -> carry/selector exclusion of most windows.
```

The hard step is the first one: proving that an active survivor must localize
near a CF-parent coordinate, or one of finitely many translated parent
coordinates.  The later steps are now mostly explicit rotation arithmetic.

---

## Append-Only Update: Intrinsic Determinant Window And Arrival Target — 2026-07-01

The determinant-window mechanism can be stated without first assuming a known
CF parent.  This is the cleanest current bridge from Sturmian word structure to
Diophantine classification.

Let

```math
r=\frac{n}{u},
\qquad
z=n-u,
\qquad
q_j=\lfloor jr\rfloor,
\qquad
d_j=jn-q_j u.
```

Then

```math
0\le d_j<u,
\qquad
\{jr\}=\frac{d_j}{u}.
```

For the main active cylinder

```text
2-2-1-2-1-2-1,
```

we have

```math
\{jr\}\in [r-1,\;7-4r).
```

Multiplying by `u` gives the intrinsic window

```math
z\le d_j<7u-4n.
```

Since

```math
7u-4n=z+(8u-5n),
```

write

```math
M=8u-5n.
```

Then the cylinder condition is exactly

```math
z\le d_j<z+M.
```

Equivalently, define

```math
J=j-1,
\qquad
P=q_j-1,
\qquad
\delta_j=d_j-z.
```

Then

```math
\delta_j
=d_j-z
=(jn-q_j u)-(n-u)
=(j-1)n-(q_j-1)u
=Jn-Pu.
```

Thus the active cylinder at index `j` implies the determinant window

```math
0\le Jn-Pu<8u-5n.
```

This removes the need to assume the CF parent first:

```text
active cylinder at j
  -> canonical determinant pair (P,J)=(q_j-1,j-1)
  -> determinant defect delta=Jn-Pu
  -> window 0 <= delta < 8u-5n.
```

The previous determinant-one CF-parent family is the special case

```math
J=Q,
\qquad
P=P_{\mathrm{CF}},
\qquad
\delta=1.
```

### New classification target

The remaining theorem-facing goal is now sharper:

```text
active/carry survivor
  -> main active cylinder, or one of finitely many analogous cylinders
  -> intrinsic determinant window
  -> small determinant defect
  -> CF convergent / semiconvergent arrival mechanism.
```

The determinant pair attached to a cylinder occurrence satisfies

```math
\left|\frac{n}{u}-\frac{P}{J}\right|
=\frac{\delta}{uJ}.
```

If the carry/selector layer forces

```math
2\delta J<u,
```

then

```math
\left|\frac{n}{u}-\frac{P}{J}\right|<\frac{1}{2J^2},
```

so by the standard continued-fraction approximation criterion, `P/J` is a
continued-fraction convergent of `n/u`.  With slightly weaker bounds, `P/J`
should still be a convergent or intermediate convergent.

This suggests the next high-value lemma.

### Carry-smallness lemma target

Try to prove:

```text
For a hot-row active negative-gap survivor in the main cylinder, the determinant

  delta=(j-1)n-(q_j-1)u

is small enough to force P/J into the CF convergent / semiconvergent structure.
```

A strong version is

```math
2\delta(j-1)<u.
```

A weaker but still useful version is that `delta` is bounded by a function of
local carry data rather than by row size.

If this can be proved, the arrival mechanism becomes structural:

```text
active survivor
  -> determinant window
  -> carry-small determinant defect
  -> CF parent or semiconvergent
  -> determinant-window depth law W_k(Delta)>0.
```

This would upgrade the current result from explaining observed determinant-one
families to classifying possible hot-row active survivor families.

---

## Append-Only Update: Carry-Smallness Correction And Split — 2026-07-01

The strong carry-smallness target

```math
2\delta(j-1)<u
```

is too strong.  It already fails for a known determinant-one survivor:

```text
row (1539,971), parent P/J=1054/665, delta=1:
2*delta*J = 1330 > 971 = u.
```

So the Legendre-strength criterion cannot be the main arrival condition.

The useful replacement is a two-branch split inside the intrinsic determinant
window.  For a main-cylinder occurrence, set

```math
J=j-1,
\qquad
P=q_j-1,
\qquad
\delta=Jn-Pu,
\qquad
M=8u-5n.
```

Then

```math
0\le \delta < M.
```

Split this window into:

```text
CF-small branch:      delta*J < u
wide-window branch:   delta*J >= u
```

In the CF-small branch,

```math
\left|\frac{n}{u}-\frac{P}{J}\right|
=\frac{\delta}{uJ}
<\frac1{J^2}.
```

This should force `P/J` into the convergent / semiconvergent approximation
structure, though not necessarily into the stricter Legendre principal-convergent
criterion.

The known determinant-one rows satisfy the CF-small branch:

```text
row          P/J        delta   delta*J < u
(65,41)      19/12      1       12 < 41
(485,306)    84/53      1       53 < 306
(1539,971)   1054/665   1       665 < 971
(4701,2966)  1054/665   1       665 < 2966
```

Positive-Delta delayed rows may fall into the wide-window branch, because

```math
\delta_\Delta=1+P\Delta
```

can be large even when the cylinder window survives.  Therefore wide-window
cases likely require carry/selector exclusion rather than CF approximation
alone.

Updated target:

```text
active/carry survivor
  -> intrinsic determinant window 0 <= delta < M
  -> either CF-small arrival, giving convergent/semiconvergent structure,
     or wide-window branch, requiring carry/selector exclusion or delayed-depth
analysis via W_k(Delta)>0.

---

## Append-Only Update: CF-Small Branch Classification — 2026-07-01

The intrinsic determinant window admits a clean structural split once the
relative support scale is introduced.

For a main-cylinder occurrence, set

```math
J=j-1,
\qquad
P=q_j-1,
\qquad
\delta=Jn-Pu,
\qquad
M=8u-5n,
\qquad
\kappa=\frac{J}{u}.
```

The cylinder gives

```math
0\le \delta<M.
```

The CF-small branch is

```math
\delta J<u,
```

or equivalently

```math
\delta\kappa<1.
```

Thus, at fixed support scale `kappa`, the determinant defect is absolutely
bounded:

```math
\delta<\frac1\kappa.
```

In particular,

```text
J/u >= 1/2  -> delta <= 1
J/u >= 1/3  -> delta <= 2
J/u >= 1/K  -> delta <= K-1
```

So the CF-small branch is a bounded-defect branch, not an unrestricted active
window.

Moreover,

```math
\left|\frac{n}{u}-\frac{P}{J}\right|
=\frac{\delta}{uJ}.
```

The CF-small inequality gives

```math
\left|\frac{n}{u}-\frac{P}{J}\right|<\frac1{J^2}.
```

Therefore `P/J` lies at the convergent / intermediate-convergent approximation
scale for `n/u`.  In the Layer 0 survivor band,

```math
0<\frac{n}{u}-\log_2 3<2^{-71},
```

so for all denominators below the corresponding CF-stability scale, the same
`P/J` is inherited from the continued-fraction / semiconvergent tree of
`log_2 3`.

For fixed coprime `P/J` and fixed determinant defect `delta`, the equation

```math
Jn-Pu=\delta
```

has all solutions on a Diophantine ray

```math
(n,u)=(n_0,u_0)+t(P,J).
```

Thus the CF-small branch has the theorem-facing classification:

```text
main active cylinder
  -> determinant window 0 <= delta < M
  -> CF-small inequality delta*kappa < 1
  -> bounded determinant defect
  -> P/J is convergent/intermediate for n/u
  -> in the survivor band, P/J comes from the CF tree of log_2 3
  -> rows lie on bounded-defect Diophantine rays.
```

This removes the data dependence from the easy branch.  The observed
`delta=1` determinant-one chains are the first bounded-defect rays in this
classification, not isolated examples.

### Wide-window complement

The wide-window branch is the complement inside the active determinant window:

```math
\frac1\kappa\le \delta < M.
```

For this branch to exist at all,

```math
M>\frac1\kappa.
```

Since

```math
M=u(8-5r),
\qquad
\kappa=\frac{J}{u},
```

this is equivalent to

```math
J(8-5r)>1.
```

Near `r=log_2 3`, this requires roughly

```math
J>13.3.
```

This threshold is weak but structural: very small support denominators cannot
support the wide branch.

For positive-Delta determinant-one semiconvergent chains, with

```math
(n_k,u_k)=(A+kP,\;B+kJ),
```

same-cylinder survival and CF-smallness are separate linear conditions:

```math
(P+8)\Delta < M_k-1
```

and

```math
(1+P\Delta)J < B+kJ-\Delta.
```

Thus same-cylinder reappearance can occur much earlier than CF-small arrival.
The intervening region is wide-window and is not resolved by Layer 1.5
Sturmian/CF arithmetic alone.

### Boundary between Layer 1.5 and Layer 2

Layer 1.5 now supplies the intrinsic window and the CF-small classification.
The hard wide-window branch appears to require the actual carry/selector
inequalities, because CF approximation alone no longer forces a small parent
structure.

So the current division of labor is:

```text
Layer 1.5:
  derive active cylinders, determinant windows, CF-small classification,
  and delayed-depth arrival regions.

Layer 2 / carry-selector layer:
  exclude or certify the wide-window branch
  1/kappa <= delta < M,
  where determinant defects are too large for CF-small approximation to decide.
```

The next broad theoretical pause point is therefore justified: the remaining
hard branch should be handed to the carry/selector obstruction layer unless a
new purely Sturmian inequality is found.

---

## Append-Only Update: Remaining Pure Sturmian Work Directions — 2026-07-01

The wide-window branch is not fully a Layer 2 object yet.  Layer 1.5 can still
classify its symbolic arrival geometry.  Layer 2 is needed only after the
Sturmian/Beatty layer has isolated the finite or parametric arrival regions
that the carry/selector layer must obstruct.

### S1 — Active cylinder atlas

The main completed example is

```text
2-2-1-2-1-2-1
```

with cylinder

```math
I_{2212121}(r)=[r-1,\;7-4r)
```

and intrinsic determinant window

```math
0\le (j-1)n-(q_j-1)u<8u-5n.
```

The next purely Sturmian task is to derive the same data for every local gap
word that appears in active/carry reports:

```text
word w
  -> rotation interval I_w(r)
  -> integer window L_w(n,u) <= d_j < U_w(n,u)
  -> determinant-window form after P=q_j-1, J=j-1
  -> CF-small / wide split.
```

Do not enumerate all Sturmian words blindly.  Start from active-relevant words
already emitted by the reports.

### S2 — Active-context finiteness

Prove or test whether, in the near-critical slope window, the active/cap
selection geometry sees only a finite set of local cylinders:

```text
active support coordinate
  -> local word belongs to finite set C_active.
```

This is stronger than generic Sturmian factor complexity.  It would give Layer
2 a finite symbolic input list rather than the full language.

### S3 — Determinant-depth interpretation

For the main cylinder, define

```math
d_j=jn-q_j u,
\qquad
z=n-u,
\qquad
\delta=d_j-z.
```

Then

```math
\theta_j-(r-1)=\frac{\delta}{u},
```

and the cylinder width is

```math
\frac{8u-5n}{u}.
```

So `delta` is literally the integer depth of the orbit inside the active
cylinder:

```text
0 <= delta < M,  M=8u-5n.
```

This interpretation should be generalized to every active cylinder in the
atlas.  The output should be a cylinder-depth coordinate for each symbolic
class.

### S4 — Arrival-region theorem for determinant rays

For a determinant ray

```math
(n_k,u_k)=(A+kP,\;B+kJ)
```

and positive boundary offset `Delta`, Layer 1.5 should characterize where the
same cylinder can reappear and where it remains wide-window.

For the main determinant-one family, same-cylinder survival is

```math
(P+8)\Delta < M_k-1,
\qquad
M_k=(8B-5A)+k(8J-5P).
```

The CF-small condition is

```math
(1+P\Delta)J < B+kJ-\Delta.
```

Thus the wide-window same-cylinder region is the interval

```math
\frac{(P+8)\Delta+1-(8B-5A)}{8J-5P}
< k
\le
P\Delta+\frac{\Delta+J-B}{J}.
```

This is purely Sturmian/Diophantine.  It should be proved and tabulated as an
arrival-region theorem before invoking carry/selector obstruction.

### S5 — Wide-window scaling

For good parents near `log_2 3`,

```math
k_{\mathrm{cyl}}(\Delta)
\sim
\frac{P}{8J-5P}\Delta,
```

while

```math
k_{\mathrm{CFsmall}}(\Delta)
\sim P\Delta.
```

Since `8J-5P` is small for good near-critical parents, the wide-window interval
can be long.  This explains why the hard branch is not a small artifact.  Layer
1.5 should quantify this length as a function of the parent and `Delta`.

### S6 — Arrival atlas deliverable

The concrete Layer 1.5 deliverable should be an arrival atlas:

```text
parent or determinant pair P/J
seed ray (A,B)
active cylinder word w
cylinder interval I_w(r)
determinant window
CF-small threshold
wide-window interval in (k,Delta)
row-size onset for selected Delta values
handoff status: resolved by CF-small classification or requires Layer 2.
```

This atlas is more valuable than another broad row scan because it converts
sampled behavior into symbolic arrival laws.

### S7 — Layer boundary

The current division should be:

```text
Layer 1.5:
  classify active cylinders, determinant windows, CF-small branches,
  and wide-window arrival regions.

Layer 2:
  prove carry/selector exclusion or certification inside the wide-window
  regions that remain after the Sturmian arrival atlas is complete.
```

So the next pause should come after the arrival atlas, not immediately after the
CF-small classification.

---

## Append-Only Update: Arrival-Region Theorem And Probe Target — 2026-07-01

The easiest remaining Layer 1.5 direction gives a concrete theorem for
positive-`Delta` arrival along determinant-one rays.

Let

```math
(n_k,u_k)=(A+kP,\;B+kJ),
\qquad
JA-PB=1,
```

and assume

```math
8J-5P>0.
```

Define

```math
M_k=8u_k-5n_k=(8B-5A)+k(8J-5P).
```

For positive boundary offset `Delta`, replace

```math
u_k\mapsto u_{k,\Delta}=u_k-\Delta.
```

Then the determinant relative to the same parent is

```math
\delta_\Delta
=Jn_k-Pu_{k,\Delta}
=1+P\Delta,
```

and the cylinder margin becomes

```math
M_{k,\Delta}=M_k-8\Delta.
```

For the main cylinder in the no-wrap branch, same-cylinder survival is

```math
0\le \delta_\Delta < M_{k,\Delta},
```

hence

```math
(P+8)\Delta < M_k-1.
```

Equivalently,

```math
k>
\frac{(P+8)\Delta+1-(8B-5A)}{8J-5P}.
```

The CF-small condition is

```math
\delta_\Delta J<u_{k,\Delta},
```

or

```math
(1+P\Delta)J<B+kJ-\Delta.
```

Equivalently,

```math
k>
P\Delta+\frac{J+\Delta-B}{J}.
```

Therefore the wide-window same-cylinder region is exactly the interval

```math
\frac{(P+8)\Delta+1-(8B-5A)}{8J-5P}
<k
\le
P\Delta+\frac{J+\Delta-B}{J}.
```

This is a purely Sturmian/Diophantine Layer 1.5 theorem.  It identifies where
same-cylinder reentry occurs and where it remains too wide for CF-small
classification.

### Scaling

For good parents near

```math
\alpha=\log_2 3,
```

with `P/J approx alpha`,

```math
k_{\mathrm{cyl}}(\Delta)
\sim
\frac{P}{8J-5P}\Delta
=
\frac{P/J}{8-5P/J}\Delta
\to
\frac{\alpha}{8-5\alpha}\Delta.
```

Numerically,

```math
\frac{\alpha}{8-5\alpha}\approx 21.08.
```

Meanwhile,

```math
k_{\mathrm{CFsmall}}(\Delta)\sim P\Delta.
```

Thus for high parents the wide-window interval is long, of order `P Delta`.
This confirms that wide-window behavior is not a tiny finite-row artifact; it
is a genuine parametric handoff region for Layer 2.

### Example: parent `1054/665`

For

```math
P/J=1054/665,
\qquad
(A,B)=(485,306),
```

we have

```math
8B-5A=23,
\qquad
8J-5P=50.
```

For `Delta=4`, same-cylinder onset is

```math
k>\frac{1062\cdot4-22}{50}=84.52,
```

so the first integer depth is

```math
k=85,
\qquad
(n,u)=(90075,56831).
```

CF-small onset is

```math
k>1054\cdot4+\frac{665+4-306}{665},
```

so the first CF-small depth is

```math
k=4217,
\qquad
n=485+1054\cdot4217=4445203.
```

Thus the `Delta=4` same-cylinder wide-window interval for this parent is
approximately

```text
85 <= k <= 4216.
```

### Probe target

No broad scan is needed to test this theorem.  The focused probe is an arrival
atlas check:

```text
for each observed parent/ray P/J, seed (A,B), and Delta:
  compute predicted k_cyl_min;
  compute predicted k_CFsmall_min;
  generate the rows at and around those thresholds;
  verify local cylinder word, determinant defect, CF-small/wide label,
  and active/carry status.
```

This probe does not derive the theorem; it tests whether the active/carry layer
actually follows the Sturmian arrival regions that Layer 1.5 predicts.

---

## Append-Only Update: Potential Layer 1.5 Probe Directions — 2026-07-01

The arrival-threshold check is useful, but it is not the only promising probe.
The next code turn should also look for broader symbolic structure that could
produce genuinely new information, not merely validate one theorem.

### P1 — Active cylinder atlas probe

Collect the local gap words that actually occur in active/carry contexts, then
compute or infer their rotation-cylinder intervals.  For each active-relevant
word, try to produce the same kind of data now known for `2212121`:

```text
word -> cylinder interval -> integer window -> determinant-window form.
```

This should start from active/carry-emitted words, not from a blind enumeration
of all Sturmian factors.

### P2 — Active-context finiteness probe

Test whether the near-critical active/cap selection geometry sees only a small
finite set of local cylinders as row size, parent, and boundary offset vary.
The useful output is a compact table of active local contexts by row family,
Delta, phase/entrance class, and carry-interface family.

### P3 — Arrival atlas probe

Build a small symbolic arrival atlas for the observed parent/ray families.
For each parent, seed ray, and selected Delta, record predicted same-cylinder
onset, predicted CF-small onset, observed local word near thresholds, and
whether the case is CF-small or wide-window.

### P4 — Determinant-depth probe

For each active local context, compute the intrinsic depth coordinate analogous
to

```math
\delta=d_j-(n-u)
```

for the main cylinder.  The goal is to see whether active/carry behavior is
organized by cylinder depth, not by absolute row size or absolute phase.

### P5 — Normalized carry-interface probe

For rows sharing a parent cylinder, normalize entrances by

```math
h=b-p.
```

Compare carry-interface records as functions of `h`, determinant defect, and
cylinder depth.  The goal is to decide whether the apparent two-exit carry
interface is stable after renormalization.

### P6 — Novelty-oriented reporting

Prefer compact tables that reveal new structure over broad row scans.  Each
probe should report:

```text
what symbolic object was tested;
what stabilized;
what varied;
which cases remain unexplained;
which next theorem target or Layer 2 handoff the result supports.
```

---

## Append-Only Update: Session 3 Synthesis — Cylinder Walls And Defect Stratification — 2026-07-01

Session 3 materially strengthens the Layer 1.5 picture.  The symbolic arrival
geometry is no longer just heuristic: the predicted arrival thresholds separate
three observed regimes:

```text
outside-cylinder -> wide-window -> CF-small
```

The main local word transition observed near onset is

```text
2212122 -> 2212121.
```

This suggests that positive-Delta arrival should be understood as a crossing of
a Sturmian cylinder wall, not as the random reappearance of a local word.

### G.1 — Cylinder-wall crossing hypothesis

For the main determinant ray, the pre-onset word appears to be the adjacent
cylinder

```text
2212122
```

and the post-onset word is the active cylinder

```text
2212121.
```

The onset inequality

```math
\delta_\Delta < M_{k,\Delta}
```

is therefore the arithmetic form of a symbolic wall crossing.

Candidate theorem target:

```text
Along a determinant ray, the local word changes from the adjacent cylinder
2212122 to the main active cylinder 2212121 exactly when the determinant-depth
coordinate crosses into the window 0 <= delta < M.
```

More generally, the active-cylinder atlas should be upgraded to a
cylinder-wall graph:

```text
neighboring cylinder -> active cylinder -> neighboring exit cylinder.
```

### G.2 — Cylinder word is not the full carry state

Session 3 also shows that the local word alone is insufficient.  Positive-defect
rows can reenter the same main cylinder `2212121` without reproducing the
negative normalized entrance block seen on determinant-one rows.

Thus the current corrected structure is:

```text
local cylinder
  -> Sturmian arrival class only;

local cylinder + determinant defect + normalized entrance h
  -> carry/selector behavior.
```

The key additional coordinate is the determinant defect / cylinder depth.
For the main cylinder,

```math
\delta=d_j-(n-u)
```

measures integer depth inside the active cylinder:

```math
0\le \delta<M,
\qquad
M=8u-5n.
```

The carry-interface should therefore be studied as a function of

```text
parent P/J, normalized entrance h, determinant defect delta, cylinder depth.
```

### G.3 — Defect-stratified carry hypothesis

The data now suggests a defect-stratified interface:

```text
delta = 1 / determinant-one rays:
  stable normalized negative h-blocks and stable residue/corridor skeleton;

positive-defect same-cylinder rows:
  symbolic cylinder can reappear, but the determinant-one negative h-block does
  not automatically reappear in tested h-windows.
```

This yields the next bridge target:

```text
For the main active cylinder, prove or disprove that determinant-one depth is
special for selector negativity.  Positive-defect wide-window rows may be
selector-safe even when they are symbolically inside the same Sturmian cylinder.
```

A possible theorem form is:

```text
Negative-block defect lemma:
  In the main cylinder, bounded normalized negative entrance blocks persist on
  determinant-one baseline rays.  For positive-defect same-cylinder rows, the
  negative block disappears, shifts outside bounded h, or is governed by a
  separate residue obstruction.
```

### G.4 — Stable residue skeleton versus metric layer

Session 3 supports separating the carry interface into two layers:

```text
stable symbolic/residue skeleton:
  parent, h, local cylinder, residue/corridor class;

row-size metric layer:
  selector-gap magnitude, cap width, transport scale, and sign inequality.
```

This is the likely bridge from Layer 1.5 into Layer 2.  The finite object is not
the raw table of selector gaps, but the normalized residue/corridor skeleton.
The signs and magnitudes should then be controlled by row-size or determinant
defect inequalities.

Candidate abstraction:

```text
(parent, h, delta, cylinder word)
  -> finite residue/corridor state
  -> affine or linear selector inequality
  -> negative block, safe block, or Layer 2 obstruction branch.
```

### G.5 — Current status of Layer 1.5

The following parts are now theorem-grade or near theorem-grade:

```text
AB gap word as rotation coding;
main cylinder 2212121 and its explicit interval;
determinant-one forcing of the main cylinder;
intrinsic determinant window;
CF-small bounded-defect classification;
positive-Delta arrival thresholds;
wide-window interval formula.
```

The following parts are strongly supported but still need proof or targeted
checking:

```text
cylinder-wall transition 2212122 -> 2212121;
active-context finiteness on targeted parent rays;
defect-stratified behavior of normalized h-blocks;
stable residue/corridor skeleton by parent and h;
positive-defect same-cylinder rows becoming selector-safe in tested windows.
```

The remaining hard branch is now sharper:

```text
wide-window same-cylinder rows are symbolically classified by Layer 1.5, but
carry/selector admissibility depends on determinant defect and residue state.
```

Thus the next abstract program is:

```text
Layer 1.5:
  finish cylinder-wall / arrival atlas and determinant-depth classification;

Layer 1.5 -> Layer 2 bridge:
  build defect-stratified normalized carry-interface skeleton;

Layer 2:
  prove selector exclusion or certification for the positive-defect
  wide-window branches.
```

---

## Append-Only Update: Radius-3 Cylinder-Wall Classification — 2026-07-01

The local wall classification around the main active cylinder can be completed
purely algebraically.

Let

```math
r=\frac{n}{u},
\qquad
s=r-1,
\qquad
\frac12<s<\frac35,
\qquad
\theta=\{jr\}.
```

The gap coding is

```math
g_{j+k}=2
\iff
\{\theta+ks\}\ge 1-s.
```

Walls occur when

```math
\{\theta+ks\}=1-s,
```

or equivalently

```math
\theta\equiv 1-(k+1)s \pmod 1.
```

For `k=-3,-2,-1,0,1,2,3`, the wall points in the near-critical slope window
are ordered as

```math
0
<2s-1
<2-3s
<1-s
<s
<3-4s
<2-2s
<1.
```

The centered radius-3 wall partition is therefore:

```text
theta interval        centered word
[0, 2s-1)             1221212
[2s-1, 2-3s)          2121212
[2-3s, 1-s)           2121221
[1-s, s)              2122121
[s, 3-4s)             2212121
[3-4s, 2-2s)          2212122
[2-2s, 1)             1212212
```

Thus the local wall graph around the active cylinder is

```text
2122121  -- theta=s -->  2212121  -- theta=3-4s -->  2212122.
```

In particular, the right-neighbor interval is

```math
I_{2212122}(s)=[3-4s,\;2-2s),
```

not the rougher earlier upper endpoint `1-s`.

### Determinant-depth form

Let

```math
d_j=jn-q_j u,
\qquad
z=n-u,
\qquad
\delta=d_j-z,
\qquad
M=8u-5n.
```

For the main active cylinder,

```math
I_{2212121}(s)=[s,\;3-4s),
```

so

```math
2212121
\iff
0\le \delta<M.
```

The left neighbor is

```math
I_{2122121}(s)=[1-s,\;s),
```

which gives

```math
2122121
\iff
3u-2n\le \delta<0.
```

The right neighbor is

```math
I_{2212122}(s)=[3-4s,\;2-2s),
```

which gives

```math
2212122
\iff
M\le \delta<5u-3n.
```

Therefore the completed local depth classification is

```math
\begin{aligned}
2122121 &\iff 3u-2n\le \delta<0,\\
2212121 &\iff 0\le \delta<8u-5n,\\
2212122 &\iff 8u-5n\le \delta<5u-3n.
\end{aligned}
```

### Positive-Delta wall crossing

Along a determinant-one ray

```math
(n_k,u_k)=(A+kP,\;B+kJ),
\qquad
JA-PB=1,
```

with boundary offset `Delta`,

```math
u_{k,\Delta}=u_k-\Delta,
\qquad
\delta_\Delta=1+P\Delta,
\qquad
M_{k,\Delta}=M_k-8\Delta.
```

The observed transition

```text
2212122 -> 2212121
```

is exactly the wall crossing

```math
\delta_\Delta=M_{k,\Delta}.
```

Before onset:

```math
M_{k,\Delta}\le \delta_\Delta<5u_{k,\Delta}-3n_k,
```

so the word is `2212122`. After onset:

```math
0\le \delta_\Delta<M_{k,\Delta},
```

so the word is `2212121`. The post-crossing condition is

```math
(P+8)\Delta<M_k-1,
```

matching the arrival-region theorem.

### General wall-depth template

For any active-relevant local word `w` with interval

```math
I_w(s)=[A_w(s),B_w(s)),
```

define

```math
\delta_w=d_j-uA_w(s).
```

Then

```math
w\text{ occurs}\iff 0\le \delta_w<u(B_w(s)-A_w(s)).
```

The adjacent wall words are the neighboring intervals in the ordered wall
partition. For the main cylinder:

```text
word = 2212121
left neighbor = 2122121
right neighbor = 2212122
depth = delta = d_j-(n-u)
width = M = 8u-5n
left wall = delta=0
right wall = delta=M
```

This completes the small radius-3 cylinder-wall classification needed before a
focused code check.
---

## Append-Only Update: Wall-Depth Lemma And Active-Context Finiteness Reduction — 2026-07-01

The Sturmian side can be pushed further before additional code.  The general
wall-depth principle is theorem-grade from the definitions, and active-context
finiteness reduces to a concrete determinant-depth localization inequality.

### H.1 — General wall-depth lemma

Let

```math
r=\frac{n}{u},
\qquad
s=r-1,
\qquad
1<r<2,
\qquad
q_j=\lfloor jr\rfloor,
\qquad
d_j=jn-q_j u.
```

Then

```math
0\le d_j<u,
\qquad
\{jr\}=\frac{d_j}{u}.
```

The gap word is rotation-coded by

```math
g_j=q_{j+1}-q_j
=1+\mathbf{1}_{\{\{jr\}\ge 1-s\}}.
```

For a finite centered word

```math
w=(w_{-R},\ldots,w_R)\in\{1,2\}^{2R+1},
```

let `I_w(s)` be a connected cylinder component

```math
I_w(s)=[A_w(s),B_w(s)).
```

Define the integer depth coordinate

```math
\delta_w=d_j-uA_w(s).
```

Then

```math
w\text{ occurs at }j
\iff
0\le \delta_w<u\bigl(B_w(s)-A_w(s)\bigr).
```

Thus every local Sturmian factor gives an integer wall-depth coordinate, and
wall crossings occur exactly at depth `0` or at depth equal to the cylinder
width.

### H.2 — Main-cylinder determinant theorem

For the main active word

```text
2212121
```

in the slope window

```math
\frac12<s<\frac35,
```

the exact cylinder is

```math
I_{2212121}(s)=[s,\;3-4s).
```

Set

```math
\delta=d_j-(n-u),
\qquad
M=8u-5n.
```

Then

```math
2212121\text{ occurs at }j
\iff
0\le \delta<M.
```

Equivalently, with

```math
J=j-1,
\qquad
P=q_j-1,
```

we have

```math
\delta
=d_j-(n-u)
=(j-1)n-(q_j-1)u
=Jn-Pu.
```

Therefore

```math
2212121\text{ occurs at }j
\iff
0\le Jn-Pu<8u-5n.
```

This is stronger than the original determinant-one parent statement: every
main-cylinder occurrence produces an intrinsic determinant window.  The
`Qn-Pu=1` CF-parent family is the special case `Jn-Pu=1`.

### H.3 — Radius-3 wall-neighborhood theorem

The completed local wall graph around the main cylinder is

```text
2122121  -- delta=0 -->  2212121  -- delta=M -->  2212122.
```

More explicitly,

```math
\begin{aligned}
2122121 &\iff 3u-2n\le \delta<0,\\
2212121 &\iff 0\le \delta<8u-5n,\\
2212122 &\iff 8u-5n\le \delta<5u-3n.
\end{aligned}
```

Thus

```math
3u-2n\le \delta<5u-3n
```

if and only if the centered radius-3 word belongs to the wall-neighborhood
triple

```text
{2122121, 2212121, 2212122}.
```

### H.4 — Conditional active-context finiteness

The active-context finiteness problem is now reduced to active-depth
localization.

If active/cap selection implies

```math
3u-2n\le d_j-(n-u)<5u-3n,
```

then the active radius-3 context is one of exactly three words:

```text
2122121, 2212121, 2212122.
```

If active/cap selection further implies

```math
0\le d_j-(n-u)<8u-5n,
```

then the active radius-3 context is exactly

```text
2212121.
```

So the remaining non-Sturmian lemma is not a language enumeration problem.  It
is the determinant-depth localization lemma:

```text
active/cap-selected coordinate
  -> determinant-depth bound near the main wall neighborhood.
```

A likely proof route is:

```text
active/cap contact
  -> near equality of affine endpoint/cap functions
  -> small determinant defect Jn-Pu
  -> support coordinate lies in the wall neighborhood
  -> finite active local contexts.
```

### H.5 — Current theoretical status

The purely Sturmian side now has the following theorem-grade pieces:

```text
general wall-depth lemma;
main-cylinder determinant theorem;
radius-3 wall-neighbor classification;
positive-Delta wall-crossing interpretation.
```

The next theorem-facing target is:

```text
Active-depth localization lemma:
  derive from the active/cap definitions that active-selected coordinates lie
  in the determinant-depth wall neighborhood, or in a controlled finite union of
  neighboring wall intervals.
```

Once that localization is proved, active-context finiteness follows immediately
from the wall-depth classification.
---

## Append-Only Update: Active/Cap Endpoint Formulas And Localization Bridge — 2026-07-02

The active-depth localization problem now has the needed endpoint formulas in
theory form.  This does not yet prove full active-context finiteness by itself,
but it identifies the exact algebraic bridge from active/cap emission to the
Sturmian determinant-depth coordinate.

Fix entrance `b` and phase `p`.  Let the transport data be

```math
(\ell_p,o_p,c_p),
\qquad
\Pi_p=3^{o_p}.
```

The transported selector coordinate is

```math
q_p(Q)=\frac{2^{\ell_p}Q-c_p}{\Pi_p}.
```

### I.1 — Clean floor/cap endpoint constraints

The lower floor constraint

```math
q_p(Q)\ge f m_A
```

is equivalent to

```math
Q\ge
\left\lceil
\frac{c_p+\Pi_p f m_A}{2^{\ell_p}}
\right\rceil.
```

The upper cap constraint

```math
q_p(Q)\le m_A
```

is equivalent to

```math
Q\le
\left\lfloor
\frac{c_p+\Pi_p m_A}{2^{\ell_p}}
\right\rfloor.
```

Thus, when the cap bound is active,

```math
\beta_p=
\left\lfloor
\frac{c_p+\Pi_p m_A}{2^{\ell_p}}
\right\rfloor.
```

### I.2 — Order and center inequalities

For each comparison phase `t`, the order inequality

```math
q_t(Q)\ge q_p(Q)
```

clears denominators to

```math
A_{p,t}Q+B_{p,t}\ge0,
```

where

```math
A_{p,t}=2^{\ell_t}\Pi_p-2^{\ell_p}\Pi_t,
\qquad
B_{p,t}=-c_t\Pi_p+c_p\Pi_t.
```

The center inequality is

```math
q_t(Q)-q_p(Q)\ge h_t,
\qquad
h_t=(x_t-m_A)-\varepsilon m_A.
```

Equivalently,

```math
A_{p,t}Q+B_{p,t}-\Pi_t\Pi_p h_t\ge0.
```

The active interval is therefore obtained by taking all lower and upper bounds:

```math
\alpha_p=\max(\text{all lower bounds from floor/order/center}),
\qquad
\beta_p=\min(\text{all upper bounds from cap/order/center}).
```

An active cell is emitted exactly when

```math
[\alpha_p,\beta_p]\cap\mathbb Z\ne\varnothing.
```

### I.3 — Endpoint form of active/cap contact

A center-to-cap active cell is now an endpoint-contact statement:

```text
some center/order/floor lower bound <= some cap/order/center upper bound.
```

In the dominant center-to-cap case, the essential inequality has the form

```text
center lower bound <= cap upper bound.
```

After clearing denominators, every such contact is an affine inequality in the
transport data:

```math
A_{p,t}Q+B_{p,t}-\Pi_t\Pi_p h_t\ge0
```

against the cap endpoint

```math
Q\le
\left\lfloor
\frac{c_p+\Pi_p m_A}{2^{\ell_p}}
\right\rfloor.
```

Thus the active/cap layer no longer needs to be treated as opaque.  It is a
finite collection of cleared affine endpoint comparisons.

### I.4 — Bridge to Sturmian depth

The Sturmian wall-depth coordinate is attached to a support index `j` by

```math
q_j=\left\lfloor\frac{jn}{u}\right\rfloor,
\qquad
d_j=jn-q_j u,
\qquad
\delta=d_j-(n-u).
```

The observed main-family bridge is

```math
p=q_j+1.
```

When this support-adjacent identity holds,

```math
q_j=p-1,
```

and hence

```math
\delta
=jn-(p-1)u-(n-u)
=(j-1)n-(p-2)u.
```

Writing

```math
J=j-1,
\qquad
P=p-2,
```

gives the determinant-depth identity

```math
\delta=Jn-Pu.
```

Therefore the active/cap localization problem is reduced to proving that the
endpoint comparisons force `p` to be support-adjacent, or force it into a small
finite list of support-adjacent translates.

### I.5 — Conditional active-depth theorem

If an emitted center-to-cap active cell has an associated support coordinate `j`
with

```math
p=q_j+1,
```

then the radius-3 local context is determined by the determinant depth

```math
\delta=d_j-(n-u).
```

In the near-critical slope window,

```math
\frac12<s<\frac35,
```

the completed wall-neighborhood classification gives

```math
\begin{aligned}
2122121 &\iff 3u-2n\le\delta<0,\\
2212121 &\iff 0\le\delta<8u-5n,\\
2212122 &\iff 8u-5n\le\delta<5u-3n.
\end{aligned}
```

Consequently, if active/cap emission implies

```math
3u-2n\le d_j-(n-u)<5u-3n,
```

then the active radius-3 context is confined to

```text
{2122121, 2212121, 2212122}.
```

If the negative-selector branch further implies

```math
0\le d_j-(n-u)<8u-5n,
```

then the active radius-3 context is exactly

```text
2212121.
```

### I.6 — Remaining exact lemma

The remaining non-Sturmian lemma is now precise:

```text
Endpoint-to-support-adjacency lemma:
  For emitted center-to-cap active cells in the near-critical survivor regime,
  the cleared endpoint inequalities force p=q_j+1 for the relevant AB support
  coordinate j, or force p into a bounded finite set of support-adjacent
  translates.
```

Equivalently, prove that the endpoint comparisons imply a determinant-depth
localization inequality of the form

```math
3u-2n\le d_j-(n-u)<5u-3n,
```

or, for the negative-selector branch, the stronger main-cylinder window

```math
0\le d_j-(n-u)<8u-5n.
```

The proof route is now algebraic:

```text
active/cap emitted
  -> alpha_p <= beta_p
  -> one cleared lower endpoint <= one cleared upper endpoint
  -> affine inequality in transport data
  -> support-adjacent phase p=q_j+1 or finite support-adjacent alternatives
  -> determinant-depth wall neighborhood
  -> finite active local contexts.
```

The next theory task is to identify which lower endpoint actually wins in the
observed negative-selector cells and clear that single inequality against the
cap endpoint.  If the winning endpoint is stable, active-depth localization may
be provable from one dominant endpoint comparison rather than the full endpoint
max/min system.
---

## Append-Only Update: Dominant Endpoint Slack And Support-Adjacency Target — 2026-07-02

The next narrow active-depth localization task can be reduced algebraically to a
single endpoint slack, provided the active cell is in the dominant center-to-cap
case.

Fix entrance `b`, active phase `p`, and comparison phase `t`.  Write

```math
\Pi_p=3^{o_p},
\qquad
\Pi_t=3^{o_t},
```

and

```math
q_p(Q)=\frac{2^{\ell_p}Q-c_p}{\Pi_p},
\qquad
q_t(Q)=\frac{2^{\ell_t}Q-c_t}{\Pi_t}.
```

The real cap endpoint for phase `p` is

```math
Q_p^{\mathrm{cap}}
=\frac{c_p+\Pi_p m_A}{2^{\ell_p}},
```

with integer endpoint

```math
\beta_p=\left\lfloor Q_p^{\mathrm{cap}}\right\rfloor.
```

The center lower inequality against phase `t` is

```math
q_t(Q)-q_p(Q)\ge h_t,
\qquad
h_t=(x_t-m_A)-\varepsilon m_A.
```

Clearing denominators gives

```math
A_{p,t}Q+B_{p,t}-\Pi_t\Pi_p h_t\ge0,
```

where

```math
A_{p,t}=2^{\ell_t}\Pi_p-2^{\ell_p}\Pi_t,
\qquad
B_{p,t}=-c_t\Pi_p+c_p\Pi_t.
```

When this center inequality is the winning lower endpoint and `A_{p,t}>0`, the
exact integer center-to-cap overlap condition is the endpoint slack

```math
\Phi^{\mathbb Z}_{p,t}
=
A_{p,t}\beta_p+B_{p,t}-\Pi_t\Pi_p h_t
\ge0.
```

Equivalently, in real endpoint form, define

```math
\Phi_{p,t}
=
A_{p,t}Q_p^{\mathrm{cap}}+B_{p,t}-\Pi_t\Pi_p h_t.
```

Substitution gives the simplification

```math
\Phi_{p,t}
=
\Pi_p\Pi_t
\left(q_t(Q_p^{\mathrm{cap}})-x_t+\varepsilon m_A\right).
```

Thus the dominant center-to-cap contact is exactly the statement that, at the
`p`-cap endpoint, the comparison phase `t` still clears its center threshold:

```math
q_t(Q_p^{\mathrm{cap}})\ge x_t-\varepsilon m_A.
```

### J.1 — What this proves

The active/cap max-min system is no longer opaque in the dominant case:

```text
winning center lower endpoint <= active cap endpoint
  iff
Phi^Z_{p,t} >= 0.
```

So each dominant active cell can be certified by a single cleared affine slack
rather than by the full endpoint system.

### J.2 — Remaining support-adjacency bridge

This endpoint slack still does not by itself prove support adjacency.  The next
exact lemma is:

```text
Dominant-endpoint support-adjacency lemma:
  For negative-selector center-to-cap cells in the near-critical survivor
  regime, the winning lower endpoint is a stable center comparison t.  When
  that endpoint wins against the active cap endpoint beta_p, the phase p is
  support-adjacent:

    p=q_j+1,

  or belongs to a bounded finite list of support-adjacent translates.
```

Once `p=q_j+1` is known,

```math
q_j=p-1,
```

and the determinant-depth coordinate becomes

```math
\delta
=d_j-(n-u)
=jn-(p-1)u-(n-u)
=(j-1)n-(p-2)u.
```

Writing

```math
J=j-1,
\qquad
P=p-2,
```

gives

```math
\delta=Jn-Pu.
```

The existing wall-neighborhood theorem then classifies the radius-3 active
context by this determinant depth.

### J.3 — Conditional endpoint-localization theorem

Assume a negative-selector active cell is center-to-cap, the active upper bound
is the cap endpoint `beta_p`, and the winning lower bound is the center
inequality for phase `t` with `A_{p,t}>0`.  Then active emission in the dominant
case is equivalent to

```math
\Phi^{\mathbb Z}_{p,t}
=
A_{p,t}\beta_p+B_{p,t}-\Pi_t\Pi_p h_t
\ge0.
```

If, additionally, this winning endpoint implies `p=q_j+1` for the associated AB
support coordinate `j`, then the active radius-3 local word is determined by

```math
\delta=d_j-(n-u),
```

and lies in the wall-neighborhood triple whenever

```math
3u-2n\le\delta<5u-3n.
```

The next code probe should therefore not scan broadly.  It should identify the
winning comparison phase `t`, compute `Phi^Z_{p,t}`, and test whether the same
`t`-interface explains support adjacency in the observed negative-selector
cells.
---

## Append-Only Update: Dominant `t=2` Endpoint Theorem Target — 2026-07-02

The `t`-interface probe produced a strong structural result for the determinant-one baseline branch.  In the tested negative-selector active cells:

```text
winning_lower_type = center
winning_upper_type = cap
PhiZ_{p,t} >= 0
p-1 is an AB support point
wall class = active-main
t-p = -P
```

For the parent

```math
P/J=1054/665,
```

this means

```math
p=P+2=1056,
\qquad
 t=p-P=2.
```

Thus the dominant center-to-cap interface is not arbitrary.  It is the fixed anchor comparison

```math
(t,p)=(2,\;P+2).
```

### K.1 — Algebraic consequences already forced

Assume a determinant-one parent row

```math
Jn-Pu=1,
```

with near-critical slope and active phase

```math
p=P+2.
```

At the support index

```math
j=J+1,
```

we have

```math
(J+1)\frac{n}{u}=P+\frac1u+\frac{n}{u}.
```

Under the near-critical slope condition this lies between `P+1` and `P+2`, so

```math
q_{J+1}=P+1.
```

Hence

```math
p-1=P+1=q_{J+1}.
```

The determinant depth at this support index is

```math
\delta
=d_j-(n-u)
=(J+1)n-(P+1)u-(n-u)
=Jn-Pu
=1.
```

Therefore, if

```math
8u-5n>1,
```

then the wall-depth theorem forces the local context to be

```text
2212121.
```

So support adjacency and active-main wall class are algebraic consequences of

```text
Jn-Pu=1 and p=P+2.
```

### K.2 — Dominant endpoint theorem target

The remaining endpoint theorem should be specialized to the fixed pair

```math
(t,p)=(2,P+2).
```

For this pair, the exact integer slack is

```math
\Phi^{\mathbb Z}_{P+2,2}
=
A_{P+2,2}\beta_{P+2}
+B_{P+2,2}
-\Pi_2\Pi_{P+2}h_2.
```

The real endpoint slack is

```math
\Phi_{P+2,2}
=
\Pi_{P+2}\Pi_2
\left(q_2(Q^{\mathrm{cap}}_{P+2})-x_2+\varepsilon m_A\right).
```

Candidate theorem:

```text
Dominant t=2 endpoint theorem:
  For determinant-one near-critical parent rows with parent P/J, active phase
  p=P+2, and normalized entrance h=b-p, the emitted negative-selector cells are
  controlled by the single center-to-cap comparison t=2 -> p=P+2.  The integer
  slack PhiZ_{P+2,2} is nonnegative exactly on the active negative block.
```

### K.3 — Proof sequence

The suggested proof sequence is:

```text
1. Anchor identity:
   determinant-one parent plus p=P+2 gives t=p-P=2.

2. Support identity:
   Jn-Pu=1 gives q_{J+1}=P+1 and determinant depth delta=1.

3. Cap dominance:
   for p=P+2, the winning upper endpoint is the cap bound q_p(Q)<=m_A.

4. Center-anchor dominance:
   among lower endpoints, the fixed anchor comparison t=2 gives the maximal
   lower bound.

5. Slack simplification:
   specialize PhiZ_{p,t} to PhiZ_{P+2,2} and simplify using t=2, p=P+2,
   q_p(beta_p) approximately m_A, and Jn-Pu=1.

6. h-monotonicity:
   show PhiZ_{P+2,2}(h) is affine or monotone in h, forcing the negative
   entrances to form a contiguous block.

7. Defect penalty:
   replace delta=1 by delta>1 and show the same t=2 slack loses a determinant
   defect penalty, explaining why positive-defect same-cylinder rows need not
   inherit the determinant-one negative block.
```

The first two items are essentially proved from the determinant-one relation and
the wall-depth theorem.  The next purely algebraic target is cap dominance and
center-anchor dominance.  If those can be proved, the remaining analysis reduces
to a single slack function `PhiZ_{P+2,2}(h,delta)`.
---

## Append-Only Update: Layer 1.5 To Layer 2 Handoff Checkpoint — 2026-07-02

Layer 1.5 now has a strong theorem-facing endpoint.  The Sturmian/Beatty side is
substantially compressed; the remaining obstruction is a profile/cocycle
dominance problem for Layer 2.

### L.1 — What Layer 1.5 now proves or cleanly reduces

The main active local cylinder is fully classified.  For

```math
r=\frac{n}{u},
\qquad
s=r-1,
\qquad
\frac12<s<\frac35,
```

the centered word

```text
2212121
```

occurs exactly on the cylinder

```math
I_{2212121}(s)=[s,\;3-4s).
```

With

```math
q_j=\left\lfloor\frac{jn}{u}\right\rfloor,
\qquad
d_j=jn-q_j u,
\qquad
\delta=d_j-(n-u),
\qquad
M=8u-5n,
```

the main cylinder is exactly

```math
2212121\iff 0\le\delta<M.
```

The adjacent radius-3 wall classification is

```math
\begin{aligned}
2122121 &\iff 3u-2n\le\delta<0,\\
2212121 &\iff 0\le\delta<8u-5n,\\
2212122 &\iff 8u-5n\le\delta<5u-3n.
\end{aligned}
```

Thus active-context finiteness near the main wall neighborhood is reduced to a
determinant-depth localization inequality.

### L.2 — Determinant-one branch is algebraic

For a CF parent `P/J` and determinant-one row

```math
Jn-Pu=1,
```

the observed active coordinate is

```math
j=J+1,
\qquad
q_j=P+1,
\qquad
p=P+2.
```

Indeed,

```math
(J+1)\frac{n}{u}=P+\frac1u+\frac{n}{u},
```

so in the near-critical range this lies between `P+1` and `P+2`, giving

```math
q_{J+1}=P+1.
```

The determinant depth is then

```math
\delta=d_j-(n-u)=Jn-Pu=1.
```

Therefore, if `8u-5n>1`, the wall-depth theorem forces the active-main local
context `2212121`.  This proves that support adjacency and the active-main wall
class are consequences of the determinant-one relation plus `p=P+2`, not merely
observed data.

### L.3 — Positive-Delta and wide-window handoff

For a determinant-one ray

```math
(n_k,u_k)=(A+kP,\;B+kJ),
\qquad
JA-PB=1,
```

and boundary offset `Delta`, replacing `u_k` by `u_k-Delta` gives

```math
\delta_\Delta=1+P\Delta,
\qquad
M_{k,\Delta}=M_k-8\Delta,
```

where

```math
M_k=(8B-5A)+k(8J-5P).
```

Same-cylinder survival in the no-wrap branch is

```math
(P+8)\Delta<M_k-1.
```

The CF-small condition is

```math
(1+P\Delta)J<B+kJ-\Delta.
```

Hence Layer 1.5 cleanly separates:

```text
CF-small branch:
  determinant defect small enough for CF / semiconvergent classification;

wide-window branch:
  same symbolic cylinder may occur, but carry/selector admissibility is not
  decided by Sturmian geometry alone.
```

The wide-window branch is the main Layer 2 handoff.

### L.4 — Active/cap endpoint system compressed to one slack in the dominant branch

For fixed entrance `b`, active phase `p`, and comparison phase `t`, the active
coordinate is

```math
q_p(Q)=\frac{2^{\ell_p}Q-c_p}{\Pi_p},
\qquad
\Pi_p=3^{o_p}.
```

The cap endpoint is

```math
\beta_p=\left\lfloor\frac{c_p+\Pi_p m_A}{2^{\ell_p}}\right\rfloor.
```

The center comparison against phase `t` clears to

```math
A_{p,t}Q+B_{p,t}-\Pi_t\Pi_p h_t\ge0,
```

where

```math
A_{p,t}=2^{\ell_t}\Pi_p-2^{\ell_p}\Pi_t,
\qquad
B_{p,t}=-c_t\Pi_p+c_p\Pi_t,
\qquad
h_t=x_t-(1+\varepsilon)m_A.
```

When the center lower endpoint wins and the cap upper endpoint wins, active
emission is certified by the single integer slack

```math
\Phi^{\mathbb Z}_{p,t}
=A_{p,t}\beta_p+B_{p,t}-\Pi_t\Pi_p h_t\ge0.
```

The `t`-interface probe found, on the tested determinant-one negative-selector
cells,

```text
winning lower endpoint: center
winning upper endpoint: cap
t-p=-P
p=P+2
therefore t=2
p-1 is an AB support point
wall class = active-main
```

So the dominant endpoint interface specializes to

```math
(t,p)=(2,\;P+2),
```

with controlling slack

```math
\Phi^{\mathbb Z}_{P+2,2}\ge0.
```

### L.5 — Parent-anchor factorization

The phase `2` is not built into the active-cell constructor.  Its special role
is discovered.  However, once

```math
p=P+2,
\qquad
b=p+h,
```

the transport from `t=2` to `b` factors through the active phase:

```text
2 -> p -> b.
```

Thus

```math
\ell_p=h,
\qquad
\ell_2=P+h.
```

Let the fixed parent-anchor segment `2 -> p` have data

```math
(P,O_*,C_*),
\qquad
\Pi_*=3^{O_*}.
```

The comparison transport factors as

```math
q_2(Q)=\frac{2^P q_p(Q)-C_*}{\Pi_*}.
```

At the real `p`-cap endpoint, where `q_p=m_A`, this gives

```math
q_2(Q^{\mathrm{cap}}_p)=\frac{2^P m_A-C_*}{\Pi_*}.
```

Therefore the real dominant slack reduces to the parent-anchor expression

```math
\Phi_{P+2,2}
=\Pi_{P+2}\Pi_2
\left(
\frac{2^P m_A-C_*}{\Pi_*}
-x_2+\varepsilon m_A
\right).
```

The leading coefficient also factors:

```math
A_{P+2,2}
=2^h\Pi_{P+2}\left(2^P-\Pi_*\right).
```

So the sign of the `t=2` endpoint is controlled by the parent-anchor comparison
`2^P` versus `Pi_*`, independent of the entrance offset `h` except for the
positive prefactor.

### L.6 — Why this is now Layer 2

The mechanics packet gives

```text
x_t = rho_t / D,
m_A = min_t x_t,
epsilon = centered_gate / n,
t ranges over all cyclic phases,
transport data depends on the full word segment from phase to entrance,
phase 2 has no built-in special status.
```

Therefore proving that `t=2` is the winning lower endpoint among all cyclic
phases requires a global dominance theorem for the AB fixed profile and the
transport cocycle:

```math
L_{p,t}\le L_{p,2}
\qquad\text{for all comparison phases }t.
```

Similarly, proving the cap endpoint is always the winning upper endpoint and
proving the contiguous negative entrance block require control of the integer
floors and residue/carry behavior of

```math
\Phi^{\mathbb Z}_{P+2,2}(h,\delta).
```

This is beyond pure Sturmian wall geometry.  It is the natural Layer 2 problem.

### L.7 — Layer 2 handoff object

The handoff object is now precise:

```text
Parent-anchor endpoint interface
  row: determinant-one or positive-defect determinant ray
  parent: P/J
  active phase: p=P+2
  anchor comparison: t=2=p-P
  entrance coordinate: h=b-p
  wall depth: delta=d_j-(n-u)
  dominant slack: PhiZ_{P+2,2}(h,delta)
```

Layer 2 should prove or disprove:

```text
1. t=2 lower dominance among all cyclic center/order comparisons;
2. cap upper dominance for p=P+2;
3. monotone or finite-residue behavior of PhiZ_{P+2,2}(h,delta);
4. contiguous determinant-one negative h-blocks;
5. defect penalty when delta>1, explaining why positive-defect same-cylinder
   rows do not automatically inherit the determinant-one negative block.
```

A likely Layer 2 normal form is

```math
\Phi^{\mathbb Z}_{P+2,2}(h,\delta)
=
C_0-C_1h-C_2(\delta-1)+\rho(h,\delta),
```

with `C_1,C_2>0` and bounded or finite-state residue term `rho`.  Proving such
a form would explain the observed determinant-one entrance block, the loss of
that block in positive-defect same-cylinder rows, and the stability of the
`t=2` interface.

### L.8 — Final Layer 1.5 status

Layer 1.5 has delivered:

```text
Sturmian cylinder theorem;
radius-3 wall graph;
intrinsic determinant-depth window;
CF-small / wide-window split;
arrival-region theorem for determinant rays;
endpoint-slack reduction for the dominant active/cap case;
parent-anchor factorization of the observed t=2 interface.
```

The remaining obstruction is not more local-word enumeration.  It is the Layer 2
profile/cocycle dominance problem for the parent-anchor endpoint interface.