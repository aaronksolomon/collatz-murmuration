
# ABC Layer 2 — Lower Scalar Ledger

Date: 2026-07-06
Status: exploration ledger
Pertains to: IAP Layer 2, Debt 2, reflected two-arc Green kernel
Target label: L2-F27A, provisional

## Purpose

This ledger isolates the lower scalar sign problem for the reflected two-arc
Green kernel:

\[
A_\Delta < B_h.
\]

The main Layer 2 Debt 2 ledger has recently focused on the upper scalar window

\[
B_h < 1,
\]

especially the large-row correction margin needed to pass from the reflected
anchor contraction to the full panel-level upper bound.  This document separates
the lower scalar sign because it appears algebraically cleaner, but still has
several possible proof paths.

This is not a formal proof document.  It is an append-only theory ledger for
discovering, testing, and simplifying the best algebraic route to L2-F27A.

## Target

Prove the lower scalar sign

\[
A_\Delta < B_h
\]

in the reflected two-arc setup.

The full scalar window from the two-arc Green formula is

\[
A_\Delta < B_h < 1.
\]

The lower part is the subject of this ledger.  The upper part remains in the
main Debt 2 / large-row correction-margin thread.

## Current evidence

The lower scalar inequality has shown no observed failures in the current scans:

```text
A_Delta < B_h: 3049 / 3049
```

Earlier focused scans also reported full success, for example:

```text
A_Delta < B_h: 455 / 455
```

This suggests the lower sign may be promotable before the upper correction
margin, provided the algebraic route can be made clean.

## Core identities

By definition,

\[
B_h = \mu_\Delta R^\Delta_{2\to s_h}.
\]

The centered slope parameter decomposes as

\[
\mu_\Delta = \frac{1}{R^\Delta_{2\to p}} + \epsilon_\Delta.
\]

Therefore

\[
B_h
=
\left(\frac{1}{R^\Delta_{2\to p}} + \epsilon_\Delta\right)
R^\Delta_{2\to s_h}.
\]

So

\[
B_h
=
\frac{R^\Delta_{2\to s_h}}{R^\Delta_{2\to p}}
+
\epsilon_\Delta R^\Delta_{2\to s_h}.
\]

Define the cyclic quotient

\[
Q_h := \frac{R^\Delta_{2\to s_h}}{R^\Delta_{2\to p}}.
\]

Then

\[
\boxed{
B_h = Q_h + \epsilon_\Delta R^\Delta_{2\to s_h}.
}
\]

Since

\[
\epsilon_\Delta R^\Delta_{2\to s_h} > 0,
\]

it is sufficient to prove

\[
\boxed{
A_\Delta < Q_h.
}
\]

Thus the lower scalar sign can be reduced to a cyclic quotient comparison.

## Cyclic placement split

The quotient

\[
Q_h=\frac{R^\Delta_{2\to s_h}}{R^\Delta_{2\to p}}
\]

has different product forms depending on whether \(p\) lies on the forward arc
\(2\to s_h\).

### Case 1 — \(p\) lies on the forward arc \(2\to s_h\)

If \(p\in[2,s_h]\) cyclically, then

\[
R^\Delta_{2\to s_h}
=
R^\Delta_{2\to p}R^\Delta_{p\to s_h}.
\]

Therefore

\[
Q_h = R^\Delta_{p\to s_h}.
\]

The sufficient inequality

\[
A_\Delta < Q_h
\]

becomes

\[
A_\Delta < R^\Delta_{p\to s_h}.
\]

Using

\[
A_\Delta
=
R^\Delta_{p\to s_h}R^\Delta_{s_h\to p},
\]

this is equivalent to

\[
\boxed{
R^\Delta_{s_h\to p}<1.
}
\]

So in this placement case, the lower scalar sign reduces to complementary arc
contraction.

### Case 2 — \(p\) does not lie on the forward arc \(2\to s_h\)

If \(p\notin[2,s_h]\) cyclically, then the forward arc \(2\to p\) passes
through \(s_h\), so

\[
R^\Delta_{2\to p}
=
R^\Delta_{2\to s_h}R^\Delta_{s_h\to p}.
\]

Therefore

\[
Q_h = \frac{1}{R^\Delta_{s_h\to p}}.
\]

The sufficient inequality

\[
A_\Delta < Q_h
\]

becomes

\[
A_\Delta < \frac{1}{R^\Delta_{s_h\to p}}.
\]

Equivalently,

\[
\boxed{
A_\Delta R^\Delta_{s_h\to p}<1.
}
\]

Using

\[
A_\Delta
=
R^\Delta_{p\to s_h}R^\Delta_{s_h\to p},
\]

this can also be written as

\[
\boxed{
R^\Delta_{p\to s_h}\left(R^\Delta_{s_h\to p}\right)^2<1.
}
\]

This second case may require a separate cyclic product lemma or a finite local
classification.

## Provisional lemma statement

