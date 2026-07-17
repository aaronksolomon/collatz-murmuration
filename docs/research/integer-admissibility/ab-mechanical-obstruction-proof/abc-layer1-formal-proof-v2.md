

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

Numbering convention:

- Sections L1.0 through L1.15 are formal definitions, criteria, lemmas,
  propositions, or obligations.
- Every proof is written as a numbered sequence so that later documents can
  cite individual proof steps as `L1.x, step y`.
- A section marked `To Be Proved` is a formal debt, not an established result.
- Downstream results that use a formal debt must state that dependence
  explicitly.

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
\mathfrak g_j=q_{j+1}-q_j.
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
\mathfrak g_j=1+\mathbf 1_{\{\{jr\}\ge 1-s\}}.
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

**Proof.**

1. By definition,

   ```math
   q_j=\lfloor jr\rfloor,
   \qquad
   \mathfrak g_j=\lfloor(j+1)r\rfloor-\lfloor jr\rfloor.
   ```

2. Write

   ```math
   jr=\lfloor jr\rfloor+\theta_j,
   \qquad
   0\le\theta_j<1.
   ```

3. Since $r=1+s$,

   ```math
   (j+1)r=\lfloor jr\rfloor+\theta_j+1+s.
   ```

4. Taking floors gives

   ```math
   \lfloor(j+1)r\rfloor
   =
   \lfloor jr\rfloor+1+\lfloor\theta_j+s\rfloor.
   ```

5. Because $0<s<1$,

   ```math
   \lfloor\theta_j+s\rfloor
   =
   \begin{cases}
   0, & \theta_j<1-s,\\
   1, & \theta_j\ge 1-s.
   \end{cases}
   ```

6. Thus

   ```math
   \mathfrak g_j=1+\mathbf 1_{\{\theta_j\ge1-s\}}
   =1+\mathbf 1_{\{\{jr\}\ge1-s\}}.
   ```

7. Next,

   ```math
   \frac{jn}{u}=q_j+\theta_j.
   ```

8. Multiplying by $u$ gives

   ```math
   jn=q_j u+u\theta_j,
   ```

9. so

   ```math
   d_j=jn-q_j u=u\theta_j,
   \qquad
   \theta_j=\frac{d_j}{u}.
   ```

10. A finite centered support-gap word imposes finitely many rotation constraints of
   the form

   ```math
   \{\theta+\ell s\}\in[0,1-s)
   \qquad\text{or}\qquad
   \{\theta+\ell s\}\in[1-s,1),
   ```

11. for finitely many offsets $\ell$.  In the two-gap Sturmian setting, the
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

**Proof.**

1. By L1.1,

   ```math
   w\text{ occurs at }j
   \quad\Longleftrightarrow\quad
   A_w(s)\le\theta_j<B_w(s).
   ```

2. Using $\theta_j=d_j/u$ gives

   ```math
   A_w(s)\le\frac{d_j}{u}<B_w(s).
   ```

3. Since $u>0$, multiply by $u$ and subtract $uA_w(s)$:

   ```math
   0\le d_j-uA_w(s)<u(B_w(s)-A_w(s)).
   ```

4. This is exactly the stated criterion.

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

**Proof.**

1. For $w=2212121$, the cylinder endpoint data are

   ```math
   A_w(s)=s,
   \qquad
   B_w(s)=3-4s.
   ```

2. Since

   ```math
   s=r-1=\frac n u-1=\frac{n-u}{u},
   ```

3. we have

   ```math
   uA_w(s)=us=n-u.
   ```

4. The cylinder width is

   ```math
   B_w(s)-A_w(s)=(3-4s)-s=3-5s.
   ```

5. Therefore

   ```math
   u(B_w(s)-A_w(s))=u(3-5s)=3u-5(n-u)=8u-5n=M.
   ```

6. Applying L1.2 gives

   ```math
   2212121\text{ occurs at }j
   \quad\Longleftrightarrow\quad
   0\le d_j-(n-u)<M,
   ```

7. which is the displayed condition $0\le\delta<M$.

8. For the determinant identity,

   ```math
   Jn-Pu=(j-1)n-(q_j-1)u
   =jn-n-q_j u+u
   =jn-q_j u-(n-u).
   ```

