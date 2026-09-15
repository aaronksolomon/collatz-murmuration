# ABC Layer 1 — Formal Proof Draft

Date: 2026-07-06  

Canonical name: **IAP-L1-FP**.

This document is a standalone formal proof draft for ABC Layer 1.  It may cite
only published work and canonically named formal proof documents.

Formal dependency:

- **IAP-L0-FP** — ABC Layer 0 Formal Proof.  Supplies the survivor-strip
  handoff context when Layer 1 is used inside the full integer-admissibility
  chain.

Published dependencies:

- **Beatty 1926** for floor-sequence support positions.
- **Morse--Hedlund 1940**, **Lothaire 2002**, and **Pytheas Fogg 2002** for
  Sturmian rotation codings and cylinder intervals.
- **Hardy--Wright 2008** for continued fractions, Farey neighbors, and
  intermediate convergents.

---

## L1-F0 — Setting

Layer 1 works with a positive-denominator row $(n,u)$ inherited from the Layer
0 survivor-strip handoff when this document is used inside the full
integer-admissibility chain.  Thus the ambient row satisfies

```math
D(n,u)=2^n-3^u>0,
\qquad
0<\varepsilon(n,u)\le \frac{z}{2^{71}}.
```

Layer 1 does not use the proof of the Layer 0 exclusion; it uses only this row
context and then imposes its own local theorem scope below.  Let

```math
r=\frac{n}{u},
\qquad
s=r-1,
\qquad
1<r<2,
\qquad
\frac12<s<\frac35.
```

Define the support positions and support gaps by

```math
q_j=\left\lfloor\frac{jn}{u}\right\rfloor,
\qquad
\mathfrak g_j=q_{j+1}-q_j.
```

The near-critical ABC handoff range is

```math
\frac32<\frac n u<\frac85.
```

**Proof notes.**

1. The row $(n,u)$ is the parity-count row: $n$ is the cyclic step length and
   $u$ is the number of odd steps in that row.

2. The Layer 0 survivor-strip condition records the row-scale restriction
   inherited from **IAP-L0-FP**.  It is not used to prove the rotation-coding
   identities below.

3. Since $r=n/u$, the relation $s=r-1$ gives

   ```math
   r=1+s.
   ```

4. The assumption $1<r<2$ is equivalent to $0<s<1$.

5. The stronger Layer 1 range $\frac12<s<\frac35$ is the same as

   ```math
   \frac32<r<\frac85.
   ```

6. Therefore the support-gap sequence has only gaps $1$ and $2$, as proved in
   L1-F1.

---

## L1-F1 — Support-Gap Rotation Coding

**Theorem.**  For $1<r<2$,

```math
\boxed{
\mathfrak g_j=1+\mathbf 1_{\{\{jr\}\ge 1-s\}}.
}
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
\boxed{
\theta_j=\frac{d_j}{u}.
}
```

Consequently every finite centered local support-gap word $w$ is selected by
a connected rotation cylinder $I_w(s)=[A_w(s),B_w(s))$:

```math
w\text{ occurs at }j
\iff
\theta_j\in I_w(s).
```

**Proof.**

1. By definition,

   ```math
   q_j=\lfloor jr\rfloor.
   ```

2. Therefore

   ```math
   \mathfrak g_j=q_{j+1}-q_j
   =
   \lfloor(j+1)r\rfloor-\lfloor jr\rfloor.
   ```

3. Write

   ```math
   jr=\lfloor jr\rfloor+\theta_j,
   \qquad
   0\le\theta_j<1.
   ```

4. Since $r=1+s$,

   ```math
   (j+1)r=jr+r
   =
   \lfloor jr\rfloor+\theta_j+1+s.
   ```

5. Taking floors gives

   ```math
   \lfloor(j+1)r\rfloor
   =
   \lfloor jr\rfloor+1+\lfloor\theta_j+s\rfloor.
   ```

6. Since $0<s<1$ and $0\le\theta_j<1$,

   ```math
   \lfloor\theta_j+s\rfloor
   =
   \begin{cases}
   0, & \theta_j<1-s,\\
   1, & \theta_j\ge 1-s.
   \end{cases}
   ```

7. Substituting step 6 into step 2 proves

   ```math
   \mathfrak g_j=1+\mathbf 1_{\{\theta_j\ge1-s\}}.
   ```

8. Since $\theta_j=\{jr\}$, this is the displayed rotation coding.

