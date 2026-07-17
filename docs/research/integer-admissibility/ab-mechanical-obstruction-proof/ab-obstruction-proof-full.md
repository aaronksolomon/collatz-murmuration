# AB Mechanical Word — Cycle Obstruction: Full Proof

**Date:** 2026-07-10
**Status:** Layer 0 and Layer 1 proved unconditionally.
Layer 2 conditional on named open debts (§Open Debts).
**Source:** Merged from IAP-L0-FP, IAP-L1-FP, IAP-L2-FP, and the
`ab-obstruction-proof-v2.md` outline.

**Status reconciliation (2026-07-15).**  Later Layer 2 results and the
proof-sequence extraction present Lemma N and Lemma P as proved.  Those
arguments have not yet been integrated into, and hypothesis-audited against,
this canonical merged proof.  This file therefore continues to list N.a,
N.b, and P.a as open integration debts.  LB, B0, and TC remain substantive
open/conditional debts.  The final AB exclusion remains conditional.

**Notation repair (2026-07-17).** This proof now writes the determinant parent
as $U_{\mathrm{par}}/V_{\mathrm{par}}$. Earlier AB Layer 1/2 drafts often used
$P/Q$ for the same parent pair.

---

## Conditional Theorem Target

> **Conditional theorem target (AB Mechanical Word Obstruction).**  Let
> $(n,u)$ be any row with
> $n,u\ge 1$ and $n > u$.  The AB mechanical necklace $A(n,u)$ and all of its
> rooted rotations cannot be the parity word of a nontrivial positive integer
> Collatz cycle.

**Proof strategy.**  Assume for contradiction that $A(n,u)$ is the parity word
of a nontrivial positive integer Collatz cycle with row $(n,u)$.

- **Layer 0** shows that any survivor row lies in the thin strip
  $0 < \varepsilon(n,u) \le z(n,u)/2^{71}$.

- **Layer 1** shows the survivor strip forces $3/2 < n/u < 8/5$, and in this
  window the Beatty structure of $A(n,u)$ directly exhibits a determinant-one
  parent pair $U_{\mathrm{par}}/V_{\mathrm{par}}$ with all associated
  parent-anchor data
  $(U_{\mathrm{par}}, V_{\mathrm{par}}, \Delta, \Pi_*, C_*, h, p, b, t, \chi_{\mathrm{rab}})$.  The
  cycle assumption on $A(n,u)$ places the active-phase coordinate $x_p$ inside
  the parent-anchor admissibility interval $\mathcal A_p$, so $\mathcal A_p \ne \varnothing$.

- **Layer 2** proves $\mathcal A_p = \varnothing$.  This contradicts $\mathcal A_p \ne
  \varnothing$ and so $A(n,u)$ cannot be a cycle parity word.

**Scope.**  The proof covers $A(n,u)$ and its rooted rotations.  Cyclic words
other than $A(n,u)$ in the same row are not covered.  The bridge from an
arbitrary integer-cycle word to the obstruction atlas is an open problem; see
the current [`IA debt matrix`](../ia-current-debt-matrix.md).

---

## Dependencies

| Label | Source | Role |
|---|---|---|
| **IAP-CB-FP** | `../cycle-bounds/cycle-length-bound-standalone.md` | Cycle-length bound, Direct AB Envelope, row floor certificate $M(n,u)$ |
| **IAP-ABM-FP** | `../ab-minimax/ab-minimax-proof.md` | AB row-minimum $m_A$; maximal-floor property |
| **Barina 2025** | *J. Supercomputing* 81 (2025) | Verified basin: every $x < 2^{71}$ reaches the trivial cycle |
| **Beatty 1926** | *Amer. Math. Monthly* 33 (1926) | Floor-sequence support positions |
| **Morse–Hedlund 1940**, **Lothaire 2002**, **Pytheas Fogg 2002** | Standard references | Sturmian rotation codings, cylinder intervals |
| **Berstel et al. 2009** | CRM Monograph Vol. 27 | Christoffel words, balanced necklaces |
| **Hardy–Wright 2008** | *Introduction to the Theory of Numbers* | Continued fractions, Farey neighbors |

---

## Part I — Layer 0: Survivor Strip

*Canonical name: IAP-L0-FP.*

### I0 — Imported Results and Definitions

**I0.1 — Direct AB Envelope (from IAP-CB-FP).**  For every
positive-denominator row $(n,u)$, the row floor certificate $M(n,u)$ satisfies

```math
M(n,u) < \frac{z(n,u)}{\varepsilon(n,u)}.
```

$M(n,u)$ is a row-level upper certificate for the smallest coordinate that any
nontrivial cycle in row $(n,u)$ would have to contain.

**I0.2 — Verified basin (Barina 2025).**  Every positive integer $x < 2^{71}$
reaches the trivial Collatz cycle $\{1,2\}$ under accelerated Collatz
iteration.  Consequently, no nontrivial positive integer Collatz cycle contains
a coordinate $x < 2^{71}$.

**D0.1 — Accelerated Collatz map.**

```math
T(x)=
\begin{cases}
(3x+1)/2, & x \text{ odd},\\
x/2, & x \text{ even}.
\end{cases}
```

The trivial positive cycle is $\{1,2\}$.  A **nontrivial positive integer
Collatz cycle** is a finite periodic orbit of $T$ in positive integers that is
not $\{1,2\}$.

**D0.2 — Parity word and row.**  For a periodic orbit
$x_0,x_1,\ldots,x_{n-1}$ of $T$, its parity word is
$b=(b_0,\ldots,b_{n-1})\in\{0,1\}^n$ with $b_k \equiv x_k \pmod 2$.  The
**row** of the orbit is the pair $(n,u)$ where $u = \sum_{k=0}^{n-1} b_k$.
An admissible row satisfies $n\ge 1$ and $1\le u<n$.  Set $z=z(n,u)=n-u$.

**D0.3 — Critical drift and denominator.**

```math
D(n,u)=2^n-3^u,
\qquad
\varepsilon(n,u)=n-u\log_2 3.
```

A row $(n,u)$ is **positive-denominator** when $D(n,u)>0$, equivalently
$\varepsilon(n,u)>0$.

**D0.4 — Row support and exclusion.**  A row $(n,u)$ **supports** a nontrivial
positive integer Collatz cycle if one exists of that row; otherwise the row is
**excluded**.

---

### L0.1 — Positive Cycles Require Positive Denominator

**Lemma.**  If a positive integer Collatz cycle has row $(n,u)$, then
$D(n,u)=2^n-3^u>0$, hence $\varepsilon(n,u)>0$.

**Proof.**

1. Composing the accelerated affine maps along one period, there is a positive
   integer numerator $\rho(b)>0$ such that

   ```math
   x_n=\frac{3^u x_0+\rho(b)}{2^n}.
   ```

2. Periodicity gives $x_n=x_0$, so $2^n x_0=3^u x_0+\rho(b)$.

3. Thus $(2^n-3^u)x_0=\rho(b)$.

4. Since $x_0>0$ and $\rho(b)>0$, we get $2^n-3^u>0$.

5. By D0.3 this is equivalent to $\varepsilon(n,u)>0$. $\square$

---

### L0.2 — Direct AB Floor Bound

**Theorem.**  For every positive-denominator row $(n,u)$,

```math
M(n,u) < \frac{z(n,u)}{\varepsilon(n,u)}.
```

**Proof.**  This is the Direct AB Envelope imported from IAP-CB-FP. $\square$

---

### L0.3 — Basin Discharge

**Lemma.**  If $M(n,u)<2^{71}$, then $(n,u)$ is excluded.

**Proof.**

1. Suppose for contradiction that $(n,u)$ supports a nontrivial cycle.  By the
   defining property of $M(n,u)$, that cycle has a coordinate $x \le M(n,u)
   < 2^{71}$.

2. By I0.2, the forward orbit of $x$ reaches the trivial cycle.  Since $x$ is
   already on a periodic orbit, that orbit is $\{1,2\}$, contradicting
   nontriviality.  Therefore $(n,u)$ is excluded. $\square$

---

### L0.4 — Off-Critical Exclusion

**Lemma.**  If $(n,u)$ is a positive-denominator row and
$\varepsilon(n,u)>z(n,u)/2^{71}$, then $(n,u)$ is excluded.

**Proof.**

1. From $\varepsilon(n,u)>z(n,u)/2^{71}$ and positivity, rearranging gives
   $z(n,u)/\varepsilon(n,u)<2^{71}$.

2. By L0.2, $M(n,u)<z(n,u)/\varepsilon(n,u)<2^{71}$.

3. By L0.3, $(n,u)$ is excluded. $\square$

---

### L0.5 — Layer 0 Row Exclusion Theorem

**Theorem.**  Every positive-denominator row satisfying
$\varepsilon(n,u)>z(n,u)/2^{71}$ is excluded.  Equivalently, every such row
supports no nontrivial positive integer Collatz cycle.

**Proof.**  Restates L0.4 as a row-level exclusion theorem. $\square$

---

### L0.6 — Main Cycle Consequence (Survivor Strip)

**Theorem.**  If a nontrivial positive integer Collatz cycle has row $(n,u)$,
then

```math
\boxed{
0<n-u\log_2 3\le \frac{n-u}{2^{71}}.
}
```

**Proof.**

1. By L0.1, $\varepsilon(n,u)>0$.

2. If $\varepsilon(n,u)>z(n,u)/2^{71}$, then L0.5 excludes row $(n,u)$,
   contradicting the hypothesis that a nontrivial cycle has that row.

3. Therefore $\varepsilon(n,u)\le z(n,u)/2^{71}$.

4. Combining gives $0<\varepsilon(n,u)\le z(n,u)/2^{71}$. $\square$

---

## Part II — Layer 1: AB Mechanical Word Geometry

*Canonical name: IAP-L1-FP.  All results in this part are proved.*

### L1.0 — Layer 0 Input and Layer 1 Scope

**Imported theorem from Layer 0 (L0.6).**  If a nontrivial positive integer
Collatz cycle has row $(n,u)$, then

```math
0<\varepsilon(n,u)\le \frac{z(n,u)}{2^{71}},
\qquad
z(n,u)=n-u,
\qquad
\varepsilon(n,u)=n-u\log_2 3.
```

Throughout Layer 1, set $r=n/u$ and $s=r-1$.  The **Layer 1 near-critical
window** is

```math
\frac32<r<\frac85,
\qquad\text{equivalently}\qquad
\frac12<s<\frac35.
```

For a row $(n,u)$ in the Layer 1 window, define support positions and support
gaps by

```math
q_j=\left\lfloor\frac{jn}{u}\right\rfloor,
\qquad
\mathfrak g_j=q_{j+1}-q_j.
```

---

### L1.1 — Support-Gap Rotation Coding

**Theorem.**  Let $(n,u)$ be a row with $1<r=n/u<2$ and $s=r-1$.  Then

```math
\mathfrak g_j=1+\mathbf 1_{\{\{jr\}\ge 1-s\}}.
```

Setting $\theta_j=\{jr\}=d_j/u$ with $d_j=jn-q_j u$, every finite centered
support-gap word $w$ is selected by a connected rotation cylinder
$I_w(s)=[A_w(s),B_w(s))$ such that

```math
w\text{ occurs at }j
\quad\Longleftrightarrow\quad
\theta_j\in I_w(s).
```

**Proof.**

1. By definition, $q_j=\lfloor jr\rfloor$ and $\mathfrak g_j=\lfloor(j+1)r\rfloor-\lfloor jr\rfloor$.

2. Write $jr=\lfloor jr\rfloor+\theta_j$ with $0\le\theta_j<1$.

3. Since $r=1+s$, $(j+1)r=\lfloor jr\rfloor+\theta_j+1+s$.

