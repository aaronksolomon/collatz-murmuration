# EIS Directions 01 — Modulus-Scale Target Fibers

Date: 2026-08-19

Status: active local direction under IA Direction 12; verified strategy
reconciliation; not a proof claim

Governing IA epoch:
[`IA Direction 12`](../../directions/ia-directions-12.md)

Verified theorem layer:
[`EIS-R1`--`EIS-R15`](../endpoint-image-results.md)

Intake audit:
[`EIS-D12-return-audit.md`](../EIS-D12-return-audit.md)

## 1. Reset Within Direction 12

The local fixed-modulus geometry is now theorem-level tractable and
nonexclusive. For each fixed $M>1$ dividing the row determinant along a
positive coprime family:

```math
\operatorname{Hit}_{u,z}(M)
=
\frac{N_{u,z}}{M}
+O_M\!\left(N_{u,z}e^{-c_Mn}\right),
```

while canonical cubes force target Boolean sublattices, convexity failures,
and both meet/join-pass and meet/join-fail pairs once $z/M$ is large enough.
Translated residue signatures are determined by shape, and any non-alias
neutral signed configuration must possess enough dyadic--ternary shape
capacity to reach its modulus.

The hard edge is therefore modulus scale, not the qualitative topology of a
small-modulus target fiber:

```math
\boxed{
M=O(1)\ \text{mixes and percolates};\qquad
M=M(n)\ \text{is the transition};\qquad
M=D\ \text{is the sparse distinguished target}.}
\tag{EIS-D01.1}
```

Near the critical slope,

```math
\frac{N_{u,z}}{D}=2^{-c_*n+o(n)},
\qquad
c_*=0.0500444728116696\ldots.
\tag{EIS-D01.2}
```

The program must bridge the loss of fixed-$M$ mixing as $M$ grows, or obtain
a different target-anchored exclusion before the full determinant scale.

## 2. Exact Organizing Objects

### 2.1 Rooted affine return

For $M\mid D$, `EIS-R14` counts rooted weight-$u$ returns to a residue by
coefficients of the $M$-state affine transfer matrix. At zero,

```math
N_{\rho,M}^{\mathrm{root}}(0)
=n\operatorname{Hit}_{u,z}(M).
\tag{EIS-D01.3}
```

The fixed-$M$ spectral gap is proved. Its dependence on $M$ is now the main
analytic object.

### 2.2 Primitive shape capacity

For a finite signed Frobenius-cell configuration $\xi$, `EIS-R12` gives

```math
M\mid S_+(\xi),\quad W_{+,\mathrm{prim}}(\xi)\ne0
\Longrightarrow
\log_2M
\le
\log_2\|\xi\|_1
+\operatorname{span}_{a-b}(\xi)
+(\log_2 3)\operatorname{span}_b(\xi).
\tag{EIS-D01.4}
```

Thus bounded and sublogarithmic non-alias full-$D$ motifs are closed. Exact
integer aliases remain the separate $W_{+,\mathrm{prim}}(\xi)=0$ branch.

### 2.3 Neutral-move graph

For $M\mid D$, let $Z_M:=\{I:E_M(I)=0\}$ and define $\mathscr N_M$ on
vertices $Z_M$, with an edge $I\to J$ when
$J\subsetneq I$ and $M\mid S_+(I\setminus J)$. `EIS-R13` gives large Boolean
subgraphs for fixed $M$ and large $z$; `EIS-R12` forces every connected
full-$D$ move to have logarithmic-in-$D$ support. The open issue is whether a
full-$D$ target, if present, must possess a legal neutral move or can remain
an isolated order-Apéry atom.

### 2.4 Divisor occupancy

For divisors $M\mid D$, compare the exact hit function
$\operatorname{Hit}_{u,z}(M)$ with the generic occupancy scale $N_{u,z}/M$.
The CRT complex is exactly the restriction of this hit function to products
of full prime-power factors. Minimal nonfaces remain useful records of the
transition, but their cardinality is not the primary complexity parameter.

## 3. Active Program

### A. Growing-Modulus Affine Gap — P0

