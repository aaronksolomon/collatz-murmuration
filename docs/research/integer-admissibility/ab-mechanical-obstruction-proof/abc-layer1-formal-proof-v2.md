

# ABC Layer 1 — Formal Proof Draft v2

Date: 2026-07-08

Canonical name: **IAP-L1-FP**.

Layer 1 is a formal support-gap and parent-address layer.  It uses the row
language and Layer 0 cycle consequence from **IAP-L0-FP**, then proves the
rotation-cylinder, wall-depth, determinant-parent, positive-defect, and
parent-anchor facts needed by later layers.

Formal dependency:

- **IAP-L0-FP** — ABC Layer 0 Formal Proof.  Supplies the row definitions and
  the Layer 0 cycle consequence stated in L1.0 below.

Published dependencies:

- **Beatty 1926** for floor-sequence support positions.
- **Morse--Hedlund 1940**, **Lothaire 2002**, and **Pytheas Fogg 2002** for
  Sturmian rotation codings and cylinder intervals.
- **Hardy--Wright 2008** for continued fractions, Farey neighbors, and
  intermediate convergents.

---

## L1.0 — Layer 0 input and Layer 1 scope

**Imported theorem from Layer 0.**  If a nontrivial positive integer Collatz
cycle has row $(n,u)$, then

```math
0<\varepsilon(n,u)\le \frac{z(n,u)}{2^{71}},
\qquad
z(n,u)=n-u,
\qquad
\varepsilon(n,u)=n-u\log_2 3.
```

**Definition.**  Throughout Layer 1, set

```math
r=\frac n u,
\qquad
s=r-1.
```

The **Layer 1 near-critical window** is

```math
\frac32<r<\frac85,
\qquad\text{equivalently}\qquad
\frac12<s<\frac35.
```

**Definition.**  For a row $(n,u)$ in the Layer 1 window, define support
positions and support gaps by

```math
q_j=\left\lfloor\frac{jn}{u}\right\rfloor,
\qquad
g_j=q_{j+1}-q_j.
```

Indices are interpreted in the support sequence, not in the full Collatz orbit.
The support-gap sequence records the gaps between consecutive odd-step support
positions.

**Remark.**  The Layer 1 window is an additional local hypothesis.  The Layer 0
input restricts any hypothetical nontrivial cycle to the survivor strip; Layer
1 analyzes rows inside the near-critical ABC window.

---

## L1.1 — Support-gap rotation coding

**Theorem.**  Let $(n,u)$ be a row with $1<r=n/u<2$ and $s=r-1$.  Then

```math
g_j=1+\mathbf 1_{\{\{jr\}\ge 1-s\}}.
```

If

```math
\theta_j=\{jr\},
\qquad
d_j=jn-q_j u,
\qquad
0\le d_j<u,
```

then

```math
\theta_j=\frac{d_j}{u}.
```

Consequently, every finite centered support-gap word $w$ is selected by a
connected rotation cylinder

```math
I_w(s)=[A_w(s),B_w(s))
```

such that

```math
w\text{ occurs at }j
\quad\Longleftrightarrow\quad
\theta_j\in I_w(s).
```

**Proof.**  By definition,

```math
q_j=\lfloor jr\rfloor,
\qquad
g_j=\lfloor(j+1)r\rfloor-\lfloor jr\rfloor.
```

Write

```math
jr=\lfloor jr\rfloor+\theta_j,
\qquad
0\le\theta_j<1.
```

Since $r=1+s$,

```math
(j+1)r=\lfloor jr\rfloor+\theta_j+1+s.
```

Taking floors gives

```math
\lfloor(j+1)r\rfloor
=
\lfloor jr\rfloor+1+\lfloor\theta_j+s\rfloor.
```

Because $0<s<1$,

```math
\lfloor\theta_j+s\rfloor
=
\begin{cases}
0, & \theta_j<1-s,\\
1, & \theta_j\ge 1-s.
\end{cases}
```

Thus

```math
g_j=1+\mathbf 1_{\{\theta_j\ge1-s\}}
=1+\mathbf 1_{\{\{jr\}\ge1-s\}}.
```

Next,

```math
\frac{jn}{u}=q_j+\theta_j.
```

Multiplying by $u$ gives

```math
jn=q_j u+u\theta_j,
```

so

```math
d_j=jn-q_j u=u\theta_j,
\qquad
\theta_j=\frac{d_j}{u}.
```