```text
L2-F27A — Lower Scalar Sign

Let

    B_h = mu_Delta R^Delta_{2->s_h}

and write

    mu_Delta = 1/R^Delta_{2->p} + epsilon_Delta.

Define

    Q_h := R^Delta_{2->s_h}/R^Delta_{2->p}.

Then

    B_h = Q_h + epsilon_Delta R^Delta_{2->s_h}.

Since epsilon_Delta R^Delta_{2->s_h}>0, it suffices to prove

    A_Delta < Q_h.

If p lies on the forward arc 2->s_h, then

    Q_h = R^Delta_{p->s_h},

and the sufficient inequality reduces to

    R^Delta_{s_h->p}<1.

If p does not lie on the forward arc 2->s_h, then

    Q_h = 1/R^Delta_{s_h->p},

and the sufficient inequality reduces to

    A_Delta R^Delta_{s_h->p}<1,

or equivalently

    R^Delta_{p->s_h}(R^Delta_{s_h->p})^2<1.

Therefore the lower scalar sign reduces to explicit cyclic product
inequalities on complementary arcs.
```

## Proof-path options

The current algebra suggests several possible routes.  The purpose of this
ledger is to determine which one is shortest and least fragile.

### Path A — Direct cyclic quotient proof

Prove

\[
A_\Delta < Q_h
\]

directly, where

\[
Q_h=\frac{R^\Delta_{2\to s_h}}{R^\Delta_{2\to p}}.
\]

Then conclude

\[
A_\Delta < B_h
\]

from the positive correction term

\[
\epsilon_\Delta R^\Delta_{2\to s_h}>0.
\]

Potential advantage: avoids needing to reason about \(B_h\) directly.

Potential issue: still branches by cyclic placement.

### Path B — Cyclic placement split

Split into the two cases above.

Case 1 target:

\[
R^\Delta_{s_h\to p}<1.
\]

Case 2 target:

\[
A_\Delta R^\Delta_{s_h\to p}<1.
\]

Potential advantage: reduces the problem to visible product inequalities.

Potential issue: Case 2 may not already be covered by L2-F25 or L2-F26.

### Path C — Dependency on existing promoted lemmas

Determine whether the two product inequalities are already consequences of
existing Layer 2 lemmas, especially:

- L2-F25, complementary product / source-dominance structure;
- L2-F26, reflected anchor contraction;
- any finite centered-gate or offset table already used in the upper-window
  work.

Potential advantage: may avoid introducing a genuinely new lemma.

Potential issue: the lower sign may cut across the existing lemma boundaries.

### Path D — Direct proof of \(A_\Delta<B_h\)

Instead of reducing to \(A_\Delta<Q_h\), prove

\[
A_\Delta < \mu_\Delta R^\Delta_{2\to s_h}
\]

directly from the exact definitions of \(A_\Delta\), \(\mu_\Delta\), and the
reflected witness placement.

Potential advantage: may find a simpler cancellation.

Potential issue: may obscure the clean quotient structure and duplicate work
from the cyclic split.

## First clean task for compute/proof agent

```text
Task: classify the lower scalar sign A_Delta < B_h by cyclic placement.

For each reflected witness row, compute:

1. whether p lies on the forward arc 2->s_h;
2. Q_h = R^Delta_{2->s_h}/R^Delta_{2->p};
3. whether A_Delta < Q_h;
4. the reduced product inequality:
   - if p lies on 2->s_h, test R^Delta_{s_h->p}<1;
   - otherwise, test A_Delta R^Delta_{s_h->p}<1;
5. whether the reduced inequality appears to be implied by L2-F25, L2-F26,
   a finite centered-gate table, or a genuinely new argument.

Return:

- counts by cyclic placement case;
- pass/fail counts for A_Delta < Q_h;
- pass/fail counts for the reduced product inequalities;
- examples of tight rows;
- a recommendation for the cleanest L2-F27A proof route.
```

## Promotion criteria

Before moving a result from this ledger into the formal Layer 2 proof document,
we should have one of the following:

1. a clean symbolic proof of \(A_\Delta<Q_h\) without case explosion;
2. a two-case symbolic proof using the cyclic placement split;
3. a small finite classification with all rows accounted for;
4. a proof that the needed product inequalities are immediate corollaries of
   L2-F25/L2-F26 or another already promoted result.

The promoted statement should avoid relying only on numerical observation.
Numerics may classify and guide the route, but the final formal block should
identify the exact product inequality responsible for the lower scalar sign.

## Notes on relation to the upper-window thread

This ledger should not try to prove

\[
B_h<1.
\]

That belongs to the upper scalar / large-row correction-margin thread.

However, the lower-sign work may clarify notation and cyclic placement cases
that also help the upper-window proof.  In particular, the same quotient

\[
Q_h=\frac{R^\Delta_{2\to s_h}}{R^\Delta_{2\to p}}
\]

appears in the upper condition as the leading term:

\[
B_h<1
\quad\Longleftrightarrow\quad
1-Q_h > \epsilon_\Delta R^\Delta_{2\to s_h}.
\]

Thus this lower ledger may also provide useful case tables for the upper ledger,
but its direct target remains only

\[
A_\Delta < B_h.
\]

## Entry 1 — Lower Scalar Placement Probe

Date: 2026-07-06

Compute artifact:

- summary: `working_data/abc_layer2/lower_scalar_placement_20260706_summary.md`
- rows: `working_data/abc_layer2/lower_scalar_placement_20260706_rows.csv`
- tight rows: `working_data/abc_layer2/lower_scalar_placement_20260706_tight_rows.csv`
- failures: `working_data/abc_layer2/lower_scalar_placement_20260706_failures.csv`
- log: `working_data/abc_layer2/lower_scalar_placement_20260706.log`

The probe classified all currently assembled reflected witness rows by cyclic
placement.