9. From $r=n/u$ and $q_j=\lfloor jn/u\rfloor$,

   ```math
   \frac{jn}{u}=q_j+\theta_j.
   ```

10. Multiplying by $u$ gives

    ```math
    jn=q_j u+u\theta_j.
    ```

11. Thus

    ```math
    d_j=jn-q_j u=u\theta_j,
    ```

    and therefore $\theta_j=d_j/u$.

12. A finite centered support-gap word imposes finitely many conditions of the
    form

    ```math
    \{\theta_j+\ell s\}\in [0,1-s)
    \quad\text{or}\quad
    \{\theta_j+\ell s\}\in [1-s,1)
    ```

    for finitely many offsets $\ell$.

13. In the two-gap Sturmian setting, the intersection of these finite
    rotation constraints is a cylinder interval.  This is the standard
    Sturmian factor-cylinder fact.

14. Therefore there are functions $A_w(s),B_w(s)$ such that

    ```math
    w\text{ occurs at }j
    \iff
    \theta_j\in [A_w(s),B_w(s)).
    ```

---

## L1-F2 — Wall-Depth Criterion

Let a centered local word $w$ have cylinder

```math
I_w(s)=[A_w(s),B_w(s)).
```

Define

```math
\delta_w=d_j-uA_w(s).
```

**Theorem.**

```math
\boxed{
w\text{ occurs at }j
\iff
0\le\delta_w<u(B_w(s)-A_w(s)).
}
```

**Proof.**

1. By L1-F1,

   ```math
   w\text{ occurs at }j
   \iff
   A_w(s)\le \theta_j<B_w(s).
   ```

2. By L1-F1 again,

   ```math
   \theta_j=\frac{d_j}{u}.
   ```

3. Substitute step 2 into step 1:

   ```math
   A_w(s)\le \frac{d_j}{u}<B_w(s).
   ```

4. Since $u>0$, multiply by $u$:

   ```math
   uA_w(s)\le d_j<uB_w(s).
   ```

5. Subtract $uA_w(s)$ throughout:

   ```math
   0\le d_j-uA_w(s)<u(B_w(s)-A_w(s)).
   ```

6. By definition $\delta_w=d_j-uA_w(s)$, so this is exactly the displayed
   criterion.

---

## L1-F3 — Main-Cylinder Determinant Address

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

**Theorem.**

```math
\boxed{
\textbf{2212121}\text{ occurs at }j
\iff
0\le\delta<M.
}
```

If

```math
J=j-1,
\qquad
P=q_j-1,
```

then

```math
\boxed{
\delta=Jn-Pu.
}
```

**Proof.**

1. For $w=\textbf{2212121}$, the cylinder left endpoint is

   ```math
   A_w(s)=s.
   ```

2. Since $s=r-1=n/u-1=(n-u)/u$,

   ```math
   uA_w(s)=us=n-u.
   ```

3. The cylinder width is

   ```math
   B_w(s)-A_w(s)
   =
   (3-4s)-s
   =
   3-5s.
   ```

4. Multiplying by $u$ gives

   ```math
   u(B_w(s)-A_w(s))
   =
   u(3-5s).
   ```

5. Substitute $s=(n-u)/u$:

   ```math
   u(3-5s)
   =
   3u-5(n-u)
   =
   8u-5n
   =
   M.
   ```

6. By L1-F2,

   ```math
   \textbf{2212121}\text{ occurs at }j
   \iff
   0\le d_j-uA_w(s)<u(B_w(s)-A_w(s)).
   ```

7. Using steps 2 and 5, this becomes

   ```math
   0\le d_j-(n-u)<M.
   ```

8. Since $\delta=d_j-(n-u)$, the occurrence criterion is

   ```math
   0\le\delta<M.
   ```

9. For the determinant identity, substitute $J=j-1$ and $P=q_j-1$:

   ```math
   Jn-Pu
   =
   (j-1)n-(q_j-1)u.
   ```

10. Expand:

    ```math
    (j-1)n-(q_j-1)u
    =
    jn-n-q_j u+u.
    ```

11. Regroup:

    ```math
    jn-q_j u-(n-u).
    ```

12. Since $d_j=jn-q_j u$, this is

    ```math
    d_j-(n-u)=\delta.
    ```

13. Therefore $\delta=Jn-Pu$.

---

## L1-F4 — Wall Neighborhood

Around the main cylinder, the adjacent radius-3 cylinder partition in the
common depth coordinate $\delta=d_j-(n-u)$ is:

| Word | Depth condition |
|---|---|
| **2122121** | $3u-2n\le\delta<0$ |
| **2212121** | $0\le\delta<8u-5n$ |
| **2212122** | $8u-5n\le\delta<5u-3n$ |

**Theorem.**  The union wall-neighborhood condition is

```math
\boxed{
3u-2n\le\delta<5u-3n.
}
```

**Proof.**

1. The three intervals listed above are adjacent half-open intervals in the
   same coordinate $\delta$.

2. Their left endpoints are

   ```math
   3u-2n,\qquad 0,\qquad 8u-5n.
   ```

3. Their right endpoints are

   ```math
   0,\qquad 8u-5n,\qquad 5u-3n.
   ```

4. Taking the union of adjacent half-open intervals gives

   ```math
   [3u-2n,0)\cup[0,8u-5n)\cup[8u-5n,5u-3n)
   =
   [3u-2n,5u-3n).
   ```

5. Therefore the wall-neighborhood condition is

   ```math
   3u-2n\le\delta<5u-3n.
   ```

---

## L1-F5 — Determinant-One Parent Forcing

Let $P/Q$ be a parent with

```math
Qn-Pu=1.
```

At support index $j=Q+1$,

```math
\delta=Qn-Pu=1.
```

If

```math
M=8u-5n>1,
```

then **2212121** occurs at $j$.  Moreover

```math
q_{Q+1}=P+1,
\qquad
p=P+2,
\qquad
p-1=q_{Q+1}.
```

**Proof.**

1. In L1-F3, the determinant coordinate is

   ```math
   \delta=Jn-Pu
   ```

   with $J=j-1$.

2. Set $j=Q+1$.  Then $J=Q$.

3. Therefore

   ```math
   \delta=Qn-Pu.
   ```

4. By the determinant-one parent hypothesis, $Qn-Pu=1$.

5. Hence $\delta=1$.

6. If $M>1$, then

   ```math
   0\le1<M.
   ```

7. By L1-F3, the main-cylinder word **2212121** occurs at $j=Q+1$.

8. To compute $q_{Q+1}$, start from

   ```math
   Qn-Pu=1.
   ```

9. Add $n$ to both sides:

   ```math
   (Q+1)n-Pu=n+1.
   ```

10. Divide by $u$:

    ```math
    \frac{(Q+1)n}{u}
    =
    P+\frac{n+1}{u}.
    ```

11. In the Layer 1 theorem scope $n/u<8/5$.  For nontrivial rows
    $u\ge3$, hence

   ```math
   \frac{n+1}{u}
   =
   \frac nu+\frac1u
   <
   \frac85+\frac13
   <
   2.
   ```

    Also $n/u>1$, so $(n+1)/u>1$.

12. Therefore

    ```math
    1<\frac{n+1}{u}<2,
    \qquad
    \left\lfloor\frac{n+1}{u}\right\rfloor=1.
    ```

13. Combining steps 10 and 12 gives

    ```math
    q_{Q+1}=P+1.
    ```

14. Defining the active phase by $p=P+2$ gives

    ```math
    p-1=P+1=q_{Q+1}.
    ```

---

## L1-F6 — Determinant-One Semiconvergent Chains

Fix a parent $P/Q$ and a seed row $(A,B)$ with

```math
QA-PB=1.
```

Define

```math
(n_k,u_k)=(A+kP,B+kQ).
```

**Theorem.**

```math
Qn_k-Pu_k=1
```

for every $k$, and

```math
M_k=8u_k-5n_k=(8B-5A)+k(8Q-5P).
```

If $P/Q<8/5$, then $M_k$ grows linearly with $k$.

**Proof.**

1. Substitute $n_k=A+kP$ and $u_k=B+kQ$:

   ```math
   Qn_k-Pu_k
   =
   Q(A+kP)-P(B+kQ).
   ```

2. Expand:

   ```math
   Q(A+kP)-P(B+kQ)
   =
   QA+kQP-PB-kPQ.
   ```

3. Since $kQP=kPQ$, these terms cancel:

   ```math
   QA+kQP-PB-kPQ=QA-PB.
   ```

4. By the seed determinant hypothesis, $QA-PB=1$.

5. Therefore $Qn_k-Pu_k=1$ for every $k$.

6. Compute $M_k$:

   ```math
   M_k=8u_k-5n_k
   =
   8(B+kQ)-5(A+kP).
   ```