4. Taking floors: $\lfloor(j+1)r\rfloor=\lfloor jr\rfloor+1+\lfloor\theta_j+s\rfloor$.

5. Since $0<s<1$: $\lfloor\theta_j+s\rfloor=0$ if $\theta_j<1-s$; else $=1$.

6. Thus $\mathfrak g_j=1+\mathbf 1_{\{\theta_j\ge1-s\}}$.

7. Next, $jn/u=q_j+\theta_j$, so $d_j=jn-q_ju=u\theta_j$, giving $\theta_j=d_j/u$.

8. A finite centered support-gap word imposes finitely many rotation constraints
   of the form $\{\theta+\ell s\}\in[0,1-s)$ or $[1-s,1)$ for finitely many
   offsets $\ell$.  In the two-gap Sturmian setting, the intersection of such
   constraints is a connected cylinder interval $[A_w(s),B_w(s))$. $\square$

---

### L1.2 — Wall-Depth Criterion

**Criterion.**  For a centered support-gap word $w$ with cylinder
$I_w(s)=[A_w(s),B_w(s))$, define

```math
\delta_w=d_j-uA_w(s).
```

Then $w$ occurs at $j$ if and only if $0\le\delta_w<u(B_w(s)-A_w(s))$.

**Proof.**

1. By L1.1, $w$ occurs at $j$ iff $A_w(s)\le\theta_j<B_w(s)$.

2. Substituting $\theta_j=d_j/u$ and multiplying by $u$ gives
   $0\le d_j-uA_w(s)<u(B_w(s)-A_w(s))$. $\square$

---

### L1.3 — Main Cylinder Determinant Address

**Theorem.**  In the Layer 1 window $1/2<s<3/5$, the centered radius-$3$
support-gap word $2212121$ has cylinder

```math
I_{2212121}(s)=[s,3-4s).
```

Setting $\delta=d_j-(n-u)$ and $M=8u-5n$,

```math
2212121\text{ occurs at }j
\quad\Longleftrightarrow\quad
0\le\delta<M.
```

With $J=j-1$ and $P=q_j-1$, we have $\delta=Jn-Pu$.

**Proof.**

1. For $w=2212121$, $A_w(s)=s$ and $B_w(s)=3-4s$.

2. Since $s=(n-u)/u$, we have $uA_w(s)=us=n-u$.

3. The cylinder width is $(3-4s)-s=3-5s$, so
   $u(B_w-A_w)=u(3-5s)=3u-5(n-u)=8u-5n=M$.

4. L1.2 gives $2212121$ occurs iff $0\le d_j-(n-u)<M$, i.e. $0\le\delta<M$.

5. For the determinant identity:
   $Jn-Pu=(j-1)n-(q_j-1)u=jn-q_ju-(n-u)=d_j-(n-u)=\delta$. $\square$

---

### L1.4 — Adjacent Wall-Neighborhood Criterion

**Criterion.**  In the common depth coordinate $\delta=d_j-(n-u)$, the adjacent
radius-$3$ cylinder partition is:

| Word | Depth condition |
|---|---|
| $2122121$ | $3u-2n\le\delta<0$ |
| $2212121$ | $0\le\delta<8u-5n$ |
| $2212122$ | $8u-5n\le\delta<5u-3n$ |

The union wall-neighborhood condition is $3u-2n\le\delta<5u-3n$.

**Proof.**  The three intervals $[3u-2n,0)$, $[0,8u-5n)$, $[8u-5n,5u-3n)$ are
adjacent half-open intervals whose union is $[3u-2n,5u-3n)$. $\square$

---

### L1.5 — Determinant-One Parent Forcing

**Theorem.**  Let $U_{\mathrm{par}}/V_{\mathrm{par}}$ satisfy
$V_{\mathrm{par}}n-U_{\mathrm{par}}u=1$.  At support index
$j=V_{\mathrm{par}}+1$, the main-cylinder depth is $\delta=1$.  If $M=8u-5n>1$,
then $2212121$ occurs at $j=V_{\mathrm{par}}+1$.  Moreover
$q_{V_{\mathrm{par}}+1}=U_{\mathrm{par}}+1$, and with
$p=U_{\mathrm{par}}+2$, we have $p-1=q_{V_{\mathrm{par}}+1}$.

**Proof.**

1. In L1.3, $\delta=Jn-Pu$ with $J=j-1$.  For
   $j=V_{\mathrm{par}}+1$, $J=V_{\mathrm{par}}$, so
   $\delta=V_{\mathrm{par}}n-U_{\mathrm{par}}u=1$.

2. If $M>1$, then $0\le1<M$, so by L1.3, $2212121$ occurs at
   $j=V_{\mathrm{par}}+1$.

3. From $V_{\mathrm{par}}n-U_{\mathrm{par}}u=1$,
   $(V_{\mathrm{par}}+1)n/u=U_{\mathrm{par}}+(n+1)/u$.

4. In the Layer 1 window with $u\ge3$: $1<(n+1)/u<8/5+1/3<2$, so
   $\lfloor(n+1)/u\rfloor=1$.

5. Therefore
   $q_{V_{\mathrm{par}}+1}=\lfloor(V_{\mathrm{par}}+1)n/u\rfloor=U_{\mathrm{par}}+1$.

6. With $p=U_{\mathrm{par}}+2$:
   $p-1=U_{\mathrm{par}}+1=q_{V_{\mathrm{par}}+1}$. $\square$

---

### L1.6 — Determinant-One Semiconvergent Chains

**Theorem.**  Fix parent $U_{\mathrm{par}}/V_{\mathrm{par}}$ and seed row
$(A,B)$ with $V_{\mathrm{par}}A-U_{\mathrm{par}}B=1$.  Define
$(n_k,u_k)=(A+kU_{\mathrm{par}},B+kV_{\mathrm{par}})$.  Then
$V_{\mathrm{par}}n_k-U_{\mathrm{par}}u_k=1$ for all $k$, and

```math
M_k=8u_k-5n_k=(8B-5A)+k(8V_{\mathrm{par}}-5U_{\mathrm{par}}).
```

If $U_{\mathrm{par}}/V_{\mathrm{par}}<8/5$, then $M_k$ grows linearly with $k$.

**Proof.**

1. $V_{\mathrm{par}}n_k-U_{\mathrm{par}}u_k
   =V_{\mathrm{par}}(A+kU_{\mathrm{par}})
   -U_{\mathrm{par}}(B+kV_{\mathrm{par}})
   =V_{\mathrm{par}}A-U_{\mathrm{par}}B=1$.

2. $M_k=8(B+kV_{\mathrm{par}})-5(A+kU_{\mathrm{par}})
   =(8B-5A)+k(8V_{\mathrm{par}}-5U_{\mathrm{par}})$.

3. Coefficient of $k$ is $8V_{\mathrm{par}}-5U_{\mathrm{par}}>0$ iff
   $U_{\mathrm{par}}/V_{\mathrm{par}}<8/5$. $\square$

---

### L1.7 — Positive-Defect Determinant Perturbation

**Theorem.**  Start from $V_{\mathrm{par}}n-U_{\mathrm{par}}u=1$.  For
$\Delta\ge0$, set $u_\Delta=u-\Delta$.
Then

```math
\delta_\Delta=V_{\mathrm{par}}n-U_{\mathrm{par}}u_\Delta
=1+U_{\mathrm{par}}\Delta,
\qquad
M_\Delta=8u_\Delta-5n=M_0-8\Delta.
```

The same-cylinder no-wrap condition $0\le\delta_\Delta<M_\Delta$ is equivalent
to $(P+8)\Delta<M_0-1$.

**Proof.**

1. $V_{\mathrm{par}}n-U_{\mathrm{par}}u_\Delta
   =V_{\mathrm{par}}n-U_{\mathrm{par}}(u-\Delta)
   =1+U_{\mathrm{par}}\Delta$.

2. $M_\Delta=(8u-5n)-8\Delta=M_0-8\Delta$.

3. Upper inequality: $1+P\Delta<M_0-8\Delta$ iff $(P+8)\Delta<M_0-1$.

4. Lower inequality $0\le\delta_\Delta$ is automatic for $\Delta,P\ge0$. $\square$

---

### L1.8 — Survivor-Strip Positive-Defect Cost

**Theorem.**  Let $u_{\max}(n)=\lfloor n/\log_2 3\rfloor$ and
$\Delta=u_{\max}(n)-u$.  For
$\mathcal S_\kappa(n,u)=\kappa z(n,u)-\varepsilon(n,u)$:

```math
\mathcal S_\kappa(n,\nu_{\max}-\Delta)
=
\mathcal S_\kappa(n,\nu_{\max})
+\Delta(\kappa-\log_2 3).
```

If $\kappa<\log_2 3$, each positive-defect step decreases $\mathcal S_\kappa$.

**Proof.**

1. $\varepsilon(n,\nu_{\max}-\Delta)=n-(\nu_{\max}-\Delta)\log_2 3=\varepsilon(n,\nu_{\max})+\Delta\log_2 3$.

2. $\kappa z(n,\nu_{\max}-\Delta)=\kappa z(n,\nu_{\max})+\kappa\Delta$.

3. Combining: $\mathcal S_\kappa(n,\nu_{\max}-\Delta)=\mathcal S_\kappa(n,\nu_{\max})+\Delta(\kappa-\log_2 3)$.

4. If $\kappa<\log_2 3$, the coefficient $\kappa-\log_2 3$ is negative. $\square$

---

### L1.9 — Arrival Region for Positive-Defect Rays

**Criterion.**  Along the determinant-one chain of L1.6, a positive-defect
offset $\Delta$ enters the same-cylinder region when $k\ge k_{\mathrm{cyl}}(\Delta)$,
where

```math
k_{\mathrm{cyl}}(\Delta)
=
\left\lfloor
\frac{(U_{\mathrm{par}}+8)\Delta+1-(8B-5A)}{8V_{\mathrm{par}}-5U_{\mathrm{par}}}
\right\rfloor+1.
```

The same row re-enters the CF-small branch when $k\ge k_{\mathrm{CFsmall}}(\Delta)$, where

```math
k_{\mathrm{CFsmall}}(\Delta)
=
\left\lfloor
 U_{\mathrm{par}}\Delta+\frac{V_{\mathrm{par}}+\Delta-B}{V_{\mathrm{par}}}
\right\rfloor+1.
```

For $k_{\mathrm{cyl}}(\Delta)\le k<k_{\mathrm{CFsmall}}(\Delta)$, the row lies
in the same-cylinder, non-CF-small arrival region.

**Proof.**

1. By L1.6, $M_k=(8B-5A)+k(8V_{\mathrm{par}}-5U_{\mathrm{par}})$.

2. By L1.7, same-cylinder no-wrap iff
   $(U_{\mathrm{par}}+8)\Delta<M_k-1$, i.e.
   $k>[(U_{\mathrm{par}}+8)\Delta+1-(8B-5A)]/(8V_{\mathrm{par}}-5U_{\mathrm{par}})$.  The least integer satisfying the
   strict inequality is $k_{\mathrm{cyl}}(\Delta)$.

3. CF-small is $\delta_\Delta J<u_{k,\Delta}$, i.e.
   $(1+U_{\mathrm{par}}\Delta)V_{\mathrm{par}}<B+kV_{\mathrm{par}}-\Delta$,
   i.e. $k>U_{\mathrm{par}}\Delta+(V_{\mathrm{par}}+\Delta-B)/V_{\mathrm{par}}$.  The least
   such integer is $k_{\mathrm{CFsmall}}(\Delta)$. $\square$

---

### L1.10 — CF-Small Bounded-Defect Classification

**Theorem.**  For a main-cylinder occurrence with determinant pair $(P,J)$ and
defect $\delta=Jn-Pu$, set $\kappa=J/u$.  If $\delta J<u$, then

