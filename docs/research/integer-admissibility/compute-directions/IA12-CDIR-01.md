# IA12 Compute Direction 01 — Cyclic Multiscale Hard-Survivor Atlas

Date: 2026-08-21

Status: frozen completed compute-program epoch under IA Direction 12; Phases
01--04 completed, Phases 05--06 unrun; superseded by `IA12-CDIR-02`; no probe
or process authorized by this file

Governing strategy:
[`IA Direction 12`](../directions/ia-directions-12.md)

Current state boundary:
[`IA State Packet 13.3`](../state-packets/ia-state-packet-13.3.md)

Primary theorem sources:

- [`EIS results`](../endpoint-image-tractability/endpoint-image-results.md)
  for endpoint mass, affine return, critical decoding, cyclic replicas, and
  ambient rooted circuits;
- [`RWZ results`](../root-word-zero-exclusion/root-word-zero-exclusion-results.md)
  for the zero projector, canonical containment, wrap chains, mechanical
  rank amplification, and contact states; and
- [`IA canonical symbol glossary`](../ia-canonical-symbol-glossary.md) for
  persistent coordinate types.

## 1. Purpose And Rationale

The full-$D$ target is sparse, but every currently developed bounded, local,
low-rank, or fixed-modulus obstruction is compatible with some adversarial
model. Canonical containment further breaks the cyclic symmetry of the
original affine identity and now begins, on the displayed decoded row, only
at generator rank at least $23$.

The compute program therefore does not search primarily for zeros, average
mixing, or another low-rank contradiction. It seeks the exact objects that
survive the largest number of independent constraints and records where each
candidate first fails.

The governing inverse-Occam principle is

```math
\boxed{
\text{maximize exact structural survival first;}
\quad
\text{infer the missing abstraction from the surviving frontier}.}
\tag{IA12-CD01.1}
```

The primary output is a reproducible **Pareto hard-survivor atlas**, not a
single scalar statistic. A hard witness is valuable when it falsifies the
sufficiency of a proposed abstraction or identifies the first coupling that
removes an otherwise viable family.

## 2. Governing Structural Question

For a primitive legal necklace $\mathfrak N=[w]$ on a positive coprime row,
ask:

```math
\boxed{
\text{which combination of modulus scale, cyclic replication, decoder
genealogy, anchored data, and legal geometry first distinguishes the
full-}D\text{ zero target from its strongest exact adversaries?}}
\tag{IA12-CD01.2}
```

The program must discriminate among four theory-level possibilities:

1. the decisive collapse occurs as $M$ approaches $D$;
2. it occurs only after the complete cyclic orbit or critical genealogy is
   retained;
3. it occurs in an anchored polynomial, carry, jet, or moving-core
   projection; or
4. it occurs only when ambient signed data are realized in the canonical
   legal order geometry.

If no current layer causes a sharp collapse, that is a stop signal for the
existing low-dimensional abstractions and evidence for a higher-order cyclic
or replica object—not evidence for a cycle.

## 3. Exact Population And Controls

### 3.1 Row classes

Every preregistered panel must contain separately reported strata for:

- positive coprime near-critical rows;
- highly composite $D$, where the divisor filtration is informative;
- prime or nearly prime $D$, where proper-divisor shadows degenerate; and
- strict upper-record rows when state-window or RWZ coordinates are used.

The first phase should use an exhaustive domain small enough to retain every
primitive legal necklace and all of its roots. Larger-row optimization may
follow only as a witness search; it cannot support an absence or exhaustive
frequency claim.

### 3.2 Modulus strata

Keep these types distinct:

```math
M=D,
\qquad
M\mid D,
\qquad
M=p^e\Vert D,
\qquad
M\nmid D\text{ with matched bit length}.
\tag{IA12-CD01.3}
```

Only $M\mid D$ preserves the affine-identity interpretation. Matched
nondivisors are negative controls for generic modular behavior and must never
be described as approximate identity returns.

### 3.3 Target strata

Report independently:

- the distinguished zero target;
- maximum-multiplicity nonzero full-$D$ fibers;
- target fibers matched by multiplicity and critical type;
- proper-divisor identity shadows; and
- nearby-modulus zero targets used only as negative controls.

Generic nonzero triples already falsify target-blind list-two claims. They are
useful only when explicitly matched to a zero-specific hypothesis.

## 4. Symmetry-Preserving Hardness Coordinates

For a primitive legal necklace define

```math
\operatorname{Cof}_D(\mathfrak N)
:=\frac{D}{\gcd(D,\rho(w))}.
\tag{IA12-CD01.4}
```

This is root-independent because adjacent rotation changes $\rho(w)$ by a
unit modulo $D$, and

```math
\operatorname{Cof}_D(\mathfrak N)=1
\iff
\mathfrak N\text{ is a full-}D\text{ zero necklace}.
\tag{IA12-CD01.5}
```

