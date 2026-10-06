# ABC Layer 1 — Proof Sequence

Date: 2026-07-06  
Source: [`abc-layer1-results.md`](../../abc/layer1/results/abc-layer1-results.md)

This note linearizes the Layer 1 results into a proof sequence suitable
for the Layer 2 formalization.  It keeps the result-file notation and records
which statements are theorem-grade and which statements are handoff contracts
whose final dominance inputs are supplied by Layer 2.

---

## L1-P0 — Setting

Let

```math
r=\frac{n}{u},
\qquad
s=r-1,
\qquad
1<r<2,
\qquad
\frac12<s<\frac35.
```

Define support positions and gaps by

```math
q_j=\left\lfloor\frac{jn}{u}\right\rfloor,
\qquad
\mathfrak g_j=q_{j+1}-q_j.
```

The near-critical range for the ABC handoff is

```math
\frac32<\frac n u<\frac85,
```

which contains $\log_2 3$.

---

## L1-P1 — Support-Gap Rotation Coding

For $1<r<2$,

```math
\boxed{
\mathfrak g_j=1+\mathbf 1_{\{\{jr\}\ge 1-s\}}.
}
```

Equivalently, with

```math
\theta_j=\{jr\},
\qquad
d_j=jn-q_j u,
\qquad
0\le d_j<u,
```

one has

```math
\theta_j=\frac{d_j}{u}.
```

Every finite centered local support-gap word $w$ is therefore selected by a
connected rotation cylinder $I_w(s)=[A_w(s),B_w(s))$:

```math
w\text{ occurs at }j
\iff
\theta_j\in I_w(s).
```

**Proof.** Since $q_j=\lfloor jr\rfloor$,

```math
\mathfrak g_j=\lfloor(j+1)r\rfloor-\lfloor jr\rfloor.
```

Writing $r=1+s$ gives

```math
\mathfrak g_j
=1+\lfloor\theta_j+s\rfloor
=1+\mathbf 1_{\{\theta_j\ge 1-s\}}.
```

The identity $\theta_j=d_j/u$ follows by subtracting
$q_j=\lfloor jn/u\rfloor$ from $jn/u$.  Finite words are finite Boolean
combinations of rotation inequalities, which reduce to cylinder intervals in
this two-gap Sturmian setting.

---

## L1-P2 — Wall-Depth Criterion

For a centered local word $w$ with cylinder

```math
I_w(s)=[A_w(s),B_w(s)),
```

define

```math
\delta_w=d_j-uA_w(s).
```

Then

```math
\boxed{
w\text{ occurs at }j
\iff
0\le\delta_w<u(B_w(s)-A_w(s)).
}
```

Wall crossings occur at integer depth $0$ and at the cylinder width.

**Proof.** By L1-P1, $w$ occurs iff

```math
A_w(s)\le \frac{d_j}{u}<B_w(s).
```

Multiplying by $u$ and subtracting $uA_w(s)$ gives the displayed depth
criterion.

---

## L1-P3 — Main-Cylinder Determinant Address

The centered radius-3 word **2212121** has cylinder

```math
I_{2212121}(s)=[s,3-4s),
\qquad
\frac12<s<\frac35.
```

Set

```math
\delta=d_j-(n-u),
\qquad
M=8u-5n.
```

Then

```math
\boxed{
\textbf{2212121}\text{ occurs at }j
\iff
0\le\delta<M.
}
```

Writing

```math
J=j-1,
\qquad
P=q_j-1,
```

one has the intrinsic determinant identity

```math
\boxed{
\delta=Jn-Pu.
}
```

Thus the main-cylinder occurrence attaches the triangular address
$(J,P,\delta)$ with

```math
0\le Jn-Pu<8u-5n.
```

**Proof.** The cylinder endpoints give

```math
uA(s)=u(r-1)=n-u,
\qquad
u(B(s)-A(s))=u(3-5s)=8u-5n.
```

L1-P2 gives the occurrence criterion.  For the determinant identity,

```math
Jn-Pu
=(j-1)n-(q_j-1)u
=jn-q_j u-(n-u)
=d_j-(n-u)
=\delta.
```

---

## L1-P4 — Wall Neighborhood

Around the main cylinder, the radius-3 wall partition is:

| Word | Depth condition |
|---|---|
| **2122121** | $3u-2n\le\delta<0$ |
| **2212121** | $0\le\delta<8u-5n$ |
| **2212122** | $8u-5n\le\delta<5u-3n$ |

Therefore the union wall-neighborhood condition is