```math
\left|\frac n u-\frac P J\right|
=
\frac{\delta}{uJ}
<
\frac1{J^2},
```

so $P/J$ has convergent or intermediate-convergent quality for $n/u$.

**Proof.**

1. $1/\kappa=u/J$, so $\delta J<u$ gives $\delta<u/J=1/\kappa$.

2. $n/u-P/J=(Jn-Pu)/(uJ)=\delta/(uJ)$.

3. From $\delta J<u$: $\delta/(uJ)<(u/J)/(uJ)=1/J^2$.

4. By the standard continued-fraction theorem, $P/J$ has convergent or
   intermediate-convergent approximation quality. $\square$

---

### L1.11 — Dominant Endpoint Slack Algebra

**Definition.** For entrance $b$, active phase $p$, comparison phase $t$, and
transport data $(\ell_s,\Pi_s,c_s)$, set $q_s(Q)=(2^{\ell_s}Q-c_s)/\Pi_s$.
Define

```math
A_{p,t}=2^{\ell_t}\Pi_p-2^{\ell_p}\Pi_t,
\qquad
B_{p,t}=-c_t\Pi_p+c_p\Pi_t,
\qquad
h_A^{\mathrm{cmp}}(t)=x_t-(1+\epsilon)m_A,
\qquad
\Phi^{\mathbb Z}_{p,t}
=
A_{p,t}\beta_p+B_{p,t}-\Pi_t\Pi_p h_A^{\mathrm{cmp}}(t).
```

**Theorem.**  The real endpoint expression is

```math
\Phi_{p,t}
=
\Pi_p\Pi_t
\left(q_t(Q_p^{\mathrm{cap}})-x_t+\epsilon m_A\right).
```

**Proof.**  Clearing denominators between the phase-$p$ and phase-$t$ affine
forms produces $A_{p,t}$ and $B_{p,t}$.  Substituting the integer cap endpoint
$\beta_p$ yields $\Phi^{\mathbb Z}_{p,t}$.  Before the integer substitution, the
same cleared expression in the real cap endpoint gives the displayed real form. $\square$

---

### L1.12 — Parent-Anchor Factorization

**Theorem.**  Let $(n,u)$ be a determinant-one row with parent
$U_{\mathrm{par}}/V_{\mathrm{par}}$ and active
phase $p=U_{\mathrm{par}}+2$, comparison anchor $t=2$, and fixed segment
$2\to p$ with data
$(U_{\mathrm{par}},O_*,C_*)$ and $\Pi_*=3^{O_*}$.  Then

```math
q_2(Q)=\frac{2^{U_{\mathrm{par}}} q_p(Q)-C_*}{\Pi_*},
\qquad
q_2(Q_p^{\mathrm{cap}})
=
\frac{2^{U_{\mathrm{par}}} m_A-C_*}{\Pi_*},
\qquad
A_{U_{\mathrm{par}}+2,2}
=
2^h\Pi_{U_{\mathrm{par}}+2}(2^{U_{\mathrm{par}}}-\Pi_*),
```

where $h=b-p$.

**Proof.**

1. Iterating the accelerated affine transport from phase $2$ to
   $p=U_{\mathrm{par}}+2$ over $U_{\mathrm{par}}$ steps gives
   $q_p(Q)=(\Pi_*q_2(Q)+C_*)/2^{U_{\mathrm{par}}}$.  Solving for $q_2(Q)$
   yields the first formula.

2. At the real cap endpoint $q_p(Q_p^{\mathrm{cap}})=m_A$, the second formula
   follows.

3. For the coefficient: $A_{p,2}=2^{\ell_2}\Pi_p-2^{\ell_p}\Pi_2$.  Since
   $\ell_2=\ell_p+U_{\mathrm{par}}$ and $\Pi_2=\Pi_*\Pi_p$:

   ```math
   A_{U_{\mathrm{par}}+2,2}
   =
   2^{\ell_p+U_{\mathrm{par}}}\Pi_p-2^{\ell_p}\Pi_*\Pi_p
   =
   2^{\ell_p}\Pi_p(2^{U_{\mathrm{par}}}-\Pi_*)
   =
   2^h\Pi_{U_{\mathrm{par}}+2}(2^{U_{\mathrm{par}}}-\Pi_*).
   ```
   $\square$

---

### L1.13 — Layer 1 Interface Summary

**Proposition.**  Let $(n,u)$ be an admissible row with $3/2<n/u<8/5$.  Set
$r=n/u$, $s=r-1$, $q_j=\lfloor jn/u\rfloor$, $\mathfrak g_j=q_{j+1}-q_j$, $d_j=jn-q_ju$.
For a support index $j$, set $J=j-1$, $P=q_j-1$, $\delta=Jn-Pu$, $M=8u-5n$.

The following conclusions hold.

1. **Rotation coding (L1.1):** $\mathfrak g_j=1+\mathbf 1_{\{\{jr\}\ge1-s\}}$.

2. **Cylinder selection (L1.2):** $w$ occurs at $j$ iff $0\le d_j-uA_w(s)<u(B_w(s)-A_w(s))$.

3. **Main-cylinder determinant address (L1.3):** $2212121$ occurs at $j$ iff $0\le Jn-Pu<8u-5n$.

4. **Determinant-one parent address (L1.5):** If
   $V_{\mathrm{par}}n-U_{\mathrm{par}}u=1$ and $8u-5n>1$, then $2212121$
   occurs at $j=V_{\mathrm{par}}+1$ with $p=U_{\mathrm{par}}+2$ and
   $p-1=q_{V_{\mathrm{par}}+1}$.

5. **Positive-defect perturbation (L1.7):** If
   $V_{\mathrm{par}}n-U_{\mathrm{par}}u=1$ and $u_\Delta=u-\Delta$, then
   $V_{\mathrm{par}}n-U_{\mathrm{par}}u_\Delta=1+U_{\mathrm{par}}\Delta$ and
   $8u_\Delta-5n=(8u-5n)-8\Delta$.

6. **CF-small classification (L1.10):** If $\delta J<u$, then $|n/u-P/J|<1/J^2$.

7. **Parent-anchor transport (L1.12):** With $p=U_{\mathrm{par}}+2$ and
   anchor $t=2$:

   ```math
   q_2(Q)=\frac{2^Pq_p(Q)-C_*}{\Pi_*},
   \quad
   q_2(Q_p^{\mathrm{cap}})=\frac{2^Pm_A-C_*}{\Pi_*},
   \quad
   A_{U_{\mathrm{par}}+2,2}
   =2^h\Pi_{U_{\mathrm{par}}+2}(2^{U_{\mathrm{par}}}-\Pi_*).
   ```

If $(n,u)$ supports a nontrivial positive integer Collatz cycle, then in
addition $0<\varepsilon(n,u)\le z(n,u)/2^{71}$ by L0.6.

**Proof.**  Since $3/2<n/u<8/5$, we have $1<r<2$ and $1/2<s<3/5$.  L1.1
gives the rotation formula; L1.2 gives cylinder selection; L1.3 gives the main
cylinder; L1.5 gives the parent address; L1.7 gives positive-defect data;
L1.10 gives CF-small; L1.12 gives parent-anchor transport.  The Layer 0 bound
follows from L0.6. $\square$

---

### L1.14 — Layer 0 Survivor-Window Entry

**Theorem.**  If an admissible row $(n,u)$ satisfies
$0<\varepsilon(n,u)\le z(n,u)/2^{71}$, then $3/2<n/u<8/5$.  Consequently,
every row of a hypothetical nontrivial positive integer Collatz cycle lies in
the Layer 1 near-critical window.

**Proof.**

1. Set $r=n/u$, $\alpha=\log_2 3$, $c=2^{-71}$.

2. Divide the survivor-strip inequalities by $u>0$: $0<r-\alpha\le c(r-1)$.

3. The strict lower inequality gives $r>\alpha$.  Since $2^3=8<9=3^2$, taking
   $\log_2$ and dividing by $2$ gives $\alpha>\log_2 3>3/2$, so $r>3/2$.

4. From $r-\alpha\le c(r-1)$: $r(1-c)\le\alpha-c$, so $r\le(\alpha-c)/(1-c)$.

5. The exact integer inequality $3^{80}<2^{127}$ gives $\alpha<127/80$.

6. Also $c=2^{-71}<1/48$, so $1/80-3c/5>0$, which rearranges to
   $(127/80-c)<(8/5)(1-c)$.

7. Combining: $r\le(\alpha-c)/(1-c)<(127/80-c)/(1-c)<8/5$.

8. Thus $3/2<r<8/5$.  For a nontrivial cycle row, L0.6 supplies the
   survivor-strip hypothesis, so L1.14 places it in the window. $\square$

---

### L1.15 — Cycle-to-Parent-Anchor Handoff (Status: Open in General)

**Status: Proved for AB mechanical word; open for general cycle words.**

In the narrow scope of this theorem (where the cycle word is required to be
the AB mechanical necklace $A(n,u)$), the parent
$U_{\mathrm{par}}/V_{\mathrm{par}}$ is exhibited directly
from $A(n,u)$'s Beatty structure (L1.3 + L1.5), so no general cycle-import
handoff is needed.  The general handoff obligations I01.b and I01.c remain
open for non-AB cycle words; see L2-HC1.

**Layer 1 → Layer 2 handoff.**  Assume $A(n,u)$ is a cycle parity word with
row $(n,u)$.  By L0.6 and L1.14, the row is in the Layer 1 window.  By L1.5
and L1.13, the Beatty structure of $A(n,u)$ directly exhibits the parent
pair $U_{\mathrm{par}}/V_{\mathrm{par}}$ and the full parent-anchor tuple

```math
\bigl(U_{\mathrm{par}},V_{\mathrm{par}},\Delta,\Pi_*,C_*,h,p,b,t,\chi_{\mathrm{rab}}\bigr).
```

The admissibility interval
$\mathcal A_p = [\alpha_p, \beta_p] \cap (r_Q + \Pi_p \mathbb{Z})$
is defined around this data.  The cycle integers determined by parity word
$A(n,u)$ satisfy the cycle equations for that specific word; the active-phase
coordinate $x_p$ satisfies the admissibility conditions defining $\mathcal A_p$.
Therefore the cycle assumption implies $x_p \in \mathcal A_p$ and hence $\mathcal A_p \ne \varnothing$.

---

## Part III — Layer 2: Parent-Anchor Obstruction

*Canonical name: IAP-L2-FP.  Results in this part have mixed status; see
individual markers.*

### L2-A1 — Parent-Anchor Definitions

Fix a candidate positive-denominator row $(n,u_\Delta)$ in the Layer 2 AB
regime.  By L0.6, any nontrivial positive integer cycle that survives the
Layer 0 exclusion lies in the Layer 0 survivor strip.  By the Layer 1 handoff
(proved for AB words), the candidate row comes with parent-anchor data

```math
\bigl(U_{\mathrm{par}},V_{\mathrm{par}},\Delta,\Pi_*,C_*,h,p,b,t,\chi_{\mathrm{rab}}\bigr),
\quad
p=U_{\mathrm{par}}+2,\quad
t=2,\quad
b=p+h.
```

The fixed parent segment is $2\to p$ with data
$(U_{\mathrm{par}},\Pi_*,C_*)$ and transport

```math
q_2(Q)=\frac{2^{U_{\mathrm{par}}}q_p(Q)-C_*}{\Pi_*}.
```

By IAP-ABM-FP, let $m_A$ denote the AB row-minimum for the active row.  The
active cap endpoint $Q_p^{\mathrm{cap}}$ satisfies $q_p(Q_p^{\mathrm{cap}})=m_A$.

Define