A finite centered support-gap word imposes finitely many rotation constraints of
the form

```math
\{\theta+\ell s\}\in[0,1-s)
\qquad\text{or}\qquad
\{\theta+\ell s\}\in[1-s,1),
```

for finitely many offsets $\ell$.  In the two-gap Sturmian setting, the
intersection of these constraints is a connected cylinder interval.  Hence
there are endpoints $A_w(s)$ and $B_w(s)$ such that

```math
w\text{ occurs at }j
\quad\Longleftrightarrow\quad
\theta_j\in[A_w(s),B_w(s)).
```

---

## L1.2 — Wall-depth criterion

**Criterion.**  Let $w$ be a centered support-gap word with cylinder

```math
I_w(s)=[A_w(s),B_w(s)).
```

Define its wall-depth coordinate at support index $j$ by

```math
\delta_w=d_j-uA_w(s).
```

Then

```math
w\text{ occurs at }j
\quad\Longleftrightarrow\quad
0\le\delta_w<u(B_w(s)-A_w(s)).
```

**Proof.**  By L1.1,

```math
w\text{ occurs at }j
\quad\Longleftrightarrow\quad
A_w(s)\le\theta_j<B_w(s).
```

Using $\theta_j=d_j/u$ gives

```math
A_w(s)\le\frac{d_j}{u}<B_w(s).
```

Since $u>0$, multiply by $u$ and subtract $uA_w(s)$:

```math
0\le d_j-uA_w(s)<u(B_w(s)-A_w(s)).
```

This is exactly the stated criterion.

---

## L1.3 — Main cylinder determinant address

**Theorem.**  In the Layer 1 window $1/2<s<3/5$, the centered radius-$3$
support-gap word $2212121$ has cylinder

```math
I_{2212121}(s)=[s,3-4s).
```

Set

```math
\delta=d_j-(n-u),
\qquad
M=8u-5n.
```

Then

```math
2212121\text{ occurs at }j
\quad\Longleftrightarrow\quad
0\le\delta<M.
```

If

```math
J=j-1,
\qquad
P=q_j-1,
```

then

```math
\delta=Jn-Pu.
```

**Proof.**  For $w=2212121$, the cylinder endpoint data are

```math
A_w(s)=s,
\qquad
B_w(s)=3-4s.
```

Since

```math
s=r-1=\frac n u-1=\frac{n-u}{u},
```

we have

```math
uA_w(s)=us=n-u.
```

The cylinder width is

```math
B_w(s)-A_w(s)=(3-4s)-s=3-5s.
```

Therefore

```math
u(B_w(s)-A_w(s))=u(3-5s)=3u-5(n-u)=8u-5n=M.
```

Applying L1.2 gives

```math
2212121\text{ occurs at }j
\quad\Longleftrightarrow\quad
0\le d_j-(n-u)<M,
```

which is the displayed condition $0\le\delta<M$.

For the determinant identity,

```math
Jn-Pu=(j-1)n-(q_j-1)u
=jn-n-q_j u+u
=jn-q_j u-(n-u).
```

Since $d_j=jn-q_j u$, this equals

```math
d_j-(n-u)=\delta.
```

Thus $\delta=Jn-Pu$.

---

## L1.4 — Adjacent wall-neighborhood criterion

**Criterion.**  Around the main cylinder, the adjacent radius-$3$ cylinder
partition in the common depth coordinate $\delta=d_j-(n-u)$ is:

| Word | Depth condition |
|---|---|
| $2122121$ | $3u-2n\le\delta<0$ |
| $2212121$ | $0\le\delta<8u-5n$ |
| $2212122$ | $8u-5n\le\delta<5u-3n$ |

Therefore the union wall-neighborhood condition is

```math
3u-2n\le\delta<5u-3n.
```

**Proof.**  The three displayed intervals are adjacent half-open intervals in
the same coordinate $\delta$:

```math
[3u-2n,0),
\qquad
[0,8u-5n),
\qquad
[8u-5n,5u-3n).
```

Their union is

```math
[3u-2n,5u-3n),
```

which is precisely the stated condition.

---

## L1.5 — Determinant-one parent forcing

**Theorem.**  Let $P/Q$ be a parent fraction satisfying

```math
Qn-Pu=1.
```

At support index

```math
j=Q+1,
```

the main-cylinder depth is

