# Integer Admissibility Directions 08 — Sparse Zero-Avoidance

Date: 2026-08-09

Status: frozen; superseded by
[`ia-directions-09.md`](./ia-directions-09.md); not a proof claim

Supersedes:
[`ia-directions-07.md`](./ia-directions-07.md)

Reconciliation snapshot:
[`ia-sparse-zero-avoidance-program-reconciliation-2026-08-08.md`](../snapshots/ia-sparse-zero-avoidance-program-reconciliation-2026-08-08.md)

Active synthesis workspace:
[`sparse-zero-avoidance/`](../sparse-zero-avoidance/)

## 1. Objective And Epoch Change

The objective remains exclusion of every nontrivial positive integer cycle.
Direction 07's no-wrap extremal rigidity and exposed monotone carry completion
remain exact open interfaces, but APS has since exposed a stronger allocation
constraint: the obstruction group is one-dimensional while its canonical
legal representative is globally quantized, discontinuous, and carried by an
exponentially sparse legal language.

The active program is now:

> Treat positive closure as exact target avoidance. Use twisted global
> analysis for the generic legal bulk, seam/$S$-unit inverse theorems for
> structured spectral or tower exceptions, and multiscale residual-tower
> transversality for the final hard band.

This accepts neither a random-map proof nor analytic intractability. It
selects exact target-specific mechanisms compatible with the proved barriers.

## 2. Status And Sources

This document uses $[\mathrm P]$ for proved, $[\mathrm C]$ for
computer-assisted proved, $[\mathrm E]$ for empirical, $[\mathrm O]$ for
open, $[\mathrm H]$ for heuristic, and $[\mathrm N]$ for falsified or
insufficient.