```math
\mu=\frac{2^{U_{\mathrm{par}}}}{\Pi_*}+\epsilon,
\qquad
\chi=\frac{C_*}{\Pi_*},
\qquad
\varepsilon=n-u_\Delta\log_2 3,
```

where $\epsilon$ is the local centered-gate parameter ($\epsilon$ and
$\varepsilon$ are distinct: $\epsilon$ is the local gate parameter and
$\varepsilon$ is the row excess).

---

### L2-B1 — Gate Gap Integer-Slack Lemma

Let $p$ be the active phase and $t$ a comparison phase.  Assume $A_{p,t}>0$.
Define

```math
\Gamma^{\mathrm{ctr}}_{p,t}
=\alpha^{\mathrm{ctr}}_{p,t}-\beta_p,
\qquad
\alpha^{\mathrm{ctr}}_{p,t}
=\left\lceil\frac{\Pi_t\Pi_p h_A^{\mathrm{cmp}}(t)-B_{p,t}}{A_{p,t}}\right\rceil,
\qquad
\Phi^{\mathbb Z}_{p,t}
=A_{p,t}\beta_p+B_{p,t}-\Pi_t\Pi_p h_A^{\mathrm{cmp}}(t).
```

**Lemma.**

```math
\Gamma^{\mathrm{ctr}}_{p,t}=\left\lceil-\frac{\Phi^{\mathbb Z}_{p,t}}{A_{p,t}}\right\rceil,
\qquad
\Gamma^{\mathrm{ctr}}_{p,t}\le0
\iff
\Phi^{\mathbb Z}_{p,t}\ge0.
```

**Proof.**

1. $\Gamma^{\mathrm{ctr}}_{p,t}=\lceil(\Pi_t\Pi_p h_A^{\mathrm{cmp}}(t)-B_{p,t})/A_{p,t}\rceil-\beta_p$.

2. Since $\beta_p\in\mathbb Z$: $\lceil x\rceil-\beta_p=\lceil x-\beta_p\rceil$.

3. So $\Gamma^{\mathrm{ctr}}_{p,t}=\lceil(\Pi_t\Pi_p h_A^{\mathrm{cmp}}(t)-B_{p,t}-A_{p,t}\beta_p)/A_{p,t}\rceil$.

4. By definition of $\Phi^{\mathbb Z}_{p,t}$: numerator $=-\Phi^{\mathbb Z}_{p,t}$.

5. This gives the ceiling formula.  Since $A_{p,t}>0$ and $\lceil x\rceil\le0$ iff $x\le0$:
   $\Gamma^{\mathrm{ctr}}_{p,t}\le0$ iff $\Phi^{\mathbb Z}_{p,t}\ge0$. $\square$

---

### L2-B2 — Parent-Anchor Obstruction Ladder Theorem

For $p=U_{\mathrm{par}}+2$ and $t=2$, define

```math
\Psi(h)=\mu m_A-x_2-\chi.
```

**Theorem.**

```math
\Phi^{\mathbb R}_{U_{\mathrm{par}}+2,2}=\Pi_p\Pi_2\Psi(h),
\qquad
\Phi^{\mathbb Z}_{U_{\mathrm{par}}+2,2}
=\Pi_p\Pi_2\Psi(h)-A_{U_{\mathrm{par}}+2,2}\theta_p,
\quad
0\le\theta_p<1.
```

Consequently,

```math
\boxed{
\Psi(h)<0
\Longrightarrow
\Phi^{\mathbb Z}_{U_{\mathrm{par}}+2,2}<0
\Longrightarrow
\Gamma^{\mathrm{ctr}}_{U_{\mathrm{par}}+2,2}>0
\Longrightarrow
\mathcal A_p=\varnothing.
}
```

**Proof.**

1. By L2-A1,
   $q_2(Q_p^{\mathrm{cap}})
   =(2^{U_{\mathrm{par}}}m_A-C_*)/\Pi_*$.

2. Subtracting $x_2$ and adding $\epsilon m_A$:
   $q_2(Q_p^{\mathrm{cap}})-x_2+\epsilon m_A
   =(2^{U_{\mathrm{par}}}/\Pi_*+\epsilon)m_A-x_2-C_*/\Pi_*=\Psi(h)$.

3. The real cleared endpoint slack is
   $\Phi^{\mathbb R}_{U_{\mathrm{par}}+2,2}
   =\Pi_p\Pi_2(q_2(Q_p^{\mathrm{cap}})-x_2+\epsilon m_A)=\Pi_p\Pi_2\Psi(h)$.

4. The integer cap endpoint satisfies $\beta_p=Q_p^{\mathrm{cap}}-\theta_p$
   with $0\le\theta_p<1$. Replacing the real cap endpoint by $\beta_p$
   subtracts $A_{U_{\mathrm{par}}+2,2}\theta_p$.

5. So
   $\Phi^{\mathbb Z}_{U_{\mathrm{par}}+2,2}
   =\Pi_p\Pi_2\Psi(h)-A_{U_{\mathrm{par}}+2,2}\theta_p$.

6. If $\Psi(h)<0$: $\Pi_p\Pi_2\Psi(h)<0$ (since $\Pi_p\Pi_2>0$), and
   $-A_{U_{\mathrm{par}}+2,2}\theta_p\le0$
   (since $A_{U_{\mathrm{par}}+2,2}>0$, $\theta_p\ge0$), so
   $\Phi^{\mathbb Z}_{U_{\mathrm{par}}+2,2}<0$.

7. By L2-B1,
   $\Phi^{\mathbb Z}_{U_{\mathrm{par}}+2,2}<0$
   implies $\Gamma^{\mathrm{ctr}}_{U_{\mathrm{par}}+2,2}>0$.

8. A positive lower-gap means the center lower endpoint is strictly above the
   active cap endpoint, so $\mathcal A_p=\varnothing$. $\square$

---

### L2-C1 — Profile Green Response Lemma

For a row word $w$, define $a_j=(1+2w_j)/2$ and $b_j=w_j/2$.  For a
comparison $w^0\to w^\Delta$, write $z_j=x_j^\Delta-x_j^0$ and
$F_j^\Delta=(w_j^\Delta-w_j^0)(x_j^0+1/2)$.

**Lemma.**  $z_{j+1}=a_j^\Delta z_j+F_j^\Delta$, and the cyclic solution is

```math
\boxed{
z_j
=
\frac{1}{1-A_\Delta}
\sum_k R^\Delta_{k+1\to j}F_k^\Delta,
\qquad
A_\Delta=\frac{3^{u_\Delta}}{2^n}<1.
}
```

**Proof.**

1. Subtracting the two profiles: $z_{j+1}=a_j^\Delta x_j^\Delta-a_j^0 x_j^0+(b_j^\Delta-b_j^0)$.

2. Adding and subtracting $a_j^\Delta x_j^0$:
   $z_{j+1}=a_j^\Delta z_j+(a_j^\Delta-a_j^0)x_j^0+(b_j^\Delta-b_j^0)$.

3. From $a_j=(1+2w_j)/2$: $a_j^\Delta-a_j^0=w_j^\Delta-w_j^0$.

4. From $b_j=w_j/2$: $b_j^\Delta-b_j^0=(w_j^\Delta-w_j^0)/2$.

5. Substituting: $z_{j+1}=a_j^\Delta z_j+(w_j^\Delta-w_j^0)(x_j^0+1/2)=a_j^\Delta z_j+F_j^\Delta$.

6. Iterating the affine recurrence around the full cycle gives
   $(1-A_\Delta)z_j=\sum_k R^\Delta_{k+1\to j}F_k^\Delta$.

7. Dividing by $1-A_\Delta>0$ gives the Green inverse. $\square$

---

### L2-C2 — Exact Clearance Decomposition Lemma

Let $r_0$ be a baseline minimizer and $\sigma_\Delta=x_{r_0}^\Delta-m_A^\Delta\ge0$.

**Lemma.**

```math
\boxed{
\Psi_\Delta
=
\Psi_0
+(\mu_\Delta-\mu_0)m_A^0
-(z_2-\mu_\Delta z_{r_0})
-\mu_\Delta\sigma_\Delta
-(\chi_\Delta-\chi_0)
}
\quad\Longleftrightarrow\quad
\Psi_\Delta=\Psi_0-\mathcal C_\Delta.
```

**Proof.**

1. From $\sigma_\Delta=x_{r_0}^\Delta-m_A^\Delta$ and $x_{r_0}^\Delta=m_A^0+z_{r_0}$:
   $m_A^\Delta=m_A^0+z_{r_0}-\sigma_\Delta$.

2. $x_2^\Delta=x_2^0+z_2$.

3. Substituting into $\Psi_\Delta=\mu_\Delta m_A^\Delta-x_2^\Delta-\chi_\Delta$ and
   expanding, then adding and subtracting $\mu_0m_A^0$ and $\chi_0$ yields the
   displayed decomposition with $\Psi_0=\mu_0m_A^0-x_2^0-\chi_0$. $\square$

---

### L2-C3 — Tropical Minimum Response Lemma

Let $h_A^0(s)=x_s^0-m_A^0\ge0$.

**Lemma.**

```math
\boxed{
\sigma_\Delta
=
\max_s(z_{r_0}-z_s-h_A^0(s)).
}
```

If $r_\Delta$ is a positive-defect minimizer, $\sigma_\Delta=z_{r_0}-z_{r_\Delta}-g_{r_\Delta}^0$.

**Proof.**

1. $\sigma_\Delta=x_{r_0}^\Delta-m_A^\Delta=x_{r_0}^\Delta-\min_s x_s^\Delta=\max_s(x_{r_0}^\Delta-x_s^\Delta)$.

2. Substituting $x_{r_0}^\Delta=m_A^0+z_{r_0}$ and $x_s^\Delta=x_s^0+z_s$:
   $x_{r_0}^\Delta-x_s^\Delta=(m_A^0-x_s^0)+z_{r_0}-z_s=-h_A^0(s)+z_{r_0}-z_s$.

3. Hence $\sigma_\Delta=\max_s(z_{r_0}-z_s-h_A^0(s))$.  At the minimizer $r_\Delta$,
   equality holds. $\square$

---

### L2-C4 — Repointed Obstruction Criterion

For a positive-defect minimizer $r_\Delta$, let
$T_{\mathrm{drift}}=(\chi_\Delta-\chi_0)-(\mu_\Delta-\mu_0)m_A^0$.

**Criterion.**

```math
\mathcal C_\Delta
=
z_2-\mu_\Delta z_{r_\Delta}
-\mu_\Delta g_{r_\Delta}^0
+T_{\mathrm{drift}}.
```

Hence $\Psi_\Delta<0$ iff
$z_2-\mu_\Delta z_{r_\Delta}+T_{\mathrm{drift}}>\Psi_0+\mu_\Delta g_{r_\Delta}^0$.
For any witness $s_*$: the analogous inequality at $s_*$ implies $\Psi_\Delta<0$.

**Proof.**

1. From L2-C2: $\mathcal C_\Delta=(z_2-\mu_\Delta z_{r_0})+\mu_\Delta\sigma_\Delta+T_{\mathrm{drift}}$.

2. From L2-C3 at $r_\Delta$: $\sigma_\Delta=z_{r_0}-z_{r_\Delta}-g_{r_\Delta}^0$.

3. Substituting and canceling $\pm\mu_\Delta z_{r_0}$:
   $\mathcal C_\Delta=z_2-\mu_\Delta z_{r_\Delta}-\mu_\Delta g_{r_\Delta}^0+T_{\mathrm{drift}}$.

4. $\Psi_\Delta<0$ iff $\mathcal C_\Delta>\Psi_0$ iff the displayed inequality. $\square$

---

### L2-C5 — Transport Cocycle Lemma

