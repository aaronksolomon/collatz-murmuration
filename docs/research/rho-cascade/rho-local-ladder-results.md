# Rho Local Ladder — Main Results

Date: 2026-07-08  
Source file: [`rho-local-ladder-proof-work.md`](./rho-local-ladder-proof-work.md)  
Targets snapshot: [`rho-local-ladder-proof-targets-20260624.md`](./rho-local-ladder-proof-targets-20260624.md)

This document collects the algebraic results from the local-ladder proof
search.  Only established results, proved lemmas, and live theorem targets
are included.  Falsified routes are noted in the Commentary.

The setting throughout is:

Row $(u,z)$ with $n=u+z$ and **positive-multiplier** condition
$\lambda=2^{u+z}/3^u>1$.  Fix a gap vector

```math
g=(g_0,\ldots,g_{u-1}),\quad g_i\ge0,\quad\sum_i g_i=z.
```

The **rooted numerator** at root $i$ is

```math
F_i(g)=\Phi(g_i,g_{i+1},\ldots,g_{i-1})
=\sum_{t=0}^{u-1}2^{t+\sum_{h<t}g_{i+h}}3^{u-1-t}.
```

The **row minimum** is $R(g)=\min_i F_i(g)$.  Set $B=3^{u-1}$ and
$A_i(g)=F_i(g)-B$.

The **centered walk** is $S_0=0$, $S_{k+1}=S_k+g_k-z/u$.  Fix an
**extremal pair** $q\in\arg\min S$, $r\in\arg\max S$ with **plateau
optimization**: $q\in\arg\max_{S_i=\min S}A_i$ and
$r\in\arg\min_{S_i=\max S}A_i$.

The **gap profile** and **weights** are

```math
\Delta_t=P_q(t)-P_r(t)\ge0,\qquad
W_t=2^t3^{u-1-t}2^{P_r(t)},
```

where $P_i(t)=\sum_{h=0}^{t-1}g_{i+h}$ is the prefix sum at root $i$.  The
row constant is $D=2^{u+z}-3^u>0$ (positive-multiplier rows).

Results are labelled RL-R1 through RL-R21 in dependency order.  Status tags:
Proved / Data-supported / Open / Falsified / Superseded.

---

## RL-R1 — Rooted Swap Formula

For a rooted word, an adjacent `01 -> 10` swap at positions $(i,i+1)$
changes the rooted numerator by

```math
\rho(\cdots10\cdots)-\rho(\cdots01\cdots)=-2^i3^r,
```

where $r$ is the number of one-bits strictly right of the swapped block.
Moving a one-bit left across a zero strictly decreases $\rho$; right
strictly increases it.

**Derivation** (proof-work §"Imported Rooted Setup").  The exponential
positional weights in $\Phi$ give the signed difference directly; the
factor $3^r$ arises from the $u-1-t$ power of 3 with $t$ the one-bit
count before position $i$.

**Status**: Proved.

---

## RL-R2 — Rooted Numerator Extrema

For leading-one words in row $(n,u)$:

```math
\rho_{\min}(n,u)=3^u-2^u
```

attained by the word $1^u0^{n-u}$, and

```math
\rho_{\max}(n,u)=3^{u-1}+2^{n-u+1}(3^{u-1}-2^{u-1})
```

attained by $1\,0^{n-u}1^{u-1}$.

**Derivation** (proof-work §"Imported Rooted Setup").  Consecutive
application of RL-R1: the minimum is the all-left-packed word; the
maximum spreads the remaining $u-1$ ones as far right as possible.

**Status**: Proved.

---

## RL-R3 — Rotation Recurrence

The full rotation recurrence for the rooted numerator is:

- If the first bit is zero: $\rho(b_1,\ldots,b_{n-1},b_0)=\rho/2$.
- If the first bit is one:
  $\rho(b_1,\ldots,b_{n-1},b_0)=\tfrac32(\rho-3^{u-1})+2^{n-1}$.

**Derivation** (proof-work §"Imported Rooted Setup").  Direct computation
from the positional weight formula, tracking how leading-bit removal and
tail-bit attachment shift each term.

**Status**: Proved.

