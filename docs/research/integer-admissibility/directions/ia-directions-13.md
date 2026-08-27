# Integer Admissibility Directions 13 — Exact Cyclic Boundary Transport

Date: 2026-08-24

Status: frozen; superseded by IA Direction 14; BHC arm frozen; no computation
authorized by this file

Accepted reset:
[`IA exact boundary-transport reconciliation`](../snapshots/ia-boundary-transport-2026-08-24.md)

Successor:
[`IA Direction 14`](./ia-directions-14.md)

Predecessor:
[`IA Direction 12`](./ia-directions-12.md)

Frozen final compute companion:
[`IA13-CDIR-04`](../compute-directions/IA13-CDIR-04.md)

Primary theorem layers:
[`EIS results`](../endpoint-image-tractability/endpoint-image-results.md),
[`XRS results`](../cross-row-structure/cross-row-structure-results.md), and
[`BHC results`](../borel-hall-categorification/borel-hall-results.md)

Local active direction:
[`EIS Direction 02`](../endpoint-image-tractability/directions/eis-directions-02.md).
[`BHC Direction 02`](../borel-hall-categorification/directions/bhc-directions-02.md)
is frozen and the BHC workspace is on hold.

## 1. Epoch Change

Direction 12 organized the distinguished full-$D$ target through cyclic
replicas, anchored compression, legal rectification, growing modulus, and
row-scale diagnostics. The completed theorem/compute round now determines
three of its previously open interfaces exactly.

### 1.1 Affine-quiver closure

On a positive coprime row with $z>1$, put

```math
k_{\mathrm{leg}}:=2+\left\lfloor\frac uz\right\rfloor.
```

`BHC-R8` gives the exact legal Hall wedge, `BHC-R9` gives the ordinary thick
closure and relative derived quotient, and `BHC-R10` gives

```math
k_{\mathrm{leg}}+2\le j\le n-2
\Longrightarrow
\operatorname{CarBlk}_w(j)
\in\operatorname{ExtKar}^{\mathrm{leg}}_{u,z}.
\tag{IA-13.1}
```

Thus additive/Serre/ordinary derived closure is no longer an open
categorification gate. The later `BHC-R11`--`BHC-R13` standard phasewise lift
exists after denominator clearing for every word, has split labeled
rerooting, and has cyclic ranks that reconstruct the complete word and orbit
without canonically supplying legal incidence maps. BHC is therefore no
longer a working edge.

### 1.2 Temporal seam matching

For a binary cut $W=UV$ and integer target $x$, `XRS-R20` proves

```math
\operatorname{Def}_x(UV)=0
\iff
\frac{\operatorname{Def}_x(U)}{2^{|U|}}
=-
\frac{\operatorname{Def}_x(V)}{3^{|V|_1}}
=\operatorname{Disp}_x(U)\in\mathbb Z.
\tag{IA-13.2}
```

For a typed temporal height channel, closure is exact intersection of
$\operatorname{FwdTrace}_h(x)$ and $\operatorname{BackTrace}_h(x)$, and

```math
|\operatorname{FwdTrace}_h(x)|\le1.
\tag{IA-13.3}
```

The first live compression problem is therefore the structure of the exact
backward ternary trace together with legal height compatibility, not a hull
of the original defect set.

### 1.3 Signed and rooted-ball reductions

`EIS-R33` makes signed legal rectification an explicit integral projection;
positive $0/1$ incidence and legal realization are strictly later layers.
`EIS-R34` gives the exact covariant arc kernel

```math
\operatorname{ArcOv}_{\ell,v}(R)
=\#\{(x,y)\in[-R,R]^2:3^vx\equiv2^\ell y\pmod D\}
\tag{IA-13.4}
```

and centers the remaining target-specific information in
$\operatorname{SelfRes}_{w,\zeta}(R)$ and
$\operatorname{PairRes}_{w,\zeta}(R)$. Raw fixed-target overlap and
unconditioned pair multiplicity are closed as independent coordinates.

### 1.4 Organizing principle and scope

The proved content is the conjunction of (IA-13.1)--(IA-13.4), not the
universal assertion that every interior is saturated. Direction 13 adopts
the following research rule:

```math
\boxed{
\text{when an exact closure absorbs the interior, preserve the smallest
typed boundary record whose cyclic return is still equivalent to closure}.}
\tag{IA-13.5}
```

