# Integer Admissibility Directions 11 — Endpoint Coverage, Collision Circuits, And Full-Modulus Synchronization

Date: 2026-08-16

Administrative updates: through 2026-08-17; frozen 2026-08-18

Status: frozen 2026-08-18; superseded by
[`IA Direction 12`](./ia-directions-12.md); not a proof claim

Supersedes:
[`ia-directions-10.md`](./ia-directions-10.md)

Major-reset source:
[`IA endpoint-image reset snapshot`](../snapshots/ia-endpoint-image-reset-2026-08-16.md)

Active workspace:
[`Endpoint Coverage And Synchronization`](../endpoint-image-tractability/)

Current theorem layer:
[`Endpoint Coverage And Synchronization Results`](../endpoint-image-tractability/endpoint-image-results.md)

## 1. Epoch Change

Direction 10 asked for a new coercive source outside the completed
fixed-row compression stack. Its theory returns and the verified Groups A--D
instead sharpened a prior question: before building another geometric or
arithmetic bridge, determine what the legal row/bridge language is capable of
saying about its endpoint image.

The 2026-08-17 theory-return audit refines the organizing principle to

```math
\boxed{
\text{determine whether one row-scale legal object can synchronize all
prime-power obligations of }D
\text{ at the distinguished zero target}.}
```

This is a replacement epoch, not a fifth route appended to Direction 10.
The former global-identity, norm/product, and unrestricted cross-row routes
are dormant. The former legal-kernel and observable-noncompression questions
remain central, but collision moments are now supporting geometry rather
than the primary target.

## 2. Exact Organizing Objects

Assume the positive coprime row context

```math
n=u+z,qquad 0<z<u,qquad \gcd(u,z)=1,qquad
D=2^n-3^u>1.
```

Use the canonical legal language and its established cardinality

```math
\mathcal L_{u,z}:=\operatorname{Legal}(a),
\qquad
N_{u,z}:=|\mathcal L_{u,z}|=\frac1n\binom nu,
```

and fix one declared exact endpoint obstruction map, in the established
`SZA-R2` notation,

```math
\chi:\mathcal L_{u,z}\longrightarrow\mathbb Z/D\mathbb Z.
```

The bridge, flat-core, rooted-loss, and mask-chain presentations may be used
only through their proved equivalences and their explicit affine target
translation. Promoted endpoint notation is governed by the EIS result layer;
the remaining symbols below are Direction-11-local.

### 2.1 Endpoint fibers

```math
N_\chi(r)
:=\#\{L\in\mathcal L_{u,z}:\chi(L)=r\},
\qquad r\in\mathbb Z/D\mathbb Z.
\tag{IA-11.1}
```

The positive-cycle obstruction is the single distinguished value

```math
N_\chi(0)>0.
\tag{IA-11.2}
```

All distributional work must preserve the distinction between the full
multiplicity function and this target-specific question.

### 2.2 Collision moments

For integers $q\ge2$, define

```math
\operatorname{Col}_q(\chi):=\sum_{r\bmod D}N_\chi(r)^q.
\tag{IA-11.3}
```

In particular,

```math
\operatorname{Col}_2(\chi)
=\#\{(L,L')\in\mathcal L_{u,z}^2:
\chi(L)=\chi(L')\}.
\tag{IA-11.4}
```

This pair count is the first exact structural target because it can be
written both as a legal pair enumerator and, by Parseval, as the Fourier
energy of the endpoint pushforward. Either form remains an identity until it
yields a row-uniform estimate or a stratum-specific law.

### 2.3 Canonical necklace section

`EIS-R1` identifies $\mathcal L_{u,z}$ exactly with the complete set of
length-$n$, weight-$u$ binary necklaces. Every necklace is primitive and has
one maximum-walk legal root, while its $n$ rooted words form the rotation
cover. The endpoint label changes by the exact unit

```math
\rho(w^{(j)})
\equiv3^{k_j}2^{-j}\rho(w)\pmod D,
\tag{IA-11.5}
```