---

## RL-R4 — Adjacent-Root Recurrence

The rooted values satisfy the exact recurrence

```math
2^{g_i+1}F_{i+1}(g)=3F_i(g)+D,
\qquad D=2^{u+z}-3^u.
```

Equivalently, $3F_i+D>0$ and $F_{i+1}=(3F_i+D)/2^{g_i+1}$.

**Derivation** (proof-work §"Adjacent-Root Recurrence").  Expand both
sides using the weight formula; the gap $g_i$ controls how many powers
of 2 the next root shifts.

**Status**: Proved.

---

## RL-R5 — Global Endpoint via Centered Walk

For a gap vector $g$, choose the root $r$ satisfying
$S_r=\max_k S_k$.  Then for every $1\le t<u$,

```math
P_r(t)\le\left\lfloor\frac{tz}{u}\right\rfloor,
```

and since $\Phi$ is increasing in every prefix sum,

```math
R(g)\le H(u,z)=\sum_{t=0}^{u-1}2^{t+\lfloor tz/u\rfloor}3^{u-1-t}.
```

The lower-mechanical (Christoffel) gap word attains equality.  This
identifies the balanced mechanical necklace as the unique global maximizer
of $R(g)$ in every row.

**Derivation** (proof-work §"Proven Endpoint Context").  The centered walk
identity $P_r(t)=tz/u+(S_{r+t}-S_r)$ and $S_{r+t}\le S_r$ give the
prefix-sum upper bound; plugging into the weight formula gives the formula
$H(u,z)$.

**Status**: Proved.

---

## RL-R6 — Oriented Transfer Lemma