The zero fiber remains one obstruction viewed through several exact
presentations. A new boundary record is useful only if it is lossless for a
stated interface and survives rerooting, integrality, and legal compatibility.

The completed backward-trace and BHC rounds warn that the "smallest"
lossless cyclic boundary may still have growing or nearly full state
complexity. The accepted successor
[`IA Direction 14`](./ia-directions-14.md) governs that hard-edge reset.

## 2. Closed, Frozen, Or Demoted Branches

| Branch | Exact disposition |
|---|---|
| Real, integer-box, and one-coset AP defect hulls | Falsified by exact missing-displacement witnesses; replaced by `XRS-R20` traces. |
| Signed legal HNF/SNF calibration | Closed by `EIS-R31` and the projection `EIS-R33`; positivity and incidence remain. |
| Raw cyclic carry as a legal categorical object | Excluded by `BHC-R7`; only a separately proved boundary or relative source may continue. |
| Legal additive, Serre, extension, or ordinary thick closure tables | Analytically determined by `BHC-R6`, `BHC-R8`, and `BHC-R9`; no scale enlargement. |
| Ordinary BHC relative derived quotient | Too coarse by `BHC-R9a`; retains only bounded initial weights near criticality. |
| Standard phasewise filtered BHC lift | Closed as an autonomous working edge by `BHC-R11`--`BHC-R13`: it exists for every word after denominator clearing, is split under labeled rerooting, and supplies no canonical legal incidence map. |
| Fixed-target rooted-ball overlap and adjacent-offset excess | Explained/demoted by covariant transport and `EIS-R34`; only centered arc-conditioned residuals remain eligible. |
| `IA12-CDIR-03` modulus-to-row ladder | Blocked because the RT-1 discovery gate failed; no transfer to RT-2. |
| Generic nonzero replicas, target-blind moments, and raw zero absence | Retained only as controls, never as zero-specific evidence. |

## 3. Active Program

### A. Exact Backward-Trace Structure — P0

Classify $\operatorname{BackTrace}_h(x)$ after the exact ternary divisibility
normalization. Eligible outcomes are:

1. a proved singleton or bounded-multiplicity regime;
2. a precise coset/automaton description with a lossless membership test;
3. an explicit unbounded-complexity family closing that compression class.

Every claim must retain the absolute cut, outer and seam heights, suffix
length and weight, and the exact displacement value.

### B. Multiseam Cyclic Coherence — P0

For a hypothetical zero orbit, `XRS-R20e` supplies the integral field
$\operatorname{Disp}_j(w;x)$. Determine the exact compatibility imposed by
two or more cuts and by rerooting. The target is a proved inverse alternative:

```math
\boxed{
\text{integral cyclic displacement field}
\Longrightarrow
\begin{cases}
\text{rigid backward-trace collapse},\\
\text{proper affine factorization or descent},\\
\text{positive filtered legal boundary lift},\\
\text{or an explicitly typed high-complexity survivor}.
\end{cases}}
\tag{IA-13.O1}
```

This is open. Each branch requires an exact definition and proof of
exhaustiveness before it becomes a theorem or computation target.

### C. BHC Re-Entry Boundary — Frozen

BHC is on hold. It reopens only if independently defined integral legal
incidence or geometric correspondence data escape the multiplicity symmetry
of `BHC-R13`. Rank identities, chosen multiplicity bases, another filtered
phase presentation, or another character/closure reformulation do not reopen
it.

### D. Positive Legal Realization — P1, Layered

Starting from `EIS-R33`, pass separately through

```math
\text{signed span}
\longrightarrow
\mathbb Z_{\ge0}\text{ coefficients}
\longrightarrow
0/1\text{ incidence}
\longrightarrow
\text{ideal/filter closure}
\longrightarrow
\text{neutral containment and decoding}.
\tag{IA-13.6}
```

No implication may skip a layer. A filtered BHC construction is relevant
only if it supplies one of these missing implications or proves it
impossible.

### E. Arc-Conditioned Self-Incidence — Completed Finite Diagnostic

The stored `BD-1` calculation found $11/18$ zero-extreme cells and $7/18$
absorbed cells, but no fixed panel/coordinate/direction survived on three
consecutive rows. Every reconstructed witness wrapped. No held-out or scaling
gate opened, and no lossless interface to the seam trace is known.

### F. Growing-Row And Modulus Questions — P1, Subordinate

