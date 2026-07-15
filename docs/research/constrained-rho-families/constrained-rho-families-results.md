# Constrained Word–$\rho$ Families — Results And Problem Space

Date: 2026-07-14  
Status: active standalone results file; established claims are labeled below

This document defines the canonical AB-rooted $\rho$ problem and records its
proved infrastructure.  It is an Integer Admissibility (IA) program: the
primary target is the arithmetic spectrum of constrained word families, not
the full $\rho$ local-ladder theorem.

## 1. Gap Words, Roots, And Translation Numerators

Let

```math
g=(g_0,\ldots,g_{u-1})\in\mathbb Z_{\ge0}^u,
\qquad
z=\sum_i g_i,
\qquad
n=u+z,
```

encode the numbers of zero steps following the successive odd steps of a
cyclic parity word.  Throughout the positive-denominator problem,

```math
D=2^n-3^u>0.
```

For a chosen odd-step root $i$, let $F_i(g)$ be the translation numerator and
$P_i(t)$ the accumulated zero count across the first $t$ odd steps.  Then

```math
F_i(g)
=
\sum_{t=0}^{u-1}2^{t+P_i(t)}3^{u-1-t},
```

and adjacent odd-step roots satisfy

```math
2^{g_i+1}F_{i+1}=3F_i+D.
```

The rotation-invariant local-ladder quantity is

```math
R(g)=\min_iF_i(g).
```

This program instead uses one canonical AB-floor root for its primary
arithmetic coordinate.

## 2. Imported Classical And Repository Foundations

### F1 — Lagarias rational-cycle theorem

**Status: Imported proved theorem.**  For every parity vector with $D\ne0$,
there is a unique associated rational cycle, and a rooted coordinate is the
corresponding numerator divided by $D$.  The reduced denominator is
$D/\gcd(D,F_i)$.