```math
\delta=1.
```

If

```math
M=8u-5n>1,
```

then the word $2212121$ occurs at $j=Q+1$.

Moreover,

```math
q_{Q+1}=P+1.
```

If the active phase is defined by

```math
p=P+2,
```

then

```math
p-1=q_{Q+1}.
```

**Proof.**  In L1.3, the determinant coordinate is

```math
\delta=Jn-Pu,
\qquad
J=j-1.
```

For $j=Q+1$, we have $J=Q$, so

```math
\delta=Qn-Pu=1.
```

If $M>1$, then

```math
0\le1<M.
```

By L1.3, $2212121$ occurs at $j=Q+1$.

To compute $q_{Q+1}$, start from

```math
Qn-Pu=1.
```

Then

```math
\frac{(Q+1)n}{u}=P+\frac{n+1}{u}.
```

In the Layer 1 window, $1<n/u<8/5$.  For nontrivial rows in this scope, assume
$u\ge3$.  Then

```math
1<\frac{n+1}{u}<\frac85+\frac13<2.
```

Hence

```math
\left\lfloor\frac{n+1}{u}\right\rfloor=1,
```

and therefore

```math
q_{Q+1}
=
\left\lfloor\frac{(Q+1)n}{u}\right\rfloor
=P+1.
```

With $p=P+2$, this gives

```math
p-1=P+1=q_{Q+1}.
```

**Remark.**  The mild hypothesis $u\ge3$ is automatic for the nontrivial large
rows targeted by the full integer-admissibility chain.  If Layer 1 is used
outside that chain, it should be stated explicitly.

---

## L1.6 — Determinant-one semiconvergent chains

**Theorem.**  Fix a parent $P/Q$ and a seed row $(A,B)$ satisfying

```math
QA-PB=1.
```

Define

```math
(n_k,u_k)=(A+kP,B+kQ).
```

Then

```math
Qn_k-Pu_k=1
```

for every integer $k$, and

```math
M_k=8u_k-5n_k=(8B-5A)+k(8Q-5P).
```

If $P/Q<8/5$, then $M_k$ grows linearly with $k$.

**Proof.**  Substitute $n_k=A+kP$ and $u_k=B+kQ$:

```math
Qn_k-Pu_k
=
Q(A+kP)-P(B+kQ)
=QA+kQP-PB-kPQ.
```

The mixed terms cancel, so

```math
Qn_k-Pu_k=QA-PB=1.
```

Next,

```math
M_k=8u_k-5n_k
=8(B+kQ)-5(A+kP)
=(8B-5A)+k(8Q-5P).
```

The coefficient of $k$ is positive exactly when

```math
8Q-5P>0,
```

which is equivalent to $P/Q<8/5$.

---

## L1.7 — Positive-defect determinant perturbation

**Theorem.**  Start from a determinant-one row $(n,u)$ with parent $P/Q$:

```math
Qn-Pu=1.
```

For an integer defect $\Delta\ge0$, set

```math
u_\Delta=u-\Delta.
```

Then

```math
\delta_\Delta=Qn-Pu_\Delta=1+P\Delta,
```

and

```math
M_\Delta=8u_\Delta-5n=M_0-8\Delta,
\qquad
M_0=8u-5n.
```

The same-cylinder no-wrap condition

```math
0\le\delta_\Delta<M_\Delta
```

is equivalent to

```math
(P+8)\Delta<M_0-1.
```

**Proof.**  Substitute $u_\Delta=u-\Delta$:

```math
Qn-Pu_\Delta=Qn-P(u-\Delta)=Qn-Pu+P\Delta=1+P\Delta.
```

Also,

```math
M_\Delta=8(u-\Delta)-5n=(8u-5n)-8\Delta=M_0-8\Delta.
```

The upper same-cylinder inequality is

```math
1+P\Delta<M_0-8\Delta.
```

Equivalently,

```math
(P+8)\Delta<M_0-1.
```

The lower inequality $0\le\delta_\Delta$ is automatic for $\Delta\ge0$ and
$P\ge0$.

---

## L1.8 — Survivor-strip positive-defect cost

**Theorem.**  Let

```math
u_{\max}(n)=\left\lfloor\frac{n}{\log_2 3}\right\rfloor,
\qquad
\Delta=\nu_{\max}(n)-u.
```

Then