9. Since $d_j=jn-q_j u$, this equals

   ```math
   d_j-(n-u)=\delta.
   ```

10. Thus $\delta=Jn-Pu$.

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

**Proof.**

1. The three displayed intervals are adjacent half-open intervals in
   the same coordinate $\delta$:

   ```math
   [3u-2n,0),
   \qquad
   [0,8u-5n),
   \qquad
   [8u-5n,5u-3n).
   ```

2. Their union is

   ```math
   [3u-2n,5u-3n),
   ```

3. which is precisely the stated condition.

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

**Proof.**

1. In L1.3, the determinant coordinate is

   ```math
   \delta=Jn-Pu,
   \qquad
   J=j-1.
   ```

2. For $j=Q+1$, we have $J=Q$, so

   ```math
   \delta=Qn-Pu=1.
   ```

3. If $M>1$, then

   ```math
   0\le1<M.
   ```

4. By L1.3, $2212121$ occurs at $j=Q+1$.

5. To compute $q_{Q+1}$, start from

   ```math
   Qn-Pu=1.
   ```

6. Then

   ```math
   \frac{(Q+1)n}{u}=P+\frac{n+1}{u}.
   ```

7. In the Layer 1 window, $1<n/u<8/5$.  For nontrivial rows in this scope, assume
   $u\ge3$.  Then

   ```math
   1<\frac{n+1}{u}<\frac85+\frac13<2.
   ```

8. Hence

   ```math
   \left\lfloor\frac{n+1}{u}\right\rfloor=1,
   ```

9. and therefore

   ```math
   q_{Q+1}
   =
   \left\lfloor\frac{(Q+1)n}{u}\right\rfloor
   =P+1.
   ```

10. With $p=P+2$, this gives

   ```math
   p-1=P+1=q_{Q+1}.
   ```

11. **Remark.**  The mild hypothesis $u\ge3$ is automatic for the nontrivial large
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

**Proof.**

1. Substitute $n_k=A+kP$ and $u_k=B+kQ$:

   ```math
   Qn_k-Pu_k
   =
   Q(A+kP)-P(B+kQ)
   =QA+kQP-PB-kPQ.
   ```

2. The mixed terms cancel, so

   ```math
   Qn_k-Pu_k=QA-PB=1.
   ```

3. Next,

   ```math
   M_k=8u_k-5n_k
   =8(B+kQ)-5(A+kP)
   =(8B-5A)+k(8Q-5P).
   ```

4. The coefficient of $k$ is positive exactly when

   ```math
   8Q-5P>0,
   ```

5. which is equivalent to $P/Q<8/5$.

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

**Proof.**

1. Substitute $u_\Delta=u-\Delta$:

   ```math
   Qn-Pu_\Delta=Qn-P(u-\Delta)=Qn-Pu+P\Delta=1+P\Delta.
   ```

2. Also,

   ```math
   M_\Delta=8(u-\Delta)-5n=(8u-5n)-8\Delta=M_0-8\Delta.
   ```

3. The upper same-cylinder inequality is

   ```math
   1+P\Delta<M_0-8\Delta.
   ```

4. Equivalently,

   ```math
   (P+8)\Delta<M_0-1.
   ```

5. The lower inequality $0\le\delta_\Delta$ is automatic for $\Delta\ge0$ and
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

**Proof.**

1. By definition,

   ```math
   \varepsilon(n,u)=n-u\log_2 3.
   ```

2. Substituting $u=\nu_{\max}-\Delta$ gives

   ```math
   \varepsilon(n,\nu_{\max}-\Delta)
   =n-(\nu_{\max}-\Delta)\log_2 3
   =\varepsilon(n,\nu_{\max})+\Delta\log_2 3.
   ```

3. Since $z(n,u)=n-u$, replacing $\nu_{\max}$ by $\nu_{\max}-\Delta$ increases
   $z$ by $\Delta$.  Therefore

   ```math
   \kappa z(n,\nu_{\max}-\Delta)
   =
   \kappa z(n,\nu_{\max})+\kappa\Delta.
   ```