```text
samples: 3049
p on forward arc 2->s_h: 2608
p off forward arc 2->s_h: 441
A_Delta < Q_h: 3049 / 3049
A_Delta < B_h: 3049 / 3049
exact reduced inequality pass: 3049 / 3049
failures: 0
```

The quotient placement formulas were exact in every sample:

```math
Q_h=\frac{R^\Delta_{2\to s_h}}{R^\Delta_{2\to p}}
=R^\Delta_{p\to s_h}
```

in the on-arc case, and

```math
Q_h=\frac{1}{R^\Delta_{s_h\to p}}
```

in the off-arc case.

One convention correction matters for promotion.  The cyclic product identity is
attached to the full defect word,

```math
A_{\mathrm{word}}
=
\frac{3^u}{2^n}
=
R^\Delta_{p\to s_h}R^\Delta_{s_h\to p},
```

away from the empty-arc seam convention $p=s_h$.  It is not the lower scalar
$A_\Delta=3^{u-\Delta}/2^n$ when $\Delta>0$.

Therefore the exact on-arc reduction is

```math
A_\Delta<Q_h
\Longleftrightarrow
\frac{A_\Delta}{R^\Delta_{p\to s_h}}<1,
```

equivalently, in nonseam rows,

```math
R^\Delta_{s_h\to p}<3^\Delta.
```

The stronger condition

```math
R^\Delta_{s_h\to p}<1
```

passed in only $1395$ of the $2608$ on-arc rows, so it should be treated as a
sufficient condition in part of the data, not as the exact on-arc equivalence.

The off-arc reduction is exactly the ledger target:

```math
A_\Delta<Q_h
\Longleftrightarrow
A_\Delta R^\Delta_{s_h\to p}<1.
```

It passed in all $441$ off-arc rows.

Recommendation for L2-F27A:

Use the quotient comparison $A_\Delta<Q_h$ and split by cyclic placement.
Promote the exact reduced targets:

```math
\text{on arc:}\quad
\frac{A_\Delta}{R^\Delta_{p\to s_h}}<1,
\qquad
\text{off arc:}\quad
A_\Delta R^\Delta_{s_h\to p}<1.
```

Then conclude $A_\Delta<B_h$ from

```math
B_h=Q_h+\epsilon_\Delta R^\Delta_{2\to s_h},
\qquad
\epsilon_\Delta R^\Delta_{2\to s_h}>0.
```

## Entry 2 — Corrected Lower Scalar Reduction

Date: 2026-07-06

Core reduction:

\[
B_h=Q_h+\epsilon_\Delta R^\Delta_{2\to s_h},
\qquad
Q_h:=\frac{R^\Delta_{2\to s_h}}{R^\Delta_{2\to p}}.
\]

Since \(\epsilon_\Delta R^\Delta_{2\to s_h}>0\), it suffices to prove

\[
A_\Delta<Q_h.
\]

Placement split:

\[
Q_h=
\begin{cases}
R^\Delta_{p\to s_h}, & p\in[2,s_h],\\[4pt]
\dfrac{1}{R^\Delta_{s_h\to p}}, & p\notin[2,s_h].
\end{cases}
\]

Exact reduced targets:

\[
\boxed{
 p\in[2,s_h]:\quad
 \frac{A_\Delta}{R^\Delta_{p\to s_h}}<1
}
\]

and

\[
\boxed{
 p\notin[2,s_h]:\quad
 A_\Delta R^\Delta_{s_h\to p}<1.
}
\]

Nonseam on-arc rewrite:

\[
\frac{A_\Delta}{R^\Delta_{p\to s_h}}<1
\quad\Longleftrightarrow\quad
R^\Delta_{s_h\to p}<3^\Delta.
\]

Correction to earlier reduction:

\[
R^\Delta_{s_h\to p}<1
\]

is not the exact on-arc target.  It passed only \(1395/2608\) on-arc rows and
should not be used for promotion.

Probe result:

```text
samples: 3049
on arc: 2608
off arc: 441
A_Delta < Q_h: 3049 / 3049
A_Delta < B_h: 3049 / 3049
exact reduced inequality failures: 0
```

Updated promotion target:

```text
L2-F27A proves A_Delta < Q_h by the two exact reduced inequalities:

    on arc:  A_Delta / R^Delta_{p->s_h} < 1
    off arc: A_Delta R^Delta_{s_h->p} < 1

Then A_Delta < B_h follows from

    B_h = Q_h + epsilon_Delta R^Delta_{2->s_h}

and positivity of the correction term.
```

## Entry 3 — Seam-Sensitive Ratio Targets

Date: 2026-07-06

Define the two reduced ratios:

\[
\rho_{\mathrm{on}}
:=
\frac{A_\Delta}{R^\Delta_{p\to s_h}},
\qquad
\rho_{\mathrm{off}}
:=
A_\Delta R^\Delta_{s_h\to p}.
\]

L2-F27A reduces to proving

\[
\boxed{
\rho_{\mathrm{on}}<1
\quad\text{on }p\in[2,s_h]
}
\]

and

\[
\boxed{
\rho_{\mathrm{off}}<1
\quad\text{on }p\notin[2,s_h].
}
\]

With

\[
A_{\mathrm{word}}:=\frac{3^u}{2^n},
\qquad
A_\Delta:=\frac{3^{u-\Delta}}{2^n},
\]

one has

\[
A_\Delta=3^{-\Delta}A_{\mathrm{word}}.
\]

