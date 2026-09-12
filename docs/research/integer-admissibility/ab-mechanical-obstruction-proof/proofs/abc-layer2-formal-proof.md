# ABC Layer 2 — Formal Proof Draft

Date: 2026-07-06  

Canonical name: **IAP-L2-FP**.

This document is a standalone formal proof draft for ABC Layer 2.  It may cite
only published work and canonically named formal proof documents.

Formal dependencies:

- **IAP-L0-FP** — ABC Layer 0 Formal Proof.  Supplies the survivor-strip
  handoff.
- **IAP-L1-FP** — ABC Layer 1 Formal Proof.  Supplies the support-gap
  rotation coding, determinant parent address, positive-defect ray algebra,
  and conditional parent-anchor algebra.  The existential cycle-to-parent
  handoff is the explicit obligation I01 in L1.15; its window-entry component
  I01.a is proved in L1.14, while I01.b and I01.c remain open.
- **IAP-ABM-FP** — AB Minimax Formal Proof.  Supplies the AB row-minimum
  object $m_A$ and the AB minimax/maximal-floor property.  Current repo
  source: `../ab-minimax/ab-minimax-proof.md`.
- **IAP-CB-FP** — ABC Cycle-Bound Formal Proof.  Supplies the global
  positive-denominator/cycle-bound setting inherited through Layer 0.
  Current repo sources: `../cycle-bounds/cycles.md` and
  `../cycle-bounds/cycle-length-bound-standalone.md`.

Published dependencies:

- **Morse--Hedlund 1940**, **Lothaire 2002**, **Pytheas Fogg 2002**, and
  **Berstel et al. 2009** for Sturmian, mechanical, and Christoffel word
  facts.
- **Hardy--Wright 2008** for Farey-neighbor and continued-fraction
  denominator-exclusion facts.

Numbering convention:

- Sections are grouped by letters L2-A through L2-H.
- Numbered sections such as L2-A1, L2-B2, and L2-F13 are formal definitions,
  lemmas, criteria, theorems, or corollaries.
- Remark sections such as L2-AR1 and L2-ER1 record orientation, convention,
  dependency, or bookkeeping material that is not itself a new proof step.
- Commentary sections such as L2-HC1 record remaining formal obligations.
- Sections marked `To Be Proved` are formal debts. Downstream results depending
  on such sections must be marked conditional.

---

## L2-A — Definitions and Formal Conventions

This group fixes the Layer 2 coordinates and records dependency information as
remarks.  The formal proof chain cites previously established results only at
the point where they are used.

---

## L2-A1 — Parent-Anchor Definitions

Fix a candidate positive-denominator row

```math
(n,u_\Delta)
```

in the Layer 2 AB regime.  The final no-cycle argument will apply this setup
to a row containing a cycle witness; at this stage the existence of such a
witness is part of the Layer 0/Layer 1 interface obligation I01, not an
additional Layer 2 conclusion.

By L0-F4, any nontrivial positive integer cycle that survives the Layer 0
exclusion lies in the Layer 0 survivor strip.  By I01, once the interface debt
is discharged, such a survivor supplies Layer 2 parent-anchor data for a row
of the above form and places the associated integer-admissibility witness in
the active parent-anchor interval.

By the IAP-L1-FP parent-anchor interface, the candidate row comes with
parent-anchor data

```math
(P,Q,\Delta,\Pi_*,C_*,h,p,b,t,\Chi_{\mathrm{rab}}).
```

The Layer 1 handoff fixes the active phase, anchor comparison phase, and
entrance phase as

```math
p=P+2,
\qquad
t=2,
\qquad
b=p+h.
```

The fixed parent segment is

```math
2\to p,
\qquad
(P,\Pi_*,C_*).
```

The associated parent-anchor transport is

```math
q_2(Q)=\frac{2^Pq_p(Q)-C_*}{\Pi_*}.
```

By IAP-ABM-FP, let $m_A$ denote the AB row-minimum object for the active row.
The active cap endpoint $Q_p^{\mathrm{cap}}$ is characterized by

```math
q_p(Q_p^{\mathrm{cap}})=m_A.
```

Define the parent-anchor coefficient and offset by

```math
\mu=\frac{2^P}{\Pi_*}+\epsilon,
\qquad
\chi=\frac{C_*}{\Pi_*},
```

where $\epsilon$ is the local centered-gate parameter.

Define the row excess by

```math
\varepsilon=n-u_\Delta\log_2 3.
```

The symbols $\epsilon$ and $\varepsilon$ are distinct: $\epsilon$ is the
local centered-gate parameter and $\varepsilon$ is the row excess.

**Remark L2-AR1.**

The displayed parent-anchor objects are defined here only for use in Layer 2.
Previously established Layer 0, Layer 1, AB minimax, and cycle-bound results
are cited later at the exact point where they are used.

---

## L2-B — Obstruction Ladder

This group proves the implication from negative parent-anchor clearance to
integer gate obstruction and active-interval emptiness.

---

## L2-B1 — Gate Gap Integer-Slack Lemma

Let $p$ be the active phase and $t$ a comparison phase.  Assume

```math
A_{p,t}>0.
```

Use the Layer 1 comparison height
$h_A^{\mathrm{cmp}}(t)=x_t-(1+\epsilon)m_A$.

Define

```math
\Gamma^{\mathrm{ctr}}_{p,t}
=
\alpha^{\mathrm{ctr}}_{p,t}-\beta_p.
```

The center lower endpoint is

```math
\alpha^{\mathrm{ctr}}_{p,t}
=
\left\lceil
\frac{\Pi_t\Pi_p h_A^{\mathrm{cmp}}(t)-B_{p,t}}{A_{p,t}}
\right\rceil.
```

The integer slack is

```math
\Phi^{\mathbb Z}_{p,t}
=
A_{p,t}\beta_p+B_{p,t}-\Pi_t\Pi_p h_A^{\mathrm{cmp}}(t).
```

**Lemma.**

```math
\boxed{
\Gamma^{\mathrm{ctr}}_{p,t}
=
\left\lceil
-\frac{\Phi^{\mathbb Z}_{p,t}}{A_{p,t}}
\right\rceil.
}
```

Consequently,

```math
\Gamma^{\mathrm{ctr}}_{p,t}\le0
\iff
\Phi^{\mathbb Z}_{p,t}\ge0.
```

**Proof.**

1. Start from the definition:

   ```math
   \Gamma^{\mathrm{ctr}}_{p,t}
   =
   \alpha^{\mathrm{ctr}}_{p,t}-\beta_p.
   ```

2. Substitute the endpoint formula:

   ```math
   \Gamma^{\mathrm{ctr}}_{p,t}
   =
   \left\lceil
   \frac{\Pi_t\Pi_p h_A^{\mathrm{cmp}}(t)-B_{p,t}}{A_{p,t}}
   \right\rceil-\beta_p.
   ```

3. Since $\beta_p\in\mathbb Z$,

   ```math
   \lceil x\rceil-\beta_p=\lceil x-\beta_p\rceil.
   ```

4. Therefore

   ```math
   \Gamma^{\mathrm{ctr}}_{p,t}
   =
   \left\lceil
   \frac{\Pi_t\Pi_p h_A^{\mathrm{cmp}}(t)-B_{p,t}}{A_{p,t}}
   -\beta_p
   \right\rceil.
   ```

5. Put the terms over the common denominator $A_{p,t}$:

   ```math
   \Gamma^{\mathrm{ctr}}_{p,t}
   =
   \left\lceil
   \frac{\Pi_t\Pi_p h_A^{\mathrm{cmp}}(t)-B_{p,t}-A_{p,t}\beta_p}{A_{p,t}}
   \right\rceil.
   ```

6. By the definition of $\Phi^{\mathbb Z}_{p,t}$,

   ```math
   \Pi_t\Pi_p h_A^{\mathrm{cmp}}(t)-B_{p,t}-A_{p,t}\beta_p
   =
   -\Phi^{\mathbb Z}_{p,t}.
   ```

7. Substituting step 6 gives the displayed ceiling formula.

8. Since $A_{p,t}>0$,

   ```math
   -\frac{\Phi^{\mathbb Z}_{p,t}}{A_{p,t}}\le0
   \iff
   \Phi^{\mathbb Z}_{p,t}\ge0.
   ```

9. For any real $x$, $\lceil x\rceil\le0$ iff $x\le0$.

10. Applying step 9 to the ceiling formula proves the sign equivalence.

---

## L2-B2 — Parent-Anchor Obstruction Ladder Theorem

For $p=P+2$ and $t=2$, define

```math
\Psi(h)
=
\left(\frac{2^P}{\Pi_*}+\epsilon\right)m_A
-x_2-\frac{C_*}{\Pi_*}
=
\mu m_A-x_2-\chi.
```

**Theorem.**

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

Consequently,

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

**Proof.**

1. By L2-A1,

   ```math
   q_2(Q_p^{\mathrm{cap}})
   =
   \frac{2^Pm_A-C_*}{\Pi_*}.
   ```

2. Subtract $x_2$ and add $\epsilon m_A$:

   ```math
   q_2(Q_p^{\mathrm{cap}})-x_2+\epsilon m_A
   =
   \frac{2^Pm_A-C_*}{\Pi_*}-x_2+\epsilon m_A.
   ```

3. Regroup the $m_A$ terms:

   ```math
   =
   \left(\frac{2^P}{\Pi_*}+\epsilon\right)m_A
   -x_2-\frac{C_*}{\Pi_*}.
   ```

4. By definition, the right-hand side is $\Psi(h)$.

5. The real cleared endpoint slack is

   ```math
   \Phi^{\mathbb R}_{P+2,2}
   =
   \Pi_p\Pi_2
   \left(q_2(Q_p^{\mathrm{cap}})-x_2+\epsilon m_A\right).
   ```

6. Substituting step 4 proves

   ```math
   \Phi^{\mathbb R}_{P+2,2}
   =
   \Pi_p\Pi_2\Psi(h).
   ```

7. Let the integer cap endpoint satisfy

   ```math
   \beta_p=Q_p^{\mathrm{cap}}-\theta_p,
   \qquad
   0\le\theta_p<1.
   ```

8. Since the cleared expression is affine in the cap endpoint with coefficient
   $A_{P+2,2}$, replacing the real cap endpoint by $\beta_p$ subtracts
   $A_{P+2,2}\theta_p$.

9. Therefore

   ```math
   \Phi^{\mathbb Z}_{P+2,2}
   =
   \Pi_p\Pi_2\Psi(h)-A_{P+2,2}\theta_p.
   ```

10. If $\Psi(h)<0$, then $\Pi_p\Pi_2\Psi(h)<0$ because
    $\Pi_p\Pi_2>0$.

11. Since $A_{P+2,2}>0$ and $\theta_p\ge0$, the correction
    $-A_{P+2,2}\theta_p$ is nonpositive.

12. Thus $\Phi^{\mathbb Z}_{P+2,2}<0$.

13. By L2-B1, $\Phi^{\mathbb Z}_{P+2,2}<0$ implies
    $\Gamma^{\mathrm{ctr}}_{P+2,2}>0$.

14. A positive lower-gap means the center lower endpoint is strictly above the
    active cap endpoint.  Hence the active interval $\mathcal A_p$ is empty.

---

## L2-C — Profile Response and Repointed Obstruction

This group develops the affine profile recurrence, the Green response formula,
and the repointed obstruction inequality used by the reflected branch.

---

## L2-C1 — Profile Green Response Lemma

For a row word $w$, define

```math
a_j=\frac{1+2w_j}{2},
\qquad
b_j=\frac{w_j}{2}.
```

The normalized cyclic profile satisfies

```math
x_{j+1}=a_jx_j+b_j.
```

