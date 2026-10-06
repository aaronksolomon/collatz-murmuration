# Rho Local Ladder Proof Work

Date: 2026-05-26

This note extracts the local-ladder proof search from
`rho-dyadic-affine-cascade.md`.  The dyadic cascade remains the provenance for
the shifted-rho recursion; this file is the working proof surface for the
gap-necklace ascent theorem.

## Problem

Fix a row with $u$ one bits and $z=n-u$ zero gaps.  Encode a cyclic parity word
by a cyclic gap vector

```math
g=(g_0,\ldots,g_{u-1}),\qquad g_i\ge0,\qquad \sum_i g_i=z.
```

For a rooted gap vector define

```math
\Phi(g)
=
\sum_{t=0}^{u-1}
2^{t+\sum_{h=0}^{t-1}g_h}3^{u-1-t}.
```

For the necklace define

```math
F_i(g)=\Phi(g_i,g_{i+1},\ldots,g_{i-1}),
\qquad
R(g)=\min_i F_i(g).
```

The local ladder conjecture is:

```math
g\text{ nonbalanced}
\quad\Longrightarrow\quad
\exists\text{ adjacent unit transfer }\tau
\text{ with }
R(\tau g)>R(g).
```

The expected unique local endpoint is the balanced mechanical / Christoffel
gap necklace.

## Imported Rooted Setup

This section holds the local-ladder material split out from
`rho-dyadic-affine-cascade.md`.

For a rooted word, an adjacent `01 -> 10` swap at positions $i,i+1$ changes the
rooted numerator by

```math
\rho(\cdots 10\cdots)-\rho(\cdots 01\cdots)
=-2^i3^r,
```

where $r$ is the number of one bits strictly to the right of the swapped block.
Thus moving a one bit left across a zero strictly decreases rooted $\rho$;
moving a one bit right strictly increases rooted $\rho$.

For leading-one words in a fixed row $(n,u)$, the rooted numerator extrema are

```math
\rho_{\min}(n,u)=3^u-2^u,
```

attained by

```text
1^u0^{n-u},
```

and

```math
\rho_{\max}(n,u)
=3^{u-1}+2^{n-u+1}(3^{u-1}-2^{u-1}),
```

attained by

```text
1\,0^{n-u}1^{u-1}.
```

For cycle coordinates, the relevant object is the rotation vector

```math
\rho_\bullet(b)
=
\bigl(\rho_0(b),\ldots,\rho_{n-1}(b)\bigr),
```

and the cyclic height statistic

```math
\rho_{\min}(b)=\min_s\rho_s(b).
```

For local swaps, all non-crossing roots obey the rooted adjacent-swap rule.
There is exactly one exceptional root where the swapped adjacent pair crosses
the root boundary.  This is the root-switch source and the reason rooted
monotonicity does not immediately prove cyclic local ascent.

The full $\rho$ vector has a cheap rotation recurrence.  Let
$R=\rho(b_0,\ldots,b_{n-1})$ and $u=\sum_i b_i$.  If the first bit is zero,

```math
\rho(b_1,\ldots,b_{n-1},b_0)=\frac{R}{2}.
```

If the first bit is one,

```math
\rho(b_1,\ldots,b_{n-1},b_0)
=
\frac32\bigl(R-3^{u-1}\bigr)+2^{n-1}.
```

This recurrence is the computational bridge from rooted monotonicity to the
gap-necklace local-ladder conjecture below.

## Proven Endpoint Context

The fixed-row global endpoint has a separate centered-walk proof.  Define

```math
S_0=0,\qquad
S_{k+1}=S_k+g_k-\frac{z}{u}.
```

Choosing a root $r$ with $S_r=\max S$ gives

```math
\sum_{h=0}^{t-1}g_{r+h}\le \left\lfloor\frac{tz}{u}\right\rfloor
```

for every $1\le t<u$.  Since $\Phi$ is increasing in every prefix sum,

```math
R(g)
\le
H(u,z)
=
\sum_{t=0}^{u-1}
2^{t+\lfloor tz/u\rfloor}3^{u-1-t}.
```

The lower mechanical gap word attains equality.  This proves the global
fixed-row high endpoint, but it does not prove the local adjacent-transfer
ascent.

## Oriented Transfer Lemma

Let

```math
B=3^{u-1},\qquad A_i(g)=F_i(g)-B.
```

If $g_q>0$ and one transfers a unit from $g_q$ to the previous gap $g_{q-1}$,
then the rooted values change as follows:

```math
F_q(g')=B+\frac{F_q(g)-B}{2},
```

