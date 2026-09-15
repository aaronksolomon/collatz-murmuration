# Sparse Zero-Avoidance Directions 01

Date: 2026-08-09

Status: frozen; superseded by
[`sza-directions-02.md`](./sza-directions-02.md); not a proof claim

Predecessor material:
[`sza-old-directions.md`](./sza-old-directions.md)

Governing results:
[`../sparse-zero-avoidance-results.md`](../sparse-zero-avoidance-results.md)

Governing ledger:
[`../sparse-zero-avoidance-work.md`](../sparse-zero-avoidance-work.md)

## 1. Objective

Prove exact nonattainment of the closure target in the legal obstruction
language. The accepted architecture separates the generic bulk from the
structured exceptional band:

```math
\text{bulk}
\xrightarrow{\text{twisted-transfer cancellation}}
\text{major-arc exceptions}
\xrightarrow{\text{seam/overlap inverse theorem}}
\text{critical band}
\xrightarrow{\text{tower transversality}}
\varnothing.
```

## 2. Established Interfaces

1. `SZA-R1`: uniform mixing is impossible; aggregate nontrivial Fourier
   energy is exponentially forced.
2. `SZA-R2`: the closure-target count is one exact Fourier coefficient and
   every phase-local presentation has a $(z+1)$-state twisted transfer.
3. `SZA-R3`: an additive legal Boolean cube has exact product-cosine decay.
4. `SZA-R4`: terminal closure is backward exact membership in a nested affine
   contraction system.
5. `SZA-R5`: every terminal hit forces compatible unique dyadic suffix codes
   at all scales.
6. `SZA-R6`: every height-minimal terminal tower hit enters the positive
   first-return circuit and, at top rank at least three, has a proper
   adjacent CRT window.
7. `SZA-R7`: every legal bridge has a canonical additive cube of exact
   dimension $\delta(L)-1$; local cube existence is closed, while overlapping
   cube aggregation remains open.
8. `SZA-R8`: frequencies form a bounded dual residual language, the
   height-normalized target phase is an exact primal--dual pairing, and the
   toggle phases lie on one space--scale transfer field.
9. `SZA-R9`: primal and dual residuals obey an exact Wronskian; dual zero
   corridors have one seam/order law, and simultaneous seams obey a bilinear
   complement-size bound.
10. `SZA-R10`: terminal suffix codes give state digits, but a peeled CTF
    first-return amplitude is determined only modulo $2^{H-1}$.
11. `SZA-R11`: proper-window defects and full rooted circuit defects are one
    holonomy up to a unit; compatible covering windows glue uniquely.
12. `SZA-R12`: the $2^{H-1}$ entrance modulus and matching OAC cap give
    height-independent tower--window localization; failure lies in at most one
    logarithmic-rank giant-arc branch when $u>2T_3$.
13. `APS-R20`--`APS-R24` and `APS-E1`--`APS-E2`: the exceptional seam carries
    the sole cyclic obstruction, primitive order is common on the finite
    atlas, and the canonical representative has plateau/local/avalanche moves.

## 3. Active Debts

| ID | Priority | Exact debt | Discharge condition |
|---|---|---|---|
| SZA-D1 | P0 | Canonical-cube globalization | Partition, average, or square-function-control the overlapping `SZA-R7` cubes strongly enough that a large full coefficient forces a large coherent local cube. |
| SZA-D2 | P0 | Dual major-arc inverse theorem | Convert coherent canonical cubes into a short typed dual residual seam with explicit thresholds and bounded endpoint accounting. |
| SZA-D3 | P0 | Primal--dual wall transversality | Use `SZA-R9` to prove that separated wall sets force cancellation, while jointly sparse walls force a nonzero seam holonomy or a proper reduction. |
| SZA-D5 | P0 | Proper-window gluing and holonomy | Prove local proper-window reconstructions cannot all agree with zero `SZA-R11` holonomy; include the rank-three triangle and any corrected giant-arc branch. |
| SZA-D6 | P1 | Exact target assembly | Combine D1--D5 in `SZA-R2.1` to force the nontrivial target count to zero. |
| SZA-D7 | P2 | Typed Diophantine fallback | Apply APS/OAC/SDP/SDN or linear-form estimates only to the short active seam language emitted by D2--D5. |

Closed debt: `SZA-D4` is discharged by `SZA-R12`. The remaining giant-arc
exclusion is part of `SZA-D5`, not a localization debt.

## 4. Immediate Theory Order

1. Globalize the canonical cubes through a Boolean-interval decomposition,
   bounded-overlap square function, or fixed-order martingale decomposition.
2. Type the anchor-arc compression needed to upgrade `SZA-R7.8`--`R7.9` into
   a rigorous sparse ordered dual-seam theorem.
3. Use the `SZA-R9` Wronskian to formulate the exact dense-wall cancellation
   versus sparse-joint-holonomy alternative.