4. Combining this with the excess identity gives

   ```math
   \mathcal S_\kappa(n,\nu_{\max}-\Delta)
   =
   \mathcal S_\kappa(n,\nu_{\max})
   +\Delta(\kappa-\log_2 3).
   ```

5. If $\kappa<\log_2 3$, the coefficient $\kappa-\log_2 3$ is negative, so each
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

**Proof.**

1. By L1.6,

   ```math
   M_k=(8B-5A)+k(8Q-5P).
   ```

2. By L1.7, same-cylinder no-wrap is equivalent to

   ```math
   (P+8)\Delta<M_k-1.
   ```

3. Substitution gives

   ```math
   (P+8)\Delta
   <
   (8B-5A)+k(8Q-5P)-1.
   ```

4. In the branch $8Q-5P>0$, this is equivalent to

   ```math
   k>
   \frac{(P+8)\Delta+1-(8B-5A)}{8Q-5P}.
   ```

5. The least integer satisfying the strict inequality is the displayed
   floor-plus-one value of $k_{\mathrm{cyl}}(\Delta)$.

6. The CF-small branch is

   ```math
   \delta_\Delta J<u_{k,\Delta}.
   ```

7. With $J=Q$, $\delta_\Delta=1+P\Delta$, and
   $u_{k,\Delta}=B+kQ-\Delta$, this becomes

   ```math
   (1+P\Delta)Q<B+kQ-\Delta.
   ```

8. Equivalently,

   ```math
   k>
   P\Delta+\frac{Q+\Delta-B}{Q}.
   ```

9. The least integer satisfying this strict inequality is the displayed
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

**Proof.**

1. Since $\kappa=J/u$,

   ```math
   \frac1\kappa=\frac uJ.
   ```

2. The hypothesis $\delta J<u$ gives

   ```math
   \delta<\frac uJ=\frac1\kappa.
   ```

3. Also,

   ```math
   \frac n u-\frac P J
   =
   \frac{Jn-Pu}{uJ}
   =
   \frac{\delta}{uJ}.
   ```

4. In the main-cylinder branch, $\delta>0$, so the absolute value is the same.
   The hypothesis $\delta J<u$ implies

   ```math
   \frac{\delta}{uJ}<\frac{u/J}{uJ}=\frac1{J^2}.
   ```

5. Therefore

   ```math
   \left|\frac n u-\frac P J\right|<\frac1{J^2}.
   ```

6. By the standard continued-fraction theorem, $P/J$ has convergent or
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
h_A^{\mathrm{cmp}}(t)=x_t-(1+\epsilon)m_A,
```

define the cleared integer endpoint slack

```math
\Phi^{\mathbb Z}_{p,t}
=
A_{p,t}\beta_p+B_{p,t}-\Pi_t\Pi_p h_A^{\mathrm{cmp}}(t).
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

**Proof.**

1. The transported coordinate at phase $s$ is

   ```math
   q_s(Q)=\frac{2^{\ell_s}Q-c_s}{\Pi_s}.
   ```

2. Clearing denominators between the phase-$p$ and phase-$t$ affine forms produces
   coefficient

   ```math
   A_{p,t}=2^{\ell_t}\Pi_p-2^{\ell_p}\Pi_t
   ```

3. and affine constant

   ```math
   B_{p,t}=-c_t\Pi_p+c_p\Pi_t.
   ```

4. Substituting the integer cap endpoint $\beta_p$ yields

   ```math
   \Phi^{\mathbb Z}_{p,t}
   =
   A_{p,t}\beta_p+B_{p,t}-\Pi_t\Pi_p h_A^{\mathrm{cmp}}(t).
   ```

5. Before replacing the real cap endpoint by $\beta_p$, the same cleared
   comparison has real endpoint form

   ```math
   \Pi_p\Pi_t
   \left(q_t(Q_p^{\mathrm{cap}})-x_t+\epsilon m_A\right).
   ```

6. This proves the algebraic equivalence.

7. **Remark.**  Layer 1 supplies only the endpoint algebra.  Any assertion that a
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

**Proof.**

1. The segment from phase $2$ to phase $p=P+2$ has length $P$.
   Iterating the accelerated affine transport along this segment gives

   ```math
   q_p(Q)=\frac{\Pi_*q_2(Q)+C_*}{2^P}.
   ```

