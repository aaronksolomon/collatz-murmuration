# Seeing integer closure — draft build record

Date: 2026-11-05. Source baseline: `6c266aa8f5d7754e5d3525dee2978d919950e1f2`.
Owner: Codex. Status: complete explanatory draft, not a theorem promotion or
research-round launch. Implements the [storyboard](IA-structure-notebook-plan.md)
with the maintainer's subsequent preference for whole-document coverage and
editable fields instead of widgets.

Reader artifact: [ia-closure-geometry.ipynb](../../../../notebooks/nb%20explainers/ia-closure-geometry.ipynb).
The notebook is the sole explanatory deliverable; no standalone HTML version.
Existing notebooks and their outputs were not changed.

## Coverage and fixed input scope

Twelve figure groups cover affine closure/native address, native height and
correction, canonical word coordinates, shared band cells/images, canonical
rank charging, joint fragment envelopes, unpaid integer seams, FR/CR relation
lenses, observed and all-time precision, the changing-word CNR5 path and scale
cost, and conditional basin floors versus root/peak bounds.

This build renders explicit examples and existing formulas. It performs no
population census, adversary search, new numerical research or model call.
Every figure declares adopted theorem, source-reviewed family, exact small
illustration or schematic scope. No all-integer precision law is asserted.

Default fixtures and bounds:

- Rational word `11101010`; independent integer pieces split at bit 4.
- One native path from 113, maximum 512 transitions, stopped at first repeat.
  Its whole future is then exhausted. A cap reached without repeat stays finite.
- A second explicit native path from the CNR5 member with `r=5`, same cap.
- Band parameter 4255, depth 3. Exact rational cells; display at most 80 eligible
  sources per cell. The model retains every eligible source. Configuration
  permits `2<=m<=10^6`, depth 1–8.
- High canonical parameter 915263, restricted to the licensed guard range.
- Fragment envelope representatives `(18,12)`, `(19,11)`, `(19,12)` from the
  two-case proof and its surviving scalar allocation.
- CNR4 scale members `r=2..8`; CNR5 approximants `(a,r)` equal to `(8,5)`,
  `(19,12)`, `(65,41)`, `(84,53)`, `(485,306)`. The latter use short exact
  rational powers and analytic coordinates; enormous starts are never built.
- No external basin imported. The optional basin overlay is explicitly conditional.

Native integers and fractions decide parity, addresses, closure and errors.
Only display coordinates use floating point. CNR5's rational ratio enclosure
is exact; its plotted precision endpoints and source-bound hover are approximate,
not certified floating-point enclosures. A zero error remains an exact-return
category outside finite Q; negative Q is retained.

## Source pins

All source paths are linked beside their mathematical use in the notebook.
The baseline above fixes the complete source tree. Key Git blobs:

| Source | Blob |
|---|---|
| SR01 native placement | `94c51247dee8be2cc1463d585cac57c8612497fb` |
| SR02 band capacity | `9c3d650e8454f42145fe9bde22e4ec238c443243` |
| SR02 native avoidance | `35fee8b7249011453dd37b5c717707608383b22d` |
| SR02 periodic repair | `631f9368d5da69b907aea50a4e409333c7a69a0c` |
| IAIJ integer joining | `93f4fc5faacd3bfe8647fc899bde32163d3d59df` |
| AGATE2/04 | `b0b8457755cfbf2300677704ef889c69eb3c23f6` |
| AGATE changing-word continuation | `bbfe19146b6de2ebaeb0028ab90e7a9c6e481d0a` |
| JASPER2/06 | `8155d787a893d31785f64abffc678d5038acf2f2` |
| SR02 final CPR1/06 disposition | `df087d0ad64aa7dd56e86b926ca496f9d9e973e3` |
| CR17 OTTER17/02 | `ecd59f3fb4753fd42bcd49f5f0828c558fe05324` |
| FR07 MAPLE7/02 | `e96b90f9f561fd40aaabcd33543de70af291edb6` |

The independent reviews preserve SR adopted/source-only distinctions and
CR17/FR07 pause/adoption scope. The SR row remains open in its basin-free
hypothetical. No inference from a root cap to a peak cap, or from a rational
relaxation to native feasibility, is made.

## Review and validation

Independent source-to-caption review by `/root/consolidation_board_review` and
mathematical figure review by `/root/recovery_wave_review` found and corrected:
the basin polygon's upper edge; the CNR5 `r>=5` and asymptotic-sequence guard;
exact-ratio versus rounded-precision labeling; and the positive odd-count
guard in the harmonic-height identity.