so $\gcd(D,\rho)$ and every prime-power coverage depth are necklace
invariants. Rooted and legal-root counts remain typed rather than conflated.

### 2.4 Divisor hits and joint coverage

For $p^e\parallel D$ and an integer lift $\widetilde\chi(L)$, retain

```math
d_{p^e}(L)
:=\min\{e,\nu_p(\widetilde\chi(L))\}.
\tag{IA-11.6}
```

Here $\nu_p(0):=+\infty$ for the capped-depth convention.

The depth is lift-independent. Retain also the coverage divisor

```math
\operatorname{cov}_D(L)
:=\gcd(D,\widetilde\chi(L)).
\tag{IA-11.7}
```

For the promoted flat-core endpoint $E_M$ define

```math
\operatorname{Hit}_{u,z}(M)
:=\#\{L\in\mathcal L_{u,z}:E_M(L)=0\},
\qquad M\mid D.
\tag{IA-11.8}
```

Writing $D=\prod_{i=1}^rq_i$ with $q_i=p_i^{e_i}$, define

```math
\operatorname{CovCx}_{u,z}
:=
\left\{
S\subseteq\{1,\ldots,r\}:
\operatorname{Hit}_{u,z}
\!\left(\prod_{i\in S}q_i\right)>0
\right\}.
\tag{IA-11.9}
```

`EIS-R4`--`EIS-R5` prove

```math
M\mid D,\quad1<M\le z
\Longrightarrow
\operatorname{Hit}_{u,z}(M)>0,
\tag{IA-11.10}
```

and every face of prime-power product at most $z$ lies in
$\operatorname{CovCx}_{u,z}$. Full endpoint closure is exactly membership of
the complete vertex set. The primary distinction is now between a missing
prime-power vertex and a joint correlation deficit among individually
covered factors.

### 2.5 Collision circuits

For $K\subseteq U$ in the rational-Catalan ideal lattice, `EIS-R2`
decomposes every ordered pair uniquely by its meet, join, and the connected
components of $U\setminus K$. Connected intervals give nested pairs.
Disconnected collisions are signed zero-sums of connected skew-component
weights. Minimal such relations are called collision circuits in this
direction; their classification remains open.

### 2.6 Symbol reconciliation

Direction 11 reuses canonical $\mathcal L_{u,z}$, $N_{u,z}$,
$\chi,N_\chi(r)$, and $\operatorname{Col}_q(\chi)$. The promoted descriptive
operators $\operatorname{Hit}_{u,z}$ and $\operatorname{CovCx}_{u,z}$ avoid
the established Fourier $Z_\chi$ and arithmetic/rung $\mathcal K$ families.
Flat-core cell weights remain theorem-local as $\omega_M(g)$, distinct from
canonical mechanical weights $\omega_t$.

## 3. Current Evidence Boundary

The current evidence is exact but deliberately nonconclusive:

- `SZA-R1` proves that the legal pushforward is exponentially sparse relative
  to $\mathbb Z/D\mathbb Z$ near the critical slope. Uniform or total-variation
  equidistribution is therefore impossible.
- `SZA-R2` and `SSR-R3` give exact target inversion and mask-chain
  representations. They supply no target-specific estimate.
- `EIS-R1` reconciles legal roots with all coprime fixed-weight necklaces and
  makes determinant coverage rotation-invariant.
- `EIS-R2` gives the exact nonredundant pair enumerator. `EIS-R3` proves that
  its unanchored collision data cannot label the distinguished zero fiber.
- `EIS-R4`--`EIS-R5` prove abundant zero hits for every determinant divisor
  $M\le z$ and the complete weighted linear skeleton of the joint CRT
  coverage complex. They do not supply a missing face above that scale.
- `SSR-E1` exhausts $5{,}840$ nonzero legal chains on the declared small-row
  panel: $5{,}789$ endpoint classes, $51$ collision pairs, maximum fiber size
  two, and no terminal hit. It gives neither asymptotic near-injectivity nor
  zero avoidance.
- Repository-wide `ER1` calibrates all fixed-weight words against a
  random-residue/Poisson model on its exact and sampled domains. It does not
  establish that the legal subset obeys the same law.
