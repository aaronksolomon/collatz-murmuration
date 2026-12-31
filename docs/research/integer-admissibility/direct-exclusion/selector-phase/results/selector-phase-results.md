# Selector Phase — Core Results

Date: 2026-07-18  
Status: canonical results extracted from the frozen selector-phase program

This file is the first-class source for the selector program's reusable
word, address, shadow, and stability results.  The surrounding v4 exclusion
architecture is frozen and does not prove cycle exclusion, but the results
below remain valid in their stated scopes.  Historical labels are retained as
aliases so older references remain resolvable.

The AB minimax theorem itself is imported from
[`ab-minimax-proof.md`](../../../../ab-minimax/ab-minimax-proof.md), not renumbered
here.  Selector arithmetic, terminal-carry, and cap/contact results continue in
[`selector-phase-arithmetic-results.md`](selector-phase-arithmetic-results.md).

## Setup

Let $w=w_0\cdots w_{n-1}$ be a rooted binary word with $u$ one-bits and
$D=2^n-3^u>0$.  The accelerated branches are

```math
C_0(x)=\frac x2,
\qquad
C_1(x)=\frac{3x+1}{2},
\qquad
a_0=\frac12,
\quad
a_1=\frac32.
```

Let $X_t=\rho_t(w)/D$ be the rational fixed-coordinate profile.  Let
$R\in[0,2^n)$ be the least parity-cylinder residue at the selected root, with

```math
R=\sum_{t=0}^{n-1}\ell_t2^t,
\qquad
R^{<t}=\sum_{j<t}\ell_j2^j.
```

For $S_t=\sum_{j<t}w_j$, define $A_t^{\mathrm{pref}}$ by

```math
2^tT_{w_0\cdots w_{t-1}}(x)
=3^{S_t}x+A_t^{\mathrm{pref}},
```

and the triangular quotient by

```math
q_t^{\mathrm{tri}}
=\frac{3^{S_t}R^{<t}+A_t^{\mathrm{pref}}}{2^t}.
```

Here $A_t^{\mathrm{pref}}$ is a local affine numerator, while
$A_t^{\mathrm{hom}}$ below is the whole-prefix homogeneous multiplier.  Both
are distinct from the reserved mechanical rooted numerator $A_i$.

Separately, define the ordinary integer shadow by

```math
q_0=R,
\qquad
q_{t+1}=C_{w_t}(q_t).
```

The superscript on $q_t^{\mathrm{tri}}$ is retained until SP-R2 identifies it
with the ordinary shadow on a zero-address suffix.

## SP-R1 — Triangular Address Recurrence and Zero-Tail Equivalence

There is a unique residue $R(w)\in[0,2^n)$ such that

```math
x\text{ follows }w
\iff
x\equiv R(w)\pmod{2^n}.
```

For every $t<n$,

```math
\ell_t\equiv w_t-q_t^{\mathrm{tri}}\pmod2.
```

For every $0\le B\le n$,

```math
R<2^B
\iff
\ell_t=0\quad(B\le t<n).
```

*By one-bit parity-cylinder lifting for existence, uniqueness, and the
recurrence, and by uniqueness of the binary expansion of $R\in[0,2^n)$ for
the zero-tail equivalence.*

**Status:** Proved.  Historical alias: L2A / E1.

## SP-R2 — Zero-Tail Integer Itinerary

If $R<2^B$, then the triangular quotient and ordinary integer shadow coincide
on the suffix, and

```math
q_t^{\mathrm{tri}}=q_t,
\qquad
q_{t+1}=C_{w_t}(q_t)
\qquad(B\le t<n).
```

*By SP-R1: every high address correction is multiplied by
$\ell_t=0$.*

**Status:** Proved.  Historical alias: the itinerary part of L2A / E2.

## SP-R3 — Suffix Residue and Singleton Upgrade

Let $s=w_B\cdots w_{N-1}$ have length $L=N-B$.  There is a unique residue
$r_2(s)\in[0,2^L)$ whose first $L$ accelerated parities are $s$, and every
integer suffix entrance realizing $s$ satisfies