```math
\varepsilon(n,\nu_{\max}-\Delta)
=
\varepsilon(n,\nu_{\max})+\Delta\log_2 3.
```

For

```math
\mathcal S_\kappa(n,u)=\kappa z(n,u)-\varepsilon(n,u),
```

one has

```math
\mathcal S_\kappa(n,\nu_{\max}-\Delta)
=
\mathcal S_\kappa(n,\nu_{\max})
+\Delta(\kappa-\log_2 3).
```

If $\kappa<\log_2 3$, each positive-defect step decreases
$\mathcal S_\kappa$.

**Proof.**  By definition,

```math
\varepsilon(n,u)=n-u\log_2 3.
```

Substituting $u=\nu_{\max}-\Delta$ gives

```math
\varepsilon(n,\nu_{\max}-\Delta)
=n-(\nu_{\max}-\Delta)\log_2 3
=\varepsilon(n,\nu_{\max})+\Delta\log_2 3.
```

Since $z(n,u)=n-u$, replacing $\nu_{\max}$ by $\nu_{\max}-\Delta$ increases
$z$ by $\Delta$.  Therefore

```math
\kappa z(n,\nu_{\max}-\Delta)
=
\kappa z(n,\nu_{\max})+\kappa\Delta.
```

Combining this with the excess identity gives

```math
\mathcal S_\kappa(n,\nu_{\max}-\Delta)
=
\mathcal S_\kappa(n,\nu_{\max})
+\Delta(\kappa-\log_2 3).
```

If $\kappa<\log_2 3$, the coefficient $\kappa-\log_2 3$ is negative, so each
increase of $\Delta$ decreases $\mathcal S_\kappa$.

---

## L1.9 — Arrival region for positive-defect rays

**Criterion.**  Along the determinant-one chain of L1.6, a positive-defect
offset $\Delta$ enters the same-cylinder region when

```math
k\ge k_{\mathrm{cyl}}(\Delta),
```

where

```math
k_{\mathrm{cyl}}(\Delta)
=
\left\lfloor
\frac{(P+8)\Delta+1-(8B-5A)}{8Q-5P}
\right\rfloor+1.
```

The floor-plus-one convention is endpoint-sensitive: equality with the cylinder
wall is excluded.

The same row re-enters the CF-small branch when

```math
k\ge k_{\mathrm{CFsmall}}(\Delta),
```

where

```math
k_{\mathrm{CFsmall}}(\Delta)
=
\left\lfloor
P\Delta+\frac{Q+\Delta-B}{Q}
\right\rfloor+1.
```

For integers $k$ satisfying

```math
k_{\mathrm{cyl}}(\Delta)
\le k<k_{\mathrm{CFsmall}}(\Delta),
```

the row lies in the same-cylinder, non-CF-small arrival region.

**Proof.**  By L1.6,

```math
M_k=(8B-5A)+k(8Q-5P).
```

By L1.7, same-cylinder no-wrap is equivalent to

```math
(P+8)\Delta<M_k-1.
```

Substitution gives

```math
(P+8)\Delta
<
(8B-5A)+k(8Q-5P)-1.
```

In the branch $8Q-5P>0$, this is equivalent to

```math
k>
\frac{(P+8)\Delta+1-(8B-5A)}{8Q-5P}.
```

The least integer satisfying the strict inequality is the displayed
floor-plus-one value of $k_{\mathrm{cyl}}(\Delta)$.

The CF-small branch is

```math
\delta_\Delta J<u_{k,\Delta}.
```

With $J=Q$, $\delta_\Delta=1+P\Delta$, and
$u_{k,\Delta}=B+kQ-\Delta$, this becomes

```math
(1+P\Delta)Q<B+kQ-\Delta.
```

Equivalently,

```math
k>
P\Delta+\frac{Q+\Delta-B}{Q}.
```

The least integer satisfying this strict inequality is the displayed
floor-plus-one value of $k_{\mathrm{CFsmall}}(\Delta)$.

---

## L1.10 — CF-small bounded-defect classification

**Theorem.**  For a main-cylinder occurrence with determinant pair $(P,J)$ and
defect

```math
\delta=Jn-Pu,
```

define

```math
\kappa=\frac Ju.
```

If

```math
\delta J<u,
```

then

```math
\delta<\frac1\kappa,
```

and

```math
\left|\frac n u-\frac P J\right|
=
\frac{\delta}{uJ}
<
\frac1{J^2}.
```