Quantify the spectral gap in `EIS-R14` as a function of $M$. Determine the
largest regime $M=M(n)$ for which a pointwise estimate at density $1/M$
survives with controlled error. Identify the exact mechanism by which the
bound becomes ineffective before $M=D$.

### B. Rooted Maximum Multiplicity — P0

Seek a row-uniform pointwise coefficient bound

```math
\max_{r\bmod D}N_{\rho,D}^{\mathrm{root}}(r)<n.
\tag{EIS-D01.5}
```

By `EIS-R14`, this forces the rooted zero count to vanish. Global second
moments are insufficient unless upgraded to a maximum-fiber or inverse
theorem.

### C. Macroscopic Neutrality And Containment — P0

Strengthen shape capacity from a necessary span/support bound to a legal
containment or exclusion theorem for row-scale full-$D$ neutral
configurations. The target is either a neutral move from every hypothetical
full-$D$ hit or proof that every candidate move is incompatible with the
legal ideal and OAC skip constraints.

### D. Anchored Polynomial Compression — P0

Retain the one-sign-change target polynomial and the $c_*$ loss budget. Seek
a norm, recurrence, or selected resolution whose globalization cost is below
$c_*n+o(n)$. The affine and shape-capacity theorems are inputs, not substitutes
for the anchored estimate.

### E. Principal Ambient Rectangles — P1

Use `EIS-R15` to classify contained ambient principal rectangles satisfying

```math
2^{u-b-2}(2^a-1)(3^b-2^b)=mD
```

together with the decoded-rung, higher-skip, and common-prefix restrictions.
This route does not cover principal filters truncated by an arbitrary legal
ideal or multi-generator filters.

### F. Refinement Confluence Gate — P1

On the already enumerated $(u,z)=(13,8)$ component ledger, test whether the
oriented `EIS-R7.1` rewrite graph connects every equal-mass class and gives a
unique sink. The outcomes are: unique normal form; generated but
nonconfluent equivalence; or incomplete generation. No broader refinement
program proceeds without this gate.

### G. Divisor Occupancy Profile — P1

Study $\operatorname{Hit}_{u,z}(M)$ against $N_{u,z}/M$ across divisors,
especially the transition $M\asymp N_{u,z}$. This replaces CRT minimal-face
cardinality as the descriptive modulus-scale statistic and does not by itself
choose a proof route.

## 4. Stopped Or Demoted Work

| Object | Disposition |
|---|---|
| Separate meet and join sampling | Stop: `EIS-R11` forces simultaneous pass/fail for target pairs. |
| Combined translated-shape/residue signatures | Stop: `EIS-R12` makes normalized residues a deterministic function of shape and $M$. |
| Broad bounded-support non-alias circuit search | Stop: `EIS-R12` excludes sublogarithmic full-$D$ shape capacity. |
| Lattice convexity as a small-modulus classifier | Stop: `EIS-R13` forces failure and target Boolean sublattices. |
| CRT-Helly cardinality as IA P0 | Demote: it cannot address prime-$D$ rows and is encoded by the divisor-hit function. |
| Raw collision moments | Demote: only a pointwise maximum-fiber or inverse theorem re-enters. |

## 5. Computation Gate

No computation is active. The only presently eligible local computation is
the existing-data `EIS-R7.1` rewrite-graph sink audit. It requires a separate
preregistration, streaming output, an operational manifest, and explicit
classification of disconnected rewrite components versus multiple sinks.

Any divisor-occupancy probe must preregister the exact divisor regime,
rooting convention, arithmetic model, comparison to $N_{u,z}/M$, and a
non-extrapolation boundary. Further meet/join, chain-convexity, or combined
signature sampling is not eligible.

## 6. Scope Boundary

`EIS-R14` is a fixed-modulus theorem. It supplies no full-$D$ mixing estimate.
`EIS-R12` gives necessary capacity, not legal containment. `EIS-R13` concerns
small-modulus target geometry and does not imply a full-$D$ target exists.
`EIS-R15` requires an ambient rectangle contained in the legal ideal and does
not classify arbitrary principal relative filters. No theorem here excludes
the distinguished full-$D$ target or a positive cycle.