```math
q_B\equiv r_2(s)\pmod{2^L}.
```

If $R<2^B$ and $L>2B$, then

```math
q_B=r_2(s).
```

*By one-bit lifting modulo $2^L$; then
$q_B<2^{2B}<2^L$ because each of the first $B$ accelerated steps grows a
positive integer by at most a factor of two.*

**Status:** Proved.  Historical alias: L3 / E3.

## SP-R4 — Affine Zero-Address Suffix

On a zero-address suffix put

```math
P_t=\prod_{m=0}^{t-1}a_{w_{B+m}}
=\frac{3^{\sum_{m<t}w_{B+m}}}{2^t}.
```

There is a common affine term $H_t$ such that

```math
X_{B+t}=P_tX_B+H_t,
\qquad
q_{B+t}=P_tq_B+H_t,
```

and hence

```math
X_{B+t}-q_{B+t}=P_t(X_B-q_B)
\qquad(0\le t\le N-B).
```

*By composing the common affine suffix branches supplied by SP-R2 and
subtracting the two compositions.*

**Status:** Proved.  Historical alias: L4A / E4.

## SP-R5 — Global Shadow and Integral Lift

Put

```math
\delta_{\mathrm{cyc}}=1-\frac{3^u}{2^n}=\frac D{2^n},
\qquad
\Delta_{\mathrm{sh}}=T_w(R)-R,
\qquad
E_{\mathrm{sh}}=\frac{\Delta_{\mathrm{sh}}}{\delta_{\mathrm{cyc}}},
```

and

```math
A_t^{\mathrm{hom}}
=\prod_{m<t}a_{w_m}
=\frac{3^{\sum_{m<t}w_m}}{2^t}.
```

Then

```math
X_t=q_t+A_t^{\mathrm{hom}}E_{\mathrm{sh}}
\qquad(0\le t\le n).
```

If $X_j$ is a positive integer fixed coordinate at cyclic root $j$, then

```math
X_j=R_j+2^nk_j,
\qquad
k_j\in\mathbb Z_{\ge0},
```

and at that root

```math
\Delta_{\mathrm{sh},j}=Dk_j,
\qquad
E_{\mathrm{sh},j}=2^nk_j.
```

Consequently $0<X_j<2^B\le2^n$ forces $k_j=0$ and $R_j=X_j<2^B$.

*By the affine fixed-point identity
$\Delta_{\mathrm{sh}}=\delta_{\mathrm{cyc}}(X_0-R)$ and induction on $t$;
integrality gives the unique lift of $R_j$ modulo $2^n$.*

**Status:** Proved.  Historical alias: L4B / E5.

## SP-R6 — Centered Stability-Cell Fence

Define

```math
G_A^-(w)=\frac1{m_A}\max_t\bigl(h_A(t)-h_w(t)\bigr)_+,
```

where $m(w)=\min_tX_t(w)$, $h_w(t)=X_t(w)-m(w)$, and $m_A,h_A$
are the corresponding AB quantities.  If

```math
m(w)\ge fm_A,
\qquad
G_A^-(w)\le\sigma,
```

then for every $t$,

```math
X_t(w)\ge fm_A+h_A(t)-\sigma m_A.
```

*By expanding the definition of $G_A^-$ and adding the floor bound.*

**Status:** Proved.  Historical alias: L1A.

## SP-R7 — Pullback Fence

Under the hypotheses of SP-R6,

```math
E_{\mathrm{sh}}\ge
\Theta_{\mathrm{all}}(f,\sigma)
:=
\max_{0\le t<n}
\frac{(f+h_A(t)/m_A-\sigma)m_A-q_t}
{A_t^{\mathrm{hom}}}.
```

*By substituting SP-R5 into SP-R6, dividing by the positive homogeneous
multiplier, and maximizing over $t$.*

**Status:** Proved.  Historical alias: L5-Fence / E6.

## SP-R8 — Witness Implies Centered Damage

If $m(w)\ge fm_A$ and for some $t$ and $\eta\ge0$,

