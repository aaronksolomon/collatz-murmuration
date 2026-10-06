# ABC Layer 2 — Proof Sequence

Date: 2026-07-06  
Sources: [`abc-layer2-results.md`](../../abc/layer2/results/abc-layer2-results.md),
[`abc-layer2-work.md`](../../abc/layer2/work/abc-layer2-work.md),
[`abc-layer2-work-02.md`](../../abc/layer2/work/abc-layer2-work-02.md),
[`abc-layer2-work-03.md`](../../abc/layer2/work/abc-layer2-work-03.md),
[`checkpoint-note-2026-07-05.md`](../../../archive/checkpoint-note-2026-07-05.md)

This note linearizes the Layer 2 result stack into a formal proof sequence.  It
does not replace the result file; it is the theorem-facing derivation order.

Layer 2 has two linked tasks:

1. prove the parent-anchor obstruction ladder and clearance identities;
2. prove that the reflected parent-anchor phase is the endpoint-root /
   multiplier-extremal phase needed by the run-skeleton argument.

The endpoint-root branch is structurally reduced by work-03.  After importing
the Layer 1 rooted support-gap handoff, the remaining non-elementary lemmas are
Lemma N and Lemma P below.  Work-03 proves both in the form needed here; this
note imports them into the theorem sequence.

**Canonical-status note (2026-07-15).**  This proof sequence records the later
N/P proof extraction, but the arguments have not yet been integrated into or
hypothesis-audited against the canonical merged proof
[`ab-obstruction-proof-full.md`](ab-obstruction-proof-full.md).  For theorem
citation, N/P remain integration debts and the AB exclusion remains
conditional.  LB, B0, and TC are not closed by this sequence.

---

## L2-P0 — Layer 1 Input and Notation

Layer 1 supplies the parent-anchor handoff object:

```text
row:              determinant-one or positive-defect determinant ray
parent:           P/Q
active phase:     p=P+2
anchor phase:     t=2
entrance:         b=p+h
parent segment:   2 -> p with data (P, Pi_*, C_*)
```

The fixed segment transport is

```math
q_2(Q)=\frac{2^Pq_p(Q)-C_*}{\Pi_*}.
```

At the active cap endpoint,

```math
q_p(Q_p^{\mathrm{cap}})=m_A.
```

Throughout Layer 2,

```math
\mu=\frac{2^P}{\Pi_*}+\epsilon,
\qquad
\chi=\frac{C_*}{\Pi_*},
```

where $\epsilon$ is the local centered-gate parameter, distinct from the row
excess $\varepsilon=n-u\log_2 3$.

---

## L2-P1 — Gate Gap Equals Integer Slack

For a center lower comparison between active phase $p$ and comparison phase
$t$, with

```math
A_{p,t}>0,
```

define

```math
\Gamma^{\mathrm{ctr}}_{p,t}
=
\alpha^{\mathrm{ctr}}_{p,t}-\beta_p.
```

Then

```math
\boxed{
\Gamma^{\mathrm{ctr}}_{p,t}
=
\left\lceil
-\frac{\Phi^{\mathbb Z}_{p,t}}{A_{p,t}}
\right\rceil.
}
```

Therefore

```math
\Gamma^{\mathrm{ctr}}_{p,t}\le0
\iff
\Phi^{\mathbb Z}_{p,t}\ge0.
```

Here $h_A^{\mathrm{cmp}}(t)=x_t-(1+\epsilon)m_A$ is the Layer 1 comparison
height.

**Proof.**  The center lower endpoint is

```math
\alpha^{\mathrm{ctr}}_{p,t}
=
\left\lceil
\frac{\Pi_t\Pi_p h_A^{\mathrm{cmp}}(t)-B_{p,t}}{A_{p,t}}
\right\rceil.
```

Since $\beta_p\in\mathbb Z$,

```math
\alpha^{\mathrm{ctr}}_{p,t}-\beta_p
=
\left\lceil
\frac{\Pi_t\Pi_p h_A^{\mathrm{cmp}}(t)-B_{p,t}-A_{p,t}\beta_p}{A_{p,t}}
\right\rceil.
```

Using

```math
\Phi^{\mathbb Z}_{p,t}
=
A_{p,t}\beta_p+B_{p,t}-\Pi_t\Pi_p h_A^{\mathrm{cmp}}(t)
```

gives the formula.  Since $A_{p,t}>0$, the sign equivalence follows.

---

## L2-P2 — Parent-Anchor Clearance and Obstruction Ladder

For $p=P+2$, $t=2$, define

```math
\Psi(h)
=
\left(\frac{2^P}{\Pi_*}+\epsilon\right)m_A
-x_2-\frac{C_*}{\Pi_*}
=
\mu m_A-x_2-\chi.
```

Then

```math
\Phi^{\mathbb R}_{P+2,2}
=
\Pi_p\Pi_2\Psi(h),
```

and

```math
\Phi^{\mathbb Z}_{P+2,2}
=
\Pi_p\Pi_2\Psi(h)-A_{P+2,2}\theta_p,
\qquad
0\le\theta_p<1.
```

