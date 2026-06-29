# AB/Sturmian Layer Design

Date: 2026-06-29  
Status: implementation note for Layer 1.5 report tooling

## Purpose

This note records the current implementation contract for
`tools/probe_ab_sturmian_layer.py`.

The immediate goal is not to settle the full abstract phase-atlas language.
The goal is to expose a stable report surface that can:

- certify AB support/gap conventions,
- inventory local and terminal factor language,
- connect those factors to the current Lemma F carry-state families.

## Current Representation Choices

### AB support convention

The tool uses the balanced support

```math
q_j = \lfloor jn/u \rfloor
```

with gap word

```math
g_j = q_{j+1} - q_j.
```

This is the concrete report-facing normalization for Layer 1.5.

### Terminal factor convention

Terminal factors are taken from the existing floor-phase carry core with terminal
index `J` defined by

```math
q_J < m \le q_{J+1}.
```

The current report surface uses bounded windows in the gap word around `J`.

### Active-phase report

The `ab-active-phase-support` report now uses the exact centered active-cell
machinery from the L5 selector route.

For each row and entrance position `b`, it enumerates nonempty centered active
cells

```math
I_p = [\alpha_p,\beta_p] \cap \mathbb{Z}
```

for minimizer phases `p`, using the existing affine transport and exact
interval-construction code.

The emitted object is therefore an exact **active cap cell** indexed by:

- row `(n,u)`,
- entrance `b`,
- phase `p`.

This is larger than a pure phase-only atlas, but it matches the current theorem
objects more faithfully than the older support-state proxy.

The report also emits:

- exact interval endpoints `alpha_p`, `beta_p`, width `W_p`,
- transport parameters `(\ell_p,o_p,c_p)`,
- modulus data `\Pi_p = 3^{o_p}`,
- harmful-middle residue geometry,
- local support-gap context near `p`.

## Cost Controls

The exact active-cell report is the most expensive Layer 1.5 report because it
scans cells over entrance positions as well as phases.

Current speed controls:

- `--entrance-stride N`:
  evaluate only entrance positions `0, N, 2N, ...` instead of all entrances.
- `--max-n`:
  keep the row cutoff small during exploratory passes.

Practical guidance:

- use `--entrance-stride 8` or `16` for exploratory clustering;
- drop to `--entrance-stride 1` only when inspecting a small set of rows or
  when preparing theorem-facing evidence for a specific family.

## Report Surface

`tools/probe_ab_sturmian_layer.py` currently provides:

- `ab-sturmian-foundation`
- `ab-local-factor-language`
- `ab-terminal-factor-exhaustion`
- `ab-active-phase-support`
- `ab-factor-carry-interface`

The carry interface is built by joining factor classes to the observed
`build_branch_repel_core(...)` node and edge families.

## Intended Next Step

Once the factor classes stabilize, the next proof-facing upgrade is still:

```text
beatty-observed-factors
  -> certified AB/Sturmian terminal language backend
  -> Lemma F symbolic frontier / proof extraction
```

That upgrade should change the terminal-language backend, not replace the current
carry machinery.