- `TB-R1`--`TB-R7` show that irreducibility, canonical norms, pairwise
  resultants, and local split-root tests do not currently provide a legal
  endpoint separator.
- `XRS-R1`--`XRS-R18` provide exact cross-row arithmetic, fixed-core
  transport, Farey-defect identities, fixed-ray exact coverage, and
  sublinear-degree core exclusion. They do not control row-scale moving cores
  or force cross-row target incompatibility.
- Groups A and D supply exact row and seam calibration, but no coercive map
  from geometric extremality to endpoint nonattainment.

The most important unknown is now whether the full vertex set of
$\operatorname{CovCx}_{u,z}$ can be attained by one row-scale legal object,
or whether an anchored legal theorem forces a nonface above the automatic
linear-modulus skeleton.

### 3.1 Mechanism-Class Boundary

The verified stack closes only the following typed mechanism classes:

| Mechanism | Exact boundary | Direction-11 disposition |
|---|---|---|
| Unanchored fiber sizes, collision moments, entropy, and Fourier magnitudes | `EIS-R3` proves translation-blindness at the distinguished target | Supporting geometry only; an anchored input is required. |
| Divisor tests with $M\mid D$ and $M\le z$ | `EIS-R4`--`EIS-R5` prove full endpoint saturation and joint coverage throughout this range | Any exclusion certificate must occur above the linear skeleton or use joint full-$D$ incompatibility. |
| Scalar word cocycles | `XRS-R3` reduces the developed scalar class to the existing determinant and endpoint data | Closed as an independent obstruction source. |
| Additive and homomorphic cross-row maps | `XRS-R1a` and `XRS-R4` give the proved bandwidth and semimodule rigidity boundaries | Retained as calibration, not a full-modulus separator. |
| Fixed and sublinear-degree cores on a fixed positive Bézout ray | `XRS-R18` gives exact coverage, a diverging uncovered cofactor, and eventual nonvanishing | Replaced by the degree-$\Omega(n)$ moving-core question. |
| Exposure or a small first-crossing defect | `GES-R6a` makes the defect a permuted residue coordinate | Archimedean smallness alone gives no preference for zero. |
| Farey-parent seam matching | `XRS-R13` and `XRS-R15`--`XRS-R17` give coprime parent torsion and one recombined child-$D$ obstruction | Re-enters only through an Archimedean mismatch theorem for legal seam images. |

This is not a universal row-nontraction theorem. It states what a successful
next mechanism must escape:

```math
\boxed{
\begin{gathered}
\text{an anchored full-modulus statement},\qquad
\text{joint prime-power synchronization or incompatibility},\\
\text{row-scale moving-core complexity},\qquad
\text{or a nonlinear, order-sensitive legal-containment theorem}.
\end{gathered}}
```

### 3.2 Adversarial Boundary Model

The sharpest unresolved model permitted by the theorem stack is a
near-critical or upper-record row for which all available determinant
divisors through product $z$ are covered, while the first missing coverage
condition occurs only at a larger prime power or a genuinely joint face.
Its legal core may have degree $\Omega(n)$, its full-$D$ image may remain
collision-poor without excluding zero, and its exposed first-crossing data
may remain nonzero without creating modular bias. Farey parents contribute
no shared torsion, so their seam equations still recombine into the same
single-$D$ matching problem.

This paragraph is a boundary model, not an existence claim. Its only
unresolved datum is whether all row-scale legal choices can be made
compatible with one exponentially large endpoint modulus. That datum is the
full-modulus synchronization problem governing this epoch.

## 4. Active Program

### A. Collision-Circuit Geometry

Classify minimal signed zero-sum circuits of connected skew components from
`EIS-R2`. Determine their support, exponent span, nesting type, and exact
legal strata. Collision data remain supporting structure unless an anchored
input connects them to the zero fiber.

### B. Stratified Endpoint Laws