Hence

```math
\boxed{
\Psi(h)<0
\Longrightarrow
\Phi^{\mathbb Z}_{P+2,2}<0
\Longrightarrow
\Gamma^{\mathrm{ctr}}_{P+2,2}>0
\Longrightarrow
\mathcal A_p=\varnothing.
}
```

**Proof.**  Layer 1 gives

```math
q_2(Q_p^{\mathrm{cap}})
=
\frac{2^Pm_A-C_*}{\Pi_*}.
```

Adding the centered correction gives

```math
q_2(Q_p^{\mathrm{cap}})-x_2+\epsilon m_A
=
\left(\frac{2^P}{\Pi_*}+\epsilon\right)m_A
-x_2-\frac{C_*}{\Pi_*}
=
\Psi(h).
```

Clearing denominators gives the real slack.  Passing from the real cap point
to the integer cap endpoint subtracts the nonnegative floor-loss term
$A_{P+2,2}\theta_p$.  L2-P1 finishes the ladder.

---

## L2-P3 — Profile Recurrence and Green Response

For a row word $w$, the normalized cyclic profile satisfies

```math
x_{j+1}
=
a_jx_j+b_j,
\qquad
a_j=\frac{1+2w_j}{2},
\qquad
b_j=\frac{w_j}{2}.
```

For a positive-defect comparison $w^0\to w^\Delta$, set

```math
z_j=x_j^\Delta-x_j^0.
```

Then

```math
z_{j+1}
=
a_j^\Delta z_j+F_j^\Delta,
\qquad
F_j^\Delta=(w_j^\Delta-w_j^0)\left(x_j^0+\frac12\right).
```

The cyclic solution is

```math
z_j
=
\frac{1}{1-A_\Delta}
\sum_k R^\Delta_{k+1\to j}F_k^\Delta,
\qquad
A_\Delta=\frac{3^{u_\Delta}}{2^n}<1.
```

**Proof.**  Subtract the two profile recurrences.  Since both coefficient and
source differences are proportional to the bit flip, the forcing is the
displayed $F_j^\Delta$.  Iterating around the cycle and using
$A_\Delta<1$ gives the inverse.

---

## L2-P4 — Exact Clearance Decomposition

Let $r_0$ be a baseline minimizer, and define

```math
\sigma_\Delta=x_{r_0}^\Delta-m_A^\Delta\ge0.
```

Then

```math
m_A^\Delta=m_A^0+z_{r_0}-\sigma_\Delta,
\qquad
x_2^\Delta=x_2^0+z_2.
```

Substituting into $\Psi_\Delta=\mu_\Delta m_A^\Delta-x_2^\Delta-\chi_\Delta$
gives

```math
\boxed{
\Psi_\Delta
=
\Psi_0
+(\mu_\Delta-\mu_0)m_A^0
-(z_2-\mu_\Delta z_{r_0})
-\mu_\Delta\sigma_\Delta
-(\chi_\Delta-\chi_0).
}
```

Equivalently, with

```math
\mathcal C_\Delta
=
(z_2-\mu_\Delta z_{r_0})
+\mu_\Delta\sigma_\Delta
+(\chi_\Delta-\chi_0)
-(\mu_\Delta-\mu_0)m_A^0,
```

one has

```math
\boxed{
\Psi_\Delta=\Psi_0-\mathcal C_\Delta,
\qquad
\Psi_\Delta<0
\iff
\mathcal C_\Delta>\Psi_0.
}
```

**Proof.**  This is direct substitution and regrouping.

---

## L2-P5 — Tropical Minimum Response

Let

```math
h_A^0(s)=x_s^0-m_A^0\ge0.
```

Then

```math
\boxed{
\sigma_\Delta
=
\max_s(z_{r_0}-z_s-h_A^0(s)).
}
```

If $r_\Delta$ is a positive-defect minimizer, then

```math
\sigma_\Delta
=
z_{r_0}-z_{r_\Delta}-g_{r_\Delta}^0.
```

**Proof.**

```math
\sigma_\Delta
=
x_{r_0}^\Delta-\min_s x_s^\Delta
=
\max_s(x_{r_0}^\Delta-x_s^\Delta).
```

Substitute $x_s^\Delta=x_s^0+z_s$ and $x_{r_0}^0=m_A^0$.

---

## L2-P6 — Repointed Obstruction Inequality

For any positive-defect minimizer $r_\Delta$,

```math
\mathcal C_\Delta
=
z_2-\mu_\Delta z_{r_\Delta}
-\mu_\Delta g_{r_\Delta}^0
+T_{\mathrm{drift}},
```

where

```math
T_{\mathrm{drift}}
=
(\chi_\Delta-\chi_0)
-(\mu_\Delta-\mu_0)m_A^0.
```

Thus

```math
\boxed{
\Psi_\Delta<0
\iff
z_2-\mu_\Delta z_{r_\Delta}+T_{\mathrm{drift}}
>
\Psi_0+\mu_\Delta g_{r_\Delta}^0.
}
```