7. Expand:

   ```math
   M_k=8B+8kQ-5A-5kP.
   ```

8. Regroup:

   ```math
   M_k=(8B-5A)+k(8Q-5P).
   ```

9. The coefficient of $k$ is positive iff

   ```math
   8Q-5P>0.
   ```

10. Since $Q>0$, this is equivalent to

    ```math
    \frac{P}{Q}<\frac85.
    ```

11. Therefore if $P/Q<8/5$, $M_k$ grows linearly with $k$.

---

## L1-F7 — Positive-Defect Determinant Perturbation

Start from a determinant-one row $(n,u)$ with

```math
Qn-Pu=1,
```

and set

```math
u_\Delta=u-\Delta.
```

**Theorem.**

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
\boxed{
(P+8)\Delta<M_0-1.
}
```

**Proof.**

1. Substitute $u_\Delta=u-\Delta$:

   ```math
   Qn-Pu_\Delta
   =
   Qn-P(u-\Delta).
   ```

2. Expand:

   ```math
   Qn-Pu+P\Delta.
   ```

3. Since $Qn-Pu=1$,

   ```math
   \delta_\Delta=1+P\Delta.
   ```

4. Compute the new cylinder width:

   ```math
   M_\Delta=8u_\Delta-5n=8(u-\Delta)-5n.
   ```

5. Expand:

   ```math
   M_\Delta=(8u-5n)-8\Delta=M_0-8\Delta.
   ```

6. The same-cylinder upper inequality is

   ```math
   \delta_\Delta<M_\Delta.
   ```

7. Substitute steps 3 and 5:

   ```math
   1+P\Delta<M_0-8\Delta.
   ```

8. Move the $\Delta$ terms to the left:

   ```math
   1+(P+8)\Delta<M_0.
   ```

9. Subtract $1$:

   ```math
   (P+8)\Delta<M_0-1.
   ```

10. The lower inequality $0\le\delta_\Delta$ is automatic for
    $\Delta\ge0$ and $P\ge0$.

---

## L1-F8 — Survivor-Strip Positive-Defect Cost

Let

```math
u_{\max}(n)=\left\lfloor\frac{n}{\log_2 3}\right\rfloor,
\qquad
\Delta=u_{\max}(n)-u.
```

**Theorem.**

```math
\boxed{
\varepsilon(n,u_{\max}-\Delta)
=
\varepsilon(n,u_{\max})+\Delta\log_2 3.
}
```

For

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

If $\kappa<\log_2 3$, each positive-defect step decreases the slack.

**Proof.**

1. By definition,

   ```math
   \varepsilon(n,u)=n-u\log_2 3.
   ```

2. Substitute $u=u_{\max}-\Delta$:

   ```math
   \varepsilon(n,u_{\max}-\Delta)
   =
   n-(u_{\max}-\Delta)\log_2 3.
   ```

3. Expand:

   ```math
   n-u_{\max}\log_2 3+\Delta\log_2 3.
   ```

4. Recognize the first two terms:

   ```math
   n-u_{\max}\log_2 3
   =
   \varepsilon(n,u_{\max}).
   ```

5. This proves the displayed excess identity.

6. Since $z=n-u$, replacing $u_{\max}$ by $u_{\max}-\Delta$ changes $z$ by
   $+\Delta$.

7. Therefore

   ```math
   \kappa z(n,u_{\max}-\Delta)
   =
   \kappa z(n,u_{\max})+\kappa\Delta.
   ```

8. Combining step 7 with the excess identity gives

   ```math
   \mathcal S_\kappa(n,u_{\max}-\Delta)
   =
   \mathcal S_\kappa(n,u_{\max})
   +
   \Delta(\kappa-\log_2 3).
   ```

9. If $\kappa<\log_2 3$, then $\kappa-\log_2 3<0$, so each increase of
   $\Delta$ decreases $\mathcal S_\kappa$.

---

## L1-F9 — Arrival Region for Positive-Defect Rays

Along the determinant-one chain of L1-F6, a positive-defect offset $\Delta$
enters the wide-window same-cylinder region when

```math
k_{\mathrm{cyl}}(\Delta)
\le k<k_{\mathrm{CFsmall}}(\Delta),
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

**Proof.**

1. Along the chain,

   ```math
   M_k=(8B-5A)+k(8Q-5P)
   ```

   by L1-F6.

2. By L1-F7, same-cylinder no-wrap is equivalent to

   ```math
   (P+8)\Delta<M_k-1.
   ```

