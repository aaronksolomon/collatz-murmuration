# IA12 Compute Direction 02 — Structural Coupling Discriminants

Date: 2026-08-22

Status: frozen completed structural-coupling companion; superseded for active
computation by `IA12-CDIR-03`

Governing strategy:
[`IA Direction 12`](../directions/ia-directions-12.md)

Current state boundary:
[`IA State Packet 13.4`](../state-packets/ia-state-packet-13.4.md)

Predecessor:
[`IA12-CDIR-01`](./IA12-CDIR-01.md)

Successor:
[`IA12-CDIR-03`](./IA12-CDIR-03.md)

Return audit:
[`Packet-13.3 unification-return audit`](../IA-SP13.3-unification-audit.md)

Hard-edge audit:
[`Packet-13.3 hard-edge return audit`](../IA-SP13.3-hard-edge-audit.md)

Borel–Hall audit:
[`BHC theory-return audit`](../borel-hall-categorification/BHC-return-audit.md)

Primary theorem sources:

- [`EIS results`](../endpoint-image-tractability/endpoint-image-results.md)
  for critical types, rational carry torsors, pair-difference blindness,
  cyclic carry sections, exact dyadic--ternary genealogy, absolute state
  pinning, and layered signed Pascal rectification;
- [`XRS results`](../cross-row-structure/cross-row-structure-results.md) for
  Farey-parent decomposition, positive seam defects, coupled parent systems,
  and exact temporal-block attainable channels;
- [`RWZ results`](../root-word-zero-exclusion/root-word-zero-exclusion-results.md)
  for legal containment, contact states, and the high-rank realization
  boundary;
- [`BHC results`](../borel-hall-categorification/borel-hall-results.md) for
  the exact affine-Borel Pascal categorification, coefficient-ring firewall,
  semimodule/cell-index crosswalk, and positive categorical carry object; and
- [`CDIR-01 compute returns`](../endpoint-image-tractability/compute-returns/)
  for the completed exact atlas, frontier, replica, and anchored-projection
  populations.

## 1. Epoch Change And Current Compute Status

`IA12-CDIR-01` completed its first four authorized phases on seven exhaustive
rows through $n=23$:

```math
\text{baseline atlas}
\longrightarrow
\text{Pareto frontier}
\longrightarrow
\text{replica lift}
\longrightarrow
\text{anchored lift}.
\tag{IA12-CD02.1}
```

The final population contains exact nonzero-fiber controls and preserves its
hard witnesses, but it supplies neither a zero necklace nor a coordinate-
correct legal image of an ambient rooted circuit. Consequently predecessor
Phase 05 is blocked at its declared legal-construction gate, and Phase 06 has
no surviving proved sufficient state to optimize. Neither phase was run.

The unification return proposed four computations. Their disposition against
the completed epoch is:

| Proposed computation | `CDIR-01` coverage | Successor disposition |
|---|---|---|
| Critical-triple atlas | Partial: Phase 03 classified selected nonzero-fiber pairs/triples and critical reuse, but found no same-necklace pair and had no zero target | Retain only after a typed ternary or joint-valuation statistic is defined; do not repeat generic triple enumeration |
| Farey defect-cone propagation | None | New theory-gated cross-row phase |
| Multiscale endpoint/information spectrum | Partial: modulus, frontier, critical, and anchored coordinates exist, but conditional information contribution was not computed as a dependency object | Eligible first successor phase using pinned existing streams before any new census |
| Relative rectification and realizability solver | Only the gate: ambient circuits were typed nonlegal and terminal containment was not entered | Split into a relative-boundary phase and a later layered realizability phase; neither may assume a legal producer |

Thus `CDIR-02` is a material successor, not an extension of the completed
phase numbering. The promoted `EIS-R26`--`EIS-R30` and `XRS-R19` packages
subsequently discharged several typing gates. Their runnable finite controls
are recorded in Section 8; no computation is currently active or
preregistered.

## 2. Governing Structural Question

The predecessor asked which existing coordinate first removes a hard
survivor. The successor asks which *coupling between coordinates* carries
information unavailable to either coordinate alone:

```math
\boxed{
\text{which exact dependency among target, cyclic genealogy, Farey scale,
and legal boundary first reduces endpoint uncertainty?}}
\tag{IA12-CD02.2}
```

The program discriminates between:

1. genuine conditional endpoint information already latent in the completed
   atlas;
2. a joint dyadic--ternary restriction on one cyclic critical triple;
3. a scale-transfer restriction on legal Farey block defects;
4. a nonzero relative obstruction to moving ambient identities into legal
   support; and
5. nonrealizability appearing only after one common legal parent and its
   integral state genealogy are imposed.