For any witness $s_*$, the sufficient form is

```math
z_2-\mu_\Delta z_{s_*}+T_{\mathrm{drift}}
>
\Psi_0+\mu_\Delta g_{s_*}^0
\Longrightarrow
\Psi_\Delta<0.
```

**Proof.**  Substitute the maximizer formula from L2-P5 into L2-P4.  For a
witness $s_*$, use $\sigma_\Delta\ge z_{r_0}-z_{s_*}-g_{s_*}^0$.

---

## L2-P7 — Transport Cocycle

For a segment word $v=(v_0,\ldots,v_{L-1})$,

```math
q_{\mathrm{out}}
=
\frac{2^Lq_{\mathrm{in}}-C(v)}{\Pi(v)},
\qquad
\Pi(v)=3^{O(v)},
```

where

```math
C(v)
=
\sum_{i=0}^{L-1}
v_i2^i3^{O_i^{\mathrm{after}}(v)},
\qquad
O_i^{\mathrm{after}}(v)=\sum_{s>i}v_s.
```

For the parent-anchor segment $2\to p$,

```math
\Pi_*=\Pi(v),
\qquad
C_*=C(v).
```

Therefore

```math
T_{\mathrm{drift}}
=
\frac{C(v^\Delta)-C(v^0)}{\Pi(v^\Delta)}
-
\left(
\frac{2^P}{\Pi(v^\Delta)}
-
\frac{2^P}{\Pi(v^0)}
+\epsilon_\Delta-\epsilon_0
\right)m_A^0.
```

If $\Pi(v^\Delta)=\Pi(v^0)=\Pi_*$, then

```math
T_{\mathrm{drift}}
=
\frac{C(v^\Delta)-C(v^0)}{\Pi_*}
-(\epsilon_\Delta-\epsilon_0)m_A^0.
```

**Proof.**  Compose the one-step transports
$q\mapsto (2q-v_i)/3^{v_i}$.  The multiplier gives $\Pi(v)$; the additive
constant satisfies the displayed finite cocycle sum.  Substitute
$\mu=2^P/\Pi(v)+\epsilon$ and $\chi=C(v)/\Pi(v)$ into
$T_{\mathrm{drift}}=(\chi_\Delta-\chi_0)-(\mu_\Delta-\mu_0)m_A^0$.

---

## L2-P8 — Two-Arc Repointed Kernel

Let $s_h$ be a proposed reflected phase.  Then

```math
z_2-\mu_\Delta z_{s_h}
=
\frac{1}{1-A_\Delta}
\sum_k K_h(k)F_k^\Delta,
```

where

```math
K_h(k)
=
R^\Delta_{k+1\to2}
-\mu_\Delta R^\Delta_{k+1\to s_h}.
```

The cuts $2$ and $s_h$ split the cycle into two arcs.  With

```math
R_h=R^\Delta_{2\to s_h},
\qquad
B_h=\mu_\Delta R_h,
```

the scalar signs are

```math
C_I=1-B_h,
\qquad
C_{II}=\mu_\Delta\left(\frac{A_\Delta}{B_h}-1\right).
```

Thus the good-sign regime is

```math
\boxed{
A_\Delta<B_h<1.
}
```

In this regime the repointed Green contrast is an exact two-arc transported
source-mass expression.

**Proof.**  Insert the cyclic Green inverse from L2-P3 for $z_2$ and
$z_{s_h}$.  On each of the two arcs, the transport to one endpoint factors
through the other, giving the two scalar factors above.

---

## L2-P9 — Reflected Interval Product and Discrepancy Dictionary

Using

```math
\mu_\Delta=\frac{1}{R^\Delta_{2\to p}}+\epsilon_\Delta,
\qquad
R^\Delta_{2\to s_h}=R^\Delta_{2\to p}R^\Delta_{p\to s_h},
```

one has

```math
\boxed{
B_h
=
R^\Delta_{p\to s_h}
+\epsilon_\Delta R^\Delta_{2\to s_h}.
}
```

For any interval $I=a\to b$,

```math
R^\Delta_I
=
\frac{3^{O_\Delta(I)}}{2^{\ell(I)}}
=
3^{O_\Delta(I)-\alpha_3\ell(I)},
\qquad
\alpha_3=\log_3 2.
```

Thus $R^\Delta_I<1$ iff

```math
O_\Delta(I)-\alpha_3\ell(I)<0.
```

At leading order, the good-sign regime is a two-sided negative-discrepancy
condition on the reflected interval and its complement.

**Proof.**  The first identity is segment product factorization.  The
discrepancy dictionary uses $2=3^{\alpha_3}$.

---

## L2-P10 — Switch-to-Profile Collapse

Define the switch functional

```math
S(s)=z_{r_0}-z_s-h_A^0(s).
```

For any two phases $s,t$,

```math
S(t)-S(s)=x_s^\Delta-x_t^\Delta.
```

Therefore

```math
\boxed{
S(s_h)\ge S(s)\ \forall s
\iff
x_{s_h}^\Delta\le x_s^\Delta\ \forall s.
}
```