3. Substitute step 1:

   ```math
   (P+8)\Delta
   <
   (8B-5A)+k(8Q-5P)-1.
   ```

4. Rearranging gives

   ```math
   k(8Q-5P)
   >
   (P+8)\Delta+1-(8B-5A).
   ```

5. In the branch $8Q-5P>0$, the exact least integer satisfying the strict
   inequality is

   ```math
   \left\lfloor
   \frac{(P+8)\Delta+1-(8B-5A)}{8Q-5P}
   \right\rfloor+1.
   ```

6. Boundary equality lies on the cylinder wall and is not part of the open
   same-cylinder interval.  Therefore the endpoint-sensitive formal threshold
   is the floor-plus-one expression in step 5.  Any equivalent ceiling form
   must explicitly encode this wall-excluded convention.

7. The CF-small branch is defined by

   ```math
   \delta_\Delta J<u_{k,\Delta}.
   ```

8. Substitute $J=Q$, $\delta_\Delta=1+P\Delta$, and
   $u_{k,\Delta}=B+kQ-\Delta$:

   ```math
   (1+P\Delta)Q<B+kQ-\Delta.
   ```

9. Rearranging:

   ```math
   kQ>Q+PQ\Delta+\Delta-B.
   ```

10. Divide by $Q>0$:

   ```math
   k>1+P\Delta+\frac{\Delta-B}{Q}
   =
   P\Delta+\frac{Q+\Delta-B}{Q}.
   ```

11. Taking the least integer in the stated endpoint convention gives
    $k_{\mathrm{CFsmall}}(\Delta)$.

---

## L1-F10 — CF-Small Bounded-Defect Classification

For a main-cylinder occurrence with determinant pair $(P,J)$ and defect

```math
\delta=Jn-Pu,
```

define

```math
\kappa=\frac Ju.
```

**Theorem.**  If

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

**Proof.**

1. Since $\kappa=J/u$,

   ```math
   \frac1\kappa=\frac uJ.
   ```

2. The hypothesis $\delta J<u$ gives, after division by $J>0$,

   ```math
   \delta<\frac uJ=\frac1\kappa.
   ```

3. Compute the rational approximation difference:

   ```math
   \frac n u-\frac P J
   =
   \frac{Jn-Pu}{uJ}.
   ```

4. Since $\delta=Jn-Pu$,

   ```math
   \frac n u-\frac P J
   =
   \frac{\delta}{uJ}.
   ```

5. In the main-cylinder branch $\delta>0$, so the absolute value is the same:

   ```math
   \left|\frac n u-\frac P J\right|
   =
   \frac{\delta}{uJ}.
   ```

6. The hypothesis $\delta J<u$ is equivalent to

   ```math
   \delta<\frac uJ.
   ```

7. Divide by $uJ$:

   ```math
   \frac{\delta}{uJ}<\frac{u/J}{uJ}=\frac1{J^2}.
   ```

8. Therefore

   ```math
   \left|\frac n u-\frac P J\right|<\frac1{J^2}.
   ```

9. By the standard continued-fraction theorem, such a rational is of
   convergent / intermediate-convergent quality.

---

## L1-F11 — Dominant Endpoint Slack Algebra

For entrance $b$, active phase $p$, comparison phase $t$, and

```math
A_{p,t}=2^{\ell_t}\Pi_p-2^{\ell_p}\Pi_t>0,
```

the center-lower versus cap-upper comparison reduces to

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

**Proof.**

1. The transported coordinate at phase $s$ has affine form

   ```math
   q_s(Q)=\frac{2^{\ell_s}Q-c_s}{\Pi_s}.
   ```

2. The active cap endpoint is imposed at phase $p$ by

   ```math
   q_p(Q)\le m_A.
   ```

3. The center lower comparison at phase $t$ is

   ```math
   q_t(Q)\ge x_t-\epsilon m_A
   ```

   in the equivalent notation encoded by $h_A^{\mathrm{cmp}}(t)=x_t-(1+\epsilon)m_A$.

4. Clearing denominators between the phase-$p$ and phase-$t$ affine forms
   produces the coefficient

   ```math
   A_{p,t}=2^{\ell_t}\Pi_p-2^{\ell_p}\Pi_t.
   ```

5. The affine constants collect as

   ```math
   B_{p,t}=-c_t\Pi_p+c_p\Pi_t.
   ```