```math
3u-2n\le\delta<5u-3n.
```

**Proof.** This is the direct wall partition computed from the adjacent
radius-3 rotation cylinders, expressed in the common determinant-depth
coordinate of L1-P3.

---

## L1-P5 — Determinant-One Parent Forcing

Let $P/Q$ be a parent with

```math
Qn-Pu=1.
```

At support index $j=Q+1$,

```math
\theta_j=s+\frac1u,
\qquad
\delta=Qn-Pu=1.
```

If

```math
M=8u-5n>1,
```

then **2212121** occurs at $j$.  Moreover

```math
q_{Q+1}=P+1,
```

so the active phase

```math
p=P+2
```

satisfies

```math
p-1=q_{Q+1}.
```

**Proof.** Substitute $J=Q$ and the determinant-one hypothesis into L1-P3:
$\delta=1$.  If $M>1$, then $0<1<M$, forcing the main-cylinder word.  Also

```math
q_{Q+1}
=\left\lfloor \frac{(Q+1)n}{u}\right\rfloor
=\left\lfloor P+\frac{1+n}{u}\right\rfloor
=P+1
```

in the near-critical range where $1<n/u<2$.

---

## L1-P6 — Determinant-One Semiconvergent Chains

Fix a parent $P/Q$ and seed $(A,B)$ with

```math
QA-PB=1.
```

Define the chain

```math
(n_k,u_k)=(A+kP,B+kQ).
```

Then

```math
Qn_k-Pu_k=1
```

for every $k$, and

```math
M_k=8u_k-5n_k=(8B-5A)+k(8Q-5P).
```

If $P/Q<8/5$, then $M_k$ grows linearly with $k$.

**Proof.** Expand:

```math
Q(A+kP)-P(B+kQ)=QA-PB=1.
```

The formula for $M_k$ is linearity.  The slope is positive exactly when
$8Q-5P>0$, i.e. $P/Q<8/5$.

---

## L1-P7 — Positive-Defect Determinant Perturbation

Start from a determinant-one row $(n,u)$ with $Qn-Pu=1$, and set

```math
u_\Delta=u-\Delta.
```

Then

```math
\delta_\Delta=Qn-Pu_\Delta=1+P\Delta,
```

and

```math
M_\Delta=8u_\Delta-5n=M_0-8\Delta.
```

The no-wrap same-cylinder condition

```math
0\le\delta_\Delta<M_\Delta
```

is equivalent to

```math
(P+8)\Delta<M_0-1.
```

**Proof.** Direct substitution gives the determinant and margin changes.  The
same-cylinder inequality becomes

```math
1+P\Delta<M_0-8\Delta,
```

which is the displayed condition.

---

## L1-P8 — Survivor-Strip Positive-Defect Cost

Let

```math
u_{\max}(n)=\left\lfloor\frac{n}{\log_2 3}\right\rfloor,
\qquad
\Delta=u_{\max}(n)-u.
```

Then

```math
\boxed{
\varepsilon(n,u_{\max}-\Delta)
=
\varepsilon(n,u_{\max})+\Delta\log_2 3.
}
```

Consequently, for any slack

```math
\mathcal S_\kappa=\kappa z-\varepsilon(n,u),
```

one has

```math
\mathcal S_\kappa(n,u_{\max}-\Delta)
=
\mathcal S_\kappa(n,u_{\max})
\Delta(\kappa-\log_2 3).
```

In particular, if $\kappa<\log_2 3$, each positive-defect step decreases the
slack.

**Proof.** Substitute $u=u_{\max}-\Delta$ into
$\varepsilon(n,u)=n-u\log_2 3$.  The slack identity follows immediately.

**Layer 0 consequence.**  In the survivor strip
$0<\varepsilon(n,u)\le z/2^{71}$, a row with $\Delta\ge1$ needs
$z\gtrsim(\log_2 3)2^{71}$ before it can survive.  Below that scale the
survivor strip contains only the boundary row $\Delta=0$.

---

## L1-P9 — Arrival Region for Positive-Defect Rays

Along the determinant-one chain of L1-P6, a positive-defect offset $\Delta$
enters the wide-window same-cylinder region when

```math
k_{\mathrm{cyl}}(\Delta)
\le k < k_{\mathrm{CFsmall}}(\Delta),
```

where

```math
k_{\mathrm{cyl}}(\Delta)
=
\left\lceil
\frac{(P+8)\Delta+1-(8B-5A)}{8Q-5P}
\right\rceil,
```

and