So locating the reflected tropical maximizer is exactly locating the
positive-defect profile minimum.

**Proof.**  Expand $S(t)-S(s)$ and cancel the baseline terms:

```math
(z_s-z_t)+(h_A^0(s)-h_A^0(t))
=
(x_s^\Delta-x_s^0)-(x_t^\Delta-x_t^0)
+(x_s^0-x_t^0).
```

---

## L2-P11 — Valley Compression

For bit valleys $q$, the exact AB block valley maps are

```math
T_A(y)=\frac34y+\frac14,
\qquad
T_B(y)=\frac98y+\frac58.
```

In the shifted coordinate $\eta=y-1$,

```math
A:\eta\mapsto\frac34\eta,
\qquad
B:\eta\mapsto\frac98\eta+\frac34.
```

If the word contains at least one $B$ block, every valley value satisfies

```math
\boxed{y_q>1.}
```

Since

```math
T_A(y)-y=\frac{1-y}{4}<0,
\qquad
T_B(y)-y=\frac{y+5}{8}>0,
```

a global valley minimum can occur only at an `A -> B` transition valley.
Equivalently the local bit window is

```math
w_{q-2:q+2}=10110.
```

**Proof.**  The shifted cyclic recurrence has positive $B$ sources and
full-cycle multiplier $3^{u_\Delta}/2^n<1$, so the cyclic solution has
$\eta_q>0$.  The step sign formulas then force minima to sit after an $A$
decrease and before a $B$ increase.

---

## L2-P12 — Reflected AB Phase Convention

Define the reflected AB-boundary offset $\Chi_{\mathrm{rab}}$ independently of
the observed minimizer by the parent-anchor / triangular-address reflected
boundary convention.  The reflected AB phase is

```math
\boxed{
q_h\equiv p+\Chi_{\mathrm{rab}}-h\pmod n.
}
```

The local-cylinder consequence is

```math
w^\Delta_{q_h-2:q_h+2}=10110,
```

so $q_h$ is an `A -> B` transition valley.

**Convention closure.**  The definition is not made from the observed
minimizer.  Layer 1 fixes the parent-anchor triangular address and the
reflected AB-boundary offset $\Chi_{\mathrm{rab}}$.  Shifting the working word
by $p+h$ subtracts $h$ from the reflected boundary phase, giving
$q_h\equiv p+\Chi_{\mathrm{rab}}-h\pmod n$.  Because
$\Chi_{\mathrm{rab}}$ is the common reflected `A -> B` boundary offset, the
corresponding local cylinder is exactly `10110`.  L2-P11 then identifies this
phase as an `A -> B` transition valley.

---

## L2-P13 — Run-Level Recurrence

Index `A -> B` transition valleys by $i$, with phase $q_i$, and write the AB
block word as run pairs

```math
B^{b_i}A^{a_i}.
```

In the coordinate

```math
\phi_i=y_{q_i}+5,
```

the run-pair recurrence is

```math
\boxed{
\phi_{i+1}=\Gamma_i\phi_i+H_i,
\qquad
\Gamma_i=\left(\frac34\right)^{a_i}\left(\frac98\right)^{b_i},
\qquad
H_i=6\left(1-\left(\frac34\right)^{a_i}\right).
}
```

The source $H_i>0$ depends only on the following $A$-run length.  The
full-cycle product is

```math
P_{\mathrm{cyc}}
=
\prod_i\Gamma_i
=
\frac{3^{u_\Delta}}{2^n}
<1.
```

Minimizing $\phi_i$ is equivalent to minimizing the positive-defect profile
among `A -> B` transition valleys.

**Proof.**  Compose $B^b$ and $A^a$ in the shifted valley coordinate.  The
translation $\phi=y+5$ makes the $B$ run pure multiplication and gives the
displayed affine source for the $A$ run.

---

## L2-P14 — Contraction-Gap Stack

Root the run skeleton at the reflected cut $i_h$ and write

```math
\phi_t=\phi_{i_h+t}.
```

For the forward interval of length $t$, define

```math
A_t=\prod_{r=0}^{t-1}\gamma_r,
\qquad
S_t=\sum_{q=0}^{t-1}
\left(\prod_{r=q+1}^{t-1}\gamma_r\right)h_q.
```

Then

```math
\phi_t=A_t\phi_0+S_t.
```

Define

```math
G_t=S_t-(1-A_t)\phi_0.
```

Then

```math
\boxed{
G_t=\phi_t-\phi_0.
}
```

Thus the reflected run-minimum theorem is exactly

```math
G_t\ge0
\qquad(1\le t<m).
```

The complement interval gives

```math
G_t\ge0
\Longrightarrow
A_t>P_{\mathrm{cyc}}
\qquad(1\le t<m),
```

because the complement source is positive.  Therefore multiplier extremality
is necessary for run-minimality.

**Proof.**  The identity is direct subtraction from
$\phi_t=A_t\phi_0+S_t$.  The complement form is obtained from
$\phi_0=B_t\phi_t+T_t$, with $A_tB_t=P_{\mathrm{cyc}}$ and $T_t>0$.