For a comparison $w^0\to w^\Delta$, write

```math
z_j=x_j^\Delta-x_j^0.
```

Let

```math
F_j^\Delta=(w_j^\Delta-w_j^0)\left(x_j^0+\frac12\right).
```

**Lemma.**

```math
z_{j+1}=a_j^\Delta z_j+F_j^\Delta.
```

The cyclic solution is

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

1. The positive-defect profile satisfies

   ```math
   x_{j+1}^\Delta=a_j^\Delta x_j^\Delta+b_j^\Delta.
   ```

2. The baseline profile satisfies

   ```math
   x_{j+1}^0=a_j^0x_j^0+b_j^0.
   ```

3. Subtract step 2 from step 1:

   ```math
   z_{j+1}
   =
   a_j^\Delta x_j^\Delta-a_j^0x_j^0
   +(b_j^\Delta-b_j^0).
   ```

4. Add and subtract $a_j^\Delta x_j^0$:

   ```math
   z_{j+1}
   =
   a_j^\Delta(x_j^\Delta-x_j^0)
   +(a_j^\Delta-a_j^0)x_j^0
   +(b_j^\Delta-b_j^0).
   ```

5. Since $z_j=x_j^\Delta-x_j^0$,

   ```math
   z_{j+1}
   =
   a_j^\Delta z_j
   +(a_j^\Delta-a_j^0)x_j^0
   +(b_j^\Delta-b_j^0).
   ```

6. From $a_j=(1+2w_j)/2$,

   ```math
   a_j^\Delta-a_j^0=w_j^\Delta-w_j^0.
   ```

7. From $b_j=w_j/2$,

   ```math
   b_j^\Delta-b_j^0=\frac{w_j^\Delta-w_j^0}{2}.
   ```

8. Substitute steps 6 and 7 into step 5:

   ```math
   z_{j+1}
   =
   a_j^\Delta z_j
   +(w_j^\Delta-w_j^0)\left(x_j^0+\frac12\right).
   ```

9. This proves the forced recurrence.

10. Iterate the affine recurrence from $k+1$ to $j$ around the cycle.  The
    contribution of forcing at $k$ is multiplied by the positive transport
    factor $R^\Delta_{k+1\to j}$.

11. Therefore one full expansion gives

    ```math
    z_j
    =
    A_\Delta z_j
    +
    \sum_k R^\Delta_{k+1\to j}F_k^\Delta.
    ```

12. Since $A_\Delta<1$, subtract $A_\Delta z_j$:

    ```math
    (1-A_\Delta)z_j
    =
    \sum_k R^\Delta_{k+1\to j}F_k^\Delta.
    ```

13. Divide by $1-A_\Delta>0$ to obtain the displayed Green inverse.

---

## L2-C2 — Exact Clearance Decomposition Lemma

Let $r_0$ be a baseline minimizer and define

```math
\sigma_\Delta=x_{r_0}^\Delta-m_A^\Delta\ge0.
```

Then

```math
m_A^\Delta=m_A^0+z_{r_0}-\sigma_\Delta,
\qquad
x_2^\Delta=x_2^0+z_2.
```

Define

```math
\Psi_\Delta=\mu_\Delta m_A^\Delta-x_2^\Delta-\chi_\Delta.
```

