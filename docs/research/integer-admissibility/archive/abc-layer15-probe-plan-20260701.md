# ABC Layer 1.5 Probe Plan

Date: 2026-07-01  
Status: planning memo for the post-D.3-D.5 symbolic atlas push

Related files:

- [`abc-layer1-work.md`](./abc-layer1-work.md)
- [`../../../working_data/abc_layer1_session_20260701_02.md`](../../../working_data/abc_layer1_session_20260701_02.md)
- [`../../../working_data/abc_layer1_session_20260701_03.md`](../../../working_data/abc_layer1_session_20260701_03.md)

## Purpose

This memo covers the next Layer 1.5 data push described in the final section
of `abc-layer1-work.md`.

The ordering rule is:

1. smallest theorem-facing symbolic atlas first,
2. then finiteness/compression of observed active contexts,
3. then normalized carry-interface comparison inside those classes.

## D-track disposition

The earlier D.3-D.5 push is not discarded, but it is no longer the active
frontier.

- `D.3` is treated as established probe input for the current panel
- `D.4` becomes input to the normalized carry-interface follow-up
- `D.5` remains supporting evidence, but the main next theorem-facing probe is
  the arrival atlas rather than more direct boundary sampling

## Priority order

### P3 — Arrival atlas probe

Why first:

- the work doc now gives explicit threshold formulas
- the probe can stay narrow and theorem-facing
- it can falsify the stated arrival picture without a broad scan

Main outputs:

- one row per tested `(parent ray, seed, Delta, k)` case near the predicted
  thresholds
- fields:
  `P,J,A,B,Delta,k,n,u,pred_k_cyl_min,pred_k_cfsmall_min,word,delta,M,branch_label,active_flag,carry_family`
- one compact summary grouped by parent and `Delta`

Best initial panel:

- determinant-one parent `1054/665`
- seed `(485,306)`
- `Delta in {1,2,4}`
- rows at and around:
  `k_cyl_min - 1`, `k_cyl_min`, `k_cyl_min + 1`,
  and a small number of deeper wide-window checkpoints

Immediate question:

```text
Does the observed local word and branch label near threshold match the
predicted same-cylinder / wide-window picture?
```

### P2 — Active-context finiteness probe

Why second:

- it should reuse the same observed cases as the arrival atlas
- it compresses the symbolic input list for later theory work

Main outputs:

- compact table of observed active local words
- grouped by:
  `row family`, `Delta`, `phase/entrance class`, `carry-interface family`
- frequency counts and first-seen row for each word/family combination

Immediate question:

```text
On the current near-critical panel, does the active/carry layer emit only a
small finite menu of local words?
```

### P5 — Normalized carry-interface probe

Why third:

- the current D.4 evidence already suggests stability
- the best next version is to compare the carry interface after indexing by
  `h`, determinant defect, and cylinder depth

Main outputs:

- row-by-row ledger in normalized coordinates
- summary table by:
  `parent ray`, `Delta`, `word`, `h`, `delta`, `depth`, `exit-family`

Immediate question:

```text
After normalizing by h and depth, which parts of the carry interface stabilize
and which parts still vary with row size?
```

## Recommended execution style

Every nontrivial run should remain:

- `screen` launched,
- progress streaming,
- stdout and stderr logged under `working_data/`,
- durable CSV outputs,
- linked back into the current single session handoff file.

## Recommendation

Build `P3` first.

If `P3` behaves as predicted on the first parent ray, move immediately to `P2`
using the same emitted cases.  Only after those symbolic classes are clearer
should the next turn spend more cycles on the normalized `P5` carry-interface
comparison.