Away from the empty-arc seam convention,

\[
A_{\mathrm{word}}
=
R^\Delta_{p\to s_h}R^\Delta_{s_h\to p}.
\]

Therefore in nonseam on-arc rows,

\[
\rho_{\mathrm{on}}
=
\frac{A_\Delta}{R^\Delta_{p\to s_h}}
=
3^{-\Delta}R^\Delta_{s_h\to p},
\]

so

\[
\rho_{\mathrm{on}}<1
\quad\Longleftrightarrow\quad
R^\Delta_{s_h\to p}<3^\Delta.
\]

For off-arc rows, the exact reduced ratio remains

\[
\rho_{\mathrm{off}}
=
A_\Delta R^\Delta_{s_h\to p}.
\]

The next algebraic objective is to express \(\rho_{\mathrm{off}}\) in the same
seam-corrected product language as \(\rho_{\mathrm{on}}\), without replacing it
by a non-equivalent complementary contraction.

Compute/proof-agent task:

```text
Derive seam-sensitive formulas for the two reduced ratios:

    rho_on  := A_Delta / R^Delta_{p->s_h}
    rho_off := A_Delta R^Delta_{s_h->p}

For each reflected witness row, record:

1. placement: on arc or off arc;
2. whether the row is a seam / empty-arc convention case;
3. rho_on or rho_off as applicable;
4. the corresponding product expansion in terms of A_word, A_Delta,
   R^Delta_{p->s_h}, R^Delta_{s_h->p}, and 3^Delta;
5. the inequality proving the ratio is < 1;
6. whether the inequality follows from a shared seam-corrected product lemma.

Return:

- counts by placement and seam status;
- max/tight rows for rho_on and rho_off;
- symbolic formula candidates for a single L2-F27A product lemma;
- any rows requiring separate finite treatment.
```

Candidate promotion form:

```text
L2-F27A reduces to a seam-sensitive ratio bound.

On arc:
    rho_on = A_Delta / R^Delta_{p->s_h} < 1.

Off arc:
    rho_off = A_Delta R^Delta_{s_h->p} < 1.

These imply A_Delta < Q_h in the two placement cases, hence A_Delta < B_h.
```

Result from `tools/probe_abc_layer2_lower_scalar_placement.py`:

```text
rows: working_data/abc_layer2/lower_scalar_placement_20260706_rows.csv
active symbolic residual zero: 3049 / 3049
seam rows p=s_h: 5
nonseam rows: 3044
exact reduced inequality failures: 0
```

The seam-sensitive product expansion is as follows.  With the repo empty-arc
convention $R^\Delta_{a\to a}=1$, define

```math
S_{p,s_h}
:=
\frac{A_{\mathrm{word}}}
{R^\Delta_{p\to s_h}R^\Delta_{s_h\to p}},
\qquad
A_{\mathrm{word}}=\frac{3^u}{2^n}.
```

Then $S_{p,s_h}=1$ away from $p=s_h$, while at the empty-arc seam it restores the
omitted full-cycle factor.  Since

```math
A_\Delta
=
\frac{3^{u-\Delta}}{2^n}
=
\frac{A_{\mathrm{word}}}{3^\Delta},
```

the two exact reduced ratios are

```math
\rho_{\mathrm{on}}
=
\frac{A_\Delta}{R^\Delta_{p\to s_h}}
=
\frac{
S_{p,s_h}R^\Delta_{s_h\to p}
}{3^\Delta},
```

and

```math
\rho_{\mathrm{off}}
=
A_\Delta R^\Delta_{s_h\to p}
=
\frac{
S_{p,s_h}R^\Delta_{p\to s_h}\left(R^\Delta_{s_h\to p}\right)^2
}{3^\Delta}.
```

Thus the $3^\Delta$ factor comes only from
$A_\Delta=A_{\mathrm{word}}/3^\Delta$.  In nonseam on-arc rows this gives the
clean rewrite

```math
\frac{A_\Delta}{R^\Delta_{p\to s_h}}<1
\Longleftrightarrow
R^\Delta_{s_h\to p}<3^\Delta.
```

Both inequalities can be stated as one seam-corrected product lemma with an
active placement branch:

```text
The active placement product is less than 3^Delta:

    on arc:
        S_{p,s_h} R^Delta_{s_h->p} < 3^Delta;

    off arc:
        S_{p,s_h} R^Delta_{p->s_h} (R^Delta_{s_h->p})^2 < 3^Delta.
```

This is a single lemma schema, but not a branch-free scalar inequality.  The
remaining proof work is to prove the active product bound in each placement
case, with the seam factor included so the $p=s_h$ convention is not a separate
exception.

## Entry 4 — Theorem-Facing Large-Row Reduction

Date: 2026-07-06

The theorem-facing regime has

\[
n>10^{22}.
\]

Therefore no small-row lower-scalar proof is needed for L2-F27A.  Small-row,
seam, and off-arc rows remain useful for discovery and sanity checking, but are
not proof obligations for the final large-row closure.

Large-row sample check:

```text
threshold: n >= 1577
rows: 585
on arc: 585
off arc: 0
seam p=s_h: 0
exact reduced inequality failures: 0
```

Thus in the large-row reflected L2 regime the active placement is always
nonseam on-arc:

\[
p\in[2,s_h],
\qquad
p\ne s_h.
\]

Consequently

