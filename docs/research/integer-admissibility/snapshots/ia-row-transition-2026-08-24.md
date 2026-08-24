# IA Row-Scale Transition Synthesis — 2026-08-24

Status: user-requested strategy snapshot; diagnostic synthesis and proposed
compute ordering, not a theorem, direction epoch, compute authorization, or
state-packet update

Governing strategy:
[`IA Direction 12`](../directions/ia-directions-12.md)

Current compute companion:
[`IA12-CDIR-02`](../compute-directions/IA12-CDIR-02.md)

Historical heuristic:
[`Pre-operator wall`](./ia-post-packet-06-strategy-reconciliation-2026-07-27.md#pre-operator-wall-heuristic)

## 1. Research Hypothesis

For a positive coprime row, put

```math
n=u+z,
\qquad
D=2^n-3^u>1,
\qquad
N_{u,z}=|\mathcal L_{u,z}|=\frac1n\binom nu,
```

where $\mathcal L_{u,z}$ is the normalized legal bridge language. The working
hypothesis is not merely that legal zero fibers are empty on tested rows. It
is that some exact target-preserving coordinate undergoes a scale transition:

For $L\in\mathcal L_{u,z}$, let $w(L)$ be its canonical rooted binary word
and $\rho(w(L))$ its affine numerator. Write

```math
\overline\rho_D(L):=\rho(w(L))\bmod D,
\qquad
\operatorname{dist}_D(r,s):=min_{k\in\mathbb Z}|\widetilde r-\widetilde s-kD|,
\tag{IA-RT.0}
```

where $\widetilde r,\widetilde s$ are arbitrary integer representatives. For
the complete rotation set, define

```math
N^{\mathrm{root}}_{\rho,D}(r)
:=\#\{(L,j):L\in\mathcal L_{u,z},\ 0\le j<n,\
\rho(w(L)^{(j)})\equiv r\pmod D\}.
```

```math
\boxed{
\text{increasing row scale}
\Longrightarrow
\text{growing target codimension, state complexity, or rigidity}
\Longrightarrow
N^{\mathrm{root}}_{\rho,D}(0)<n.}
\tag{IA-RT.1}
```

The final inequality would exclude a positive coprime cycle on the row. The
first implication in (IA-RT.1) is open; “increasingly constrained” must not be
used as though it were already one monotone theorem.

The likely transition need not occur at one universal integer $n$. Rows must
be compared at fixed or controlled values of

```math
\theta=\frac un,
\qquad
\varepsilon=n-u\log_2 3,
\qquad
\lambda_D=\frac{\log_2D}{n},
\qquad
\beta=\frac{\log M}{\log D}quad(M\mid D),
\tag{IA-RT.2}
```

and along declared continued-fraction/Farey and determinant-arithmetic
families. Oscillation caused by $\varepsilon$, prime factorization, or row
genealogy must not be mislabeled a size transition.

## 2. What Is Already Known To Transition

| Layer | Exact or finite statement | Boundary |
|---|---|---|
| Legal capacity | `EIS-R10` proves $N_{u,z}/D=2^{-c_*n+o(n)}$, $c_*=0.0500444728\ldots$, on near-critical families | Proved exponential relative sparsity does not select residue $0$ |
| Replica order | `EIS-R21` gives random-code benchmark exponent $1-qc_*$; $q=20$ is the first subcritical integer order | The benchmark is target-blind and is not an actual collision bound |
| Fixed to growing modulus | `EIS-R14` proves fixed-$M$ mixing; the full-space finite witness $\widehat\Gamma(M)$ decreased through $M=131071$ | The values are upper bounds on a gap and give no growing-$M$ theorem |
| Prefix frontier | `EIS-R20` gives at most one completion inside a fixed sufficiently deep prefix cylinder | Different prefix lengths and weights may coexist in one endpoint fiber |
| Core scale | `XRS-R18` excludes fixed and sublinear fixed-ray cores along its stated families | Row-scale moving legal support remains unclassified |
| Terminal contact | `RWZ-R30` forces rank at least $23$ on the supplied row and rank tending to infinity under its family hypotheses | This is a terminal conditional constraint, not a producer of containment |
| Categorical closure | `BHC-R5`--`BHC-R7` identify interval objects, Serre-band collapse, and exclusion of the raw carry object from the legal band | The scaling is already formulaic; higher-row repetition does not create the missing relative source |

These statements already exhibit capacity, modulus, frontier, support, and
rank transitions. What is missing is a theorem coupling one of them to the
distinguished full-$D$ target.

## 3. Absolute And Relative Nearness Move In Opposite Directions

For the exact legal numerator image
$\{\rho(w(L)):L\in\mathcal L_{u,z}\}$, define the
theorem-local diagnostics

```math
\Delta_0(n,u)
:=\min_{L\in\mathcal L_{u,z}}
\min_{m\in\mathbb Z}|\rho(w(L))-mD|,
\qquad
\delta_0(n,u):=\frac{\Delta_0(n,u)}D.
\tag{IA-RT.3}
```

A random set of $N_{u,z}$ residues would heuristically have

```math
\Delta_0\asymp\frac D{N_{u,z}}=2^{c_*n+o(n)},
\qquad
\delta_0\asymp\frac1{N_{u,z}}=2^{-(1-c_*)n+o(n)}.
\tag{IA-RT.4}
```

Thus the absolute miss can grow while the normalized nearest residue moves
closer to zero. A raw “near-zero” plot may therefore suggest weakening even
when exact integer attainment is becoming exponentially rarer. Higher-row
work must report both scales and compare them with target-label controls.

The same caution applies to survivor counts. The older pre-operator-wall
heuristic records exact antecedent attrition, but an empty finite antecedent
does not identify a scale law or validate a downstream implication.

## 4. Recent Compute Interval: Scaling Value

The interval following the Packet-13.3 hard-edge and Borel–Hall returns has
the following higher-row disposition.

| Compute layer | Completed domain | Value of more rows |
|---|---|---|
| Conditional information | Seven selected nonzero-collision rows, $17\le n\le23$ | Low without a target anchor: contributions were order-dependent and shifted-control rankings disagreed between collision and entropy |
| Dyadic/ternary topology and arc controls | $54$ selected nonzero-fiber triples on five rows, $18\le n\le23$ | Calibration only; more unrelated triples cannot enter the blocked same-necklace zero phase |
| Signed relative polynomial | One exact row, followed by the general `EIS-R31`--`EIS-R32` theorem | No scale census needed for the signed layer; computation should resume only with a coordinate-correct transformed source |
| Borel–Hall closure | Theory resolved the additive/Serre band and raw-carry mismatch | Higher rows are premature; extension/thick closure and a relative boundary source are local theory gates first |
| Temporal attainable defects | Exact seams/cuts through $(8,5)$ | High value only after replacing interval, box, and one-coset AP hulls by an exact state-complexity statistic; repeating their binary failure is closed |
| Earlier high-row local targets | Exact-uniform samples on rows through $n=2047$, but only proper prime-power targets | Reusable infrastructure; it shows small-modulus closure failure persists, not how the full-$D$ target changes |

The recent finite data show no credible monotone transition in the selected
nonzero collision populations. They also explain why: those populations are
conditioned on collisions that a zero orbit need not resemble, and several
measured coordinates reconstruct or repackage one another.

## 5. Proposed Higher-Row Program

### RT-0 — Exact full-$D$ calibration on existing data

Use the complete pinned legal-profile census through $n=23$ before generating
new rows. For every row, retain:

```math
\left(
\frac{N_{u,z}}D,
\Delta_0,
\delta_0,
\max_{r\bmod D}N^{\mathrm{root}}_{\rho,D}(r),
N^{\mathrm{root}}_{\rho,D}(0)
\right).
\tag{IA-RT.5}
```

For every audited temporal cut and seam height, let $S$ be an exact component
defect set and record

```math
\operatorname{APH}(S)
:=
\begin{cases}
S,&|S|=1,\\
[\min S,\max S]\cap(s_0+g(S)\mathbb Z),&|S|>1,
\end{cases}
\qquad
g(S):=\gcd\{|s-s'|:s,s'\in S\},
```

followed by

```math
\operatorname{Infl}_{\rm AP}(S)
:=\frac{|\operatorname{APH}(S)|}{|S|},
\qquad
\operatorname{Run}_{\rm AP}(S)
:=\#\{\text{occupied runs of }S\text{ inside }\operatorname{APH}(S)\},
\tag{IA-RT.6}
```

together with the exact nearest combined-defect margin at every false relaxed
zero. This turns the Phase-03 failure into a measurable question: does the
minimal exact channel-state complexity remain bounded, grow sublinearly, or
become row-scale?

For $|S|>1$, an occupied run means a maximal consecutive block in
$\{(s-s_0)/g(S):s\in S\}\subset\mathbb Z$; set
$\operatorname{Run}_{\rm AP}(S)=1$ for a singleton.

**Falsification purpose.** Reject a simple monotone row-size account if the
metrics are explained by $\varepsilon$, determinant family, or cut position,
or if AP-run complexity stays bounded while false-zero margins do not grow.

**Why first.** The profiles already exist, the domain is exhaustive, and the
run can calibrate definitions and reveal family effects before sampling.

### RT-1 — Full-$D$ small-ball sampling on large rows

If RT-0 yields stable scale-normalized statistics, extend the existing exact-
uniform legal-ideal sampler to the full determinant. For

```math
R_\alpha(n,u):=\left\lfloor D2^{-\alpha n}\right\rfloor,
\qquad
B_\alpha:=
\Pr\bigl(\operatorname{dist}_D(\overline\rho_D(I),0)\le R_\alpha\bigr),
\tag{IA-RT.7}
```

Here a sampled legal ideal $I$ is identified with its corresponding
$L\in\mathcal L_{u,z}$, so
$\overline\rho_D(I):=\overline\rho_D(L)$. Compare the distinguished target
with preregistered translated-target labels using

```math
B_\alpha(r):=
\Pr\bigl(\operatorname{dist}_D(\overline\rho_D(I),r)\le R_\alpha\bigr)
```

on matched near-critical rows. Report uncertainty and choose the $\alpha$
panel before seeing outcomes.

**Falsification purpose.** If the zero label is statistically
indistinguishable from translated labels at every resolvable scale, then
higher-row sampling has reached its target-selectivity limit; do not report
generic sparse occupancy as an obstruction.

### RT-2 — Modulus-to-row ladder

Only after RT-1, use factor-rich matched rows to measure target occupancy and
maximum multiplicity at divisors satisfying $\log M/\log D\approx\beta$ over
a preregistered $\beta$ ladder. This is the finite companion to `IA-12/D6`.
Prime-$D$ rows are separate full-modulus controls, not missing data.

**Falsification purpose.** Identify whether the first nonuniformity is
explained by modulus scale alone, by determinant arithmetic, or specifically
by the distinguished target.

### Blocked extensions

- Do not enlarge the nonzero conditional-information or valuation-triple
  censuses without an actual same-necklace or target-preserving source.
- Do not repeat the signed HNF/SNF calculation on more rows; `EIS-R31`
  supplies the row-general answer.
- Do not run higher-row Borel–Hall closure tables until extension/thick closure
  or a transformed relative source is defined exactly.
- Do not scale interval, integer-box, or one-coset AP zero tests. Their first
  false interfaces are already certified.

## 6. What Would Count As The Sought Transition

A useful transition must discharge at least one of the following exact forms
along a declared infinite or statistically controlled row family:

```math
\begin{aligned}
&\max_{r\bmod D}N^{\mathrm{root}}_{\rho,D}(r)<n,
&&\text{pointwise multiplicity transition};\\
&N^{\mathrm{root}}_{\rho,D}(0)=0,
&&\text{distinguished-target transition};\\
&\operatorname{StateComp}_{\rm exact}(n,u)\ge c n,
&&\text{lossy-summary complexity transition};\\
&B_\alpha(0)\ll B_\alpha(r)\text{ for controlled }r\ne0,
&&\text{target-specific small-ball transition};\\
&\text{a row-scale state forces strict legal descent or a smaller zero,}
&&\text{renormalization transition}.
\end{aligned}
\tag{IA-RT.8}
```

Here $\operatorname{StateComp}_{\rm exact}$ is intentionally not yet a
canonical invariant. RT-0 must first select a reconstructible definition,
such as exact AP-run count or another lossless channel representation, before
any growth claim is stated.

Monotonic decay of an upper spectral-gap witness, growth of terminal rank,
generic transversality, absence of sampled zeros, or an empty downstream
antecedent does not by itself satisfy (IA-RT.8).

## 7. Strategy Disposition

The row-scale transition hypothesis is the common diagnostic spine joining:

1. the pre-operator-wall attrition heuristic;
2. Direction 12's inverse-Occam hard-survivor principle;
3. its growing-modulus debt `IA-12/D6`;
4. the $c_*$ entropy-loss threshold;
5. fixed/sublinear-core exclusion and row-scale moving support; and
6. high-rank terminal contact.

This snapshot does not replace Direction 12 or activate `IA12-CDIR-03`.
After review, the accepted RT-0/RT-1/RT-2 sequence may be promoted into a new
compute companion or a reconciled expansion of `IA-12/D6`. Every concrete
run still requires a workspace-local preregistration and explicit user
authorization. State Packet 13.4 remains outside this synthesis.