Hence $P/J$ is of convergent or intermediate-convergent quality for $n/u$.

**Proof.**  Since $\kappa=J/u$,

```math
\frac1\kappa=\frac uJ.
```

The hypothesis $\delta J<u$ gives

```math
\delta<\frac uJ=\frac1\kappa.
```

Also,

```math
\frac n u-\frac P J
=
\frac{Jn-Pu}{uJ}
=
\frac{\delta}{uJ}.
```

In the main-cylinder branch, $\delta>0$, so the absolute value is the same.
The hypothesis $\delta J<u$ implies

```math
\frac{\delta}{uJ}<\frac{u/J}{uJ}=\frac1{J^2}.
```

Therefore

```math
\left|\frac n u-\frac P J\right|<\frac1{J^2}.
```

By the standard continued-fraction theorem, $P/J$ has convergent or
intermediate-convergent approximation quality.

---

## L1.11 — Dominant endpoint slack algebra

**Definition.**  For entrance $b$, active phase $p$, comparison phase $t$, and
transport data $(\ell_s,\Pi_s,c_s)$, set

```math
q_s(Q)=\frac{2^{\ell_s}Q-c_s}{\Pi_s}.
```

Define

```math
A_{p,t}=2^{\ell_t}\Pi_p-2^{\ell_p}\Pi_t,
\qquad
B_{p,t}=-c_t\Pi_p+c_p\Pi_t.
```

For comparison height

```math
h_t=x_t-(1+\epsilon)m_A,
```

define the cleared integer endpoint slack

```math
\Phi^{\mathbb Z}_{p,t}
=
A_{p,t}\beta_p+B_{p,t}-\Pi_t\Pi_p h_t.
```

**Theorem.**  The corresponding real endpoint expression is

```math
\Phi_{p,t}
=
\Pi_p\Pi_t
\left(q_t(Q_p^{\mathrm{cap}})-x_t+\epsilon m_A\right).
```

The integer expression $\Phi^{\mathbb Z}_{p,t}$ is obtained from the real
endpoint expression by substituting the integer cap endpoint $\beta_p$ for the
real cap endpoint.

**Proof.**  The transported coordinate at phase $s$ is

```math
q_s(Q)=\frac{2^{\ell_s}Q-c_s}{\Pi_s}.
```

Clearing denominators between the phase-$p$ and phase-$t$ affine forms produces
coefficient

```math
A_{p,t}=2^{\ell_t}\Pi_p-2^{\ell_p}\Pi_t
```

and affine constant

```math
B_{p,t}=-c_t\Pi_p+c_p\Pi_t.
```

Substituting the integer cap endpoint $\beta_p$ yields

```math
\Phi^{\mathbb Z}_{p,t}
=
A_{p,t}\beta_p+B_{p,t}-\Pi_t\Pi_p h_t.
```

Before replacing the real cap endpoint by $\beta_p$, the same cleared
comparison has real endpoint form

```math
\Pi_p\Pi_t
\left(q_t(Q_p^{\mathrm{cap}})-x_t+\epsilon m_A\right).
```

This proves the algebraic equivalence.

**Remark.**  Layer 1 supplies only the endpoint algebra.  Any assertion that a
particular comparison is dominant belongs to the Layer 2 obstruction argument.

---

## L1.12 — Parent-anchor factorization

**Theorem.**  Let $(n,u)$ be a determinant-one row with parent $P/Q$ and active
phase

```math
p=P+2.
```

Let the comparison anchor be $t=2$.  Suppose the fixed segment $2\to p$ has
data $(P,O_*,C_*)$, and set

```math
\Pi_*=3^{O_*}.
```

Then

```math
q_2(Q)=\frac{2^P q_p(Q)-C_*}{\Pi_*}.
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
\qquad
h=b-p.
```

**Proof.**  The segment from phase $2$ to phase $p=P+2$ has length $P$.
Iterating the accelerated affine transport along this segment gives

```math
q_p(Q)=\frac{\Pi_*q_2(Q)+C_*}{2^P}.
```

Solving for $q_2(Q)$ gives

```math
q_2(Q)=\frac{2^Pq_p(Q)-C_*}{\Pi_*}.
```

At the real cap endpoint, $q_p(Q_p^{\mathrm{cap}})=m_A$, so

```math
q_2(Q_p^{\mathrm{cap}})
=
\frac{2^Pm_A-C_*}{\Pi_*}.
```