---

## L2-P15 — Multiplier Walk Dictionary

For run-prefix counts

```math
A(t)=\sum_{i<t}a_i,
\qquad
B(t)=\sum_{i<t}b_i,
```

define

```math
\rho_*=\frac{\log(4/3)}{\log(9/8)},
\qquad
W(t)=B(t)-\rho_*A(t).
```

Then the log multiplier is

```math
\log A_t=\log\left(\frac98\right)W(t).
```

Thus multiplier extremality is

```math
\boxed{
W(t)>W(m)
\qquad(0<t<m).
}
```

This is the endpoint-record condition for the rooted run walk.

**Proof.**  Use

```math
\log A_t
=
A(t)\log\frac34+B(t)\log\frac98
=
\log\frac98\left(B(t)-\rho_*A(t)\right).
```

Since $\log(9/8)>0$, inequalities in $A_t$ are equivalent to inequalities in
$W(t)$.

---

## L2-P16 — Rooted AB Christoffel Handoff and Binary Run Skeleton

Layer 1 support gaps give an AB block word.  In the near-critical theorem
window, the rooted handoff is:

```math
N_B=2u_\Delta-n,
\qquad
N_A=2n-3u_\Delta,
\qquad
N=N_A+N_B=n-u_\Delta.
```

The Layer 1 support-gap convention uses

```math
\sigma_j=\left\lfloor \frac{jn}{u_\Delta}\right\rfloor,
\qquad
\mathfrak g_j=\sigma_{j+1}-\sigma_j.
```

Since $1<n/u_\Delta<2$, each $\mathfrak g_j$ is $1$ or $2$.  The excess word
$e_j=2-\mathfrak g_j$ is a mechanical word with one-count $2u_\Delta-n$.  The isolated
`1`-gap rule gives the first-return grouping

```math
2\mapsto A,
\qquad
1,2\mapsto B.
```

First return to the terminal `2`-gap cylinder preserves the rotation coding
(standard Sturmian first-return theory; see Morse--Hedlund, Lothaire,
Pytheas Fogg, and Berstel et al. in the references).
Consequently the rooted support-gap AB word is the balanced / mechanical AB
necklace with the displayed counts, primitive Christoffel when
$\gcd(2u_\Delta-n,n-u_\Delta)=1$.

The run-pair alphabet then collapses in the window

```math
\frac{11}{7}<\frac n{u_\Delta}<\frac85
```

to

```math
\boxed{
B^{b_i}A^{a_i}=B^{2+c_i}A,
\qquad
c_i\in\{0,1\}.
}
```

The binary skeleton has

```math
m=|c|=N_A=2n-3u_\Delta,
\qquad
k=\#1(c)=8u_\Delta-5n.
```

Then $A(t)=t$, $B(t)=2t+C(t)$, and with

```math
\lambda_*=\rho_*-2,
```

the multiplier walk becomes

```math
\boxed{
W(t)=C(t)-\lambda_*t.
}
```

**Proof.**  Balancedness with $B$-density $>1/2$ forbids adjacent $A$'s, so
$a_i=1$.  The average $B$-run length lies between $2$ and $3$, so balancedness
forces $b_i\in\{2,3\}$.  The count identities follow from the support-gap
counts and from $N_B=\sum_i b_i=2m+\sum_i c_i$.  The rooted agreement is the
Layer 1 first-return convention: the same terminal `2`-gap cylinder supplies
both the AB block root and the Layer 2 `A -> B` transition indexing.

---

## L2-P17 — Endpoint-Root Existence and Suffix-Clearance Dictionary

For a cyclic binary skeleton $c$ of length $m$ and one-count $k$, define

```math
C_0=0,
\qquad
C_j=\sum_{a<j}c_a-\lambda_*j,
\qquad
C_{j+m}=C_j+D,
\qquad
D=k-\lambda_*m.
```

If $D<0$, the unique minimum prefix cut $i_0$ satisfies

```math
C_{i_0+m}<C_{i_0+t}
\qquad(0<t<m),
```

so endpoint roots exist.

For any cut $i$, define

```math
N_i(L)=\#1([i-L,i)_{\mathrm{cyc}}),
\qquad
\mu(i)=\min_{1\le L<m}(\lambda_*L-N_i(L)).
```

Then

```math
\boxed{
i\in E_{\rho_*}
\iff
\mu(i)>0.
}
```

**Proof.**  The minimum-prefix proof uses the negative full-cycle drift.  For
the dictionary, put $L=m-t$ and compute

```math
C_{i+t}-C_{i+m}
=
C_{i-L}^{\mathrm{lift}}-C_i
=
\lambda_*L-N_i(L).
```

---

## L2-P18 — Critical-Window Maximin Criterion

Suppose $(L_*,p_*)$ satisfies:

```math
N_i(L_*)\ge p_*
\qquad\text{for all }i,
```

```math
N_{i_h}(L_*)=p_*,
```

and

