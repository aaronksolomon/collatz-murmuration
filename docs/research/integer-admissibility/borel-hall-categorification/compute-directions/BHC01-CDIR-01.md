# BHC01 Compute Direction 01 — Categorical Interface Falsifiers

Date: 2026-08-23

Status: frozen theory-gated compute epoch; its ordinary closure questions are
analytically superseded by `BHC-R8`--`BHC-R10`, and no filtered successor is
typed; no probe, preregistration, or process authorized

Governing strategy:
[`BHC Direction 01`](../directions/bhc-directions-01.md)

Governing IA compute phase:
[`IA12-CDIR-02`](../../compute-directions/IA12-CDIR-02.md), Phase 04

Results:
[`BHC-R1`--`BHC-R4`](../borel-hall-results.md)

Return audit:
[`BHC theory-return audit`](../BHC-return-audit.md)

## 1. Structural Question

The ambient Pascal character forgets legal support and extension data:

```math
\operatorname{CarObj}_w
\longmapsto
[\operatorname{CarObj}_w]
\longmapsto
\operatorname{Car}_{w,\rho(w)/D}(X).
\tag{BHC01-CD01.1}
```

The compute program asks which first finite interface distinguishes the
left-hand categorical object from its right-hand polynomial shadow:

```math
\boxed{
\text{legal closure leakage}
\to\text{ geometric incidence}
\to\text{ rerooting obstruction}
\to\text{ relative class}
\to\text{ split-point propagation}.}
\tag{BHC01-CD01.2}
```

Failure to define an exact object at any arrow is a theory stop. It does not
authorize a combinatorial surrogate with the same name.

## 2. Exact Coordinate Types

### 2.1 Legal generator and closure data

After a theorem fixes the canonical map from a legal Frobenius cell to an
ambient Pascal index, let

```math
\operatorname{Gen}^{\mathrm{leg}}_{u,z}
:=\{\operatorname{PasRep}_{a,b}:(a,b)\text{ is a canonical legal index}\}.
\tag{BHC01-CD01.3}
```

For each declared closure type
$\kappa\in\{\mathrm{add},\mathrm{ext},\mathrm{Serre},\mathrm{thick}\}$,
record the finite truncated closure
$\operatorname{Cl}_{\kappa}^{\le N}(\operatorname{Gen}^{\mathrm{leg}}_{u,z})$
and the leakage set

```math
\operatorname{Leak}_{\kappa}^{\le N}
:=
\operatorname{Cl}_{\kappa}^{\le N}(\operatorname{Gen}^{\mathrm{leg}}_{u,z})
\setminus\operatorname{Gen}^{\mathrm{leg}}_{u,z}.
\tag{BHC01-CD01.4}
```

The truncation parameter, isomorphism invariant, generating morphisms, and
closure rule must be exact. Pascal three-term relations alone define only a
combinatorial shadow unless proved to generate the chosen categorical
closure.

### 2.2 Geometric incidence data

On the common normalized-semimodule index set of `BHC-R3`, distinguish:

```math
G_{\mathrm{leg}}=(V,E_{\mathrm{Hasse}}),\qquad
G_{\mathrm{geom}}=(V,E_{\mathrm{adj}})
\quad\text{or}\quad
(V,\preceq_{\mathrm{cl}}).
\tag{BHC01-CD01.5}
```

The geometric edge or closure relation must come from a cited theorem or a
certified local calculation. The exact falsifiers are the first witnesses in
$E_{\mathrm{Hasse}}\triangle E_{\mathrm{adj}}$, or the first order reversal
between legal inclusion and geometric closure.

### 2.3 Rerooting data beyond $K_0$

A candidate categorical rerooting lift must specify objects, morphisms or
extensions, and an invariant $\mathcal I$ such that

```math
\mathcal I(\operatorname{CarObj}_{w^{(t)}})
\quad\text{is not determined solely by}\quad
\operatorname{ch}[\operatorname{CarObj}_{w^{(t)}}].
\tag{BHC01-CD01.6}
```

Eligible finite coordinates include a proved extension matrix, filtration
profile, or derived morphism space. An invariant factoring through
$K_0\cong\mathbb Z[X]$ is a registered nonselectivity witness, not a
categorical success.

### 2.4 Relative obstruction

Only after the legal layer satisfies the required exact/Serre/thick closure
hypothesis may a finite presentation of the corresponding relative category
or quotient be computed. Every source object must retain both

```math
\operatorname{CatObs}_{u,z}(w)
\quad\text{and}\quad
\operatorname{RelPoly}_{u,z}
\bigl(\operatorname{ch}[\operatorname{CarObj}_w]\bigr),
\tag{BHC01-CD01.7}
```