For prime $D$, every nonzero necklace has
$\operatorname{Cof}_D(\mathfrak N)=D$, so cofactor alone is deliberately not
a universal hardness score.

Here $\operatorname{Cof}_D$ is a Direction-12-local target diagnostic, not
the canonical sheet cofactor $D/D_{\mathrm{red}}$ and not a new project-wide
symbol.

Do not collapse the atlas to a weighted sum. Preserve the Pareto coordinates:

1. uncovered cofactor and complete divisor-occupancy profile;
2. full-$D$ rooted-fiber multiplicity and distinct-replica order;
3. cyclic rotation-residue coherence;
4. critical-type reuse, prefix/suffix matching, and actual-state genealogy;
5. anchored polynomial, positive carry, reverse-run jet, and moving-core
   complexity;
6. exact alias versus non-alias signed mass type;
7. legal rectifiability, exchange-component structure, and containment; and
8. when containment exists, generator rank, contact-state carries, primitive
   blocks, and accumulated structural slack.

Every coordinate must retain its domain and rooting convention. Missing or
undefined coordinates remain null with a typed reason; they are not assigned
favorable default values.

## 5. Constraint Filtration

The initial atlas applies exact layers in this order while retaining every
candidate's first failure:

### Layer A — Legal and arithmetic

- primitive legal necklace and all rooted representatives;
- exact $\rho$, $D$, $\gcd(D,\rho)$, and divisor occupancy;
- full-$D$ fiber membership and multiplicity.

### Layer B — Cyclic affine identity

- adjacent-rotation zero-projector data;
- complete rotation-residue orbit;
- rooted cyclic collision and synchronization statistics;
- exact distinction between one necklace and unrelated replicas.

### Layer C — Critical decoder and state genealogy

- first-critical types;
- prefix and suffix residue images;
- deterministic cylinder completions;
- dyadic genealogy and, where its exact hypothesis holds, absolute state
  pinning.

### Layer D — Anchored projections

- target-anchored polynomial;
- positive carry polynomial and derivative signs;
- reverse-run jet;
- primitive or moving-core complexity;
- ambient rooted rectangle data, explicitly typed as ambient.

### Layer E — Legal rectification

- coordinate-correct signed Frobenius configurations, if constructed;
- positive mass and refinement relations;
- exchange Hasse components and one-sided subset-mass spectra;
- proof status of every ambient-to-legal map.

### Layer F — Terminal containment

- actual containment and canonical roots;
- wrap-quotient chain and strict-record order;
- `RWZ-R30` cap-run, contact-state, rank, and structural-slack data.

Layers E--F may be absent on most finite objects. Their absence is itself
typed: no pair supplied, incomparable pair, no neutral subfamily, no legal
map, or failed theorem hypothesis.

## 6. Program Phases

### Phase 01 — Exact baseline atlas

Exhaust a preregistered moderate-row panel through Layers A--C. Establish
canonical serialization, root invariance, divisor/fiber agreement, and
critical decoder cross-checks. Preserve all zero targets, maximum fibers,
minimal uncovered cofactors, and same-type replica extrema.

### Phase 02 — Hard-survivor frontier

Construct the nondominated frontier without arbitrary scalar weights.
Compare composite and prime-$D$ strata and matched nonzero/control targets.
The output is the smallest durable witness set that represents every distinct
survival mechanism observed in the exact panel.

### Phase 03 — Cyclic replica and synchronization lift

Apply Layer B and the pair/triple parts of Layer C to the Phase-02 frontier.
Measure which apparent multiplicities are genuinely fresh, which reuse the
same cyclic information, and which admit a smaller exact synchronization
description.

### Phase 04 — Anchored projection lift

Compute Layer D only on retained frontier witnesses and matched controls.
Search for a sharp invariant or complexity collapse, not a generic
correlation. Preserve exact counterexamples to every proposed sufficient
signature.

### Phase 05 — Legal and terminal lift

Run only after a coordinate-correct legal construction exists for the
relevant signed cyclic object. Apply Layers E--F and preserve the first legal
or contact-state incompatibility. Do not manufacture containment by choosing
a favorable root or reflected coordinate.

### Phase 06 — Larger-row adversarial search

Only abstractions surviving the exact phases may be optimized on larger rows.
This phase searches for harder witnesses by exact branch-and-bound, dynamic
programming with a proved sufficient state, or explicitly sampled methods.
It cannot promote an absence claim without exhaustion.

Each phase requires its own user authorization and preregistration. A later
phase is not automatically authorized by completion of an earlier one.

## 7. Falsifiers And Theory Routing