Choose explicit legal strata before estimating fibers. Candidate coordinates
include collision-circuit type, height, area or normalized mass, seam/corner
type, support geometry, joint coverage face, and moving-core degree. A
stratum is retained only if it has an exact legal definition and changes an
anchored collision or coverage law in a row-comparable way.

### C. Conditional Noncompression

`EIS-R3` closes translation-invariant fiber data as a zero-specific source;
`XRS-R3`--`XRS-R4` close scalar cocycles and the stated additive/affine
transport classes; `XRS-R1a` bounds additive row-to-row bandwidth. Classify
only anchored, nonlinear, order-sensitive observables that escape these
typed boundaries.

### D. Adversarial Modular Near-Kernels

Determine the first nonfaces of $\operatorname{CovCx}_{u,z}$ above product
$z$, or construct legal families whose joint covered product grows toward
$D$. Coefficient bounds, normalization, and full semimodule legality must be
preserved. Marginal prime-depth histograms and centered smallness are
insufficient.

### E. Fresh-Cofactor Mechanisms

`XRS-R18` closes fixed-ray fixed cores and all sublinear-degree moving cores.
The remaining question is whether degree-$\Omega(n)$ legal cores can absorb
the growing uncovered cofactor and synchronize every prime-power obligation.

### F. Distinguished-Target Re-entry

Return to $N_\chi(0)$ only through one of:

- a target-sensitive conditional law;
- a proved nonface of $\operatorname{CovCx}_{u,z}$;
- an anchored large-span endpoint theorem; or
- a moving-core theorem incompatible with full coverage.

## 5. Active Debts

| ID | Status | Exact debt | Discharge condition |
|---|---|---|---|
| IA-11/D1 | Structural formalism discharged; P0 successor active | Collision-circuit spectrum | Classify or bound minimal signed connected-component circuits in exact row-comparable strata. |
| IA-11/D2 | Partially discharged; P0 | Anchored stratified endpoint law | Prove a zero-sensitive multiplicity, collision, coverage, or span law on exact legal strata. |
| IA-11/D3 | Several classes discharged; P0 metatheory | Anchored nonlinear observables | Exhibit and classify an order-sensitive observable outside the proved translation, scalar, additive, and affine boundaries. |
| IA-11/D4 | Discharged through $M\le z$; P0 above that scale | Joint modular near-kernels | Determine first nonfaces above the weighted linear skeleton or construct joint covered products growing toward $D$. |
| IA-11/D5 | Fixed-ray fixed/sublinear cores discharged; P0 moving-core branch | Row-scale fresh-cofactor absorption | Prove or exclude indefinite full coverage by degree-$\Omega(n)$ moving legal cores. |
| IA-11/D6 | P0 synthesis | Full-modulus synchronization | Prove absence of the complete coverage face or force one anchored full-$D$ incompatibility on a stated infinite row class. |
| IA-11/D7 | Separate | Signed and noncoprime branches | Preserve their exact theorem stacks without importing positive-coprime endpoint laws across sign or sheet boundaries. |

## 6. Current Theory Sequence

1. Use `EIS-R2` to define the collision-circuit spectrum without rerunning the
   endpoint census.
2. Use `EIS-R5` to state joint coverage and minimal-nonface targets; do not
   substitute marginal prime-depth statistics.
3. Retain the independent-map calibration

   ```math
   \operatorname{Col}_2^{\mathrm{null}}
   =N_{u,z}+\frac{N_{u,z}(N_{u,z}-1)}D
   \tag{IA-11.11}
   ```

   only as a null expectation, never as a theorem about legal images.
4. Develop anchored circuit, coverage-face, and moving-core strata that are
   invariant under the exact legal equivalences.
5. Seek a full-modulus synchronization or incompatibility theorem before
   broadening computation.

No new computation is authorized during these five steps.

## 7. Novelty Gate

A proposed endpoint-image mechanism enters active development only if it has:

1. an exact domain, map, statistic, and conditioning scheme;
2. a proof that it is not merely another coordinate description of
   $\chi$ or its canonical reconstruction;