\[
Q_h=R^\Delta_{p\to s_h},
\qquad
S_{p,s_h}=1,
\]

and the lower scalar target reduces to

\[
A_\Delta<Q_h
\quad\Longleftrightarrow\quad
\frac{A_\Delta}{R^\Delta_{p\to s_h}}<1.
\]

Using

\[
A_\Delta=\frac{A_{\mathrm{word}}}{3^\Delta},
\qquad
A_{\mathrm{word}}
=
R^\Delta_{p\to s_h}R^\Delta_{s_h\to p},
\]

we get

\[
\frac{A_\Delta}{R^\Delta_{p\to s_h}}
=
\frac{R^\Delta_{s_h\to p}}{3^\Delta}.
\]

Therefore the theorem-facing lower-scalar product bound is

\[
\boxed{
R^\Delta_{s_h\to p}<3^\Delta.
}
\]

The stronger complementary contraction

\[
R^\Delta_{s_h\to p}<1
\]

is not the proof target.  It still fails frequently in large rows:

```text
threshold: n >= 1577
failures of R_s_to_p < 1: 338 / 585
```

Observed large-row margin:

```text
n >= 1997: max rho_on ~= 0.882
n >= 3929: max rho_on ~= 0.426
n >= 7205: max rho_on ~= 0.397
```

where

\[
\rho_{\mathrm{on}}
=
\frac{R^\Delta_{s_h\to p}}{3^\Delta}.
\]

Proof-facing closure sequence:

```text
L2-F27A large-row closure

Assume n > 10^22.

1. Large-row placement:
       p in [2,s_h] and p != s_h.

2. Hence:
       Q_h = R^Delta_{p->s_h}.

3. Nonseam factorization:
       A_word = R^Delta_{p->s_h} R^Delta_{s_h->p}.

4. Since:
       A_Delta = A_word / 3^Delta,
   we have:
       A_Delta / R^Delta_{p->s_h}
       = R^Delta_{s_h->p} / 3^Delta.

5. Large-row product bound:
       R^Delta_{s_h->p} < 3^Delta.

6. Therefore:
       A_Delta < Q_h.

7. Since:
       B_h = Q_h + epsilon_Delta R^Delta_{2->s_h}
   and:
       epsilon_Delta R^Delta_{2->s_h} > 0,
   conclude:
       A_Delta < B_h.
```

Candidate promoted lemmas:

```text
L2-F27A.1 — Large-Row Placement

In the theorem-facing reflected L2 regime n > 10^22, the lower-scalar witness is
nonseam on-arc:

    p in [2,s_h]
    p != s_h.
```

```text
L2-F27A.2 — Large-Row Lower Product Bound

In the theorem-facing reflected L2 regime n > 10^22,

    R^Delta_{s_h->p} < 3^Delta.
```

```text
L2-F27A — Lower Scalar Sign

L2-F27A.1 and L2-F27A.2 imply A_Delta < Q_h.  Since

    B_h = Q_h + epsilon_Delta R^Delta_{2->s_h}

and the correction term is positive, A_Delta < B_h.
```

Next proof-agent task:

```text
Prove or reduce the large-row product bound

    R^Delta_{s_h->p} < 3^Delta

under the theorem-facing assumptions n > 10^22 and the reflected L2 placement
conditions.

Use only the nonseam on-arc regime:

    p in [2,s_h], p != s_h.

Return:

1. a symbolic derivation if available;
2. otherwise, an exponent-margin inequality for
       Delta log 3 - log R^Delta_{s_h->p};
3. the exact dependencies on Delta, h, p, s_h, and local gate type;
4. whether the bound follows from an existing large-row lemma or needs a new
   promoted product lemma.
```
## Entry 5 — Large-Row Product Bound: Exponent Reduction

Date: 2026-07-06

The remaining theorem-facing lower-scalar product target is

\[
R^\Delta_{s_h\to p}<3^\Delta
\]

under

\[
n>10^{22},
\qquad
p\in[2,s_h],
\qquad
p\ne s_h.
\]

Write the complementary arc product in exponent form:

\[
R^\Delta_{s_h\to p}
=
\frac{3^{U^\Delta_{s_h\to p}}}{2^{L_{s_h\to p}}},
\]

where \(U^\Delta_{s_h\to p}\) is the number of active ternary factors on the
arc and \(L_{s_h\to p}\) is the arc length / binary denominator exponent.

Then

\[
R^\Delta_{s_h\to p}<3^\Delta
\]

is equivalent to

\[
\frac{3^{U^\Delta_{s_h\to p}}}{2^{L_{s_h\to p}}}<3^\Delta,
\]

or

\[
3^{U^\Delta_{s_h\to p}-\Delta}<2^{L_{s_h\to p}}.
\]

Equivalently, in logarithmic margin form,

\[
\boxed{
\Delta\log 3-
\left(U^\Delta_{s_h\to p}\log 3-L_{s_h\to p}\log 2\right)>0.
}
\]

Thus the product bound reduces to the exponent-margin inequality

\[
\boxed{
L_{s_h\to p}\log 2>
\left(U^\Delta_{s_h\to p}-\Delta\right)\log 3.
}
\]

Immediate sufficient condition:

\[
\boxed{
U^\Delta_{s_h\to p}\le \Delta
\quad\Longrightarrow\quad
R^\Delta_{s_h\to p}<3^\Delta,
}
\]