2. Solving for $q_2(Q)$ gives

   ```math
   q_2(Q)=\frac{2^Pq_p(Q)-C_*}{\Pi_*}.
   ```

3. At the real cap endpoint, $q_p(Q_p^{\mathrm{cap}})=m_A$, so

   ```math
   q_2(Q_p^{\mathrm{cap}})
   =
   \frac{2^Pm_A-C_*}{\Pi_*}.
   ```

4. For the coefficient factorization,

   ```math
   A_{p,2}=2^{\ell_2}\Pi_p-2^{\ell_p}\Pi_2.
   ```

5. Because $p=P+2$, the entrance lengths differ by the fixed parent segment:

   ```math
   \ell_2=\ell_p+P.
   ```

6. The odd multiplier from phase $2$ to phase $p$ is $\Pi_*$, so in the common
   entrance-normalized convention,

   ```math
   \Pi_2=\Pi_*\Pi_p.
   ```

7. Substitution gives

   ```math
   A_{P+2,2}
   =
   2^{\ell_p+P}\Pi_p-2^{\ell_p}\Pi_*\Pi_p
   =
   2^{\ell_p}\Pi_p(2^P-\Pi_*).
   ```

8. With $\ell_p=h$ and $\Pi_p=\Pi_{P+2}$, this is

   ```math
   A_{P+2,2}
   =
   2^h\Pi_{P+2}(2^P-\Pi_*).
   ```

---

## L1.13 — Layer 1 interface summary

**Proposition.**  Let $(n,u)$ be an admissible row satisfying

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
\mathfrak g_j=q_{j+1}-q_j,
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
   \mathfrak g_j=1+\mathbf 1_{\{\{jr\}\ge1-s\}},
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
   and gives the rotation formula for $\mathfrak g_j$.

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

9. The proposition follows by collecting these conclusions.

---

## L1.14 — Layer 0 survivor-window entry

**Theorem.**  If an admissible row $(n,u)$ satisfies the Layer 0 survivor-strip
bound

```math
0<\varepsilon(n,u)\le\frac{z(n,u)}{2^{71}},
\qquad
\varepsilon(n,u)=n-u\log_2 3,
\qquad
z(n,u)=n-u,
```

then

```math
\frac32<\frac n u<\frac85.
```

Consequently every row of a hypothetical nontrivial positive integer Collatz
cycle lies in the Layer 1 near-critical window.

**Proof.**

1. Set

   ```math
   r=\frac n u,
   \qquad
   \alpha=\log_2 3,
   \qquad
   c=2^{-71}.
   ```

2. Since $u>0$, divide the survivor-strip inequalities by $u$:

   ```math
   0<r-\alpha\le c(r-1).
   ```

3. The strict lower inequality gives $r>\alpha$.  Since

   ```math
   2^3=8<9=3^2,
   ```

   taking base-$2$ logarithms and dividing by $2$ gives

   ```math
   \frac32<\log_2 3=\alpha.
   ```

   Therefore $r>3/2$.

4. From $r-\alpha\le c(r-1)$,

   ```math
   r(1-c)\le\alpha-c.
   ```

   Since $0<c<1$,

   ```math
   r\le\frac{\alpha-c}{1-c}.
   ```

5. The exact integer inequality

   ```math
   3^{80}<2^{127}
   ```

   gives

   ```math
   \alpha<\frac{127}{80}.
   ```

6. Also $c=2^{-71}<1/48$, and hence

   ```math
   \frac1{80}-\frac35c>0.
   ```

   Rearranging this inequality gives

   ```math
   \frac{127}{80}-c
   <
   \frac85(1-c).
   ```

7. Combining steps 4--6 and using $1-c>0$ yields

   ```math
   r
   \le\frac{\alpha-c}{1-c}
   <
   \frac{\frac{127}{80}-c}{1-c}
   <
   \frac85.
   ```

8. Thus $3/2<r<8/5$.  For a hypothetical nontrivial positive integer cycle,
   L0.6 supplies the survivor-strip hypothesis, so its row lies in this window.

---

## L1.15 — Cycle-to-parent-anchor handoff

**Status: To Be Proved.**