3. a declared comparison law across rows or strata;
4. a possible zero-specific, prime-power, or fresh-cofactor consequence; and
5. a quick-fail symbolic lemma or finite falsification predicate.

New dictionaries, deeper local windows, raw correlations, or refined plots
without these items do not pass the gate.

## 8. Computation Gate And Decision Rules

No computation is active after the 2026-08-17 reconciliation. `EIS-R2` and
`EIS-R5` make two narrow audits eligible for later preregistration: classify
the existing 51 endpoint collisions by connected skew components, and compute
minimal nonfaces of the CRT coverage complexes on the existing thirteen-row
panel. Neither audit is authorized by this direction alone. Any probe must
still preregister:

- exact finite or sampled domain;
- legal-root and rotation conventions;
- null model and competing structural prediction;
- primary statistic and uncertainty rule;
- falsification and retention thresholds; and
- durable streaming outputs required by repository policy.

Interpretation is fixed in advance:

- agreement with the unstratified null demotes the tested stratum;
- row-unstable deviations remain calibration only;
- a stable conditional law promotes a theorem target, not a cycle claim;
- strong prime-power coverage promotes the adversarial near-kernel program;
- a stable coverage deficit promotes a target-sensitive arithmetic route;
- no zero observed, by itself, promotes nothing.

## 9. Direction 10 Disposition

| Direction 10 route | Direction 11 disposition |
|---|---|
| A. Global legal-language identity | Dormant; re-enters only if an endpoint stratum supplies an exact cancellation or sign law. |
| B. Norm/product separator | Dormant boundary after `TB-R3`--`TB-R7`; re-enters only with a legal conditional size or split-cover theorem. |
| C. Actual-orbit or cross-row invariant | Broad route dormant; fixed-core/fresh-cofactor content retained in IA-11/D5. |
| D. Adversarial legal-kernel construction | Promoted and refined as prime-power-aware IA-11/D4. |
| D5. Observable noncompression | Promoted and narrowed as typed conditional IA-11/D3. |

`AOP Direction 05` remains frozen local provenance for the completed
Direction-10 cross-row push. It is not an active parallel IA strategy.

## 10. Groups A--D Disposition

- **Group A:** retained as exact fixed-row calibration and constraints on any
  proposed stratum; not a coercive route.
- **Group B:** retained as arithmetic support for conditional noncompression
  and row comparison.
- **Group C:** central input to legal near-kernels, fixed-core transport, and
  fresh-cofactor failure.
- **Group D:** retained as Farey and seam calibration; reactivated only if a
  conditional endpoint law identifies a parent-matching quantity.

## 11. Explicit Nonclaims

Direction 11 does not prove:

- positive-cycle exclusion or existence;
- asymptotic injectivity, Poisson behavior, or random hashing for legal roots;
- that zero behaves like a generic residue;
- that every row has a determinant divisor in any prescribed small range;
- a marginal or joint coverage deficit above modulus $z$;
- exclusion of degree-$\Theta(n)$ moving cores;
- universal impossibility of row, bridge, Fourier, geometric, or cross-row
  arguments;
- a primitive-divisor theorem for transported cores;
- transfer of positive-coprime conclusions to signed or noncoprime domains.

It adopts a research-order claim only: full-modulus synchronization at the
distinguished endpoint, together with its collision-circuit, coverage-face,
and row-scale moving-core failure modes, is now the most informative
unresolved interface.

## 12. State And Governance

Direction 10 is frozen provenance. Direction 11 is the sole active IA epoch.
Its chronological record is the
[`Endpoint Coverage and Synchronization work ledger`](../endpoint-image-tractability/endpoint-image-work.md).

[`State Packet 12.3`](../state-packets/ia-state-packet-12.3.md) remains the
frozen pre-Direction-11 handoff used for the Direction-10 theory return. It is
not a current strategy authority and is not edited by this reset. A future
theory handoff requires a successor packet or a self-contained Direction-11
prompt with the accepted reset and exact source boundary.

No result, proof, empirical result, or index entry is created by this
direction document. Promotions remain governed by the canonical result files,
workspace result files, proof audits, and repository result indexes.