```math
k_{\mathrm{CFsmall}}(\Delta)
=
\left\lceil
P\Delta+\frac{Q+\Delta-B}{Q}
\right\rceil.
```

For $k\ge k_{\mathrm{CFsmall}}(\Delta)$, the row re-enters the CF-small branch
$\delta_\Delta J<u_{k,\Delta}$.

**Proof.** The lower bound is L1-P7 solved along the chain.  The upper bound
is the CF-small inequality $\delta_\Delta J<u_{k,\Delta}$ written in chain
coordinates and solved for $k$.

---

## L1-P10 — CF-Small Bounded-Defect Classification

For a main-cylinder occurrence with determinant pair $(P,J)$ and defect

```math
\delta=Jn-Pu,
```

define the support scale $\kappa=J/u$.  If

```math
\delta J<u,
```

then:

```math
\delta<\frac1\kappa,
```

and

```math
\left|\frac n u-\frac P J\right|
=
\frac{\delta}{uJ}
<\frac1{J^2}.
```

Thus $P/J$ lies at convergent / intermediate-convergent quality for $n/u$.

**Proof.** The first inequality is $\delta J<u$ divided by $J$.  The
approximation identity follows from

```math
\frac n u-\frac P J
=
\frac{Jn-Pu}{uJ}
=
\frac{\delta}{uJ}.
```

The strict $1/J^2$ bound is again $\delta J<u$.

---

## L1-P11 — Dominant Endpoint Slack Algebra

For entrance $b$, active phase $p$, comparison phase $t$, and

```math
A_{p,t}=2^{\ell_t}\Pi_p-2^{\ell_p}\Pi_t>0,
```

the center-lower versus cap-upper comparison reduces to the integer slack

```math
\Phi^{\mathbb Z}_{p,t}
=
A_{p,t}\beta_p+B_{p,t}-\Pi_t\Pi_p h_A^{\mathrm{cmp}}(t),
```

where

```math
B_{p,t}=-c_t\Pi_p+c_p\Pi_t,
\qquad
h_A^{\mathrm{cmp}}(t)=x_t-(1+\epsilon)m_A.
```

The equivalent real endpoint form is

```math
\Phi_{p,t}
=
\Pi_p\Pi_t
\left(q_t(Q_p^{\mathrm{cap}})-x_t+\epsilon m_A\right).
```

**Proof.** Clear denominators in the affine comparison between the transported
center lower endpoint at phase $t$ and the active cap endpoint at phase $p$.
The displayed integer slack is the numerator after substituting the cap
integer endpoint $\beta_p$.  The real form is the same expression before the
cap-floor integer loss.

**Handoff note.**  This is an algebraic reduction.  The endpoint-dominance
claim saying that this comparison is the active one is a Layer 2 obligation.

---

## L1-P12 — Parent-Anchor Factorization

For a determinant-one row with parent $P/Q$ and active phase

```math
p=P+2,
```

the comparison anchor is

```math
t=2.
```

Let the fixed segment $2\to p$ have data $(P,O_*,C_*)$ and

```math
\Pi_*=3^{O_*}.
```

Then

```math
\boxed{
q_2(Q)=\frac{2^P q_p(Q)-C_*}{\Pi_*}.
}
```

At the real $p$-cap endpoint $q_p=m_A$,

```math
q_2(Q_p^{\mathrm{cap}})
=
\frac{2^P m_A-C_*}{\Pi_*}.
```

The comparison coefficient factors as

```math
A_{P+2,2}
=
2^h\Pi_{P+2}(2^P-\Pi_*),
\qquad h=b-p.
```

**Proof.** Iterate the affine transport relation along the fixed parent
segment of length $P$ from phase $2$ to phase $p=P+2$.  Solving the segment
transport for the phase-2 coordinate gives the displayed factorization.  The
coefficient factorization follows from the same segment product and separates
the entrance offset $h$ from the parent segment sign $2^P-\Pi_*$.

---

## Layer 1 Output Contract

Layer 1 supplies the formal address system used by Layer 2:

```text
support gaps = Sturmian rotation coding
finite local words = cylinder intervals
main parent cylinder = determinant depth 0 <= Jn-Pu < 8u-5n
determinant-one parent = active phase p=P+2 with support adjacency
positive-defect rows = determinant perturbations along parent rays
parent-anchor interface = active p=P+2, anchor t=2, entrance h=b-p
```

The final dominance and obstruction questions are not Layer 1 statements.
They begin in Layer 2 with the parent-anchor endpoint interface:

```text
prove endpoint dominance,
then prove the parent-anchor obstruction / reflected endpoint-root closure.
```