Growing-modulus spectral gaps, maximum rooted multiplicity, moving cores, and
row-size transition phenomena remain eligible only when attached to an exact
boundary coordinate from A--E. Direction 13 does not authorize a new broad
row census or reopen the blocked modulus ladder.

## 4. Active Debts

| ID | Priority | Exact debt | Discharge condition |
|---|---|---|---|
| IA-13/D1 | P0 | Backward ternary trace | Prove a lossless structural classification of $\operatorname{BackTrace}_h(x)$, or exhibit a family closing the proposed compression class. |
| IA-13/D2 | P0 | Multiseam cyclic coherence | Derive an exhaustive two-or-more-cut compatibility theorem for $\operatorname{Disp}_j(w;x)$ with legal heights and rerooting retained. |
| IA-13/D3 | Frozen | Standard filtered legal category | Standard phasewise object and split rerooting discharged by `BHC-R11`; re-entry requires new canonical legal incidence data. |
| IA-13/D4 | Frozen | BHC relative obstruction | No autonomous relative class survives `BHC-R11`--`BHC-R13`; a new source must first escape their symmetry and rank-completeness boundary. |
| IA-13/D5 | P1 layered | Positive legal realization | Establish or obstruct each implication in (IA-13.6), including containment and decoding. |
| IA-13/D6 | Finite phase complete; analytic gate closed | Arc-conditioned self-incidence | `BD-1` is complete with no stable rowwise direction and no seam interface; reopen only from a new analytic implication, not more rows. |
| IA-13/D7 | Synthesis | Boundary-to-zero exclusion | Prove that every hypothetical zero violates at least one exact boundary return condition on a stated infinite cycle-facing row class. |
| IA-13/D8 | Separate | Signed and noncoprime domains | Transfer a boundary theorem only through an explicit sign- or sheet-correct interface. |
| IA-13/D9 | P1 metatheory | Transition/incompleteness boundary | Characterize which bounded-depth, target-blind, or interior-saturated summaries necessarily factor through the closed interfaces above. |

## 5. Direction-12 Debt Disposition

| Direction-12 debt | Direction-13 disposition |
|---|---|
| D1--D3 cyclic inverse, replicas, anchored compression | Refactored into D1--D2 and D7 around the exact displacement field; replica/anchored coordinates remain imports only when they constrain its boundary return. |
| D4 legal rectification | Split into D3--D5; signed projection is closed, positive realization remains. |
| D5 high-rank containment | Retained as a terminal subcase of D5, not a primary chart. |
| D6--D7 growing modulus and row-scale compute | Broad ladder frozen; only boundary-conditioned diagnostics survive in D6 and D9. |
| D8 full-$D$ exclusion | Becomes D7. |
| D9 signed/noncoprime | Becomes D8. |
| D10 lossy-method incompleteness | Becomes D9 with the new exact factorization examples. |
| D11 categorical lift | Ordinary and standard phasewise portions discharged; D3--D4 frozen pending genuinely new incidence data. |

## 6. Theory Sequence

1. Retain `XRS-R21` as the closure of universal bounded backward-trace models.
2. Derive multiseam cyclic compatibility for $\operatorname{Disp}_j(w;x)$
   without presuming a bounded state space.
3. Enter positive legal realization layer by layer only from a
   coordinate-correct producer.
4. Use row scale or modulus scale only after a surviving exact boundary
   invariant demands it.
5. Transfer the surviving exact interfaces to Direction 14.

## 7. Computation Gate

The active design is
[`IA13-CDIR-04`](../compute-directions/IA13-CDIR-04.md). It contains only two
immediately typable stored-data phases:

1. exact backward-trace structure on the existing XRS temporal panels;
2. exact arc-conditioned centered residuals on the existing EIS profiles.

Both stored-data phases are complete; `BD-2` remains gated because no lossless
common object is defined. No further phase is authorized here. A new BHC
computation is ineligible unless independently defined legal incidence data
first provide a finite exact falsification predicate.

## 8. Exact Open Boundary

Direction 13 does not prove that boundary complexity is bounded, that
multiseam coherence compresses, that centered small-ball residuals persist,
or that the zero fiber is empty. Its completed BHC arm proves only the
standard phasewise firewall, not a universal categorical no-go theorem. Its
contribution is the narrower exact-interface boundary inherited by the
hard-edge reset in Direction 14.
