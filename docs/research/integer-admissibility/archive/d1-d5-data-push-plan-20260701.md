# ABC Layer 1 D.1-D.5 Data Push Plan

Date: 2026-07-01  
Status: planning memo for the current `abc-layer1-work.md` Section D.1-D.5 push

Related files:

- [`abc-layer1-work.md`](./abc-layer1-work.md)
- [`../../../working_data/abc_layer1_session_20260701_01.md`](../../../working_data/abc_layer1_session_20260701_01.md)
- [`../../../working_data/abc_layer1_session_20260701_02.md`](../../../working_data/abc_layer1_session_20260701_02.md)

## Purpose

This memo is explicitly about the Section D.1-D.5 additions in
`abc-layer1-work.md`, not the unrelated D1-D5 debts in the frozen proof
outline.

The ordering rule is:

1. easiest to run or falsify quickly,
2. highest likely proof impact if confirmed,
3. only then broader support-extension work.

Every nontrivial run should follow the current repo workflow:

- launched under `screen`,
- progress-streaming,
- stdout and stderr logged under `working_data/`,
- durable CSV outputs,
- linked back into the current single handoff session file.

## Disambiguation

This file uses the following labels only:

- `D.1`: survivor rows in CF / semiconvergent coordinates
- `D.2`: active phase and support coordinate
- `D.3`: cylinder derivation for local context `2-2-1-2-1-2-1`
- `D.4`: carry-interface cocycle / finite graph in `h = b - p`
- `D.5`: Delta-boundary sign inequality

It does not refer to the proof-outline D1/D2/D3/D4/D5 blockage labels.

## Priority order

### P1 — D.3 determinant-one cylinder audit

Why first:

- cheapest theorem-facing falsifier,
- already reduced to exact arithmetic plus a local support-word check,
- directly tests whether the repeated cylinder is forced by the parent relation.

Main hypothesis:

```text
If a positive-D row has the relevant parent convergent P/Q with Qn - Pu = 1
and 8u - 5n > 1, then at j = Q+1 the local support-gap context at p = P+2 is
exactly 2-2-1-2-1-2-1.
```

Fast falsify targets:

1. Find any determinant-one positive-D row with `8u - 5n > 1` but the wrong
   local context at `p = P+2`.
2. Find any row where the claimed support point identity `q_{Q+1} = P+1` fails.
3. Find any row where `theta_j != s + 1/u` in the determinant-one case.

Missing parameters to establish:

- how often determinant-one actually occurs in the positive-D CF catalog,
- which rows have the smallest positive `8u - 5n` margin,
- whether the cylinder survives beyond the four current exact-family rows.

Support-extension targets:

- extend from the exact family to a targeted panel of nearby semiconvergents,
- prioritize rows with the smallest positive cylinder margin.

Recommended probe shape:

- one compact D.3 audit CSV with one row per targeted catalog row,
- fields:
  `n,u,parent_P,parent_Q,Qn-Pu,q_{Q+1},P+1,p=P+2,theta_j,8u-5n,local_gap_context,target_cylinder_flag`
- one summary CSV grouped by determinant and cylinder-match counts.

Why this is the best first push:

- a single counterexample is decisive,
- a clean all-pass table is strong support for the parent-cylinder mechanism.

### P2 — D.4 carry-interface normalization in `h = b - p`

Why second:

- this is the next missing algebraic parameter after the cylinder itself,
- it can be tested on a tiny exact-family panel if D.3 holds up.

Main fast falsify hypotheses:

1. the carry-interface depends on absolute `b` rather than `h = b - p`,
2. the observed size-`2` interface is an artifact of one row,
3. rows sharing the same parent cylinder split into many unrelated interface types.

Missing parameters to establish:

- exact `h`-normalized interface records for the four known exact-family rows,
- whether the two larger `C_8` descendants have identical normalized exits,
- which fields are parent-cylinder invariants and which depend on row size.

Support-extension targets:

- add only a very small number of additional determinant-one rows after D.3,
- keep the run exact and table-driven.

Recommended probe shape:

one exact-family cocycle ledger with fields:
`n,u,parent_P,parent_Q,p,h,local_gap_context,exit_family,selector_gap,window_type`

### P3 — D.5 Delta-boundary sign inequality

Why third:

- it depends on knowing which D.3/D.4 parameters are actually stable,
- we already have cheap targeted delta evidence and should only extend it after
  the parent-cylinder object is cleaner.

Useful probes:

1. targeted `Delta in {0,1,2,4}` extension at larger rows,
2. exact parameter atlas only for rows that still show activity,
3. immediate stop on the first sampled contradiction to the boundary-collapse picture.

## Best immediate probe sequence

Recommended next sequence:

1. `D.3 parent-cylinder audit first`
   reason: cheapest exact falsifier with the highest theorem-facing compression.
2. `D.4 h-normalized carry-interface ledger`
   reason: next missing parameter if the cylinder is real.
3. `D.5 targeted Delta extension`
   reason: only then spend more on boundary-collapse support.

## Concrete proposed runs

### Run A — D.3 determinant-one cylinder audit

Goal:

```text
Falsify or strongly support the determinant-one parent-cylinder mechanism on a
small high-value semiconvergent panel.
```

Expected runtime profile:

- cheap,
- screen-backed,
- one compact CSV family.

### Run B — D.4 carry-interface h-ledger

Goal:

```text
Build the normalized carry-interface ledger in h = b - p for the exact-family
rows and the first few additional determinant-one rows that survive Run A.
```

Expected runtime profile:

- cheap to moderate,
- exact and narrow.

### Run C — D.5 targeted Delta extension

Goal:

```text
Extend the cheap targeted sample mode to a small additional large-n panel and
see whether Delta=1 keeps disappearing immediately.
```

Expected runtime profile:

- cheap enough for repeated use,
- still screen-backed and streaming,
- should stay sample-mode only, not exact-mode.

## Current target hypotheses table

| Target | Probe role | Best next data question |
|---|---|---|
| `D1` | regression / interface only | Any remaining theorem-scope mismatch between D1 endpoint vocabulary and downstream probes? |
| `D2` | witness reality | Are there any genuine large-row harmful-middle hits after exact reconciliation? |
| `D3` | near-term closure | Does any theorem-scope suffix fail `N-B>=2`, tie policy, or singleton/front exclusions? |
| `D4` | central discovery | Which small parameter set best predicts the sign of `tau_p - W_p` on the rigid near-boundary family? |
| `D5` | cleanup | What residual exception list remains once D3/D2/D4 are sharpened? |

## Recommendation

Start with `D3`.

If `D3` survives a compact theorem-scope audit, move immediately to the
harmful-middle witness reality check for `D2`.

Only after those two are cleaner should the next push spend more cycles on `D4`
selector-gap discovery.  The current Layer 1 data already suggests a strong
working simplification:

```text
large-row boundary behavior is rigid and sparse,
so the next high-value data work is finite-audit and parameter-identification,
not broad exploration.
```
