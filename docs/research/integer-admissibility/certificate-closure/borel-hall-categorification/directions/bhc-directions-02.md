# BHC Direction 02 — Filtered Cyclic Boundary Lift

Date: 2026-08-24

Status: frozen standard phasewise BHC epoch; workspace on hold; compute idle

Governing IA epoch:
[`IA Direction 13`](../../directions/ia-directions-13.md)

Predecessor:
[`BHC Direction 01`](./bhc-directions-01.md)

Verified theorem layer:
[`BHC-R1`--`BHC-R13`](../borel-hall-results.md)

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

## 2. Epoch Outcome And Hold Boundary

`BHC-R11` constructs the canonical denominator-cleared phase presentation for
every word and lifts rerooting to a split labeled stable isomorphism. Its full
cyclic return is the identity. `BHC-R12` then proves that the simultaneous
weight-zero channel ranks reconstruct the word, cofactor, rational orbit, and
root displacements. `BHC-R13` proves that these ranks do not canonically
supply adjacent-channel maps under the independent multiplicity symmetries.

Thus the standard phasewise layer has the exact dichotomy

```math
\boxed{
\begin{array}{l}
\text{forget phase channels}\Longrightarrow
\text{underlying Pascal/interval data},\\
\text{retain cyclic ranks}\Longrightarrow
\text{the complete original word and orbit},\\
\text{standard multiplicity symmetry}\Longrightarrow
\text{no canonical second-quiver incidence map}.
\end{array}}
\tag{BHC-D02.3}
```

This closes the epoch's standard phasewise construction without proving a
general categorical no-go theorem. The workspace is on hold. Re-entry
requires independently defined integral legal incidence or geometric
correspondence data; it cannot be triggered by ranks, chosen multiplicity
bases, or another character-level reformulation.

## 3. Frozen Gate Disposition

### Gate A — Standard filtered phase object: discharged and nonselective

`BHC-R11` gives the tensor-multifiltered phase object and its blockwise Rees
lift for every word after denominator clearing. The unshifted root-relative
phase flag is not literally preserved; absolute cyclic labels, or the
transported relative flag, are required. Existence is not zero-specific.

### Gate B — Legal boundary source: open and required for re-entry

The raw $\operatorname{CarObj}_w$ remains ineligible by `BHC-R7`. No
separately proved integral legal incidence source has been constructed. A
source defined only by subtracting an unwanted character, or by choosing
bases in multiplicity spaces, is not admissible.

### Gate C — Standard rerooting: discharged and split

`BHC-R11a` lifts one-step rerooting by exact block matching, and `BHC-R11b`
proves identity full return under the canonical labels. This transport does
not produce a non-split boundary class.

### Gate D — Relative obstruction: not reached

Only an independently defined source escaping `BHC-R13` could support a
relative class with the sound implication

```math
\text{nonzero filtered relative class}
\Longrightarrow
\text{no positive legal filtered boundary lift}.
\tag{BHC-D02.4}
```

No such class is defined. Equality with `EIS-R33`, (BHC-D02.2), the cofactor,
or the cyclic rank recurrence is not new categorical information.

### Gate E — Geometry And Hall Amplification: inactive

Shared semimodule labels still do not supply morphisms, closure order,
endpoint classes, or split-point propagation. A sourced primitive incidence
correspondence would be new input and would trigger a new direction epoch,
not a continuation of this frozen one.

## 4. Debts

| ID | Frozen disposition | Re-entry condition |
|---|---|---|
| BHC-02/D1 | Standard tensor-multifiltered phase object constructed by `BHC-R11`; no general filtered exact-category classification claimed. | A non-split or incidence-enriched object not determined by the standard blocks. |
| BHC-02/D2 | No legal boundary source. | Integral object-level source replacing the raw carry and retaining canonical legal incidence. |
| BHC-02/D3 | Standard full-cycle transport discharged as split by `BHC-R11`. | Rerooting for the new D2 source. |
| BHC-02/D4 | No relative class. | Sound beyond-character and beyond-rank obstruction compared with `EIS-R33` and `BHC-R9a`. |
| BHC-02/D5 | Positivity of the cleared object holds; legal incidence remains absent. | Canonical positive/legal incidence layer escaping `BHC-R13`. |
| BHC-02/D6 | Geometry/Hall inactive. | Sourced correspondence preserving every prior type. |

## 5. Computation Boundary

There is no active BHC compute direction. `BHC01-CDIR-01` is frozen, and
`BHC-R11`--`BHC-R13` give no new finite zero-selective predicate. A successor
may be created only after D2 or D6 supplies a finite exact witness-preserving
presentation and a concrete falsification predicate.

## 6. Scope Boundary

This frozen direction proves no Langlands correspondence, Selmer
interpretation, geometric endpoint map, Hall/Hecke action, or cycle
exclusion. It also proves no universal impossibility theorem for enriched
categorical methods. The exact closure applies only to the standard
phasewise construction and its multiplicity-symmetry class.