```math
X_t(w)\le
\left(f+\frac{h_A(t)}{m_A}-\eta\right)m_A,
```

then

```math
G_A^-(w)\ge\eta.
```

*By $h_w(t)=X_t(w)-m(w)\le X_t(w)-fm_A$ and the definition of
$G_A^-$.  The same argument applies after maximizing over any suffix.*

**Status:** Proved.  Historical alias: L6 / E7.

## SP-R9 — Explicit Low-Entry Supply for Linear Caps

Let $B(n)\ge\alpha n$ for a fixed $\alpha>0$.  The imported Rhin
two-logarithm estimate for $n\log 2-u\log 3$ gives

```math
m_A<0.211n^{14.3}.
```

Hence every $n$ satisfying

```math
0.211n^{14.3}<2^{\alpha n}
```

has the following property: at the minimum root of any integer-cycle
candidate,

```math
X_j=m(w)\le m_A<2^{B(n)},
```

so SP-R5 forces lift zero and SP-R1 supplies a zero high-address tail.  For
$B(n)=\lceil n/4\rceil$, the displayed sufficient inequality holds for every
$n\ge505$.

*By AB minimax, the explicit Rhin lower bound for
$n\log 2-u\log 3$, and SP-R5.*

**Status:** Proved for fixed linear caps.  Historical alias: L2B.  This is a
Rhin/Baker-type imported bound, not an uninstantiated generic Baker constant.

## SP-R10 — Exact L1B Branch Partition

For a candidate word, the predicates

```math
m(w)<fm_A,
\qquad
G_A^-(w)>C/n,
```

and their simultaneous complements form an exhaustive partition.  In the
complement, a supplied zero-address suffix further partitions exactly by

```math
\min_{t\in J}X_t\le Mm_A
\quad\text{or}\quad
\min_{t\in J}X_t>Mm_A.
```

The first is the suffix upper-gate case; the second is the high-suffix escape
case.  This is a routing identity only: it does not exclude either residual
branch.

*By the law of excluded middle applied successively to the displayed
inequalities.*

**Status:** Proved exhaustive split; no exclusion theorem.  Historical alias:
L1B exact branch decomposition.

## SP-R11 — Same-Branch Cancellation

In the V-step block comparison used by the L1B certificate, the local forcing
$F(s,e)$ vanishes whenever the singleton and AB profiles traverse the same
branch word on the block.  Thus only branch mismatches contribute; with the
historical sign convention,

```math
(w_t^{\mathrm{AB}},w_t)=(1,0)\Longrightarrow F>0,
\qquad
(w_t^{\mathrm{AB}},w_t)=(0,1)\Longrightarrow F<0.
```

*By subtracting the two identical affine block recurrences; their common
inhomogeneous part cancels.*

**Status:** Proved local identity.  Historical alias: Cancellation Lemma.

## SP-R12 — Local Shifted-Margin Lemma

Let $J=[B,N)$ be a consecutive suffix with $N-B\ge2$ and $m_A>0$.  Write in
units of $m_A$

```math
y_j(x)=z_j+P_jx,
\qquad
r_j=\frac{h_A(j)}{m_A},
\qquad
\mu_s(x;f)=\max_{j\in J}\{f+r_j-y_j(x)\}.
```

Assume $P_j>0$ and $r_j\ge0$ for every $j\in J$.  For each internal step
$j\to j+1$, let $w_j\in\{0,1\}$ be the suffix bit and let
$a_j=w_j^{\mathrm{AB}}\in\{0,1\}$ be the AB bit on the same indexed step.
Put

```math
\lambda=\frac1{m_A},
\qquad
\nu=\frac1{2m_A}.
```

Let

```math
I_s(f,M)=\{x:f\le\min_{j\in J}y_j(x)\le M\}.
```

Assume $I_s(f,M)\ne\varnothing$, $|J|\ge2$, $0<f<M<1$, and

```math
K=\eta+M-f<\frac{1-M}{2}.
```

Define the upper-contact endpoint and its nonnegative excesses by