```math
N_{i_h}(L)\le p_*+\lambda_*(L-L_*)
\qquad(1\le L<m).
```

Then

```math
\boxed{
\mu(i_h)=\max_i\mu(i)=\lambda_*L_*-p_*.
}
```

If $\lambda_*L_*-p_*>0$, then $i_h\in E_{\rho_*}$.

**Proof.**  The first condition gives

```math
\mu(i)\le\lambda_*L_*-p_*
```

for every $i$.  The affine barrier gives

```math
\lambda_*L-N_{i_h}(L)
\ge
\lambda_*L_*-p_*
```

for every $L$, with equality at $L=L_*$.  Therefore $i_h$ attains the
universal maximin value.  L2-P17 gives endpoint-root membership.

---

## L2-P19 — Active Lower-Approximant Pair

Set

```math
\alpha=\frac{k}{m}<\lambda_*,
\qquad
f(L)=\lambda_*L-\lfloor\alpha L\rfloor.
```

Define

```math
L_*\in\operatorname*{argmin}_{1\le L<m}f(L),
\qquad
p_*=\lfloor\alpha L_*\rfloor,
\qquad
\delta_*=f(L_*).
```

Then

```math
\boxed{
\delta_*=\min_{1\le L<m}f(L)>0.
}
```

For a balanced skeleton of slope $\alpha$, every length-$L$ interval has count
$\lfloor\alpha L\rfloor$ or $\lceil\alpha L\rceil$.  Hence

```math
N_i(L_*)\ge p_*
\qquad\text{for all }i.
```

**Proof.**  The minimization statement is by definition.  Positivity follows
from $\lfloor\alpha L\rfloor/L\le\alpha<\lambda_*$.  The interval-count bound
is standard balanced-word arithmetic.

---

## L2-P20 — Lemma N: Row Upper-Approximant Exclusion

**Extraction status:** Proved in this sequence from work-03; canonical merged
proof integration audit pending.

Let

```math
\alpha=\frac{k}{m}<\lambda_*,
\qquad
\varepsilon=\lambda_*-\alpha>0,
\qquad
K\equiv -k^{-1}\pmod m,
\qquad
1\le K<m,
```

and let $(L_*,p_*)$ be the active pair from L2-P19.  Define the first
upper-approximant denominator

```math
Q_+
:=
\min\left\{
s\ge1:
\frac{\lceil s\alpha\rceil}{s}<\lambda_*
\right\},
```

with $Q_+=+\infty$ if no such denominator occurs in the finite range needed
below.

The row upper-approximant exclusion proved in work-03 is

```math
\boxed{
m-K\le Q_+,
\qquad
K>L_*\Longrightarrow K-L_*<Q_+.
}
```

Equivalently, no rational of the form $\lceil s\alpha\rceil/s$ lies below
$\lambda_*$ for the post-$K$ distances $1\le s<m-K$, nor for the active
back-distance $s=K-L_*$ when $K>L_*$.

The compact modular-Farey form used in the numerical diagnostics is

```math
Q=\left\lceil K\alpha\right\rceil=\frac{kK+1}{m},
\qquad
\alpha<\lambda_*<\frac QK,
\qquad
mQ-kK=1.
```

**Proof.**  This is the row-family arithmetic lemma extracted from
[`abc-layer2-work-03.md`](../../abc/layer2/work/abc-layer2-work-03.md), Entry 28 and its
addendum.
The active lower-record corridor identifies the first
possible upper rational $\lceil s\alpha\rceil/s$ below $\lambda_*$ and proves
that the two denominator ranges needed by B0 do not reach it.  The compact
$Q/K$ version is the modular upper Farey-neighbor restatement: because
$K\equiv-k^{-1}\pmod m$,

```math
mQ-kK=1,
```

so $k/m$ and $Q/K$ are determinant-one Farey neighbors.  The standard
continued-fraction / Farey fact that adjacent fractions have no intermediate
reduced rational of denominator below the denominator sum is the outside input
used here; see Hardy--Wright, Chs. III and X.  In the row corridor this
excludes the needed upper approximants, giving the displayed $Q_+$ bounds.

---

## L2-P21 — Dangerous-Set Saturation from Lemma N

Define

```math
f(L)=\lambda_*L-\lfloor\alpha L\rfloor
=
\varepsilon L+\left\{\frac{kL}{m}\right\},
\qquad
1\le L<m.
```

Then

```math
\boxed{
\max_{1\le L<m}f(L)=f(K)
}
```

and

```math
\boxed{
f(K)<1+\delta_*.
}
```

Consequently,

```math
0\le f(L)-\delta_*<1
\qquad(1\le L<m),
```

so

```math
\boxed{
\lfloor\lambda_*L-\delta_*\rfloor
=
\lfloor\alpha L\rfloor
\qquad(1\le L<m).
}
```

Equivalently,

```math
\boxed{
\mathcal D=\{1,\ldots,m-1\}.
}
```

**Proof.**  Write $r_L\equiv kL\pmod m$ with $0\le r_L<m$.
For $L\le K$, $K$ has maximal residue because