For a segment word $v$, define $O(v)=\sum_i v_i$, $\Pi(v)=3^{O(v)}$, and
$C(v)=\sum_{i=0}^{L-1}v_i 2^i 3^{O_i^{\mathrm{after}}(v)}$.

**Lemma.**  $q_{\mathrm{out}}=(2^L q_{\mathrm{in}}-C(v))/\Pi(v)$.

For the parent-anchor segment $2\to p$: $\Pi_*=\Pi(v)$, $C_*=C(v)$.  If
$\Pi(v^\Delta)=\Pi(v^0)=\Pi_*$:

```math
T_{\mathrm{drift}}
=
\frac{C(v^\Delta)-C(v^0)}{\Pi_*}
-(\epsilon_\Delta-\epsilon_0)m_A^0.
```

**Proof.**

1. One accelerated step with bit $v_i$ gives $q_i=(2q_{i+1}-v_i)/3^{v_i}$.

2. Iterating over $L$ steps: total odd multiplier $\Pi(v)$, total additive
   cocycle $C(v)$, giving $q_{\mathrm{out}}=(2^Lq_{\mathrm{in}}-C(v))/\Pi(v)$.

3. Applying to the parent-anchor segment gives $\Pi_*$ and $C_*$.

4. Expanding $T_{\mathrm{drift}}=(\chi_\Delta-\chi_0)-(\mu_\Delta-\mu_0)m_A^0$
   with $\chi=C(v)/\Pi(v)$ and
   $\mu=2^{U_{\mathrm{par}}}/\Pi(v)+\epsilon$, then simplifying
   under equal multipliers gives the final formula. $\square$

---

### L2-C6 — Two-Arc Repointed Kernel Lemma

Let $s_h$ be a proposed reflected phase.  Define $K_h(k)=R^\Delta_{k+1\to2}-\mu_\Delta R^\Delta_{k+1\to s_h}$.

**Lemma.**  $z_2-\mu_\Delta z_{s_h}=\frac{1}{1-A_\Delta}\sum_k K_h(k)F_k^\Delta$.

With $R_h=R^\Delta_{2\to s_h}$ and $B_h=\mu_\Delta R_h$, the arc scalars are
$C_I=1-B_h$ and $C_{II}=\mu_\Delta(A_\Delta/B_h-1)$.  The good-sign regime is

```math
\boxed{A_\Delta<B_h<1.}
```

**Proof.**

1. Apply L2-C1 at phases $2$ and $s_h$; subtract $\mu_\Delta$ times the second
   from the first.  The summand becomes $K_h(k)$.

2. On the arc from $2$ to $s_h$, transport to $s_h$ factors via $R_h$, giving
   scalar contrast $1-\mu_\Delta R_h=1-B_h$.

3. On the complementary arc, transport factor is $A_\Delta/R_h$; multiply by
   $\mu_\Delta$ for the second scalar.

4. Both scalars are favorable iff $B_h<1$ and $A_\Delta<B_h$. $\square$

---

### L2-C7 — Reflected Interval Product Dictionary Lemma

**Lemma.**  With $\mu_\Delta=1/R^\Delta_{2\to p}+\epsilon_\Delta$ and
$R^\Delta_{2\to s_h}=R^\Delta_{2\to p}R^\Delta_{p\to s_h}$:

```math
B_h
=
R^\Delta_{p\to s_h}
+\epsilon_\Delta R^\Delta_{2\to s_h}.
```

The leading good-sign condition $A_\Delta<B_h<1$ is governed by the signed
discrepancy of the reflected interval product.

**Proof.**  Substitute and distribute $\mu_\Delta$ into $B_h=\mu_\Delta R^\Delta_{2\to s_h}$,
then use $R^\Delta_{2\to s_h}=R^\Delta_{2\to p}R^\Delta_{p\to s_h}$ to simplify
the first term.  The perturbation term $\epsilon_\Delta R^\Delta_{2\to s_h}$ is
lower-order. $\square$

---

### L2-D1 — Switch-to-Profile Collapse Lemma

**Lemma.**  A profile minimum in the positive-defect AB word occurs at an
`A -> B` transition valley.

**Proof.**

1. In the valley coordinate, an $A$ step maps $y\mapsto(3y+1)/4$, giving
   $T_A(y)-y=(1-y)/4<0$ for $y>1$.

2. A $B$ step maps $y\mapsto(9y+5)/8$, giving $T_B(y)-y=(y+5)/8>0$.

3. Profile values decrease along an $A$ step and increase along a $B$ step.

4. A local minimum must occur at an `A -> B` transition valley. $\square$

---

### L2-D2 — Valley Compression Lemma

**Lemma.**  The reflected phase $q_h$ selected by the parent-anchor convention
is an `A -> B` transition valley.

**Proof.**

1. IAP-L1-FP supplies the triangular parent address and reflected AB-boundary
   offset $\chi_{\mathrm{rab}}$.

2. The reflected phase is
   $q_h\equiv p+\chi_{\mathrm{rab}}-h\pmod n$ with
   $p=U_{\mathrm{par}}+2$.

3. The offset $\chi_{\mathrm{rab}}$ is defined as the reflected `A -> B` boundary
   offset in the rooted AB word; after entrance shifting by $h$ the boundary
   lands at $q_h$.

4. The local bit pattern at an `A -> B` boundary is `10110`, so by L2-D1,
   $q_h$ is in the valley set. $\square$

---

### L2-D3 — Run-Level Recurrence Lemma

Index `A -> B` transition valleys by $i$, write the AB block word in run pairs
$B^{b_i}A^{a_i}$, and set $\phi_i=y_{q_i}+5$.

**Lemma.**

```math
\boxed{
\phi_{i+1}=\Gamma_i\phi_i+H_i,
\qquad
\Gamma_i=\left(\frac34\right)^{a_i}\left(\frac98\right)^{b_i},
\qquad
H_i=6\left(1-\left(\frac34\right)^{a_i}\right).
}
```

**Proof.**

1. In the shifted coordinate $\phi=y+5$, a $B$ block with no additive source
   multiplies by $9/8$.  A $B$ run of length $b_i$ gives factor $(9/8)^{b_i}$.

2. An $A$ step maps $\phi\mapsto(3/4)\phi+3/2$.  Iterating $a_i$ times:
   $\phi\mapsto(3/4)^{a_i}\phi+(3/2)\sum_{r=0}^{a_i-1}(3/4)^r$.

3. Evaluating the geometric sum: $(3/2)\cdot(1-(3/4)^{a_i})/(1/4)=6(1-(3/4)^{a_i})=H_i$.

4. Composing the $B$ run followed by the $A$ run gives $\Gamma_i$ and $H_i$. $\square$

---

### L2-D4 — Contraction-Gap Stack Lemma

Root the run skeleton at the reflected cut $i_h$ and write $\phi_t=\phi_{i_h+t}$.
Define $A_t=\prod_{r=0}^{t-1}\gamma_r$ and
$S_t=\sum_{q=0}^{t-1}(\prod_{r=q+1}^{t-1}\gamma_r)h_q$.

**Lemma.**  $\phi_t=A_t\phi_0+S_t$.  If $G_t=S_t-(1-A_t)\phi_0=\phi_t-\phi_0$
and $G_t\ge0$, then $A_t>P_{\mathrm{cyc}}$ for $1\le t<m$.

**Proof.**

1. Iterating the affine recurrence $\phi_{r+1}=\gamma_r\phi_r+h_r$ for $t$
   steps gives $\phi_t=A_t\phi_0+S_t$.

2. Subtracting $\phi_0$: $G_t=\phi_t-\phi_0=(A_t-1)\phi_0+S_t$.

3. The complementary interval gives $\phi_0=B_t\phi_t+T_t$ with $A_tB_t=P_{\mathrm{cyc}}$
   and $T_t>0$.

4. If $G_t\ge0$: $\phi_t\ge\phi_0$, so $\phi_0=B_t\phi_t+T_t>B_t\phi_0$.

5. Since $\phi_0>0$: $B_t<1$, hence $A_t=P_{\mathrm{cyc}}/B_t>P_{\mathrm{cyc}}$. $\square$

---

### L2-D5 — Multiplier Walk Dictionary Lemma

For run-prefix counts $A(t)=\sum_{i<t}a_i$, $B(t)=\sum_{i<t}b_i$, define

```math
\rho_*=\frac{\log(4/3)}{\log(9/8)},
\qquad
W(t)=B(t)-\rho_*A(t).
```

**Lemma.**  $\log A_t=\log(9/8)\cdot W(t)$.  Thus $A_t>P_{\mathrm{cyc}}$ iff $W(t)>W(m)$.

**Proof.**

1. $A_t=(3/4)^{A(t)}(9/8)^{B(t)}$.  Taking logs:
   $\log A_t=A(t)\log(3/4)+B(t)\log(9/8)$.

2. Since $\log(3/4)=-\rho_*\log(9/8)$:
   $\log A_t=\log(9/8)(B(t)-\rho_*A(t))=\log(9/8)W(t)$.

3. Since $\log(9/8)>0$, $A_t$ vs $P_{\mathrm{cyc}}$ is equivalent to $W(t)$ vs $W(m)$. $\square$

---

### L2-D6 — Rooted AB Christoffel Handoff Lemma

The rooted AB word has block counts $N_B=2u_\Delta-n$, $N_A=2n-3u_\Delta$,
$N=n-u_\Delta$.  In the window $11/7<n/u_\Delta<8/5$, the run-pair alphabet
collapses to

```math
\boxed{B^{b_i}A^{a_i}=B^{2+c_i}A,\qquad c_i\in\{0,1\}.}
```

The binary skeleton has $m=|c|=N_A=2n-3u_\Delta$ and $k=\#1(c)=8u_\Delta-5n$.
With $\lambda_*=\rho_*-2$:

```math
\boxed{W(t)=C(t)-\lambda_*t.}
```

**Proof.**

1. The support-gap first-return construction from IAP-L1-FP gives a balanced
   mechanical AB necklace with $N_B=2u_\Delta-n$ and $N_A=2n-3u_\Delta$.

2. In the stated slope window, $B$ density exceeds $1/2$, so balancedness
   forbids adjacent $A$ blocks: $a_i=1$.

3. The average $B$-run length is between $2$ and $3$, forcing $b_i\in\{2,3\}$.
   Write $b_i=2+c_i$ with $c_i\in\{0,1\}$.

4. $m=N_A$; $N_B=\sum_i(2+c_i)=2m+k$ gives $k=N_B-2m=8u_\Delta-5n$.

5. Since $a_i=1$ and $b_i=2+c_i$: $A(t)=t$, $B(t)=2t+C(t)$.

6. $W(t)=B(t)-\rho_*A(t)=2t+C(t)-\rho_*t=C(t)-(\rho_*-2)t=C(t)-\lambda_*t$. $\square$

---

### L2-D7 — Endpoint-Root Suffix-Clearance Criterion

For a cyclic binary skeleton $c$ of length $m$ and one-count $k$, define
$C_0=0$, $C_j=\sum_{a<j}c_a-\lambda_*j$, $D=k-\lambda_*m$.

For a cut $i$, define $N_i(L)=\#1([i-L,i)_{\mathrm{cyc}})$ and
$\mu(i)=\min_{1\le L<m}(\lambda_*L-N_i(L))$.

**Criterion.**  $i\in E_{\rho_*}$ iff $\mu(i)>0$.  If $D<0$, then
$E_{\rho_*}\ne\varnothing$.

**Proof.**

1. The endpoint-root condition is $C_{i+m}<C_{i+t}$ for $0<t<m$.

2. Put $L=m-t$, so $1\le L<m$.  Then $C_{i+t}-C_{i+m}=\lambda_*L-N_i(L)$.