The recovery reviewer then gave PASS on model blob
`729f31228fa1d6813ac81a9eb9f2deb16100566a`, plot blob
`ef8a325008a2da4cdba6543b500706e43d09b86c`, and notebook code/Markdown
projection SHA-256
`925cc8eff424e299735632e3d3160b660c30593d87cea65a9860d2b531d8ec2a`.
The same reviewer accepted the final notebook code/Markdown projection
`b3c6a685e089977b8b5ae86de26cec958049240f73fb3d824115aebbf35c6918`,
including the gap and precision-axis zooms. Its one remaining parameter-edge
correction is applied: at allowed `m=2`, the blue gap-zoom image stops at its
actual open upper endpoint. Projection hash method: preserve cell order,
retain raw-JSON `cell_type` and `source` (the stored source-line arrays),
JSON-serialize with sorted keys, UTF-8 Unicode,
compact separators, then SHA-256; exclude outputs and metadata.

Validation uses Python 3.12.16 and Bokeh 3.9.0:

- All 14 code cells execute; notebook schema validates; saved outputs included.
- Five focused exact-model tests pass, including direct native parity,
  independently iterated band admission, joint envelopes and censored returns.
- Ruff checks only the four new Python files; the full suite is not run.
- All twelve Bokeh figure groups render in isolated fresh Chrome processes.
  QA PNGs/logs remain ignored under `working_data/ia-closure-notebook/`.
  Temporary render HTML is removed; it is not a deliverable.

Reproduce model checks with
`.venv/bin/pytest tests/test_closure_geometry.py -q`.
For visual QA use
`.venv/bin/python tools/generate_closure_geometry_plots.py` (optional
`--only 04` or `--chrome PATH`). The entry point executes the notebook's exact
configuration and prints each saved PNG path. Ordinary use needs only the
notebook: edit its configuration cell, then restart and Run All.

## Deliberate draft limits

FR and CR use exact small relations and clearly marked schematics; the notebook
does not fabricate a full FR population or a CR17 discrete-support fixture.
The full SR Q5-R profile, continued-fraction lattice scene and detailed
conditional recovery-bound geometry remain possible extensions in the original
storyboard. The current draft has complete narrative coverage and explicit
questions at each boundary, rather than one polished section and missing rest.

## 2026-11-06 — 100-bit comparison

The maintainer requested a longer word alongside the small opening example.
Scope fixed before illustration: one length-100 upper mechanical word with
63 ones, defined by differences of consecutive ceilings of `63*j/100`.
No word search or trajectory census. Compute its exact rational closed profile,
the nearest positive native entrance at each prefix depth 1–100, and the single
100-step native path from its nearest full-word entrance. Plot large-scale
address geometry and rational versus integer state heights. Retain the eight-bit
example, existing user outputs/metadata and appended cell.

Delivered two additional figure groups immediately after the opening example:
modulus-scale affine geometry with a unit-scale root zoom, then nested-prefix
distance and the full native/rational histories. The fixed example has root
about 148.978, nearest admitted positive start
`171791690913508149977472195579`, and step-100 relative error about 0.09710.
The caption explicitly separates length from criticality and endpoint error
from all-time precision. This is an illustrative identity, not a new exclusion.

Independent semantic PASS from `/root/recovery_wave_review`: model blob
`c73077db66b63906756a691e1735978065124963`, plots
`ab6ec05aea4cea9abdfb4434dcc978866dafc799`, notebook source projection
`caeac1d15cccaf486eaa73c2a206c7cde499f2ceecc6a4bfd80407a68863cd56`.
Only the figure-count sentence changed afterward. Both new figure cells execute
and were visually inspected; seven focused model tests and scoped Ruff pass.
Existing notebook output content and local metadata are preserved. User-only
rerun output, kernel-display-name and empty-cell changes are kept locally rather
than included in the integration commit.

## 2026-11-06 — endpoint-normalized precision

Maintainer clarification: use the same logarithmic normalization as Q*, but at
the chosen endpoint. Add Q_end and bit-precision comparisons for the same three
native lifts already displayed for each word. Reuse these exact fixed endpoints;
no full-future trajectory run or additional search. Keep Q* reserved for the
all-time closest return, and exact zero error separate from finite Q.

Delivered §1.2 with the definition, its relation to Q_L/Q*, a common-axis
Q_end comparison, and a P_end-versus-start-bit-scale plot with constant-Q rays.
Native points in both opening endpoint plots now also carry Q_end hover values.
For the first eight-bit lift, Q_end is about 0.584905; for the first 100-bit
lift, about 0.0346427 (3.36438 precision bits / 97.11658 starting bits).

Independent semantic PASS from `/root/recovery_wave_review` on plots blob
`1aa7e3704999bee6058672775ad414c80a63b194` and local notebook code/Markdown
projection `d972516a508f790891fe7955fce5e82c860de92fe965f1437fa447e54a957ea2`.
Seven existing focused model tests pass; affected figure cells execute, scoped
Ruff passes, and the new comparison was visually inspected. Only the three
affected figure outputs were refreshed; other user output and metadata remain
local and preserved, with unrelated notebook rerun changes excluded from staging.