so that categorical information beyond the signed polynomial obstruction can
be measured without conflation.

### 2.5 Hall/Hecke propagation

Only a proved correspondence supplies an eligible transition graph. Its
state must include the legal cell, extension/carry object, split status,
rerooting data, and every boundary object introduced by convolution. The
target statistic is the exact reachable split locus, not orbit size alone.

## 3. Program Phases And Gates

### Phase 01 — Legal closure-leakage audit

Compute the smallest exact truncated closures in (BHC01-CD01.4), beginning
with the smallest coprime rows on which the legal generator map is
nontrivial.

**Entry gate:** a proved legal-index-to-`PasRep` map, a declared categorical
closure, finite presentation, and equality/isomorphism test.

**Stop:** if the first closure imports every ambient generator in the
truncation, preserve the minimal leakage witness and do not scale. If only
the Pascal relation is available, label the run a combinatorial negative
control rather than a categorical computation.

### Phase 02 — Cell-incidence compatibility

Compare (BHC01-CD01.5) on the smallest rows with independently certified
geometric incidence.

**Entry gate:** a sourced or proved closure/adjacency rule for the relevant
Piontkowski cells. The common semimodule labels of `BHC-R3` are insufficient.

**Stop:** preserve the first missing edge, extra edge, or order reversal. One
incompatibility falsifies direct identification of the two incidence systems
on that domain.

### Phase 03 — Functorial rerooting audit

Compute a declared beyond-$K_0$ invariant around complete rerooting orbits and
test the proposed transport law.

**Entry gate:** explicit categorical objects and maps recovering
`EIS-R28b`--`EIS-R28c` under character.

**Stop:** if the invariant factors through character, is rooting-dependent
without a coherent transport, or loses integrality on the zero fiber, record
the first witness and do not expand the panel.

### Phase 04 — Relative categorical obstruction

Compare the valid relative categorical class with the signed polynomial
class (BHC01-CD01.7).

**Entry gate:** Phase 01 supplies the required closed legal subcategory and a
finite witness-preserving presentation of the quotient.

**Stop:** if the relative invariant is identical to the $K_0$/HNF-SNF class
on every object by construction, record factorization and terminate this
layer. Vanishing opens a lift problem; it does not prove legal realization.

### Phase 05 — Hall/Hecke split propagation

From each certified split legal point in a bounded exact domain, compute the
reachable legal and boundary objects under the proved correspondence.

**Entry gate:** Phases 02--04 and a proved Hall product or Hecke
correspondence preserving the typed extension and split loci.

**Stop:** any loss of legal support, split status, or rerooting data is a
first-class counterexample. No propagation claim may be inferred from an
untyped cell graph.

## 4. Controls

Every eligible phase must distinguish:

- actual categorical objects from their $K_0$ characters;
- canonical legal cells from ambient and reflected cells;
- proved geometric closure from shared cell labels;
- exact/Serre/thick closure from Pascal-graph reachability;
- zero-fiber carry objects from nonzero affine controls;
- natural correspondences from post-selected graph edges; and
- split-locus reachability from generic orbit growth.

The smallest exact row is primary. Scaling is allowed only after the smaller
domain preserves a nontrivial invariant and survives its declared
falsification.

## 5. Witness Preservation

Preserve:

- the row, normalized semimodule, legal and ambient indices, and exact object;
- every generating morphism or short exact sequence used by a closure;
- the first imported boundary object and its minimal derivation;
- both legal and geometric incident-cell certificates;
- the complete rerooting orbit and beyond-$K_0$ invariant;
- the quotient presentation and reconstructible nonzero relative class; and
- every Hall/Hecke edge with source, target, split status, and leakage.

Aggregate dimensions, ranks, or orbit sizes without reconstructible witnesses
are insufficient.

## 6. Ownership And Current Gate

| Phase | Primary owner | IA route |
|---|---|---|
| 01 legal closure | BHC | `IA-12/D11` |
| 02 incidence | BHC | `IA-12/D11` |
| 03 rerooting | BHC with EIS interface | `IA-12/D4`, `D11` |
| 04 relative obstruction | BHC; EIS owns polynomial control | `IA-12/D4`, `D11` |
| 05 Hall/Hecke propagation | BHC | `IA-12/D11` |

No phase is authorized, preregistered, or active. Phases 01--02 are blocked
on exact legal-generator and geometric-incidence definitions. Phases 03--05
have stronger upstream theory dependencies. The current operational state is
therefore **compute idle, theory-gated**.