| Source | Role |
|---|---|
| [`sparse-zero-avoidance-results.md`](../sparse-zero-avoidance/sparse-zero-avoidance-results.md) | Sparse Fourier barrier, exact target transfer, Boolean-cube cancellation, backward tower, and dyadic suffix code. |
| [`adversarial-pseudocycle-results.md`](../adversarial-pseudocycle/adversarial-pseudocycle-results.md) | Canonical quantizer mismatch, residual tower, seam charge/order, parent-depth coupling, and resonance lower bounds. |
| [`adversarial-pseudocycle-emp-results.md`](../adversarial-pseudocycle/adversarial-pseudocycle-emp-results.md) | Exact finite seam spectrum and one-cell mismatch-jump landscape. |
| [`cap-tower-first-return-results.md`](../cap-tower-first-return/cap-tower-first-return-results.md) | Rational-Catalan legal-language entropy and cap/ideal source mechanics. |
| [`signed-descent-polygon-results.md`](../signed-descent-polygon/signed-descent-polygon-results.md) | Semimodule enumeration, obstruction equivalence, and coprime legal geometry. |
| [`empirical-result-index.md`](../../empirical-result-index.md#er1--fixed-row-rho-bmod-d-random-residue-null-model) | Existing fixed-weight-word residue occupancy and Fourier null-model boundary. |

Directions select work; they do not broaden source hypotheses.

## 3. Established Methodological Spine

1. $[\mathrm P]$ `CTF-R13c` gives
   $|\operatorname{Legal}(a)|=n^{-1}\binom nu$ and an exponential deficit
   relative to $D$ at the Collatz density.
2. $[\mathrm P]$ `SZA-R1` proves every legal obstruction distribution is
   nearly maximally far from uniform in total variation and has forced
   aggregate nontrivial Fourier energy.
3. $[\mathrm P]$ `SZA-R2` identifies the exact target count as one Fourier
   inversion and realizes each twisted sum with $O(z)$ transfer states.
4. $[\mathrm P]$ `SZA-R3` supplies exact product-cosine cancellation on any
   legal independently toggleable cube.
5. $[\mathrm P]$ `APS-R17`, `SZA-R4`, and `SZA-R5` encode a height-minimal
   cycle as a terminal first hit satisfying nested affine and dyadic suffix
   compatibility at every scale.
6. $[\mathrm P]$ `SZA-R6` sends every height-minimal terminal hit into the
   positive first-return circuit and supplies a proper adjacent CRT window
   when the top rank is at least three.
7. $[\mathrm P]$ `APS-R20`--`APS-R24` reduce every zero corridor to one seam
   charge and force nonzero seams to grow near resonance.
8. $[\mathrm E]$ `APS-E1`--`APS-E2` show that full order is common while the
   canonical mismatch map can be flat, local, or row-wide on the stated
   finite domains.
9. $[\mathrm P]$ `SZA-R7` supplies a canonical legal cube of exact dimension
   $\delta(L)-1$ at every bridge; the remaining bulk debt is globalization of
   overlapping cubes, not local toggle existence.
10. $[\mathrm P]$ `SZA-R8`--`SZA-R9` identify frequencies with bounded dual
   residual words and connect them to APS primal walls through an exact
   Wronskian, corridor seam law, and bilinear uncertainty bound.
11. $[\mathrm P]$ `SZA-R10` recovers terminal-state digits but gives a peeled
    first-return amplitude only modulo $2^{H-1}$; the stronger $2^H$ modulus
    is unavailable.
12. $[\mathrm P]$ `SZA-R11` identifies every proper-window defect with the
    full rooted circuit holonomy up to a unit and gives the exact covering-
    window gluing criterion.
13. $[\mathrm P]$ `SZA-R12` combines the exact $2^{H-1}$ entrance modulus
    with the matching OAC cap. Every ordinary terminal minimum is pinned to
    at most one amplitude; failure is a logarithmic-rank giant-arc branch,
    with at most one exceptional minimum when $u>2T_3$.

## 4. P0 — Sparse Fourier Bulk

### IA-08/D1 — Canonical-Cube Globalization

$[\mathrm O]$ Convert the overlapping canonical cubes of `SZA-R7` into a
partition, bounded-overlap square function, or martingale estimate strong
enough to control the target sum or force one coherent local cube from a
large full coefficient.

### IA-08/D2 — Dual Major-Arc Inverse Theorem

$[\mathrm O]$ Upgrade the local energy bound `SZA-R7.8`--`SZA-R7.9` into a
fully typed ordered-carry theorem: every coherent canonical cube emits a
short bounded dual residual seam with explicit thresholds and endpoint
accounting.

## 5. P0 — Structured Major Arcs And Exact Overlaps

### IA-08/D3 — Primal--Dual Wall Transversality

$[\mathrm O]$ Use `SZA-R9` to prove the dense-wall alternative produces
target cancellation, while jointly sparse primal and dual walls force a
nonzero global seam holonomy or a proper correction component.

### IA-08/D4 — Corrected Tower--Window Localization

$[\mathrm P]$ **Discharged by `SZA-R12`.** The exact $2^{H-1}$ entrance
modulus and matching OAC cap preserve the height-independent uniqueness
threshold and isolate the giant-arc alternative. Excluding that alternative
belongs to D5.

## 6. P0 — Residual-Tower First-Hit Exclusion

### IA-08/D5 — Proper-Window Gluing And Holonomy

$[\mathrm O]$ Exclude simultaneous compatibility of:

1. the corrected dyadic entrance classes from `SZA-R10`;
2. the real centered-cell branches from `SZA-R4`;
3. dual ternary and proper-window reconstruction classes;
4. nested-mask legality and branch recurrence; and
5. zero `SZA-R11` holonomy at a nontrivial terminal first hit.

This includes the rank-three triangle branch and the corrected exceptional-
arc branch. Individual nonempty proper windows do not discharge it.

### IA-08/D6 — Exact Assembly

$[\mathrm O]$ Combine D1--D5 in `SZA-R2.1` to force the nontrivial closure
target count to zero.

## 7. Active Debts

| ID | Priority | Exact debt | Discharge condition |
|---|---|---|---|
| IA-08/D1 | P0 | Canonical-cube globalization | Control overlapping `SZA-R7` cubes or force one coherent cube from every large full coefficient. |
| IA-08/D2 | P0 | Dual major-arc inverse theorem | Emit a typed bounded dual seam from coherent canonical cubes. |
| IA-08/D3 | P0 | Primal--dual wall transversality | Prove dense walls cancel and jointly sparse walls have a proper reduction or nonzero holonomy. |
| IA-08/D5 | P0 | Proper-window gluing and holonomy | Exclude zero-holonomy gluing on the terminal rank-three and exceptional-arc branches. |
| IA-08/D6 | P0 | Exact target assembly | Force the target count in `SZA-R2.1` to zero. |
| IA-08/D7 | P1 | Typed OAC/SDP/SDN fallback | Apply existing exact carry/order/period results to a D3--D5 exceptional family. |
| IA-08/D8 | Separate | Negative all-rank atomic classification | Retain the negative-determinant program without importing positive sparse-language conclusions. |

Closed debt: `IA-08/D4` is discharged by `SZA-R12`.

## 8. Immediate Work Order

1. Globalize the canonical cubes and type the local energy-to-dual-seam
   compression.
2. Formulate the Wronskian dense-wall cancellation versus sparse-holonomy
   alternative.
3. Use `SZA-R12` to separate uniquely pinned ordinary minima from the
   logarithmic-rank giant-arc branch.
4. Prove pairwise window incompatibility or nonzero normalized holonomy on
   the triangle and held-out high-rank interfaces.
5. Route only the resulting short active seams into Diophantine fallback.

## 9. Computation And Promotion Gates

Prioritized computations are:

1. height-stratified primal--dual spectra with exact `SZA-R8.8` checks and
   dual seam words;
2. canonical-cube coherence and overlap diagnostics for candidate
   globalization inequalities;
3. all-window class intersections and normalized `SZA-R11` holonomy on the
   remaining held-out object; and
4. normalized rank-three holonomy across roots and omitted edges.

No terminal suffix constraint may be imposed on a nonterminal bridge.
`SZA-R12` may be used computationally only after the exact terminal hypothesis
$\mathbf q^{[H]}=0$ has been verified.

No naive full census is permitted on $(29,17)$, whose normalized legal set has
`38,036,848,410` members. Probes must stream, checkpoint, run detached, and
retain gate-specific partial outcomes. Finite random-like behavior cannot be
promoted into deterministic zero avoidance.

## 10. Retained And Demoted Routes

- Direction 07's ER/MCC pair remains open and available as a typed
  exceptional-family mechanism, but is no longer IA P0.
- APS dense recurrence, standalone seam catalogues, and bare adjacency support
  statistics are demoted unless they serve D3--D5.
- Better support/rank/coarea constants and independent resultant gates are
  secondary to target-specific spectral or tower assembly.
- Random sparse occupancy is a calibration model, not a theorem route.
- The positive sparse-language posture does not alter the separate negative
  debt.

## 11. State And Governance

[`State Packet 12`](../state-packets/ia-state-packet-12.md) is the
task-neutral mathematical baseline through `APS-R24` and `SZA-R1`--`SZA-R5`.
It is the surgical top-entrance/top-coordinate correction of the frozen
Packet 11 input baseline and deliberately omits
the priorities, debts, work order, and computation program governed here.
Post-packet results `SZA-R6`--`SZA-R12` are governed by the SZA results file
and theory result index pending a later explicit state-packet refresh.

Substantial theory pushes enter the SZA ledger. Proved statements enter the
governing results file and theory index. Direction 07 remains frozen
provenance. Strategy changes require another explicit reconciliation.