Source: Jeffrey C. Lagarias, “The set of rational cycles for the $3x+1$
problem,” *Acta Arithmetica* **56** (1990), 33–53, Theorem 2.1 and its
denominator discussion, [doi:10.4064/aa-56-1-33-53](https://doi.org/10.4064/aa-56-1-33-53).
See also [`../cycle-bounds/cycles.md`](../cycle-bounds/cycles.md).

### F2 — Integer-cycle criterion and rotation invariance

**Status: Imported proved result.**  A cyclic word realizes its associated
positive integer cycle exactly when its rational cycle coordinates are
integral with the prescribed parities.  In the gap-word formulation,

```math
D\mid F_i
\text{ at one root}
\quad\Longleftrightarrow\quad
D\mid F_j
\text{ at every root }j.
```

Indeed, $D$ is odd and the adjacent-root recurrence propagates divisibility.
Every $F_j$ is odd; after division by $D$ the recurrence gives

```math
3x_i+1=2^{g_i+1}x_{i+1},
```

with $x_{i+1}$ odd, so $v_2(3x_i+1)=g_i+1$.  One-root divisibility therefore
supplies the complete parity realization, not only a necessary test.  This is
the gap-root form of the classical Lagarias criterion already indexed in
[`../theory-result-index.md`](../theory-result-index.md).

### F3 — Cyclic Smith normal form

**Status: Repository proved theorem.**  For the sparse cyclic parity matrix
$A_b$,

```math
\operatorname{SNF}(A_b)
=
\operatorname{diag}(1,\ldots,1,|D|).
```

Thus

```math
\mathbb Z^n/A_b\mathbb Z^n\cong\mathbb Z/|D|\mathbb Z,
```

and $D\mid F_i$ is the complete integer-lattice obstruction.  This is an
independent repository rederivation of the single cyclic denominator
obstruction, not a new obstruction beyond F1–F2.  Source:
[`../cycle-bounds/cyclic-matrix-lattice-program.md`](../cycle-bounds/cyclic-matrix-lattice-program.md).

### F4 — Canonical AB-floor root

**Status: Imported repository result.**  Let the centered gap walk be rooted
at a cyclic maximum.  Every maximum-walk root $r$ obeys

```math
P_r(t)\le\left\lfloor\frac{tz}{u}\right\rfloor
\qquad(0\le t\le u).
```

When there are several such roots, use the deterministic tie-break

```math
r_{\mathrm{AB}}(g)
\in
\arg\min_{S_i=\max S}F_i.
```

Any fixed maximum-root tie-break is arithmetically lossless by F2; this choice
maximizes visible rooted floor loss within the upper plateau.

## 3. Exact Canonical Floor-Loss Coordinates

Define

```math
L_t
=
\left\lfloor\frac{tz}{u}\right\rfloor-P_{r_{\mathrm{AB}}}(t)
\in\mathbb Z_{\ge0},
\qquad
L_0=L_u=0,
```

and the mechanical weights and endpoint

```math
c_t=2^{t+\lfloor tz/u\rfloor}3^{u-1-t},
\qquad
M_{u,z}=\sum_{t=0}^{u-1}c_t.
```

### R1 — Exact rooted defect formula

**Status: Proved.**

```math
F_{r_{\mathrm{AB}}}(g)=\sum_{t=0}^{u-1}c_t2^{-L_t},
```

and the canonical AB-floor loss is

```math
\mathcal D_{\mathrm{AB}}(g)
:=
M_{u,z}-F_{r_{\mathrm{AB}}}(g)
=
\sum_{t=0}^{u-1}c_t\left(1-2^{-L_t}\right).
```

**Proof.** Substitute
$P_{r_{\mathrm{AB}}}(t)=\lfloor tz/u\rfloor-L_t$ into the rooted numerator
formula term by term.

### R2 — Separable discrete convexity

**Status: Proved.**  The rooted value is separable discrete convex in the
formal defect heights:

```math
\Delta^2\left(c_t2^{-k}\right)=c_t2^{-k-2}>0.
```

Equivalently, $\mathcal D_{\mathrm{AB}}$ is separable discrete concave with
marginal loss

```math
\mathcal D_{\mathrm{AB}}(L+e_t)
-\mathcal D_{\mathrm{AB}}(L)
=c_t2^{-L_t-1}.
```

This is a convexity statement in the canonical defect coordinates, not
M-concavity of $R$ on rooted gap vectors.  Legal bridges remain constrained
by their word origin.

### R3 — Weighted support bounds

**Status: Proved.**  If $L_t\ge h$ on a phase set $I$, then

```math
\mathcal D_{\mathrm{AB}}(g)
\ge
\left(1-2^{-h}\right)\sum_{t\in I}c_t.
```

In particular, positive support costs at least
$\frac12\sum_{L_t>0}c_t$.  With $B=3^{u-1}$ and
$\lambda=2^{u+z}/3^u$,

```math
\frac{c_t}{B}
=
\lambda^{t/u}2^{-\{tz/u\}},
\qquad
\frac12\lambda^{t/u}<\frac{c_t}{B}\le\lambda^{t/u}.
```

### R4 — Exact floor-loss congruence

**Status: Proved from F2 and R1.**  Integer admissibility of the necklace is
equivalent to

```math
D\mid F_{r_{\mathrm{AB}}}(g)
\quad\Longleftrightarrow\quad
\mathcal D_{\mathrm{AB}}(g)\equiv M_{u,z}\pmod D.
```

Because both $D$ and $F_{r_{\mathrm{AB}}}$ are odd, the quotient is odd and
the sharper equivalent form is

```math
\mathcal D_{\mathrm{AB}}(g)
\equiv
M_{u,z}-D
\pmod{2D}.
```

Positive floor loss alone is not an exclusion.  The arithmetic question is
whether a legal canonical loss can attain this one residue class.

### R5 — Injectivity of canonical floor loss

**Status: Proved from the Lagarias rational-cycle framework.**  At fixed
$(n,u)$, the map from canonically rooted words to
$\mathcal D_{\mathrm{AB}}(g)$ is injective.

**Proof.**  The loss determines

```math
F_r=M_{u,z}-\mathcal D_{\mathrm{AB}},
```

and hence the rational starting coordinate $x=F_r/D$.  The rational Collatz
map has a deterministic parity itinerary, so $x$ determines the full rooted
parity word and therefore its rooted gap word.  Canonicalization then
determines the necklace.  Thus equal canonical losses cannot arise from two
different canonical rooted words in the same row.

This result makes the loss spectrum a lossless encoding, not a quotient by
value collisions.  Useful compression must come from parameterized family
formulas, recurrences, or residue structure.

### C1 — Exact low-order canonical-loss census

**Status: Certified exhaustive computation for $2\le n\le12$.**  Across all
$43$ positive-$D$ rows in this range, the census contains $608$ gap
necklaces.  Every canonical bridge reconstructs its rooted word and every
weighted loss agrees with $M_{u,z}-F_r$.  There are six residue hits modulo
$2D$, all repetitions of the all-one gap word representing the trivial cycle;
there are no nontrivial hits.  The only primitive hit is the base word
$g=(1)$ at $(n,u,z)=(2,1,1)$.

The computation also confirms R5 on all $608$ records and finds one zero-loss
necklace in each row.  These finite facts are an implementation and
low-order structural audit, not an asymptotic cycle exclusion.  Artifacts:
[`working_data summary`](../../../working_data/constrained_rho_families/canonical_floor_loss_n12_20260714.md),
[`necklace records`](../../../working_data/constrained_rho_families/canonical_floor_loss_records_n12_20260714.csv),
and
[`row summaries`](../../../working_data/constrained_rho_families/canonical_floor_loss_rows_n12_20260714.csv).

### C2 — Low-loss primitive template census through $n=18$

**Status: Certified exhaustive computation for $2\le n\le18$.**  The extended
canonical census covers $99$ positive-$D$ rows and $26{,}911$ necklaces.  Its
nine admissibility hits are all all-one repetitions of the trivial cycle; no
nontrivial hit occurs.

Among the $26$ IA AB-strip rows having a positive primitive loss, the minimum
positive primitive canonical loss is always realized by a single unit-spike
bridge

```math
L=e_p.
```

For this family,

```math
\mathcal D_{\mathrm{AB}}(e_p)
=
\frac{c_p}{2}
=
2^{p+\lfloor pz/u\rfloor-1}3^{u-1-p},
```

and the rooted gap word differs from the mechanical increments by the local
transfer $(-1,+1)$ across phase $p$.  More generally, every emitted bridge has
the exact factored loss

```math
\mathcal D_{\mathrm{AB}}(L)
=
\sum_{t:L_t>0}
\left(2^{L_t}-1\right)
2^{t+\lfloor tz/u\rfloor-L_t}3^{u-1-t}.
```

For the five lowest positive primitive losses in each IA AB-strip row with
$n\ge12$, all $80/80$ bridges have binary height; $50/80$ are single unit
spikes and $60/80$ have one positive excursion.  The rank-one singleton
pattern and the template frequencies are finite-range certified facts, not
yet general minimizer theorems.  Artifacts:
[`extended census`](../../../working_data/constrained_rho_families/canonical_floor_loss_n18_20260714.md),
[`low-loss summary`](../../../working_data/constrained_rho_families/low_loss_templates_n18_20260714.md),
[`top-five records`](../../../working_data/constrained_rho_families/low_loss_top5_n18_20260714.csv),
and
[`template families`](../../../working_data/constrained_rho_families/low_loss_families_n18_20260714.csv).

## 4. Root Competition And Paired AB Defects

Although rotations are redundant for divisibility, they remain informative
for extremal structure.  There is an exact decomposition

```math
M_{u,z}-R(g)
=
\mathcal D_{\mathrm{AB}}(g)
+
\left(F_{r_{\mathrm{AB}}}(g)-R(g)\right).
```

The first term is visible canonical floor loss; the second is root
competition.  The arithmetic program needs only the canonical numerator,
while RLL and near-extremal classification may still use the second term.

For an optimized lower root $q$, define

```math
U_t=P_q(t)-\left\lceil\frac{tz}{u}\right\rceil\ge0,
\qquad
\chi_t=\left\lceil\frac{tz}{u}\right\rceil
-\left\lfloor\frac{tz}{u}\right\rfloor.
```

Then

```math
\Delta_t=\chi_t+U_t+L_t,
```

and the imported extremal-pair identity becomes

```math
A_q-2A_r
=
\sum_{t=1}^{u-1}
c_t\left(2^{\chi_t+U_t}-2^{1-L_t}\right).
```

This paired $(L,U)$ form is supporting structural infrastructure.  Proving it
positive for every unresolved word is not a prerequisite for the canonical
floor-loss spectrum program.

## 5. Governing Problem

For a fixed row, define the attainable canonical loss spectrum

```math
\mathscr L_{u,z}
=
\left\{
\mathcal D_{\mathrm{AB}}(g):
g\text{ is a legal canonically AB-rooted gap word}
\right\}.
```

The exact arithmetic target is

```math
\mathscr L_{u,z}
\cap
\left(M_{u,z}-D+2D\mathbb Z\right).
```

The program seeks structural descriptions of legal bridges and constrained
word families strong enough to prove nonattainment of that residue class, or
to reduce possible attainment to explicitly classified residual families.
Rotations are not separate arithmetic cases.  Primitivity, positivity,
exclusion of repetitions of the trivial cycle, and legal word realizability
remain explicit filters.