| Observed sharp boundary | Theory interpretation | Route |
|---|---|---|
| Fiber or survivor count collapses uniformly near $M=D$ | modulus-scale nonuniformity contains a usable pointwise mechanism | IA-12/D6 into D3 |
| Proper-divisor shadows persist, but complete cyclic orbits collapse | rotation coherence is the missing target anchor | IA-12/D1--D2 |
| Same-type replicas persist but reuse a small cyclic core | develop synchronization/degeneracy inverse theorem | IA-12/D2 |
| Fresh replicas persist with controlled degeneracy | pursue target-specific high-order/list entropy below $c_*$ | IA-12/D2--D3 |
| Anchored carry, jet, polynomial, or moving core sharply separates survivors | promote that projection into an inverse theorem | IA-12/D3 |
| Ambient structures survive but fail only at legal realization | legal cyclic rectification is the principal missing theorem | IA-12/D4 |
| Legal containment survives into a long contact system | terminal high-rank compatibility is genuinely active | IA-12/D5 |
| No current layer reduces the frontier materially | current abstractions are too low-dimensional | return to theory for a new cyclic object; stop scale extension |

The atlas falsifies sufficiency claims, not theorems outside their hypotheses.
A finite survivor is a diagnostic pseudocounterexample. A finite absence is
not an asymptotic result.

## 8. Required Witness Preservation

Every accepted run must preserve enough exact data to reconstruct each
frontier witness without rerunning the full census:

- row, determinant factorization, necklace and root encoding;
- exact numerator, endpoint residues, gcd and uncovered cofactor;
- target/fiber identifiers and multiplicities;
- critical types, prefix/suffix words and residue states;
- all computed anchored polynomials or jets in exact integer form;
- pair/triple root indices and cyclic separations;
- typed signed-cell, legal-ideal, exchange, and contact records where present;
- the first failed layer and exact failure predicate; and
- provenance linking the witness to raw streamed records and the operational
  manifest.

Aggregate summaries without reconstructible hard witnesses are insufficient.

## 9. Ownership And Artifact Routing

Phases 01--04 belong initially to Endpoint Image Tractability. Their concrete
preregistrations go under
`endpoint-image-tractability/preregistrations/`, raw outputs and manifests
under `working_data/endpoint-image-tractability/`, factual returns under
`endpoint-image-tractability/compute-returns/`, and the completed round gets
one EIS work-ledger entry.

Phase 05 transfers to Root-Word Zero Exclusion only when its preregistered
population satisfies the actual legal-containment hypotheses. Mixed phases
must name one primary owner and cross-link rather than duplicate raw outputs
or ledger entries.

Nothing belongs in a `prompts/` folder unless a separate external-agent
handoff is explicitly requested.

## 10. Current Gate

Phases 01--04 completed normally on the seven exact EIS rows through $n=23$.
The Phase-01 preregistration, factual return, and operational manifest are
respectively
[`EIS-atlas-01 preregistration`](../endpoint-image-tractability/preregistrations/2026-08-21-EIS-atlas-01.md),
[`EIS-atlas-01 return`](../endpoint-image-tractability/compute-returns/2026-08-21-EIS-atlas-01.md),
and `working_data/endpoint-image-tractability/EIS-atlas-01-summary.md`.

The Phase-02 artifacts are the
[`EIS-frontier-01 preregistration`](../endpoint-image-tractability/preregistrations/2026-08-22-EIS-frontier-01.md),
[`EIS-frontier-01 return`](../endpoint-image-tractability/compute-returns/2026-08-22-EIS-frontier-01.md),
and `working_data/endpoint-image-tractability/EIS-frontier-01-summary.md`.

The Phase-03 artifacts are the
[`EIS-replica-01 preregistration`](../endpoint-image-tractability/preregistrations/2026-08-22-EIS-replica-01.md),
[`EIS-replica-01 return`](../endpoint-image-tractability/compute-returns/2026-08-22-EIS-replica-01.md),
and `working_data/endpoint-image-tractability/EIS-replica-01-summary.md`.

The Phase-04 artifacts are the
[`EIS-anchor-01 preregistration`](../endpoint-image-tractability/preregistrations/2026-08-22-EIS-anchor-01.md),
[`EIS-anchor-01 return`](../endpoint-image-tractability/compute-returns/2026-08-22-EIS-anchor-01.md),
and `working_data/endpoint-image-tractability/EIS-anchor-01-summary.md`.
The nonzero control fibers admit exact determinant-anchored pair differences,
signed carries, reciprocal jets, and primitive rooted cores. They do not
instantiate the positive closure carry or legal ideal polynomial.

No later phase is authorized. Phase 05 remains gated on a coordinate-correct
legal construction for the relevant signed cyclic object. The Phase-04
rooted primitive core is not such a construction and must not be passed into
legal rectification or terminal containment by analogy.

The small $(13,8)$ refinement sink audit remains a separate optional
infrastructure check. More raw gap estimates, empty-zero panels, generic
critical triples, or unconditioned collision moments do not substitute for
the completed Phases 01--04 or the missing legal-construction interface.

This compute epoch is frozen at that gate. The successor
[`IA12-CDIR-02`](./IA12-CDIR-02.md) does not resume Phase 05 by assumption;
it separates the newly proposed information-spectrum, joint-valuation,
Farey-renormalization, and relative-rectification questions behind their own
typing and theory gates.