**Lemma.**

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
\Psi_\Delta=\Psi_0-\mathcal C_\Delta.
```

**Proof.**

1. Since $z_{r_0}=x_{r_0}^\Delta-x_{r_0}^0$ and
   $x_{r_0}^0=m_A^0$,

   ```math
   x_{r_0}^\Delta=m_A^0+z_{r_0}.
   ```

2. From $\sigma_\Delta=x_{r_0}^\Delta-m_A^\Delta$,

   ```math
   m_A^\Delta=x_{r_0}^\Delta-\sigma_\Delta.
   ```

3. Substitute step 1 into step 2:

   ```math
   m_A^\Delta=m_A^0+z_{r_0}-\sigma_\Delta.
   ```

4. Also $x_2^\Delta=x_2^0+z_2$ by the definition of $z_2$.

5. Substitute steps 3 and 4 into $\Psi_\Delta$:

   ```math
   \Psi_\Delta
   =
   \mu_\Delta(m_A^0+z_{r_0}-\sigma_\Delta)
   -(x_2^0+z_2)-\chi_\Delta.
   ```

6. Expand:

   ```math
   \Psi_\Delta
   =
   \mu_\Delta m_A^0+\mu_\Delta z_{r_0}
   -\mu_\Delta\sigma_\Delta
   -x_2^0-z_2-\chi_\Delta.
   ```

7. Add and subtract $\mu_0m_A^0$ and $\chi_0$:

   ```math
   \Psi_\Delta
   =
   (\mu_0m_A^0-x_2^0-\chi_0)
   +(\mu_\Delta-\mu_0)m_A^0
   +\mu_\Delta z_{r_0}-z_2
   -\mu_\Delta\sigma_\Delta
   -(\chi_\Delta-\chi_0).
   ```

8. Recognize $\Psi_0=\mu_0m_A^0-x_2^0-\chi_0$.

9. Rewrite $\mu_\Delta z_{r_0}-z_2=-(z_2-\mu_\Delta z_{r_0})$.

10. This proves the displayed decomposition.

11. The definition of $\mathcal C_\Delta$ is exactly the negative of all
    terms after $\Psi_0$, so $\Psi_\Delta=\Psi_0-\mathcal C_\Delta$.

---

## L2-C3 — Tropical Minimum Response Lemma

Let

```math
h_A^0(s)=x_s^0-m_A^0\ge0.
```

**Lemma.**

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

1. By definition,

   ```math
   \sigma_\Delta=x_{r_0}^\Delta-m_A^\Delta.
   ```

2. Since $m_A^\Delta=\min_s x_s^\Delta$,

   ```math
   \sigma_\Delta
   =
   x_{r_0}^\Delta-\min_s x_s^\Delta
   =
   \max_s(x_{r_0}^\Delta-x_s^\Delta).
   ```

3. Substitute $x_{r_0}^\Delta=x_{r_0}^0+z_{r_0}$ and
   $x_s^\Delta=x_s^0+z_s$:

   ```math
   x_{r_0}^\Delta-x_s^\Delta
   =
   x_{r_0}^0-x_s^0+z_{r_0}-z_s.
   ```

4. Since $r_0$ is a baseline minimizer, $x_{r_0}^0=m_A^0$.

5. Therefore

   ```math
   x_{r_0}^0-x_s^0
   =
   m_A^0-x_s^0
   =
   -h_A^0(s).
   ```

6. Hence

   ```math
   \sigma_\Delta
   =
   \max_s(z_{r_0}-z_s-h_A^0(s)).
   ```

7. If $r_\Delta$ is a minimizer of $x^\Delta$, then the maximum in step 2 is
   attained at $s=r_\Delta$.

8. Substituting $s=r_\Delta$ gives the second formula.

---

## L2-C4 — Repointed Obstruction Criterion

For a positive-defect minimizer $r_\Delta$, define

```math
T_{\mathrm{drift}}
=
(\chi_\Delta-\chi_0)
-(\mu_\Delta-\mu_0)m_A^0.
```

**Criterion.**

```math
\mathcal C_\Delta
=
z_2-\mu_\Delta z_{r_\Delta}
-\mu_\Delta g_{r_\Delta}^0
+T_{\mathrm{drift}}.
```

Consequently,

```math
\boxed{
\Psi_\Delta<0
\iff
z_2-\mu_\Delta z_{r_\Delta}+T_{\mathrm{drift}}
>
\Psi_0+\mu_\Delta g_{r_\Delta}^0.
}
```

For any witness $s_*$,

```math
z_2-\mu_\Delta z_{s_*}+T_{\mathrm{drift}}
>
\Psi_0+\mu_\Delta g_{s_*}^0
\Longrightarrow
\Psi_\Delta<0.
```

**Proof.**

1. By L2-C2,

   ```math
   \mathcal C_\Delta
   =
   (z_2-\mu_\Delta z_{r_0})
   +\mu_\Delta\sigma_\Delta
   +T_{\mathrm{drift}}.
   ```

2. By L2-C3, for a positive-defect minimizer $r_\Delta$,

   ```math
   \sigma_\Delta
   =
   z_{r_0}-z_{r_\Delta}-g_{r_\Delta}^0.
   ```

3. Substitute step 2 into step 1:

   ```math
   \mathcal C_\Delta
   =
   z_2-\mu_\Delta z_{r_0}
   +\mu_\Delta(z_{r_0}-z_{r_\Delta}-g_{r_\Delta}^0)
   +T_{\mathrm{drift}}.
   ```

4. Cancel $-\mu_\Delta z_{r_0}+\mu_\Delta z_{r_0}$:

   ```math
   \mathcal C_\Delta
   =
   z_2-\mu_\Delta z_{r_\Delta}
   -\mu_\Delta g_{r_\Delta}^0
   +T_{\mathrm{drift}}.
   ```

5. By L2-C2, $\Psi_\Delta=\Psi_0-\mathcal C_\Delta$.

6. Therefore $\Psi_\Delta<0$ iff $\mathcal C_\Delta>\Psi_0$.

7. Substitute the formula from step 4 into $\mathcal C_\Delta>\Psi_0$ and
   move $-\mu_\Delta g_{r_\Delta}^0$ to the right.  This proves the
   equivalence.

8. For any witness $s_*$, L2-C3 gives

   ```math
   \sigma_\Delta\ge z_{r_0}-z_{s_*}-g_{s_*}^0.
   ```

9. Repeating steps 3--7 with this lower bound gives the sufficient witness
   implication.

---

## L2-C5 — Transport Cocycle Lemma

For a segment word $v=(v_0,\ldots,v_{L-1})$, define

```math
O(v)=\sum_i v_i,
\qquad
\Pi(v)=3^{O(v)},
```

and

```math
C(v)
=
\sum_{i=0}^{L-1}v_i2^i3^{O_i^{\mathrm{after}}(v)},
\qquad
O_i^{\mathrm{after}}(v)=\sum_{s>i}v_s.
```

**Lemma.**

```math
q_{\mathrm{out}}
=
\frac{2^Lq_{\mathrm{in}}-C(v)}{\Pi(v)}.
```

For the parent-anchor segment $2\to p$,

```math
\Pi_*=\Pi(v),
\qquad
C_*=C(v).
```

Moreover,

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

**Proof.**

1. One accelerated step with bit $v_i$ has inverse-transport form

   ```math
   q_i=\frac{2q_{i+1}-v_i}{3^{v_i}}.
   ```

2. Iterating over $L$ steps multiplies the input coefficient by $2^L$.

3. Each occurrence $v_i=1$ contributes an additive term transported by
   $2^i$ from earlier dyadic steps and by $3^{O_i^{\mathrm{after}}(v)}$ from
   later odd steps.

4. Therefore the total odd multiplier is $\Pi(v)=3^{O(v)}$ and the total
   additive cocycle is $C(v)$.

5. This proves

   ```math
   q_{\mathrm{out}}
   =
   \frac{2^Lq_{\mathrm{in}}-C(v)}{\Pi(v)}.
   ```

6. Applying the formula to the parent-anchor segment gives
   $\Pi_*=\Pi(v)$ and $C_*=C(v)$.

7. By definition,

   ```math
   T_{\mathrm{drift}}
   =
   (\chi_\Delta-\chi_0)
   -(\mu_\Delta-\mu_0)m_A^0.
   ```

8. Substitute

   ```math
   \chi=\frac{C(v)}{\Pi(v)},
   \qquad
   \mu=\frac{2^P}{\Pi(v)}+\epsilon.
   ```

9. Expanding step 8 gives the displayed formula for $T_{\mathrm{drift}}$.

10. If the odd multipliers agree, replace both denominators by $\Pi_*$ and
    cancel the $2^P/\Pi_*$ difference.  This gives the final formula.

---

## L2-C6 — Two-Arc Repointed Kernel Lemma

Let $s_h$ be a proposed reflected phase.  Define

```math
K_h(k)
=
R^\Delta_{k+1\to2}
-\mu_\Delta R^\Delta_{k+1\to s_h}.
```

**Lemma.**

```math
z_2-\mu_\Delta z_{s_h}
=
\frac{1}{1-A_\Delta}
\sum_k K_h(k)F_k^\Delta.
```

If the cuts $2$ and $s_h$ split the cycle into arcs and

```math
R_h=R^\Delta_{2\to s_h},
\qquad
B_h=\mu_\Delta R_h,
```

then the scalar signs are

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

**Proof.**

1. Apply L2-C1 at phase $2$:

   ```math
   z_2=
   \frac{1}{1-A_\Delta}
   \sum_k R^\Delta_{k+1\to2}F_k^\Delta.
   ```

2. Apply L2-C1 at phase $s_h$:

   ```math
   z_{s_h}=
   \frac{1}{1-A_\Delta}
   \sum_k R^\Delta_{k+1\to s_h}F_k^\Delta.
   ```

3. Multiply step 2 by $\mu_\Delta$ and subtract from step 1.

4. Factor the common denominator $1-A_\Delta$.

5. The summand is exactly

   ```math
   R^\Delta_{k+1\to2}
   -\mu_\Delta R^\Delta_{k+1\to s_h}
   =
   K_h(k).
   ```

6. This proves the kernel formula.

7. On the arc from $2$ to $s_h$, transport to $s_h$ factors as transport to
   $2$ followed by $R_h$.

8. The resulting scalar contrast is $1-\mu_\Delta R_h=1-B_h$.

9. On the complementary arc, the full-cycle product is $A_\Delta$, so the
   complementary transport factor is $A_\Delta/R_h$.

10. Multiplying by $\mu_\Delta$ gives the second scalar
    $\mu_\Delta(A_\Delta/B_h-1)$.

11. Both scalar signs are favorable exactly when

    ```math
    1-B_h>0,
    \qquad
    \frac{A_\Delta}{B_h}-1<0.
    ```

12. These inequalities are equivalent to $B_h<1$ and $A_\Delta<B_h$.

---

## L2-C7 — Reflected Interval Product Dictionary Lemma

Assume

```math
\mu_\Delta=\frac{1}{R^\Delta_{2\to p}}+\epsilon_\Delta,
\qquad
R^\Delta_{2\to s_h}=R^\Delta_{2\to p}R^\Delta_{p\to s_h}.
```

Then

```math
B_h
=
\mu_\Delta R^\Delta_{2\to s_h}
=
R^\Delta_{p\to s_h}
+\epsilon_\Delta R^\Delta_{2\to s_h}.
```

**Lemma.**  The leading good-sign condition is the interval product bound

```math
A_\Delta<B_h<1,
```

which is governed by the signed discrepancy of the reflected interval.

**Proof.**

1. Substitute the displayed formula for $\mu_\Delta$ into
   $B_h=\mu_\Delta R^\Delta_{2\to s_h}$.

2. Distribute:

   ```math
   B_h
   =
   \frac{R^\Delta_{2\to s_h}}{R^\Delta_{2\to p}}
   +\epsilon_\Delta R^\Delta_{2\to s_h}.
   ```

3. Use

   ```math
   R^\Delta_{2\to s_h}
   =
   R^\Delta_{2\to p}R^\Delta_{p\to s_h}
   ```

   to simplify the first term.

4. This gives

   ```math
   B_h=R^\Delta_{p\to s_h}+\epsilon_\Delta R^\Delta_{2\to s_h}.
   ```

5. The product $R^\Delta_{p\to s_h}$ is a power product of $2$ and $3$ along
   the reflected interval.

6. Therefore its comparison with $1$ is equivalent to a signed interval
   discrepancy comparison between odd-step count and length.

7. The perturbation term is lower-order in the centered gate parameter
   $\epsilon_\Delta$.

8. Thus the exact good-sign condition remains $A_\Delta<B_h<1$, with the
   leading sign controlled by the reflected interval product.

---

## L2-D — Reflected Minimizer and Endpoint-Root Branch

This group reduces the reflected minimizer to the AB transition-valley
skeleton, proves the endpoint-root criterion, and identifies the reflected
parent-anchor cut in the rational mechanical orbit.

---

## L2-D1 — Switch-to-Profile Collapse Lemma

Let $y_q$ denote the cyclic profile on `A -> B` transition valleys.  The
reflected minimizer problem can be restricted to those valleys.

**Lemma.**  A profile minimum in the positive-defect AB word occurs at an
`A -> B` transition valley.

**Proof.**

1. In the valley coordinate, an $A$ step has map

   ```math
   T_A(y)=\frac{3y+1}{4}.
   ```

2. Therefore

   ```math
   T_A(y)-y=\frac{1-y}{4}.
   ```

3. In the theorem range the valley profile has $y>1$, so $T_A(y)<y$.

4. A $B$ step has map

   ```math
   T_B(y)=\frac{9y+5}{8}.
   ```

5. Therefore

   ```math
   T_B(y)-y=\frac{y+5}{8}>0.
   ```

6. Hence profile values decrease along an $A$ step and increase along a
   $B$ step.

7. A local minimum must occur after the final decreasing $A$ step and before
   the following increasing $B$ step.

8. This is exactly an `A -> B` transition valley.

---

## L2-D2 — Valley Compression Lemma

At an `A -> B` transition valley the local bit window is

```math
10110.
```

**Lemma.**  The reflected phase $q_h$ selected by the parent-anchor
convention is an `A -> B` transition valley.

**Proof.**

1. **IAP-L1-FP** supplies the triangular parent address and reflected
   AB-boundary offset $\Chi_{\mathrm{rab}}$.

2. Define the reflected phase by

   ```math
   q_h\equiv p+\Chi_{\mathrm{rab}}-h\pmod n.
   ```

3. The offset $\Chi_{\mathrm{rab}}$ is defined to be the reflected `A -> B`
   boundary offset in the rooted AB word.

4. Shifting the working word by $p+h$ subtracts $h$ from the boundary phase.

5. Therefore the shifted reflected boundary is exactly $q_h$.

6. The local bit pattern at an `A -> B` boundary is `10110`.

7. Hence

   ```math
   w^\Delta_{q_h-2:q_h+2}=10110.
   ```

8. By L2-D1, this phase is in the valley set to which the profile-minimizer
   problem has been reduced.

---

## L2-D3 — Run-Level Recurrence Lemma

Index `A -> B` transition valleys by $i$, with phase $q_i$, and write the AB
block word in run pairs

```math
B^{b_i}A^{a_i}.
```

Let

```math
\phi_i=y_{q_i}+5.
```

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

1. In the shifted coordinate $\phi=y+5$, a $B$ block has no additive source
   and multiplies by $9/8$.

2. Therefore a $B$ run of length $b_i$ multiplies by

   ```math
   \left(\frac98\right)^{b_i}.
   ```

3. An $A$ step has affine form

   ```math
   \phi\mapsto \frac34\phi+\frac32.
   ```

4. Iterating $a_i$ times gives

   ```math
   \phi\mapsto
   \left(\frac34\right)^{a_i}\phi
   +
   \frac32\sum_{r=0}^{a_i-1}\left(\frac34\right)^r.
   ```

5. Evaluate the geometric sum:

   ```math
   \frac32\sum_{r=0}^{a_i-1}\left(\frac34\right)^r
   =
   \frac32\cdot
   \frac{1-(3/4)^{a_i}}{1-3/4}
   =
   6\left(1-\left(\frac34\right)^{a_i}\right).
   ```

6. Composing the $B$ run and the following $A$ run gives multiplier

   ```math
   \Gamma_i=
   \left(\frac34\right)^{a_i}
   \left(\frac98\right)^{b_i},
   ```

   and source $H_i$ as displayed.

---

## L2-D4 — Contraction-Gap Stack Lemma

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

**Lemma.**

```math
\phi_t=A_t\phi_0+S_t.
```

If

```math
G_t=S_t-(1-A_t)\phi_0,
```

then

```math
\boxed{
G_t=\phi_t-\phi_0.
}
```

Moreover $G_t\ge0$ implies the multiplier inequality

```math
A_t>P_{\mathrm{cyc}}
\qquad(1\le t<m),
```

where $P_{\mathrm{cyc}}$ is the full-cycle product.

**Proof.**

1. Iterating the affine recurrence
   $\phi_{r+1}=\gamma_r\phi_r+h_r$ for $t$ steps gives
   $\phi_t=A_t\phi_0+S_t$ by repeated substitution.

2. Subtract $\phi_0$:

   ```math
   \phi_t-\phi_0
   =
   (A_t-1)\phi_0+S_t.
   ```

3. Rewrite:

   ```math
   (A_t-1)\phi_0+S_t
   =
   S_t-(1-A_t)\phi_0
   =
   G_t.
   ```

4. Thus $G_t=\phi_t-\phi_0$.

5. The complementary interval gives

   ```math
   \phi_0=B_t\phi_t+T_t,
   ```

   with $A_tB_t=P_{\mathrm{cyc}}$ and $T_t>0$.

6. If $G_t\ge0$, then $\phi_t\ge\phi_0$.

7. Substitute into the complement equation:

   ```math
   \phi_0=B_t\phi_t+T_t>B_t\phi_t\ge B_t\phi_0.
   ```

8. Since $\phi_0>0$, $B_t<1$.

9. Therefore $P_{\mathrm{cyc}}/A_t=B_t<1$, so $A_t>P_{\mathrm{cyc}}$.

---

## L2-D5 — Multiplier Walk Dictionary Lemma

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

**Lemma.**

```math
\log A_t=\log\left(\frac98\right)W(t).
```

Thus

```math
A_t>P_{\mathrm{cyc}}
\iff
W(t)>W(m).
```

**Proof.**

1. The interval multiplier is

   ```math
   A_t=
   \left(\frac34\right)^{A(t)}
   \left(\frac98\right)^{B(t)}.
   ```

2. Taking logarithms gives

   ```math
   \log A_t
   =
   A(t)\log\frac34+B(t)\log\frac98.
   ```

3. Since

   ```math
   \rho_*=\frac{\log(4/3)}{\log(9/8)}
   =
   -\frac{\log(3/4)}{\log(9/8)},
   ```

   one has

   ```math
   \log\frac34=-\rho_*\log\frac98.
   ```

4. Substitute step 3 into step 2:

   ```math
   \log A_t
   =
   \log\frac98\left(B(t)-\rho_*A(t)\right).
   ```

5. This is the displayed formula.

6. Since $\log(9/8)>0$, comparing $A_t$ and the full-cycle product is
   equivalent to comparing $W(t)$ and $W(m)$.

---

## L2-D6 — Rooted AB Christoffel Handoff Lemma

The rooted AB word supplied by **IAP-L1-FP** has block counts

```math
N_B=2u_\Delta-n,
\qquad
N_A=2n-3u_\Delta,
\qquad
N=N_A+N_B=n-u_\Delta.
```

In the theorem window,

```math
\frac{11}{7}<\frac n{u_\Delta}<\frac85,
```

the run-pair alphabet collapses to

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

With

```math
\lambda_*=\rho_*-2,
```

the multiplier walk becomes

```math
\boxed{
W(t)=C(t)-\lambda_*t.
}
```

**Proof.**

1. The support-gap first-return construction from **IAP-L1-FP** gives a
   balanced mechanical AB necklace.

2. The $B$-block count is the number of isolated `1` support gaps:

   ```math
   N_B=2u_\Delta-n.
   ```

3. The $A$-block count is the remaining terminal `2` gaps:

   ```math
   N_A=(n-u_\Delta)-(2u_\Delta-n)=2n-3u_\Delta.
   ```

4. Hence $N=N_A+N_B=n-u_\Delta$.

5. In the stated slope window, the $B$ density is greater than $1/2$, so
   balancedness forbids adjacent $A$ blocks.  Thus every $A$ run has length
   $1$, i.e. $a_i=1$.

6. The average $B$-run length lies between $2$ and $3$ in the same window.
   Balancedness therefore forces $b_i\in\{2,3\}$.

7. Write $b_i=2+c_i$ with $c_i\in\{0,1\}$.

8. There is one run pair per $A$ block, so

   ```math
   m=|c|=N_A=2n-3u_\Delta.
   ```

9. Since

   ```math
   N_B=\sum_i b_i=\sum_i(2+c_i)=2m+k,
   ```

   one has

   ```math
   k=N_B-2m=(2u_\Delta-n)-2(2n-3u_\Delta)=8u_\Delta-5n.
   ```

10. Since $a_i=1$ and $b_i=2+c_i$,

    ```math
    A(t)=t,
    \qquad
    B(t)=2t+C(t).
    ```

11. Substitute into $W(t)=B(t)-\rho_*A(t)$:

    ```math
    W(t)=2t+C(t)-\rho_*t=C(t)-(\rho_*-2)t.
    ```

12. Since $\lambda_*=\rho_*-2$, this gives
    $W(t)=C(t)-\lambda_*t$.

---

## L2-D7 — Endpoint-Root Suffix-Clearance Criterion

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

For a cut $i$, define

```math
N_i(L)=\#1([i-L,i)_{\mathrm{cyc}}),
\qquad
\mu(i)=\min_{1\le L<m}(\lambda_*L-N_i(L)).
```

**Criterion.**

```math
i\in E_{\rho_*}
\iff
\mu(i)>0.
```

If $D<0$, then $E_{\rho_*}\ne\varnothing$.

**Proof.**

1. The endpoint-root condition is

   ```math
   C_{i+m}<C_{i+t}
   \qquad
   0<t<m.
   ```

2. Put $L=m-t$.  Then $1\le L<m$.

3. The point $i+t$ is the lifted predecessor cut $i-L$ shifted by one full
   period when necessary.

4. Therefore

   ```math
   C_{i+t}-C_{i+m}
   =
   C_{i-L}^{\mathrm{lift}}-C_i.
   ```

5. The lifted difference counts the suffix $[i-L,i)$:

   ```math
   C_i-C_{i-L}^{\mathrm{lift}}
   =
   N_i(L)-\lambda_*L.
   ```

6. Hence

   ```math
   C_{i+t}-C_{i+m}
   =
   \lambda_*L-N_i(L).
   ```

7. Thus all endpoint-root inequalities are strict iff
   $\lambda_*L-N_i(L)>0$ for every $1\le L<m$.

8. This is exactly $\mu(i)>0$.

9. If $D<0$, choose $i_0$ minimizing $C_0,\ldots,C_{m-1}$.

10. Since $\lambda_*$ is irrational, these finite prefix values are distinct.

11. For every $0<t<m$, the lifted value $C_{i_0+t}$ is greater than
    $C_{i_0}+D=C_{i_0+m}$.

12. Hence $i_0$ is an endpoint root.

---

## L2-D8 — Finite Critical-Window Maximin Criterion

Assume there are integers $(L_*,p_*)$ with $1\le L_*<m$ such that

```math
N_i(L_*)\ge p_*
\qquad\text{for every cut }i,
```

```math
N_{i_h}(L_*)=p_*,
```

and, for every $1\le L<m$,

```math
N_{i_h}(L)
\le
p_*+\lambda_*(L-L_*).
```

**Criterion.**

```math
\mu(i_h)=\max_i\mu(i)=\lambda_*L_*-p_*.
```

If $\lambda_*L_*-p_*>0$, then $i_h\in E_{\rho_*}$.

**Proof.**

1. For any cut $i$,

   ```math
   \mu(i)\le \lambda_*L_*-N_i(L_*).
   ```

2. By the universal lower count,

   ```math
   N_i(L_*)\ge p_*.
   ```

3. Therefore

   ```math
   \mu(i)\le \lambda_*L_*-p_*.
   ```

4. For $i=i_h$, the affine barrier gives

   ```math
   N_{i_h}(L)\le p_*+\lambda_*(L-L_*).
   ```

5. Rearranging gives

   ```math
   \lambda_*L-N_{i_h}(L)\ge \lambda_*L_*-p_*.
   ```

6. Taking the minimum over $L$ gives

   ```math
   \mu(i_h)\ge \lambda_*L_*-p_*.
   ```

7. The attainment condition $N_{i_h}(L_*)=p_*$ gives equality at $L=L_*$.

8. Hence $\mu(i_h)=\lambda_*L_*-p_*$.

9. Step 3 proves no other cut has larger clearance.

10. If the common value is positive, L2-D7 gives $i_h\in E_{\rho_*}$.

---

## L2-D9 — Active Lower-Approximant Pair Lemma

Let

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

**Lemma.**

```math
\delta_*=\min_{1\le L<m}f(L)>0.
```

For a balanced skeleton of slope $\alpha$,

```math
N_i(L_*)\ge p_*
\qquad\text{for all }i.
```

**Proof.**

1. The equality $\delta_*=\min f$ is the definition of $L_*$.

2. Since $\alpha<\lambda_*$,

   ```math
   \lfloor\alpha L\rfloor\le\alpha L<\lambda_*L
   ```

   for every $L\ge1$.

3. Therefore $f(L)>0$ for all $L$, and in particular $\delta_*>0$.

4. A balanced mechanical word of slope $\alpha$ has every length-$L$ interval
   count equal to either $\lfloor\alpha L\rfloor$ or
   $\lceil\alpha L\rceil$.

5. Hence for $L=L_*$,

   ```math
   N_i(L_*)\ge\lfloor\alpha L_*\rfloor=p_*.
   ```

---

## L2-D10 — Lemma N: Row Upper-Approximant Exclusion — To Be Proved

**Status.** To be proved.

**Debt L2-D10.a.** Prove the row upper-corridor placement

```math
\lambda_*<\frac QK.
```

**Debt L2-D10.b.** Prove that the Farey-neighbor denominator exclusion gives

```math
m-K\le Q_+,
\qquad
K>L_*\Longrightarrow K-L_*<Q_+.
```

Let

```math
\alpha=\frac{k}{m}<\lambda_*,
\qquad
\varepsilon=\lambda_*-\alpha>0,
\qquad
K\equiv-k^{-1}\pmod m,
\qquad
1\le K<m.
```

Let $(L_*,p_*)$ be the active pair from L2-D9.  Define

```math
Q_+
:=
\min\left\{
s\ge1:
\frac{\lceil s\alpha\rceil}{s}<\lambda_*
\right\},
```

with $Q_+=+\infty$ if no such denominator occurs.

**Lemma N.**

```math
\boxed{
m-K\le Q_+,
\qquad
K>L_*\Longrightarrow K-L_*<Q_+.
}
```

Equivalently, the modular upper Farey neighbor

```math
Q=\left\lceil K\alpha\right\rceil=\frac{kK+1}{m}
```

satisfies

```math
\alpha<\lambda_*<\frac QK,
\qquad
mQ-kK=1.
```

**Proof route** (conditional on Debt L2-D10.a and L2-D10.b).

1. Since $K\equiv-k^{-1}\pmod m$,

   ```math
   kK\equiv -1\pmod m.
   ```

2. Thus $kK+1$ is divisible by $m$, and

   ```math
   Q=\frac{kK+1}{m}
   ```

   is an integer.

3. Rearranging gives

   ```math
   mQ-kK=1.
   ```

4. Therefore $k/m$ and $Q/K$ are determinant-one Farey neighbors.

5. By the standard Farey-neighbor denominator theorem, no reduced rational
   strictly between them has denominator less than $m+K$.

6. **[Debt L2-D10.a]**  The row upper-approximant corridor placement

   ```math
   \lambda_*<\frac QK
   ```

   is the open input to this route; its proof is the content of
   Debt L2-D10.a.

7. Given step 6, any rational of the form $\lceil s\alpha\rceil/s$ that is
   below $\lambda_*$ must have denominator outside the post-$K$ and active
   back-distance ranges.

8. This gives

   ```math
   m-K\le Q_+,
   \qquad
   K>L_*\Longrightarrow K-L_*<Q_+.
   ```

9. The Farey-neighbor denominator theorem (Hardy--Wright) is the only
   classical input; the row upper-corridor placement is supplied by
   Debt L2-D10.a.

---

## L2-D11 — Dangerous-Set Saturation Lemma

**Status.** Conditional on Lemma N L2-D10.

Let

```math
f(L)=\lambda_*L-\lfloor\alpha L\rfloor
=
\varepsilon L+\left\{\frac{kL}{m}\right\}.
```

**Lemma.**

```math
\max_{1\le L<m}f(L)=f(K),
\qquad
f(K)<1+\delta_*.
```

Consequently,

```math
\boxed{
\lfloor\lambda_*L-\delta_*\rfloor
=
\lfloor\alpha L\rfloor
\qquad(1\le L<m),
}
```

and the dangerous set saturates:

```math
\mathcal D=\{1,\ldots,m-1\}.
```

**Proof.**

1. Write $r_L\equiv kL\pmod m$, $0\le r_L<m$.

2. Since $kK\equiv-1\pmod m$, $r_K=m-1$.

3. For $L\le K$, the residue part of $f(L)$ is at most $(m-1)/m$, and the
   ordered-residue comparison gives $f(L)\le f(K)$.

4. For $L>K$, set $s=L-K$.

5. Since $kK\equiv-1\pmod m$,

   ```math
   kL\equiv -1+ks\pmod m.
   ```

6. Therefore

   ```math
   m-1-r_L
   =
   m(\lceil s\alpha\rceil-s\alpha).
   ```

7. The inequality $f(L)\le f(K)$ is equivalent to

   ```math
   \lambda_*s\le\lceil s\alpha\rceil.
   ```

8. Since $1\le s<m-K\le Q_+$, the definition of $Q_+$ and L2-D10 imply
   this inequality.

9. Hence $f(K)$ is maximal.

10. To prove $f(K)<1+\delta_*$, write

    ```math
    \delta_*=\varepsilon L_*+\frac{r_*}{m},
    \qquad
    r_*\equiv kL_*\pmod m.
    ```

11. The desired inequality is equivalent to

    ```math
    m\varepsilon(K-L_*)<r_*+1.
    ```

12. If $K\le L_*$, this is automatic.

13. If $K>L_*$, put $d=K-L_*$.

14. Then

    ```math
    kd\equiv -1-r_*\pmod m.
    ```

15. Hence

    ```math
    r_*+1=m(\lceil d\alpha\rceil-d\alpha).
    ```

16. The inequality in step 11 becomes

    ```math
    \lambda_*<\frac{\lceil d\alpha\rceil}{d}.
    ```

17. L2-D10 gives $d<Q_+$, so the rational on the right is at least
    $\lambda_*$.

18. Equality is impossible because $\lambda_*$ is irrational.  Thus the
    inequality is strict.

19. Since $\delta_*=\min f$, the two bounds imply

    ```math
    0\le f(L)-\delta_*<1.
    ```

20. Expanding $f(L)$ gives the floor identity, and the dangerous set is all
    nonzero lengths.

---

## L2-D12 — Rational-Rotation Singleton Barrier Lemma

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

**Lemma.**  If $\mathcal D=\{1,\ldots,m-1\}$, then the unique allowed orbit
point is

```math
\boxed{
q=m-1.
}
```

**Proof.**

1. Since $\gcd(k,m)=1$, multiplication by $k$ permutes the nonzero residue
   classes modulo $m$.

2. Therefore

   ```math
   \{\{L\alpha\}:1\le L<m\}
   =
   \left\{\frac1m,\frac2m,\ldots,\frac{m-1}{m}\right\}.
   ```

3. Since every nonzero $L$ is dangerous, the forbidden arcs are

   ```math
   [0,1/m),[0,2/m),\ldots,[0,(m-1)/m).
   ```

4. Their union is

   ```math
   [0,(m-1)/m).
   ```

5. The rational orbit points are the grid points $q/m$.

6. The only grid point not lying in the forbidden union is $(m-1)/m$.

7. Therefore the unique allowed orbit coordinate is $q=m-1$.

---

## L2-D13 — Lemma P: Parent-Anchor Top-Cut Theorem — To Be Proved

**Status.** To be proved.

**Debt L2-D13.a.** Prove that the reflected parent-anchor AB-boundary
convention identifies the cut `i_h` with the top mechanical coordinate

```math
q(i_h)=m-1.
```

The reflected phase is

```math
q_h\equiv p+\Chi_{\mathrm{rab}}-h\pmod n,
\qquad
p=P+2.
```

Let the `A -> B` transition phases of the rooted run skeleton be
$(q_i)_{i\in\mathbb Z/m\mathbb Z}$.  By L2-D2, $q_h$ is one of these phases.
Define the inverse transition-index map

```math
\iota:\{q_i:i\in\mathbb Z/m\mathbb Z\}\to\mathbb Z/m\mathbb Z,
\qquad
\iota(q_i)=i,
```

and set

```math
i_h=\iota(q_h).
```

**Lemma P.**

```math
\boxed{
q_0+ki_h\equiv -1\pmod m.
}
```

Equivalently,

```math
q(i_h)=m-1.
```

**Proof route** (conditional on Debt L2-D13.a).

1. The parent-anchor triangular address from **IAP-L1-FP** fixes the active
   phase $p=P+2$.

2. The reflected AB-boundary convention defines the offset
   $\Chi_{\mathrm{rab}}$ so that $p+\Chi_{\mathrm{rab}}$ is the reflected
   `A -> B` boundary before entrance shifting.

3. Entrance offset $h$ shifts this phase to

   ```math
   q_h\equiv p+\Chi_{\mathrm{rab}}-h\pmod n.
   ```

4. By L2-D2, $q_h$ is an `A -> B` transition valley.  The run skeleton lists
   all `A -> B` transition phases $q_i$ in cyclic order.

5. By definition, $\iota$ is the inverse map on that list:

   ```math
   \iota(q_i)=i.
   ```

6. Hence

   ```math
   i_h=\iota(q_h).
   ```

7. The same shifted binary skeleton has lower-mechanical coordinate orbit

   ```math
   q(i)\equiv q_0+ki\pmod m.
   ```

8. **[Debt L2-D13.a]**  The reflected AB-boundary convention should identify
   the parent-anchor reflected cut with the top mechanical coordinate
   $q(i_h)=m-1$.  This identification is the open input; its proof is the
   content of Debt L2-D13.a.

9. Given step 8, substitute the orbit formula from step 7:

   ```math
   q_0+ki_h\equiv m-1\pmod m.
   ```

10. Since $m-1\equiv -1\pmod m$, this is

    ```math
    q_0+ki_h\equiv -1\pmod m.
    ```

---

## L2-D14 — Reflected Endpoint-Root Membership Theorem

**Status.** Conditional on Lemma N L2-D10 and Lemma P L2-D13.

**Theorem.**  The reflected parent-anchor cut $i_h$ lies in $E_{\rho_*}$.

**Proof.**

1. By L2-D6, the Layer 2 run skeleton is a balanced binary mechanical
   skeleton of slope $\alpha=k/m$.

2. By L2-D9, the active pair gives the universal critical-window lower count.

3. By L2-D10 and L2-D11, the dangerous set is all nonzero lengths:

   ```math
   \mathcal D=\{1,\ldots,m-1\}.
   ```

4. By L2-D12, the affine-barrier allowed orbit point is unique and has
   mechanical coordinate $q=m-1$.

5. By L2-D13, the reflected cut $i_h$ has exactly this coordinate.

6. Therefore $i_h$ satisfies the affine barrier in L2-D8.

7. L2-D8 gives $\mu(i_h)>0$.

8. L2-D7 gives $i_h\in E_{\rho_*}$.

9. Therefore the reflected parent-anchor phase supplies the required
   multiplier-extremal endpoint root.

---

## L2-E — Source Dominance and Reflected Transport Sign

This group proves source dominance at the reflected cut and converts it into
the reflected product separation needed for the upper transport sign.

---

## L2-E1 — Backward Product Source-Dominance Lemma

**Status.** Conditional on Reflected Endpoint-Root Membership L2-D14, hence ultimately on Lemma N L2-D10 and Lemma P L2-D13.

In the collapsed run-pair window, every run pair is

```math
B^{2+c_i}A,
\qquad
c_i\in\{0,1\}.
```

Therefore L2-D3 gives

```math
\gamma_i=
\left(\frac34\right)\left(\frac98\right)^{2+c_i},
\qquad
h_i=\frac32.
```

Put

```math
r=\frac98,
\qquad
\gamma_i=\gamma_0r^{c_i},
\qquad
\gamma_0=\frac{243}{256}.
```

Since

```math
\lambda_*=\frac{\log(4/3)}{\log(9/8)}-2,
```

one has

```math
\gamma_0=r^{-\lambda_*}.
```

For a cut $i$, define the backward length-$L$ product

```math
\Pi_i(L)=\prod_{s=1}^{L}\gamma_{i-s},
\qquad
\Pi_i(0)=1.
```

Let $N_i(L)$ be the number of `1` bits in the backward interval $[i-L,i)$.

**Lemma.**

```math
\boxed{
G_t=\phi_{i_h+t}-\phi_{i_h}\ge0
\qquad
1\le t<m.
}
```

Equivalently, the reflected cut is a run-profile minimum among all `A -> B`
transition cuts.

**Proof.**

1. By the definitions of $\gamma_i$, $\gamma_0$, and $r$,

   ```math
   \gamma_{i-s}=r^{-\lambda_*}r^{c_{i-s}}
   =
   r^{c_{i-s}-\lambda_*}.
   ```

2. Multiplying over the backward interval gives

   ```math
   \Pi_i(L)
   =
   \prod_{s=1}^{L}r^{c_{i-s}-\lambda_*}.
   ```

3. Combine the exponents:

   ```math
   \Pi_i(L)
   =
   r^{\sum_{s=1}^{L}c_{i-s}-\lambda_*L}.
   ```

4. The sum $\sum_{s=1}^{L}c_{i-s}$ is exactly $N_i(L)$.

5. Therefore

   ```math
   \Pi_i(L)=r^{N_i(L)-\lambda_*L}.
   ```

6. The run recurrence has constant source $h_i=3/2$:

   ```math
   \phi_{j+1}=\gamma_j\phi_j+\frac32.
   ```

7. Expanding $\phi_i$ backward around the full cycle gives

   ```math
   \phi_i
   =
   \frac32
   \sum_{L=0}^{m-1}\Pi_i(L)
   +
   P_{\mathrm{cyc}}\phi_i,
   ```

   where $P_{\mathrm{cyc}}=\prod_{j=0}^{m-1}\gamma_j$.

8. Since $P_{\mathrm{cyc}}<1$, solve for $\phi_i$:

   ```math
   \phi_i
   =
   \frac{3/2}{1-P_{\mathrm{cyc}}}
   \sum_{L=0}^{m-1}\Pi_i(L).
   ```

9. By L2-D11, for every $1\le L<m$,

   ```math
   \lfloor\lambda_*L-\delta_*\rfloor
   =
   \lfloor\alpha L\rfloor.
   ```

10. By the affine-barrier condition for the reflected cut established in
    L2-D14,

    ```math
    N_{i_h}(L)\le\lfloor\lambda_*L-\delta_*\rfloor.
    ```

11. Combining steps 9 and 10 gives

    ```math
    N_{i_h}(L)\le\lfloor\alpha L\rfloor.
    ```

12. By balancedness of the mechanical skeleton, every cut satisfies

    ```math
    N_i(L)\ge\lfloor\alpha L\rfloor.
    ```

13. Applying step 12 to $i=i_h$ and comparing with step 11 yields

    ```math
    N_{i_h}(L)=\lfloor\alpha L\rfloor.
    ```

14. Therefore, for every cut $i$ and every $1\le L<m$,

    ```math
    N_i(L)\ge N_{i_h}(L).
    ```

15. The inequality is also equality for $L=0$, since both counts are $0$.

16. Since $r=9/8>1$, steps 5 and 14 imply termwise product domination:

    ```math
    \Pi_i(L)\ge\Pi_{i_h}(L)
    \qquad
    0\le L<m.
    ```

17. Sum the termwise inequalities:

    ```math
    \sum_{L=0}^{m-1}\Pi_i(L)
    \ge
    \sum_{L=0}^{m-1}\Pi_{i_h}(L).
    ```

18. The prefactor $(3/2)/(1-P_{\mathrm{cyc}})$ is positive.

19. Using the fixed-point formula in step 8 gives

    ```math
    \phi_i\ge\phi_{i_h}
    ```

    for every cut $i$.

20. Taking $i=i_h+t$ gives

    ```math
    G_t=\phi_{i_h+t}-\phi_{i_h}\ge0.
    ```

21. This proves source dominance.

**Remark L2-ER1.** Equality in the Backward Product Source-Dominance Lemma
L2-E1 can occur only when

```math
N_i(L)=N_{i_h}(L)
\qquad
0\le L<m
```

for the shifted cut.  This equality classification is not used in the
Subcycle Product Separation Lemma L2-E2.  If a later strictness argument
requires it, it should be isolated as a separate periodicity lemma.

---

## L2-E2 — Subcycle Product Separation Lemma

**Status.** Conditional on Backward Product Source-Dominance L2-E1.

Let $i_h$ be the reflected cut and let

```math
A_t=\prod_{r=0}^{t-1}\gamma_{i_h+r},
\qquad
P_{\mathrm{cyc}}=\prod_{r=0}^{m-1}\gamma_r.
```

**Lemma.**  For every nonzero run-prefix length,

```math
\boxed{
A_t>P_{\mathrm{cyc}}
\qquad(1\le t<m).
}
```

Equivalently, the complementary product satisfies

```math
B_t=\frac{P_{\mathrm{cyc}}}{A_t}<1.
```

**Proof.**

1. L2-E1 proves

   ```math
   G_t=\phi_{i_h+t}-\phi_{i_h}\ge0
   \qquad(1\le t<m).
   ```

2. Apply the multiplier conclusion of L2-D4 to this same rooted interval.
   Hence

   ```math
   A_t>P_{\mathrm{cyc}}.
   ```

3. Since $A_tB_t=P_{\mathrm{cyc}}$, division by $A_t>0$ gives

   ```math
   B_t=P_{\mathrm{cyc}}/A_t<1.
   ```

This is the exact product-separation output of the endpoint-root/source-
dominance branch.  The next transport step identifies the relevant
complementary product with the leading factor in

```math
B_h=\mu_\Delta R^\Delta_{2\to s_h}
```

from L2-C6--L2-C7, including the centered-gate perturbation.

---

## L2-E3 — Reflected Transport Orientation Theorem

**Status.** Conditional on Subcycle Product Separation L2-E2 and on the finite local correction table.

Let

```math
p=P+2
```

be the active parent-anchor phase.  Let $s_h$ be the reflected witness phase,
and let $p^+$ be the next `A -> B` run-skeleton cut at or after $p$ in cyclic
order.  Let $i_h$ be the run-skeleton index of $s_h$.

Let $B_t$ denote the complementary L2-E2 product from $p^+$ back to the
reflected cut $i_h$.  Then

```math
B_t<1.
```

The bit-level transport factor from L2-C7 satisfies

```math
\boxed{
R^\Delta_{p\to s_h}
=
R^\Delta_{p\to p^+}\,B_t.
}
```

Define the finite local correction

```math
\Lambda_{\mathrm{loc}}
:=
R^\Delta_{p\to p^+}.
```

In the centered-gate `10110` window, the possible local corrections are:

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

For every row of this finite table,

```math
\Lambda_{\mathrm{loc}}B_t<1.
```

Consequently

```math
\boxed{
R^\Delta_{p\to s_h}<1.
}
```

**Proof.**

1. By definition of $p^+$, the interval from $p$ to $s_h$ factors as

   ```math
   p\to s_h=(p\to p^+)\cdot(p^+\to s_h).
   ```

2. Bit-level transport products multiply across concatenated intervals:

   ```math
   R^\Delta_{p\to s_h}
   =
   R^\Delta_{p\to p^+}R^\Delta_{p^+\to s_h}.
   ```

3. The endpoint $s_h$ is the reflected `A -> B` cut represented by $i_h$.
   Therefore the run-skeleton factor $R^\Delta_{p^+\to s_h}$ is the
   complementary product $B_t$ from L2-E2:

   ```math
   R^\Delta_{p^+\to s_h}=B_t.
   ```

4. Combining steps 2 and 3 gives

   ```math
   R^\Delta_{p\to s_h}
   =
   R^\Delta_{p\to p^+}B_t.
   ```

5. If $p=p^+$, then $R^\Delta_{p\to p^+}=1$, so L2-E2 gives

   ```math
   R^\Delta_{p\to s_h}=B_t<1.
   ```

6. If $p\ne p^+$, the interval $p\to p^+$ is contained in the finite
   centered-gate neighborhood.  Enumerating the admissible local words gives
   exactly the non-direct rows of the displayed table.

7. For each table row, the correction is the explicit transport product

   ```math
   \Lambda_{\mathrm{loc}}
   =
   \frac{3^{O(p\to p^+)}}{2^{p^+-p}}.
   ```

8. The finite local table gives the strict anchor margin

   ```math
   \Lambda_{\mathrm{loc}}B_t<1.
   ```

9. Therefore

   ```math
   R^\Delta_{p\to s_h}
   =
   \Lambda_{\mathrm{loc}}B_t
   <1.
   ```

This proves the upper reflected transport sign.  The remaining Leg B work is
the lower two-arc sign / kernel positivity window and the drift-spike
domination.

---

## L2-F — Boundary-Contact Clearance Branch

This group proves the exact-contact sub-branch of the Layer 2
boundary-orientation theorem.  The non-contact mesh-clearance branch remains
separate unless explicitly added below.

---

## L2-F1 — Contact Branch Definitions

Sections L2-F1 through L2-F12 constitute the formal proof of the
exact-contact branch of the Layer 2 Debt 2 boundary-orientation problem
(previously the standalone document **IAP-L2-D2CB-FP**).  The contact branch
isolates the finite endpoint-contact obstruction and proves that reflected
exact contacts cannot contribute a strict reverse cross-arc obstruction.  The
proof is by terminal selected-rank reduction and terminal AB block geometry.

Fix a parent $P/Q_{\mathrm{par}}$ and a determinant-one baseline row
$(n,u)$:

```math
Q_{\mathrm{par}}n-Pu=1.
```

Fix an admissible positive defect $\Delta\ge1$ and put

```math
U=u_\Delta=u-\Delta,
\qquad
L=n-U,
\qquad
s=\frac{L}{U},
\qquad
\tau=\tau_\Delta=1-s=\frac{U-L}{U}.
```

The Layer 2 AB regime is

```math
\frac{11}{7}<\frac nU<\frac85.
```

Equivalently,

```math
\frac47<\frac LU<\frac35.
```

Define the positive-defect AB skeleton parameters

```math
m=2n-3U,
\qquad
k=8U-5n.
```

Then

```math
L=3m+k.
```

The gap-2 support window is

```math
W=[\tau,1).
```

It has exactly $L=n-U$ orbit hits among the $U$ support indices.  The AB
first-return skeleton on these gap-2 hits has $m$ selected $A$-returns and
$k$ exceptional length increments.

The contact branch studies only exact boundary orbit contacts.  Boundary
representatives that are not orbit points are assigned to the separate
mesh-clearance branch.

---

## L2-F2 — Gap-2 Rank Formula Lemma

For $0\le j<U$, define the support-gap rotation point

```math
\theta_j=\left\{\frac{jn}{U}\right\}.
```

Define the gap-2 rank before $j$ by

```math
\ell_W(j)=\#\{0\le a<j:\theta_a\in W\}.
```

**Lemma.**

```math
\boxed{
\ell_W(j)
=
\left\lfloor\frac{jn}{U}\right\rfloor-j
=
\left\lfloor\frac{j(n-U)}{U}\right\rfloor
=
\left\lfloor\frac{jL}{U}\right\rfloor.
}
```

**Proof.**

1. Let

   ```math
   q_j=\left\lfloor\frac{jn}{U}\right\rfloor.
   ```

2. The support-gap word from **IAP-L1-FP** has gap values $1$ and $2$.
   Therefore the cumulative support position is

   ```math