Failure to define one of these objects exactly is a theory stop, not a reason
to substitute a larger census.

## 3. Exact Coordinate Types

### 3.1 Conditional endpoint information

For a finite exact population $\Omega$, let $R_M$ be the endpoint residue
modulo a typed modulus $M$, and let $\mathcal F_j$ be the finite partition
generated by the first $j$ accepted coordinates. Eligible quantities are
exact fiber counts and entropy differences

```math
H(R_M\mid\mathcal F_j)-H(R_M\mid\mathcal F_{j+1}),
\qquad
\max_r|R_M^{-1}(r)\cap C|
\quad(C\in\mathcal F_j),
\tag{IA12-CD02.3}
```

with the finite population, logarithm convention, target label, and modulus
type recorded. These are dependency diagnostics, not asymptotic entropy
bounds. The zero target must be reported separately; a target-blind average
cannot stand in for it.

For every preserved oriented pair, first define

```math
C_\Delta^\circ
:=C_\Delta-q\operatorname{CarKer}_{n,u}
=\operatorname{NumDD}_{w^+}-\operatorname{NumDD}_{w^-}.
\tag{IA12-CD02.3a}
```

By `EIS-R27`, first reverse-jet depth, centered-core degree/span, and the
universal $q\operatorname{CarKer}_{n,u}$ contribution are algebraically
dependent. They must be grouped as one dependency block or removed before an
incremental-information claim. The exact target cofactor is the affine carry-
coset order, not an independent shape statistic.

### 3.2 Joint critical valuation record

For three distinct same-critical-type roots with actual integral states, the
candidate record is

```math
\left(
\nu_2(x_i-x_j),
\nu_3(x_i-x_j),
\operatorname{arc}(i,j)
\right)_{1\le i<j\le3}.
\tag{IA12-CD02.4}
```

For a same-fiber quotient $q_{ij}$, `EIS-R29` proves the exact controls

```math
\min\{\nu_2(q_{ij}),k\}=\operatorname{lcp}(p_i,p_j),
\qquad
\min\{\nu_3(q_{ij}),U\}
=\operatorname{tdepth}_U(s_i,s_j).
\tag{IA12-CD02.4a}
```

The existing $54$ nonzero same-type triples may therefore be used as an
affine-quotient valuation-topology control. They are not positive orbit
states, same-necklace arcs, or zero-specific state-ceiling data. A main zero
phase still requires an actual same-necklace zero triple or a theorem that
eliminates it without computation.

### 3.3 Farey defect state

For a typed block $W$ and proposed state $x$, define

```math
\operatorname{Def}_x(W):=\rho(W)-xD(W),
```

so the established concatenation laws give

```math
\operatorname{Def}_x(UV)
=3^{u(V)}\operatorname{Def}_x(U)
+2^{n(U)}\operatorname{Def}_x(V).
\tag{IA12-CD02.5}
```

For a contiguous temporal block, `XRS-R19` supplies the sufficient state

```math
(\text{absolute cut},h_-,h_+,
\operatorname{AttDef}_B(h_-,h_+;x)).
\tag{IA12-CD02.5a}
```

It composes by the same weighted union as (IA12-CD02.5). A computational
state must still specify whether it preserves the exact attainable set,
interval hull, convex cone, residue set, or projective ratio. Replacing an
attainable set by its hull is a relaxation and must preserve a witness to
every introduced false positive. `XRS-R19` does not prove that a genuinely
two-dimensional Farey seam is a temporal cut; any additional seam datum must
be retained.

### 3.4 Relative legal-boundary class

For an integral polynomial source $F$ of degree at most $n-1$, `EIS-R30`
defines the exact signed relative class

```math
\operatorname{RelPoly}_{u,z}(F)
\in
\mathbb Z[X]_{\le n-1}/
\operatorname{Span}^{\mathrm{leg}}_{u,z},
\tag{IA12-CD02.6}
```

whose vanishing is equivalent to a signed integer canonical-Frobenius
polynomial realization. This layer is computable by HNF/SNF. It is followed,
without conflation, by nonnegative integer, $0/1$ incidence, ideal/filter
closure, neutrality/containment, and decoded-child layers. “Minimum boundary
leakage” remains noncanonical unless defined inside one of these exact layers.

`BHC-R1` identifies this polynomial layer as a $K_0$ character shadow, and
`BHC-R4` supplies a positive categorical carry object on the zero fiber. A
categorical comparison is not yet a computable coordinate: it first requires
a defined legal exact/Serre/thick subcategory, a valid relative invariant,
and a finite witness representation. Equality or vanishing in $K_0$ is not a
categorical lift.

### 3.5 Layered contact realizability

A later solver may add constraints only in this order:

```math
\text{scalar contact equations}
\subseteq
\text{primitive block realizability}
\subseteq
\text{local parent compatibility}
\subseteq
\text{one global legal parent}
\subseteq
\text{decoded integral state genealogy}.
\tag{IA12-CD02.7}
```

Every unsatisfiable instance must identify the first inconsistent layer.
Every satisfying instance must preserve a reconstructible witness. A relaxed
scalar model is a negative control, not evidence that legal containment
exists.

## 4. Program Phases And Gates

### Phase 01 — Conditional information spectrum

Use the pinned `CDIR-01` streams before generating new objects. Quantify the
incremental endpoint information contributed by modulus scale, critical type,
cyclic pair/triple data, reverse-run jet, signed carry class, and primitive
rooted core. Report zero, matched nonzero, prime-$D$, composite-$D$, and
nearby-modulus controls separately.

**Entry gate:** exact reconciliation of the four predecessor populations;
verification of (IA12-CD02.3a) and the `EIS-R27` jet/degree identity on every
pair; and a preregistered conditioning order plus order-sensitivity controls.

**Stop:** if apparent information vanishes under target-label permutation or
changes arbitrarily with coordinate order, return a target-blind redundancy
diagnosis rather than expanding the panel.

### Phase 02 — Critical-triple valuation topology

Classify joint ultrametric tree types and cyclic arcs only on a population
satisfying Section 3.2. Preserve all violations of a proposed ternary rule.

**Entry gate:** for the control phase, use only the existing same-fiber,
same-type triples with the canonical affine quotients $q_{ij}$ and the exact
capped statistics (IA12-CD02.4a). For the zero phase, require actual positive
integral states from one necklace.

**Stop:** no control outcome may be transferred to a zero-state ceiling,
same-necklace arc, or cycle exclusion. If the control shows only generic
ultrametric behavior, return to `IA-12/D2` without expanding the census.

### Phase 03 — Farey attainable-defect propagation

Propagate exact legal attainable states across a bounded continued-fraction
or Farey decomposition and compare them with interval/cone relaxations.
Preserve the first interface pattern responsible for every false relaxed zero.

**Entry gate:** an audited identification of the chosen decomposition with
the contiguous temporal blocks of `XRS-R19`. A non-temporal Farey seam must
first receive a proved augmented sufficient state.

**Stop:** if scalar defect or an interval hull forgets the first falsifying
interface, record that insufficiency and do not scale the relaxation.

### Phase 04 — Relative rectification obstruction

For a correctly normalized integral source polynomial, compute the exact
signed class of `EIS-R30` by HNF/SNF. Only a zero signed class may proceed to
nonnegative, $0/1$, and filter-closure feasibility.

**Entry gate:** a source theorem fixing the exact root chart, degree,
integrality, rerooting rule, and normalization $F(2)=24mD$. The cyclic carry
section is eligible only after conversion to such an integral source. Any
categorical subphase additionally requires the theory gates of BHC Direction
01 and a workspace-local preregistration defining exact objects, morphisms,
equivalence, and witnesses. Its finer sequential program is
[`BHC01-CDIR-01`](../borel-hall-categorification/compute-directions/BHC01-CDIR-01.md).

**Stop:** any coordinate reflection, boundary-cell ambiguity, or rooting-
dependent answer returns the object to `IA-12/D4` theory. If the proposed
categorical invariant factors completely through $K_0$, record that
nonselectivity and do not scale it.

### Phase 05 — Layered legal realizability

Apply the nested constraint system (IA12-CD02.7) to genuine outputs of Phase
04 or to explicitly declared relaxed controls. Seek the first unsatisfiable
coupling or preserve an exact adversarial realization.

**Entry gate:** Phase 04 supplies a coordinate-correct legal object, or the
preregistration labels the entire population as a nonlegal negative control.

**Stop:** no conclusion may cross from a relaxed control to the `RWZ-R30`
containment domain without a proved producer theorem.

Every phase requires separate user authorization and a workspace-local
preregistration. Completion of one phase does not authorize the next.

## 5. Controls And Non-Extrapolation

Every eligible phase must distinguish:

- distinguished zero versus target-label permutations;
- same-necklace roots versus unrelated same-fiber replicas;
- actual integer states versus rational or modular pseudo-states;
- exact attainable sets versus interval, cone, or convex-hull relaxations;
- canonical legal cells versus ambient or reflected cells;
- prime-$D$, composite-$D$, and matched nearby-modulus controls; and
- genuine containment hypotheses versus scalar contact equations alone.

Small exact panels are preferred. A larger panel is eligible only after the
smaller computation has isolated a stable typed invariant and a specific
falsification target. No finite absence extrapolates to cycle exclusion.

## 6. Witness Preservation