while every $F_i(g')$ with $i\ne q$ strictly increases.

Therefore this oriented move strictly increases $R(g)$ if and only if

```math
F_q(g)>2R(g)-B,
```

equivalently

```math
A_q(g)>2\min_i A_i(g).
```

Thus the local ladder conjecture reduces to the slack-existence lemma:

```math
g\text{ nonbalanced}
\quad\Longrightarrow\quad
\exists q\text{ with }g_q>0
\text{ and }A_q(g)>2\min_i A_i(g).
```

This avoids the earlier arbitrary-transfer root-switch problem: only the
chosen root can decrease.

For the centered-walk witnesses used below, admissibility is automatic in
nontrivial rows.  If $z>0$ and $q\in\arg\min S$, then
$S_{q+1}\ge S_q$, so

```math
g_q-\frac{z}{u}\ge0.
```

Since $g_q$ is an integer and $z/u>0$, this gives $g_q>0$.  The transfer from
$g_q$ to $g_{q-1}$ is therefore legal.  Degenerate rows with $z=0$ are already
balanced and do not enter the local-ascent problem.

## Adjacent-Root Recurrence

The rooted values satisfy

```math
3F_i(g)-2^{g_i+1}F_{i+1}(g)=3^u-2^{u+z}.
```

Equivalently, with $D=2^{u+z}-3^u$,

```math
2^{g_i+1}F_{i+1}(g)=3F_i(g)+D.
```

A possible contrapositive proof target is:

```math
\left(
A_q(g)\le2\min_i A_i(g)
\text{ for every }q\text{ with }g_q>0
\right)
\quad\Longrightarrow\quad
g\text{ is cyclically balanced}.
```

This recurrence may be useful for propagating low-slack inequalities around
the cycle.

## Centered-Walk Slack Target

The strongest current proof target is centered-walk separation.  Choose

```math
q\in\arg\min S,\qquad r\in\arg\max S.
```

Then for every $1\le t<u$,

```math
\sum_{h=0}^{t-1}g_{q+h}
=\frac{tz}{u}+S_{q+t}-S_q
\ge \frac{tz}{u},
```

and

```math
\sum_{h=0}^{t-1}g_{r+h}
=\frac{tz}{u}+S_{r+t}-S_r
\le \frac{tz}{u}.
```

By integrality,

```math
P_q(t)\ge\left\lceil\frac{tz}{u}\right\rceil,
\qquad
P_r(t)\le\left\lfloor\frac{tz}{u}\right\rfloor.
```

The strengthened centered-walk separation should be read existentially, or
with optimized plateau choices.  The strongest useful form is:

```math
g\text{ nonbalanced}
\quad\Longrightarrow\quad
\exists q\in\arg\min S,\ \exists r\in\arg\max S
\text{ such that }
A_q(g)>2A_r(g).
```

Since $\min_i A_i(g)\le A_r(g)$, this implies the oriented-transfer slack
condition.

When $\arg\min S$ or $\arg\max S$ has several points, arbitrary choices can
fail even when another extremal pair succeeds.  A useful tie-breaking is

```math
q\in\arg\max_{i:S_i=\min S} A_i,
\qquad
r\in\arg\min_{i:S_i=\max S} A_i.
```

For example, in row $(u,z)=(6,6)$ with

```text
g=(0,1,1,2,1,1),
```

some extremal pairs have $A_q/A_r<2$, while another extremal pair has
$A_q/A_r>2$.  Any proof of the strengthened centered-walk separation must use
an existence statement or this optimized plateau choice.

## Primitive Rows

If $\gcd(u,z)=1$, then $tz/u$ is nonintegral for every $1\le t<u$, hence

```math
\left\lceil\frac{tz}{u}\right\rceil
=
\left\lfloor\frac{tz}{u}\right\rfloor+1.
```

Thus every nonconstant term of $A_q$ is at least twice the corresponding term
of $A_r$, so

```math
A_q\ge2A_r.
```

Equality forces all $q$-root prefix sums to equal the upper mechanical envelope
and all $r$-root prefix sums to equal the lower mechanical envelope.  By the
standard finite balanced-word characterization, this is exactly the balanced
mechanical necklace.

Therefore, in primitive rows:

```math
g\text{ nonbalanced}
\quad\Longrightarrow\quad
A_q>2A_r\ge2\min_i A_i,
```

and the oriented transfer from $g_q$ to $g_{q-1}$ strictly increases $R(g)$.

## Nonprimitive Obstruction

The remaining problem is when $d=\gcd(u,z)>1$.  For lengths

```math
t=mU,\qquad U=\frac{u}{d},\qquad Z=\frac{z}{d},
```

the number $tz/u$ is an integer, so

```math
\left\lceil\frac{tz}{u}\right\rceil
=
\left\lfloor\frac{tz}{u}\right\rfloor.
```

At these resonant lengths, the centered-walk comparison does not automatically
double the corresponding terms.  This is meaningful, not coincidental: those
lengths are exactly the period-scale lengths of the repeated mechanical
quotient row.  A nonprimitive balanced necklace is a repetition of a primitive
balanced quotient, and the integer lengths are where that quotient structure
can hide equality.

An early sufficient framing was: surplus on nonresonant terms should compensate
for resonant losses.  This is too narrow as a theorem statement because the
all-resonant case $U=1$ has no nonresonant terms.  The correct object is the
full $\Delta$ profile, where losses are exactly the zero returns and surplus
is any $\Delta_t\ge2$, resonant or not.  Exact checks support the stronger
inequality

```math
A_{\min S}>2A_{\max S}
```

for nonbalanced nonprimitive rows, but this is not yet proved.

A useful exact expansion isolates the obstruction.  For a chosen extremal pair
$q\in\arg\min S$, $r\in\arg\max S$, define

```math
\Delta_t=P_q(t)-P_r(t).
```

Then

```math
A_q-2A_r
=
\sum_{t=1}^{u-1}
2^t3^{u-1-t}2^{P_r(t)}
\left(2^{\Delta_t}-2\right).
```

The centered-walk identities give

```math
\Delta_t=(S_{q+t}-S_q)+(S_r-S_{r+t})\ge0.
```

For nonresonant $t$, integrality forces $\Delta_t\ge1$, so the corresponding
summand is nonnegative.  It is strictly positive exactly when
$\Delta_t\ge2$.  At resonant lengths $t=mU$, a negative term can occur only
when $\Delta_t=0$.

This negative case is rigid.  Since both summands in

```math
\Delta_t=(S_{q+t}-S_q)+(S_r-S_{r+t})
```

are nonnegative, $\Delta_t=0$ means

```math
S_{q+t}=S_q,\qquad S_{r+t}=S_r.
```

Thus a resonant loss occurs only when both the minimum and maximum centered
levels recur after an exact quotient-block length.  The nonresonant part gives
a useful sufficient lower bound:

```math
\sum_{t:\,U\nmid t}
2^t3^{u-1-t}2^{P_r(t)}
\left(2^{\Delta_t}-2\right)
>
\sum_{m=1}^{d-1}
2^{mU}3^{u-1-mU}2^{P_r(mU)}
\left(2-2^{\Delta_{mU}}\right)_+.
```

but this inequality is not the final proof target in all-resonant or
resonant-surplus cases.  The final target is the full weighted profile
$\sum_t W_t(2^{\Delta_t}-2)>0$.

Reviewer suggestions converged on two likely proof routes:

- **Equality rigidity.**  Show that if the nonresonant surplus does not beat
  the resonant losses, then almost every nonresonant envelope comparison must
  be tight.  Tightness across residues modulo $U$ should force each
  quotient-length block to be mechanically balanced.  The remaining resonant
  equalities then force the block-sum necklace to be balanced, hence the whole
  gap necklace is balanced.
- **Pairing / excursion charging.**  Pair each resonant loss at $mU$ with the
  nearby nonresonant lengths $mU+s$, $1\le s<U$.  Since $\gcd(U,Z)=1$, these
  neighboring lengths recover the primitive ceiling/floor gap.  A local
  inequality over each quotient excursion would imply the global sum.
- **Extremal plateau choice.**  If $\arg\min S$ or $\arg\max S$ has several
  points, choose

```math
q\in\arg\max_{i:S_i=\min S} A_i,
\qquad
r\in\arg\min_{i:S_i=\max S} A_i.
```

  This choice should minimize resonant damage.  A contradiction proof can then
  assume even this best extremal pair fails, forcing equality across all
  plateau choices.
- **Period-lift lemma.**  First prove the exact repeated case $g=h^d$.
  Resonant terms then contribute a common rooted offset, while nonresonant
  terms are repeated primitive contributions.  The only expected failure is the
  excluded case where $h$ is primitive balanced and $g$ is therefore balanced.

The most dangerous possible counterexamples should be near resonant lifts of a
primitive balanced quotient word: internally balanced quotient blocks with one
or two transfers between blocks.  An especially sharp test family is a
concatenation of length-$U$ balanced blocks of mass $Z$ in different cyclic
phases.  These phase-shifted quotient blocks preserve many resonant equalities
while potentially breaking global balance.  Random lumpy compositions are
unlikely to be sharp because they create large nonresonant surplus.

There is also a possible direct route that avoids the stronger centered-walk
comparison.  The local ladder only needs

```math
\exists q\text{ with }g_q>0\text{ and }A_q>2\min_i A_i.
```

Thus one can try the contrapositive recurrence squeeze:

```math
\left(
A_q\le2\min_i A_i
\text{ for every }q\text{ with }g_q>0
\right)
\quad\Longrightarrow\quad
g\text{ is balanced}.
```

The adjacent-root recurrence

```math
2^{g_i+1}F_{i+1}=3F_i+D
```

may propagate this narrow-band condition around large local imbalances.  This
route is weaker than the centered-walk theorem and should remain a parallel
backup if the weighted excursion proof becomes too rigid.

## Evidence

Current exact checks support:

- the oriented-transfer lemma;
- the slack condition $A_q>2\min_i A_i$ for some positive gap root;
- the centered-walk witness choice with $q\in\arg\min S$;
- the stronger $A_{\min S}>2A_{\max S}$ comparison across tested primitive and
  nonprimitive rows.

Rows checked include:

```text
(6,6), (7,5), (8,6), (9,6), (9,7), (10,8),
(11,7), (12,5), (12,6), (12,8), (13,8)
```

Single-defect tests near mechanical necklaces at larger lengths also support
the same picture, with ratios approaching but staying above the required
threshold.

## Next Proof Targets

Reviewer input converged on equality rigidity before global charging.  The
next proof should work with the full difference profile

```math
\Delta_t=P_q(t)-P_r(t)
=(S_{q+t}-S_q)+(S_r-S_{r+t})\ge0.
```

The target inequality is

```math
A_q-2A_r
=
\sum_{t=1}^{u-1}
W_t(2^{\Delta_t}-2)>0,
\qquad
W_t=2^t3^{u-1-t}2^{P_r(t)}.
```

Losses occur only where $\Delta_t=0$, neutral terms where $\Delta_t=1$, and
surplus where $\Delta_t\ge2$.  Resonant lengths are the only automatic source
of $\Delta_t=0$, but the all-resonant case $U=1$ shows that a proof cannot rely
only on nonresonant lengths paying resonant losses; positive resonant terms
with $\Delta_t\ge2$ may also matter.

Two rigidity facts are now available.

**Zero-return structural lemma.**  If $\Delta_t\le1$ for every $1\le t<u$,
then $g$ is cyclically balanced.  The proof is recorded below.

**Tight-corridor lemma.**  If a resonant loss occurs at $mU$ and
$\Delta_{mU+s}=1$ for every $1\le s<U$, then the quotient corridor after
$q+mU$ is upper mechanical and the quotient corridor after $r+mU$ is lower
mechanical:

```math
P_q(mU+s)=mZ+\left\lceil\frac{sZ}{U}\right\rceil,
\qquad
P_r(mU+s)=mZ+\left\lfloor\frac{sZ}{U}\right\rfloor.
```

Indeed, $\Delta_{mU}=0$ and the centered-walk bounds force
$P_q(mU)=P_r(mU)=mZ$.  For $1\le s<U$, coprimality
$\gcd(U,Z)=1$ makes $sZ/U$ nonintegral, so

```math
P_q(mU+s)\ge mZ+\left\lceil\frac{sZ}{U}\right\rceil,
\qquad
P_r(mU+s)\le mZ+\left\lfloor\frac{sZ}{U}\right\rfloor,
```

and the assumption $\Delta_{mU+s}=1$ forces equality in both bounds.

The zero positions are therefore localized and rigid:

- $\Delta_t=0$ can occur only when $U\mid t$.
- At such a length, both extremal levels recur:
  $S_{q+t}=S_q$ and $S_{r+t}=S_r$.
- If no immediate surplus appears in the following quotient corridor, then
  that corridor is forced to be exactly mechanical from both roots.

This is the useful interpretation of a minimal bad profile.  It must be a
chain of resonant returns between the same minimum and maximum levels, with
long neutral mechanical corridors and sparse surplus defects.  The only
remaining question is weighted: can the sparse surplus defects ever be light
enough to fail to pay the resonant zero losses?  Computation says no, and the
examples suggest that any tight failure attempt becomes increasingly periodic.

The remaining proof agenda is now narrower:

1. **Minimal bad profile reduction.**  The zero-free case is settled by the
   lemma below.  A hypothetical failure must contain at least one zero-return
   loss and at least one surplus term, and must satisfy the weighted
   cancellation inequality

```math
\sum_{\Delta_t\ge2}W_t(2^{\Delta_t}-2)
\le
\sum_{\Delta_t=0}W_t.
```

2. **Zero-return chain charging.**  Consecutive zero returns split the
   comparison into exact-average excursions.  Prove a global chain inequality,
   not a per-zero or per-corridor inequality: either the aggregate
   $\Delta_t\ge2$ surplus pays the zero losses, or the chain is a primitive
   mechanical equality interval.
3. **Phase rigidity.**  If every quotient corridor forced by the previous
   lemma is mechanical and resonant equalities persist, prove the block phases
   must align.  Then $g$ is a repeated primitive balanced quotient word, hence
   balanced.
4. **Resonant charging after rigidity.**  Only after equality cases are
   classified, prove a local weighted inequality charging any remaining
   resonant loss to nearby $\Delta_t\ge2$ surplus.  The explicit weight ratio

```math
\frac{W_{t+1}}{W_t}=\frac{2}{3}2^{g_{r+t}}
```

   is the likely local control.
5. **Period-lift sanity lemma.**  Prove the exact repeated case $g=h^d$ as a
   base check: primitive balanced $h$ gives the excluded balanced lift, while
   primitive nonbalanced $h$ should carry primitive strict surplus into the
   lift.

Stress tests should focus on:

- all-resonant rows $U=1$, such as alternating `(0,2)^k` and one-defect
  variants;
- repeated near-worst patterns such as `(0,0,1,1)^k`;
- phase-shifted primitive balanced quotient blocks;
- single-transfer perturbations of repeated balanced quotient words.

The first targeted phase-shift enumeration found no counterexample.  Worst
phase-shifted balanced-block families had $A_q/A_r$ just above `2`, confirming
that they are sharp tests rather than random lumpy compositions:

```text
U=3, Z=2, d=3: worst ratio about 2.204
U=5, Z=3, d=3: worst ratio about 2.107
U=5, Z=2, d=4: worst ratio about 2.084
U=7, Z=4, d=3: worst ratio about 2.069
U=8, Z=5, d=3: worst ratio about 2.068
```

An exact check on rows

```text
(6,6), (8,6), (10,8), (12,6), (12,8), (13,8)
```

found no nonbalanced case with a failing extremal pair whose whole
$\Delta$-profile stayed in `{0,1}`.  This supports the structural lemma:

```math
\Delta_t\in\{0,1\}\text{ for all }t
\quad\Longrightarrow\quad
g\text{ is balanced}
```

or at least the weaker form needed after best extremal-pair tie breaking.

This structural lemma now has a short centered-walk proof.  Suppose
$q\in\arg\min S$, $r\in\arg\max S$, and $\Delta_t\le1$ for every
$1\le t<u$.  Normalize $\min S=0$ and write $H=\max S$.  Put
$a=r-q\pmod u$.  Since $t$ ranges over `1` through `u-1`, the indices
$k=q+t$ range over all $k\ne q$.  The inequality

```math
\Delta_t
=S_{q+t}-S_q+S_r-S_{r+t}
=S_k+H-S_{k+a}
\le1
```

therefore gives

```math
S_{k+a}\ge S_k+H-1
\qquad(k\ne q).
```

Iterating around any cycle of the shift $k\mapsto k+a$ shows first that
$H\le1$.  If $H=1$, then the same inequality says
$S_{k+a}\ge S_k$ for every $k\ne q$.  On the shift orbit containing $q$, the
edge out of $q$ is the only edge not constrained, but the final constrained
edge back into $q$ would require the previous value to be at most $S_q=0$.
Since the orbit also contains $r=q+a$ with value $H=1$, this is impossible.
Thus $H<1$.

For any fixed interval length $t$,

```math
P_i(t)-\frac{tz}{u}=S_{i+t}-S_i.
```

All such centered interval sums lie in an interval of width at most
$2H<2$.  Their pairwise differences are integers, so every same-length cyclic
interval-sum spread is at most `1`.  Hence $g$ is cyclically balanced.

Consequently, every nonbalanced necklace and every extremal pair must have at
least one surplus length with $\Delta_t\ge2$.  The remaining weighted problem
is to prove that these surplus lengths dominate any zero-return losses unless
the equality-rigidity mechanism forces the balanced case.

This gives the first useful minimal-bad-profile reduction.

**Zero-free profile lemma.**  Fix any extremal pair $q\in\arg\min S$,
$r\in\arg\max S$.  If $\Delta_t\ge1$ for every $1\le t<u$ and $g$ is
nonbalanced, then

```math
A_q-2A_r>0.
```

Indeed, every term in

```math
A_q-2A_r
=
\sum_{t=1}^{u-1}
W_t(2^{\Delta_t}-2)
```

is nonnegative when $\Delta_t\ge1$.  If all terms were neutral, then
$\Delta_t=1$ for every $t$, and the zero-return structural lemma would force
$g$ to be balanced.  Therefore a nonbalanced zero-free profile has at least one
$\Delta_t\ge2$, hence at least one strictly positive term.

Thus any genuine counterexample to the optimized centered-walk slack theorem
must have both:

```math
\exists t_0:\Delta_{t_0}=0,
\qquad
\exists t_1:\Delta_{t_1}\ge2.
```

Equivalently, a minimal bad profile is not merely "nearly balanced"; it is a
weighted cancellation problem between zero-return losses and sparse surplus.
The failure inequality would have to be

```math
\sum_{t:\Delta_t\ge2} W_t(2^{\Delta_t}-2)
\le
\sum_{t:\Delta_t=0} W_t.
```

Large surplus values $\Delta_t\ge3$ are expensive in this inequality, so the
sharp profiles should have mostly $\Delta_t=1$, some $\Delta_t=0$, and only
small $\Delta_t=2$ surplus, placed where the weights are least favorable.

Recent exact enumeration supports this compression picture.  Among the
closest-to-failure profiles in selected rows, zero-free examples are always
settled by the lemma above and often have exactly one $\Delta=2$ term:

```text
(8,6):  g=(0,1,1,0,1,1,1,1)
        Delta histogram {1: 6, 2: 1}, ratio 2.201
(10,8): g=(0,1,1,1,0,1,1,1,1,1)
        Delta histogram {1: 8, 2: 1}, ratio 2.146
(15,9): g=(0,1,0,1,0,1,1,0,1,1,0,1,0,1,1)
        Delta histogram {1: 13, 2: 1}, ratio 2.102
```

The true hard examples all contain zero returns.  The recurring sharp pattern
is a periodic or near-periodic zero/surplus chain:

```text
(6,6):  g=(0,2,0,2,0,2)
        Delta histogram {0: 2, 2: 3}, ratio 2.335
(12,6): g=(0,0,1,1,0,0,1,1,0,0,1,1)
        Delta histogram {0: 2, 1: 6, 2: 3}, ratio 2.132
(16,8): g=(0,0,1,1,0,0,1,1,0,0,1,1,0,0,1,1)
        Delta histogram {0: 3, 1: 8, 2: 4}, ratio 2.099
```

So the next target can be narrowed: prove a zero-return chain inequality, and
only then handle phase rigidity/equality cases.  No-zero minimal bad profiles
are eliminated.

The all-resonant alternating family gives a useful calibration.  For mean
$Z=z/u$ and gap pattern `(0, 2Z)^k`, every length is resonant, and the
$\Delta$-profile alternates between zero returns and large surplus:

```text
Z=1: Delta counts {0: k-1, 2: k}; A_q/A_r tends toward about 2.20
Z=2: Delta counts {0: k-1, 4: k}; A_q/A_r tends toward 7
Z=3: Delta counts {0: k-1, 6: k}; A_q/A_r tends toward about 26.2
Z=4: Delta counts {0: k-1, 8: k}; A_q/A_r tends toward 103
```

Thus even without nonresonant terms, recurring zero losses can be paid by
surplus terms inside the same resonant excursion.  This reinforces that the
next lemma should be an excursion inequality for the whole $\Delta$ profile,
not only a nonresonant charging argument.

## Route A Per-Block Failure and Updated Agenda (2026-06-23)

External review (GPT-5.5, 2026-06-23) found a concrete counterexample to the
per-excursion $E_m\ge0$ claim, sharpened the failure mechanism, and proposed
a replacement.

### Counterexample at $(U,Z,d)=(3,2,4)$

Take $u=12$, $z=8$, $\lambda_0=32/27>1$, and gap word

```text
g = (0,1,1, 0,1,1, 1,1,0, 1,1,0).
```

Centered walk (scaled by 3): $3S=(0,-2,-1,0,-2,-1,0,1,2,0,1,2,0)$.  Minima
at indices $1,4$; maxima at indices $8,11$.  Tie-breaking gives $q=1$
(higher $A$), $r=8$ (lower $A$).

$\Delta$-profile: $1,1,0,1,2,2,2,2,2,2,1$ (for $t=1,\ldots,11$).

Zero return at $t=3=U$.  Block $m=1$ covers $t=3,4,5$:

```math
E_1=-2W_3+0\cdot W_4+2W_5
=-2\cdot2^5 3^8+2\cdot2^7 3^6
=2^6 3^6(4-9)
=-320\cdot3^6<0.
```

The block has a zero return at $t=3$ **and** an internal surplus $\Delta_5=2$,
yet still fails.  The weight ratio $W_5/W_3=(2/3)^2=4/9<1$: the surplus lands
at too-low weight to cover the loss.

The positive-row condition $\lambda_0>1$ controls only the full-block product
$(2/3)^U 2^Z=\lambda_0$, not partial products $(2/3)^s 2^{p_s}$ inside a block.
That is the fundamental gap in Route A.

### What survives: per-block claim is dead, global claim stands

Route A as stated (per-block $E_m\ge0$) is false.  The global sum
$A_q-2A_r=\sum_m E_m$ appears correct across all tested rows; no
counterexample to the full slack-existence lemma has been found.

### Normalized deficit ledger

Normalize each zero-return block by $W_{mU}$.  For $\Delta_{mU}=0$ define the
relative block weight

```math
R_{m,s}
=
\frac{W_{mU+s}}{W_{mU}}
=
\left(\frac{2}{3}\right)^s 2^{P_r(mU+s)-P_r(mU)},
```

and the normalized block charge

```math
\frac{E_m}{W_{mU}}
=
-2+\sum_{s=1}^{U-1}R_{m,s}(2^{\Delta_{mU+s}}-2).
```

The unpaid deficit from block $m$ is

```math
\mathcal{D}_m
=
\left[
2
-\sum_{s=1}^{U-1}R_{m,s}(2^{\Delta_{mU+s}}-2)
\right]_+.
```

### Repayment lemma: status and corrected picture (2026-06-23)

External review (GPT-5.5, Move 1, 2026-06-23) identified two problems with the
repayment lemma as stated.

**Problem 1 — "bounded" is under-specified.**  The window $L$ may be as large
as $d$; the statement is then effectively global.  The probe confirms this:
for the $U=1$ family the max window grows as $d-3$ (tested up to $d=9$).  For
$U\ge2$ the window is 1 (tested through $u+z=22$), but this is empirical and
not yet proved.

**Problem 2 — $r$-corridor deficit alone does not force $\Delta\ge2$.**  Even
if a later block has $H_{m'}>Z$ (above quota), the $q$-corridor may also be
high.  Then $\Delta_{mU+s}$ stays at 1, contributing nothing.  A proof
requires a coupled two-corridor invariant, not merely an $r$-side argument.

**Correction to initial repayment hypothesis:**  The write-up above incorrectly
assumed the forcing mechanism was $r$-corridor deficit propagation.  The
probe shows zero-return blocks do satisfy $P_r(mU)=mZ$ (exact quota at the
start of the block, since $\Delta_{mU}=0$ forces both corridors to $mZ$), but
$p_U=P_r(mU+U)-mZ$ can be $<Z$ (the block ends below quota).  This creates a
small carried $r$-deficit to the next block.  However, that deficit does not by
itself force $\Delta\ge2$ in the next block without information about the
$q$-corridor.

### Formula N: clean negative-block characterization

Write $\beta=\log_2(3/2)\approx0.585$.  The normalized block charge satisfies
$e_m<0$ iff

```math
\sum_{s=1}^{U-1}
2^{p_s-\beta s}(2^{\delta_s-1}-1)
<1.
\tag{N}
```

A site $s$ is "cheap" (allows a single $\Delta=2$ at negative net cost) iff
$a_s=(2/3)^s2^{p_s}<1$, i.e., $p_s<\beta s$, i.e., $p_s\le\lfloor s\beta\rfloor$.

Sites with $p_s\ge\lceil s\beta\rceil$ each contribute $\ge1$ even for a single
$\Delta=2$.  Negative blocks require all surplus to land in cheap sites or
multiple neutral ($\delta_s=1$) sites to keep the budget below 1.

Note on $\delta$-dynamics: the inner profile $\delta_s=\Delta_{mU+s}$ is not
free — it satisfies $\delta_{s+1}-\delta_s\in\{-1,0,1\}$ (since each $g_i
\in\mathbb Z_{\ge0}$).  Imposing this constraint eliminates artificial tuples
such as the all-ones profile; in a zero-return block with $\Delta_{mU}=0$ and
$\Delta_{mU+U}=0$ the inner values must rise and then fall, so they are not
all 1.

### Approaches that can close the global inequality

Both reviewers converge on two paths:

**Path A: First-hitting pairing.**  For each zero-return position $mU$, define
the first-hitting surplus time $\tau(m)=\min\{t>mU:\Delta_t\ge2\}$.  Show the
weight ratio

```math
\frac{W_{\tau(m)}(2^{\Delta_{\tau(m)}}-2)}{2W_{mU}}
\ge1,
```

making the pairing injective with weight dominance.  The weight ratio is
$(2/3)^{\tau(m)-mU}\cdot2^{P_r(\tau(m))-P_r(mU)}\cdot(2^{\Delta_{\tau(m)}}-2)/2$.
This couples both corridors.

**Path B: Summation-by-parts global identity.**  Rewrite $\sum_m E_m$ in terms
of $\Delta$-increments to obtain a global nonneg decomposition

```math
\sum_m E_m
=
\mathcal D_{\mathrm{global}}(g)
+\sum_m\mathcal D_m,
\qquad
\mathcal D_{\mathrm{global}},\mathcal D_m\ge0,
```

with equality only for the balanced necklace.  The tight-corridor lemma and
the zero-free profile lemma give the equality structure.

### Updated proof agenda

1. **Computational probe** — done.  All tested rows confirm global positivity;
   repayment window is 1 for $U\ge2$ cases tested, grows as $d-3$ for $U=1$.

2. **Formula N + $\delta$-dynamics audit.**  For fixed small $(U,Z)$, enumerate
   admissible $(p_s,\delta_s)$ profiles incorporating the integrality constraint
   $\delta_{s+1}-\delta_s\in\{-1,0,1\}$ and zero-return-block boundary
   conditions.  Check which negative blocks survive.  This also resolves
   whether all-ones $\delta$-tuples are globally possible.

3. **First-hitting pairing** (Path A).  Attempt to prove the weight-ratio
   lower bound for each zero-return position.  The hard case is when $\tau(m)$
   is far from $mU$ and $P_r$ is below quota throughout the interval.

4. **Summation-by-parts identity** (Path B).  Try Abel summation or a
   telescoping rewrite on $\sum_t W_t(2^{\Delta_t}-2)$ using
   $\Delta_{t+1}-\Delta_t=a_t-b_t$ where $a_t,b_t\in\{0,1\}$ are the per-step
   increments.  Goal: a global defect formula whose zero set is exactly the
   balanced necklace.

5. **Phase rigidity** (unchanged from previous agenda item 3).

6. **Period-lift sanity** (unchanged from previous agenda item 5).

A too-local version of this charging is false.  Splitting the contribution at
consecutive zero returns of $\Delta_t$ can produce negative pieces even when
the full sum is positive.  For example, in the all-resonant row with

```text
g=(0,2,0,2,0,2)
```

one best extremal pair has contribution sequence

```text
t:        1    2     3    4     5
Delta:    2    0     2    0     2
contrib: 324 -432  576 -768  1024
partial: 324 -108  468 -300   724
```

The zero losses are not paid by the immediately preceding local piece; they
are paid by the aggregate drift of the whole excursion profile.  Therefore the
next weighted lemma should be global over a zero-return chain, or should group
several neighboring excursions at once.  A per-zero or per-corridor inequality
would be too strong without additional hypotheses.

The next formal target is therefore:

**Zero-return chain lemma candidate.**  Extend the profile by
$\Delta_0=\Delta_u=0$.  Let

```math
0=t_0<t_1<\cdots<t_\ell=u
```

be the complete list of zero returns.  If $g$ is nonbalanced and
$q,r$ are plateau-optimized extremal roots, then the full chain contribution

```math
\sum_{j=0}^{\ell-1}
\sum_{t=t_j+1}^{t_{j+1}-1}
W_t(2^{\Delta_t}-2)
-
\sum_{j=1}^{\ell-1}W_{t_j}
```

is positive.  If equality can occur in the relaxed inequality, then every
open interval between zero returns is a tight mechanical corridor and the
resonant return phases align, forcing $g$ to be cyclically balanced.

This formulation matches the evidence better than local charging: the zero
returns are treated as one coupled chain, while equality is routed into phase
rigidity instead of requiring every individual loss to be paid nearby.

## Closure Attempt and Remaining Crux

The minimal-bad-profile reduction closes all profiles without zero returns,
but it does not by itself close the zero-return case.  The tempting local
closure would be:

> between consecutive zero returns, the positive interior contribution pays
> the terminal zero loss.

This is false.  A small exact example is row $(u,z)=(6,6)$ with

```text
g=(0,1,1,2,0,2), q=1, r=4.
```

For this extremal pair,

```text
t:        1    2    3    4    5
Delta:    1    0    2    1    2
contrib:  0  -432  576    0 1024
```

The first zero return at $t=2$ has only a neutral predecessor in its local
zero interval, so the loss is paid by later surplus.  This confirms that any
valid proof must be cyclic/global over the whole zero-return chain.

What is now proved:

1. Primitive rows are closed by termwise ceiling/floor separation.
2. In every row, the oriented-transfer reduction is exact.
3. The centered-walk comparison reduces the nonprimitive obstruction to
   proving

```math
\sum_{t=1}^{u-1}W_t(2^{\Delta_t}-2)>0.
```

4. If $\Delta_t\le1$ for all $t$, then $g$ is balanced.
5. If $\Delta_t\ge1$ for all $t$ and $g$ is nonbalanced, then the weighted
   sum is strictly positive.

Thus the only unclosed case is precise:

```math
\Delta_t=0\text{ at one or more resonant lengths,}
\qquad
\Delta_s\ge2\text{ at one or more other lengths.}
```

The needed final lemma is the zero-return chain lemma above.  A proof should
not try to charge each zero locally.  The viable route is:

1. Shift the extremal pair to each zero return.  Since $\Delta_a=0$ implies
   $q+a$ is again a minimum-level root and $r+a$ is again a maximum-level root,
   plateau optimization gives

```math
A_q\ge A_{q+a},\qquad A_r\le A_{r+a}.
```

   Therefore a hypothetical failure propagates to every zero-return shift:

```math
A_{q+a}-2A_{r+a}\le A_q-2A_r\le0.
```

2. Sum or average these propagated failure inequalities over the complete
   zero-return set.  This should make late surplus that pays earlier losses
   visible, avoiding the false local interval claim.
3. The only way the averaged inequality can avoid a strictly positive surplus
   term is for every shifted zero interval to be tight.  By the tight-corridor
   lemma, all quotient corridors are mechanical.
4. Mechanical corridors plus repeated resonant returns force phase alignment.
   Then $g$ is a repeated primitive mechanical quotient word, hence cyclically
   balanced, contradicting the nonbalanced hypothesis.

This is now the single remaining technical point.  The next section gives the
checked averaging identity for step 2.  What remains unproved is the
tail-window rigidity lemma that converts the family of shifted inequalities
into mechanical corridors and phase alignment.

## Exact Zero-Shift Tail Identity

Independent review sharpened the vague averaging step into an exact identity.
Let

```math
c_t=W_t(2^{\Delta_t}-2),
\qquad
W_t=2^t3^{u-1-t}2^{P_r(t)}
```

for $1\le t<u$, and extend cyclically by setting

```math
\Delta_{t+u}=\Delta_t,
\qquad
W_{t+u}=\lambda W_t,
\qquad
c_{t+u}=\lambda c_t,
\qquad
\lambda=\frac{2^{u+z}}{3^u}.
```

Also set $\Delta_0=0$ and $W_0=3^{u-1}$, so

```math
c_0=-3^{u-1}.
```

If $a$ is a zero return, $\Delta_a=0$, then the shifted pair
$(q+a,r+a)$ has a rotated $\Delta$-profile.  The weights are not merely
rotated; wraparound multiplies them by $\lambda$.  The exact identity is

```math
A_{q+a}-2A_{r+a}
=
\frac{3^{u-1}}{W_a}
\sum_{s=a+1}^{a+u-1} c_s^{\mathrm{ext}},
```

where $c_s^{\mathrm{ext}}$ denotes the scaled periodic extension above.

Equivalently, for $0<a<u$ with $\Delta_a=0$,

```math
\frac{W_a}{3^{u-1}}\,(A_{q+a}-2A_{r+a})
=
\sum_{t=a+1}^{u-1}c_t
+\lambda c_0
+\lambda\sum_{t=1}^{a-1}c_t.
```

Since $\lambda c_0=-\lambda3^{u-1}$, this is the missing boundary term in the
local charging attempt.  A zero-return shift sees a full cyclic tail window,
with the omitted full-cycle zero loss re-entering after wraparound.  This
explains why losses can be paid later in the profile and why local corridor
charging is too strong.

The plateau-optimized failure propagation now has a precise form.  If the
optimized pair failed,

```math
A_q-2A_r\le0,
```

then for every zero return $a$,

```math
A_q\ge A_{q+a},
\qquad
A_r\le A_{r+a},
```

so

```math
A_{q+a}-2A_{r+a}\le A_q-2A_r\le0.
```

The tail identity converts this into a family of nonpositive extended-tail
inequalities, one for each common zero return.  The final averaging lemma can
therefore be stated more sharply:

> If every zero-return extended tail window is nonpositive for a
> plateau-optimized extremal pair, then every zero corridor is tight
> mechanical; the tight corridors force phase alignment; hence $g$ is
> cyclically balanced.

This is stronger and more concrete than the earlier chain-contribution
wording.  It is also the correct place to use the row regime
$\lambda>1$, i.e. $2^{u+z}>3^u$, when the statement is specialized to positive
cycle-coordinate rows.

The tail windows have a useful local recurrence.  Work in the extended
periodic sequence, and let $a<b$ be consecutive zero returns.  Put

```math
N_{a,b}=\sum_{t=a+1}^{b-1}c_t^{\mathrm{ext}}\ge0,
\qquad
T_a=\sum_{s=a+1}^{a+u-1}c_s^{\mathrm{ext}}.
```

Since $c_a=-W_a$ and $c_b=-W_b$ at zero returns,

```math
T_b-T_a
=
(\lambda-1)N_{a,b}-\lambda W_a+W_b.
```

The endpoint weights also have a closed form.  If $L=b-a$, then both the
minimum and maximum centered levels recur, so

```math
P_r(b)-P_r(a)=\frac{Lz}{u}
```

and therefore

```math
W_b
=
\left(\frac{2^{1+z/u}}{3}\right)^L W_a
=
\lambda^{L/u}W_a.
```

For $\lambda>1$ and $0<L<u$, this gives

```math
T_b-T_a
=
(\lambda-1)N_{a,b}
-
\left(\lambda-\lambda^{L/u}\right)W_a.
```

Thus an interval raises the zero-tail window exactly when its interior surplus
exceeds the threshold

```math
N_{a,b}>
\frac{\lambda-\lambda^{L/u}}{\lambda-1}\,W_a.
```

This recurrence is the clearest current explanation of the sharp examples.
Local charging fails because an interval may fall below this threshold, but
the next intervals can overpay.  A hypothetical failure in which every
zero-return tail window is nonpositive would force a maximal tail window to
have no outgoing interval with excess surplus.  The corrected rigidity target
is global:

> Any below-threshold interval must be compensated by a later/complementary
> above-threshold interval in the same zero-return chain.  If such compensation
> is impossible, then all intervals are neutral/tight and phase rigidity forces
> the balanced necklace.

This is not yet a proof, but it replaces the vague averaging problem with a
specific cyclic balance statement.

Small exact checks first suggested that below-threshold intervals might always
be neutral tight corridors.  That was too optimistic.  The corrected picture
is subtler: below-threshold intervals can have a small one-defect surplus, but
then the rest of the zero-return chain must overpay.  The local recurrence is
therefore a balance law, not a local rigidity theorem by itself.

This first appeared characterizable as a finite excursion extremal problem.
For a zero-to-zero interval of length $L=b-a$ and mass

```math
M=\frac{Lz}{u}\in\mathbb{Z},
```

write local prefixes

```math
R_s=P_r(a+s)-P_r(a),
\qquad
Q_s=P_q(a+s)-P_q(a),
\qquad
\delta_s=Q_s-R_s.
```

The constraints are:

```math
R_0=Q_0=0,\qquad R_L=Q_L=M,
```

```math
R_s,Q_s\text{ nondecreasing integers},
\qquad
\delta_s\ge1\quad(1\le s<L),
```

and the centered-walk envelope gives

```math
R_s\le\left\lfloor\frac{sM}{L}\right\rfloor,
\qquad
Q_s\ge\left\lceil\frac{sM}{L}\right\rceil.
```

After dividing by $W_a$, the interior contribution is

```math
n(R,Q)=
\sum_{s=1}^{L-1}
\left(\frac23\right)^s2^{R_s}(2^{\delta_s}-2).
```

The threshold is

```math
\theta_{L,u,z}
=
\frac{\lambda-\lambda^{L/u}}{\lambda-1}.
```

The tempting interval rigidity lemma was the finite inequality:

```math
\left(\exists s:\delta_s\ge2\right)
\quad\Longrightarrow\quad
n(R,Q)>\theta_{L,u,z}.
```

If no such $s$ exists, then $\delta_s=1$ throughout the open interval and the
envelope bounds force

```math
R_s=\left\lfloor\frac{sM}{L}\right\rfloor,
\qquad
Q_s=\left\lceil\frac{sM}{L}\right\rceil,
```

so the interval is exactly a tight mechanical corridor.

This local finite lemma is false in full generality.  The relaxation is too
local: a below-threshold zero interval can occur inside a valid necklace, but
the complementary zero interval then overpays.

A concrete counterexample occurs in row $(u,z)=(10,10)$:

```text
g=(0,0,0,1,1,1,4,0,0,3), q=3, r=7
Delta = (0,1,2,0,4,4,4,6,5,4,0)
```

The first zero interval has $(L,M)=(3,3)$ and pattern

```text
delta = (0,1,2,0).
```

Its interior contribution is below threshold:

```text
n/theta = 0.968
```

but the complementary interval has pattern

```text
delta = (0,4,4,4,6,5,4,0)
```

and overpays heavily:

```text
n/theta = 113.99.
```

Thus the finite excursion problem is still useful, but only as a local
component in a global zero-chain argument.  Exact minimization over the finite
problem explains the sharp local deficits.  Typical one-defect minimizers are:

```text
(L,M)=(2,2): delta = (0,2,0), ratio n/theta = 1.603
(L,M)=(3,2): delta = (0,1,2,0), ratio n/theta = 1.098
(L,M)=(3,3): delta = (0,1,2,0), ratio n/theta = 0.968
(L,M)=(5,3): delta = (0,1,1,1,2,0), ratio n/theta = 1.155
(L,M)=(10,6): delta = (0,1,1,1,1,1,2,1,1,1,0), ratio n/theta = 2.002
```

The corrected proof target is therefore global again:

> Below-threshold one-defect zero intervals are allowed, but they force a
> complementary or later zero interval with larger surplus.  A complete
> zero-return chain cannot have all extended-tail windows nonpositive unless
> every interval is neutral/tight, in which case phase rigidity forces the
> balanced necklace.

This is a more accurate characterization of the final crux.  The local
excursion extremal identifies possible deficits; the zero-shift tail identity
must show that these deficits cannot persist around the whole cyclic chain.

## Independent Review Questions

The last delicate balance was sent for independent proof-shape review with
naive prompts focused on the zero-return chain after the exact zero-shift tail
identity, without assuming the current route is best.

Useful questions for reviewers:

- Can the family of extended-tail inequalities at zero returns be summed,
  dualized, or turned into a cyclic maximum principle?
- Is there a clean classification of below-threshold zero intervals and their
  forced complementary overpayment?
- Does the centered-walk geometry imply a conservation law for local deficits
  and later surplus?
- Can the final result be proved through a recurrence or narrow-band argument
  on the rooted values $A_i$ instead of the stronger centered-walk comparison?
- Are there hidden assumptions in plateau optimization, zero-return shifting,
  or the row regime $\lambda>1$?

The target is not to re-establish the earlier reductions.  The target is to
understand why a complete zero-return chain cannot keep every extended-tail
window nonpositive unless all intervals are neutral/tight and the necklace is
balanced.

## Review Board Synthesis

The review board converged on a sharper object than raw tail signs.  For each
zero return $a$, define the normalized zero-tail height

```math
x_a=\frac{T_a}{W_a}.
```

The exact zero-shift tail identity gives

```math
A_{q+a}-2A_{r+a}
=
3^{u-1}x_a.
```

Therefore, if the plateau-optimized pair failed, plateau optimization gives
not merely $T_a\le0$, but the stronger maximum-principle condition

```math
x_a\le x_0\le0
```

for every zero return $a$.  This is likely the correct final formulation.

For consecutive zero returns $a<b$, set

```math
\alpha_{a,b}=\lambda^{(b-a)/u}=\frac{W_b}{W_a},
\qquad
n_{a,b}=\frac{N_{a,b}}{W_a}.
```

The local recurrence becomes the normalized affine map

```math
x_b
=
\frac{x_a+(\lambda-1)n_{a,b}-(\lambda-\alpha_{a,b})}
       {\alpha_{a,b}},
```

or equivalently

```math
(\lambda-1)n_{a,b}
=
\alpha_{a,b}x_b-x_a+\lambda-\alpha_{a,b}.
```

The threshold condition is therefore

```math
n_{a,b}
\le
\frac{\lambda-\alpha_{a,b}}{\lambda-1}
\quad\Longleftrightarrow\quad
\alpha_{a,b}x_b\le x_a.
```

At a normalized maximum $x_a=x_0\le0$, avoiding an increase in normalized tail
height imposes the stricter bound

```math
n_{a,b}
\le
\frac{\lambda-\alpha_{a,b}+(\alpha_{a,b}-1)x_a}{\lambda-1}
\le
\frac{\lambda-\alpha_{a,b}}{\lambda-1}.
```

The negative correction term is important.  It may be exactly what absorbs the
one-defect intervals that beat the purely local threshold.

It is useful to subtract the threshold and define the interval excess

```math
e_{a,b}
=
n_{a,b}
-
\frac{\lambda-\alpha_{a,b}}{\lambda-1}.
```

Then the recurrence collapses to

```math
\alpha_{a,b}x_b-x_a=(\lambda-1)e_{a,b}.
```

This is the clean balance law.  Negative $e_{a,b}$ is a below-threshold local
deficit; positive $e_{a,b}$ is overpayment.  A plateau-optimized bad profile
would require a cyclic sequence of zero returns with all $x_a\le x_0\le0$.
Starting from a normalized maximum, the first interval must have negative
excess unless it is degenerate/tight.  Any later recovery toward the maximum
requires positive excess.  The remaining proof is to show that the centered
walk geometry forces such recovery to overshoot the normalized maximum unless
all intervals are neutral/tight.

Equivalently, set

```math
y_a=-x_a.
```

A plateau-optimized bad profile would make $y_0\ge0$ a global minimum over the
zero returns.  The balance law becomes

```math
y_a-\alpha_{a,b}y_b=(\lambda-1)e_{a,b}.
```

Thus a below-threshold interval $e_{a,b}<0$ increases the normalized deficit
after scaling, while an overpaying interval $e_{a,b}>0$ is needed to return
toward the minimum.  This is the cyclic deficit dynamics that must be ruled
out.

The maximum principle is stronger than raw deficit dynamics.  Write

```math
s_a=x_0-x_a\ge0.
```

For a consecutive interval $a<b$,

```math
(\lambda-1)e_{a,b}
=
(\alpha_{a,b}-1)x_0+s_a-\alpha_{a,b}s_b.
```

Since a bad profile has $x_0\le0$, positive excess can only occur by spending
previously accumulated slack.  In particular, if an interval leaves a
normalized maximum and does not increase normalized height, then

```math
e_{a,b}
\le
\frac{(\alpha_{a,b}-1)x_a}{\lambda-1}
\le0.
```

This is stricter than being merely below the local threshold.  If $x_a<0$, the
interval must lie strictly below threshold.  Many local deficit examples seen
in positive data are therefore not admissible as the first move from a
hypothetical bad maximum.

The local finite excursion problem gives a useful necessary condition for a
bad interval leaving the minimum.  Let

```math
m_{L,M}
=
\min n(R,Q)
```

over zero-to-zero excursions of length $L$ and mass $M$ with at least one
surplus height $\delta_s\ge2$.  If an interval of type $(L,M)$ leaves a
nonpositive normalized maximum $x_a\le0$ without increasing $x$, then

```math
m_{L,M}
\le
\frac{\lambda-\alpha}{\lambda-1}
+\frac{\alpha-1}{\lambda-1}x_a
\le
\frac{\lambda-\alpha}{\lambda-1}.
```

So when $m_{L,M}$ is larger than the unnormalized threshold, that interval type
cannot occur at all in a bad chain.  The only locally dangerous intervals are
those whose one-defect minimum lies at or below threshold; they can occur only
when $x_a$ is close enough to zero.  This explains why the false local
excursion lemma still gives strong pruning.

Equivalently, an interval of type $(L,M)$ can leave a bad maximum only if

```math
x_a
\ge
\frac{(\lambda-1)m_{L,M}-(\lambda-\alpha)}
     {\alpha-1}.
```

Thus each interval type imposes a lower bound on how negative the normalized
maximum can be.  This is the finite local admissibility test for deficit
corridors in a hypothetical bad chain.

The local minimizer itself is simple.  Since every interior term

```math
\left(\frac23\right)^s2^{R_s}(2^{\delta_s}-2)
```

is nonnegative, the cheapest non-tight interval has exactly one surplus height
$\delta_k=2$ and all other interior heights equal to `1`.  For each possible
surplus location $k$, the least feasible $R_k$ is

```math
R_k^{\min}
=
\max\left(
0,\,
\left\lceil\frac{(k-1)M}{L}\right\rceil-1,\,
\left\lceil\frac{kM}{L}\right\rceil-2
\right),
```

provided

```math
R_k^{\min}\le\left\lfloor\frac{kM}{L}\right\rfloor,
\qquad
R_k^{\min}+2\le M.
```

Thus

```math
m_{L,M}
=
\min_k
2\left(\frac23\right)^k2^{R_k^{\min}}.
```

This formula explains the repeated one-defect minimizers seen in experiments.
For a fixed rational slope $M/L$, the minimizing location stabilizes quickly
under integer dilation of $(L,M)$; for example:

```text
M/L = 1:    k=2, R_k=0, m=8/9       after L>=3
M/L = 2/3:  k=4, R_k=1, m=64/81     after one dilation
M/L = 3/5:  k=6, R_k=2, m=512/729   after one dilation
```

So the remaining global issue is not mysterious local optimization.  It is the
cyclic placement of cheap one-defect deficits and the forced complementary
overpayments.

There is also a telescoping form.  Order the zero returns

```math
0=a_0<a_1<\cdots<a_{\ell-1}<u,
\qquad
a_\ell=u,
```

and set

```math
\beta_j=\frac{W_{a_j}}{W_0}
=\lambda^{a_j/u}.
```

Multiplying

```math
\alpha_jx_{j+1}-x_j=(\lambda-1)e_j
```

by $\beta_j$ gives

```math
\beta_{j+1}x_{j+1}-\beta_jx_j
=
(\lambda-1)\beta_je_j.
```

Summing around the full chain, with $\beta_\ell=\lambda$ and
$x_\ell=x_0$, yields

```math
x_0=\sum_{j=0}^{\ell-1}\beta_je_j.
```

Thus the target positivity is equivalent to positivity of the weighted excess
over the complete zero-return chain.  Local deficits $e_j<0$ are allowed, but
the weighted chain excess must be positive unless the necklace is balanced.
This is the cleanest current statement of the final theorem.

Exact scans of positive-$\lambda$ rows support the normalized formulation.
The smallest observed $x_0$ values remain positive and occur at the same sharp
near-mechanical profiles:

```text
(6,6):   min x_0 = 2.979,  g=(0,2,0,2,0,2)
(8,6):   min x_0 = 1.580,  g=(0,1,1,0,1,1,1,1)
(10,8):  min x_0 = 2.107,  g=(0,1,1,1,0,1,1,1,1,1)
(10,10): min x_0 = 8.182,  g=(0,2,0,2,0,2,0,2,0,2)
(12,8):  min x_0 = 1.445,  g=(0,1,0,1,1,1,0,1,0,1,1,1)
(15,9):  min x_0 = 1.110,  g=(0,1,0,1,0,1,1,0,1,0,1,1,0,1,1)
```

So a counterexample would need not merely a delicate cancellation, but a
complete reversal of the observed normalized excess sign.

Negative-excess intervals in actual chains are structured.  In tested rows
they appear as short neutral or one-defect corridors such as

```text
(0,0), (0,1,0), (0,1,1,0), (0,1,2,0), (0,1,1,1,1,0)
```

and are followed by a complementary interval with much larger positive excess.
For example:

```text
(10,10):
  deficit interval   (0,1,2,0),          e = -0.029
  recovery interval  (0,4,4,4,6,5,4,0),  e = 69.220

(12,8):
  deficit interval   (0,1,1,0),              e = -0.810
  recovery interval  (0,4,4,5,6,6,5,4,4,0), e = 55.269

(15,9):
  deficit interval   (0,1,1,1,1,0),              e = -0.684
  recovery interval  (0,3,3,4,4,4,4,4,3,3,0),   e = 28.232
```

This supports the current view: the last lemma is not local positivity, but
global weighted-excess positivity over the full zero-return chain.

There is also older visual evidence for this fixed-row geometry.  The relevant
notebook lineage appears to be:

- `notebooks/rationals.ipynb` and `notebooks/rationals{1-2}.ipynb`: older
  rational-cycle `plot_list_b` traces, likely the original visual source for
  fixed-row rational coordinate profiles before the current cycle notebooks.
- `notebooks/nb cycles/sparse_cycle.ipynb`: older fixed-row cyclic-system
  plots and exhaustive row tables, especially `show_cycle_n(n,u)`,
  `show_cycle_seq(seq)`, and the brute-force max-min check for fixed `(n,u)`.
- `notebooks/nb cycles/ab_minimax_explore.ipynb`: `plot_x_with_rho`,
  `plot_cycle_profile`, and `plot_profile_overlays` compare fixed-row
  $\rho/D$ coordinate profiles in canonical, min-first, and max-first
  orientations.
- `notebooks/nb cycles/ab_minimax_proof_first_attempt.ipynb`:
  `plot_cycle_sawtooth` compares the AB/mechanical profile against a swapped
  competitor and marks consecutive-zero defects.
- `notebooks/nb cycles/ab_minimax_theorem.ipynb`: fixed-row profile overlays
  for AB winners, clumped words, and unbalanced competitors.

These plots are not proof, but they likely visualize the same phenomenon now
captured algebraically: fixed-row $\rho/D$ profiles have a rigid mechanical
high endpoint, and unbalanced competitors show structured sawtooth deficits
rather than random variation.

There is an equivalent prefix-barrier formulation.  Let

```math
C=\sum_{t=1}^{u-1}c_t=A_q-2A_r,
\qquad
P_{a-1}=\sum_{t=1}^{a-1}c_t.
```

For $0<a<u$ with $\Delta_a=0$,

```math
T_a
=
C+(\lambda-1)P_{a-1}+W_a-\lambda W_0.
```

Thus the bad-profile hypothesis says that the contribution prefix path remains
below a moving exponential barrier at every zero return.  This is the same
information as the normalized affine recurrence, but it may be more convenient
for a cyclic maximum-principle proof.

The strongest current proof route is now:

1. Assume a plateau-optimized bad profile, so $x_0$ is a nonpositive maximum
   over zero returns.
2. Use the finite local admissibility test above to classify intervals that can
   leave such a maximum without creating a larger $x$.
3. Show any admissible below-threshold one-defect interval strictly lowers $x$
   and creates geometric/prefix-barrier debt in the paired centered walks.
4. Prove the chain can recover that debt only through an overpaying interval
   that would raise some normalized tail above $x_0$, unless every interval is
   neutral/tight.
5. In the neutral/tight equality case, mechanical corridors propagate and
   phase alignment forces the cyclically balanced necklace.

The best backup route is the adjacent-root recurrence

```math
2^{g_i+1}F_{i+1}=3F_i+D.
```

Iterating this recurrence across a zero-to-zero interval should give the same
affine contraction in rooted-value language.  That may prove the original local
ladder theorem without proving the full centered-walk separation theorem.

## Sorted $\rho_{\min}$ Landscape

The user's older visual memory suggests another useful diagnostic: for a fixed
row, sort every gap necklace by $\rho_{\min}$ and inspect the resulting
profile.  A fresh local script,
`working_data/rho_sorted_necklace_explore.py`, generates exact plots and
summaries in `working_data/rho_sorted_necklaces/`.

The first pass over rows

```text
(u,z)=(6,6),(8,6),(10,8),(10,10),(12,8),(15,9)
```

shows a very clean organizing principle.  Sorted $\rho_{\min}$ is strongly
stratified by the cyclic interval discrepancy

```math
\max_{\ell}\left(\max_i\sum_{h=0}^{\ell-1}g_{i+h}
-\min_i\sum_{h=0}^{\ell-1}g_{i+h}\right).
```

Low $\rho_{\min}$ ranks are dominated by high-discrepancy necklaces, while the
top tail is dominated by discrepancy $2$ and recursively near-mechanical
perturbations.  The endpoint is the unique balanced mechanical necklace, and
the final jump to it is large in every checked row.

For example, in row $(u,z)=(10,10)$ there are $9252$ necklaces.  The balanced
endpoint is

```text
(1,1,1,1,1,1,1,1,1,1)
```

with $\rho_{\min}=989527$.  The next necklace has discrepancy $2$,

```text
(0,2,1,1,1,1,1,1,1,1),
```

with $\rho_{\min}=858455$, leaving a final gap of $131072$.  The top ranks are
almost entirely small recursive perturbations of the endpoint, such as
alternating sparse $0,2$ defects inside a background of $1$ gaps.

In row $(u,z)=(15,9)$, the balanced endpoint has period $5$,

```text
(0,1,0,1,1,0,1,0,1,1,0,1,0,1,1),
```

and the top tail is again organized by small discrepancy before larger
discrepancy classes enter lower in the ranking.

This suggests a global proof strategy slightly different from the zero-return
local charging attempt:

1. Treat cyclic interval discrepancy as a filtration of the fixed row.
2. Prove adjacent transfers can strictly reduce the first offending
   discrepancy level while increasing $\rho_{\min}$.
3. Use the centered-walk and zero-return analysis only to handle the root
   switch inside one discrepancy level.

This may be the structural reason the local ladder is true: $\rho_{\min}$ is
not merely selecting a favorable local zero transfer; it appears to rank
necklaces by a recursive balancedness order, with weighted terms breaking ties
inside each discrepancy band.

A quick de-risking check shows the scalar discrepancy filtration is too coarse
but still meaningful.  In exact rows

```text
(u,z)=(6,6),(8,6),(10,8),(10,10),(12,8)
```

every nonbalanced necklace had a $\rho_{\min}$-improving adjacent transfer that
did not increase maximum cyclic interval discrepancy.  However, many necklaces
did not have an improving transfer that immediately lowered the maximum
discrepancy.  Testing the full interval-discrepancy profile

```math
\left(
\max_i\sum_{h=0}^{\ell-1}g_{i+h}
-\min_i\sum_{h=0}^{\ell-1}g_{i+h}
\right)_{\ell=1}^{u-1}
```

also leaves repeated/quotient-pattern exceptions, such as

```text
(0,0,0,0,5,0,0,0,0,5)
```

in row $(u,z)=(10,10)$.  This is not a failure of local ascent; it says the
right proof must account for resonant repeated structure before the
discrepancy profile strictly descends.  That matches the zero-return
obstruction: nonprimitive rows can hold a discrepancy band while moving mass
around the quotient profile, and the weighted terms must break that tie.

Slack margins reinforce this split.  For each exact checked row above, compute

```math
\max_{q:g_q>0}\left(A_q-2\min_i A_i\right)
```

for every nonbalanced necklace and group by maximum cyclic interval
discrepancy.  The smallest margins always occurred in discrepancy-$2$
necklaces.  Higher discrepancy bands had substantially larger margins.  For
example:

```text
row (u,z)=(10,10):
  discrepancy 2:  min best slack = 161044
  discrepancy 3:  min best slack = 1136884
  discrepancy 4:  min best slack = 1177204

row (u,z)=(15,9):
  discrepancy 2:  min best slack = 5308416
  discrepancy 3:  min best slack = 45573064
  discrepancy 4:  min best slack = 69444856
```

This suggests a useful proof split:

1. Prove a coarse large-discrepancy slack lemma, perhaps using any
   $\Delta_t\ge3$ surplus to dominate zero-return losses.
2. Reduce the sharp case to discrepancy-$2$ necklaces, where the structure is
   near-mechanical and resonant/recursive.
3. In that sharp layer, use quotient decimation, phase alignment, or the
   normalized zero-tail maximum principle.

## Resonant Decimation Reformulation

A second useful sharpening is to decimate by the resonant quotient.  Write

```math
u=dU,\qquad z=dZ,\qquad t=mU+s,\quad 0\le s<U.
```

Losses occur only in the residue class $s=0$.  The resonant part is

```math
\sum_{m=1}^{d-1}
2^{mU}3^{u-1-mU}2^{P_r(mU)}
(2^{\Delta_{mU}}-2).
```

This is a lower-dimensional comparison on the quotient block-sum sequence

```math
C_j=\sum_{h=0}^{U-1}g_{q+jU+h}.
```

The remaining zero-return proof may therefore split into two levels:

1. If the quotient block-sum profile is nonbalanced, the resonant skeleton
   exposes the outer imbalance, but it does not always pay for itself termwise.
   Initial checks found nonbalanced block-sum profiles with nonpositive
   resonant-only contribution, so the proof still has to include the
   nonresonant residue classes or the extended-tail inequalities.
2. If the quotient block sums are balanced, then any nonpositive total must
   force all nonresonant residue classes to be tight.  Tightness gives
   primitive mechanical corridors inside the blocks.  Failure plus tightness,
   not corridor tightness alone, should then force the block phases to align.
   Aligned primitive mechanical blocks make $g$ cyclically balanced.

This decimation view guards against a hidden false step: zero returns are not
automatically a subgroup or periodic orbit.  They are common returns of the
chosen minimum and maximum levels.  Any averaging proof should use the actual
zero-return set or the quotient block-sum structure, not assume periodicity
unless phase rigidity has already supplied it.

## All-Tight Baseline and the Surplus Gap

Review status: the next sections are useful as a proof-search extension, not a
closed proof.  The all-tight baseline, non-resonant non-negativity, corrected
quotient warning, gap-difference formulation, antisymmetry subcase, and
zero-return weight exactness are solid enough to keep as lemmas or lemma
targets.  The single-surplus, area, and integer-closure sections should remain
marked as exploratory until the stated open implications are verified by
exact enumeration and then proved.

The telescoping identity

```math
x_0 = \sum_{j=0}^{\ell-1}\beta_j e_j
```

can be decomposed as

```math
x_0
=
-\sum_{j=1}^{\ell-1}\beta_j
+\sum_{j=0}^{\ell-1}\beta_j n_j,
```

where the first term is the **all-tight baseline** and the second is the
**weighted interior contribution**.  The baseline formula

```math
x_0^{\text{all-tight}}
=
-\sum_{j=1}^{\ell-1}\beta_j
```

is exact: when every zero-to-zero interval is tight ($n_j=0$ for all $j$),
the telescoping collapses to this value.  The derivation uses
$\beta_j\alpha_j=\beta_{j+1}$, so

```math
\sum_{j=0}^{\ell-1}\beta_j\theta_j
=
\frac{1}{\lambda-1}\sum_{j=0}^{\ell-1}(\lambda\beta_j-\beta_{j+1})
=
\frac{\lambda\beta_0-\beta_\ell+(\lambda-1)\sum_{j=1}^{\ell-1}\beta_j}{\lambda-1}
=\sum_{j=1}^{\ell-1}\beta_j,
```

where $\beta_0=1$ and $\beta_\ell=\lambda$.  Thus

```math
x_0 = -\sum_{j=1}^{\ell-1}\beta_j + \sum_{j=0}^{\ell-1}\beta_j n_j.
```

The all-tight baseline is strongly negative: it equals minus the sum of the
intermediate zero-return weight ratios $\beta_j>1$ for $j\ge1$.  The
all-tight case never occurs for nonbalanced $g$, because the zero-return
structural lemma (Item 4) shows that all-tight profiles ($\Delta_t\in\{0,1\}$
for all $t$) force $g$ to be balanced.

Therefore for every nonbalanced $g$ the chain has at least one non-tight
interval with $n_k>0$, and

```math
x_0 > x_0^{\text{all-tight}} = -\sum_{j=1}^{\ell-1}\beta_j.
```

The final positivity target is thus equivalent to the **surplus gap inequality**

```math
\sum_{j=0}^{\ell-1}\beta_j n_j > \sum_{j=1}^{\ell-1}\beta_j.
```

The left side is the weighted interior surplus over the whole zero-return
chain; the right side is the weight of the intermediate zero-return nodes.
A proof must show this inequality holds for every nonbalanced necklace.

## Non-Resonant Non-Negativity

A structural separation that is useful but not by itself sufficient: for
non-resonant lengths $t$ with $U\nmid t$, the quotient gcd condition
$\gcd(U,Z)=1$ forces $tZ/U$ to be nonintegral, hence

```math
\left\lceil\frac{tZ}{U}\right\rceil - \left\lfloor\frac{tZ}{U}\right\rfloor = 1
```

and therefore $\Delta_t\ge1$.  Every non-resonant term in

```math
A_q - 2A_r = \sum_{t=1}^{u-1} W_t(2^{\Delta_t}-2)
```

satisfies $W_t(2^{\Delta_t}-2)\ge0$.  The only source of negative
contributions is the zero returns at resonant lengths $t=mU$.

Consequently,

```math
A_q - 2A_r \ge \sum_{m=1}^{d-1}W_{mU}(2^{\Delta_{mU}}-2).
```

This bound is not tight enough to close the proof because the resonant-only
sum can be negative.  But it isolates the difficulty cleanly: every proof
attempt only needs to deal with zero returns at resonant lengths; the
non-resonant sum can only help.

## Constant-Plateau Admissibility

If the plateau-optimized bad-profile hypothesis makes $x_{a_j}=x_0$ for
every zero return (a constant-height plateau), then the recurrence

```math
\alpha_j x_{j+1} - x_j = (\lambda-1)e_j
```

with $x_{j+1}=x_j=x_0$ gives

```math
e_j = \frac{(\alpha_j-1)x_0}{\lambda-1}
```

for every $j$.  Since $e_j = n_j - \theta_j$, this forces

```math
n_j = \theta_j + \frac{(\alpha_j-1)x_0}{\lambda-1}
   = \frac{(\lambda-\alpha_j)+(\alpha_j-1)x_0}{\lambda-1}.
```

For $n_j\ge0$ (non-negative interior contribution), the constraint is

```math
x_0 \ge -\frac{\lambda-\alpha_j}{\alpha_j-1}
```

for every $j$.  An earlier draft said the binding constraint comes from the
shortest interval; that was backwards.  Since

```math
\frac{\lambda-\alpha}{\alpha-1}
```

is decreasing for $1<\alpha<\lambda$, the lower bound

```math
-\frac{\lambda-\alpha}{\alpha-1}
```

is increasing in $\alpha$.  Thus the binding constraint comes from the
longest zero-return interval, i.e. the largest $\alpha_j=\lambda^{L_j/u}$,
not the shortest one:

```math
x_0
\ge
\max_j\left(
-\frac{\lambda-\alpha_j}{\alpha_j-1}
\right).
```

This is a finite negative bound on how low the normalized maximum can be
in a bad constant-plateau profile.  For this value to be achievable, every
interval in the chain must have a specific interior surplus profile determined
by $x_0$.  The constant-plateau scenario is self-consistent (the telescoping
gives $x_0=x_0$ trivially), but the constraint $n_j\ge0$ together with the
interval minimizer bound may eliminate most admissible chains.

## Correction: Inductive Quotient Closure Does Not Apply

*Note: an earlier draft of this section claimed $\gcd(d,Z)=1$ forces
$\Delta_{mU}\ge1$ for $1\le m\le d-1$.  That claim is false and is retracted
here.*

The error: at a resonant length $t=mU$, the fine-scale centered-walk mean
is $mU\cdot z/u = mZ$, which is always an integer (since $d=\gcd(u,z)$
divides $z$, so $Z=z/d$ is an integer, and $mZ$ is an integer for every
$m$).  The ceiling/floor bound therefore gives only $P_q(mU)\ge mZ$ and
$P_r(mU)\le mZ$, hence $\Delta_{mU}\ge0$, NOT $\ge1$.  The quantity $mZ/d$
is not the fine-scale mean at position $mU$; it equals $m\cdot z/u \cdot
(1/d)$, which is unrelated to the ceiling/floor separation.  No primitive
quotient condition eliminates zero returns at the fine scale, because the
fine-scale mean is always integer at resonant positions regardless of
$\gcd(d,Z)$.

The non-resonant non-negativity section above remains correct: for
non-resonant $t$ with $U\nmid t$, the mean $tz/u = tZ/U$ is nonintegral
(since $\gcd(U,Z)=1$ and $U\nmid t$), so $\Delta_t\ge1$ and the term
$W_t(2^{\Delta_t}-2)\ge0$.  The zero-return obstruction is entirely
confined to resonant lengths.

## Corridor Duality for $\ell=2$

When there is exactly one interior zero return ($\ell=2$, zero returns at
$a_0=0$, $a_1$, $a_2=u$), the surplus gap inequality is

```math
n_0 + \beta_1 n_1 > \beta_1.
```

The double-minimum scenario would require both intervals to achieve their
local excursion minimum simultaneously.  For certain configurations of
$q$ and $r$, the two intervals share gap values, and having the first
interval at its minimum forces the second interval to have additional zero
returns, contradicting $\ell=2$.

**Corridor overlap identity.**  Take $q=0$ and $r=a_1$ (the max-level root
at the interior zero return position).  The r-corridor of interval 0 uses
positions $r,r+1,\ldots,r+a_1-1=a_1,a_1+1,\ldots,2a_1-1$.  The q-corridor
of interval 1 uses positions $q+a_1,q+a_1+1,\ldots=a_1,a_1+1,\ldots,u-1$.
For $a_1\le u/2$, the r-corridor of interval 0 is entirely contained in
the q-corridor of interval 1, so for $s=1,\ldots,a_1$,

```math
Q_s^{(1)}
=
P_q(a_1+s)-P_q(a_1)
=
\sum_{i=0}^{s-1}g_{a_1+i}
=
R_s^{(0)}.
```

**Zero-return forcing.**  If the r-corridor of interval 0 has a leading
zero ($R_1^{(0)}=0$, i.e.\ $g_{a_1}=0$), then $Q_1^{(1)}=0$.  Since
$R_s^{(1)}\ge0$, this gives $\delta_1^{(1)}=Q_1^{(1)}-R_1^{(1)}\le0$, so
$\Delta_{a_1+1}=0$: an additional zero return appears at $t=a_1+1$,
contradicting $\ell=2$.

More generally, if $R_k^{(0)}=0$ for $k=1,\ldots,s$ (leading zeros in the
r-corridor of interval 0), then $\Delta_{a_1+1}=\cdots=\Delta_{a_1+s}=0$,
creating $s$ additional interior zero returns.  Therefore:

> For $\ell=2$ with $q=0$, $r=a_1$, and $a_1\le u/2$:
> the r-corridor of interval 0 must satisfy $R_1^{(0)}\ge1$, i.e.\ $g_{a_1}\ge1$.

**Consequence for the minimum contribution.**  The excursion minimum for
interval 0 is

```math
m_{L_0,M_0}
=
\min_k 2\left(\tfrac23\right)^k 2^{R_k^{\min}},
```

and the minimizer requires $R_k^{\min}$ as small as feasible.  The
constraint $g_{a_1}\ge1$ forces $R_1^{(0)}\ge1$, so

```math
R_k^{\min}\ge1
\quad\text{for the minimizing position }k.
```

Hence $m_{L_0,M_0}\ge4(2/3)^k$ instead of $2(2/3)^k$: the forced
positive-gap floor at the overlap doubles the minimum contribution.

This already excludes the smallest-possible double-minimum values for the
$r=a_1$ configuration.  Whether the resulting lower bound on $n_0+\beta_1n_1$
exceeds $\beta_1$ for all valid $(L_0,M_0,L_1,M_1)$ is a finite check
for each row, but the structural reason is clear: the zero-return constraint
propagates through the corridor overlap to lift the first interval's
minimum contribution.

**Open sub-question.**  The above argument applies when $r=a_1$ and
$a_1\le u/2$.  For other positions of $r$ relative to $a_1$, the corridor
overlap may be partial or absent.  The general $\ell=2$ closure requires
either extending the overlap argument to all $(q,r,a_1)$ configurations,
or using plateau optimization to restrict to the $r=a_1$ case (since the
max-level root is often at the zero return position for the optimal pair),
or invoking the constant-plateau admissibility constraint to bound $n_0$
from below regardless of overlap.

## Gap Difference Reformulation

The whole problem has a clean restatement in terms of the **gap difference
sequence**.  Fix an extremal pair $q,r$ and define

```math
h_i = g_{q+i}-g_{r+i},
\qquad
H_t = \sum_{i=0}^{t-1}h_i = \Delta_t = P_q(t)-P_r(t).
```

The sequence $H$ is a non-negative integer path from $0$ to $0$ over $u$
steps: $H_0=H_u=0$, $H_t\ge0$ (from $q=\arg\min S$, $r=\arg\max S$), and
$\sum_i h_i=0$.  Zero returns are exactly $\{t:H_t=0\}$.  The target
inequality is

```math
A_q-2A_r
=
\sum_{t=1}^{u-1}W_t(2^{H_t}-2)>0,
```

a weighted positivity statement about the excursion $H$.  The weight
$W_t=2^t3^{u-1-t}2^{P_r(t)}$ grows with $t$ (for positive-$\lambda$ rows)
and depends on the r-corridor through $P_r(t)$, but $H$ encodes the only
combinatorial structure.

The zero-return structural lemma is exactly the assertion that if $H_t\le1$
for all $t$, then $H\equiv0$ (balanced) or $g$ is balanced.  The zero-free
profile lemma is the assertion that if $H_t\ge1$ for all $t$ and $g$ is
nonbalanced then the weighted sum is positive.  The remaining case is
$H$ a non-negative excursion touching $0$ at some interior points and
reaching $\ge2$ at others.

## Antisymmetry Closure for $r=q+a_1$

Suppose the extremal pair satisfies $r\equiv q+a_1\pmod u$.  Then for every
$i$,

```math
h_{i+a_1}=g_{q+i+a_1}-g_{r+i+a_1}=g_{r+i}-g_{q+2a_1+i}.
```

If additionally $u=2a_1$ (symmetric ℓ=2), then $g_{r+i}=g_{q+a_1+i}$ and

```math
h_{i+a_1}=g_{r+i}-g_{r+a_1+i}=-h_i.
```

The sequence $h$ is anti-periodic: $h_{i+a_1}=-h_i$.  Summing,

```math
H_{a_1+s}=H_{a_1}+\sum_{i=a_1}^{a_1+s-1}h_i
=H_{a_1}-\sum_{i=0}^{s-1}h_i
=H_{a_1}-H_s.
```

If the zero return at $a_1$ holds ($H_{a_1}=0$), then

```math
H_{a_1+s}=-H_s\quad\text{for all }s=0,\ldots,a_1.
```

Since $H_t\ge0$ always, $H_{a_1+s}=-H_s\ge0$ forces $H_s\le0$.  Combined
with $H_s\ge0$: $H_s=0$ for all $s=0,\ldots,a_1$, and hence $H_t=0$ for all
$t=0,\ldots,u$.

Therefore $h_i=0$ for all $i$: $g_{q+i}=g_{r+i}$ for all $i$.  Since
$r=q+a_1$, this forces the gap sequence to be periodic with period $a_1$.
A periodic gap sequence with period $a_1=u/2$ means $S_{k+a_1}=S_k$ for
all $k$, so every root $q$ and $q+a_1$ have the same centered walk value,
hence $\min S=\max S$, i.e.\ $S$ is constant and $g$ is cyclically balanced.

**Corollary.**  For any extremal pair with $r=q+a_1\pmod u$ and
$u=2a_1$, the ℓ=2 zero-return assumption forces $g$ to be balanced.
Equivalently: for a nonbalanced necklace with a symmetric ℓ=2
configuration ($u=2a_1$), no plateau-optimized extremal pair can satisfy
$r-q\equiv a_1\pmod u$ while having exactly one interior zero return.

This eliminates a whole class of ℓ=2 configurations.  Any valid ℓ=2 extremal
pair for a nonbalanced necklace must have $r-q\not\equiv a_1\pmod u$.
Combined with the corridor-overlap forcing, this means the r-root and
q-root are in different positions relative to the single interior zero
return, and the corridor asymmetry ensures the gap difference $H$ has
a richer structure than the minimal double-excursion picture allows.

## Weight Exactness at Zero Returns

The weights $W_t = 2^t 3^{u-1-t} 2^{P_r(t)}$ depend on the r-corridor
through $P_r(t)$.  Since $r=\arg\max S$, the centered-walk bound gives

```math
P_r(t)
=
\frac{tZ}{U}+(S_{r+t}-S_r)
\le
\frac{tZ}{U},
```

because $S_{r+t}\le S_r=\max S$.  Therefore

```math
W_t \le 2^{t+tZ/U}3^{u-1-t} = \lambda^{t/u}\cdot3^{u-1},
```

with equality iff $S_{r+t}=S_r$, i.e.\ the r-corridor returns to its maximum.

At a zero return $t=a_j$: $H_{a_j}=0$ forces $P_q(a_j)=P_r(a_j)$.  Since
$P_q(a_j)\ge\lceil a_j Z/U\rceil=a_j Z/U$ (integer, as $U\mid a_j$ at resonant
lengths) and $P_r(a_j)\le a_j Z/U$, equality is forced:
$P_r(a_j)=a_j Z/U$.  Therefore

```math
W_{a_j} = \lambda^{a_j/u}\cdot3^{u-1} = \beta_j W_0
```

exactly.  Zero-return weights are geometric with no corridor deviation.

At any position $t_0$ with $H_{t_0}\ge2$, the maximum-root bound gives

```math
P_r(t_0)\le\left\lfloor\frac{t_0Z}{U}\right\rfloor
```

and therefore

```math
W_{t_0}\le
2^{t_0+\lfloor t_0Z/U\rfloor}3^{u-1-t_0}.
```

For nonresonant $t_0$, this upper bound is strictly below
$\lambda^{t_0/u}W_0$; for resonant $t_0$ it equals
$\lambda^{t_0/u}W_0$ exactly when the r-corridor returns to the maximum level.
The surplus condition $H_{t_0}\ge2$ forces
$P_q(t_0)\ge P_r(t_0)+2$.  The actual weight can be above or below a given
zero-return weight depending on the relative positions and on where
$P_r(t_0)$ sits below its envelope.

**Key consequence.**  The loss at a zero return $a_j$ is exactly
$W_{a_j}=\beta_j W_0$.  The gain at a surplus position $t_0$ is
$W_{t_0}(2^{H_{t_0}}-2)$.  For the gain to exceed the loss:

```math
W_{t_0}(2^{H_{t_0}}-2) > \beta_j W_0
\quad\Longleftrightarrow\quad
P_r(t_0)+t_0+\log_2(2^{H_{t_0}}-2)
>
a_j\left(1+\frac{Z}{U}\right).
```

For $t_0>a_j$ and r-corridor near the mechanical floor ($P_r(t_0)\approx
t_0 Z/U$ from below): $W_{t_0}\approx\lambda^{t_0/u}W_0>\lambda^{a_j/u}W_0
=W_{a_j}$, so the gain exceeds the loss for any $H_{t_0}\ge2$.  For
$t_0=a_j$ this is a zero return, not a surplus position.

For $t_0<a_j$ (surplus before the zero return): $\lambda^{t_0/u}<
\lambda^{a_j/u}$, so $W_{t_0}\le W_{a_j}$ and a single surplus term
may not dominate.  In this case the loss can only be covered globally
by multiple surplus terms.

This asymmetry is consistent with the observation that near-worst profiles
have the surplus term AFTER the last zero return (the single recovery
interval in the zero-chain data).  The below-threshold intervals appear
BEFORE or between zero returns, and the single above-threshold recovery
appears at the end.

**Open implication.**  A formal proof might proceed: in the plateau-optimized
bad-profile assumption, the only surplus must appear before zero returns
(since after the last zero return the r-weight grows geometrically and a
single term with $H_t\ge2$ would suffice).  Plateau optimization then forces
a structural contradiction: the surplus before a zero return must create
a zero return at its "reflection" position (via the antisymmetry or
corridor-overlap mechanism), making the assumed $\ell$ value impossible.

## Single-Interval Surplus and Last-Interval Dominance

Suppose a nonbalanced necklace has all but the last interval tight.  The tight
intervals have $\delta_s^{(j)}=1$ for all interior $s$, giving $n_j=0$ for
$j=0,\ldots,\ell-2$.  By the zero-return structural lemma, if the last
interval were also tight ($n_{\ell-1}=0$), then $g$ would be balanced.
Hence for nonbalanced $g$ the last interval must be non-tight: some
$\delta_s^{(\ell-1)}\ge2$.  The surplus gap inequality reduces to

```math
\beta_{\ell-1}n_{\ell-1}>\sum_{j=1}^{\ell-2}\beta_j.
```

Since $\beta_j<\beta_{\ell-1}$ for all $j<\ell-1$ (as $\lambda>1$ and
$a_j<a_{\ell-1}$), the right side satisfies

```math
\sum_{j=1}^{\ell-2}\beta_j<(\ell-2)\beta_{\ell-1},
```

so the condition simplifies to $n_{\ell-1}>\ell-2$.  The minimum non-tight
contribution is $m_{L_{\ell-1},M_{\ell-1}}$.  The condition $m_{L,M}>\ell-2$
holds whenever the last interval is long enough (large $L$, large $M$), since
$m_{L,M}$ grows with $L$.

**When does this fail?**  The condition can fail for short last intervals with
many preceding zero returns, specifically when $m_{L_{\ell-1},M_{\ell-1}}\le
\ell-2$.  The document's minimizer table gives $m\approx 8/9$ for $(L,M)=(3,3)$,
so for $\ell-2\ge1$ (two or more zero returns before the last interval) this
minimum is already insufficient.  However: if all preceding intervals are
tight, the total $\ell-1$ zero returns must come from resonant lengths
$a_j=m_jU$ with BOTH centered-walk extremes returning simultaneously.  For
all preceding intervals tight, the non-resonant Christoffel constraints force
each block of $U$ positions to be mechanically determined.  The forced
mechanical structure makes the LAST interval contain ALL the internal
nonbalance of the necklace, so $n_{\ell-1}$ is not at its global minimum
$m_{L_{\ell-1},M_{\ell-1}}$ but at a value determined by how much imbalance
is concentrated there.

**Conservation bound.**  The total imbalance is fixed by the gap sequence.  If
$\ell-1$ intervals carry zero surplus, the entire imbalance surplus is in the
last interval.  Formally: for a necklace with tight mechanical flanks, the
last-interval corridor prefix sums are constrained by the boundary conditions
(zero returns) and the mechanical flanks to deviate from the mechanical floor
by an amount determined by the global imbalance.  This deviation gives a lower
bound on $n_{\ell-1}$ that grows with the number of preceding zero returns
$\ell-1$.  Whether this conservation-forced lower bound always exceeds $\ell-2$
is the final quantitative question for the single-surplus case.

The all-tight-flanks scenario is the EXTREMAL case; any mixture of non-tight
intervals in the flanks only adds more surplus and makes the inequality
easier to satisfy.  The genuine crux is thus the single non-tight last
interval case with maximum mechanical constraint on all preceding intervals.

## Conservation Bound Obstruction for Large $\ell$

The conservation bound argument in the single-surplus case encounters a
quantitative obstruction for large $\ell$.  In the maximum-zero-return case
($\ell - 1 = d - 1$, zero returns at $a_j = jU$), every interval has
$(L_j, M_j) = (U, Z)$.  The minimum non-tight contribution for an interval
of this type is $m_{U,Z}$, which is bounded above by $8/9$ from the one-defect
minimizer table (e.g., $(L,M) = (3,2)$ gives $m=8/9$).  For $\ell - 1 \ge 2$
(i.e., $d \ge 3$) this minimum is already below $\ell - 2 \ge 1$, so the
conservation argument — which needs $n_{\ell-1} > \ell - 2$ — cannot be
closed by appealing to the interval minimum alone.

**What the tight-flank structure does not control**: the r-corridor of the
last interval is NOT forced by the tight preceding intervals.  The tight
conditions constrain $g_{q+i}$ vs $g_{r+i}$ only at the ±1 positions at
interval endpoints; the interior of the last interval is free.  So
$R_s^{(\ell-1)}$ (the r-corridor prefix sum in the last interval) can be as
small as 0, and the one-defect minimizer $m_{U,Z}$ may be genuinely
achievable.

**Potential rescue via extremal pair shift**: Introducing a non-tight last
interval modifies the gap sequence, which changes the centered walk $S$.  The
new extremal pair $(q', r')$ may differ from the assumed $(q, r)$.  If the
tight-flank + non-tight-last configuration always forces a shift in the
extremal pair such that the new pair no longer has the full $\ell-1$ preceding
zero returns, then the assumed single-surplus configuration is self-defeating:
fixing $(q,r)$ and assuming all flanks tight forces the extremal pair to be
invalid after modification.  This direction requires checking whether the
last-interval surplus, while not increasing $n_{\ell-1}$ enough by itself,
necessarily creates a surplus somewhere in the preceding structure when the
correct extremal pair is used.

**Summary**: The simple conservation bound (tight flanks concentrate all
nonbalance into $n_{\ell-1}$, which must then exceed $\ell-2$) fails
quantitatively for $\ell \ge 3$ when the minimum interval contribution
$m_{U,Z} < \ell - 2$.  The remaining gap is whether tight-flank configurations
with many zero returns are consistent with the assumed extremal pair for
nonbalanced necklaces, or whether extremal pair shift always distributes the
surplus across multiple intervals and avoids the single-surplus scenario at
high $\ell$.

## Total Area and Weight Asymmetry in the Last Interval

A complementary approach uses the TOTAL AREA $V = \sum_{t=1}^{u-1} H_t$,
which factors cleanly in the single-surplus case.

For tight preceding intervals ($H_t = 1$ for $t \in (a_j, a_{j+1})$, $j <
\ell-1$), the area contributed by the tight portion is
$\sum_{j=0}^{\ell-2}(L_j-1) = a_{\ell-1} - (\ell-1)$.  The last interval
contributes $V_{\text{last}} = \sum_{t=a_{\ell-1}+1}^{u-1} H_t$.  For
all-tight last interval: $V_{\text{last}}^{\text{tight}} = L_{\ell-1}-1$.
For non-tight (nonbalanced): $V_{\text{last}} = (L_{\ell-1}-1) + E$ where
$E = \sum_{t : H_t \ge 2}(H_t-1) \ge 1$ is the excess area above 1.

The key weight asymmetry: $n_{\ell-1}$ is NOT simply proportional to $E$.
The weight $W_t/W_{a_{\ell-1}} = (2/3)^{t-a_{\ell-1}} \cdot 2^{R_t-R_{a_{\ell-1}}}$
DECREASES with $t$ in the absence of r-corridor growth, and the term
$2^{H_t}-2$ is superlinear in $H_t$.  A single position with $H_t = k$ gives
$(2^k-2)$ contribution, growing faster than $k-1$.

This superlinearity is favorable: if the excess area $E$ is concentrated at
one high-$H$ position rather than spread at height 2, the contribution to
$n_{\ell-1}$ is larger for the same excess.  Specifically, a single
position with $H_t = k$ gives $2^k - 2 \ge 2(k-1)$ for $k \ge 2$.  So if
the conservation forces $E \ge \ell-1$ (total excess area at least $\ell-1$),
then the nonlinear factor is large enough in unweighted terms.  To turn this
into a proof for $n_{\ell-1}$ one still needs a valid lower bound on the
normalized weights

```math
\left(\frac23\right)^s2^{R_s}.
```

Those weights can be substantially below `1` when the surplus sits late in an
interval with little r-corridor growth, so the area argument is not currently a
proof.

**The missing link**: Does the tight-flank structure force $E \ge \ell-1$?
This would require showing that the concentrated imbalance of a nonbalanced
necklace with $\ell-1$ tight preceding zero returns stores at least $\ell-1$
units of excess area in the last interval.  Intuitively: each preceding zero
return "costs" one unit of imbalance that must be repaid in the last interval.
But formalizing this requires a direct connection between the zero-return count
and the necklace imbalance, which is the remaining open quantitative step.

## Integer Closure Obstruction for Tight-Flank Configurations

A direct search for tight-flank single-surplus examples with integer gaps
exposes an additional obstruction beyond the area bound.

**Setup**: fix a row $(u, z)$ with $d = \gcd(u,z) \ge 3$ and seek a nonbalanced
integer necklace $g$ with $\ell - 1 = 2$ interior zero returns at $a_1 = U$
and $a_2 = 2U$, with the first two intervals tight ($H_t = 1$ for $t$ in the
interior of intervals 0 and 1) and the last interval non-tight.

The tight structure fixes the gap difference sequence $h$ in the first two
intervals: $h_{a_j} = 1$, $h_{a_{j+1}-1} = -1$, and $h_i = 0$ for interior
$i \in (a_j, a_{j+1}-1)$.  For the last interval: $\sum_{i=a_2}^{u-1}h_i = 0$
with $H_t \ge 1$ in the interior and at least one $H_t \ge 2$.

**Cyclic closure constraint**: $g$ is a cyclic sequence of non-negative
integers summing to $z$.  With $q = \arg\min S$ and $r = \arg\max S$, the
tight conditions translate to specific equalities $g_{q+i} = g_{r+i} \pm 1$
or $g_{q+i} = g_{r+i}$ at each position.  The cyclic constraint
$g_{q+u} = g_q$ (necklace closure) then links all values via a chain of
the forced equalities.  The chain must close modulo the integer constraint.

**Observed obstruction in small examples**: for $(u,z) = (6,4)$ (so $d=2,
U=3, Z=2$, $\ell-1=1$ maximum), attempts to construct a nonbalanced integer
necklace with a tight first interval and a non-tight second interval
(reaching $H_t = 2$) all yield fractional gap sums.  Concretely: the cyclic
closure gives $6g_0 = z + \text{const}$, and the tight-flank $h$-values fix
the const to a non-multiple of the number of terms.  The integer constraint
is violated.

For $(u=9, z=6)$ ($d=3, U=3, Z=2$, $\ell-1=2$ maximum zero returns): a
similar attempt to place tight first two intervals and a non-tight third
interval leads to $9g_0 = z + k$ for some integer $k$ determined by the
$h$-values in the last interval.  For the non-tight option giving $H$ height
2 once (option $h_6=1, h_7=1, h_8=-2$), the closure gives $9g_0 = z+2$, so
$g_0 = (z+2)/9$.  For $z=6$: $g_0 = 8/9$.  Non-integer.  For option
$h_6=2, h_7=-1, h_8=-1$: closure gives $9g_0 = z+1$, $g_0 = 7/9$.
Non-integer.

**Pattern**: the tight-flank $h$-structure, combined with cyclic closure,
forces the leading gap $g_{q}$ to satisfy $u \cdot g_q = z + C$ where $C$
is determined by the total signed area of the $h$-sequence.  For integer
$g_q$: need $u \mid (z+C)$.  The tight intervals contribute a fixed $C_{\text{tight}}$
determined by $\ell-1$ and the interval lengths.  The last interval's
$h$-values must adjust $C$ to make $z + C$ a multiple of $u$.

For the minimum-height surplus (one position at $H_t = 2$): the last
interval contributes a specific $C_{\text{last}}$ that, combined with
$C_{\text{tight}}$, typically does not hit a multiple of $u$ for the small
rows tested.

**Implication**: the integer-gap constraint may generically exclude
tight-flank single-surplus configurations, not because the surplus gap
inequality fails, but because such necklaces with integer gaps simply do
not exist.  This would reduce the proof to: showing that nonbalanced integer
necklaces must have at least one non-tight preceding interval, which then
contributes additional surplus to the left side of the inequality.

**Open**: verify whether the integer obstruction holds generally, or only
for specific $(u,z)$ values.  The closure condition $u \mid (z + C)$ has a
modular character: it might fail for infinitely many rows but hold for the
specific rows where long zero-return chains are relevant.  A systematic
check across all rows with $d \ge 3$ would clarify whether tight-flank
configurations exist for nonbalanced integer necklaces, or whether they are
always obstructed.

## Exact Zero-Chain Shape Probe

The integer-closure obstruction above is too broad as stated.  A focused exact
probe in `working_data/rho_zero_chain_probe.py` classifies the optimized
centered-walk extremal pair by the zero-return excursion shape:

- `zero_free`: no interior zero return;
- `single_last`: exactly one non-tight zero-return interval, and it is the last
  interval in the normalized tail order;
- `multi`: at least two non-tight zero-return intervals.

For the exact rows

```text
(u,z)=(6,6),(8,6),(10,8),(10,10),(12,8),(15,9),
```

the optimized profiles had no `single_first` or `single_middle` cases.  Every
single non-tight zero-return profile was `single_last`.  This supports the
tail-window direction: plateau optimization appears to push a lone recovery
surplus to the final interval.

However, `single_last` profiles do exist with integer gaps, so integer closure
does not generally exclude them.  Examples in row $(u,z)=(10,10)$ include

```text
g=(0,1,1,1,1,2,0,1,1,2),
H-intervals = 111;21112,
```

and

```text
g=(0,1,1,1,1,2,0,2,0,2),
H-intervals = 1;1;21212.
```

Thus the integer-closure idea should be narrowed: it may exclude some
maximal-zero-return or minimum-height model configurations, but it cannot be
used as a general obstruction to tight-flank single-surplus chains.

The more important observation is that the smallest margins in the checked
zero-return rows usually occur in `multi` profiles, not `single_last` profiles:

```text
row (6,6):   single_last min margin 1168,   multi min margin 724
row (10,10): single_last min margin 282880, multi min margin 161044
row (12,8):  single_last min margin 333792, multi min margin 256032
row (15,9):  single_last min margin 21730560, multi min margin 20673672
```

Rows $(8,6)$ and $(10,8)$ had no optimized `single_last` zero-return profiles;
their zero-return cases were `multi`.

This reorients the next proof target.  The single-surplus analysis is useful
for explaining why a lone recovery interval is benign under plateau
optimization, but the genuine sharp regime is the repeated multi-excursion
chain.  The canonical examples are the alternating patterns

```text
(0,2,0,2,\ldots,0,2),
```

whose $H$-intervals are all `2`.  These have many zero returns and many equal
small surplus intervals.  A proof should therefore focus on weighted
positivity for repeated low-height excursions, with `single_last` treated as a
controlled side case rather than the central obstruction.

Grouping optimized `multi` profiles by their $H$-interval signatures reinforces
the repeated-block picture.  The lowest-margin multi signatures in exact rows
were:

```text
(6,6):   2;2;2
(8,6):   212;212
(10,8):  2112;2112
(10,10): 2;2;2;2;2
(12,8):  11211;11211
(15,9):  1211;122111221, then 1221;1221;1221
```

So the next viable theoretical target is not arbitrary multi-excursion
control.  It is a period-lift / repeated-block inequality: if a primitive
excursion block has positive surplus margin, then its repeated lift should
retain enough margin to pay the additional resonant zero-return losses.  This
is exactly where the normalized product recurrence suggested by reviewers may
be cleaner than the raw $W_t$ sum.

## Exact Period-Lift Formula

The repeated-block target has an exact normalized form.  Define

```math
a_i(g)=\frac{A_i(g)}{3^{u-1}}
=
\sum_{t=1}^{u-1}\left(\frac23\right)^t2^{P_i(t)}.
```

If $g=h^d$ is a $d$-fold repetition of a primitive block $h$ of length $U$ and
zero sum $Z$, set

```math
\lambda_0=\frac{2^{U+Z}}{3^U},
\qquad
G=1+\lambda_0+\cdots+\lambda_0^{d-1}.
```

Then for corresponding roots inside the repeated block,

```math
a_i(g)=G\,a_i(h)+(G-1).
```

Indeed, the terms with length $kU+s$ factor as $\lambda_0^k$ times the
within-block contribution for $1\le s<U$, while the resonant block-boundary
terms contribute $\lambda_0+\cdots+\lambda_0^{d-1}=G-1$.

Consequently,

```math
a_q(g)-2a_r(g)
=
G\left(a_q(h)-2a_r(h)\right)-(G-1).
```

A repeated block therefore preserves the local-ladder slack whenever

```math
a_q(h)-2a_r(h)>\frac{G-1}{G}.
```

This is a sharper statement than "primitive strict surplus lifts": the lift
penalty $(G-1)/G$ approaches `1` as the number of repetitions or the block
multiplier grows.

Exact checks on the hard repeated examples support this formulation:

```text
h=(0,2), d=5:
  (G-1)/G = 134800/141361 ~= 0.954
  best block a_q-2a_r = 4/3
  lifted normalized margin ~= 8.182

h=(0,1,1,0,2), d=2:
  (G-1)/G = 512/755 ~= 0.678
  best block a_q-2a_r = 236/81
  lifted normalized margin ~= 6.945

h=(0,0,1,1,1), d=3:
  (G-1)/G = 127744/186793 ~= 0.684
  best block a_q-2a_r = 56/27
  lifted normalized margin ~= 4.398
```

This lemma closes the exact periodic multi-excursion families once the
primitive block has enough normalized slack.  It does not by itself close
near-periodic chains such as the lowest row $(15,9)$ multi example
`1211;122111221`, but it isolates the periodic core and gives a likely
perturbative route: prove the periodic lift, then control near-periodic
defects as bounded deformations of the periodic core.

## Positive-Block Slack Target

The period-lift formula reduces exact repeated chains to a primitive block
inequality.  Since

```math
0 < \frac{G-1}{G} < 1
```

whenever the block multiplier $\lambda_0>1$, it would be enough to prove the
stronger primitive statement

```math
a_q(h)-2a_r(h)>1
```

for every nonbalanced positive-multiplier primitive block, with $q,r$ chosen
by the same plateau optimization used in the local-ladder proof.

A targeted exact scan using `optimized_normalized_slack` in
`working_data/rho_zero_chain_probe.py` found no counterexample in 83
positive-multiplier rows with manageable exact enumeration.  The smallest
observed primitive slacks were:

```text
(u,z)=(6,4):   32/27    ~= 1.185185, gaps (0,1,0,1,1,1)
(u,z)=(10,6):  256/243  ~= 1.053498, gaps (0,1,0,1,0,1,1,0,1,1)
(u,z)=(15,9):  65536/59049 ~= 1.109858,
                gaps (0,1,0,1,0,1,1,0,1,0,1,1,0,1,1)
```

The row $(15,9)$ case is especially useful as a boundary model: it is a
low-height almost-mechanical chain, but it still clears the lift threshold
by a visible exact amount.  If the primitive slack target is true, then all
exact repeated positive blocks are closed immediately by the period-lift
identity.

The near-periodic perturbation picture needs one correction.  A single
adjacent transfer near the repeated core $(0,0,1,1,1)^3$ can lower the
normalized margin slightly:

```text
periodic core (0,0,1,1,1)^3:
  normalized margin = 7011320/1594323 ~= 4.397679,
  signature 1221;1221;1221

one-transfer defect:
  gaps (0,0,1,1,0,1,0,1,1,1,0,0,1,1,1),
  normalized margin = 6891224/1594323 ~= 4.322351,
  signature 1211;122111221
```

So the perturbative lemma should not claim every defect increases margin.
The viable version is a boundary-defect recovery statement: permitted
near-periodic defects may shift surplus between adjacent excursions and can
lower the periodic-core margin, but the loss is bounded by the larger recovery
interval they create.  This matches the exact interval decomposition, where
the defect example has one small first excess and one large recovery excess
rather than three equal periodic excesses.

The hard case is therefore now split into three cleaner subtargets:

1. **Primitive positive-block slack.**  Prove $a_q(h)-2a_r(h)>1$ for every
   nonbalanced positive-multiplier primitive block.
2. **Exact period lifts.**  Use the identity above to close repeated
   multi-excursion chains.
3. **Near-periodic recovery.**  Bound defect losses by the recovery interval
   forced elsewhere in the zero-return chain.

The primitive target also has a very concrete zero-free face.  If the
optimized height profile

```math
H_t=P_q(t)-P_r(t)
```

has no interior zero return, then $H_t\ge 1$ for $1\le t<u$ and

```math
a_q-2a_r
=
\sum_{t=1}^{u-1}
\left(\frac23\right)^t2^{P_r(t)}
\left(2^{H_t}-2\right).
```

Thus every $H_t=1$ term vanishes and every $H_t\ge 2$ term is positive.
The smallest primitive slacks found so far are exactly the one-surplus cases:

```text
g=(0,1,0,1,1,1):
  H=11211, surplus at t=3, P_r(t)=1,
  contribution = 2 * (2/3)^3 * 2 = 32/27.

g=(0,1,0,1,0,1,1,0,1,1):
  H=111121111, surplus at t=5, P_r(t)=2,
  contribution = 2 * (2/3)^5 * 4 = 256/243.

g=(0,1,0,1,0,1,1,0,1,0,1,1,0,1,1):
  H=11111111121111, surplus at t=10, P_r(t)=5,
  contribution = 2 * (2/3)^10 * 32 = 65536/59049.
```

So the zero-free part of the primitive-block lemma reduces to a weighted
first-surplus lower bound.  In the sharp one-surplus case, the needed
inequality is simply

```math
2\left(\frac23\right)^t2^{P_r(t)}>1.
```

This is now a discrete first-passage statement about the centered walk from
the maximum root $r$ to the minimum root $q$: positive multiplier and
nonbalanced closure must force the first height surplus to occur with enough
accumulated zero weight.  This looks substantially easier than the original
zero-chain formulation and should be attacked separately from the
near-periodic recovery case.

## Zero-Free One-Surplus Reduction

The first-surplus statement above was still too strong in general: there are
zero-free profiles whose first surplus contribution is only $8/9$ or $64/81$.
Those are not near the boundary, because they necessarily have other surplus
terms later.  The near-boundary zero-free profiles are instead the
one-surplus profiles.

In the one-surplus case, the height profile has $H_s=2$ at a single time $s$
and $H_t=1$ for all other interior times.  The exact scans show the following
rigid pattern whenever this is the sharp $H_s=2$ case:

```math
P_r(s)+1=\frac{s z}{u}.
```

Equivalently, the lone surplus time is resonant for the row slope $z/u$.  Then
the entire zero-free slack is one term:

```math
a_q-2a_r
=
2\left(\frac23\right)^s2^{P_r(s)}
=
\left(\frac{2^{1+z/u}}{3}\right)^s.
```

The positive-multiplier condition for the primitive block is exactly

```math
\frac{2^{1+z/u}}{3}>1.
```

So the one-surplus zero-free branch closes once the resonance identity
$P_r(s)+1=sz/u$ is proved.

The exact one-surplus checks support this strongly.  In all checked
positive-multiplier one-surplus profiles with $H_s=2$, the identity held
exactly.  The smallest examples were:

```text
(u,z)=(10,6), s=5, P_r(s)=2:
  slack = (2^(1+6/10)/3)^5 = 256/243.

(u,z)=(6,4), s=3, P_r(s)=1:
  slack = (2^(1+4/6)/3)^3 = 32/27.

(u,z)=(9,6), s=6, P_r(s)=3:
  slack = (2^(1+6/9)/3)^6 = 1024/729.
```

The apparent exceptions in the scan all had a single surplus height $H_s>2$,
mostly very short rows such as $u=2$; their single term is already much larger
than one and is harmless.

This gives a sharper proof path for the zero-free branch:

1. If the zero-free profile has exactly one surplus and that surplus has
   height $2$, prove the resonance identity above; positivity then follows
   immediately.
2. If the one surplus has height $>2$, the single contribution is already
   large.  This can be handled by the same min/max prefix inequalities with
   extra height to spare.
3. If the zero-free profile has at least two surplus times, the first surplus
   contribution can be below one, but the combined surplus terms appear to
   have a comfortable lower bound.  The smallest checked total in this class
   was $56/27$, from $H=1221$.

The remaining zero-free technical point is therefore no longer the original
weighted sum.  It is the combinatorial rigidity of a positive zero-free bridge
with exactly one height surplus: why must that surplus sit at a resonant time
and satisfy $P_r(s)+1=sz/u$?

There is a plausible direct proof.  Rotate so $r=0$ and write
$m=q-r\pmod u$.  Put

```math
d_i=g_{i+m}-g_i,
\qquad
H_t=\sum_{i=0}^{t-1}d_i.
```

In the one-surplus $H_s=2$ case, away from endpoint degeneracies the height
path has $H_t=1$ except at $s$, so the difference sequence is

```math
d_0=1,\qquad d_{s-1}=1,\qquad d_s=-1,\qquad d_{u-1}=-1,
```

with all other $d_i=0$.  More invariantly, including endpoint overlaps, this
is

```math
d_i=\mathbf{1}_{i=0}-\mathbf{1}_{i=u-1}
    +\mathbf{1}_{i=s-1}-\mathbf{1}_{i=s}.
```

Since $d_i=g_{i+m}-g_i$ is a coboundary for the cyclic shift by $m$, its sum
on every shift orbit must be zero.  If $c=\gcd(u,m)$, the shift orbits are
residue classes modulo $c$.  The two positive atoms are in residues $0$ and
$s-1$, while the two negative atoms are in residues $s$ and $-1$.
Orbit-balance forces $s\equiv0\pmod c$.

The same coboundary identity, weighted by the cyclic index, gives

```math
\sum_i i\,d_i \equiv -m z \pmod u.
```

For the one-surplus atom pattern the left side is congruent to $0$ modulo
$u$, hence $m z\equiv0\pmod u$.  Writing $u=c u'$ and $m=c m'$ with
$\gcd(m',u')=1$, this gives $u'\mid z$.  Since $c\mid s$, it follows that

```math
\frac{s z}{u}\in\mathbb{Z}.
```

Now let

```math
D_s=uP_r(s)-s z.
```

The maximum-root condition gives $D_s\le0$, while the minimum-root condition
at $q$ and $H_s=2$ gives $D_s+2u\ge0$.  Since $sz/u$ is integral,
$D_s/u$ is an integer, so only

```math
D_s\in\{0,-u,-2u\}
```

is possible.  The desired resonance identity is exactly the middle case
$D_s=-u$.

The stronger experimental fact is that $D_s=-u$ holds for all checked
extremal one-surplus $H_s=2$ pairs, not merely for the plateau-optimized pair.
So the endpoint alternatives are likely excluded by the coboundary equation
itself.  The likely argument is:

- solve $g_{i+m}-g_i=d_i$ on each residue class modulo $c=\gcd(u,m)$;
- orbit-balance gives $c\mid s$ and $u/c\mid z$ as above;
- the interval $[0,s)$ contains the same number of sites in each shift orbit,
  so the free orbit constants contribute exactly $(s/u)z$ to $P_r(s)$;
- the sparse particular solution for the atom pattern contributes exactly
  `-1` on that interval.

This would give directly

```math
P_r(s)=\frac{s z}{u}-1,
```

and hence $D_s=-u$, closing the one-surplus zero-free case without any
plateau comparison.  Endpoint variants such as $s=u-1$, where the atom pattern
has a `-2` endpoint instead of two separate negative atoms, should be checked
in the same coboundary calculation but appear to obey the same identity.

This calculation can be made precise as a standalone coboundary lemma.

**Sparse coboundary interval lemma.**  Let $u\ge2$, $1\le s<u$, and
$1\le m<u$.  Let

```math
d_i=\mathbf{1}_{i=0}-\mathbf{1}_{i=u-1}
    +\mathbf{1}_{i=s-1}-\mathbf{1}_{i=s}
```

on $\mathbb{Z}/u\mathbb{Z}$.  If an integer vector $g$ satisfies

```math
g_{i+m}-g_i=d_i
```

for every $i$, then

```math
\sum_{i=0}^{s-1}g_i
=
\frac{s}{u}\sum_{i=0}^{u-1}g_i-1.
```

Proof sketch.  Put $c=\gcd(u,m)$.  Existence of $g$ implies that $d$ sums to
zero on every shift orbit, hence $c\mid s$.  Therefore the interval
$[0,s)$ contains exactly $s/c$ sites from each of the $c$ orbits.  Adding a
constant on any orbit changes the interval sum by the same fraction $s/u$ of
the total sum, so the displayed difference is independent of orbit constants.
It remains to check one particular solution.  Set one site of each orbit to
zero and define the remaining values recursively by $g_{i+m}-g_i=d_i$.
Telescoping the four atoms in $d$ over the $c$ orbits gives interval excess
`-1`.  This proves the identity; an exhaustive symbolic check of this
telescoping for all $(u,m,s)$ with orbit-balanced $d$ found no exceptions.

Applying the lemma with $r=0$ gives

```math
P_r(s)=\frac{s z}{u}-1,
```

which proves the resonance identity and closes the one-surplus zero-free
$H_s=2$ branch.

The one-surplus $H_s>2$ branch appears to be only a short-row degeneracy in
the optimized positive-multiplier data.  In the checked exact rows, it occurs
only for $u=2$; the smallest contribution is already

```math
\left(\frac23\right)(2^3-2)=4.
```

Thus it is far from the threshold.  For the proof, this case can be separated
early: if the single surplus has height at least $3$, the extra factor
$2^{H_s}-2$ supplies enough margin under the same min/max prefix inequalities;
the exact $u=2$ classification may be the cleanest way to dispose of the
only optimized examples.

## Zero-Free Multi-Surplus Reduction

The remaining zero-free profiles have at least two surplus times.  Exact
enumeration suggests that this branch is also comfortably away from the unit
threshold.  In checked positive-multiplier rows:

- every multi-surplus zero-free profile had at least one individual surplus
  term greater than `1`;
- even the first two surplus terms, in time order, had sum greater than `1`;
- the smallest first-two-surplus sum was $40/27$.

The smallest total multi-surplus zero-free slacks were:

```text
H=1221, row (u,z)=(5,3):
  terms 8/9 + 32/27 = 56/27.

H=22, row (u,z)=(3,2):
  terms 4/3 + 8/9 = 20/9.

H=1121211, row (u,z)=(8,5):
  terms 32/27 + 256/243 = 544/243.
```

The first-two-surplus lower bound is the clean target:

```math
T_{a_1}+T_{a_2}>1,
\qquad
T_t=\left(\frac23\right)^t2^{P_r(t)}(2^{H_t}-2),
```

where $a_1<a_2$ are the first two times with $H_t\ge2$.  If proved, it closes
the entire zero-free multi-surplus branch without needing to understand the
later tail.

This appears to be another finite first-passage statement.  Before $a_1$,
the height path is exactly $H_t=1$.  If $T_{a_1}$ is small, then the first
surplus occurs early with low accumulated zero weight; but the path must stay
above zero and return to one after that surplus, forcing a second surplus soon
enough, with enough weight, to push $T_{a_1}+T_{a_2}$ above one.  The worst
observed local pattern is consecutive low surpluses with terms

```math
\frac89+\frac{16}{27}=\frac{40}{27}.
```

So the zero-free proof is now reduced to two local combinatorial estimates:

1. one-surplus resonance via the sparse coboundary lemma;
2. first-two-surplus lower bound for multi-surplus paths.

An independent review in `tmp/rho-ladder-review-2026-05-27.md` suggested a
possible shortcut: perhaps the minimum primitive slack in a positive row is
exactly the block multiplier

```math
\lambda=\frac{2^{u+z}}{3^u}.
```

Exact checks show this is not correct as stated.  For example:

```text
row (u,z)=(5,3):
  lambda = 256/243,
  minimum optimized slack = 56/27.

row (u,z)=(10,6):
  lambda = 65536/59049,
  minimum optimized slack = 256/243.

row (u,z)=(6,4):
  lambda = 1024/729,
  minimum optimized slack = 32/27.
```

So the multiplier conjecture does not shorten the proof directly.  The useful
takeaway from the review is instead qualitative: the near-boundary rows are
Beatty/Christoffel-like and the zero-free one-surplus cases are the sharp
primitive obstruction.

A larger random stress test of the multi-surplus formulation also supports the
cleaner target above.  Across 14,973 zero-free multi-surplus samples in larger
positive rows, no profile had all surplus terms at or below `1`.  The smallest
observed maximum individual surplus term was

```math
\frac{1024}{729}>1.
```

Thus the multi-surplus branch may admit the still simpler estimate:

> If a zero-free profile has at least two surplus times, then some surplus
> term $T_t$ is already greater than `1`.

This would close the multi-surplus case immediately and is stronger than the
first-two-surplus sum bound.  The first-two bound remains a backup because it
has a visible local minimum $40/27$ and may be easier to prove by a
first-passage argument.

The data has an even cleaner formulation.  Since

```math
2^{H_t}-2\ge 2^{H_t-1}\qquad(H_t\ge2),
```

a surplus term is greater than `1` whenever

```math
P_r(t)+H_t-1\ge \frac{t z}{u}.
```

Using $H_t=P_q(t)-P_r(t)$, this is simply

```math
P_q(t)-1\ge \frac{t z}{u}.
```

Therefore the zero-free branch would be closed by the following **heavy
surplus lemma**:

> If $H_t>0$ for all $1\le t<u$ and $H$ has at least one surplus time
> $H_t\ge2$, then some surplus time satisfies
> $P_q(t)-1\ge tz/u$.

Indeed, at such a time,

```math
T_t
=
\left(\frac23\right)^t2^{P_r(t)}(2^{H_t}-2)
\ge
\left(\frac23\right)^t2^{P_q(t)-1}
\ge
\left(\frac{2^{1+z/u}}{3}\right)^t
>1.
```

An exact scan of 80,720 zero-free surplus profiles found no counterexample to
this heavy-surplus lemma.  The one-surplus $H_s=2$ case proves it with
equality by the sparse coboundary identity above:

```math
P_q(s)-1=P_r(s)+1=\frac{s z}{u}.
```

So the zero-free proof can now be phrased as one combinatorial statement:
some surplus of the positive bridge must be heavy in the $q$-prefix sense.  The
one-surplus case is essentially proved by coboundary rigidity; the remaining
multi-surplus case is to show that if several surplus heights occur, at least
one of their $q$-prefixes reaches this same heavy threshold.

The heavy-surplus lemma has a useful centered-walk reduction.  Define

```math
A_t=uP_q(t)-tz,\qquad B_t=uP_r(t)-tz.
```

Because $q$ is a centered-walk minimum and $r$ is a centered-walk maximum,

```math
A_t\ge0,\qquad B_t\le0,
\qquad A_t-B_t=uH_t.
```

The heavy condition is simply

```math
A_t\ge u
```

at some surplus time $H_t\ge2$.

First, nonbalance forces the $q$-path to reach this height somewhere.  If
$A_t<u$ for every $1\le t<u$, then

```math
0\le uP_q(t)-tz<u,
```

so $P_q(t)=\lceil tz/u\rceil$ for every $t$.  Thus the $q$-rotation is the
upper mechanical gap word

```math
g_{q+t}=\left\lceil\frac{(t+1)z}{u}\right\rceil
       -\left\lceil\frac{t z}{u}\right\rceil,
```

hence the necklace is balanced.  Therefore every nonbalanced zero-free profile
has some time with $A_t\ge u$.

If such a time also has $H_t\ge2$, the heavy-surplus lemma is proved.  The
only remaining case is:

```math
A_t\ge u,\qquad H_t=1.
```

Then $B_t=A_t-uH_t\le0$ gives $A_t=u$ and $B_t=0$.  So this exceptional time
is simultaneously:

- an exact one-row lift of the $q$ path above its minimum; and
- a return of the $r$ path to its maximum plateau.

Exact scans found no case where all times with $A_t\ge u$ are of this plateau
type and no heavy surplus exists.  The remaining proof target is therefore a
plateau-excursion lemma:

> In a positive zero-free bridge, if the $q$-path reaches level $u$ only at
> times with $H_t=1$ (equivalently simultaneous $r$-maximum returns), then some
> intervening excursion contains a surplus time with $A_t\ge u$.

This is narrower than the original heavy-surplus lemma.  It is purely a
statement about the two centered prefix paths $A,B$ and the positive bridge
$H=(A-B)/u$; it no longer involves the exponential weights.

## Conditional Value For Collatz

It is worth keeping perspective on what this theorem would and would not
prove.  The local ladder theorem is a fixed-row numerator-geometry statement.
It says that, within a row, nonbalanced gap necklaces admit local moves that
increase the cyclic numerator minimum, and that the balanced
Christoffel/Sturmian necklace is the unique local endpoint for this ascent.

That would be meaningful, but limited:

- It does **not** prove boundedness or rule out integer cycles by itself.
- It does **not** control the denominator
  $D(n,u)=2^n-3^u$ except through fixed-row comparison.
- It does **not** make divisibility likely or unlikely on its own.

The integer cycle condition is the arithmetic condition

```math
\rho_k(b)=x_kD(n,u)
```

for a suitable cyclic root $k$ and positive integer $x_k$; equivalently
$D(n,u)\mid\rho_k(b)$.  The local ladder theorem only organizes the numerator
side of this equation.  It says where large cyclic numerators live and how
they are approached by local balancing moves.  The hard integer question is
whether those structured numerator values are ever absorbed by the denominator.

This interacts naturally with the dyadic/Haar analysis in
`rho-dyadic-affine-cascade.md`.  That thread says that rooted $\rho$ values
have a dyadic affine cascade structure:

- layer means are stable after normalization;
- typical branches contract;
- high moments and right tails are carried by rare zero-heavy histories;
- Haar/Walsh recurrences are exact and native to the construction.

Together, the two pictures suggest the following conditional understanding of
$\rho$:

1. **Distributional side.**  The dyadic cascade explains why large rooted
   numerator values are rare, tail-driven, and non-Gaussian.  It gives a
   probabilistic/recursive model for where numerator mass lives.
2. **Cyclic fixed-row side.**  The local ladder theorem would explain which
   cyclic gap structures maximize the minimum numerator under rotations:
   recursively balanced Christoffel/Sturmian necklaces.
3. **Integer side.**  A Collatz cycle needs the numerator geometry to coincide
   with denominator divisibility, $D\mid\rho_k$.  This is an arithmetic
   absorption problem layered on top of the numerator geometry.

So the theorem is worth proving if the goal is structural understanding of
$\rho$: it would give a precise fixed-row extremal geometry for the lesser
understood numerator.  It should not be oversold as a direct attack on the
integer problem, but it may still give information about the integer condition
because $D\mid\rho_k$ is a condition on this same structured numerator, not an
external random label.  The next useful bridge after proving it would be to
ask:

- how often do the Christoffel/high-numerator neighborhoods satisfy
  $D\mid\rho_k$ or have unusually large $\gcd(D,\rho_k)$?
- does the dyadic tail structure correlate with denominator absorption, or
  does it give a model in which absorption can be estimated or bounded?
- do local ladder moves preserve, destroy, or randomize residue classes
  modulo $D$?

This gives a concrete research split.  The local ladder theorem can close the
geometric/numerator half.  The integer Collatz obstruction then becomes a
residue-distribution problem over the structured high-$\rho$ region, not a
vague interaction between dynamics and size.

There are at least three channels where $\rho$ structure could feed back into
the integer condition:

1. **Recurrence modulo $D$.**  The rotation recurrence and the dyadic affine
   recursion can be reduced modulo $D$.  This may reveal invariant sublattices,
   forbidden residue classes, or residue mixing rates for $\rho_k \bmod D$.
2. **Local move residues.**  Adjacent gap transfers change rooted numerators by
   explicit signed monomials such as $2^a3^r$, plus one boundary shock.  Along
   a local-ladder ascent path, the residues of $\rho_{\min}$ do not move
   arbitrarily; they follow a structured walk modulo $D$.
3. **Extremal-region filtering.**  If high $\rho_{\min}$ words concentrate near
   Christoffel/Sturmian necklaces, then the integer condition can be tested on
   a much smaller structured family and its low-radius perturbations.  Large
   numerator size alone does not imply divisibility, but structural
   concentration may make absorption either visibly rare or visibly organized.

This is the main reason the local ladder theorem remains interesting even if
its direct dynamical consequence is limited: it may turn $D\mid\rho$ from a
global search over words into a residue problem on recursively balanced
numerator structures and their controlled defects.

## Assuming The Theorem: Arithmetic Absorption Target

If the local ladder theorem is assumed true, the highest-value next target is
not another size estimate for $\rho_{\min}$.  The theorem already organizes
where fixed-row numerator height lives: near the balanced
Christoffel/Sturmian endpoint and its controlled local defects.  The immediate
Collatz-facing question is therefore:

```math
D(n,u)\mid \rho_k(b)
```

or, more flexibly, how large $\gcd(D(n,u),\rho_k(b))$ can be inside the
structured high-$\rho_{\min}$ region.

This is an arithmetic absorption problem.  For each fixed row $(n,u)$:

1. factor $D=2^n-3^u$;
2. compare residues $\rho_k(b)\bmod q$ for prime factors $q\mid D$ over:
   all primitive necklaces, top-floor/high-$\rho_{\min}$ necklaces, and
   low-radius AB/Christoffel perturbation shells;
3. separate primitive necklaces from imprimitive repeats, since repeated
   lower-period words can create large apparent absorption that is not evidence
   for a new primitive integer cycle;
4. ask whether denominator absorption is enriched, depleted, or essentially
   random inside the theorem's high-numerator region.

Initial small-row probes suggest the cleanest formulation is factor-by-factor:

- Small factors behave close to random residue classes even in high-floor
  neighborhoods.  For example, in primitive row $(18,11)$ with
  $D=11\cdot7727$, the hit rate modulo $11$ is about $1/11$ across exact,
  random, and AB-shell samples.
- Large factors are often absent from primitive high-floor neighborhoods at
  this scale.  In primitive rows $(15,9)$ and $(18,11)$, the large factors
  $2617$ and $7727$ do not divide any rooted cyclic numerator found in the
  exact primitive necklace universe.  In row $(20,12)$, the large factor
  $1753$ appears only away from the top floor in exact primitive data.
- Imprimitive repeats can dominate unfiltered shell statistics.  In rows
  $(15,9)$ and $(20,12)$, a period-lifted AB word gives a very high
  $\gcd(D,\rho)$ signal.  This is useful structurally but must be excluded
  when looking for primitive integer-cycle evidence.

So the best conditional research target is a **structured denominator
absorption profile**:

```math
b \mapsto \left(\frac{\rho_{\min}(b)}{\rho_{\min,\text{AB}}},
                 \gcd(D(n,u),\rho_{\min}(b))\right)
```

computed over primitive necklaces and local-ladder shells.  A negative result
would still be meaningful: it would say that numerator extremality and
denominator divisibility are largely orthogonal, even after the numerator
geometry is understood.  A positive result would be stronger: it would expose
a new arithmetic channel where local balancing structure constrains residues
modulo factors of $D$.

## δ-Dynamics Audit for Zero-Return Block Profiles

*(Proof agenda item 2.  Tool: `tools/probe_delta_dynamics.py`.  Date: 2026-06-23.)*

For a zero-return block of primitive period $U$, a **profile** is an admissible
sequence $(p_s, \delta_s)_{s=0}^U$ with:

- $p_0=\delta_0=0$, $\delta_U=0$;
- $p_{s+1}-p_s\in\{0,1\}$, $\delta_{s+1}-\delta_s\in\{-1,0,1\}$;
- $\delta_s\ge1$ for $1\le s<U$ (no inner zero returns).

The **Formula N LHS** for the block is

```math
\mathrm{LHS}(p,\delta,U)
=
\sum_{s=1}^{U-1}
\frac{2^{p_s+s-1}(2^{\delta_s}-2)}{3^s}.
```

**Corrected threshold.** The per-block charge satisfies

```math
\frac{E_m}{W_{mU}}
=
-1+2\,\mathrm{LHS}(p,\delta,U),
```

so $E_m<0$ if and only if $\mathrm{LHS}<\tfrac{1}{2}$.  (Earlier drafts of this
document stated $-2+2\,\mathrm{LHS}$ and threshold $<1$, which are both off by
one: the boundary term $W_{mU}(2^{\Delta_{mU}}-2)=-W_{mU}$ counts once, not
twice.  The corrected formula is $-1+2\,\mathrm{LHS}$.)

### Binary profile audit (U = 2 and 3)

For binary gap necklaces ($g_i\in\{0,1\}$), the δ-step is
$\delta_{s+1}-\delta_s = g_{q+s}-g_{r+s}\in\{-1,0,1\}$.

**Claim.** For $U=2$, the unique binary zero-return block profile has
$\delta_\mathrm{inner}=(1)$.

**Proof.** Starting from $\delta_0=0$, the inner constraint $\delta_1\ge1$
forces $\delta_1=1$.  Returning to $\delta_2=0$ in one step is exactly a
$-1$ move.  No other choice exists.

**Claim.** For $U=3$, the unique binary zero-return block profile has
$\delta_\mathrm{inner}=(1,1)$.

**Proof.** $\delta_1=1$ is forced.  From $\delta_1=1$ one can reach $\delta_2=0,1,2$.
Only $\delta_2=1$ allows $\delta_3=0$ in one step.  $\delta_2=0$ is an inner zero return
(forbidden).  $\delta_2=2$ cannot return to $0$ in one binary step.

In both cases $\delta_\mathrm{inner}$ is all-ones, so
$2^{\delta_s}-2=0$ for every inner $s$ and $\mathrm{LHS}=0<\tfrac12$: the
all-ones profile is always a negative block.

**For $U\ge5$**, positive profiles exist.  The enumeration finds profiles such
as $\delta_\mathrm{inner}=(1,2,2,1)$ for $U=5$, whose LHS exceeds $\tfrac12$
(non-negative block).  These arise from "mountain" height sequences in the
$\delta$-path.

### Summary of agenda item 2

1. For binary necklaces with $U\in\{2,3\}$, every zero-return block has
   all-ones inner $\delta$, giving $\mathrm{LHS}=0$ (maximally negative).
2. For $U\ge5$, non-negative zero-return blocks exist; the all-ones variant
   remains the worst case.
3. The relevant sub-family for the proof is therefore **all-inner-ones
   necklaces**, defined below.

## Boundary Reduction for All-Inner-Ones Necklaces

A necklace $g$ is **all-inner-ones** if $\Delta_t=1$ for every non-resonant
step $t$, i.e.\ $U\nmid t$ and $1\le t<u$.  Equivalently, every interior
position of every inter-zero-return block has height exactly $1$.

For such necklaces the non-resonant non-negativity terms vanish:
$2^{\Delta_t}-2=0$ at every $t$ with $\Delta_t=1$.  The global sum collapses to
the resonant boundary:

```math
G
=
A_q-2A_r
=
\sum_{t=1}^{u-1}W_t(2^{\Delta_t}-2)
=
\sum_{m=1}^{d-1}
W_{mU}(2^{k_m}-2),
```

where $k_m=\Delta_{mU}$ and $u=dU$, $z=dZ$.

**Zero-return weight exactness** (already in the doc at the "Weight Exactness"
section) gives $W_{mU}=3^{u-1}\lambda_0^m$ at positions where $k_m=0$.
For general resonant positions the weight is

```math
W_{mU}
=
2^{mU}3^{u-1-mU}2^{P_r(mU)}
=
3^{u-1}\lambda_0^m\cdot 2^{\widetilde E_m},
```

where $\widetilde E_m=P_r(mU)-mZ\le0$ is the r-corridor deviation from its
exact quota.  At actual zero returns ($k_m=0$): $P_r(mU)=mZ$ is forced, so
$\widetilde E_m=0$ exactly.

The **boundary reduction formula** is therefore

```math
\boxed{
G
=
3^{u-1}
\sum_{m=1}^{d-1}
\lambda_0^m\cdot2^{\widetilde E_m}\cdot(2^{k_m}-2).
}
```

Each term decomposes as:

| $k_m$ | $\widetilde E_m$ | sign of term |
|-------|---------|------|
| $0$ (zero return) | $0$ (forced) | $-\lambda_0^m$ |
| $1$ | $\le0$ | $0$ (neutral) |
| $\ge2$ (surplus) | $\le0$ | $\ge 0$ |

Proving $G>0$ for a nonbalanced all-inner-ones necklace with $\lambda_0>1$
reduces to showing the surplus boundary terms dominate the zero-return losses.

## Algebraic Verification for Row (U=3, Z=2)

For the primitive row $(U,Z)=(3,2)$, $\lambda_0=2^5/3^3=32/27>1$.

For $d=2$ (one interior boundary, necessarily a zero return $k_1=0$):

```math
G/3^5
=
\lambda_0(2^0-2)
=
-\lambda_0.
```

This is negative.  There is no surplus term.  However, for $d=2$ there is only
one boundary point so there can be no nonbalanced all-inner-ones necklace with a
single zero return: the zero-return forces a repeated primitive block
which is cyclically balanced.

For $d=3$ (two interior boundaries, one zero return at $m=1$ and one non-zero
return at $m=2$, or both zero returns): the only nonbalanced all-inner-ones
necklace in exact enumeration has $(k_1,k_2)=(1,2)$ with
$(\widetilde E_1,\widetilde E_2)=(0,-1)$.  Computation gives:

```math
G/3^8
=
\lambda_0^1\cdot1\cdot0
+\lambda_0^2\cdot\tfrac12\cdot2
=
\lambda_0^2
>0.
```

For $d=4$ (three interior boundaries), exact necklace enumeration finds the
following distinct all-inner-ones boundary configurations:

**Case $(k_1,k_2,k_3)=(0,2,2)$, $(\widetilde E_1,\widetilde E_2,\widetilde E_3)=(0,-1,-1)$:**

```math
G/3^{11}
=
\lambda_0(-1)+\lambda_0^2\cdot\tfrac12\cdot2
+\lambda_0^3\cdot\tfrac12\cdot2
=
\lambda_0(-1+\lambda_0+\lambda_0^2)
=
\lambda_0(\lambda_0^2+\lambda_0-1).
```

Positive for $\lambda_0>\frac{\sqrt5-1}{2}\approx0.618$.  Since $\lambda_0=32/27>1$,
this is positive.

**Case $(k_1,k_2,k_3)=(2,0,2)$, $(\widetilde E_1,\widetilde E_2,\widetilde E_3)=(-1,0,-1)$:**

```math
G/3^{11}
=
\lambda_0\cdot\tfrac12\cdot2
+\lambda_0^2(-1)
+\lambda_0^3\cdot\tfrac12\cdot2
=
\lambda_0(1-\lambda_0+\lambda_0^2)
=
\lambda_0(\lambda_0^2-\lambda_0+1).
```

Positive for all real $\lambda_0$ (the discriminant of $\lambda_0^2-\lambda_0+1$
is $1-4=-3<0$, so no real roots).

**Case $(k_1,k_2,k_3)=(1,1,2)$, $(\widetilde E_1,\widetilde E_2,\widetilde E_3)=(0,0,-1)$:**

```math
G/3^{11}
=
0+0
+\lambda_0^3\cdot\tfrac12\cdot2
=
\lambda_0^3.
```

Positive always.

In all cases $G>0$ for $\lambda_0>1$.  Numerically:

```text
d=2 k=[2]         Et=[-1]:     G/3^5   = 32/27            ≈ 1.185
d=3 k=[1,2]       Et=[0,-1]:   G/3^8   = 1024/729         ≈ 1.405
d=4 k=[0,2,2]     Et=[0,-1,-1]:G/3^11  = 37088/19683      ≈ 1.884
d=4 k=[2,0,2]     Et=[-1,0,-1]:G/3^11  = 28448/19683      ≈ 1.445
d=4 k=[1,1,2]     Et=[0,0,-1]: G/3^11  = 32768/19683      ≈ 1.665
```

All verified by direct substitution.

### Signed geometric sum reduction (row U=3, Z=2)

Exact enumeration of all nonbalanced all-inner-ones necklaces for $d=2,3,4,5$
in row $(U,Z)=(3,2)$ reveals a clean structural constraint on the
$(\widetilde E_m, k_m)$ pairs:

- $\widetilde E_m \in \{-1, 0\}$ only (no other values observed).
- $k_m \in \{0, 1, 2\}$ (binary step constraint forces this).
- The four occurring pairs and their contributions to $G/3^{u-1}$:

| $(k_m, \widetilde E_m)$ | $2^{\widetilde E_m}(2^{k_m}-2)$ | effect |
|---|---|---|
| $(0,0)$ | $-1$ | $-\lambda_0^m$ |
| $(1,-1)$ | $0$ | neutral |
| $(1,0)$ | $0$ | neutral |
| $(2,-1)$ | $+1$ | $+\lambda_0^m$ |

Neutral ($k_m=1$) terms contribute zero regardless of $\widetilde E_m$.  The
formula therefore reduces to a **signed geometric sum**:

```math
G/3^{u-1}
=
\sum_{\{m : k_m=2\}}\lambda_0^m
-
\sum_{\{m : k_m=0\}}\lambda_0^m.
```

Two additional structural facts hold in every nonbalanced all-inner-ones necklace
observed for $(U,Z)=(3,2)$, $d\le5$:

**Fact A.** The last boundary has $k_{d-1}=2$ and $\widetilde E_{d-1}=-1$.

**Fact B.** At most one position $m\in\{1,\ldots,d-2\}$ has $k_m=0$.

Given Facts A and B: if there is no zero-return position, $G/3^{u-1}=\lambda_0^{d-1}+\cdots>0$.
If there is one zero-return at $m_0<d-1$:

```math
G/3^{u-1}
\ge
\lambda_0^{d-1}-\lambda_0^{m_0}
=
\lambda_0^{m_0}(\lambda_0^{d-1-m_0}-1)
>0
\qquad(\lambda_0>1,\;d-1-m_0\ge1).
```

This gives a complete positivity proof for the row $(U,Z)=(3,2)$ conditional
on Facts A and B.  Both facts are verified computationally for $d\le5$ but not
yet proved in general.  The structural reason for Fact A is that the necklace
must close cyclically ($\Delta_0=\Delta_u=0$) with $\widetilde E_{d-1}=-1$
forcing the last block to consume all remaining r-corridor deficit; the reason
for Fact B is that each zero-return imposes a simultaneous resonance on both q
and r corridors, and the primitive quotient $(U,Z)=(3,2)$ with $\gcd(3,2)=1$
allows at most one such resonance in the interior before the closing surplus
takes over.  Independent review (Move 3) has been requested on these two claims.

### Move 3 review synthesis (2026-06-24)

Independent review (`tnh_gen_local_ladder_move3_boundary_reduction_gpt55_128k_20260623.md`)
sharpened the structural picture substantially.

**Key reformulation.** With $s_m=k_m-1\in\{-1,0,1\}$, the boundary sum is

```math
G/3^{u-1}
=
\sum_{m=1}^{d-1}s_m\lambda_0^m
=:
F(\lambda_0).
```

**Abel summation and suffix dominance.** Define partial tail sums
$C_j=\sum_{m=j}^{d-1}s_m$.  Abel summation gives

```math
F(\lambda_0)
=
C_1\lambda_0
+\sum_{j=2}^{d-1}C_j(\lambda_0^j-\lambda_0^{j-1}).
```

For $\lambda_0>1$: if all $C_j\ge0$ with at least one strict, then $F>0$.
**Suffix dominance** ($C_j\ge0$ for all $j$) is weaker than Claims A+B and
sufficient for positivity.  Claims A and B imply it, but suffix dominance allows
more general patterns such as multiple zero returns provided each is balanced by
later surplus.

**Coboundary structure.** The all-inner-ones condition is equivalent to a binary
shifted-word equation.  Rotating $r=0$ and writing $h=q-r\pmod{3d}$, the
constraints are

```math
a_{i+h}-a_i=c_i,
\qquad
c_{3m-1}=k_m-1,\qquad c_{3m}=1-k_m,\qquad c_{3m+1}=0,
```

with $a_i\in\{0,1\}$ and $\sum a_i=2d$.  On each orbit of the cyclic shift by
$h$, solvability requires the orbit sum of $c_i$ to be zero, and the binary
constraint requires the cumulative $c$-heights to have **range at most 1** on
every orbit.  This finite certificate is the key algebraic handle.

**What the review established:**

1. Facts A and B do not follow from cyclic closure alone.  Showing $k_{d-1}=2$
   requires a global invariant: likely the shift-cycle/range/density
   obstruction.
2. Two simultaneous exact quota returns ($k_{m_0}=k_{m_1}=0$) force the two
   shifted windows to have exact density $2/3$; the review identifies this as
   potentially forcing balance or periodicity, but notes this is a new invariant
   not yet in the packet.
3. The suffix dominance target is more natural for this problem than Claims A+B.

**Recommended next steps from review:**

- *Move 1 (blackboard)*: Prove the shift-cycle range lemma — on every
  $h$-orbit, if the cumulative $c$-heights have range $>1$ then no binary
  solution exists.  This may exclude $k_{d-1}=0$ or multiple zeros.
- *Move 2 (blackboard)*: Replace Claims A+B directly with suffix dominance and
  prove it from the coboundary/density constraint.
- *Comp check 1*: SAT search for boundary words with $d\le30$, shift $h$,
  density $2d$, $e_m\le0$; search for $k_{d-1}\ne2$, double zeros, suffix
  non-dominance.
- *Comp check 2*: Extract minimal forbidden patterns and first failing
  certificates (cycle-sum, range, density, corridor).

The computational check is implemented in
`tools/probe_coboundary_sat.py` (see next section).

### Plateau optimization as the missing invariant for Fact A (2026-06-24)

Coboundary SAT enumeration (without plateau optimization) finds many boundary
sequences with $k_{d-1}\ne2$ that satisfy both corridor constraints — this
appears to contradict Fact A.  Investigation of one such case reveals why the
apparent contradiction is spurious.

**Example.** Take the necklace $g=(0,1,0,1,1,1,0,1,1)$ with $d=3$, $u=9$,
$z=6$.  The max-walk has two positions with $S=S_{\max}$: roots $r=0$ and $r=6$.
For each plateau root, compute $A_r$ and the boundary sequence:

| $r$ | $A_r$ | $k=(k_1,k_2)$ | $\widetilde E$ | $G=A_q-2A_r$ |
|---|---|---|---|---|
| $r=0$ | $49742$ | $(2,1)$ | $(-1,0)$ | $7776$ |
| $r=6$ | $49022$ | $(1,2)$ | $(0,-1)$ | $9216$ |

The **plateau optimization** in the local-ladder theorem defines $r=\arg\min A_r$
among all max-walk positions.  Here $A_6=49022 < A_0=49742$, so the theorem
uses $r=6$, giving boundary sequence $(1,2)$ with $k_{d-1}=2$.

The choice $r=0$ with $k=(2,1)$ is algebraically consistent with both corridor
constraints, but it is **not** the plateau-optimized root.  The coboundary SAT
tool (without plateau filter) discovers both; the actual theorem only uses the
minimizer.

**Why this is the correct insight for Fact A.** The coboundary SAT "violations"
($k_{d-1}\ne2$ cases) correspond exactly to non-minimizer max-walk roots.  The
plateau-optimized root — the one that actually appears in the local-ladder proof
— always yields $k_{d-1}=2$ in all cases checked through $d=5$.

**What remains to prove.** Given a necklace with multiple max-walk positions, the
minimizer $r^*=\arg\min_{r\in\mathcal{R}} A_r$ (where $\mathcal{R}$ is the set
of all max-walk roots) satisfies $k_{d-1}(r^*)=2$.  Equivalently: no
plateau-optimized root can have $k_{d-1}\ne2$.

**Proof sketch.** Suppose $r^*$ has $k_{d-1}=0$, so the last resonant return is
a zero return: $P_{r^*}(dU)=dZ$ exactly ($\widetilde E_{d-1}=0$, $k_{d-1}=0$).
The zero return at the last boundary means both the $r^*$-walk and the $q$-walk
close at exactly the quota $dZ$ at position $u=dU$.  However, if $r^*$ is a
max-walk root (maximizer of $S$), then any other plateau root $r'$ with
$S(r')=S(r^*)$ differs from $r^*$ by a cyclic shift that must preserve the
max-walk property.  The zero-return condition pins $P_{r^*}(u)=z$ exactly; the
cyclic shift to $r'$ changes the prefix sums, and the minimization $A_{r^*}\le
A_{r'}$ constrains how those prefix sums can differ.

This argument is not yet complete.  The next computational step is to filter
coboundary SAT output to plateau-optimized roots only and verify that all
"violations" disappear.

### Coboundary SAT: full conditions and computational verification (2026-06-24)

The coboundary SAT tool `tools/probe_coboundary_sat.py` was extended with two
additional conditions beyond the corridor constraints:

**Global r-walk ballot.** $S_r(j) = 3P_r(j) - 2j \le 0$ for ALL $j=0,\ldots,3d-1$,
not just at resonant positions.  This is the full "$r=0$ is argmax of $S_r$"
condition; the r-corridor at resonant positions was only the restriction to
$j\equiv 0\pmod{3}$.

**Global q-walk argmin.** $S_r(h) \le S_r(j)$ for all $j$, i.e., $q=h$ is the
global argmin of $S_r$.  The q-corridor at resonant positions was only a
necessary condition; this is the full global condition.

**Balanced necklace filter.** Necklaces periodic with period 3 (period-$U$
repetitions of the primitive quotient block) are excluded, as the local-ladder
theorem is for nonbalanced necklaces only.

With these three conditions added, the coboundary SAT was run through $d=12$
(row $(U,Z)=(3,2)$, plateau-optimized mode).  **Results:**

| statistic | value |
|---|---|
| distinct nonbalanced necklaces found | 777 |
| `k_last_ne_2` | 0 |
| `suffix_fail` | 0 |
| `F_nonpos` | 0 |
| `double_zero` ($\ge 2$ interior zeros) | 576 |

**Interpretation.**

- `k_last_ne_2 = 0`: Fact A ($k_{d-1}=2$) is confirmed computationally for all
  $d\le12$.  The plateau optimization insight (argmin $A_r$ among max-walk roots)
  correctly forces $k_{d-1}=2$; after adding the global walk conditions, no
  spurious violations appear.

- `suffix_fail = 0`, `F_nonpos = 0`: G > 0 for every nonbalanced all-inner-ones
  necklace found through $d=10$.  The signed geometric sum is always positive.

- `double_zero = 127`: Fact B (at most one interior zero) is **false** starting
  at $d=6$.  Some necklaces have 2 or more interior zero-return positions but
  still satisfy suffix dominance and $G>0$.  The correct theorem statement
  requires only suffix dominance, not Fact B.

**Revised proof target.** The computational results upgrade the near-complete
proof to a stronger claim: suffix dominance ($C_j\ge0$ for all $j$) holds
universally for all nonbalanced all-inner-ones necklaces in row $(3,2)$.  This
is sufficient for $G>0$.  Fact B need not be proved; it was an overly-strong
structural observation valid only for small $d$.

**What remains open.** Proving suffix dominance analytically from the coboundary
and global walk conditions.  The global conditions now provide a stronger
algebraic handle than the corridor constraints alone, and may directly yield
a proof of suffix dominance via the coboundary dipole structure.

### Open: generalization to other rows

### Chain-Charging Sanity Rerun (2026-06-24)

Quick rerun:

```bash
uv run python tools/probe_local_ladder_chain_charging.py --max-uz 18
```

Summary:

- all enumerated nonprimitive positive rows with $u+z\le18$ still satisfy
  global positivity:

```math
A_q-2A_r>0;
```

- negative resonant blocks do occur (for example in rows such as $(4,4)$,
  $(6,6)$, $(8,8)$, $(9,9)$), so the per-block charging route remains false;
- every negative block found in this range is repaid by a short cyclic suffix
  of later block charges; no `never_repaid` case was found;
- the largest repayment window seen in this range is $6$ blocks.

This is not a proof, but it supports the current formulation of the hard case:
the theorem is now a chain-level charging / rigidity statement, not a per-block
positivity statement.  The computational question is no longer whether local
negative blocks exist, but whether any zero-return chain can fail to repay
globally without forcing periodic balance.

The signed geometric sum reduction holds for $(U,Z)=(3,2)$.  For general rows
with $k_m$ potentially larger than 2 (non-binary necklaces), the contributions
$2^{\widetilde E_m}(2^{k_m}-2)$ are not simply $\pm1$ and the clean signed-sum
form does not directly apply.  The proof strategy extends if one can show:
(1) the last boundary has a dominant positive contribution; (2) zero-return
losses are each individually dominated by later surplus terms.  This is the
**last-term dominance** hypothesis, supported by computational evidence across
all checked positive-multiplier rows but not yet proved.

### Zero-return block compression (2026-07-09)

This entry records the latest compressed formulation of the zero-return chain
debt.  It should be read after the centered-walk difference identity

```math
A_q-2A_r
=
\sum_{t=1}^{u-1}
W_t(2^{\Delta_t}-2),
\qquad
W_t=2^t3^{u-1-t}2^{P_r(t)}.
```

Let

```math
0=a_0<a_1<\cdots<a_{\ell-1}<u,
\qquad
a_\ell=u
```

be the zero-return chain, so that $\Delta_{a_j}=0$ for $0\le j<\ell$.
Define the open zero-return intervals

```math
I_j=\{a_j+1,\ldots,a_{j+1}-1\}.
```

For each block define

```math
C_j
=
\sum_{t\in I_j}
W_t(2^{\Delta_t}-2)
-
\mathbf{1}_{j\ge1}W_{a_j}.
```

Then

```math
A_q-2A_r=\sum_{j=0}^{\ell-1}C_j.
```

This identity is just a partition of the original sum.  The open intervals
$I_j$ contain all nonzero-return times.  The zero-return losses inside
$1\le t<u$ occur exactly at $a_j$ for $1\le j<\ell$, each contributing
$W_{a_j}(2^0-2)=-W_{a_j}$.  The endpoint $a_0=0$ is outside the original
$t=1,\ldots,u-1$ sum, and $a_\ell=u$ is only a closing marker, so neither is
counted as an interior loss.

Equivalently, for $t=a_j+s$, set

```math
\widehat W_{j,s}
=
\frac{W_{a_j+s}}{W_{a_j}}
=
\left(\frac23\right)^s
2^{P_r(a_j+s)-P_r(a_j)}
```

and

```math
E_j
=
\sum_{s=1}^{a_{j+1}-a_j-1}
\widehat W_{j,s}
(2^{\Delta_{a_j+s}}-2).
```

Then

```math
C_j=W_{a_j}(E_j-\mathbf{1}_{j\ge1}),
```

and the remaining positivity target is

```math
W_{a_0}E_0
+
\sum_{j=1}^{\ell-1}
W_{a_j}(E_j-1)
>0.
```

The normalized weight formula follows from

```math
\frac{W_{a_j+s}}{W_{a_j}}
=
\frac{2^{a_j+s}3^{u-1-a_j-s}2^{P_r(a_j+s)}}
{2^{a_j}3^{u-1-a_j}2^{P_r(a_j)}}
=
\left(\frac23\right)^s
2^{P_r(a_j+s)-P_r(a_j)}.
```

Since the $a_j$ are exactly the zero returns, every $t\in I_j$ satisfies
$\Delta_t>0$.  Hence every internal block contribution is nonnegative:
$\Delta_t=1$ is neutral and $\Delta_t\ge2$ is surplus.  Each block now has
explicit zero-return debt, $\mathbf{1}_{j\ge1}W_{a_j}$, and explicit internal
surplus, $W_{a_j}E_j$.

This formulation is useful because it turns the remaining theorem into a
weighted block repayment statement.  A failed local-ladder inequality would
require the positive internal surpluses in the open intervals to satisfy

```math
W_{a_0}E_0
+
\sum_{j=1}^{\ell-1}
W_{a_j}E_j
\le
\sum_{j=1}^{\ell-1}W_{a_j}.
```

Thus any proof can now focus on zero-return blocks as the primitive accounting
units: either each debt is repaid by later interval surplus, or an unrepaid
chain must force the periodic balanced structure excluded by hypothesis.

The next proof attempts should be tested in increasing strength:

1. **Total block surplus.**  Prove directly that

```math
W_{a_0}E_0+\sum_{j=1}^{\ell-1}W_{a_j}E_j
>
\sum_{j=1}^{\ell-1}W_{a_j}.
```

2. **Prefix or ordered domination.**  After fixing the canonical ordering
   $a_0=0$, test whether there is a natural prefix domination statement

```math
\sum_{j=0}^{k}W_{a_j}E_j
>
\sum_{j=1}^{k}W_{a_j},
```

or a related domination over maximal excursions between repeated plateau
states.

3. **Cycle-average domination.**  Rephrase the target as the weighted average
   inequality

```math
\frac{\sum_j W_{a_j}E_j}{\sum_j W_{a_j}}
>
1-\frac{W_{a_0}}{\sum_j W_{a_j}}.
```

4. **Plateau-optimization inequality.**  Use the special choice

```math
q\in\arg\max_{S_i=\min S}A_i,
\qquad
r\in\arg\min_{S_i=\max S}A_i
```

to force the weighted average of $E_j$ above the debt threshold.  This is the
most plausible closing mechanism: if all zero-return blocks were underfunded,
then shifting to another simultaneous extremal return should improve the
chosen $(q,r)$, contradicting plateau optimization.

### Zero-return block probe smoke results (2026-07-09)

Added `tools/probe_local_ladder_zero_blocks.py` to audit the exact block
compression directly.  The tool enumerates nonbalanced positive-multiplier gap
necklaces, uses the plateau-optimized extremal pair, computes the zero-return
blocks $C_j$ and normalized surplus values $E_j$, and verifies

```math
\sum_j C_j=A_q-2A_r.
```

Focused regression tests are in `tests/test_probe_local_ladder_zero_blocks.py`.

Smoke runs:

| run | rows | necklaces | elapsed | identity failures | $A_q-2A_r\le0$ | negative-$C_j$ necklaces | nonpositive-prefix necklaces |
|---|---:|---:|---:|---:|---:|---:|---:|
| `--max-uz 8` | 5 | 18 | 0.001s | 0 | 0 | 0 | 1 |
| `--max-uz 12` | 14 | 242 | 0.012s | 0 | 0 | 1 | not recorded in console |
| `--max-uz 14` | 19 | 997 | 0.064s | 0 | 0 | 4 | recorded in markdown |
| `--max-uz 18` | 35 | 12670 | 1.252s | 0 | 0 | 66 | 533 |

The `--max-uz 18` durable outputs are:

- `working_data/zero_return_blocks_smoke18.csv`
- `working_data/zero_return_blocks_smoke18.md`

Interpretation:

- The exact compression is validated on the small-row panel.
- Global plateau-optimized positivity remains intact on the same range as the
  older chain-charging probe.
- Pointwise block positivity is false: negative $C_j$ appears already in row
  $(6,6)$, for example `g=(0,1,1,2,1,1)` has
  $C=(0,-324,1936)$ and total $A_q-2A_r=1612$.
- Prefix domination is also too strong without further re-rooting or excursion
  selection; 533 necklaces have nonpositive prefix margin by `--max-uz 18`.

### Shifted zero-return pair probe (2026-07-09)

The next GPT-5.5 suggestion was to make plateau optimization visible by
comparing the original extremal pair with shifted zero-return pairs.  For each
zero return $a_j$, define

```math
q_j=q+a_j,\qquad r_j=r+a_j\pmod u.
```

Since $a_j$ is a zero return, $(q_j,r_j)$ is again a simultaneous extremal
pair:

```math
S_{q_j}=\min S,\qquad S_{r_j}=\max S.
```

Plateau optimization therefore implies

```math
A_{q_j}\le A_q,\qquad A_{r_j}\ge A_r.
```

Define

```math
D_j=A_{q_j}-2A_{r_j}.
```

The probe now outputs the shifted table fields:

- `D_shifts`: the values $D_j$;
- `Aq_drops`: $A_q-A_{q_j}$;
- `Ar_raises`: $A_{r_j}-A_r$;
- `D_minus_next`: $D_j-D_{j+1}$, cyclically;
- `prefix_C_before`: $\sum_{h<j}C_h$;
- candidate sign-match counts for:
  - Candidate A: $D_j-D_{j+1}$ has the same sign as $C_j$;
  - Candidate B: $D_0-D_j$ has the same sign as $\sum_{h<j}C_h$.

Fresh smoke run:

```bash
uv run python tools/probe_local_ladder_zero_blocks.py \
  --max-uz 18 \
  --progress-interval 500 \
  --heartbeat-seconds 2 \
  --output-csv working_data/zero_return_blocks_shift_smoke18.csv \
  --output-md working_data/zero_return_blocks_shift_smoke18.md
```

Results:

| statistic | value |
|---|---:|
| rows | 35 |
| necklaces | 12670 |
| elapsed | 1.343s |
| identity failures | 0 |
| $A_q-2A_r\le0$ | 0 |
| plateau shifted-pair violations | 0 |
| Candidate A sign-pattern failures | 12670 |
| Candidate B sign-pattern failures | 620 |

Interpretation:

- The plateau inequalities $A_{q_j}\le A_q$ and $A_{r_j}\ge A_r$ hold on every
  shifted zero-return pair in this panel.  This validates the proposed place
  for plateau optimization to enter.
- Raw Candidate A is false even in trivial one-block cases, so
  $D_j-D_{j+1}$ is not directly sign-controlled by $C_j$.
- Candidate B is also false as a global sign pattern, though it survives many
  rows.  The useful object is therefore not a bare sign rule, but an exact
  identity or inequality for $A_q-A_{q+a_j}$ and $A_{r+a_j}-A_r$.
- On the first negative-block witness `g=(0,1,1,2,1,1)` in row $(6,6)$:

```text
D        = [1612, 428, -460]
Aq_drop  = [0, 592, 1036]
Ar_raise = [0, 296, 518]
C        = [0, -324, 1936]
```

  Plateau optimization is visible in the nonnegative `Aq_drop` and `Ar_raise`
  values, but the remaining algebra must explain how those one-sided drops
  force enough global block surplus.

### Shifted \(A\)-identity verification (2026-07-09)

GPT-5.5 added a shifted-root formula for the exact quantity

```math
A_i-2^pA_{i+a},
\qquad
p=P_i(a),
```

and flagged that it is index-sensitive around the wrapped endpoint.  Added
`tools/probe_shifted_a_identity.py` to compare the displayed identity against
direct computation of $A_i$ and $A_{i+a}$.

The verification caught an off-by-a-factor coefficient in the displayed middle
sum.  The reindexed first sum contributes $(3/2)^a$, so the verified middle
coefficient is

```math
1-\left(\frac32\right)^a,
```

not

```math
1-\frac{3^a}{4^a}.
```

Smoke runs:

| run | cases checked | old-coefficient failures | corrected-coefficient failures |
|---|---:|---:|---:|
| `--max-uz 8` | 456 | 279 | 0 |
| `--max-uz 12` | 12192 | 9305 | 0 |
| `--max-uz 14` | 62924 | 50877 | 0 |

First failure for the old coefficient:

```text
row=(3,2), g=(0,0,2), root=0, shift=1
direct   = -12
old form = -9
correct  = -12
```

Focused tests are in `tests/test_probe_shifted_a_identity.py`.  The corrected
formula is now the one recorded in
`rho-local-ladder-coordinate-bridge-work.md`.

### Barrier-coordinate probe (2026-07-09)

GPT-5.5 proposed a stronger coordinate reframing in terms of the two distances
from the extremal centered-walk barriers:

```math
h_t=S_{q+t}-S_q\ge0,
\qquad
k_t=S_r-S_{r+t}\ge0.
```

Then

```math
\Delta_t=h_t+k_t,
\qquad
P_r(t)=\frac{tz}{u}-k_t.
```

With

```math
B=3^{u-1},
\qquad
\lambda=\frac{2^{u+z}}{3^u}>1,
```

the exact target becomes

```math
A_q-2A_r
=
B\sum_{t=1}^{u-1}
\lambda^{t/u}
\left(2^{h_t}-2^{1-k_t}\right).
```

Thus the mixed zero-return positivity target can be written as

```math
\sum_{\Delta_t\ge2}
\lambda^{t/u}
\left(2^{h_t}-2^{1-k_t}\right)
>
\sum_{\Delta_t=0,\ t\ne0}
\lambda^{t/u}.
```

For each zero-return block, the intrinsic normalized contribution is

```math
\mathcal C_j
=
\sum_{s=1}^{a_{j+1}-a_j-1}
\lambda^{s/u}
\left(
2^{h_{a_j+s}}-2^{1-k_{a_j+s}}
\right)
-
\mathbf{1}_{j\ge1},
```

with

```math
C_j=B\lambda^{a_j/u}\mathcal C_j.
```

Added `tools/probe_local_ladder_barrier_coords.py` to compute these barrier
coordinates, normalized block values, and the proposed plateau transport
inequality.  Every floating barrier margin is cross-checked against the exact
integer value $(A_q-2A_r)/B$.

Smoke run:

```bash
uv run python tools/probe_local_ladder_barrier_coords.py \
  --max-uz 18 \
  --progress-interval 500 \
  --heartbeat-seconds 2 \
  --output-csv working_data/barrier_coords_smoke18.csv \
  --output-md working_data/barrier_coords_smoke18.md
```

Results:

| statistic | value |
|---|---:|
| rows | 35 |
| necklaces | 12670 |
| elapsed | 1.561s |
| barrier identity errors above tolerance | 0 |
| nonpositive normalized margins | 0 |
| necklaces with negative $\mathcal C_j$ | 66 |
| transport inequality failures | 0 |
| barycentric $\sigma_a$ failures | 0 |

Interpretation:

- The barrier-coordinate identity matches the exact integer target across the
  panel.
- The global normalized margin is positive wherever checked.
- Local normalized block positivity is false in the same sense as local
  $C_j$ positivity: row $(6,6)$, `g=(0,1,1,2,1,1)` has normalized blocks
  `[0, -1, 8.74485596707819]`.
- The proposed plateau transport inequality has no failures through
  `--max-uz 18`, making it the strongest current computational signal for
  where plateau optimization can enter a proof.

### Barycentric sigma constants (2026-07-09)

GPT-5.5 simplified the transport inequality further by using

```math
\theta_t=\lambda^{t/u}.
```

For a zero return $a$, define

```math
c_a=\frac{\theta_a-1}{\lambda-1},
\qquad
T_Z=\sum_t Z_t,
\qquad
F_Z(a)=\sum_{t<a}Z_t.
```

The transport inequality

```math
\left(1-\lambda^{-a/u}\right)\sum_{t>a}Z_t
\ge
\left(\lambda^{1-a/u}-1\right)\sum_{t<a}Z_t
```

is equivalent to the barycentric CDF bound

```math
F_Z(a)\le c_aT_Z.
```

Thus the natural slack is

```math
\sigma_a=c_aT_Z-F_Z(a)\ge0.
```

The constants are forced by endpoint geometry in the interval
$1\le\theta\le\lambda$:

```math
c_a=\frac{\theta_a-1}{\lambda-1},
\qquad
1-c_a=\frac{\lambda-\theta_a}{\lambda-1}.
```

The barrier probe now records `theta_values`, `c_values`, `sigma_values`,
`min_sigma`, and four natural gamma-weighted slack sums:

```math
\gamma_a=\theta_a,\quad
\gamma_a=\frac{1}{\theta_a-1},\quad
\gamma_a=\frac{1}{\lambda-\theta_a},\quad
\gamma_a=\frac{1}{(\theta_a-1)(\lambda-\theta_a)}.
```

Updated `--max-uz 18` smoke:

- sigma failures: 0;
- minimum sigma: about `-1.95e-14`, attributable to floating roundoff;
- on the negative-block witness `g=(0,1,1,2,1,1)` in row $(6,6)$:

```text
c      = [0.07217107217107216, 0.16839916839916838]
sigma  = [1.0549450549450547, 2.4615384615384612]
kappa_min = 2/3
```

This reframes the next certificate search: try to express the target margin as
active surplus plus a nonnegative combination of the slacks $\sigma_a$, with
the four gamma families above as first candidates.

### Conceptual pivot after sigma probe (2026-07-09)

The combined probe results clarify the proof route:

```math
\mathcal C_j\ge0
```

is not the right theorem.  Negative normalized blocks occur in the small-row
panel, so local block repayment is false as a pointwise mechanism.

The surviving structural candidate is instead the barycentric transport law:

```math
\sigma_a
=
\frac{\lambda^{a/u}-1}{\lambda-1}
\sum_{t=1}^{u-1}Z_t
-
\sum_{t<a}Z_t
\ge0
```

for every nontrivial zero return $a$.  In words: at simultaneous extremal
returns, the accumulated $Z$-mass before $a$ is at most the affine share of the
total $Z$-mass in the geometric coordinate $\theta=\lambda^{t/u}$.

The next theorem stack should therefore be:

1. Prove $\sigma_a\ge0$ directly from plateau optimization and the shifted
   $A$-difference formula.
2. Use the family of $\sigma_a$ inequalities as a dual certificate for global
   repayment.
3. Show the active surplus plus a nonnegative combination of sigma slacks
   dominates the zero-return debt.

This replaces the older "prove block positivity" framing with a global
distributional domination problem for the $Z_t$ profile.

### Barycentric transport lemma proof (2026-07-09)

The first transport step is now closed, modulo the verified shifted-$A$
identity.

**Barycentric Transport Lemma.**  Let $a$, $0<a<u$, be a nontrivial zero
return for a plateau-optimized extremal pair $(q,r)$.  Define

```math
Z_t=W_t(2^{\Delta_t}-1),
\qquad
T_Z=\sum_{t=1}^{u-1}Z_t,
\qquad
F_Z(a)=\sum_{t<a}Z_t.
```

Then

```math
F_Z(a)
\le
\frac{\lambda^{a/u}-1}{\lambda-1}T_Z.
```

Equivalently,

```math
\sigma_a
=
\frac{\lambda^{a/u}-1}{\lambda-1}
\sum_{t=1}^{u-1}Z_t
-
\sum_{t<a}Z_t
\ge0.
```

Proof sketch.  Since $a$ is a zero return,

```math
S_{q+a}=S_q=\min S,
\qquad
S_{r+a}=S_r=\max S.
```

Thus $q+a$ and $r+a$ are legal plateau roots.  Plateau optimization gives

```math
A_q\ge A_{q+a},
\qquad
A_r\le A_{r+a}.
```

Let

```math
\eta=\lambda^{-a/u}.
```

For the zero-return shift,

```math
P_q(a)=P_r(a)=\frac{az}{u}.
```

Using the verified shifted-$A$ formula, write

```math
A_i=L_i(a)+H_i(a)+U_i(a),
```

where

```math
L_i(a)=\sum_{t=1}^{a-1}T_i(t),
\qquad
H_i(a)=T_i(a),
\qquad
U_i(a)=\sum_{t=a+1}^{u-1}T_i(t).
```

The shifted formula gives

```math
A_{i+a}
=
\eta\bigl(U_i(a)+\lambda(B+L_i(a))\bigr).
```

The minimum-plateau inequality $A_q\ge A_{q+a}$ rearranges to

```math
(1-\eta)U_q-(\eta\lambda-1)L_q
\ge
\eta\lambda B-H_q.
```

The maximum-plateau inequality $A_{r+a}\ge A_r$ rearranges to

```math
(1-\eta)U_r-(\eta\lambda-1)L_r
\le
\eta\lambda B-H_r.
```

At a zero return, $H_q=H_r$.  Comparing the two inequalities gives

```math
(1-\eta)(U_q-U_r)
\ge
(\eta\lambda-1)(L_q-L_r).
```

Since $Z_t=T_q(t)-T_r(t)$,

```math
U_q-U_r=\sum_{t>a}Z_t,
\qquad
L_q-L_r=\sum_{t<a}Z_t.
```

Therefore

```math
\left(1-\lambda^{-a/u}\right)\sum_{t>a}Z_t
\ge
\left(\lambda^{1-a/u}-1\right)\sum_{t<a}Z_t.
```

Setting $\theta_a=\lambda^{a/u}$ and using $Z_a=0$ gives

```math
F_Z(a)
\le
\frac{\theta_a-1}{\lambda-1}T_Z
=
\frac{\lambda^{a/u}-1}{\lambda-1}T_Z.
```

This proves the barycentric transport law.  The remaining proof debt is now the
dual-certificate/global repayment step: use the proved $\sigma_a\ge0$
inequalities to force $A_q-2A_r>0$ in the mixed zero-return case.

### Active repayment split (2026-07-09)

The repayment step separates into distribution plus scale.  The proved
transport lemma is homogeneous in

```math
Z_t=W_t(2^{\Delta_t}-1),
```

so it controls where $Z$-mass can sit but cannot alone prove its total scale.

The target can be rewritten as

```math
A_q-2A_r
=
\sum_t Z_t-\sum_t W_t
=
(A_q-A_r)-A_r.
```

Thus repayment is equivalent to $T_Z>A_r$, or $A_q/A_r>2$.  But neutral sites
with $\Delta_t=1$ have $Z_t=W_t$ and contribute zero to the target, so the
useful mass is

```math
Z_+=\sum_{\Delta_t\ge2}Z_t.
```

Let the zero-return debt be

```math
D_0=\sum_{\Delta_t=0,\ 0<t<u}W_t.
```

On active sites,

```math
W_t(2^{\Delta_t}-2)
=
\kappa_tZ_t,
\qquad
\kappa_t=\frac{2^{\Delta_t}-2}{2^{\Delta_t}-1}
\ge\frac23.
```

Therefore the crude sufficient repayment criterion is

```math
Z_+>\frac32D_0.
```

If this holds, the universal conversion $Y_t\ge(2/3)Z_t$ on active sites pays
all zero-return debt.

The barrier probe now records `active_Z`, `neutral_Z`, `active_Y`, `debt_W`,
`crude_active_margin = active_Z - 1.5 * debt_W`, `neutral_ratio`, and
`kappa_eff`.

Updated `--max-uz 18` smoke:

| statistic | value |
|---|---:|
| crude active repayment failures | 0 |
| max neutral ratio | 0.80944562547096421 |
| minimum effective $\kappa$ | 2/3 |

On the first negative-block witness `g=(0,1,1,2,1,1)` in row $(6,6)$:

```text
active_Z = 14.617283950617285
neutral_Z = 0
debt_W = 3.1111111111111107
crude_active_margin = 9.950617283950619
active_Y = 9.74485596707819
kappa_eff = 2/3
```

This makes the next falsifiable theorem candidate:

```math
\sum_{\Delta_t\ge2}Z_t
>
\frac32
\sum_{\Delta_t=0,\ 0<t<u}W_t.
```

If this crude active bound can be proved from barycentric transport plus
excursion geometry, the mixed zero-return repayment step closes.  If it fails
outside the current range, the fallback target is the exact active repayment
sum with coefficients $\kappa_t$.

### Geometric shortcut check (2026-07-09)

The crude active repayment route suggested a stronger possible shortcut:
perhaps the locations of active terms alone dominate the zero-return debt,
without needing the barrier factors $h_t,k_t$.

Define

```math
M_{\mathrm{geo}}
=
\sum_{\Delta_t\ge2}\lambda^{t/u}
-
2\sum_{\Delta_t=0,\ 0<t<u}\lambda^{t/u}.
```

The barrier probe now records `active_theta` and
`geo_margin = active_theta - 2 * debt_W`, alongside the barrier-weighted
quantities

```math
M_{\mathrm{barrier}}
=
Z_+-\frac32D_0,
\qquad
M_{\mathrm{exact}}
=
\sum_{\Delta_t\ge2}
\frac{2^{\Delta_t}-2}{2^{\Delta_t}-1}Z_t
-
D_0.
```

Updated `--max-uz 18` smoke:

| statistic | value |
|---|---:|
| geometric dominance failures | 3 |
| crude active repayment failures | 0 |
| exact normalized margin failures | 0 |

The worst geometric failure in the unfiltered panel occurs at row $(8,8)$ with
`g=(0,2,0,2,0,2,0,2)`:

```text
active_theta = 15.409236396890718
debt_W = 10.55692729766804
M_geo = -5.704618198445361
active_Z = 23.113854595336075
M_barrier = 7.278463648834016
M_exact = 4.852309099222678
```

But this word is $(0,2)^4$, so it is periodic and belongs naturally to the
lower row $(2,2)$.  Rechecking the same `--max-uz 18` panel after filtering to
aperiodic nonbalanced necklaces gives:

```text
total nonbalanced necklaces = 12670
aperiodic nonbalanced necklaces = 12582
aperiodic geometric failures = 0
aperiodic crude active failures = 0
```

Thus the unfiltered panel rules out the pure location-only geometric shortcut
for repeated representatives in higher row spaces, but it does not rule it out
for the actual aperiodic necklace target.  The robust repayment route should
still keep the barrier amplification in $Z_t$, or use the exact
$\kappa_tZ_t$ active repayment identity.  The positive signal that survives in
the tested aperiodic panel includes both

```math
Z_+>\frac32D_0,
```

and the stronger unweighted condition $M_{\mathrm{geo}}>0$.

### Aperiodic geometric dominance target (2026-07-09)

The periodic nature of the row $(8,8)$ witness changes the proof read.  The
word

```text
g = (0,2,0,2,0,2,0,2)
```

is $(0,2)^4$, so it is not a primitive necklace in the aperiodic sense.  It is
a repeated representative of the lower row $(2,2)$, not a genuine new sample
point for the aperiodic local-ladder theorem.

Thus the main target should split repeated representatives from primitive
necklaces:

1. Project an imprimitive necklace $g=h^m$ to its primitive quotient $h$, or
   handle it by an explicit lift lemma.
2. Prove local-ladder ascent for primitive nonbalanced necklaces, where
   "primitive" means aperiodic as a cyclic word.

In the primitive necklace case, the stronger location-only target is now
plausible again:

```math
\sum_{\Delta_t\ge2}\lambda^{t/u}
>
2\sum_{\Delta_t=0,\ 0<t<u}\lambda^{t/u}.
```

Call this the **Aperiodic Geometric Dominance Lemma**.  It would imply crude
active repayment directly.  On active sites, $\Delta_t=h_t+k_t\ge2$ and
$h_t,k_t\ge0$, hence

```math
2^{h_t}-2^{-k_t}\ge\frac34.
```

Therefore

```math
Z_+
=
B\sum_{\Delta_t\ge2}
\lambda^{t/u}\left(2^{h_t}-2^{-k_t}\right)
\ge
\frac34B
\sum_{\Delta_t\ge2}\lambda^{t/u}.
```

If geometric dominance holds, then

```math
Z_+
>
\frac34B\cdot
2\sum_{\Delta_t=0,\ 0<t<u}\lambda^{t/u}
=
\frac32D_0.
```

The already recorded crude repayment implication then closes the mixed
zero-return margin:

```math
\text{aperiodic geometric dominance}
\Longrightarrow
Z_+>\frac32D_0
\Longrightarrow
A_q-2A_r>0.
```

Current proof debt is therefore sharper:

- prove aperiodic geometric dominance from the zero-return chain, plateau
  optimization, and/or the barycentric slacks $\sigma_a$;
- treat imprimitive repeated representatives by quotient or lift rather than
  as independent higher-row obstructions;
- keep the barrier-weighted repayment identity as the fallback if geometric
  dominance fails outside the current aperiodic panel.

### Polynomial form of geometric dominance (2026-07-09)

The aperiodic geometric dominance target can be written as a one-variable
polynomial evaluation.  Set

```math
\theta=\lambda^{1/u},
\qquad
\lambda^{t/u}=\theta^t.
```

Define

```math
G(x)
=
\sum_{\Delta_t\ge2}x^t
-
2\sum_{\Delta_t=0,\ 0<t<u}x^t.
```

Then geometric dominance is exactly

```math
G(\theta)>0.
```

The path is

```math
\Delta_t=P_q(t)-P_r(t),
\qquad
\Delta_{t+1}-\Delta_t=g_{q+t}-g_{r+t},
\qquad
\Delta_0=\Delta_u=0,
\qquad
\Delta_t\ge0.
```

So the cleanest contrapositive target is:

```math
G(\theta)\le0
\Longrightarrow
g\text{ is imprimitive}.
```

Equivalently, a primitive necklace in the aperiodic sense should force
$G(\theta)>0$.

The immediate derivative diagnostics are:

```math
G(1)
=
\#\{t:\Delta_t\ge2\}
-
2\#\{0<t<u:\Delta_t=0\},
```

and

```math
G'(1)
=
\sum_{\Delta_t\ge2}t
-
2\sum_{\Delta_t=0,\ 0<t<u}t.
```

A direct `--max-uz 18` aperiodic check gives:

```text
aperiodic nonbalanced necklaces = 12582
aperiodic geometric failures = 0
aperiodic cases with G(1) <= 0 = 116
aperiodic cases with G(1) < 0 = 56
aperiodic cases with G(1) = 0 and G'(1) <= 0 = 0
```

Worst aperiodic $G(\theta)$ margin in that panel:

```text
row = (8,8)
g = (0,1,2,0,2,1,0,2)
G(theta) = 0.8797439414723378
G(1) = -2
G'(1) = -2
active times = [1,4,6,7]
zero-return times = [2,3,5]
```

This rules out the simplest multiplicity proof
$G(1)>0$, and also shows that a near-$x=1$ derivative argument is not enough.
The exponential evaluation at the row's actual $\theta>1$ is doing real work.

The next probe should therefore search at larger scale for small positive
$G(\theta)$ among aperiodic necklaces, with adversarial bias toward:

- high zero-return density;
- $G(1)<0$ or small $G(1)$;
- small or negative $G'(1)$;
- repeated-pattern perturbations that remain aperiodic;
- small positive `geo_margin`.

### Aperiodic local block retest (2026-07-09)

The old local block positivity channel was retested under the aperiodic filter
to check whether prior negative blocks were only imprimitive artifacts.

Retest scope: `--max-uz 18`, aperiodic nonbalanced mixed cases only.

| statistic | value |
|---|---:|
| aperiodic mixed cases | 629 |
| cases with negative exact $C_j$ | 65 |
| cases with negative normalized $\mathcal C_j$ | 65 |

Worst exact block:

```text
row = (9,9)
g = (0,0,1,1,1,3,0,2,1)
zero_returns = (0,2,3,9)
exact C blocks = [0, -11664, 487488]
normalized C blocks = [0.0, -1.0, 75.67123914037494]
geo_margin = 22.177107148300564
G(1) = 1
G'(1) = 20
```

Worst normalized block:

```text
row = (6,6)
g = (0,1,1,2,1,1)
zero_returns = (0,1,2,6)
exact C blocks = [0, -324, 1936]
normalized C blocks = [0.0, -1.0, 8.74485596707819]
geo_margin = 3.522633744855968
G(1) = -1
G'(1) = 6
```

The first familiar negative-block witness is itself aperiodic.  Therefore
pointwise local block positivity remains false for the actual primitive
necklace target.  Keep the block decomposition as an accounting identity, not
as a local positivity proof route.  The active route remains global repayment,
with aperiodic geometric dominance as the cleanest current target.

### Near-failure collection for $G(\theta)$ (2026-07-09)

A dedicated near-failure collector now streams every accepted aperiodic mixed
record to CSV during execution and writes best-so-far updates to JSONL.  This
preserves the current worst witnesses even if a sampled run is stopped early.

Recorded fields:

```text
(u,z), g, theta, G(theta), G(1), G'(1),
Delta path, zero set, active set, neutral set,
zero returns, normalized block minimum, nearest-period signature
```

Exhaustive `--max-uz 18` run:

```text
accepted aperiodic mixed records = 629
geometric dominance failures = 0
crude active repayment failures = 0
exact margin failures = 0
G(1) < 0 cases = 56
G'(1) < 0 cases = 1
```

Smallest $G(\theta)$ in the exhaustive panel:

```text
row = (8,8)
g = [0,1,2,0,2,1,0,2]
theta = 4/3
G(theta) = 0.87974394147233781
G(1) = -2
G'(1) = -2
Delta path = [0,2,0,0,2,0,2,2]
zero set = [2,3,5]
active set = [1,4,6,7]
neutral set = []
zero returns = [0,2,3,5,8]
nearest period = 4
nearest period distance = 3
```

This remains the model "theta saves it" witness: both count and derivative
diagnostics point the wrong way, yet the actual row value $G(4/3)$ is positive.

Adversarial sampled run:

```text
requested sample candidates = 10000
accepted aperiodic mixed records = 4860
attempts = 10233
geometric dominance failures = 0
crude active repayment failures = 0
exact margin failures = 0
G(1) < 0 cases = 203
G'(1) < 0 cases = 64
smallest sampled G(theta) = 1.4814814814814814
```

The sampled run found many hard-signature cases with $G(1)<0$ and
$G'(1)<0$, but it did not beat the exhaustive small-panel near-failure.  The
current best evidence still points to a rigidity theorem of the form

```math
G(\theta)\le0
\Longrightarrow
g\text{ is imprimitive}.
```

The nearest-period data suggest that near-failures are often close to repeated
cores, but exact aperiodicity leaves enough $\theta$-weighted active mass to
keep $G(\theta)>0$.

### Excursion rigidity and neutral-mass route (2026-07-10)

The next useful step should be algebraic rather than another probe.  The
current geometric target

```math
G(\theta)
=
\sum_{\Delta_t\ge2}\theta^t
-
2\sum_{\Delta_t=0,\ 0<t<u}\theta^t
>0
```

only sees the coarse active and zero-return sets.  But $\Delta$ is not an
arbitrary nonnegative bridge:

```math
\Delta_t
=
P_q(t)-P_r(t)
=
(S_{q+t}-S_q)+(S_r-S_{r+t}),
```

and

```math
\Delta_{t+1}-\Delta_t
=
g_{q+t}-g_{r+t}.
```

Thus the proof should exploit the full path structure.

Let the zero returns be

```math
0=a_0<a_1<\cdots<a_{\ell-1}<u,
\qquad
a_\ell=u.
```

On each open interval $(a_j,a_{j+1})$, define the shifted excursion

```math
E_j(s)=\Delta_{a_j+s},
\qquad
0\le s\le L_j,
\qquad
L_j=a_{j+1}-a_j.
```

Then

```math
E_j(0)=E_j(L_j)=0,
\qquad
E_j(s)\ge1
\quad(1\le s<L_j).
```

The geometric margin decomposes as

```math
G(\theta)
=
\sum_j
\sum_{\substack{1\le s<L_j\\E_j(s)\ge2}}
\theta^{a_j+s}
-
2\sum_{j=1}^{\ell-1}\theta^{a_j}.
```

Individual excursions can fail to repay their entry debt, as the aperiodic
block retest confirmed.  The global proof should instead explain why too many
low excursions force periodicity.

A height-one corridor is an excursion satisfying

```math
\Delta_a=\Delta_b=0,
\qquad
\Delta_t=1
\quad(a<t<b).
```

On such an interval, the increment sequence

```math
d_t=\Delta_{t+1}-\Delta_t=g_{q+t}-g_{r+t}
```

has all partial sums trapped in $\{0,1\}$.  This says the two gap windows
$g_{q+\cdot}$ and $g_{r+\cdot}$ are almost identical, differing only by a
unit-transport pattern.  Long concatenations of such corridors should force
agreement under the shift $r-q$, hence a period of the necklace.

This suggests the contrapositive route:

```math
G(\theta)\le0
\Longrightarrow
\text{many level-one corridors or early active intervals}
\Longrightarrow
g\text{ is imprimitive}.
```

Equivalently, a primitive necklace should be unable to arrange enough
height-one corridor debt without creating enough $\theta$-weighted active
mass.

The same idea can be phrased in level sets.  Define

```math
L_m(\theta)=\sum_{\Delta_t=m}\theta^t.
```

Then

```math
G(\theta)
=
\sum_{m\ge2}L_m(\theta)-2L_0^\circ(\theta),
```

where $L_0^\circ$ excludes $t=0,u$.  Active mass is the level $\ge2$ mass;
zero-return debt is interior level $0$ mass; neutral sites are exactly level
$1$.

The proved barycentric transport lemma should now re-enter.  If
$G(\theta)\le0$, active geometric support is sparse relative to zero-return
support.  Transport constrains $Z$-mass, not just support.  A violation should
therefore force too much $Z$-mass to sit on neutral sites

```math
\mathcal N=\{t:\Delta_t=1\}.
```

But at a neutral site,

```math
h_t+k_t=1,
```

so the barrier pair is forced to be

```math
(h_t,k_t)=(1,0)
\qquad\text{or}\qquad
(0,1).
```

This is a strong plateau-contact condition.  Excess neutral concentration
should imply alternating extremal contacts, then equality under a nontrivial
cyclic shift, hence imprimitive structure.

The sharpened algebraic target is therefore:

```math
\text{barycentric transport}
+\text{ primitive }\Delta\text{-path}
\Longrightarrow
Z_+>\frac32D_0.
```

A concrete subgoal is a neutral-mass rigidity lemma.  Let

```math
Z_1=\sum_{\Delta_t=1}Z_t,
\qquad
Z_+=\sum_{\Delta_t\ge2}Z_t.
```

Try to prove that if

```math
Z_1\ge cZ_+
```

for a sufficiently large constant $c$, then $g$ is imprimitive.  In the
primitive mixed case, this would bound neutral concentration, leave enough
active mass, and close crude repayment.

Current algebraic plan:

1. Work with the level sets
   $\mathcal Z=\{\Delta=0\}$, $\mathcal N=\{\Delta=1\}$, and
   $\mathcal A=\{\Delta\ge2\}$.
2. Use barycentric transport to restrict where the total $Z$-mass can
   accumulate.
3. Show dominant neutral mass forces repeated level-one corridor contacts.
4. Convert repeated corridor contacts into equality of shifted gap windows,
   hence a period $r-q$.
5. Conclude that primitive necklaces have enough active mass:

```math
Z_+>\frac32D_0.
```

### Corridor skeleton and active-defect reduction (2026-07-10)

The obstruction can be sharpened further by working directly with the
increment path

```math
d_t=\Delta_{t+1}-\Delta_t=g_{q+t}-g_{r+t}.
```

This is the bridge from the $\Delta$-excursion geometry back to the gap
necklace $g$.

Let

```math
0=a_0<a_1<\cdots<a_{\ell-1}<u,
\qquad
a_\ell=u
```

be the zero-return chain.  On a zero-return interval
$[a_j,a_{j+1}]$, call the interval a height-one corridor if

```math
\Delta_{a_j}=\Delta_{a_{j+1}}=0,
\qquad
\Delta_t=1
\quad(a_j<t<a_{j+1}).
```

Then the increment sequence is rigid:

```math
d_{a_j}=1,
\qquad
d_t=0
\quad(a_j<t<a_{j+1}-1),
\qquad
d_{a_{j+1}-1}=-1.
```

Equivalently,

```math
g_{q+a_j}-g_{r+a_j}=1,
\qquad
g_{q+t}=g_{r+t}
\quad(a_j<t<a_{j+1}-1),
\qquad
g_{q+a_{j+1}-1}-g_{r+a_{j+1}-1}=-1.
```

Thus a height-one corridor says that the two shifted gap windows agree
throughout the corridor except for a unit surplus at the entrance and a unit
deficit at the exit.

Let

```math
\tau=r-q\pmod u.
```

Since $d_t=g_{q+t}-g_{r+t}$, this is the cyclic difference equation

```math
g_i-g_{i+\tau}=d_{i-q}.
```

If $d=0$, then $g_i=g_{i+\tau}$ for all $i$, so $g$ is periodic whenever
$\tau\not\equiv0\pmod u$.  In the pure height-one corridor case, $d$ is not
zero but has a signed boundary-measure form:

```math
d_t
=
\sum_j\mathbf 1_{t=a_j}
-
\sum_j\mathbf 1_{t=a_{j+1}-1},
```

with cyclic indexing.  Along every $\tau$-orbit, consistency of
$g_i-g_{i+\tau}=d_{i-q}$ requires

```math
\sum_{m=0}^{L-1}d_{i+m\tau-q}=0.
```

This gives a concrete rigidity target: a pure or near-pure corridor
difference pattern, together with orbitwise balance, should force balanced,
corridor-endpoint, or imprimitive structure.

The all-corridor subcase is already essentially closed by the previous
tight-corridor result:

```math
\Delta_t\in\{0,1\}\quad(0\le t\le u)
\Longrightarrow
g\text{ is balanced/corridor-endpoint, not primitive nonbalanced mixed.}
```

To isolate the true active obstruction, define the corridor skeleton

```math
c_t=
\begin{cases}
1, & t=a_j\text{ for some }j,\\
-1, & t=a_{j+1}-1\text{ for some }j,\\
0, & \text{otherwise},
\end{cases}
```

and the active defect

```math
e_t=d_t-c_t
=
g_{q+t}-g_{r+t}-c_t.
```

Then $e_t=0$ on pure height-one corridors, and $e_t$ is supported only where
an excursion rises above height $1$ or jumps past the height-one skeleton.
Let

```math
E_t=\sum_{s=0}^{t-1}e_s.
```

Inside an excursion, write

```math
\Delta_t=\Delta_t^{\mathrm{corr}}+E_t,
\qquad
\Delta_t^{\mathrm{corr}}\in\{0,1\}.
```

Then

```math
\Delta_t\ge2
\Longleftrightarrow
E_t\ge1
```

inside the corridor skeleton.  Therefore the geometric dominance target is
equivalent to showing that the cumulative active defect has enough weighted
positive support:

```math
\sum_{E_t\ge1}\theta^t
>
2\sum_{\Delta_t=0,\ 0<t<u}\theta^t.
```

This reduces the proof to the **Corridor-Defect Rigidity Lemma**:

```math
\text{If }
\sum_{E_t\ge1}\theta^t
\le
2\sum_{\Delta_t=0,\ 0<t<u}\theta^t,
\text{ then }g\text{ is imprimitive.}
```

Equivalently,

```math
\text{geometric dominance failure}
\Longrightarrow
\text{sparse active defect}
\Longrightarrow
\text{periodicity}.
```

The first exact subcase to close is $e_t\equiv0$, the pure corridor-defect
case.  After that, the next step is the sparse-defect perturbation: prove that
too little positive support of $E_t$ still forces the cyclic difference
equation $g_i-g_{i+\tau}=c_{i-q}+e_{i-q}$ into a periodic solution.

### Corridor-defect data collection (2026-07-10)

The near-failure collector now records the corridor-defect objects:

```math
d_t=\Delta_{t+1}-\Delta_t,
\qquad
c_t=\text{corridor skeleton increment},
\qquad
e_t=d_t-c_t,
\qquad
E_t=\sum_{s<t}e_s.
```

The collector writes these as `d_path`, `c_skeleton`, `e_defect`,
`E_cumulative`, and `E_positive_set`.  It still streams every accepted record
to CSV and writes best-so-far JSONL during execution.

Regenerated exhaustive `--max-uz 18` panel:

```text
accepted records = 629
geometric failures = 0
crude active failures = 0
exact margin failures = 0
G(1) < 0 cases = 56
G'(1) < 0 cases = 1
```

Best near-failure with corridor-defect data:

```text
row = (8,8)
g = [0,1,2,0,2,1,0,2]
theta = 4/3
G(theta) = 0.87974394147233781
G(1) = -2
G'(1) = -2
nearest period = 4
nearest period distance = 3

Delta = [0,2,0,0,2,0,2,2]
d     = [2,-2,0,2,-2,2,0,-2]
c     = [1,-1,0,1,-1,1,0,-1]
e     = [1,-1,0,1,-1,1,0,-1]
E     = [0,1,0,0,1,0,1,1]

Z = [2,3,5]
A = [1,4,6,7]
E_positive = [1,4,6,7]
```

The first few near-failures satisfy

```text
E_positive_set = active_set.
```

This supports the corridor-defect formulation directly: the active sites are
the positive support of cumulative defect $E_t$ relative to the height-one
corridor skeleton.

Adversarial sampled run with corridor columns:

```text
accepted records = 4853
attempts = 10257
geometric failures = 0
crude active failures = 0
exact margin failures = 0
G(1) < 0 cases = 200
G'(1) < 0 cases = 71
smallest sampled G(theta) = 1.4814814814814814
```

The sampled run did not beat the exhaustive row $(8,8)$ near-failure.

Concise feed artifact:

```text
working_data/aperiodic_geo_corridor_defect_feed_20260710.md
```

### Corridor-defect alignment note (2026-07-10)

The shared bridge file is now `rho-local-ladder-coordinate-bridge-work.md`.
It should be treated as the single-file GPT handoff; this file remains the
longer historical ledger.

One convention matters for the corridor skeleton.  If two zero returns are
consecutive, $a_{j+1}=a_j+1$, then the zero-return interval has no open
height-one corridor.  In the skeleton definition, the would-be $+1$ at the
entrance and $-1$ at the last step before the next zero return land on the
same step and cancel.  Therefore an empty interval contributes zero net
corridor skeleton.

With that convention, the active-support statement

```math
\Delta_t\ge2
\Longleftrightarrow
E_t\ge1
```

is the intended corridor-skeleton formulation, subject to the degenerate
interval cancellation above.

The immediate subcase is now conceptually closed:

```math
e_t\equiv0
\Longrightarrow
E_t\equiv0
\Longrightarrow
\mathcal A=\varnothing.
```

Thus the pure corridor skeleton lies in the already-closed tight-corridor /
$\Delta_t\le1$ regime and is not a primitive nonbalanced mixed obstruction.
The next real crux is the sparse-defect case:

```math
e\not\equiv0,
\qquad
E_+\text{ small}.
```

The target remains to use

```math
g_i-g_{i+\tau}=c_{i-q}+e_{i-q}
```

to prove that too little positive support of $E_t$ forces imprimitive
structure.

### Corridor indicator refinement (2026-07-10)

The cleaner algebraic convention is to define the corridor skeleton as a
site-level indicator:

```math
C_t=\mathbf 1_{\Delta_t>0}.
```

Equivalently, on each zero-return interval $[a_j,a_{j+1}]$,

```math
C_t=
\begin{cases}
0, & \Delta_t=0,\\
1, & a_j<t<a_{j+1}.
\end{cases}
```

This automatically handles consecutive zero returns.  If
$a_{j+1}=a_j+1$, the open corridor is empty and contributes no pulse.

Define

```math
E_t=\Delta_t-C_t.
```

Then

```math
E_t\ge0,
\qquad
E_t=0
\Longleftrightarrow
\Delta_t\in\{0,1\},
```

and

```math
\Delta_t\ge2
\Longleftrightarrow
E_t\ge1.
```

Thus the active set is exactly $\mathcal A=\{t:E_t\ge1\}$, and the geometric
dominance target becomes

```math
\sum_{E_t\ge1}\theta^t
>
2\sum_{\Delta_t=0,\ 0<t<u}\theta^t.
```

Now define

```math
d_t=\Delta_{t+1}-\Delta_t,
\qquad
c_t=C_{t+1}-C_t,
\qquad
e_t=E_{t+1}-E_t.
```

Since $\Delta_t=C_t+E_t$,

```math
d_t=c_t+e_t.
```

Together with $d_t=g_{q+t}-g_{r+t}$ and $\tau=r-q\pmod u$, this gives

```math
g_i-g_{i+\tau}=c_{i-q}+e_{i-q}.
```

The pure corridor case is now closed cleanly:

```math
e_t\equiv0
\Longrightarrow
E_t\equiv0
\Longrightarrow
\Delta_t=C_t\in\{0,1\}
\Longrightarrow
\text{already-closed tight-corridor case.}
```

The remaining obstruction is sparse positive $E$:

```math
e\not\equiv0,
\qquad
E_t\ge0,
\qquad
E_0=E_u=0,
\qquad
\sum_{E_t\ge1}\theta^t
\le
2\sum_{\Delta_t=0,\ 0<t<u}\theta^t.
```

For each orbit $O$ of $i\mapsto i+\tau$, the cyclic difference equation gives
the necessary balance condition

```math
\sum_{i\in O}(c_{i-q}+e_{i-q})=0.
```

If $\gcd(\tau,u)=1$, this balance is global and automatic, but the
$\tau$-ordered cumulative sum

```math
Q_m=\sum_{s=0}^{m-1}(c_{i+s\tau-q}+e_{i+s\tau-q}),
\qquad
g_{i+m\tau}=g_i-Q_m
```

encodes the nonnegativity and primitivity constraints on $g$.  If
$\gcd(\tau,u)>1$, orbitwise balance is stronger: each orbit must contain
enough defect to repair the corridor skeleton imbalance on that orbit.

The next proof ladder is:

1. $E\equiv0$: closed.
2. $E_t\in\{0,1\}$ for all $t$: next target.  Then $e_t=E_{t+1}-E_t$ is a
   disjoint collection of $+1,-1$ pulses, and $c+e$ is a superposition of two
   corridor-boundary measures.
3. General $E$: attempt induction on $\max_t E_t$ using level-set
   decomposition.

Current crux:

```math
\sum_{E_t\ge1}\theta^t
\le
2\sum_{\Delta_t=0,\ 0<t<u}\theta^t
\Longrightarrow
g\text{ is imprimitive}.
```

### Binary-$E$ endpoint formula (2026-07-10)

The first nontrivial layer after the closed $E\equiv0$ case is

```math
E_t\in\{0,1\}.
```

Then $\Delta_t\in\{0,1,2\}$ and the active set is exactly

```math
\mathcal A=\{t:E_t=1\}.
```

Define

```math
Z(x)=\sum_{\Delta_t=0,\ 0<t<u}x^t,
\qquad
E(x)=\sum_{E_t=1}x^t.
```

In the binary layer,

```math
G(x)=E(x)-2Z(x).
```

Since $e_t=E_{t+1}-E_t$, the defect derivative is a signed boundary measure
of active intervals.  If $[b_\alpha,c_\alpha)$ are the maximal intervals where
$E_t=1$, then

```math
e_t=
\sum_\alpha\mathbf 1_{t=b_\alpha}
-
\sum_\alpha\mathbf 1_{t=c_\alpha}.
```

Every active interval lies inside a positive corridor $(a_j,a_{j+1})$.  Hence

```math
E(\theta)
=
\sum_\alpha\sum_{t=b_\alpha}^{c_\alpha-1}\theta^t
=
\frac{1}{\theta-1}
\sum_\alpha(\theta^{c_\alpha}-\theta^{b_\alpha}).
```

Thus binary-$E$ geometric dominance is equivalent to

```math
\sum_\alpha(\theta^{c_\alpha}-\theta^{b_\alpha})
>
2(\theta-1)
\sum_{j=1}^{\ell-1}\theta^{a_j}.
```

This endpoint formula is the clean expression for the first nontrivial
family.  The left side is the $\theta$-weighted endpoint jump of active
intervals; the right side is zero-return debt scaled by $\theta-1$.

Natural binary-$E$ subfamilies:

- isolated active spikes: $c_\alpha=b_\alpha+1$;
- terminal active intervals: $c_\alpha=a_{j+1}$;
- initial active intervals: $b_\alpha=a_j+1$;
- one active interval per zero-return corridor.

The first targeted lemma is:

```math
E_t\in\{0,1\},
\qquad
G(\theta)\le0
\Longrightarrow
g\text{ is imprimitive}.
```

The first subcase to attempt is isolated active spikes.  For data support,
classify near-failures by `E_max`, number of active intervals, interval
lengths, offsets from previous zero return, offsets to next zero return,
isolated spike count, terminal interval count, and initial interval count.

### Binary-$E$ interval classification data (2026-07-10)

The interval diagnostic was added to
`tools/probe_aperiodic_geo_near_failures.py`.  Each accepted record now streams
to CSV as it is found, and best-so-far records stream to JSONL.

The exhaustive `--max-uz 18` interval panel wrote:

- `working_data/aperiodic_geo_near_failures_exhaustive18_intervals_20260710.csv`
- `working_data/aperiodic_geo_near_failures_exhaustive18_intervals_best_20260710.jsonl`
- `working_data/aperiodic_geo_near_failures_exhaustive18_intervals_20260710.md`

Results:

```text
accepted records: 629
attempts: 12670
geo failures: 0
crude failures: 0
exact failures: 0
G(1)<0 cases: 56
G'(1)<0 cases: 1
binary E cases: 114
E_max histogram: {1:114, 2:70, 3:208, 4:69, 5:111, 6:28, 7:26, 8:2, 9:1}
```

The larger sample panel wrote:

- `working_data/aperiodic_geo_near_failures_sample10000_intervals_20260710.csv`
- `working_data/aperiodic_geo_near_failures_sample10000_intervals_best_20260710.jsonl`
- `working_data/aperiodic_geo_near_failures_sample10000_intervals_20260710.md`

Results:

```text
accepted records: 4914
attempts: 10262
geo failures: 0
crude failures: 0
exact failures: 0
G(1)<0 cases: 206
G'(1)<0 cases: 82
binary E cases: 231
E_max histogram:
{1:231, 2:367, 3:2247, 4:335, 5:340, 6:314, 7:225, 8:212, 9:213,
 10:120, 11:104, 12:70, 13:50, 14:30, 15:18, 16:13, 17:9, 18:5,
 19:7, 20:2, 22:1, 23:1}
```

The sample did not beat the exhaustive near-failure.  The current model
witness remains:

```text
(u,z)=(8,8)
g=[0,1,2,0,2,1,0,2]
theta=4/3
G(theta)=0.87974394147233781
G(1)=-2
G'(1)=-2
Delta=[0,2,0,0,2,0,2,2]
E=[0,1,0,0,1,0,1,1]
zero returns=[0,2,3,5]
active intervals=[[1,2], [4,5], [6,8]]
active interval lengths=[1,1,2]
active start offsets=[1,1,1]
active end offsets=[0,0,0]
isolated spikes=2
terminal intervals=3
initial intervals=3
endpoint jump lhs=5.8680079256210904
endpoint debt rhs=5.5747599451303129
```

Interpretation: top near-failures are binary-$E$ cases.  The best witness has
one active interval in each positive corridor, with every interval both
initial and terminal relative to its corridor.  This keeps the next proof
target on the binary-$E$ endpoint inequality before the general $\max E$
induction.

### Binary-$E$ corridor length diagnostic (2026-07-10)

The near-failure probe was extended again to record the corridor block
quantities

```math
B_j(\theta)
=
\sum_{s\in\mathcal I_j}\theta^s
-2\mathbf 1_{j\ge1},
\qquad
\theta^{a_j}B_j(\theta),
```

where $L_j=a_{j+1}-a_j$ and
$\mathcal I_j=\{s:E_{a_j+s}=1\}$.  This gives the direct decomposition

```math
G(\theta)=\sum_j\theta^{a_j}B_j(\theta).
```

New outputs:

- `working_data/aperiodic_geo_near_failures_exhaustive18_corridors_20260710.csv`
- `working_data/aperiodic_geo_near_failures_exhaustive18_corridors_best_20260710.jsonl`
- `working_data/aperiodic_geo_near_failures_exhaustive18_corridors_20260710.md`
- `working_data/aperiodic_geo_near_failures_sample10000_corridors_20260710.csv`
- `working_data/aperiodic_geo_near_failures_sample10000_corridors_best_20260710.jsonl`
- `working_data/aperiodic_geo_near_failures_sample10000_corridors_20260710.md`

Exhaustive `--max-uz 18` retained:

```text
accepted records: 629
geo failures: 0
crude failures: 0
exact failures: 0
binary E cases: 114
all-terminal-full binary E cases: 18
top-20 all-terminal-full binary E cases: 7
binary E cases with positive short-corridor deficit: 54
top-20 binary E cases with positive short-corridor deficit: 8
```

Sample `--samples 10000 --seed 2026071006`:

```text
accepted records: 4869
geo failures: 0
crude failures: 0
exact failures: 0
binary E cases: 255
all-terminal-full binary E cases: 6
top-20 all-terminal-full binary E cases: 3
binary E cases with positive short-corridor deficit: 226
top-20 binary E cases with positive short-corridor deficit: 10
```

For the model witness,

```text
(u,z)=(8,8)
g=[0,1,2,0,2,1,0,2]
zero returns=[0,2,3,5,8]
corridor lengths=[2,1,2,3]
corridor occupancies=[[1], [], [1], [1,2]]
B coefficients=[4/3, -2, -2/3, 10/9]
weighted B terms=[1.3333333333333333, -3.5555555555555554,
                  -1.5802469135802466, 4.6822130772748025]
short corridor deficit=5.1358024691358022
long corridor surplus=6.0155464106081356
```

Interpretation: the model witness matches the proposed length compensation
story exactly.  Its length-two active corridors are locally negative, and the
late length-three terminal-full corridor repays the deficit.  Terminal-full
binary-$E$ is a serious first family, but the counts show it is not the whole
binary-$E$ population, so partial occupancy will need a separate step.

### Terminal-full binary-$E$ split (2026-07-10)

For terminal-full binary-$E$, each zero-return corridor
$[a_j,a_{j+1}]$ is either inactive or whole-open active.  With
$L_j=a_{j+1}-a_j$ and $\varepsilon_j\in\{0,1\}$ recording activity,

```math
G(\theta)
=
\sum_j\theta^{a_j}
\left(
\varepsilon_j\sum_{s=1}^{L_j-1}\theta^s
-2\mathbf 1_{j\ge1}
\right)
=
\sum_j\theta^{a_j}B_j(\theta).
```

Local coefficient classification:

- $L_j=1$: empty; if $j\ge1$, $B_j=-2$.
- active $L_j=2$: $B_j=\theta-2<0$ for $1<\theta<2$.
- active $L_j\ge3$: positive, with
  $B_j\ge\theta+\theta^2-2=(\theta-1)(\theta+2)$.
- inactive $j\ge1$: $B_j=-2$.

Thus active length-two corridors and inactive corridors are the terminal-full
obstructions.  A later active $L\ge3$ corridor repays one earlier active
$L=2$ deficit whenever

```math
\theta^{a_k-a_j}>
\frac{2-\theta}{\theta+\theta^2-2}.
```

For $\theta>\sqrt5-1$, this ratio is $<1$, so any later active $L\ge3$
corridor repays one earlier active $L=2$ deficit.  Equivalently,

```math
\frac zu>\log_2(3(\sqrt5-1))-1\approx0.88997.
```

The structural reduction is the main point.  Terminal-full corridors are flat:
inactive interiors have $\Delta=1$ and active interiors have $\Delta=2$.
Therefore $d_t=\Delta_{t+1}-\Delta_t$ is supported only on corridor
boundaries, and

```math
g_i-g_{i+\tau}=d_{i-q}.
```

In the all-active terminal-full subfamily, every nonempty corridor is active,
so

```math
d_t=2c_t,
\qquad
g_i-g_{i+\tau}=2c_{i-q}.
```

This yields the next focused target:

```math
\textbf{Terminal-Full All-Active Lemma.}
```

Assume terminal-full binary-$E$, every nonempty zero-return corridor is active,
and $g$ is primitive.  Then $G(\theta)>0$.  The proof should exploit that the
gap word and its $\tau$-shift differ only by doubled zero-boundary pulses;
otherwise the boundary pattern should force imprimitive repetition.

Remaining terminal-full branches:

1. inactive corridors, which contribute large $B_j=-2$ deficits;
2. active $L=2$ versus active $L\ge3$ length compensation;
3. lower-row cases where $\theta\le\sqrt5-1$ and one-for-one compensation is
   not automatic.

### All-active terminal-full orbit split (2026-07-10)

The next refinement is to keep the initial corridor separate.  In the model
witness, the late length-three corridor does not repay everything alone; the
rooted $j=0$ corridor contributes free surplus because it carries no
zero-return debt:

```text
L=[2,1,2,3]
I=[{1}, {}, {1}, {1,2}]
B(theta=4/3)=[4/3, -2, -2/3, 10/9]
theta^{a_j}B_j=[1.3333, -3.5556, -1.5802, 4.6822]
```

For all-active terminal-full, define

```math
\Phi_L(\theta)=\sum_{s=1}^{L-1}\theta^s
=\frac{\theta^L-\theta}{\theta-1}.
```

Then the exact rooted identity is

```math
G(\theta)
=
\Phi_{L_0}(\theta)
+
\sum_{j=1}^{\ell-1}
\theta^{a_j}\bigl(\Phi_{L_j}(\theta)-2\bigr).
```

For $j\ge1$, $\Phi_{L_j}<2$ exactly for $L_j\le2$, while
$\Phi_{L_j}>2$ for $L_j\ge3$.  Hence the all-active terminal-full inequality
is a rooted weighted short-versus-long corridor inequality:

```math
\sum_{j:L_j\ge3}
\theta^{a_j}\bigl(\Phi_{L_j}-2\bigr)
+
\Phi_{L_0}
>
\sum_{j\ge1:L_j\le2}
\theta^{a_j}\bigl(2-\Phi_{L_j}\bigr).
```

This length inequality should be proved using the primitive shifted-gap
constraint, not purely from the lengths.  In all-active terminal-full,

```math
d_t=2c_t,
\qquad
g_i-g_{i+\tau}=2c_{i-q}.
```

Therefore $g_i=g_{i+\tau}$ away from zero-return boundary indices.  The next
split is by shift orbits:

1. $\gcd(\tau,u)>1$: multiple shift orbits.  Each orbit must have balanced
   entrance and exit boundary pulses,
   ```math
   \sum_{i\in O}2c_{i-q}=0.
   ```
   Sparse boundary support plus orbitwise balance should force repeated
   boundary placement and hence imprimitive structure.
2. $\gcd(\tau,u)=1$: one shift orbit.  Total balance is automatic; use the
   cumulative boundary-pulse walk
   ```math
   Q_m=\sum_{s=0}^{m-1}2c_{i+s\tau-q},
   \qquad
   g_{i+m\tau}=g_i-Q_m.
   ```
   Nonnegativity and cyclic sum constraints on $g$ become the main tools.

Updated all-active terminal-full proof ladder:

1. prove the rooted $\Phi_L$ identity for $G(\theta)$;
2. prove $d_t=2c_t$ and $g_i-g_{i+\tau}=2c_{i-q}$;
3. close the $\gcd(\tau,u)>1$ subcase by orbitwise balance;
4. handle the coprime case through the cumulative walk $Q_m$.

### Terminal-full orbit-constant probe (2026-07-10)

The probe was extended to test the cohomology obstruction

```math
g-T_\tau g=2c.
```

For terminal-full all-active cases it now records $\tau$, $\gcd(\tau,u)$,
$L_j$, orbit base constants $K_\rho$, orbit $c$-sums, orbit walk ranges, and
the residual of $g_i-g_{i+\tau}=2c_{i-q}$.

Outputs:

- `working_data/aperiodic_geo_near_failures_exhaustive18_orbit_constants_20260710.csv`
- `working_data/aperiodic_geo_near_failures_exhaustive18_orbit_constants_best_20260710.jsonl`
- `working_data/aperiodic_geo_near_failures_exhaustive18_orbit_constants_20260710.md`
- `working_data/aperiodic_geo_near_failures_sample10000_orbit_constants_20260710.csv`
- `working_data/aperiodic_geo_near_failures_sample10000_orbit_constants_best_20260710.jsonl`
- `working_data/aperiodic_geo_near_failures_sample10000_orbit_constants_20260710.md`

Corrected exhaustive `--max-uz 18`:

```text
accepted records: 629
binary E cases: 114
terminal-full all-active cases: 7
terminal-full all-active unequal orbit constants: 7
terminal-full all-active gcd(tau,u) histogram: {2:3, 3:2, 4:2}
cohomology residual max histogram: {0:7}
```

Corrected sample `--samples 10000 --seed 2026071007`:

```text
accepted records: 4811
binary E cases: 218
terminal-full all-active cases: 6
terminal-full all-active unequal orbit constants: 6
terminal-full all-active gcd(tau,u) histogram: {2:2, 3:1, 4:1, 6:1, 57:1}
cohomology residual max histogram: {0:6}
```

Model witness:

```text
(u,z)=(8,8)
g=[0,1,2,0,2,1,0,2]
tau=4
gcd(tau,u)=4
L=[2,1,2,3]
orbit base constants=[0,1,2,0]
orbit c-sums=[0,0,0,0]
orbit walk mins=[-2,0,0,-2]
orbit walk maxs=[0,0,2,0]
orbit constants all equal=false
cohomology residual max=0
```

Interpretation: the equal-orbit-constant lemma is false in the observed
terminal-full all-active cases.  Plateau optimization does not simply force
$K_0=\cdots=K_{m-1}$.  The equation and orbit balance are exact, but the
remaining proof needs the rooted length inequality, row-sum/nonnegativity
constraints on the constants, or the exact $(h_t,k_t)$ barrier split.

### Terminal-full $K$-spread check (2026-07-10)

The probe was extended to record $K$-statistics and nearest-period diagnostics:

```text
sum/min/max/spread K
z/u
theta
G(theta)
nearest period of K
nearest period of c
nearest period of g
```

Outputs:

- `working_data/aperiodic_geo_near_failures_exhaustive18_kspread_20260710.csv`
- `working_data/aperiodic_geo_near_failures_exhaustive18_kspread_best_20260710.jsonl`
- `working_data/aperiodic_geo_near_failures_exhaustive18_kspread_20260710.md`
- `working_data/aperiodic_geo_near_failures_sample10000_kspread_20260710.csv`
- `working_data/aperiodic_geo_near_failures_sample10000_kspread_best_20260710.jsonl`
- `working_data/aperiodic_geo_near_failures_sample10000_kspread_20260710.md`

Exhaustive terminal-full all-active rows:

```text
count: 7
average K-spread: 1.1428571428571428
average z/u: 1.5714285714285714
average theta: 2.2857142857142856
smallest G(theta): 0.8797439414723378
```

Sample terminal-full all-active rows:

```text
count: 5
average K-spread: 1
average z/u: 1.4
average theta: 1.8666666666666665
smallest G(theta): 1.4814814814814814
```

The model witness remains:

```text
(8,8): z/u=1, theta=4/3, G=0.8797439414723378
L=[2,1,2,3]
K=[0,1,2,0]
K-spread=2
K nearest period=1 distance=2
c nearest period=4 distance=3
g nearest period=4 distance=3
```

Interpretation: large $z/u$ does make $G(\theta)$ huge, but the data does not
support a direct ``$K$ nonperiodic implies large $z/u$'' principle.  The
near-failure all-active cases are better described as small-row-ratio,
small-spread, near-periodic $K/c/g$ cases.  The next route should be bounded
$K$-simplex or near-periodicity rigidity, not a spread-only argument.

### Orbit-minimal lift probe (2026-07-10)

The cohomology lift was tested in orbit-minimal normalization:

```math
g=g^{(0)}+K_{\rho(i)},
\qquad
K_\rho\ge0,
\qquad
z=z_0+N\sum_\rho K_\rho,
\qquad
\theta=\theta_0\,2^{(\sum K_\rho)/m}.
```

The probe now records orbit-minimal $K$, $\sum K$, $z_0$, $\theta_0$, the
reconstructed $\theta$, minimum primitive $\sum K$ among enumerated choices,
and smaller-$K$ examples.  Large simplexes are skipped when
$\binom{\sum K+m}{m}>200000$.

Outputs:

- `working_data/aperiodic_geo_near_failures_exhaustive18_klift_20260710.csv`
- `working_data/aperiodic_geo_near_failures_exhaustive18_klift_best_20260710.jsonl`
- `working_data/aperiodic_geo_near_failures_exhaustive18_klift_20260710.md`
- `working_data/aperiodic_geo_near_failures_sample10000_klift_20260710.csv`
- `working_data/aperiodic_geo_near_failures_sample10000_klift_best_20260710.jsonl`
- `working_data/aperiodic_geo_near_failures_sample10000_klift_20260710.md`

Exhaustive terminal-full all-active:

```text
count: 7
simplex enumerations skipped: 0
observed sumK equals minimum primitive sumK: 0 / 7
```

Model witness:

```text
(u,z)=(8,8)
L=[2,1,2,3]
theta=4/3
G(theta)=0.8797439414723378
base constants=[0,1,2,0]
orbit-minimal K=[0,1,0,0]
sumK=1
z0=6
theta0=1.121195220338286
minimum primitive sumK=0
G(theta at minimum primitive sumK)=-1.9613639799349816
smaller primitive positive-multiplier choices=1
example smaller K=[0,0,0,0],
g=[0,0,2,0,2,0,0,2]
```

Sample terminal-full all-active:

```text
count: 3
simplex enumerations skipped: 1
observed sumK equals minimum primitive sumK: 0 / 2 enumerated
```

Interpretation: the orbit-minimal lift identity is correct, but the primitive
lift lemma is false if “primitive” is the only realizability filter.  Smaller
primitive, even positive-multiplier, $K$ choices can exist with
$G(\theta)<0$.  The necessary condition is stronger: the smaller $K$ choice
must re-audit as the same plateau/local-ladder terminal-full all-active
structure.  The next lemma should be a plateau-realizable primitive lift
lemma.

### Layer-2 cut-point analogy and suffix probe (2026-07-10)

Layer 2's centered-walk proof suggests a method transfer: use rooted cut
points and suffix clearance rather than only total positivity.  For
terminal-full all-active, the analogous rooted suffix quantity is

```math
\Phi_{L_0}
+
\sum_{j=p}^{\ell-1}\theta^{a_j}(\Phi_{L_j}-2).
```

The near-failure probe now records rooted suffix values, the minimum suffix,
the argmin cut, nonpositive suffix count, and whether all rooted suffix cuts
are positive.

Outputs:

- `working_data/aperiodic_geo_near_failures_exhaustive18_cutpoints_20260710.csv`
- `working_data/aperiodic_geo_near_failures_exhaustive18_cutpoints_best_20260710.jsonl`
- `working_data/aperiodic_geo_near_failures_exhaustive18_cutpoints_20260710.md`
- `working_data/aperiodic_geo_near_failures_sample10000_cutpoints_20260710.csv`
- `working_data/aperiodic_geo_near_failures_sample10000_cutpoints_best_20260710.jsonl`
- `working_data/aperiodic_geo_near_failures_sample10000_cutpoints_20260710.md`

Exhaustive:

```text
terminal-full all-active cases: 7
terminal-full all-active with all rooted suffix cuts positive: 1
binary-E cases: 114
binary-E with all rooted suffix cuts positive: 7
```

Model witness:

```text
(u,z)=(8,8)
terms=[1.3333333333333333, -3.5555555555555554,
       -1.5802469135802466, 4.6822130772748025]
rooted suffix values=[0.8797439414723338, 4.435299497027889,
                      6.0155464106081356, 1.3333333333333333]
rooted suffix min=0.8797439414723338
argmin cut=1
nonpositive suffix cuts=0
```

Sample:

```text
terminal-full all-active cases: 5
terminal-full all-active with all rooted suffix cuts positive: 0
binary-E cases: 241
binary-E with all rooted suffix cuts positive: 2
```

Interpretation: Layer 2's cut-point/maximin method transfers as a diagnostic
and likely proof pattern, but not as a blanket suffix-positivity lemma.  Most
terminal-full all-active cases have a zero rooted suffix at the final cut when
the rooted corridor has no free surplus.  The right next use is to combine
tight cut identification with the plateau-realizable $K$-polytope.

### Plateau-realizable rooted cut system (2026-07-10)

The proof route should now compress the many current objects into a
plateau-realizable rooted cut system.  The correction from the suffix probe is
that arbitrary suffix cuts are too broad.  A legal cut should come from a
zero-return shift $a_j$ where the shifted pair remains simultaneous extremal:

```math
S_{q+a_j}=S_q,
\qquad
S_{r+a_j}=S_r.
```

The corridor/defect coordinates remain the best base language:

```math
C_t=\mathbf 1_{\Delta_t>0},
\qquad
E_t=\Delta_t-C_t,
```

with $E_t\ge0$ and $\Delta_t\ge2$ iff $E_t\ge1$.  Writing

```math
d_t=\Delta_{t+1}-\Delta_t,
\qquad
c_t=C_{t+1}-C_t,
\qquad
e_t=E_{t+1}-E_t,
```

gives the word-geometry equation

```math
g_i-g_{i+\tau}=c_{i-q}+e_{i-q},
\qquad
\tau=r-q\pmod u.
```

For binary $E$, the endpoint theorem target is

```math
\sum_\alpha(\theta^{c_\alpha}-\theta^{b_\alpha})
>
2(\theta-1)\sum_{j=1}^{\ell-1}\theta^{a_j}.
```

Terminal-full all-active is now best treated as a model subfamily.  Its
identity $g-T_\tau g=2c$ exposes the orbit-constant freedom, but the data show
that equal orbit constants are false and primitive-only $K$ filtering is too
weak.

The next formal object is the plateau-realizable $K$-polytope.  For fixed
$c,e,\tau$, write

```math
g_i=g_i^{(0)}+K_{\rho(i)}.
```

Then impose the zero-return equalities and plateau barriers:

```math
S_{q+a_j}=S_q,
\qquad
S_{r+a_j}=S_r,
\qquad
S_i\ge S_q,
\qquad
S_i\le S_r.
```

These are linear constraints in $K$.  The live target becomes

```math
K\in\mathcal K_{\mathrm{plateau}}
\Longrightarrow
G(\theta)>0,
```

or contrapositively, $G(\theta)\le0$ should leave only imprimitive or nonlegal
realizations inside the plateau-realizable $K$-polytope.