```math
r_K=m-1.
```

Thus $f(L)\le f(K)$ is automatic for $L\le K$.

For $L>K$, set $s=L-K$.  Since $kK\equiv-1\pmod m$,

```math
kL\equiv -1+ks\pmod m.
```

Therefore

```math
m-1-r_L
=
m\left(\left\lceil\frac{ks}{m}\right\rceil-\frac{ks}{m}\right)
=
m(\lceil s\alpha\rceil-s\alpha).
```

The inequality $f(L)\le f(K)$ is equivalent to

```math
\lambda_*s\le \lceil s\alpha\rceil.
```

Here $1\le s<m-K\le Q_+$, so $s<Q_+$.  By the definition of $Q_+$, no such
$s$ has $\lceil s\alpha\rceil/s<\lambda_*$.  Hence
$\lambda_*s\le\lceil s\alpha\rceil$, and $f(K)$ is maximal.

It remains to prove $f(K)<1+\delta_*$.  Since

```math
\delta_*=
\varepsilon L_*+\frac{r_*}{m},
\qquad
r_*\equiv kL_*\pmod m,
```

B0.3 is the inequality

```math
\varepsilon K<\delta_*+\frac1m,
```

or equivalently

```math
m\varepsilon(K-L_*)<r_*+1.
```

If $K\le L_*$ this is automatic.  If $K>L_*$, put $d=K-L_*$.  Then

```math
kd\equiv -1-r_*\pmod m,
```

so

```math
r_*+1
=
m\left(\left\lceil\frac{kd}{m}\right\rceil-\frac{kd}{m}\right)
=
m(\lceil d\alpha\rceil-d\alpha).
```

The desired inequality becomes

```math
\lambda_*<\frac{\lceil d\alpha\rceil}{d}.
```

Lemma N gives $d=K-L_*<Q_+$, so
$\lceil d\alpha\rceil/d\ge\lambda_*$.  Equality is impossible because
$\lambda_*$ is irrational while the left-hand side is rational.  Therefore
$f(K)<1+\delta_*$.

Since L2-P19 gives $\delta_*=\min f$, the inequalities above imply
$0\le f(L)-\delta_*<1$ for all $1\le L<m$.  The floor identity follows
immediately, and the dangerous set saturates.

---

## L2-P22 — Rational-Rotation Singleton Barrier

Use the lower mechanical convention

```math
c_j(\beta)
=
\lfloor(j+1)\alpha+\beta\rfloor
-
\lfloor j\alpha+\beta\rfloor.
```

Let

```math
q(i)\equiv q_0+ki\pmod m,
\qquad
\beta_i=\frac{q(i)}{m}.
```

For a dangerous length $L$, the affine-barrier failure arc is

```math
[0,\{L\alpha\}).
```

If $\mathcal D=\{1,\ldots,m-1\}$, then

```math
\bigcup_{L\in\mathcal D}[0,\{L\alpha\})
=
[0,(m-1)/m).
```

Thus the only allowed orbit point is

```math
\boxed{
q=m-1.
}
```

**Proof.**  Multiplication by $k$ permutes the nonzero residues modulo $m$:

```math
\{\{L\alpha\}:1\le L<m\}
=
\left\{\frac1m,\frac2m,\ldots,\frac{m-1}{m}\right\}.
```

The anchored arcs therefore union to $[0,(m-1)/m)$, leaving the unique top
grid point $(m-1)/m$.  This is the finite rational-rotation version of the
mechanical-word intercept description cited in L2-P16.

---

## L2-P23 — Lemma P: Parent-Anchor Top-Cut Theorem

**Extraction status:** Proved in this sequence from work-03; canonical merged
proof convention and integration audit pending.

The reflected phase convention gives

```math
q_h\equiv p+\Chi_{\mathrm{rab}}-h\pmod n,
\qquad
p=parent\_P+2.
```

Let `phase_to_index` be the projection from `A -> B` transition phase to
run-skeleton index:

```math
i_h=phase\_to\_index[q_h].
```

Lemma P is the parent-anchor top-cut congruence:

```math
\boxed{
q_0+ki_h\equiv -1\pmod m.
}
```

Equivalently,

```math
\boxed{
q(i_h)=m-1.
}
```

**Proof.**  This is the parent-anchor phase congruence extracted from
[`abc-layer2-work-03.md`](../../abc/layer2/work/abc-layer2-work-03.md), Entry 28 and its
addendum,
by unpacking the repository conventions.  The derivation is as follows.

First, the Layer 1 triangular address fixes the active parent phase
$p=parent\_P+2$ and the reflected AB-boundary offset
$\Chi_{\mathrm{rab}}$.  For entrance offset $h$, shifting the working word by
$p+h$ sends the reflected boundary to

```math
q_h\equiv p+\Chi_{\mathrm{rab}}-h\pmod n.
```

Second, the Layer 2 run skeleton indexes `A -> B` transition phases
$q_i$ by cut index $i$.  The projection `phase_to_index` is the inverse of
this phase list on transition phases, so

