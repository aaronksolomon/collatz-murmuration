# Manuscript V5 Boundary Explorer

Status: v5-only, cell-driven exploration notebook

## Current Workflow

Edit `WORD` in the notebook's section 1 and execute that cell and all following
cells in order; run the imports once per kernel, or use **Run All**. The row is
inferred from the word. The notebook shows only the canonical root, the
mechanical reference word and a single cumulative-path bridge plot, symbolic
numerator terms aligned by residue with their heights, dyadic weights, and
profile monomials, the profile polynomial, the
modular unit and exact evaluation residues, and the construction of the boundary
polynomial, and a concluding profile/boundary figure. The modular unit is introduced before the residue columns in section 3.
Those columns track each power of 2 and 3 into one exponent, separate its
residue and bridge contributions, and apply a common scaling to obtain the
evaluated profile monomial. Section 4 evaluates the summed profile. There are no linked selections or long data tables.

Rejected inputs clear derived state and display a scope message in subsequent
cells. `11101100` is a supported example; noncoprime rows remain outside scope.
Canonical rooting is determined by the mechanical-path inequality, not by
maximizing the binary integer. Evaluation of the defining polynomial at the
modular unit is always zero; profile and boundary evaluations need not be.

The sections below preserve the original companion design; their linked-view
and preset plans are not the current notebook interface.

This folder governs a focused interactive companion to manuscript v5. The v5
manuscript is its sole mathematical context and authority. It is an explainer
artifact, not a research workspace: it has no directions stack, work ledger,
preregistration, or independent claim authority.

The repository's established documentation location is `docs/explanations/`
(rather than `docs/explainers/`). The notebook itself will live with the
existing explainer notebooks at
[`notebooks/nb explainers/ia-v5-boundary-explorer.ipynb`](../../../notebooks/nb%20explainers/ia-v5-boundary-explorer.ipynb).

The implementation sequence is maintained in [`todo.md`](./todo.md).

## Purpose

Let a reader select a small coprime binary word and follow one mathematical
object through the coordinate changes used by v5:

```mermaid
flowchart LR
    A[cyclic parity word] --> B[canonical rooted word]
    B --> C[odd positions and zero gaps]
    C --> D[canonical bridge]
    D --> E[residue order]
    E --> F[height and dyadic profiles]
    F --> G[dense profile polynomial]
    G --> H[sparse boundary polynomial]
    H --> I[temporal source pullback]
    I --> J[plateaux, boundary gaps, and v5 restrictions]
    H --> K[conditional v5 quotients and orbit recovery]
```

The central visual objective is correspondence rather than census: selecting
a bit, temporal phase, residue rank, profile coefficient, or boundary source
should highlight all representations of the same coordinate wherever that
correspondence is defined.

## Reader Contract

The companion should make the following distinctions visible rather than
leaving them in prose:

- physical phase $j$, temporal odd-step phase $t$, and residue rank $r$ are
  different clocks;
- a cyclic word, its canonical rooted representative, and its bridge are
  related but differently typed objects;
- residue ordering is a permutation only in the coprime scope;
- the dense profile and sparse boundary are exact transforms, whereas the
  plateau inequality is a necessary condition for integral realizability;
- the temporal source pullback of a boundary is exact for every coprime legal
  bridge, while the $Y_L$ and $C_L$ quotient and orbit interpretations are
  conditional on the hypotheses stated in v5;
- passing a displayed restriction is not evidence that a word realizes a
  cycle.

The notebook, its code-facing records, tables, plots, and prose use v5 notation
strictly: in particular $H_r$, $M$, $d_r$, $V_L$, $Q_L$, $Y_L$, $C_L$, and
$K(L)$. Current broader IA notation must not appear inline as an alternative.
A compact endnote table will list only the differences between v5 symbols
actually used in the notebook and their current canonical IA counterparts.
That table is a translation aid, not a second notation system.

## Initial Scope

The first complete version is deliberately narrow:

- positive coprime rows with $0<z<u$;
- one selected rooted word or canonical legal bridge at a time;
- exact integer and rational arithmetic;
- a threaded manuscript example on $(n,u,z)=(8,5,3)$;
- presets for the mechanical bridge, a legal singleton, a height-one interval
  bridge, and one higher-complexity bridge;
- Bokeh linked plots in the existing dark explainer style.

Noncoprime rows, sheet coordinates, large-row enumeration, carrier structures,
endpoint-image structures, and statistical plateau atlases are outside the
companion's scope. They will not be introduced even as optional panels or
future notebook phases.

## Notebook Structure

Cells should follow the mathematical argument:

1. scope, imports, and exactness legend;
2. choose a row and a word or bridge preset;
3. display all rotations and certify the canonical root;
4. reconstruct odd positions, zero gaps, mechanical increments, and $L$;
5. show the temporal bridge and its legality inequalities;
6. build the temporal-to-residue permutation and its inverse;
7. show $H_r$, $d_r$, and $V_L(X)$;
8. apply the boundary operator and show its coefficients, support, norm, and
   plateau identity;
9. pull boundary coefficients back to temporal source order and show the
   complementary boundary gaps and the v5 quotient recurrence;
10. display proved v5 geometric restrictions and any explicitly approved
    v5 structural extension, including the inverse-step block picture if it is
    added to the manuscript scope;
11. compare the selected bridge with its mechanical baseline and, where
    applicable, singleton or interval perturbations;
12. give an exact table suitable for copying into a proof check;
13. end with the compact v5-to-current-IA notation crosswalk.

Reusable transforms belong in typed, tested `collatz/` modules. The notebook
should contain only parameter selection, composition, concise tables, and
display calls.

## Planned Linked Views

The primary display will be one vertically aligned, linked coordinate stack:

- physical word bits and canonical cut;
- odd-step positions and zero-gap bars;
- temporal bridge heights and increments;
- residue-permutation chords or a compact permutation table;
- residue-ordered bridge $H$ and dyadic profile $d$;
- dense-profile and boundary-polynomial coefficient stems;
- boundary coefficients pulled back to temporal order, with occupied sources
  and complementary gaps marked;
- a compact restriction table whose rows state the hypothesis, exact
  quantity, bound, and pass/fail/not-applicable status.

Color will never be the only correspondence cue: phase labels, marker shapes,
and hover fields will carry the same mapping. Legends, when required, remain
outside the plot area.

## Authority And Source Boundary

The companion derives definitions, hypotheses, notation, and proved
restrictions from one source:

- [manuscript v5](../../research/integer-admissibility/manuscript-v5/source/manuscript-review.md);

The [canonical IA symbol glossary](../../research/integer-admissibility/reference/ia-canonical-symbol-glossary.md)
may be consulted only to prepare the final notation-difference endnote. No
result, hypothesis, construction, or interpretation is imported from the
larger IA stack. Existing code may be reused only after confirming that it
implements the v5 definition exactly; reuse does not import the source
artifact's terminology or research context.

## Completion Standard

The first version is complete when every preset can be executed from a clean
kernel and the reader can trace each displayed coefficient back to the
selected word without relying on hidden notebook state. Every theorem-facing
quantity must be checked against a direct definition on small examples, and
every conditional arithmetic panel must state why it is active or inactive.