```math
\Omega_M=\max_{j\in J}\frac{M-z_j}{P_j},
\qquad
\Delta_j=y_j(\Omega_M)-M\ge0.
```

Assume the following exact transition tables hold on every internal step:

```math
\Delta_{j+1}
=
\begin{cases}
(\Delta_j-M)/2, & w_j=0,\\
(3\Delta_j+M+\lambda)/2, & w_j=1,
\end{cases}
```

and

```math
r_{j+1}
=
\begin{cases}
(r_j-1)/2, & a_j=0,\\
(3r_j+1)/2+\nu, & a_j=1.
\end{cases}
```

Then

```math
\inf_{x\in I_s(f,M)}\mu_s(x;f)\ge\eta.
```

**Proof.** Since every $P_j>0$,

```math
I_s(f,M)
=
\left[
\max_j\frac{f-z_j}{P_j},
\Omega_M
\right],
```

and $\mu_s(x;f)$ is nonincreasing in $x$.  It is therefore enough to work at
$x=\Omega_M$.  Choose an upper-contact index $i$, so $\Delta_i=0$, and put
$G_j=r_j-\Delta_j$.

If $r_i\ge K$, then

```math
\mu_s(\Omega_M;f)
\ge f+r_i-M
\ge f+K-M
=\eta.
```

Suppose $r_i<K$.  If $i<N-1$, nonnegativity of $\Delta_{i+1}$ rules out
$w_i=0$, because that branch would give $\Delta_{i+1}=-M/2$.  Similarly,
$a_i=0$ would give $r_{i+1}=(r_i-1)/2<0$, since
$r_i<K<(1-M)/2<1$.  Thus $(w_i,a_i)=(1,1)$, and
$\nu=\lambda/2$ gives

```math
G_{i+1}
=\frac32r_i+\frac{1-M}{2}
\ge\frac{1-M}{2}>K.
```

If $i=N-1$, use the internal predecessor step $i-1\to i$.  The equation
$\Delta_i=0$ first rules out $w_{i-1}=1$ and then gives
$w_{i-1}=0$ and $\Delta_{i-1}=M$.  The inequality
$r_i<K<(1-M)/2<1/2$ rules out $a_{i-1}=1$.  Hence
$a_{i-1}=0$, $r_{i-1}=2r_i+1$, and

```math
G_{i-1}=2r_i+1-M\ge1-M>K.
```

In either low-contact branch some adjacent $j\in J$ has $G_j>K$, so

```math
\mu_s(\Omega_M;f)
=f-M+\max_{j\in J}G_j
>f-M+K
=\eta.
```

Monotonicity on $I_s(f,M)$ completes the proof. $\square$

**Status:** Proved under the displayed local transition tables.  The
singleton suffix $N-B=1$, verification that every theorem-scope D3 suffix
obeys these tables with the same step indexing, and the global D3/L5B lift
remain outside this result.  Historical aliases: HSE Case A shifted-margin
lemma and L5B local no-shield adjacency lemma.

## Scope boundary

SP-R1--SP-R12 do not prove that an arbitrary integer-cycle word lies in the
centered stability cell, do not prove positivity of
$\Theta_{\mathrm{all}}$, and do not close the high-suffix escape branch.  Those
were the principal open debts of the frozen architecture.

## Provenance map

| Canonical results | Principal historical sources |
|---|---|
| SP-R1--SP-R8 | [`integer-admissibility-exact-lemmas.md`](../../../archive/integer-admissibility-exact-lemmas.md), historical v4 outline ([unavailable](../../../../../release/availability.md)) |
| SP-R9 | historical v4 outline ([unavailable](../../../../../release/availability.md)) §4 |
| SP-R10--SP-R11 | [`l1b-work.md`](../lemma1-work/work/l1b-work.md) |
| SP-R12 | [`lemma1b-low-entry-damage-spike.md`](../lemma1-work/reference/lemma1b-low-entry-damage-spike.md), [`lemma5b-final-scale-proof.md`](../lemma5-work/proofs/lemma5b-final-scale-proof.md) |