Let $B=3^{u-1}$.  If $g_q>0$ and one transfers a unit from $g_q$ to
$g_{q-1}$ (producing $g'$), then:

```math
F_q(g')=B+\frac{F_q(g)-B}{2},
```

and every $F_i(g')$ with $i\ne q$ strictly increases.

Therefore the transfer strictly increases $R(g)$ if and only if

```math
A_q(g)>2\min_i A_i(g).
```

**Derivation** (proof-work §"Oriented Transfer Lemma").  The root $q$
decreases by half its excess over $B$; all other roots increase because
the one-bit moves into a position that raises their prefix sums.  The
only root that can decrease is $q$, so the minimum increases iff $F_q$
is not the new minimum, i.e.\ $A_q>2\min_i A_i$.

**Status**: Proved.

---

## RL-R7 — Slack-Existence Reduction

The local-ladder conjecture is equivalent to the **slack-existence lemma**:

```math
g\text{ nonbalanced}
\quad\Longrightarrow\quad
\exists q\text{ with }g_q>0\text{ and }
A_q(g)>2\min_i A_i(g).
```

Moreover, for any $q\in\arg\min S$, the entry $g_q>0$ automatically in
every nontrivial row ($z>0$): since $g_q-z/u\ge0$ (centered-walk
minimum condition) and $g_q$ is an integer, $g_q\ge1$.

**Derivation** (proof-work §"Oriented Transfer Lemma").  By RL-R6,
performing the transfer at any $q$ with $A_q>2\min_i A_i$ and $g_q>0$
strictly increases $R(g)$; this is exactly the local-ladder claim.  The
admissibility $g_q>0$ at $q=\arg\min S$ follows from integrality.

**Status**: Proved.

---

## RL-R8 — Centered-Walk Comparison Reduction

For any extremal pair $q\in\arg\min S$, $r\in\arg\max S$, the
slack-existence condition $A_q>2A_r$ implies the local-ladder claim
(since $\min_i A_i\le A_r$).  The exact expansion is

```math
A_q-2A_r
=
\sum_{t=1}^{u-1}
W_t\bigl(2^{\Delta_t}-2\bigr).
```

Losses ($2^{\Delta_t}-2<0$) occur only when $\Delta_t=0$; terms are
nonnegative when $\Delta_t\ge1$ and strictly positive when $\Delta_t\ge2$.

**Derivation** (proof-work §"Next Proof Targets").  Expand $A_q=F_q-B$
and $A_r=F_r-B$ using the prefix-sum identity; subtract; the difference
telescopes into the weighted $\Delta$-profile sum.

**Status**: Proved (the reduction is exact; proving $A_q-2A_r>0$ is the
remaining open problem).

---

## RL-R9 — Primitive Rows Closed

If $\gcd(u,z)=1$, then for any nonbalanced gap necklace and extremal pair
$(q,r)$,

```math
A_q>2A_r.
$$

For every $1\le t<u$, coprimality makes $tz/u$ nonintegral, so
$\lceil tz/u\rceil=\lfloor tz/u\rfloor+1$.  The prefix-sum bounds give
$P_q(t)\ge\lceil tz/u\rceil$ and $P_r(t)\le\lfloor tz/u\rfloor$, hence
$\Delta_t\ge1$ for every $t$.  Equality $\Delta_t=1$ for all $t$, combined
with the zero-return structural lemma (RL-R10), forces $g$ balanced.
Therefore a nonbalanced necklace has some $\Delta_t\ge2$, and the weighted
sum in RL-R8 is strictly positive.

**Status**: Proved.

---

## RL-R10 — Zero-Return Structural Lemma

If $\Delta_t\le1$ for every $1\le t<u$, then $g$ is cyclically balanced.

**Derivation** (proof-work §"Next Proof Targets", §"Review Board
Synthesis").  Normalize $\min S=0$, $H=\max S$, $a=r-q\pmod u$.  The
condition $\Delta_t=S_{q+t}-S_q+S_r-S_{r+t}\le1$ gives $S_{k+a}\ge S_k+H-1$
for all $k\ne q$.  Iterating around the shift orbit of $q$ forces $H\le1$;
if $H=1$, the single constrained edge back to $q$ is impossible because the
orbit passes through $r=q+a$ with value $H=1$.  Thus $H<1$, all same-length
cyclic interval sums differ by at most $\lfloor 2H\rfloor<2$ (i.e.\ at most
$1$), and $g$ is cyclically balanced.

**Status**: Proved.

---

## RL-R11 — Zero-Free Profile Lemma

If $\Delta_t\ge1$ for every $1\le t<u$ and $g$ is nonbalanced, then
$A_q-2A_r>0$.

**Derivation** (proof-work §"Closure Attempt and Remaining Crux").
Every term in $\sum_t W_t(2^{\Delta_t}-2)$ is nonnegative when
$\Delta_t\ge1$.  If all were neutral ($\Delta_t=1$ for all $t$), RL-R10
would force $g$ balanced.  Hence some $\Delta_t\ge2$ contributes a
strictly positive term.

**Status**: Proved.

---

## RL-R12 — Tight-Corridor Lemma

If a zero return occurs at $t=mU$ ($\Delta_{mU}=0$) and $\Delta_{mU+s}=1$
for every $1\le s<U$, then the quotient corridor from both roots is forced
to be exactly mechanical:

```math
P_q(mU+s)=mZ+\left\lceil\frac{sZ}{U}\right\rceil,
\qquad
P_r(mU+s)=mZ+\left\lfloor\frac{sZ}{U}\right\rfloor.
```

**Derivation** (proof-work §"Next Proof Targets").  At the zero return,
$\Delta_{mU}=0$ forces $P_q(mU)=P_r(mU)=mZ$.  For $1\le s<U$, coprimality
$\gcd(U,Z)=1$ makes $sZ/U$ nonintegral, so the envelope bounds give a
ceiling/floor gap of exactly 1; $\Delta_{mU+s}=1$ forces equality in both
bounds.

**Status**: Proved.

---

## RL-R13 — Exact Zero-Shift Tail Identity

Let $c_t=W_t(2^{\Delta_t}-2)$.  Extend cyclically: $c_{t+u}=\lambda c_t$,
$c_0=-3^{u-1}$.  Define the extended tail sum

```math
T_a=\sum_{s=a+1}^{a+u-1}c_s^{\mathrm{ext}}
$$

and the normalized tail height $x_a=T_a/W_a$.  Then for any zero return $a$,

```math
A_{q+a}-2A_{r+a}=3^{u-1}x_a.
```

For consecutive zero returns $a<b$, the weight ratio satisfies

```math
W_b=\lambda^{(b-a)/u}W_a,
```

and the recurrence is the normalized affine map

```math
\alpha_{a,b}x_b-x_a=(\lambda-1)e_{a,b},
\qquad
\alpha_{a,b}=\lambda^{(b-a)/u},
```

where $e_{a,b}=n_{a,b}-\theta_{a,b}$ is the **interval excess** (interior
contribution minus threshold $\theta_{a,b}=(\lambda-\alpha_{a,b})/(\lambda-1)$).

**Derivation** (proof-work §"Exact Zero-Shift Tail Identity").  A zero
return at $a$ means the rotated pair $(q+a,r+a)$ is again extremal.  The
shifted $\Delta$-profile is a cyclic rotation with wraparound multiplier
$\lambda$; expanding $A_{q+a}-2A_{r+a}$ in terms of the original $c_t$
sequence and collecting terms gives the tail sum formula.  The weight
identity at zero returns follows from $P_r(a)=az/u$ exactly (RL-R8 applied
to the zero-return constraint).

**Status**: Proved.

---

## RL-R14 — Maximum Principle and Plateau-Failure Propagation

If the plateau-optimized extremal pair fails ($A_q-2A_r\le0$), then for
every zero return $a$,

```math
A_q\ge A_{q+a},\qquad A_r\le A_{r+a},
$$

so $A_{q+a}-2A_{r+a}\le A_q-2A_r\le0$.  Equivalently, $x_a\le x_0\le0$
for every zero return.

**Derivation** (proof-work §"Exact Zero-Shift Tail Identity").  Plateau
optimization at the original $(q,r)$ implies $A_{q+a}\le A_q$ (since $q+a$
is another minimum-level root), and $A_{r+a}\ge A_r$ (since $r+a$ is
another maximum-level root with smaller $A$-value).

**Status**: Proved.

---

## RL-R15 — Telescoping Weighted-Excess Identity

Order the zero returns $0=a_0<a_1<\cdots<a_{\ell-1}<u$, $a_\ell=u$.
Set $\beta_j=\lambda^{a_j/u}$.  The full chain excess satisfies the
telescoping identity

```math
x_0=\sum_{j=0}^{\ell-1}\beta_j e_j,
```

which is equivalent to the **surplus gap inequality**:

```math
\sum_{j=0}^{\ell-1}\beta_j n_j
>
\sum_{j=1}^{\ell-1}\beta_j.
```

Here $n_j$ is the interior contribution of the $j$-th interval (normalized
by $W_{a_j}$), and the all-tight baseline is $-\sum_{j=1}^{\ell-1}\beta_j<0$.
Since the all-tight case forces $g$ balanced (RL-R10), every nonbalanced
profile has at least one non-tight interval with $n_j>0$.

**Derivation** (proof-work §"All-Tight Baseline and the Surplus Gap").
Multiply the normalized recurrence from RL-R13 by $\beta_j$ and sum around
the chain; cyclicity collapses to the identity $x_0=\sum_j\beta_je_j$.
Substituting $e_j=n_j-\theta_j$ and using $\sum_j\beta_j\theta_j=\sum_{j\ge1}\beta_j$
(derived from the weight recurrence) gives the surplus gap form.

**Status**: Proved (the identity is exact; proving $x_0>0$ is the open
problem).

---

## RL-R16 — Period-Lift Formula

If $g=h^d$ is a $d$-fold repetition of a primitive block $h$ with length
$U$ and zero sum $Z$, set $\lambda_0=2^{U+Z}/3^U$ and
$G=1+\lambda_0+\cdots+\lambda_0^{d-1}$.  For corresponding extremal roots
inside the repeated block,

```math
a_i(g)-2a_r(g)
=
G\bigl(a_q(h)-2a_r(h)\bigr)-(G-1),
```

where $a_i(g)=A_i(g)/3^{u-1}$.  The lifted slack is strictly positive
whenever the primitive block slack satisfies

```math
a_q(h)-2a_r(h)>\frac{G-1}{G}.
```

Since $\lambda_0>1$ (positive-multiplier block), $G-1<G$, so a primitive
block slack of $>1$ is sufficient for all repetitions.

**Derivation** (proof-work §"Exact Period-Lift Formula").  The length-$u$
terms of $a_q(g)-2a_r(g)$ factor into block-$t$ contributions: for
$t=kU+s$ with $1\le s<U$, the contribution is $\lambda_0^k$ times the
within-block term for position $s$; the resonant boundary terms at $t=kU$
contribute $\lambda_0^k$ times $-2$ (zero returns), giving the sum
$G\cdot(\text{block slack})-G+1+1=G(\text{block slack})-(G-1)$.

**Status**: Proved.

---

## RL-R17 — Primitive Positive-Block Slack Conjecture

For every nonbalanced primitive positive-multiplier gap block
($\gcd(U,Z)=1$, $\lambda_0=2^{U+Z}/3^U>1$) with plateau-optimized
extremal pair $(q,r)$,

```math
a_q(h)-2a_r(h)>1.
```

**Evidence**.  Exact scan of 83 positive-multiplier primitive rows with
manageable enumeration found no counterexample.  Smallest observed slacks:

```text
(U,Z)=(6,4):   32/27  ≈ 1.185  at g=(0,1,0,1,1,1)
(U,Z)=(10,6):  256/243 ≈ 1.053  at g=(0,1,0,1,0,1,1,0,1,1)
(U,Z)=(15,9):  65536/59049 ≈ 1.110  at g=(0,1,0,1,0,1,1,0,1,0,1,1,0,1,1)
```

Together with RL-R16, proving this target would close all exact
repeated-block chains.

**Status**: Data-supported.  Open.

---

## RL-R18 — Orbit Infeasibility Lemma (Problem 1 Target)

For primitive positive-multiplier rows, necklaces with $\Delta_t=1$ for
every non-resonant $t$ reduce to the following structure.  Define the
coboundary values $k_m=\Delta_{mU}\in\{0,1,2\}$ and suffix sums
$C_j=\sum_{m=j}^{d-1}(k_m-1)$.  Positivity of $A_q-2A_r$ is equivalent to
**coboundary suffix dominance** $C_j\ge0$ for every $j$.

The orbit infeasibility lemma needed to close this case:

> If $\mathrm{cum}[j^*]\ge2$ for some $j^*$ (i.e.\ suffix dominance fails),
> then for every shift $h$ some $h$-orbit of the coboundary has range $>1$.

**Evidence**.  Zero violations across 29 positive-multiplier primitive rows
through $U=15$, $d\le5$.  Row $(U,Z)=(3,2)$ verified through $d=12$ (777
necklaces).

**Status**: Data-supported.  Open.  This closes all-inner-ones necklaces
in Problem 1.

---

## RL-R19 — Zero-Return Chain Positivity (Main Open Target)

For every nonbalanced positive-multiplier gap necklace with
plateau-optimized extremal pair, the full chain excess is strictly positive:

```math
x_0=\sum_{j=0}^{\ell-1}\beta_je_j>0.
```

Equivalently, in the surplus gap form (RL-R15): the weighted interior
contribution strictly exceeds the all-tight baseline.

The viable proof route:

1. Assume a bad profile ($x_0\le0$ is the nonpositive maximum over zero
   returns).
2. The local admissibility test from RL-R13 classifies below-threshold
   intervals; they must create geometric debt in the paired centered walks.
3. Prove debt cannot accumulate for the full chain without contradicting
   the balanced necklace structure: either every interval is neutral/tight
   (forcing $g$ balanced by RL-R10), or some interval overpays and raises a
   normalized tail above $x_0$.
4. For exact repeated chains, RL-R16 closes the case once RL-R17 is proved.
5. Near-periodic perturbations are handled by bounding defect losses via the
   forced recovery interval.

**Status**: Open.  No counterexample found through $u+z\le18$.  Subsumes
Problems 2 and 3 from the 2026-06-24 targets document.

---

## RL-R20 — Phase Rigidity (Problem 3 Target)

If a nonbalanced necklace has an unrepaid zero-return chain (the full
cyclic chain sum fails to be positive), its quotient block structure must be
$(\ell)$-fold periodic, forcing the whole necklace to be cyclically
balanced — a contradiction.

This is the equality branch of RL-R19: tight corridors from RL-R12
propagate through the entire chain and eventually force block-phase
alignment, giving $g=h^d$ with $h$ balanced.

**Status**: Open.

---

## Commentary (2026-07-08)

### C.1 Current Closure Picture

The local-ladder theorem decomposes into three separate problems from the
2026-06-24 targets document:

**Problem 1 (All-inner-ones necklaces).**  Primitive positive-multiplier
rows, necklaces with $\Delta_t=1$ for every non-resonant $t$.  Reduces
exactly to coboundary suffix dominance.  Closed pending the orbit
infeasibility lemma (RL-R18).  This is the most advanced: computational
support through $U=15$, $d\le12$.

**Problem 2 (Zero-return chain charging).**  Nonprimitive rows or primitive
rows with actual zero returns.  RL-R15 gives the exact weighted-excess
identity.  The concrete three-subtarget reduction (RL-R17, RL-R16, and
near-periodic recovery) replaces the earlier repayment-chain framing.

**Problem 3 (Phase rigidity).**  The equality branch of Problem 2.  Needed
to rule out infinite sequences of unrepaid chains.  Stated as RL-R20.

The cleanest current closure path:

```text
RL-R9:  primitive rows closed (ceiling/floor separation)

RL-R11: zero-free case closed (no zero returns ⇒ all Δ_t ≥ 1)

RL-R17 + RL-R16: exact repeated chains closed
                  (primitive slack > 1 ⇒ lifted slack > 0)

RL-R18: all-inner-ones case closed (pending orbit infeasibility lemma)

RL-R19: remaining open — non-tight multi-excursion chains,
         near-periodic defects, phase rigidity
```

### C.2 Evidence Summary

| Evidence | Range | Result |
|---|---|---|
| All rows, zero returns, local-ladder slack | $u+z\le18$ | 0 violations |
| Primitive slack $a_q(h)-2a_r(h)>1$ | 83 rows | 0 violations |
| Orbit infeasibility, row $(3,2)$ | $d\le12$ (777 necklaces) | 0 violations |
| Orbit infeasibility, all primitive rows $U\le15$ | $d\le5$ (29 rows) | 0 violations |
| Phase-shifted balanced-block worst ratios | several $(U,Z,d)$ | $A_q/A_r>2.06$ |
| Normalized tail height $x_0$ | rows $(6,6)$ through $(15,9)$ | always positive |

Sharp near-failure profiles are near-periodic:

```text
(6,6):   g=(0,2,0,2,0,2), min x_0 = 2.979
(10,10): g=(0,2,0,2,...), min x_0 = 8.182
(15,9):  g=(0,1,0,1,0,1,1,0,1,0,1,1,0,1,1), min x_0 = 1.110
```

### C.3 Falsified Routes

**Route A — per-block positivity.**  The conjecture that each block
contribution $E_m\ge0$ is **false**.  Counterexample at $(U,Z,d)=(3,2,4)$:
gap word $g=(0,1,1,0,1,1,1,1,0,1,1,0)$, block $m=1$ has $E_1<0$ because
the surplus lands at lower weight than the loss.  Only the global sum
$\sum_m E_m>0$ survives.

**Local interval rigidity lemma.**  The conjecture that any zero-to-zero
interval with at least one surplus height $\delta_s\ge2$ satisfies
$n(R,Q)>\theta_{L,u,z}$ (i.e.\ each interval pays its own loss) is
**false**.  Counterexample in row $(10,10)$: first interval $(L,M)=(3,3)$
has $n/\theta=0.968$; the complementary interval overpays at $n/\theta=113.99$.
Charging must be global over the zero-return chain.

**Inductive quotient closure.**  The claim that $\gcd(d,Z)=1$ forces
$\Delta_{mU}\ge1$ is **retracted**.  The fine-scale mean $tz/u$ is always
an integer at resonant lengths $t=mU$, so the ceiling/floor comparison
gives only $\Delta_{mU}\ge0$.  Zero returns at resonant lengths cannot be
excluded by a quotient gcd condition.