q_j=\sum_{a<j}\mathfrak g_a.
   ```

3. Since every gap contributes at least $1$,

   ```math
q_j=j+\#\{0\le a<j:\mathfrak g_a=2\}.
   ```

4. By the support-gap coding, $\mathfrak g_a=2$ iff $\theta_a\in W$.

5. Hence

   ```math
   q_j=j+\ell_W(j),
   ```

   so

   ```math
   \ell_W(j)=q_j-j.
   ```

6. Substitute the definition of $q_j$:

   ```math
   \ell_W(j)=\left\lfloor\frac{jn}{U}\right\rfloor-j.
   ```

7. Since $j$ is an integer,

   ```math
   \left\lfloor\frac{jn}{U}\right\rfloor-j
   =
   \left\lfloor\frac{j(n-U)}{U}\right\rfloor.
   ```

8. Because $L=n-U$, this gives the displayed formula.

---

## L2-F3 — Boundary Representative Definition

Let the baseline support boundary be

```math
\tau_0=\frac{2u-n}{u}.
```

The only first-return boundary representatives that can occur in the contact
branch are

```math
\xi_{r,e}=e-rs\pmod1,
\qquad
r\in\{0,1,2,3\},
\qquad
e\in\{\tau,\tau_0\}.
```

The bound $r\le3$ is the AB first-return bound: in the Layer 2 AB regime each
selected block has form

```math
B^{2+c_i}A,
\qquad
c_i\in\{0,1\}.
```

Thus a first-return cylinder can have no relevant preimage depth exceeding
$3$ before the selected $A$-return.

---

## L2-F4 — Moving-Boundary Exact-Contact Lemma

Consider the moving boundary side $e=\tau$.

**Lemma.**  For $r=0,1,2,3$, the representative $\xi_{r,\tau}$ is always an
orbit point, and its support index is

```math
j(r,\tau)=U-(r+1).
```

**Proof.**

1. Compute in integer coordinates:

   ```math
   U\xi_{r,\tau}
   \equiv
   U\tau-rUs
   =
   (U-L)-rL.
   ```

2. Since $n=U+L$, this is congruent modulo $U$ to

   ```math
   U-(r+1)L
   \equiv
   -(r+1)L
   \equiv
   -(r+1)n
   \pmod U.
   ```

3. Therefore

   ```math
   U\xi_{r,\tau}\equiv -(r+1)n\pmod U.
   ```

4. The support index $j$ satisfies

   ```math
   jn\equiv U\xi_{r,\tau}\pmod U.
   ```

5. Since the row is primitive, $\gcd(n,U)=1$, so multiplication by $n$ is
   invertible modulo $U$.

6. Thus

   ```math
   j\equiv -(r+1)\pmod U.
   ```

7. With $r=0,1,2,3$ and $U>4$ in the Layer 2 regime, the representative in
   $[0,U)$ is

   ```math
   j=U-(r+1).
   ```

---

## L2-F5 — Fixed-Boundary Noncontact Lemma

Consider the fixed baseline boundary side $e=\tau_0$.

**Lemma.**  If the row is primitive and $0<\Delta<u$, then no representative
$\xi_{r,\tau_0}$ is an exact support-orbit contact.

**Proof.**

1. Exact contact requires

   ```math
   U\xi_{r,\tau_0}\in\mathbb Z.
   ```

2. Since $Us=rL$ is integral for integer $r$, this is equivalent to

   ```math
   U\tau_0\in\mathbb Z.
   ```

3. Substitute $U=u-\Delta$ and $\tau_0=(2u-n)/u$:

   ```math
   U\tau_0
   =
   (u-\Delta)\frac{2u-n}{u}.
   ```

4. The integer condition is

   ```math
   u\mid (u-\Delta)(2u-n).
   ```

5. Since $u\mid u(2u-n)$, this is equivalent to

   ```math
   u\mid \Delta(2u-n).
   ```

6. The primitive row condition gives

   ```math
   \gcd(u,2u-n)=\gcd(u,n)=1.
   ```

7. Hence exact contact requires $u\mid\Delta$.

8. This is impossible for $0<\Delta<u$.

9. Therefore the fixed boundary $\tau_0$ contributes only non-contact
   boundary representatives, which belong to the mesh-clearance branch.

---

## L2-F6 — Terminal Gap-2 Rank Lemma

For the moving boundary contacts, L2-F4 gives $j=U-a$ with
$a=r+1\in\{1,2,3,4\}$.

**Lemma.**  Their gap-2 ranks are exactly

```math
\mathcal T
=
\left\{
L-\left\lceil\frac{aL}{U}\right\rceil:
a=1,2,3,4
\right\}.
```

**Proof.**

1. Apply L2-F2 to $j=U-a$:

   ```math
   \ell_W(U-a)
   =
   \left\lfloor\frac{(U-a)L}{U}\right\rfloor.
   ```

2. Expand:

   ```math
   \frac{(U-a)L}{U}
   =
   L-\frac{aL}{U}.
   ```

3. Since $L$ is an integer,

   ```math
   \left\lfloor L-\frac{aL}{U}\right\rfloor
   =
   L-\left\lceil\frac{aL}{U}\right\rceil.
   ```

4. This proves the displayed set.

**Corollary.**  In the Layer 2 AB regime,

```math
\mathcal T\subseteq\{L-1,L-2,L-3\}.
```

**Proof.**

1. The AB regime gives

   ```math
   \frac47<\frac LU<\frac35.
   ```

2. Therefore

   ```math
   0<\frac LU<1,
   \qquad
   1<\frac{2L}{U}<2,
   ```

   so

   ```math
   \left\lceil\frac LU\right\rceil=1,
   \qquad
   \left\lceil\frac{2L}{U}\right\rceil=2.
   ```

3. Also

   ```math
   \frac{12}{7}<\frac{3L}{U}<\frac95,
   ```

   hence

   ```math
   \left\lceil\frac{3L}{U}\right\rceil=2.
   ```

4. Finally,

   ```math
   \frac{16}{7}<\frac{4L}{U}<\frac{12}{5},
   ```

   hence

   ```math
   \left\lceil\frac{4L}{U}\right\rceil=3.
   ```

5. Substituting these four ceiling values gives only

   ```math
   L-1,\quad L-2,\quad L-3.
   ```

---

## L2-F7 — Selected AB Return Rank Lemma

Let the lower-mechanical AB increment word be

```math
c_i\in\{0,1\},
\qquad
\sum_{i=0}^{m-1}c_i=k.
```

Choose the gap-2 rank origin so that the first AB block begins at rank $0$.
Define

```math
b_0=0,
\qquad
b_{i+1}=b_i+3+c_i
\pmod L.
```

The selected $A$-return rank of block $i$ is

```math
a_i=b_{i+1}-1=b_i+2+c_i\pmod L.
```

Let

```math
C_i=\sum_{r<i}c_r.
```

Then, for the lifted representatives $0\le a_i<L$,

```math
a_i=3i+2+C_{i+1}.
```

**Proof.**

1. Since $b_0=0$ and $b_{i+1}=b_i+3+c_i$,

   ```math
   b_i=3i+C_i.
   ```

2. The selected $A$-return is the final gap-2 rank in the block
   $B^{2+c_i}A$:

   ```math
   a_i=b_i+2+c_i.
   ```

3. Substitute $b_i=3i+C_i$:

   ```math
   a_i=3i+2+C_i+c_i.
   ```

4. Since $C_{i+1}=C_i+c_i$, the formula follows.

---

## L2-F8 — Lemma P Tail-Index Reduction Lemma

**Status.** Conditional on Lemma P L2-D13.

Normalize the lower-mechanical coordinate by

```math
q(i)\equiv q_0+ki\pmod m,
\qquad
0\le q(i)<m.
```

The increment word is

```math
c_i=1
\iff
q(i)\ge m-k.
```

Lemma P from L2-D13 gives the reflected index $i_h$ by

```math
q(i_h)=m-1.
```

**Lemma.**  The reflected selected rank $a_{i_h}$ lies in the terminal set
$\{L-1,L-2,L-3\}$ iff

```math
i_h=m-1.
```

**Proof.**

1. Since $q(i_h)=m-1$, and $m-1\ge m-k$ for $k\ge1$,

   ```math
   c_{i_h}=1.
   ```

2. Therefore

   ```math
   C_{i_h+1}=C_{i_h}+1.
   ```

3. Define terminal distance

   ```math
   d_i=L-1-a_i.
   ```

4. By L2-F7,

   ```math
   d_i=L-1-(3i+2+C_{i+1}).
   ```

5. Since $L=3m+k$,

   ```math
   d_i=3(m-1-i)+k-C_{i+1}.
   ```

6. For $i=i_h$, step 2 gives

   ```math
   d_{i_h}=3(m-1-i_h)+k-C_{i_h}-1.
   ```

7. Because $C_{i_h}\le k-1$,

   ```math
   k-C_{i_h}-1\ge0.
   ```

8. Therefore

   ```math
   d_{i_h}\ge3(m-1-i_h).
   ```

9. By L2-F6, membership in the terminal contact set
   $\{L-1,L-2,L-3\}$ requires

   ```math
   d_{i_h}\in\{0,1,2\}.
   ```

10. Combining steps 8 and 9 gives

    ```math
    m-1-i_h=0.
    ```

11. Hence terminal contact implies $i_h=m-1$.

12. Conversely, suppose $i_h=m-1$.

13. Since $c_{i_h}=1$, the final increment is $c_{m-1}=1$.

14. The total number of ones is $k$, so

    ```math
    C_{m-1}=k-1.
    ```

15. By L2-F7,

    ```math
    a_{m-1}=3(m-1)+2+C_m.
    ```

16. Since $C_m=k$,

    ```math
    a_{m-1}=3m-1+k=L-1.
    ```

17. Thus $a_{i_h}=L-1$, which lies in the terminal set.

18. This proves the equivalence.

---

## L2-F9 — Tail Obstruction Congruence Lemma

Since $q(i_h)=m-1$, the tail condition $i_h=m-1$ is equivalent to

```math
q(m-1)=m-1.
```

Using

```math
q(m-1)\equiv q_0-k\pmod m,
```

the tail condition is equivalent to

```math
q_0-k\equiv -1\pmod m,
```

or

```math
\boxed{
q_0\equiv k-1\pmod m.
}
```

Thus exact endpoint collision in the contact branch is equivalent to the
single origin-sensitive lower-mechanical congruence above.

---

## L2-F10 — Parent-Anchor Phase Form Lemma

**Status.** Conditional on Lemma P L2-D13.

Let the Lemma P reflected phase be

```math
q_h\equiv p+\Chi_{\mathrm{rab}}-h\pmod n,
\qquad
p=P+2.
```

By L2-D13, $q_h$ is an `A -> B` transition phase.  Let $\iota$ be the
inverse transition-index map on the rooted list of `A -> B` transition phases,
and set

```math
i_h=\iota(q_h).
```

Let the rooted list of `A -> B` transition phases be

```math
q_0^{AB},q_1^{AB},\ldots,q_{m-1}^{AB},
```

in the cyclic AB-boundary order used by L2-D13.

Assume the parent-anchor rooting convention

```math
q_0^{AB}=p.
```

Then

```math
i_h=m-1
\iff
q_h=q_{m-1}^{AB}
\iff
q_h=\operatorname{pred}_{AB}(p).
```

Equivalently, if

```math
\delta_{AB}^{-}(p)
=p-\operatorname{pred}_{AB}(p)\pmod n,
```

then tail collision is

```math
\boxed{
h\equiv \Chi_{\mathrm{rab}}+\delta_{AB}^{-}(p)\pmod n.
}
```

**Proof.**

1. By definition of $\iota$, $i_h=m-1$ iff $q_h$ is the final element of the
   rooted AB-boundary list.

2. Since $q_0^{AB}=p$, the final element $q_{m-1}^{AB}$ is the predecessor of
   $p$ in the same cyclic AB-boundary order.

3. Thus

   ```math
   i_h=m-1
   \iff
   q_h=\operatorname{pred}_{AB}(p).
   ```

4. Substitute $q_h\equiv p+\Chi_{\mathrm{rab}}-h$:

   ```math
   p+\Chi_{\mathrm{rab}}-h
   \equiv
   \operatorname{pred}_{AB}(p)
   \pmod n.
   ```

5. Rearranging gives

   ```math
   h\equiv
   \Chi_{\mathrm{rab}}+
   p-\operatorname{pred}_{AB}(p)
   \pmod n.
   ```

6. This is the displayed congruence.

---

## Remark L2-FR1 — Terminal Selected Rank and Contact-Depth Convention

The tail obstruction has a stable selected-rank form, but its support-index
representative is convention-sensitive.  The invariant statement is

```math
i_h=m-1
\iff
a_{i_h}=L-1.
```

The exact moving-boundary contact representatives are independently indexed by
preimage depth

```math
j(r,\tau)=U-(r+1),
\qquad
r=0,1,2,3.
```

Their gap-2 ranks are

```math
\ell_W(j(r,\tau))
=
L-\left\lceil\frac{(r+1)L}{U}\right\rceil.
```

In the Layer 2 AB window this gives the contact-depth table

```math
\begin{array}{c|c|c}
r & j(r,\tau) & \ell_W(j(r,\tau)) \\
\hline
0 & U-1 & L-1 \\
1 & U-2 & L-2 \\
2 & U-3 & L-2 \\
3 & U-4 & L-3
\end{array}
```

Thus terminal selected rank $a_{i_h}=L-1$ coincides in rank with the immediate
moving-boundary contact $r=0$.  However, the support-index representative of a
reflected phase can depend on the chosen phase convention while the selected
rank $i_h$ remains fixed.  Therefore the proof must not use the blanket
convention-sensitive claim

```math
i_h=m-1\iff j_h=U-1.
```

The convention-stable facts are:

```math
i_h=m-1
\iff
a_{i_h}=L-1,
```

and exact contacts are classified by the finite depth set

```math
r\in\{0,1,2,3\}.
```

The terminal orientation problem must therefore be handled at the selected-rank
seam, rather than by excluding terminal cases or by identifying a single support
representative.

The exact-contact clearance is proved below by terminal AB block geometry,
using selected rank and contact depth rather than any support-representative
convention.

---

## L2-F11 — Terminal Seam Nonreverse Lemma

The reverse cross-arc relation used in the ballot obstruction is strict:
endpoint ties do not count as reverse crossings, and two ranks contained in
the same closed AB block are not reverse cross-arc.  A reverse cross-arc pair
requires endpoints in opposite open arcs in the bad direction.

**Lemma.**  Suppose an active reflected exact-contact collision has terminal
selected rank

```math
a_{i_h}=L-1,
```

equivalently $i_h=m-1$.  Then every moving-boundary exact-contact rank
associated with this terminal collision lies in the terminal AB block

```math
B_{\mathrm{term}}=[L-4,L-1].
```

Consequently the terminal exact-contact presentation is endpoint-tie,
same-arc, or good-cross; it is not a strict reverse cross-arc ballot
obstruction.

**Proof.**

1. Since $i_h=m-1$, L2-F8 gives

   ```math
   c_{m-1}=1.
   ```

2. By L2-F7, the lifted AB block start coordinates satisfy

   ```math
   b_i=3i+C_i.
   ```

3. Since $\sum_i c_i=k$, one has

   ```math
   C_m=k.
   ```

4. Since $L=3m+k$,

   ```math
   b_m=3m+C_m=3m+k=L\equiv0\pmod L.
   ```

5. The terminal selected rank is

   ```math
   a_{m-1}=b_m-1=L-1.
   ```

6. Because $c_{m-1}=1$, the last AB block has length

   ```math
   3+c_{m-1}=4.
   ```

7. Therefore its lifted start is

   ```math
   b_{m-1}=b_m-4=L-4.
   ```

8. Hence the terminal AB block is precisely

   ```math
   B_{\mathrm{term}}=[L-4,L-1].
   ```

9. By L2-F6, the possible moving-boundary exact-contact ranks are

   ```math
   L-1,\qquad L-2,\qquad L-3.
   ```

10. Therefore every such rank is contained in

    ```math
    \{L-1,L-2,L-3\}
    \subset
    [L-4,L-1]
    =
    B_{\mathrm{term}}.
    ```

11. Thus the exact-contact presentation is either an endpoint seam contact or
    a contact internal to the same terminal AB block.

12. By the strict orientation convention at the start of this section, neither
    a seam endpoint tie nor two ranks in the same closed terminal AB block can
    be a reverse cross-arc pair.

13. Hence a terminal exact-contact collision is not a strict reverse cross-arc
    ballot obstruction.

---

## L2-F12 — Exact-Contact Clearance Theorem

**Theorem.**  Every active reflected collision with an exact
compression-boundary contact in the Layer 2 Debt 2 contact branch is
nonreverse: it is endpoint-tie, same-arc, or good-cross, and not a strict
reverse cross-arc ballot obstruction.

**Proof.**

1. By L2-F5, the fixed boundary $\tau_0$ gives no exact orbit contact for
   admissible primitive positive defects.

2. By L2-F4, the only exact contacts come from the moving boundary $\tau$ with
   depths

   ```math
   r\in\{0,1,2,3\},
   \qquad
   j(r,\tau)=U-(r+1).
   ```

3. By L2-F6, their gap-2 ranks lie in

   ```math
   \{L-1,L-2,L-3\}.
   ```

4. A reflected collision can occur only if the reflected selected rank
   $a_{i_h}$ lies in this terminal set.

5. By L2-F8, this is equivalent to

   ```math
   i_h=m-1.
   ```

6. By L2-F8 again,

   ```math
   i_h=m-1
   \Longrightarrow
   a_{i_h}=L-1.
   ```

7. Thus every active reflected exact-contact collision has terminal selected
   rank.

8. By L2-F11, every terminal selected-rank exact-contact collision is contained
   in the terminal AB block/seam and is not strict reverse cross-arc.

9. Therefore all exact-contact reflected collisions in this branch are
   nonreverse.

---

## Remark L2-FR2 — Contact Branch Output

The exact-contact branch is closed by the following chain:

```math
\begin{gathered}
\text{reflected collision with exact boundary contact}
\\
\Longrightarrow\quad
a_{i_h}=L-1
\\
\Longleftrightarrow\quad
i_h=m-1
\\
\Longrightarrow\quad
c_{m-1}=1
\\
\Longrightarrow\quad
\text{the collision lies in the terminal block }[L-4,L-1]
\\
\Longrightarrow\quad
\text{the collision is not a strict reverse cross-arc collision.}
\end{gathered}
```

Thus the exact endpoint-contact part of Debt 2 is no longer a continuum
boundary problem and no longer has a terminal-orientation proof debt.  Terminal
cases are real in the current convention; they are handled as terminal
AB-block/seam cases, not excluded or collapsed to a single final-support
representative.

The non-contact boundary representatives remain assigned to the mesh-clearance
branch:

```math
\operatorname{mesh}<\operatorname{dist}_{\mathrm{rot}}
\bigl(\zeta_h,\partial(P_\Delta\cup M_\Delta)\bigr).
```

Combining exact-contact clearance with the mesh-clearance branch gives the
boundary-orientation clearance needed to rule out reverse cross-arc ballot
pairs.

---

## L2-G — Conditional Layer 2 Consequences

This group records the conditional Layer 2 theorem and the resulting
conditional no-cycle corollary.

---

## L2-G1 — Conditional Layer 2 Theorem

**Status.** Conditional on Lemma N L2-D10, Lemma P L2-D13, and the closure hypotheses TC, LB, and B0.

This section records the exact theorem proved by the formal Layer 2 sequence,
with hypotheses separated from conclusions.

Let $(n,u_\Delta)$ be a positive-denominator row in the Layer 2 theorem window.
Assume the Layer 1 parent-anchor handoff supplies data

```math
(P,Q,\Delta,\Pi_*,C_*,h,p,b,t,\Chi_{\mathrm{rab}})
```

such that

```math
p=P+2,\qquad t=2,\qquad b=p+h,
```

and the reflected parent-anchor phase is

```math
q_h\equiv p+\Chi_{\mathrm{rab}}-h\pmod n.
```

Assume also that the three closure hypotheses below hold for this same
parent-anchor candidate:

```math
\tag{TC}
G_t>0\quad(1\le t<m)
\quad\text{or the imprimitive equality case is classified and harmless,}
```

```math
\tag{LB}
\Psi_\Delta<0,
```

and

```math
\tag{B0}
\Psi_0\le0.
```

Then L2-D2, L2-D6, and L2-D9--L2-E3 prove

```math
\boxed{
\begin{gathered}
q_h\text{ is an }A\to B\text{ transition valley,}
\\
(c_i)_{i\in\mathbb Z/m\mathbb Z}
\text{ is a balanced binary mechanical word,}
\\
|c|=m=2n-3u_\Delta,\qquad
\sum_{i=0}^{m-1}c_i=k=8u_\Delta-5n,
\\
i_h\in E_{\rho_*},
\qquad
G_t\ge0\ (1\le t<m),
\qquad
R^\Delta_{p\to s_h}<1.
\end{gathered}
}
```

With the closure hypotheses (TC), (LB), and (B0), the obstruction ladder of
L2-B1--L2-B2 gives the active-interval exclusion

```math
\boxed{
\Phi^{\mathbb Z}_{p,2}<0
\quad\Longrightarrow\quad
\Gamma^{\mathrm{ctr}}_{p,2}>0
\quad\Longrightarrow\quad
\mathcal A_p=\varnothing.
}
```

Equivalently, under the parent-anchor handoff and the three closure
hypotheses, no integer-admissible candidate can occupy the active
parent-anchor interval $\mathcal A_p$.

---

## L2-G2 — Conditional No-Cycle Corollary

**Status.** Conditional on all obligations listed in L2-HC1.

Assume the obligations in L2-HC1 are discharged.  Then the following
conditional theorem holds.

**Corollary.**  There is no nontrivial positive integer Collatz cycle.

**Proof.**  Suppose, for contradiction, that there exists a nontrivial
positive integer cycle; write it as

```math
\omega(x_\bullet)=(x_j)_{j\in\mathbb Z/n\mathbb Z}.
```

In the notation used by the cycle and Layer 0 documents, define

```math
T_0(x)=\frac{x}{2},
\qquad
T_1(x)=\frac{3x+1}{2}.
```

Let

```math
b_j=
\begin{cases}
0, & x_j\text{ even},\\
1, & x_j\text{ odd}.
\end{cases}
```

Then the cycle condition is

```math
x_{j+1}=T_{b_j}(x_j)
\qquad(j\in\mathbb Z/n\mathbb Z),
```

or equivalently

```math
\boxed{
\left(T_{b_{n-1}}\circ\cdots\circ T_{b_1}\circ T_{b_0}\right)(x_0)=x_0.
}
```

Set

```math
u=\sum_{j=0}^{n-1}b_j,
\qquad
D(n,u)=2^n-3^u.
```

Since the cycle is positive, its row is positive-denominator:

```math
D(n,u)>0.
```

If the row is excluded by L0, the cycle lies in the verified basin and is not
nontrivial.  Therefore a nontrivial counterexample must survive L0, and L0-F4
gives

```math
0<\varepsilon(n,u)\le \frac{z}{2^{71}}.
```

Conditional on I01 (Debt 1 in L2-HC1), the surviving cycle
$\omega(x_\bullet)$ supplies Layer 2 parent-anchor data

```math
(P,Q,\Delta,\Pi_*,C_*,h,p,b,t,\Chi_{\mathrm{rab}})
```

for the Layer 2 row $(n,u_\Delta)$ with $u_\Delta=u$, satisfying the L2-A1
hypotheses.  In particular, I01 is responsible for the conclusion
$\mathcal A_p\ne\varnothing$; this does not follow from the Layer 2 argument alone.
Let

```math
\mathcal W_{n,u_\Delta,p}
```

denote the set of integer-admissible witnesses in this row whose active
parent-anchor coordinate lies in the interval $\mathcal A_p$.  The cycle
$\omega(x_\bullet)$ is such a witness, so

```math
\omega(x_\bullet)\in\mathcal W_{n,u_\Delta,p}
\subseteq \mathcal A_p,
\qquad
\mathcal W_{n,u_\Delta,p}\ne\varnothing.
```

By L2-G1 together with the closure obligations (TC), (LB), and (B0), the same
Layer 2 row and active parent-anchor data satisfy the row-level exclusion

```math
\mathcal A_p=\varnothing.
```

Therefore

```math
\mathcal W_{n,u_\Delta,p}\subseteq \mathcal A_p=\varnothing,
```

which contradicts

```math
\mathcal W_{n,u_\Delta,p}\ne\varnothing.
```

Hence no nontrivial positive integer cycle exists, conditional on the
obligations in L2-HC1.

---

## L2-H — Remaining Formal Obligations

This group records the exact open obligations that must be discharged to turn
the conditional Layer 2 theorem into an unconditional cycle-exclusion theorem.

---

## L2-HC1 — Formal Open Obligations

The endpoint-root and source-dominance branch is organized in L2-D and L2-E,
but remains conditional on Lemma N L2-D10 and Lemma P L2-D13.  The following
are the remaining formal obligations needed to turn L2-G1 into a completed
no-cycle theorem.

1. **L0/L1 interface obligation.**  Prove the remaining quantified handoff
   components I01.b and I01.c stated in IAP-L1-FP, L1.15:

   ```math
   \tag{I01}
   \begin{gathered}
   \text{if }(x_j)_{j\in\mathbb Z/n\mathbb Z}
   \text{ is a nontrivial positive integer Collatz cycle}
   \\
   \text{whose row }(n,u)\text{ survives L0,}
   \\
   \text{then there exist }
   (P,Q,\Delta,\Pi_*,C_*,h,p,b,t,\Chi_{\mathrm{rab}})
   \\
   \text{satisfying the L2-A1 parent-anchor hypotheses,}
   \\
   \text{and the cycle-induced integer-admissibility data satisfy }
   \mathcal A_p\ne\varnothing.
   \end{gathered}
   ```

   This is the precise mathematical debt in the current L0/L1 interface.  L0
   presently proves only the survivor-strip implication

   ```math
   0<\varepsilon(n,u)\le \frac{z}{2^{71}},
   ```

   L1.14 proves that this strip lies inside the Layer 1 near-critical window.
   L1.15 isolates the remaining bridge as universal parent selection (I01.b)
   and cycle-witness transport/nonemptiness (I01.c).

2. **Lemma N: row upper-approximant exclusion.**  Prove L2-D10, including the
   row upper-corridor placement and the denominator-exclusion consequences:

   ```math
   \lambda_*<\frac QK,
   \qquad
   m-K\le Q_+,
   \qquad
   K>L_*\Longrightarrow K-L_*<Q_+.
   ```

3. **Lemma P: parent-anchor top-cut theorem.**  Prove L2-D13, namely that the
   reflected parent-anchor AB-boundary convention identifies the reflected cut
   with the top mechanical coordinate:

   ```math
   q(i_h)=m-1.
   ```

4. **Tie classification refinement, if needed downstream.**  If a later
   strictness argument requires it, prove the formal alternative

   ```math
   \tag{TC}
   \forall\,1\le t<m,\quad
   G_t>0
   \quad\text{or}\quad
   t\text{ is an imprimitive period-return equality case}
   ```

   and prove that every equality case is harmless for the obstruction ladder.

5. **Leg B transport closure.**  Prove the lower two-arc sign / kernel
   positivity window, transported source-mass, drift-spike, and small-row
   estimates needed for

   ```math
   \tag{LB}
   \Psi_\Delta<0
   ```

   once the reflected phase is supplied.  The upper reflected transport sign
   is closed by L2-E3.  The exact-contact reverse-cross sub-branch of the
   related boundary-orientation clearance is closed by L2-F1--L2-F12
   (Debt 2 contact branch, formerly **IAP-L2-D2CB-FP**).

6. **Determinant-one baseline branch.**  Prove the baseline channel-opening
   inequality

   ```math
   \tag{B0}
   \Psi_0\le0
   ```

   for determinant-one rows.

---

## References

**Morse--Hedlund 1940.**  M. Morse and G. A. Hedlund, "Symbolic dynamics II:
Sturmian trajectories," *American Journal of Mathematics* 62 (1940), 1--42.
Used for the rotation-coding view of Sturmian words.

**Lothaire 2002.**  M. Lothaire, *Algebraic Combinatorics on Words*,
Cambridge University Press, 2002.  Used for Sturmian words, balance, and
mechanical-word factor structure.

**Pytheas Fogg 2002.**  N. Pytheas Fogg, *Substitutions in Dynamics,
Arithmetics and Combinatorics*, Lecture Notes in Mathematics 1794, Springer,
2002.  Used for Sturmian symbolic dynamics and first-return/cylinder facts.

**Berstel et al. 2009.**  J. Berstel, A. Lauve, C. Reutenauer, F. Saliola,
*Combinatorics on Words: Christoffel Words and Repetitions in Words*, CRM
Monograph Series Vol. 27, AMS, 2009.  Used for finite Christoffel words,
balanced necklaces, and rational mechanical words.

**Hardy--Wright 2008.**  G. H. Hardy and E. M. Wright, *An Introduction to the
Theory of Numbers*, 6th ed., Oxford University Press, 2008.  Used for Farey
neighbors, continued fractions, and denominator-exclusion facts.