For the coefficient factorization,

```math
A_{p,2}=2^{\ell_2}\Pi_p-2^{\ell_p}\Pi_2.
```

Because $p=P+2$, the entrance lengths differ by the fixed parent segment:

```math
\ell_2=\ell_p+P.
```

The odd multiplier from phase $2$ to phase $p$ is $\Pi_*$, so in the common
entrance-normalized convention,

```math
\Pi_2=\Pi_*\Pi_p.
```

Substitution gives

```math
A_{P+2,2}
=
2^{\ell_p+P}\Pi_p-2^{\ell_p}\Pi_*\Pi_p
=
2^{\ell_p}\Pi_p(2^P-\Pi_*).
```

With $\ell_p=h$ and $\Pi_p=\Pi_{P+2}$, this is

```math
A_{P+2,2}
=
2^h\Pi_{P+2}(2^P-\Pi_*).
```

---

## L1.13 — Layer 1 interface theorem

**Theorem.**  Let $(n,u)$ be an admissible row satisfying

```math
\frac32<\frac n u<\frac85.
```

Let

```math
r=\frac n u,
\qquad
s=r-1,
\qquad
q_j=\left\lfloor\frac{jn}{u}\right\rfloor,
\qquad
g_j=q_{j+1}-q_j,
\qquad
d_j=jn-q_j u.
```

For a support index $j$, set

```math
J=j-1,
\qquad
P=q_j-1,
\qquad
\delta=Jn-Pu,
\qquad
M=8u-5n.
```

Then the following conclusions hold.

1. **Rotation coding.**  The support gaps satisfy

   ```math
   g_j=1+\mathbf 1_{\{\{jr\}\ge1-s\}},
   \qquad
   r=\frac n u,
   \qquad
   s=r-1.
   ```

2. **Cylinder selection.**  Every finite centered support-gap word $w$ has a
   rotation cylinder $I_w(s)=[A_w(s),B_w(s))$ satisfying

   ```math
   w\text{ occurs at }j
   \quad\Longleftrightarrow\quad
   0\le d_j-uA_w(s)<u(B_w(s)-A_w(s)).
   ```

3. **Main-cylinder determinant address.**  For the word $2212121$,

   ```math
   2212121\text{ occurs at }j
   \quad\Longleftrightarrow\quad
   0\le Jn-Pu<8u-5n,
   ```

   with $J=j-1$ and $P=q_j-1$ as above.

4. **Determinant-one parent address.**  If a fraction $P/Q$ satisfies

   ```math
   Qn-Pu=1,
   ```

   and $8u-5n>1$, then $2212121$ occurs at support index $j=Q+1$ and

   ```math
   p=P+2,
   \qquad
   p-1=q_{Q+1}.
   ```

5. **Positive-defect perturbation.**  If $Qn-Pu=1$ and
   $u_\Delta=u-\Delta$ with $\Delta\ge0$, then

   ```math
   Qn-Pu_\Delta=1+P\Delta,
   \qquad
   8u_\Delta-5n=(8u-5n)-8\Delta.
   ```

   The same-cylinder no-wrap condition is equivalent to

   ```math
   (P+8)\Delta<8u-5n-1.
   ```

6. **CF-small classification.**  If a main-cylinder occurrence satisfies

   ```math
   \delta J<u,
   \qquad
   \delta=Jn-Pu,
   ```

   then

   ```math
   \left|\frac n u-\frac P J\right|<\frac1{J^2},
   ```

   so $P/J$ is of convergent or intermediate-convergent quality for $n/u$.

7. **Parent-anchor transport.**  In the determinant-one parent scope with
   $p=P+2$ and comparison anchor $t=2$,

   ```math
   q_2(Q)=\frac{2^Pq_p(Q)-C_*}{\Pi_*},
   \qquad
   q_2(Q_p^{\mathrm{cap}})=\frac{2^Pm_A-C_*}{\Pi_*},
   ```

   and

   ```math
   A_{P+2,2}=2^h\Pi_{P+2}(2^P-\Pi_*),
   \qquad
   h=b-p.
   ```

If, in addition, $(n,u)$ supports a nontrivial positive integer Collatz cycle,
then the imported Layer 0 theorem gives

```math
0<\varepsilon(n,u)\le\frac{z(n,u)}{2^{71}}.
```