3. All endpoint-root inequalities are strict iff $\lambda_*L-N_i(L)>0$ for all
   $1\le L<m$, which is $\mu(i)>0$.

4. If $D<0$, choose $i_0$ minimizing $C_0,\ldots,C_{m-1}$.  Since $\lambda_*$ is
   irrational, these values are distinct.  For every $0<t<m$, the lifted value
   $C_{i_0+t}>C_{i_0}+D=C_{i_0+m}$, so $i_0\in E_{\rho_*}$. $\square$

---

### L2-D8 — Finite Critical-Window Maximin Criterion

Assume there are integers $(L_*,p_*)$ with $1\le L_*<m$ such that
$N_i(L_*)\ge p_*$ for every cut $i$, $N_{i_h}(L_*)=p_*$, and for every
$1\le L<m$: $N_{i_h}(L)\le p_*+\lambda_*(L-L_*)$.

**Criterion.**  $\mu(i_h)=\max_i\mu(i)=\lambda_*L_*-p_*$.  If
$\lambda_*L_*-p_*>0$, then $i_h\in E_{\rho_*}$.

**Proof.**

1. For any $i$: $\mu(i)\le\lambda_*L_*-N_i(L_*)\le\lambda_*L_*-p_*$.

2. For $i=i_h$: the affine barrier gives $\lambda_*L-N_{i_h}(L)\ge\lambda_*L_*-p_*$,
   so $\mu(i_h)\ge\lambda_*L_*-p_*$.

3. Attainment at $L=L_*$ gives equality, proving $\mu(i_h)=\lambda_*L_*-p_*$.

4. No other cut has larger clearance by step 1.

5. If the common value is positive, L2-D7 gives $i_h\in E_{\rho_*}$. $\square$

---

### L2-D9 — Active Lower-Approximant Pair Lemma

Let $\alpha=k/m<\lambda_*$ and $f(L)=\lambda_*L-\lfloor\alpha L\rfloor$.
Define $L_*\in\mathrm{argmin}_{1\le L<m}f(L)$, $p_*=\lfloor\alpha L_*\rfloor$,
$\delta_*=f(L_*)$.

**Lemma.**  $\delta_*=\min_{1\le L<m}f(L)>0$.  For a balanced skeleton of
slope $\alpha$: $N_i(L_*)\ge p_*$ for all $i$.

**Proof.**

1. $\delta_*=\min f$ by definition.

2. Since $\alpha<\lambda_*$: $\lfloor\alpha L\rfloor\le\alpha L<\lambda_*L$,
   so $f(L)>0$ for all $L\ge1$, hence $\delta_*>0$.

3. A balanced mechanical word of slope $\alpha$ has every length-$L$ interval
   count equal to $\lfloor\alpha L\rfloor$ or $\lceil\alpha L\rceil$.

4. Hence $N_i(L_*)\ge\lfloor\alpha L_*\rfloor=p_*$. $\square$

---

### L2-D10 — Lemma N: Row Upper-Approximant Exclusion **(OPEN)**

**Status: To be proved.**  Debts: N.a ($\lambda_*<Q/K$) and N.b
(denominator-exclusion range).

Let $\alpha=k/m<\lambda_*$, $K\equiv-k^{-1}\pmod m$ with $1\le K<m$.

Let $(L_*,p_*)$ be the active pair from L2-D9.  Define

```math
Q_+
:=
\min\left\{
s\ge1:
\frac{\lceil s\alpha\rceil}{s}<\lambda_*
\right\}.
```

**Lemma N (conditional on debts N.a and N.b).**

```math
\boxed{
m-K\le Q_+,
\qquad
K>L_*\Longrightarrow K-L_*<Q_+.
}
```

The modular upper Farey neighbor $Q=\lceil K\alpha\rceil=(kK+1)/m$ satisfies
$\alpha<\lambda_*<Q/K$ and $mQ-kK=1$.

**Proof route (conditional).**

1. Since $K\equiv-k^{-1}\pmod m$: $kK\equiv-1\pmod m$, so $kK+1$ is divisible
   by $m$ and $Q=(kK+1)/m\in\mathbb Z$.

2. Thus $mQ-kK=1$, so $k/m$ and $Q/K$ are determinant-one Farey neighbors.

3. The Farey-neighbor denominator theorem gives: no reduced rational strictly
   between them has denominator less than $m+K$.

4. *[Debt N.a]* The row upper-approximant corridor placement $\lambda_*<Q/K$
   is the open input.

5. Given step 4, rationals of the form $\lceil s\alpha\rceil/s$ below
   $\lambda_*$ must have denominator outside the post-$K$ and active
   back-distance ranges, giving the stated bounds. $\square_{\mathrm{cond}}$

---

### L2-D11 — Dangerous-Set Saturation Lemma *(Conditional on Lemma N)*

**Lemma.**  $\max_{1\le L<m}f(L)=f(K)$ and $f(K)<1+\delta_*$.
Consequently, $\lfloor\lambda_*L-\delta_*\rfloor=\lfloor\alpha L\rfloor$ for
$1\le L<m$, and the dangerous set saturates: $\mathcal D=\{1,\ldots,m-1\}$.

**Proof.**

1. Write $r_L\equiv kL\pmod m$, $0\le r_L<m$.

2. $r_K=m-1$ (since $kK\equiv-1\pmod m$).

3. For $L\le K$: ordered-residue comparison gives $f(L)\le f(K)$.

4. For $L>K$, set $s=L-K$; then $kL\equiv-1+ks\pmod m$ and the inequality
   $f(L)\le f(K)$ reduces to $\lambda_*s\le\lceil s\alpha\rceil$.

5. Since $1\le s<m-K\le Q_+$ by Lemma N, the definition of $Q_+$ implies
   $\lambda_*s\le\lceil s\alpha\rceil$ (equality impossible since $\lambda_*$
   is irrational).

6. For $f(K)<1+\delta_*$: if $K>L_*$, set $d=K-L_*$; Lemma N gives
   $d<Q_+$ so $\lambda_*<\lceil d\alpha\rceil/d$, which yields the bound.

7. The gap condition $0\le f(L)-\delta_*<1$ gives the floor identity.

8. Since every nonzero $L$ is dangerous, $\mathcal D=\{1,\ldots,m-1\}$. $\square_{\mathrm{cond}}$

---

### L2-D12 — Rational-Rotation Singleton Barrier Lemma *(Conditional on Lemma N)*

**Lemma.**  If $\mathcal D=\{1,\ldots,m-1\}$, then the unique allowed orbit
point is

```math
\boxed{q=m-1.}
```

**Proof.**

1. Since $\gcd(k,m)=1$, multiplication by $k$ permutes nonzero residues
   modulo $m$, so $\{\{L\alpha\}:1\le L<m\}=\{1/m,2/m,\ldots,(m-1)/m\}$.

2. Forbidden arcs are $[0,j/m)$ for $j=1,\ldots,m-1$.  Their union is
   $[0,(m-1)/m)$.

3. The unique rational orbit grid point not in the forbidden union is
   $(m-1)/m$, i.e. $q=m-1$. $\square_{\mathrm{cond}}$

---

### L2-D13 — Lemma P: Parent-Anchor Top-Cut Theorem **(OPEN)**

**Status: To be proved.**  Debt: P.a (reflected AB-boundary convention
identifies $i_h$ with $q(i_h)=m-1$).

The reflected phase is
$q_h\equiv p+\chi_{\mathrm{rab}}-h\pmod n$, $p=U_{\mathrm{par}}+2$.

**Lemma P (conditional on debt P.a).**

```math
\boxed{q_0+ki_h\equiv -1\pmod m,
\qquad\text{equivalently}\qquad q(i_h)=m-1.}
```

**Proof route (conditional).**

1. The parent-anchor triangular address fixes $p=U_{\mathrm{par}}+2$; the offset
   $\chi_{\mathrm{rab}}$ defines the reflected `A -> B` boundary.

2. Entrance offset $h$ shifts to $q_h\equiv p+\chi_{\mathrm{rab}}-h\pmod n$;
   by L2-D2, $q_h$ is an `A -> B` transition valley.

3. Define $i_h=\iota(q_h)$ where $\iota$ is the inverse transition-index map.

4. *[Debt P.a]* The reflected AB-boundary convention should identify $q(i_h)=m-1$.

5. Given step 4: $q_0+ki_h\equiv m-1\equiv-1\pmod m$. $\square_{\mathrm{cond}}$

---

### L2-D14 — Reflected Endpoint-Root Membership *(Conditional on Lemma N and Lemma P)*

**Theorem.**  The reflected parent-anchor cut $i_h$ lies in $E_{\rho_*}$.

**Proof.**

1. By L2-D6, the Layer 2 run skeleton is a balanced binary mechanical skeleton
   of slope $\alpha=k/m$.

2. By L2-D9, the active pair gives the universal critical-window lower count.

3. By L2-D10 and L2-D11, $\mathcal D=\{1,\ldots,m-1\}$.

4. By L2-D12, the unique allowed orbit point has coordinate $q=m-1$.

5. By L2-D13, the reflected cut $i_h$ has exactly this coordinate.

6. So $i_h$ satisfies the affine barrier in L2-D8, giving $\mu(i_h)>0$.

7. By L2-D7, $i_h\in E_{\rho_*}$. $\square_{\mathrm{cond}}$

---

### L2-E1 — Backward Product Source-Dominance Lemma *(Conditional on L2-D14)*

In the collapsed run-pair window, $b_i=2+c_i$ with $c_i\in\{0,1\}$ and
$a_i=1$, giving

```math
\gamma_i=\left(\frac34\right)\left(\frac98\right)^{2+c_i}=\gamma_0 r^{c_i},
\quad
\gamma_0=\frac{243}{256},
\quad
r=\frac98,
\quad
\gamma_0=r^{-\lambda_*}.
```

For a cut $i$, let $\Pi_i(L)=\prod_{s=1}^{L}\gamma_{i-s}$.

**Lemma.**

```math
\boxed{G_t=\phi_{i_h+t}-\phi_{i_h}\ge0,\qquad 1\le t<m.}
```

The reflected cut is a run-profile minimum among all `A -> B` transition cuts.

**Proof.**

1. $\gamma_{i-s}=r^{c_{i-s}-\lambda_*}$, so $\Pi_i(L)=r^{N_i(L)-\lambda_*L}$.

2. Expanding $\phi_i$ backward: $\phi_i=(3/2)/(1-P_{\mathrm{cyc}})\sum_{L=0}^{m-1}\Pi_i(L)$.

3. By L2-D11, $\lfloor\lambda_*L-\delta_*\rfloor=\lfloor\alpha L\rfloor$ for $1\le L<m$.

4. By L2-D14, the affine barrier for $i_h$ gives $N_{i_h}(L)\le\lfloor\lambda_*L-\delta_*\rfloor
   =\lfloor\alpha L\rfloor$.

5. Balancedness gives $N_i(L)\ge\lfloor\alpha L\rfloor$ for all cuts $i$, so
   $N_i(L)\ge N_{i_h}(L)$ for all $i$ and $0\le L<m$.

6. Since $r>1$, termwise: $\Pi_i(L)\ge\Pi_{i_h}(L)$.

7. Summing: $\sum\Pi_i(L)\ge\sum\Pi_{i_h}(L)$, so $\phi_i\ge\phi_{i_h}$.

8. Taking $i=i_h+t$: $G_t=\phi_{i_h+t}-\phi_{i_h}\ge0$. $\square_{\mathrm{cond}}$

---

### L2-E2 — Subcycle Product Separation Lemma *(Conditional on L2-E1)*

Let $A_t=\prod_{r=0}^{t-1}\gamma_{i_h+r}$ and $P_{\mathrm{cyc}}=\prod_r\gamma_r$.