The proposition L1.13 is a conditional summary of Layer 1 structure.  It does
not prove that every row surviving Layer 0 has the required parent-anchor data
or carries the cycle-induced witness into the active interval used by Layer 2.
The window-entry implication is now proved in L1.14.

The missing handoff is the following quantified statement.

**Handoff obligation I01.**  Let

```math
(x_k)_{k\in\mathbb Z/n\mathbb Z}
```

be a nontrivial positive integer Collatz cycle with row $(n,u)$.  Then there
exist

```math
(P,Q,\Delta,\Pi_*,C_*,h,p,b,t,\Chi_{\mathrm{rab}})
```

such that:

1. by L0.6 and L1.14, the cycle row survives Layer 0 and lies in the Layer 1
   near-critical window,

   ```math
   0<\varepsilon(n,u)\le\frac{z(n,u)}{2^{71}},
   \qquad
   \frac32<\frac n u<\frac85;
   ```

2. the displayed tuple satisfies all parent-anchor hypotheses of L2-A1,
   including

   ```math
   p=P+2,
   \qquad
   t=2,
   \qquad
   b=p+h,
   \qquad
   q_2(Q)=\frac{2^Pq_p(Q)-C_*}{\Pi_*};
   ```

3. the integer-admissibility data induced by the cycle determine an active
   parent-anchor candidate in the Layer 2 interval $\mathcal A_p$, and hence

   ```math
   \mathcal A_p\ne\varnothing.
   ```

For proof construction, I01 separates into the following status ledger.

**I01.a — Window entry: Proved in L1.14.**  Every nontrivial cycle row satisfies

```math
\frac32<\frac n u<\frac85
```

by combining L0.6 with the elementary slope estimate in L1.14.

**I01.b — Parent selection: To Be Proved.**  For every row in the scope of
L1.14, construct the parent fraction and defect data $(P,Q,\Delta)$ and prove
the hypotheses needed to invoke the determinant-parent and parent-anchor
results of L1.5 through L1.12.  In particular, a determinant-one identity used
here must be derived for the selected parent; it cannot be assumed merely
because L1.5 is available.

The finite queue census through $n<10^{23}$ is supporting evidence only: it
enumerates rows already generated by the CF/semiconvergent catalog and therefore
does not prove that every survivor row belongs to that catalog.

**I01.c — Witness transport: To Be Proved.**  Starting from the parity word and
integer coordinates of the hypothetical cycle, construct the corresponding
Layer 2 admissibility coordinate and prove that it lies in $\mathcal A_p$.  The transport
identity of L1.12 supplies an algebraic coordinate change, but by itself does
not prove membership or nonemptiness.  A proof must also verify that $\mathcal A_p$
encodes necessary conditions for the original cycle witness, rather than only
for the AB comparison row.

Accordingly the remaining L0/L1-to-L2 handoff debt is exactly I01.b plus I01.c.
Any final no-cycle theorem using I01 remains conditional until both are
discharged.

---

## Remarks for later documents

1. Cite **L1.13** when a later layer needs the conditional Layer 1 summary:
   for any supported admissible row satisfying $3/2<n/u<8/5$, the row has the
   listed support-gap, determinant-parent, positive-defect, CF-small, and
   parent-anchor structure, and also satisfies the Layer 0 survivor-strip
   inequality.

2. Cite **L1.14** for the proved implication from the Layer 0 survivor strip to
   the Layer 1 near-critical window.

3. Cite **L1.15** for the unproved cycle-to-parent-anchor handoff.  Do not cite
   L1.13 as establishing the existence of Layer 2 parent data or the
   nonemptiness of $\mathcal A_p$.

4. Cite **L1.3** when only the main-cylinder determinant address is needed:

   ```math
   2212121\text{ occurs at }j
   \quad\Longleftrightarrow\quad
   0\le Jn-Pu<8u-5n.
   ```

5. Cite **L1.5** when using the determinant-one parent fact $Qn-Pu=1$ to force
   $j=Q+1$, $p=P+2$, and $p-1=q_{Q+1}$.

6. Cite **L1.7** and **L1.9** for positive-defect arrival and same-cylinder
   no-wrap calculations.

7. Cite **L1.11** and **L1.12** only for endpoint-algebra and parent-anchor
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