4. Apply `SZA-R12` to split terminal hits into uniquely pinned ordinary
   minima and the logarithmic-rank giant-arc branch.
5. Prove pairwise proper-window incompatibility or nonzero normalized
   holonomy on the rank-three and held-out high-rank interfaces.

## 5. Active Computation Gate

The completed initial round rejects magnitude-only major/minor budgeting,
real first-hit separation, universal defect sign, and individual-window
nonemptiness as closure mechanisms. It selects the following certificate-led
probes.

### 5.1 Spike G — Height-Stratified Primal--Dual Spectrum

On the existing exact spectral rows, stratify bridges by height $H$ and verify
`SZA-R8.8` bridgewise. For every selected frequency record

```math
\mathbf d^{(k2^{-H})},
\qquad
|\operatorname{supp}\mathbf d|,
\qquad
\text{longest dual-zero corridor},
\qquad
h_I^\vee,
\qquad
\operatorname{ord}(k).
```

The probe asks whether target-coherent contributions collapse to a small
held-out-stable family of dual seam words after height normalization. It is
falsified as a classifier if comparably coherent contributions retain
high-complexity, row-specific dual languages.

### 5.2 Spike H — Canonical-Cube Coherence And Overlap

For every declared large or target-coherent coefficient, evaluate the exact
`SZA-R7` cube at every bridge, its toggle energy, threshold-exception count,
and the multiplicity with which each legal bridge is covered by candidate
base cubes. Test preregistered Boolean-interval, square-function, and
fixed-order martingale aggregations separately. The target is a quantitative
globalization inequality, not another marginal correlation.

### 5.3 Spike I — Window Gluing And Normalized Holonomy

For ordinal $19{,}468$, intersect exact candidate classes across all proper
windows at entrance $11$, identify the smallest incompatible window family,
and compute the rooted `SZA-R11` holonomy for every common reconstruction.
For every rank-three local amplitude, normalize the omitted-edge defect to
$A_I\Delta_i$ and compare presentations at different roots and omitted
edges. Report zero/nonzero, gcd/order, and exact unit relations only.

### 5.4 Terminal-Scope Gate For Further Tower Computation

No completed high-rank survivor is a terminal tower hit. Do not impose
terminal suffix digits on those nonterminal objects. `SZA-R12` now supplies
the corrected theorem, but a later tower/window probe may apply it only to an
input satisfying the exact terminal hypothesis $\mathbf q^{[H]}=0$.

### 5.5 Program Standard

A probe is prioritized only if it tests one of these decisions:

- whether height normalization compresses coherent frequencies into a typed
  bounded dual-seam language;
- whether an explicit aggregation of canonical cubes yields a quantitative
  full-coefficient inequality;
- whether proper-window classes fail by a smallest incompatible gluing family
  or a nonzero normalized holonomy; or
- whether the uniquely pinned `SZA-R12` amplitude has nonzero normalized
  holonomy, or its exceptional giant arc has a short typed seam certificate.

Every residue study must distinguish the normalized legal-bridge population
from the existing fixed-weight-word `ER1` population. Every tower study must
stream accepted states and gate counters. No naive enumeration of the
`38,036,848,410` bridges on $(29,17)$ is admissible.

Each probe must preregister:

1. the exact legal population or sampling law;
2. the exact obstruction presentation and closure target;
3. the structural score or gate used to define exceptional objects;
4. the outcome that supports continued work on the route; and
5. the outcome that falsifies the tested mechanism or forces its revision.

Outlier certificates and major-arc scores must be defined before inspecting
the corresponding spectrum. A certificate designed after observing an
outlier is exploratory and must be tested on held-out rows before it can guide
the theorem program.

## 6. Deprioritized Routes

- broad random minimax or support/rank/coarea searches;
- endpoint jump-support statistics without braid, spectrum, or tower use;
- exhaustive bounded seam-word catalogues without an outlier/overlap input;
- independent resultants lacking a target-specific assembly theorem;
- one-template SMT runs whose `UNKNOWN` does not isolate a mathematical gate;
- further local monotonicity or ordinary equidistribution claims.

## 7. Scope Firewall

This program does not infer deterministic zero avoidance from a random sparse
occupancy model. It does not treat large aggregate Fourier energy as a
failure of target-specific cancellation. It does not infer exact-overlap
nonmembership from dimension or entropy. APS finite data do not establish an
unbounded critical band.

## 8. Governance

This file is the only active numbered SZA direction epoch. A material strategy
change creates `sza-directions-02.md`, freezes this file, and advances the
stable pointer. Theory pushes enter the SZA ledger before promotion. Analytic
results enter the SZA results file and theory index. APS retains seam and
quantizer source claims; CTF/SDP retain legal-language enumeration. Broader
strategy changes remain subject to reconciliation through the active IA
direction epoch.