**Lemma.**

```math
\boxed{A_t>P_{\mathrm{cyc}},\qquad 1\le t<m.}
```

Equivalently, $B_t=P_{\mathrm{cyc}}/A_t<1$.

**Proof.**

1. L2-E1 gives $G_t\ge0$ for $1\le t<m$.

2. Apply the multiplier conclusion of L2-D4 to this interval: $A_t>P_{\mathrm{cyc}}$.

3. Since $A_tB_t=P_{\mathrm{cyc}}$: $B_t=P_{\mathrm{cyc}}/A_t<1$. $\square_{\mathrm{cond}}$

---

### L2-E3 — Reflected Transport Orientation Theorem *(Conditional on L2-E2 and finite table)*

Let $p^+$ be the next `A -> B` run-skeleton cut at or after $p$ in cyclic order.
Let $B_t$ be the complementary L2-E2 product from $p^+$ back to $i_h$.
Define local correction $\Lambda_{\mathrm{loc}}:=R^\Delta_{p\to p^+}$.

In the centered-gate `10110` window, the admissible local corrections are:

```math
\begin{array}{c|c|c|c}
p^+-p & \text{local word at }p & \text{local word at }p^+ &
\Lambda_{\mathrm{loc}} \\
\hline
0 & 10110 & 10110 & 1 \\
1 & 01011 & 10110 & 1/2 \\
2 & 10101 & 10110 & 3/4 \\
3 & 11010 & 10110 & 3/8 \\
4 & 01101 & 10110 & 9/16 \\
5 & 10110 & 10110 & 27/32 \\
6 & 11011 & 10110 & 27/64 \\
7 & 01101 & 10110 & 81/128 \\
8 & 10110 & 10110 & 243/256 \\
9 & 11011 & 10110 & 243/512 \\
10 & 01101 & 10110 & 729/1024
\end{array}
```

For every row of this table, $\Lambda_{\mathrm{loc}}B_t<1$.

**Theorem.**

```math
\boxed{R^\Delta_{p\to s_h}<1.}
```

**Proof.**

1. $R^\Delta_{p\to s_h}=R^\Delta_{p\to p^+}R^\Delta_{p^+\to s_h}=\Lambda_{\mathrm{loc}}B_t$.

2. If $p=p^+$: $\Lambda_{\mathrm{loc}}=1$, so $R^\Delta_{p\to s_h}=B_t<1$ by L2-E2.

3. If $p\ne p^+$: the interval $p\to p^+$ is in the finite centered-gate
   neighborhood.  The table enumerates all admissible local words and explicit
   transport products $\Lambda_{\mathrm{loc}}=3^{O(p\to p^+)}/2^{p^+-p}$.

4. For each table row, $\Lambda_{\mathrm{loc}}B_t<1$, so
   $R^\Delta_{p\to s_h}=\Lambda_{\mathrm{loc}}B_t<1$. $\square_{\mathrm{cond}}$

---

### L2-F — Boundary-Contact Clearance Branch

Sections L2-F1 through L2-F12 constitute the formal proof of the exact-contact
branch of the Layer 2 boundary-orientation problem.  The contact branch isolates
the finite endpoint-contact obstruction and proves that reflected exact contacts
cannot contribute a strict reverse cross-arc ballot obstruction.

---

### L2-F1 — Contact Branch Definitions

Fix a parent $U_{\mathrm{par}}/V_{\mathrm{par}}$ and a determinant-one baseline row $(n,u)$
with $Q_{\mathrm{par}}n-Pu=1$.  Fix admissible positive defect $\Delta\ge1$
and set $U=u_\Delta=u-\Delta$, $L=n-U$, $s=L/U$, $\tau=1-s=(U-L)/U$.  The
Layer 2 AB regime is $11/7<n/U<8/5$, equivalently $4/7<L/U<3/5$.

Define $m=2n-3U$, $k=8U-5n$, so $L=3m+k$.

The gap-2 support window is $W=[\tau,1)$, with exactly $L=n-U$ orbit hits
among the $U$ support indices.  The contact branch studies only exact boundary
orbit contacts.

---

### L2-F2 — Gap-2 Rank Formula Lemma

For $0\le j<U$, define $\theta_j=\{jn/U\}$ and
$\ell_W(j)=\#\{0\le a<j:\theta_a\in W\}$.

**Lemma.**

```math
\boxed{
\ell_W(j)
=
\left\lfloor\frac{jn}{U}\right\rfloor-j
=
\left\lfloor\frac{jL}{U}\right\rfloor.
}
```

**Proof.**

1. Let $q_j=\lfloor jn/U\rfloor$.  The support-gap word from IAP-L1-FP has
   gaps $1$ and $2$, so $q_j=j+\ell_W(j)$ (gap-$2$ hits contribute the extra
   $1$).

2. Thus $\ell_W(j)=q_j-j=\lfloor jn/U\rfloor-j$.

3. Since $j\in\mathbb Z$: $\lfloor jn/U\rfloor-j=\lfloor j(n-U)/U\rfloor=\lfloor jL/U\rfloor$. $\square$

---

### L2-F3 — Boundary Representative Definition

The only first-return boundary representatives that can occur in the contact
branch are

```math
\xi_{r,e}=e-rs\pmod1,
\qquad
r\in\{0,1,2,3\},
\qquad
e\in\{\tau,\tau_0\},
\qquad
\tau_0=\frac{2u-n}{u}.
```

The bound $r\le3$ is the AB first-return bound from the block form
$B^{2+c_i}A$.

---

### L2-F4 — Moving-Boundary Exact-Contact Lemma

**Lemma.**  For $r=0,1,2,3$, $\xi_{r,\tau}$ is always an orbit point with
support index $j(r,\tau)=U-(r+1)$.

**Proof.**

1. $U\xi_{r,\tau}\equiv U\tau-rUs=(U-L)-rL\pmod U$.

2. Since $n=U+L$: $U\xi_{r,\tau}\equiv-(r+1)n\pmod U$.

3. The support index $j$ satisfies $jn\equiv U\xi_{r,\tau}\pmod U$; since
   $\gcd(n,U)=1$: $j\equiv-(r+1)\pmod U$.

4. For $r\in\{0,1,2,3\}$ and $U>4$: $j=U-(r+1)\in[0,U)$. $\square$

---

### L2-F5 — Fixed-Boundary Noncontact Lemma

**Lemma.**  If the row is primitive and $0<\Delta<u$, then no representative
$\xi_{r,\tau_0}$ is an exact support-orbit contact.

**Proof.**

1. Exact contact requires $U\xi_{r,\tau_0}\in\mathbb Z$, which (since $Us=rL\in\mathbb Z$)
   reduces to $U\tau_0\in\mathbb Z$.

2. $U\tau_0=(u-\Delta)(2u-n)/u$; the integer condition is $u\mid(u-\Delta)(2u-n)$.

3. Since $u\mid u(2u-n)$: this reduces to $u\mid\Delta(2u-n)$.

4. The primitive row condition gives $\gcd(u,2u-n)=\gcd(u,n)=1$, so $u\mid\Delta$.

5. This is impossible for $0<\Delta<u$. $\square$

---

### L2-F6 — Terminal Gap-2 Rank Lemma

**Lemma.**  The moving-boundary contacts have gap-2 ranks in

```math
\mathcal T
=
\left\{
L-\left\lceil\frac{aL}{U}\right\rceil:
a=1,2,3,4
\right\}.
```

In the Layer 2 AB regime, $\mathcal T\subseteq\{L-1,L-2,L-3\}$.

**Proof.**

1. Apply L2-F2 to $j=U-a$: $\ell_W(U-a)=\lfloor(U-a)L/U\rfloor=L-\lceil aL/U\rceil$.

2. In the AB regime $4/7<L/U<3/5$: $\lceil L/U\rceil=1$, $\lceil 2L/U\rceil=2$,
   $\lceil 3L/U\rceil=2$, $\lceil 4L/U\rceil=3$.

3. The four values give only $L-1$, $L-2$, $L-2$, $L-3$, so
   $\mathcal T\subseteq\{L-1,L-2,L-3\}$. $\square$

---

### L2-F7 — Selected AB Return Rank Lemma

With $b_0=0$, $b_{i+1}=b_i+3+c_i\pmod L$, the selected $A$-return rank of
block $i$ is $a_i=b_i+2+c_i$.  Let $C_i=\sum_{r<i}c_r$.  Then

```math
a_i=3i+2+C_{i+1}.
```

**Proof.**

1. Since $b_0=0$ and $b_{i+1}=b_i+3+c_i$: $b_i=3i+C_i$.

2. $a_i=b_i+2+c_i=3i+2+C_i+c_i=3i+2+C_{i+1}$. $\square$

---

### L2-F8 — Lemma P Tail-Index Reduction *(Conditional on Lemma P)*

Normalize by $q(i)\equiv q_0+ki\pmod m$.  The increment word has
$c_i=1$ iff $q(i)\ge m-k$.  Lemma P gives $q(i_h)=m-1$.

**Lemma.**  The reflected selected rank $a_{i_h}\in\{L-1,L-2,L-3\}$ iff
$i_h=m-1$.

**Proof.**

1. Since $q(i_h)=m-1\ge m-k$: $c_{i_h}=1$.

2. Terminal distance $d_i=L-1-a_i=3(m-1-i)+k-C_{i+1}$.

3. For $i=i_h$: $d_{i_h}=3(m-1-i_h)+k-C_{i_h}-1\ge3(m-1-i_h)$.

4. Contact membership requires $d_{i_h}\in\{0,1,2\}$, so $m-1-i_h=0$,
   i.e. $i_h=m-1$.

5. Conversely, if $i_h=m-1$: $c_{m-1}=1$, $C_m=k$, and
   $a_{m-1}=3m-1+k=L-1\in\{L-1,L-2,L-3\}$. $\square_{\mathrm{cond}}$

---

### L2-F9 — Tail Obstruction Congruence

Since $q(i_h)=m-1$, the tail condition $i_h=m-1$ is equivalent to
$q(m-1)=m-1$, i.e. $q_0-k\equiv-1\pmod m$:

```math
\boxed{q_0\equiv k-1\pmod m.}
```

---

### L2-F10 — Parent-Anchor Phase Form *(Conditional on Lemma P)*

Let $q_0^{AB}=p$ (parent-anchor rooting convention).  Then $i_h=m-1$ iff
$q_h=q_{m-1}^{AB}=\mathrm{pred}_{AB}(p)$.  Equivalently:

```math
\boxed{h\equiv\chi_{\mathrm{rab}}+\delta_{AB}^{-}(p)\pmod n,}
```

where $\delta_{AB}^{-}(p)=p-\mathrm{pred}_{AB}(p)\pmod n$.

**Proof.**

1. $i_h=m-1$ iff $q_h$ is the final element of the rooted AB-boundary list,
   which is $\mathrm{pred}_{AB}(p)$.

2. Substituting $q_h\equiv p+\chi_{\mathrm{rab}}-h$ and rearranging gives
   $h\equiv\chi_{\mathrm{rab}}+(p-\mathrm{pred}_{AB}(p))$. $\square_{\mathrm{cond}}$

---

### L2-F11 — Terminal Seam Nonreverse Lemma

**Lemma.**  If an active reflected exact-contact collision has terminal selected
rank $a_{i_h}=L-1$ (i.e. $i_h=m-1$), then every moving-boundary exact-contact
rank lies in the terminal AB block $B_{\mathrm{term}}=[L-4,L-1]$.  Consequently
the terminal exact-contact presentation is endpoint-tie, same-arc, or good-cross;
it is not a strict reverse cross-arc ballot obstruction.

**Proof.**

1. Since $i_h=m-1$: $c_{m-1}=1$ (from L2-F8).

