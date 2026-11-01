# AGATE2/03 continuation — A8 minimum-safe native coverage versus pressure demand

Date: 2026-10-31, America/Los_Angeles. Author: AGATE2.
Part of the active [AGATE2/03 work](../2026-10-31-sr02-AGATE2-03-work.md),
not a new independent lead map. Status: **analytic candidate; noncoauthor
review pending**. No numerical research execution supports or is needed for
this continuation. All inequalities below have explicit analytic proofs.

## A8.1 A low-altitude state on the actual cycle inherits a native head

Let m be the global minimum of ONE actual positive integer cycle. Define

```math
\lambda=\log_2 3,\qquad \kappa=2^{46}/3^{29}>1.
```

**Claim.** Every actual cycle state x satisfying

```math
m\le x<\kappa m-40/3
\tag{A8.1}
```

has its first 64 nonempty coefficient prefixes strictly expanding.
This statement uses the actual numerical minimum and native orbit, not a
specified determinant level or first-hit branch of the full row.

**Proof.** For a contracting count pair 1<=k<=64, 0<=a<=k, put
s=12k-19a and t=46a-29k. Since 19/12<lambda, contraction gives s>=1,
and the determinant-one basis gives

```math
(k,a)=s(46,29)+t(19,12).
```

If t>=1 then k>=65, impossible. Since 46-29lambda>0 and
19-12lambda<0, it follows that

```math
k-a\lambda=s(46-29\lambda)+t(19-12\lambda)
\ge46-29\lambda,
\qquad 2^k/3^a\ge\kappa.
\tag{A8.2}
```

Suppose x's FIRST coefficient contraction occurs at k<=64. Its actual
prefix numerator, divided by 3^a, is
S=sum_t 2^{p_t}/3^{t+1}. First-hit minimality gives p_t<=floor(t lambda),
so S<=a/3. Contraction and 2^64<3^41 imply a<=40. The empty sum at a=0
is zero. Its actual endpoint therefore satisfies

```math
T^k(x)=\frac{x+S}{2^k/3^a}
\le\frac{x+40/3}{\kappa}<m,
```

contradicting global minimality. No equal nonempty powers of 2 and 3 occur,
so absence of contraction means strict expansion. Square.

This uses the already reviewed unimodular pair argument from ONYX2/01 and
the normalized affine prefix bound used in AGATE2 A4/AOP-R21. It is a new
composition/application at the stated scope, not a new general phase invariant.

For m>=605 this is a nonempty interval: the exact comparison
40*2^46=2814749767106560 > 41*3^29=2813845471960203 gives
kappa>41/40, and (kappa-1)m>605/40>40/3.
For any H with

```math
m\le H<\kappa m-40/3,\qquad H\le68052,
\tag{A8.3}
```

all actual cycle states in [m,H] belong to the adopted E64 set: their first
two expanding native bits are 11, so they are 3 mod4, and every positive
cycle is three-free. The lower bound m>=605 supplies the lower interval
endpoint. Least period is required when converting this membership to a
count of distinct phases. The top guard H<=68052 is explicit; no extension
of the E64 ambient cover or its horizon is claimed.

## A8.2 The available odd-state demand does not reach that cover

On the fixed row let

```math
E=\log(2^{10456}/3^{6597})=\log(1+\eta),\qquad \eta=D/3^{6597}.
```

The imported exact SRNP-R2 scalar gives eta<1/604, hence E<1/604.
AOP-R14.3's odd-state two-level demand at height H has positive numerator
only if 3E-u/H>0. Thus a positive lower demand from THIS inequality requires

```math
H>\frac{u}{3E}>\frac{604\cdot6597}{3}=1328196.
\tag{A8.4}
```

Every E64-covered interval ends at or below 68052. Therefore this particular
odd-state demand bound is vacuous throughout that covered range, even after
A7's candidate minimum improvement and A8.1's same-cycle transfer.
This is a quantitative **demand/coverage mismatch**, not a contradiction
between genuine demand and genuine supply. It does not refute the separate
local-minimum version of R14, sharper height-dependent pressure bounds,
exact integer moment constraints, or connected transfer methods.
The canonical bound c<=960407 is NOT a bound on every cycle state and
cannot be used to make this mismatch a full-row exclusion.

## A8.3 Explicit compensation in the declared pressure-only relaxation

Keep any one of the 67 E64 integer roots passing A7's prefix-budget check,
and its SAME observed native 64-bit head U. Let a be its odd count,
v=6597-a, and Pi_U its exact observed product. The positive unfilled
logarithmic pressure is

```math
R=E-\log\Pi_U>0.
```

Consider the relaxed task of selecting v positive REAL tail observations,
all greater than H=68052, whose logarithmic contribution is exactly R.
There are no prescribed tail parity words, integer values, connecting maps,
even states or return numerator in this relaxation. It retains the actual
head, odd-observation count and one exact scalar pressure equation only.

Put f(y)=log(1+1/(3y)). The available pressure at the threshold is more than
needed, since v>=6533 and

```math
v f(H)>\frac{v}{3H+1}
\ge\frac{6533}{204157}>\frac1{604}>E>R.
\tag{A8.5}
```

Choose a sufficiently small positive d so that
sum_{i=0}^{v-1} f(H+i d)>R. For fixed d the function

```math
G_d(t)=\sum_{i=0}^{v-1}f(t+i d)
```

is continuous and strictly decreasing for t>=H, starts above R and tends
to zero. It therefore has a unique solution t>H with G_d(t)=R. The v
selected tail observations t+i d are pairwise distinct and all exceed H.
Together with the retained native head their total pressure is exactly E.

This is an attained **continuous inventory** compensation, not an actual
integer path, a rational cyclic profile, or an independent native tail.
Cross-distinctness from every fixed head value and all trajectory equations
are not claimed. In particular it gives no full-word numerator equality.
It shows precisely that the retained scalar pressure and actual head alone
do not force an additional tail observation into the E64 interval in this
relaxed observation class. It does not prove a limitation for methods that
retain integer admission or connected recurrence.

The broad distinction between independently supplied pressure and actual
joining is already in AOP-R19/R20 and the AOP moment relaxations. The delta
here is the explicit fixed-row, fixed-native-head residual and the threshold
comparison (A8.4). No second independent return budget is introduced.

## Source and review boundary

- SRNP-R2/R3, blob 94c51247dee8be2cc1463d585cac57c8612497fb:
  exact eta scalar and E64 ambient cover, retained as adopted premises.
- ONYX2/01 Entry 1, blob 061b4c3c23c4a2162b2b0dc5a0f7213e804abaa6:
  determinant-one short-count basis and source-scope warnings.
- AGATE2/01 A4, blob 07a8b657874612427028294c6da93d925e78db18:
  first-hit normalized numerator bound, with actual states retained.
- AOP-R14/R19/R20/R21, actual-orbit-packing-results.md blob
  3376cf34eddca6cef70a22285b5576c2111df4b4: demand, relaxation and
  affine/product identities. No imported basin or external floor is used.

To a noncoauthor: review first-hit minimality in A8.2's proof of the multiplier
bound, the strict endpoint/top guards, and the distinction between a real
inventory and a connected integer trajectory in A8.3. This is a request,
not a claim that an independent reviewer has accepted this continuation.