Therefore any supported admissible row satisfying $3/2<n/u<8/5$ has both the
Layer 1 support-gap/parent-address structure above and the Layer 0
survivor-strip bound.

**Proof.**

1. Since $3/2<n/u<8/5$, we have $1<r<2$ and $1/2<s<3/5$.  Thus L1.1 applies
   and gives the rotation formula for $g_j$.

2. Applying L1.2 to any centered support-gap word $w$ gives the cylinder
   selection criterion

   ```math
   0\le d_j-uA_w(s)<u(B_w(s)-A_w(s)).
   ```

3. Applying L1.3 to $w=2212121$ gives

   ```math
   2212121\text{ occurs at }j
   \quad\Longleftrightarrow\quad
   0\le Jn-Pu<8u-5n.
   ```

4. If $Qn-Pu=1$ and $8u-5n>1$, then L1.5 gives occurrence of $2212121$ at
   $j=Q+1$ and gives

   ```math
   p=P+2,
   \qquad
   p-1=q_{Q+1}.
   ```

5. Under the same determinant-one hypothesis, L1.7 gives

   ```math
   Qn-Pu_\Delta=1+P\Delta,
   \qquad
   8u_\Delta-5n=(8u-5n)-8\Delta,
   ```

   and the same-cylinder no-wrap condition

   ```math
   (P+8)\Delta<8u-5n-1.
   ```

6. If a main-cylinder occurrence additionally satisfies $\delta J<u$, then
   L1.10 gives

   ```math
   \left|\frac n u-\frac P J\right|<\frac1{J^2}.
   ```

7. In the determinant-one parent scope with $p=P+2$ and comparison anchor
   $t=2$, L1.12 gives the parent-anchor transport identities and the
   coefficient factorization.

8. If $(n,u)$ supports a nontrivial positive integer Collatz cycle, then the
   imported Layer 0 theorem in L1.0 gives

   ```math
   0<\varepsilon(n,u)\le\frac{z(n,u)}{2^{71}}.
   ```

The theorem follows by collecting these conclusions.

---

## Remarks for later documents

1. Cite **L1.13** when a later layer needs the full citable Layer 1 conclusion:
   for any supported admissible row satisfying $3/2<n/u<8/5$, the row has the
   listed support-gap, determinant-parent, positive-defect, CF-small, and
   parent-anchor structure, and also satisfies the Layer 0 survivor-strip
   inequality.

2. Cite **L1.3** when only the main-cylinder determinant address is needed:

   ```math
   2212121\text{ occurs at }j
   \quad\Longleftrightarrow\quad
   0\le Jn-Pu<8u-5n.
   ```

3. Cite **L1.5** when using the determinant-one parent fact $Qn-Pu=1$ to force
   $j=Q+1$, $p=P+2$, and $p-1=q_{Q+1}$.

4. Cite **L1.7** and **L1.9** for positive-defect arrival and same-cylinder
   no-wrap calculations.

5. Cite **L1.11** and **L1.12** only for endpoint-algebra and parent-anchor
   transport.  They do not prove the Layer 2 obstruction.

---

## References

**IAP-L0-FP.**  ABC Layer 0 Formal Proof.  Supplies row definitions and the
Layer 0 cycle consequence used in L1.0 and L1.13.

**Beatty 1926.**  S. Beatty, "Problem 3173," *American Mathematical Monthly*
33 (1926), 159.  Used for the floor-sequence support-position framework.

**Morse--Hedlund 1940.**  M. Morse and G. A. Hedlund, "Symbolic dynamics II:
Sturmian trajectories," *American Journal of Mathematics* 62 (1940), 1--42.
Used for the rotation-coding view of Sturmian words.

**Lothaire 2002.**  M. Lothaire, *Algebraic Combinatorics on Words*,
Cambridge University Press, 2002.  Used for Sturmian words, balance, and
factor-cylinder structure.

**Pytheas Fogg 2002.**  N. Pytheas Fogg, *Substitutions in Dynamics,
Arithmetics and Combinatorics*, Lecture Notes in Mathematics 1794, Springer,
2002.  Used for Sturmian symbolic dynamics and first-return/cylinder facts.

**Hardy--Wright 2008.**  G. H. Hardy and E. M. Wright, *An Introduction to the
Theory of Numbers*, 6th ed., Oxford University Press, 2008.  Used for
continued fractions, intermediate convergents, and Diophantine approximation
criteria.