provided \(L_{s_h\to p}>0\).  The strictness comes from \(p\ne s_h\), hence the
arc is nonempty and \(2^{L_{s_h\to p}}>1\).

If \(U^\Delta_{s_h\to p}>\Delta\), the necessary surplus condition is

\[
L_{s_h\to p}
>
\left(U^\Delta_{s_h\to p}-\Delta\right)\log_2 3.
\]

Therefore the next proof split is:

```text
Case A — count-dominated rows:
    U^Delta_{s_h->p} <= Delta.
    Product bound is immediate from nonempty denominator length.

Case B — surplus-ternary rows:
    U^Delta_{s_h->p} > Delta.
    Need denominator-length domination:
        L_{s_h->p} > (U^Delta_{s_h->p}-Delta) log_2 3.
```

Proof-agent task:

```text
For the large-row nonseam on-arc regime, compute for each row:

    U_arc := U^Delta_{s_h->p}
    L_arc := L_{s_h->p}
    surplus := U_arc - Delta
    log_gap := Delta log 3 - (U_arc log 3 - L_arc log 2)

Classify:

1. count-dominated rows where U_arc <= Delta;
2. surplus rows where U_arc > Delta;
3. min log_gap overall and by surplus;
4. whether all surplus rows satisfy a simple denominator domination bound;
5. whether large-row placement forces U_arc <= Delta, or whether surplus rows
   require a separate local/gate argument.

Return the tightest rows and a proposed lemma statement for
R^Delta_{s_h->p}<3^Delta.
```

Candidate promoted sublemma:

```text
L2-F27A.2a — Large-Row Arc Count Domination

In the theorem-facing reflected L2 regime n > 10^22, with p in [2,s_h] and
p != s_h, the complementary arc s_h->p satisfies either

    U^Delta_{s_h->p} <= Delta,

or else the surplus ternary count is dominated by denominator length:

    L_{s_h->p} > (U^Delta_{s_h->p}-Delta) log_2 3.

Consequently

    R^Delta_{s_h->p}<3^Delta.
```
## Entry 6 — Equivalent Forms of the Large-Row Product Bound

Date: 2026-07-06

Continue from the large-row target

\[
R^\Delta_{s_h\to p}<3^\Delta,
\qquad
R^\Delta_{s_h\to p}
=
\frac{3^{U_{s_h\to p}^\Delta}}{2^{L_{s_h\to p}}}.
\]

Set

\[
U:=U_{s_h\to p}^\Delta,
\qquad
L:=L_{s_h\to p},
\qquad
\tau:=\log_2 3.
\]

The target is equivalent to each of the following forms.

### Form 1 — exponential form

\[
3^{U-\Delta}<2^L.
\]

### Form 2 — denominator domination

\[
L>(U-\Delta)\tau.
\]

### Form 3 — surplus form

Let

\[
\sigma:=U-\Delta.
\]

Then the target is

\[
L>\sigma\tau.
\]

If \(\sigma\le0\), the bound is immediate from \(L>0\).  If \(\sigma>0\), the
only remaining work is to prove denominator domination over the positive
surplus.

### Form 4 — density form

For \(L>0\), divide the log inequality by \(L\log 3\):

\[
\frac{U}{L}<\log_3 2 + \frac{\Delta}{L}.
\]

Thus the complementary arc ternary density must stay below the binary-critical
density \(\log_3 2\), with allowance \(\Delta/L\).

### Form 5 — integer ceiling form

Since \(L\) is an integer, the strict inequality

\[
L>\sigma\tau
\]

is equivalent to

\[
L\ge \lfloor \sigma\tau\rfloor+1.
\]

For \(\sigma>0\), it is enough to prove

\[
L\ge \lceil \sigma\tau\rceil
\]

unless \(\sigma\tau\) is an integer.  Since \(\tau=\log_2 3\) is irrational,
\(\sigma\tau\notin\mathbb Z\) for all positive integer \(\sigma\).  Hence for
\(\sigma>0\), the exact integer target is

\[
\boxed{
L\ge \lceil (U-\Delta)\log_2 3\rceil.
}
\]

### Preferred proof route

The most proof-facing route is likely:

```text
1. Show large-row placement gives nonseam on-arc:
       p in [2,s_h], p != s_h.

2. Reduce L2-F27A to:
       R^Delta_{s_h->p} < 3^Delta.

3. Write:
       R^Delta_{s_h->p} = 3^U / 2^L.

4. Split by surplus sigma = U - Delta.

5. If sigma <= 0, close immediately.

6. If sigma > 0, prove the integer denominator bound:
       L >= ceil(sigma log_2 3).
```

Candidate promoted sublemma:

```text
L2-F27A.2b — Large-Row Complementary Arc Surplus Bound

In the theorem-facing reflected L2 regime n > 10^22, with p in [2,s_h] and
p != s_h, let

    U = U^Delta_{s_h->p},
    L = L_{s_h->p},
    sigma = U - Delta.

Then either sigma <= 0, or

    L >= ceil(sigma log_2 3).

Consequently

    R^Delta_{s_h->p} < 3^Delta.
```

Next proof-agent task:

```text
For the large-row nonseam on-arc dataset, classify the product bound by surplus.

For each row compute:

    U = U^Delta_{s_h->p}
    L = L_{s_h->p}
    Delta
    sigma = U - Delta
    ceil_bound = ceil(sigma log_2 3) if sigma > 0
    margin_int = L - ceil_bound if sigma > 0
    density = U / L
    allowed_density = log_3 2 + Delta / L

Return:

1. number of rows with sigma <= 0;
2. number of rows with sigma > 0;
3. min margin_int among sigma > 0 rows;
4. tightest rows by log_gap and by margin_int;
5. whether margin_int has a simple lower bound in terms of local placement;
6. whether sigma > 0 rows are rare, structured, or tied to a specific gate type.
```

## Entry 7 — Large-Row Surplus Classification

Date: 2026-07-06

Pertains to: Entry 6 compute request

Compute artifact:

- summary: `working_data/abc_layer2/lower_scalar_surplus_large_20260706_summary.md`
- rows: `working_data/abc_layer2/lower_scalar_surplus_large_20260706_rows.csv`
- tight log-gap rows:
  `working_data/abc_layer2/lower_scalar_surplus_large_20260706_tight_log_gap.csv`
- tight rho rows:
  `working_data/abc_layer2/lower_scalar_surplus_large_20260706_tight_rho.csv`
- tight positive-surplus rows:
  `working_data/abc_layer2/lower_scalar_surplus_large_20260706_tight_margin.csv`
- log: `working_data/abc_layer2/lower_scalar_surplus_large_20260706.log`

Filter:

```text
n >= 1577
p on forward arc 2->s_h
p != s_h
nonseam rows only
```

For the on-arc lower scalar ratio

```math
\rho_{\mathrm{on}}
=
\frac{R^\Delta_{s_h\to p}}{3^\Delta},
```

write

```math
R^\Delta_{s_h\to p}
=
\frac{3^U}{2^L},
\qquad
\sigma:=U-\Delta.
```

Then

```math
\log\frac{1}{\rho_{\mathrm{on}}}
=
L\log2-\sigma\log3.
```

Results:

```text
rows: 585
sigma <= 0: 0
sigma > 0: 585
min log_gap: 0.11360677090755189
max rho_on: 0.8926088866622036
min margin_int among sigma > 0: 0
counts by Delta: {1: 520, 2: 65}
min margin_int by Delta: {1: 0, 2: 1}
```

Thus large-row placement does not force $\sigma\le0$.  The surplus-free proof
route is false on the current large-row data.

The correct next target is the positive-surplus denominator bound

```math
L
\ge
\left\lceil
(U-\Delta)\log_2 3
\right\rceil.
```

The tightest rows all occur at $\Delta=1$.  There are $120$ rows with integer
margin $0$, distributed over rows

```text
n = 1661, 1745, 1913, 1997
```

and the tightest log-gap row is

```text
(n,u,Delta,h) = (1745,1100,1,41)
L = 165
U = 105
sigma = 104
log_gap = 0.11360677090755189
rho_on = 0.8926088866622036
```

For $\Delta=2$, the denominator margin is already at least $1$ in this dataset.

Proof-facing conclusion:

```text
Large-row L2-F27A is not closed by sigma <= 0.
It reduces to a denominator/Beatty margin lemma:

    L_{s_h->p}
    >= ceil((U^Delta_{s_h->p}-Delta) log_2 3),

with the tight finite-looking boundary concentrated in Delta=1 rows.
```

## Entry 8 — Beatty/Ceiling Target After Surplus Probe

Date: 2026-07-06

Entry 7 rules out the surplus-free closure route.  In the large-row on-arc
sample,

\[
\sigma:=U-\Delta>0
\]

for all rows.  Therefore the active target is the exact denominator ceiling
bound

\[
\boxed{
L\ge \left\lceil \sigma\log_2 3\right\rceil,
\qquad
\sigma=U-\Delta.
}
\]

The product bound follows because \(\log_2 3\) is irrational, so for positive
integer \(\sigma\),

\[
\sigma\log_2 3\notin\mathbb Z.
\]

Thus

\[
L\ge \left\lceil \sigma\log_2 3\right\rceil
\quad\Longleftrightarrow\quad
L>\sigma\log_2 3,
\]

and hence

\[
2^L>3^\sigma=3^{U-\Delta}.
\]

Equivalently,

\[
\frac{3^U}{2^L}<3^\Delta,
\]

so

\[
R^\Delta_{s_h\to p}<3^\Delta.
\]

The tight rows with integer margin zero are not failures.  They are exactly the
Beatty-boundary case

\[
L=\left\lceil \sigma\log_2 3\right\rceil.
\]

Thus the remaining proof obligation is not a positive integer margin.  It is to
show that the large-row reflected placement forces the complementary arc length
\(L\) to lie on or above the Beatty ceiling of \(\sigma\log_2 3\).

Candidate promoted sublemma:

```text
L2-F27A.2c — Large-Row Beatty Denominator Bound

In the theorem-facing reflected L2 regime n > 10^22, with p in [2,s_h] and
p != s_h, let

    R^Delta_{s_h->p} = 3^U / 2^L,
    sigma = U - Delta.

Then sigma > 0 and

    L >= ceil(sigma log_2 3).

Consequently

    R^Delta_{s_h->p} < 3^Delta.
```

Proof-facing chain:

```text
1. n > 10^22 gives large-row nonseam on-arc placement.
2. L2-F27A reduces to R^Delta_{s_h->p} < 3^Delta.
3. Write R^Delta_{s_h->p} = 3^U / 2^L.
4. Set sigma = U - Delta.
5. Use the Beatty denominator bound:
       L >= ceil(sigma log_2 3).
6. Since log_2 3 is irrational:
       L > sigma log_2 3.
7. Therefore:
       2^L > 3^sigma = 3^{U-Delta}.
8. Hence:
       R^Delta_{s_h->p} < 3^Delta.
9. Hence A_Delta < Q_h, and then A_Delta < B_h.
```

Next proof-agent task:

```text
Determine the structural source of the Beatty denominator bound

    L >= ceil((U-Delta) log_2 3)

for large-row nonseam on-arc reflected rows.

For each row, compute and classify:

    sigma = U - Delta
    beatty = ceil(sigma log_2 3)
    margin = L - beatty
    frac = {sigma log_2 3}
    L_minus_floor = L - floor(sigma log_2 3)
    arc_start = s_h
    arc_end = p
    arc_length = L
    arc_ternary_count = U
    Delta
    h
    p
    s_h

Return:

1. whether L is always either ceil(sigma log_2 3) or larger by a simple local
   offset;
2. whether margin=0 rows share a gate type, local word pattern, or fixed
   placement relation;
3. whether the bound follows from a known lower/upper mechanical-word property
   of the reflected arc;
4. a candidate symbolic lemma explaining why this arc is forced above the
   Beatty ceiling.
```
## Entry 9 — Sharp Beatty Boundary and Local Extremal Block

Date: 2026-07-06

Large-row Beatty classification result:

```text
rows: 585
counts by Delta: {1: 520, 2: 65}
counts by margin: {0: 120, 1: 274, 2: 177, 3: 14}
counts by (Delta, margin):
  (1,0): 120
  (1,1): 264
  (1,2): 136
  (2,1): 10
  (2,2): 41
  (2,3): 14
```

Here

\[
\mathrm{margin}
=
L-\\left\lceil (U-\Delta)\log_2 3\right\rceil.
\]

Therefore the large-row denominator bound

\[
L\ge \left\lceil (U-\Delta)\log_2 3\right\rceil
\]

holds in all sampled large-row cases and is sharp.  The sharp cases are exactly
margin-zero rows.

Sharp rows:

```text
margin-zero rows: 120
all margin-zero rows have Delta = 1
margin-zero n values: 1661, 1745, 1913, 1997
constant local_s_h_window: 11011010110110110
```

Tightest product row:

```text
(n,u,Delta,h) = (1745,1100,1,41)
sigma = 104
L = 165
U = 105
margin = 0
rho_on ~= 0.892608886662189
```

Proof interpretation:

The target

\[
R^\Delta_{s_h\to p}<3^\Delta
\]

with

\[
R^\Delta_{s_h\to p}=\frac{3^U}{2^L},
\qquad
\sigma=U-\Delta,
\]

is equivalent to

\[
3^\sigma<2^L.
\]

It is enough to prove the non-strict Beatty ceiling bound

\[
\boxed{
L\ge \left\lceil \sigma\log_2 3\right\rceil.
}
\]

Since \(\log_2 3\) is irrational and \(\sigma>0\),

\[
\sigma\log_2 3\notin\mathbb Z.
\]

Thus even the sharp case

\[
L=\left\lceil \sigma\log_2 3\right\rceil
\]

implies the strict inequality

\[
L>\sigma\log_2 3.
\]

Therefore margin-zero rows are not exceptional failures; they are valid Beatty
boundary cases.

Updated proof target:

```text
L2-F27A.2c — Large-Row Beatty Denominator Bound

In the theorem-facing reflected L2 regime n > 10^22, with p in [2,s_h] and
p != s_h, write

    R^Delta_{s_h->p} = 3^U / 2^L,
    sigma = U - Delta.

Then

    L >= ceil(sigma log_2 3).

Since log_2 3 is irrational and sigma > 0,

    L > sigma log_2 3.

Consequently

    R^Delta_{s_h->p} < 3^Delta.
```

Candidate structural sublemma:

```text
L2-F27A.2d — Local Extremal Beatty Block

Among large-row reflected nonseam on-arc complementary blocks with fixed surplus

    sigma = U - Delta,

the minimal possible binary length L is

    ceil(sigma log_2 3).

The sharp boundary is realized by a local extremal block family containing the
constant s_h-window

    11011010110110110.

Therefore every large-row reflected complementary arc satisfies

    L >= ceil(sigma log_2 3).
```

Proof-facing chain:

```text
large-row placement
    => reflected complementary arc is a legal/mechanical block
    => L >= ceil((U-Delta) log_2 3)
    => R^Delta_{s_h->p} < 3^Delta
    => A_Delta < Q_h
    => A_Delta < B_h.
```

Next Codex task:

```text
For margin-zero rows only, compute the exact local/combinatorial structure of
the complementary arc s_h->p.

Filter:
    n >= 1577
    margin = 0
    Delta = 1

For each row return:
    n, u, h, p, s_h
    U, L, sigma
    full local_s_h_window
    local_p_window
    arc word from s_h to p, if not too long
    prefix/suffix of arc word, length 50 each
    positions of 1s in the first 200 symbols from s_h
    gaps between 1s along the complementary arc
    whether the arc word is a factor of a lower/upper mechanical word
        with slope approximately log_3 2 or 1/log_2 3
    compare L to ceil(sigma log_2 3)

Also compute whether the fixed window

    11011010110110110

is unique among all margin-zero rows, and whether it also appears in margin-one
rows.
```