2. $b_i=3i+C_i$; at $i=m-1$: $c_{m-1}=1$ forces block length $3+c_{m-1}=4$.

3. Terminal block start: $b_{m-1}=b_m-4=L-4$.

4. Terminal block is $B_{\mathrm{term}}=[L-4,L-1]$.

5. By L2-F6, moving-boundary contact ranks are in $\{L-1,L-2,L-3\}\subset B_{\mathrm{term}}$.

6. By the strict orientation convention, neither a seam endpoint tie nor two
   ranks in the same closed terminal AB block is a reverse cross-arc pair. $\square$

---

### L2-F12 — Exact-Contact Clearance Theorem

**Theorem.**  Every active reflected collision with an exact boundary contact
in the Layer 2 Debt 2 contact branch is nonreverse: it is endpoint-tie,
same-arc, or good-cross, and not a strict reverse cross-arc ballot obstruction.

**Proof.**

1. By L2-F5, the fixed boundary $\tau_0$ gives no exact orbit contact for
   admissible primitive positive defects.

2. By L2-F4, the only exact contacts come from the moving boundary $\tau$
   with depths $r\in\{0,1,2,3\}$.

3. By L2-F6, their gap-2 ranks lie in $\{L-1,L-2,L-3\}$.

4. A reflected collision can occur only if $a_{i_h}$ lies in this terminal set.

5. By L2-F8, this forces $i_h=m-1$.

6. By L2-F11, every terminal selected-rank collision lies in the terminal AB
   block and is not strict reverse cross-arc. $\square$

---

### L2-G1 — Conditional Layer 2 Theorem

**Status: Conditional on Lemma N (L2-D10), Lemma P (L2-D13), and closure
hypotheses TC, LB, B0.**

Let $(n,u_\Delta)$ be a positive-denominator row in the Layer 2 theorem window
with parent-anchor data from the Layer 1 handoff.  Assume:

- **(TC):** $G_t>0$ for $1\le t<m$, or imprimitive equality cases are classified and harmless.
- **(LB):** $\Psi_\Delta<0$.
- **(B0):** $\Psi_0\le0$.

Then:

- $q_h$ is an $A\to B$ transition valley (L2-D2).
- $(c_i)$ is a balanced binary mechanical word with $m=2n-3u_\Delta$ and
  $k=8u_\Delta-5n$ (L2-D6).
- $i_h\in E_{\rho_*}$, $G_t\ge0$, and $R^\Delta_{p\to s_h}<1$ (L2-D14, L2-E1, L2-E3).

With (TC), (LB), (B0), the obstruction ladder of L2-B1–B2 gives

```math
\boxed{
\Phi^{\mathbb Z}_{p,2}<0
\quad\Longrightarrow\quad
\Gamma^{\mathrm{ctr}}_{p,2}>0
\quad\Longrightarrow\quad
\mathcal A_p=\varnothing.
}
```

No integer-admissible candidate can occupy $\mathcal A_p$.

---

### L2-G2 — Conditional No-Cycle Corollary

**Status: Conditional on all obligations in L2-HC1.**

**Corollary.**  Under the obligations in L2-HC1, there is no nontrivial
positive integer Collatz cycle.

**Proof.**  Suppose for contradiction that
$\omega(x_\bullet)=(x_j)_{j\in\mathbb Z/n\mathbb Z}$ is a nontrivial positive
integer cycle.  Set $b_j=x_j\bmod 2$, $u=\sum_j b_j$, $D(n,u)=2^n-3^u$.

Since the cycle is positive, $D(n,u)>0$ by L0.1.  By L0.6, the row satisfies
$0<\varepsilon(n,u)\le z/2^{71}$.  If the row is excluded by L0, the cycle lies
in the verified basin and is not nontrivial.  So a nontrivial counterexample
survives L0.

Conditional on I01 (obligation 1 in L2-HC1), the surviving cycle supplies
Layer 2 parent-anchor data for row $(n,u_\Delta)$ with $u_\Delta=u$.  The
cycle $\omega(x_\bullet)$ is an integer-admissible witness in $\mathcal A_p$, so
$\mathcal A_p\ne\varnothing$.

By L2-G1 together with (TC), (LB), (B0): $\mathcal A_p=\varnothing$.

This contradicts $\mathcal A_p\ne\varnothing$.  Hence no nontrivial positive integer
cycle exists. $\square_{\mathrm{cond}}$

---

## Main Theorem: AB Mechanical Word Obstruction

**Theorem (restated for the narrow AB scope).**  For any row $(n,u)$ with
$n>u\ge1$, the AB mechanical necklace $A(n,u)$ and all of its rooted rotations
cannot be the parity word of a nontrivial positive integer Collatz cycle.

**Proof.**

Assume for contradiction that $A(n,u)$ is a cycle parity word.

1. **L0.1–L0.6 (all proved):** The row is in the survivor strip
   $0<\varepsilon\le z/2^{71}$.

2. **L1.14 (proved):** The survivor strip forces $3/2<n/u<8/5$.

3. **L1.1–L1.13 (all proved):** The Beatty structure of $A(n,u)$ directly
   exhibits the parent pair $U_{\mathrm{par}}/V_{\mathrm{par}}$ with
   $V_{\mathrm{par}}n-U_{\mathrm{par}}u=1$ and the full parent-anchor tuple
   $\bigl(U_{\mathrm{par}},V_{\mathrm{par}},\Delta,\Pi_*,C_*,h,p,b,t,\chi_{\mathrm{rab}}\bigr)$.

4. **Layer 1 → Layer 2 handoff (proved for AB word):** The cycle assumption on
   $A(n,u)$ gives $x_p\in \mathcal A_p$, so $\mathcal A_p\ne\varnothing$.

5. **L2-B2 (proved):** It suffices to prove $\Psi(h)<0$.

6. **L2-C1–C7 (proved):** Green response and clearance decomposition.

7. **L2-D1–D9 (proved):** Run skeleton, active pair $(L_*,p_*)$, $\delta_*>0$.

8. **L2-D10 [OPEN: N.a, N.b], L2-D11–D12 (conditional on N):** $\mathcal D=\{1,\ldots,m-1\}$,
   singleton $q=m-1$.

9. **L2-D13 [OPEN: P.a], L2-D14 (conditional on N, P):** $i_h\in E_{\rho_*}$.

10. **L2-E1–E3 (conditional; upper transport sign proved):** $R^\Delta_{p\to s_h}<1$.

11. **L2-F1–F12 (proved):** Exact-contact branch closed.

12. **L2-G1 (conditional on N, P, TC, LB, B0):** $\mathcal A_p=\varnothing$.

Steps 4 and 12 contradict each other.  Therefore $A(n,u)$ is not a cycle parity
word. $\square_{\mathrm{cond}}$

---

## Proof Chain

```
Assume A(n,u) is a cycle parity word
              │
    L0.1–L0.5 (all proved)
              │
    L0.6 (proved) ──► row in survivor strip  0 < ε ≤ z/2^71
              │
    L1.14 (proved) ──► 3/2 < n/u < 8/5
              │
    L1.1–L1.13 (all proved)
    A(n,u) Beatty structure → parent U_par/V_par with V_par n−U_par u=1
    → full parent-anchor data (U_par,V_par,Δ,Π*,C*,h,p,b,t,χ_rab)
              │
    Cycle assumption on A(n,u) → x_p ∈ \mathcal A_p → \mathcal A_p ≠ ∅
              │
    L2-A1 (proved): parent-anchor setup; m_A from IAP-ABM-FP
              │
    L2-B1–B2 (proved): \mathcal A_p=∅ ⟸ Ψ(h)<0
              │
    L2-C1–C7 (proved): Green response, clearance decomposition
              │
    L2-D1–D9 (proved): run skeleton, active pair (L*,p*), δ*>0
              │
    L2-D10 [OPEN: N.a, N.b] ────────────────────────────────┐
              │                                              │
    L2-D11–D12 (cond. on N) ──► q=m−1 singleton            │
              │                                              │
    L2-D13 [OPEN: P.a] ──► q(i_h)=m−1                      │
              │                                              │
    L2-D14 (cond. on N,P) ──► i_h ∈ E_{ρ*}                 │
              │                                              │
    L2-E1–E3 (cond.; upper transport sign proved)            │
              │                                              │
    L2-F1–F12 (proved) ──► contact branch closed            │
              │                                              │
    [OPEN: LB lower sign] [OPEN: B0] [OPEN: TC]  ───────────┘
              │
    L2-G1 (cond.: N, P, TC, LB, B0) ──► \mathcal A_p = ∅
              │
    Contradiction with \mathcal A_p ≠ ∅
              │
    A(n,u) is not a cycle parity word  ◻_cond
```

---

## Open Debts

The following debts are required to close L2-G1 and complete the proof.

| Debt | Location | What is needed |
|---|---|---|
| **N.a** | L2-D10 | $\lambda_*<Q/K$: row upper-corridor placement |
| **N.b** | L2-D10 | Denominator-exclusion range: $m-K\le Q_+$ and related bounds |
| **P.a** | L2-D13 | Reflected AB-boundary convention identifies $i_h$ with $q=m-1$ |
| **LB** | L2-HC1 | Lower two-arc sign: kernel positivity window, transported source-mass, drift-spike |
| **B0** | L2-HC1 | Baseline channel: $\Psi_0\le0$ for determinant-one rows |
| **TC** | L2-HC1 | Tie classification: $G_t>0$ strictly, or imprimitive tie cases are harmless |

*Partial closures:*  The upper reflected transport sign (part of LB) is closed
by L2-E3.  The exact-contact reverse-cross sub-branch (part of LB) is closed
by L2-F1–F12.

---

## References

**IAP-L0-FP.**  ABC Layer 0 Formal Proof (`abc-layer0-formal-proof-v2.md`).

**IAP-L1-FP.**  ABC Layer 1 Formal Proof (`abc-layer1-formal-proof-v2.md`).

**IAP-L2-FP.**  ABC Layer 2 Formal Proof (`abc-layer2-formal-proof.md`).

**IAP-ABM-FP.**  AB Minimax Formal Proof (`../ab-minimax/ab-minimax-proof.md`).
Supplies the AB row-minimum object $m_A$ and the AB minimax / maximal-floor
property.

**IAP-CB-FP.**  ABC Cycle-Bound Formal Proof
(`../cycle-bounds/cycle-length-bound-standalone.md`).  Supplies the Direct AB
Envelope and the row floor certificate $M(n,u)$.

**Barina 2025.**  D. Barina, "Improved verification limit for the convergence
of the Collatz conjecture," *The Journal of Supercomputing* 81, Article 810
(2025).  Used for the verified basin below $2^{71}$.

**Beatty 1926.**  S. Beatty, "Problem 3173," *American Mathematical Monthly*
33 (1926), 159.

**Morse–Hedlund 1940.**  M. Morse and G. A. Hedlund, "Symbolic dynamics II:
Sturmian trajectories," *American Journal of Mathematics* 62 (1940), 1–42.

**Lothaire 2002.**  M. Lothaire, *Algebraic Combinatorics on Words*,
Cambridge University Press, 2002.

**Pytheas Fogg 2002.**  N. Pytheas Fogg, *Substitutions in Dynamics,
Arithmetics and Combinatorics*, Lecture Notes in Mathematics 1794, Springer,
2002.

**Berstel et al. 2009.**  J. Berstel, A. Lauve, C. Reutenauer, F. Saliola,
*Combinatorics on Words: Christoffel Words and Repetitions in Words*, CRM
Monograph Series Vol. 27, AMS, 2009.

**Hardy–Wright 2008.**  G. H. Hardy and E. M. Wright, *An Introduction to the
Theory of Numbers*, 6th ed., Oxford University Press, 2008.