```math
i_h=phase\_to\_index[q_h].
```

Third, the lower-mechanical coordinate of the same shifted skeleton is a
rational rotation orbit.  If $q_0$ is the coordinate of cut `0`, then

```math
q(i)\equiv q_0+ki\pmod m.
```

This is the rational mechanical coordinate law for slope $k/m$.

Finally, work-03 Entry 28 expands the reflected parent-anchor convention into the
mechanical coordinate statement

```math
\Phi(q_h)\equiv -1\pmod m,
```

where $\Phi(q_i)=q(i)$ on `A -> B` transition phases.  Substituting
$q_h$ and $i_h=phase\_to\_index[q_h]$ gives

```math
q_0+k\,phase\_to\_index[
(parent\_P+2+\Chi_{\mathrm{rab}}-h)\bmod n
]
\equiv -1\pmod m,
```

which is the displayed congruence.  Equivalently, $q(i_h)=m-1$.

Work-03's cut-level q-convention audit is recorded only as numerical
provenance against tautology: it computes $q_0$ from cut `0` and verifies the
congruence after the fact on the current panels.  The proof itself is the
definition chase through triangular address, reflected AB-boundary phase,
transition-phase projection, and rational mechanical coordinates.

---

## L2-P24 — Reflected Endpoint-Root Membership

The reflected parent-anchor cut $i_h$ lies in $E_{\rho_*}$.

**Proof.**  L2-P16 gives the balanced binary skeleton with slope
$\alpha=k/m$.  L2-P19 gives the universal critical-window lower count.  Lemma
N and L2-P21 give dangerous-set saturation.  L2-P22 says the affine-barrier
allowed orbit point is the unique top mechanical point $q=m-1$.  Lemma P
identifies the reflected cut with that point.  Therefore the reflected cut
satisfies the affine barrier in L2-P18.  L2-P18 gives $\mu(i_h)>0$, and
L2-P17 gives

```math
\boxed{
i_h\in E_{\rho_*}.
}
```

This proves the standalone multiplier-extremal condition CG-4 for the
reflected cut.

---

## L2-P25 — Current Layer 2 Output and Remaining Work

The formal endpoint-root branch is closed by the following proved inputs:

1. **Rooted AB Christoffel handoff**: L2-P16 imports the Layer 1 support-gap
   first-return convention and gives the balanced run skeleton.
2. **Lemma N**: L2-P20 proves the row upper-approximant exclusion

   ```math
   m-K\le Q_+,
   \qquad
   K>L_*\Longrightarrow K-L_*<Q_+.
   ```

3. **Lemma P**: L2-P23 proves the parent-anchor top-cut congruence

   ```math
   q_0+ki_h\equiv -1\pmod m.
   ```

Therefore L2-P24 supplies CG-4.  The remaining Layer 2 tasks outside this
endpoint-root branch are:

- **CG-5 tie classification refinement**: source dominance $G_t\ge0$ is
  proved in **IAP-L2-FP** by the backward-product argument.  The remaining
  refinement is primitive strictness and imprimitive period-return equality
  structure.
- **Leg B transport closure**: prove the transported source-mass,
  drift-spike, and small-row estimates needed for $\Psi_\Delta<0$ once the
  reflected phase is supplied.  The upper reflected transport sign
  $R^\Delta_{p\to s_h}<1$ is closed in **IAP-L2-FP** by L2-F26.  The
  exact-contact reverse-cross sub-branch of the boundary-orientation problem is
  closed separately in **IAP-L2-D2CB-FP**.
- **Determinant-one baseline branch**: finish the baseline channel-opening
  inequality $\Psi_0\le0$ for the determinant-one branch.

---

## References

[Morse--Hedlund 1940] M. Morse and G. A. Hedlund, "Symbolic dynamics II:
Sturmian trajectories," *American Journal of Mathematics* 62 (1940), 1--42.
Used for the rotation-coding view of Sturmian words.

[Lothaire 2002] M. Lothaire, *Algebraic Combinatorics on Words*, Cambridge
University Press, 2002.  Chapter 2 gives the modern Sturmian-word treatment,
including mechanical words, balance, and factor/cylinder descriptions.

[Pytheas Fogg 2002] N. Pytheas Fogg, *Substitutions in Dynamics, Arithmetics
and Combinatorics*, Lecture Notes in Mathematics 1794, Springer, 2002.
Chapter 6 covers Sturmian systems and first-return / rotation-coding
viewpoints.

[Berstel et al. 2009] J. Berstel, A. Lauve, C. Reutenauer, F. Saliola,
*Combinatorics on Words: Christoffel Words and Repetitions in Words*, CRM
Monograph Series Vol. 27, AMS, 2009.  Used for finite Christoffel words,
balanced necklaces, and their relation to rational mechanical words.

[Hardy--Wright 2008] G. H. Hardy and E. M. Wright, *An Introduction to the
Theory of Numbers*, 6th ed., Oxford University Press, 2008.  Chapters III and
X are used for Farey neighbors, continued fractions, and semiconvergent /
denominator-exclusion facts.
