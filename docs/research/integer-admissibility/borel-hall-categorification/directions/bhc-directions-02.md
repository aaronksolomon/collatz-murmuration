# BHC Direction 02 — Filtered Cyclic Boundary Lift

Date: 2026-08-24

Status: active theory-only BHC epoch under IA Direction 13; compute idle

Governing IA epoch:
[`IA Direction 13`](../../directions/ia-directions-13.md)

Predecessor:
[`BHC Direction 01`](./bhc-directions-01.md)

Verified theorem layer:
[`BHC-R1`--`BHC-R10`](../borel-hall-results.md)

Work ledger:
[`borel-hall-work.md`](../borel-hall-work.md)

Intake and reconciliation:
[`post-returns theory audit`](../../IA-post-returns-theory-audit.md) and
[`IA boundary-transport snapshot`](../../snapshots/ia-boundary-transport-2026-08-24.md)

Compute status: no active BHC companion; frozen predecessor
[`BHC01-CDIR-01`](../compute-directions/BHC01-CDIR-01.md)

## 1. Exact Starting Point

Fix a positive coprime row
$n=u+z$, $D=2^n-3^u>1$, with $z>1$, and put

```math
k_{\mathrm{leg}}:=2+\left\lfloor\frac uz\right\rfloor.
```

The ambient affine-Borel/Pascal category, legal additive and Serre closures,
legal Hall wedge, and ordinary thick closure are now exact. In particular,

```math
\operatorname{ExtKar}^{\mathrm{leg}}_{u,z}
=\operatorname{add}
\left\{
\operatorname{Int}[\ell_-,\ell_+]:
\begin{array}{c}
k_{\mathrm{leg}}\le\ell_-\le\ell_+\le n-1,\\
\ell_-+\ell_+\ge u+k_{\mathrm{leg}}+1,\\
(\ell_-,\ell_+)\ne(n-1,n-1)
\end{array}
\right\},
\tag{BHC-D02.1}
```

and, off $(u,z)=(3,2)$,

```math
D^b(\operatorname{Rep}_{[0,n-1]}(B^{\mathrm{aff}}))
\big/
\operatorname{thick}(\operatorname{Gen}^{\mathrm{leg}}_{u,z})
\simeq
D^b(\operatorname{Rep}_{[0,k_{\mathrm{leg}}-1]}(B^{\mathrm{aff}})).
\tag{BHC-D02.2}
```

The raw carry object is outside the legal support band, while its blocks from
$k_{\mathrm{leg}}+2$ through $n-2$ lie in the Hall wedge. Thus neither raw
membership nor ordinary quotient data supplies the desired obstruction.

## 2. Epoch Question

Can one define a filtered cyclic boundary structure that retains exactly the
data erased by interval splitting and ordinary derived closure?

An eligible object must distinguish at least:

```math
\boxed{
\text{underlying affine-quiver representation},
\quad
\text{distinguished legal-Pascal filtration},
\quad
\text{cyclic boundary and rerooting data}.}
\tag{BHC-D02.3}
```

No notation for a new category is adopted until its objects, morphisms, exact
sequences, and forgetful functors are defined.

## 3. Theory Gates

### Gate A — Filtered exact structure

Define the filtered objects and filtration-preserving morphisms. Prove that
the proposed admissible short exact sequences form an exact category and
that forgetting the filtration recovers a precisely stated subcategory of
$\operatorname{Rep}_{\ge0}(B^{\mathrm{aff}})$.

**Stop:** if every natural exact structure is equivalent to the unfiltered
Hall wedge or its character, the filtered categorical route closes.

### Gate B — Boundary source

The raw $\operatorname{CarObj}_w$ is ineligible by `BHC-R7`. Construct a
separately proved relative or boundary source whose forgotten interior agrees
with `BHC-R10` and whose boundary retains the omitted initial/terminal data.
State integrality and positivity independently.

**Stop:** a source defined only by subtracting its unwanted character, without
an object-level filtration or legal meaning, is not admissible.

### Gate C — Functorial rerooting

Lift `EIS-R28` rerooting and arc concatenation to filtration-preserving maps,
extensions, or triangles. The full cyclic composite must retain the exact
boundary return rather than only equality in $K_0$.

**Stop:** incoherent root dependence or factorization through character
closes the proposed lift.

### Gate D — Relative obstruction

Only after Gates A--C, define a relative class. Prove the sound implication

```math
\text{nonzero filtered relative class}
\Longrightarrow
\text{no positive legal filtered boundary lift}.
\tag{BHC-D02.4}
```

Compare it explicitly with `EIS-R33` and (BHC-D02.2). Equality with either
closed invariant is a negative result, not new categorical information.

### Gate E — Geometry And Hall Amplification

Only after Gates A--D may Piontkowski incidence, Hall products, or Hecke
correspondences enter. Shared semimodule labels do not supply morphisms,
closure order, endpoint classes, or split-point propagation.

## 4. Debts

| ID | Exact debt | Discharge condition |
|---|---|---|
| BHC-02/D1 | Filtered category | Complete definition and exact-category proof with forgetful interfaces. |
| BHC-02/D2 | Boundary source | Object-level construction replacing the raw carry and recovering the `BHC-R10` interior/boundary split. |
| BHC-02/D3 | Rerooting | Functorial full-cycle transport recovering `EIS-R28` under character. |
| BHC-02/D4 | Relative class | Sound beyond-character obstruction compared with `EIS-R33` and `BHC-R9a`. |
| BHC-02/D5 | Positive/legal layer | Proof that the filtered object retains or controls positivity and legal incidence. |
| BHC-02/D6 | Geometry/Hall | Sourced correspondence preserving every prior type; inactive until D1--D5. |

## 5. Computation Boundary

There is no active BHC compute direction. `BHC01-CDIR-01` is frozen because
its Phase 01 and ordinary relative-closure gates are analytically superseded,
while its later phases lack the filtered objects required by this epoch.

A BHC compute successor may be created only after D1 and D2 provide a finite,
exact, witness-preserving presentation and a concrete falsification predicate.

## 6. Scope Boundary

This direction proposes no Langlands correspondence, Selmer interpretation,
geometric endpoint map, Hall/Hecke action, or cycle exclusion. “Filtered
Hall” names a proof obligation, not an established object.