6. Substituting the integer cap endpoint $\beta_p$ gives the cleared integer
   slack

   ```math
   \Phi^{\mathbb Z}_{p,t}
   =
   A_{p,t}\beta_p+B_{p,t}-\Pi_t\Pi_p h_A^{\mathrm{cmp}}(t).
   ```

7. Before replacing the real cap endpoint by $\beta_p$, the same cleared
   expression is

   ```math
   \Pi_p\Pi_t
   \left(q_t(Q_p^{\mathrm{cap}})-x_t+\epsilon m_A\right).
   ```

8. This is the displayed real endpoint form.

9. The claim that this comparison is dominant is not proved in Layer 1; it is
   handed to Layer 2 as an endpoint-interface obligation.

---

## L1-F12 — Parent-Anchor Factorization

For a determinant-one row with parent $P/Q$ and active phase

```math
p=P+2,
```

the comparison anchor is $t=2$.  Let the fixed segment $2\to p$ have data
$(P,O_*,C_*)$, and set

```math
\Pi_*=3^{O_*}.
```

**Theorem.**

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
\qquad
h=b-p.
```

**Proof.**

1. The segment from phase $2$ to phase $p=P+2$ has length $P$.

2. Iterating the accelerated affine transport along this segment gives

   ```math
   q_p(Q)
   =
   \frac{\Pi_*q_2(Q)+C_*}{2^P}.
   ```

3. Multiply by $2^P$:

   ```math
   2^Pq_p(Q)=\Pi_*q_2(Q)+C_*.
   ```

4. Subtract $C_*$:

   ```math
   2^Pq_p(Q)-C_*=\Pi_*q_2(Q).
   ```

5. Divide by $\Pi_*>0$:

   ```math
   q_2(Q)=\frac{2^Pq_p(Q)-C_*}{\Pi_*}.
   ```

6. At the real cap endpoint, substitute $q_p(Q_p^{\mathrm{cap}})=m_A$ into
   step 5:

   ```math
   q_2(Q_p^{\mathrm{cap}})
   =
   \frac{2^Pm_A-C_*}{\Pi_*}.
   ```

7. The cleared comparison coefficient is

   ```math
   A_{p,2}=2^{\ell_2}\Pi_p-2^{\ell_p}\Pi_2.
   ```

8. Since $p=P+2$ and $h=b-p$, the entrance lengths differ by the fixed parent
   segment:

   ```math
   \ell_2=\ell_p+P.
   ```

9. The odd multiplier from phase $2$ to phase $p$ is $\Pi_*$, so

   ```math
   \Pi_2=\Pi_*\Pi_p
   ```

   in the common entrance-normalized convention.

10. Substitute steps 8 and 9 into step 7:

    ```math
    A_{P+2,2}
    =
    2^{\ell_p+P}\Pi_p-2^{\ell_p}\Pi_*\Pi_p.
    ```

11. Factor:

    ```math
    A_{P+2,2}
    =
    2^{\ell_p}\Pi_p(2^P-\Pi_*).
    ```

12. With $\ell_p=h$ in the entrance-offset convention, this becomes

    ```math
    A_{P+2,2}
    =
    2^h\Pi_{P+2}(2^P-\Pi_*).
    ```

---

## Layer 1 Formal Output

Layer 1 supplies the following formal interface to Layer 2.

For $1<r=n/u<2$, the support gaps satisfy

```math
\mathfrak g_j=1+\mathbf 1_{\{\{jr\}\ge 1-s\}},
\qquad
s=r-1,
```

and every finite centered local support-gap word $w$ is selected by a rotation
cylinder:

```math
w\text{ occurs at }j
\iff
\theta_j\in I_w(s).
```

In the Layer 1 parent scope, the main parent cylinder has determinant depth

```math
0\le Jn-Pu<8u-5n.
```

In the determinant-one parent case,

```math
Qn-Pu=1,
```

the active phase is

```math
p=P+2.
```

Positive-defect rows are modeled by determinant perturbation along the parent
ray:

```math
u_\Delta=u-\Delta,
\qquad
\delta_\Delta=Qn-Pu_\Delta=1+P\Delta.
```

The parent-anchor interface passed to Layer 2 is the data

```math
(P,Q,\Delta,h,p,b,t),
\qquad
p=P+2,\quad t=2,\quad b=p+h,
```

with parent-anchor transport

```math
q_2(Q)=\frac{2^Pq_p(Q)-C_*}{\Pi_*}.
```

The endpoint-dominance and obstruction inequalities begin in Layer 2.

---

## References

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