In addition to the predecessor's row, word, root, residue, and artifact
identities, preserve:

- the complete conditioning cell for every information statistic;
- all three roots, actual states, pair valuations, and intrinsic arcs for a
  critical triple;
- the Farey tree, exact child states, relaxed hull, and first false-positive
  interface for defect propagation;
- the ambient circuit, legal generator basis, relative certificate, and
  rerooting convention for rectification;
- for any later categorical subphase, the exact object/filtration, morphism
  or extension witness, legal-boundary leakage, and its $K_0$ image; and
- the first satisfiable/unsatisfiable layer plus a reconstructible model or
  certificate for realizability.

Aggregate phase diagrams or solver verdicts without reconstructible witnesses
are insufficient.

## 7. Ownership And Theory Routing

| Phase | Primary owner | Theory route |
|---|---|---|
| 01 conditional information | Endpoint Image Tractability | `IA-12/D1`--`D3`, or `D10` if the data prove only summary redundancy |
| 02 joint valuation topology | Endpoint Image Tractability | `IA-12/D2` |
| 03 Farey defects | Cross-Row Structure | `IA-12/D6`, with EIS as secondary endpoint owner |
| 04 relative rectification | Endpoint Image Tractability; BHC owns any later categorical subphase | `IA-12/D4`, `IA-12/D11` |
| 05 layered realizability | Root-Word Zero Exclusion only after the legal-entry gate | `IA-12/D5` |

Mixed phases use one primary preregistration, one raw-output location, and one
ledger entry. Cross-links do not duplicate raw output or factual returns.

## 8. Current Gate

No `CDIR-02` phase is active. This section records its terminal gate.

- Phase 01 is complete on the pinned `CDIR-01` streams. Every block's exact
  collision contribution ranged from zero to positive across conditioning
  orders; collision and entropy shifted-control rankings reversed for the
  critical and jet-carry blocks; and the primitive core was predominantly
  control-level. No larger information census is open. The factual return is
  [`EIS Conditional Information 01`](../endpoint-image-tractability/compute-returns/2026-08-23-EIS-condinfo-01.md).
- Phase 02's exact nonzero-fiber control is complete on the existing $54$
  same-type triples. Dyadic--ternary close-pair alignment was generic, and
  the apparent dyadic/cyclic-arc deviation vanished after exact capped-prefix
  and rooted-edge adjustment. No larger nonzero triple census is open. The
  zero-specific phase remains blocked on an actual same-necklace integral-
  state population.
- Phase 03's typed temporal control is complete on the two smallest exact
  determinant-one children. All $9$ targets were false real-hull zeros, and
  $(n,u,x,h)=(8,5,20,0)$ was also a height-preserving integer-box false zero
  caused by an internal attainable-set hole. The declared stop forbids
  scaling this relaxation. Broader Farey seams remain blocked on augmented
  state typing. The factual return is
  [`XRS Attainable-Defect 01`](../cross-row-structure/compute-returns/2026-08-24-XRS-attdef-01.md).
  A later exact one-coset AP-hull extension repaired both original seams but
  failed at $(n,u,c,h)=(8,5,1,0)$ for $x=19,23$; it therefore closed that
  relaxation as an exact state. See
  [`XRS Arithmetic-Progression Hull 01`](../cross-row-structure/compute-returns/2026-08-24-XRS-aphull-01.md).
- Phase 04's signed calibration is complete on two certified legal wraps and
  $40$ same-evaluation controls at $(n,u,z)=(21,13,8)$. The exact signed row
  lattice is $X^3(X+1)\mathbb Z[X]_{\le16}$ inside
  $\mathbb Z[X]_{\le20}$; all $40$ controls failed a free functional despite
  preserving $F(2)=24D$. This did not enter the rooted-source branch, which
  remains blocked on its source theorem. Categorical comparison and the
  positive, $0/1$, filter, neutrality, containment, and decoding layers also
  remain blocked. The factual return is
  [`EIS Relative Polynomial 01`](../endpoint-image-tractability/compute-returns/2026-08-24-EIS-relpoly-01.md).
- Phase 05 is blocked on Phase 04 or an explicitly relaxed-control design.

The terminal `CDIR-02` status is therefore **complete and theory-gated**.
The currently typed Phase-03/04 finite controls have met their stops; further
entry requires a non-temporal sufficient state or a coordinate-correct rooted
source. The completed Phase-02 control is recorded in
[`EIS Valuation Topology 01`](../endpoint-image-tractability/compute-returns/2026-08-23-EIS-valtop-01.md);
its completed confounder audit is
[`EIS Dyadic–Arc 01`](../endpoint-image-tractability/compute-returns/2026-08-23-EIS-v2arc-01.md).
