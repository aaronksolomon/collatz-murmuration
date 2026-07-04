# ABC Layer 2 — Main Results

Date: 2026-07-04  
Source ledger: [`abc-layer2-work-v2.md`](./abc-layer2-work-v2.md)

This document collects the algebraic results from the Layer 2 push (sessions
2026-07-03 to 2026-07-04).  Only results that are algebraically established or
strongly supported are included.  Numerical observations are referenced briefly
as evidence or as motivation for the theorem targets.

The setting throughout is:

```math
p = P+2,
\qquad
b = p+h,
\qquad
t = 2,
\qquad
\mu = \frac{2^P}{\Pi_*} + \epsilon,
\qquad
\chi = \frac{C_*}{\Pi_*},
```

where $P/Q$ is a continued-fraction parent, $(P, \Pi_*, C_*)$ is the fixed
parent-anchor segment $2\to p$, and $\epsilon$ is the centered-gate parameter.
Layer 1 / 1.5 results R1–R12 and the handoff object are recorded in
[`abc-layer1-results.md`](./abc-layer1-results.md).

---

## L2-R1 — Gate-Gap and Integer-Slack Equivalence

For a center lower comparison between active phase $p$ and comparison phase $t$
with $A_{p,t} > 0$, define the **center gate gap**

```math
\Gamma^{\mathrm{ctr}}_{p,t} = \alpha^{\mathrm{ctr}}_{p,t} - \beta_p.
```

Then

```math
\Gamma^{\mathrm{ctr}}_{p,t}
=
\left\lceil -\frac{\Phi^{\mathbb Z}_{p,t}}{A_{p,t}} \right\rceil.
```

In particular, for the center-to-cap candidate (center lower, cap upper):

```math
\Gamma^{\mathrm{ctr}}_{p,t} \le 0
\iff
\Phi^{\mathbb Z}_{p,t} \ge 0.
```

Thus $\Gamma$ is the gate-sign condition and $\Phi^{\mathbb Z}$ is the unrounded
integer slack numerator.  They are the same obstruction, not independent
diagnostics.

**Status**: Proved (algebraic identity from the endpoint definitions).

---

## L2-R2 — Parent-Anchor Clearance Formula and Obstruction Ladder

For the canonical parent-anchor candidate $p = P+2$, $t = 2$, define the
**normalized real clearance**

```math
\Psi(h)
=
\left(\frac{2^P}{\Pi_*} + \epsilon\right) m_A
- x_2
- \frac{C_*}{\Pi_*}
=
\mu m_A - x_2 - \chi.
```

The real and integer slacks satisfy

```math
\Phi^{\mathbb R}_{P+2,2} = \Pi_p \Pi_2 \Psi(h),
\qquad
\Phi^{\mathbb Z}_{P+2,2} = \Pi_p \Pi_2 \Psi(h) - A_{P+2,2}\theta_p,
\quad
0 \le \theta_p < 1,
```

where $\theta_p$ is the fractional cap-floor loss.  Therefore

```math
\Psi(h) < 0
\Longrightarrow
\Phi^{\mathbb Z}_{P+2,2} < 0
\Longrightarrow
\Gamma^{\mathrm{ctr}}_{P+2,2} > 0
\Longrightarrow
\alpha^{\mathrm{ctr}}_p > \beta_p.
```

This is the **obstruction ladder**: real clearance negativity implies integer
gate closure, which implies the active interval is empty before selector
filtering.

**Status**: Proved (algebraic derivation from R12 of Layer 1 and L2-R1).

---

## L2-R3 — Profile Cyclic Affine Recurrence

The normalized profile $x_j = \rho_j / D$, $D = 2^n - 3^u$, satisfies

```math
x_{j+1} = a_j x_j + b_j,
\qquad
a_j = \frac{1 + 2w_j}{2} \in \left\{\tfrac{1}{2}, \tfrac{3}{2}\right\},
\qquad
b_j = \frac{w_j}{2},
```

where $w_j \in \{0,1\}$ is the AB mechanical word.  The transport products are

```math
R_{i \to j} = \prod_{k=i}^{j-1} a_k = \frac{3^{o_{i,j}}}{2^{\ell_{i,j}}}.
```

The cyclic product satisfies $R_{\mathrm{cyc}} = 3^u/2^n < 1$, giving

```math
x_2 = \frac{S_{\mathrm{cyc}}}{1 - R_{\mathrm{cyc}}},
```

and every **pairwise height** has the Green form

```math
x_2 - x_t
=
(1 - R_{2,t})\frac{S_{\mathrm{cyc}}}{1 - R_{\mathrm{cyc}}} - S_{2,t}.
```

**Status**: Proved (standard cyclic affine recurrence; Green form is a direct
consequence).

---

## L2-R4 — Positive-Defect Response Equation

Compare a baseline profile $x^0$ (at row $(n,u)$) with a positive-defect
profile $x^\Delta$ (at row $(n, u-\Delta)$).  Set

```math
z_j = x_j^\Delta - x_j^0.
```

The two profiles satisfy cyclic affine recurrences with coefficient sequences
$a^0$ and $a^\Delta$.  Subtracting gives the **inhomogeneous cyclic recurrence**

```math
z_{j+1} = a_j^\Delta z_j + F_j^\Delta,
\qquad
F_j^\Delta = (w_j^\Delta - w_j^0)\!\left(x_j^0 + \tfrac{1}{2}\right).
```

The forcing is supported **exactly on AB word-flip positions** $S_\Delta = \{k :
w_k^\Delta \ne w_k^0\}$.  The cyclic solution is

```math
z_j
=
\frac{1}{1 - A_\Delta}
\sum_k R^\Delta_{k+1 \to j} F_k^\Delta,
\qquad
A_\Delta = \frac{3^{u-\Delta}}{2^n} < 1.
```

Writing $z = G_\Delta F^\Delta$ for the cyclic Green operator, every pairwise
response satisfies

```math
(x_2^\Delta - x_t^\Delta) - (x_2^0 - x_t^0)
=
z_2 - z_t
=
\sum_k \bigl(G_\Delta(2,k) - G_\Delta(t,k)\bigr) F_k^\Delta.
```

**Status**: Proved (algebraic derivation from the recurrence and standard cyclic
inversion).

---

## L2-R5 — Old-Minimizer Witness Bound

Let $r_0 \in \arg\min_t x_t^0$ with baseline minimum $m_A^0 = x_{r_0}^0$.
Since $m_A^\Delta = \min_t x_t^\Delta \le x_{r_0}^\Delta$, one has the
**old-minimizer witness bound**

```math
y_2^\Delta = x_2^\Delta - m_A^\Delta
\ge
x_2^\Delta - x_{r_0}^\Delta
=
y_2^0 + (z_2 - z_{r_0}).
```

This avoids tracking the new minimizer: the old minimizer serves as a fixed
witness phase.

**Status**: Proved (follows from $m_A^\Delta \le x_{r_0}^\Delta$).

---

## L2-R6 — Exact Three-Term Clearance Decomposition

Define the **new-minimum drop** below the old witness phase:

```math
\sigma_\Delta = x_{r_0}^\Delta - m_A^\Delta \ge 0.
```

Then $m_A^\Delta = m_A^0 + z_{r_0} - \sigma_\Delta$ and $x_2^\Delta = x_2^0 +
z_2$.  Substituting into the direct clearance formula gives the **exact identity**

```math
\Psi_\Delta
=
\Psi_0
+ (\mu_\Delta - \mu_0) m_A^0
- (z_2 - \mu_\Delta z_{r_0})
- \mu_\Delta \sigma_\Delta
- (\chi_\Delta - \chi_0).
```

Equivalently, with the **transport-corrected closure contribution**

```math
\mathcal C_\Delta
=
(z_2 - \mu_\Delta z_{r_0})
+
\mu_\Delta \sigma_\Delta
+
(\chi_\Delta - \chi_0)
-
(\mu_\Delta - \mu_0) m_A^0,
```

one has the exact identity

```math
\Psi_\Delta = \Psi_0 - \mathcal C_\Delta,
\qquad
\Psi_\Delta < 0
\iff
\mathcal C_\Delta > \Psi_0.
```

**Status**: Proved (algebraic identity; verified on the $(1997,1259)$ panel
with transport-corrected residual zero on all 9 sampled cells).

---

## L2-R7 — Tropical Minimum Form of $\sigma_\Delta$

Define baseline gaps $g_s^0 = x_s^0 - m_A^0 \ge 0$.  The new-minimum drop has
the exact **tropical form**

```math
\sigma_\Delta
=
\max_s \left(z_{r_0} - z_s - g_s^0\right).
```

Since $z = G_\Delta F^\Delta$, this is

```math
\sigma_\Delta
=
\max_s
\left(
\sum_k \bigl(G_\Delta(r_0,k) - G_\Delta(s,k)\bigr) F_k^\Delta
- g_s^0
\right).
```

Thus $\sigma_\Delta$ is a tropical maximum of Green contrasts, not an
independent object.  The phase $s$ achieving the maximum is the new minimizer
$r_\Delta$ (when the maximum is unique).

**Status**: Proved (algebraic identity from $\sigma_\Delta = x_{r_0}^\Delta -
m_A^\Delta = x_{r_0}^\Delta - \min_s x_s^\Delta$).

---

## L2-R8 — Unified Word-Perturbation Obstruction Functional

The three terms of $\mathcal C_\Delta$ have the following interpretation in
terms of the word perturbation $w^0 \to w^\Delta$:

1. **Global linear Green response**: $G_{\mathrm{prof}} = z_2 - \mu_\Delta z_{r_0}$, a linear
   functional of the word-flip forcing via $z = G_\Delta F^\Delta$.

2. **Tropical minimum response**: $\mu_\Delta \sigma_\Delta = \mu_\Delta
   \max_s(z_{r_0} - z_s - g_s^0)$, a tropical maximum of pairwise Green contrasts.

3. **Local transport cocycle**: $T_{\mathrm{drift}} = (\chi_\Delta - \chi_0) -
   (\mu_\Delta - \mu_0) m_A^0$, the change in parent-anchor transport induced by
   the segment-word perturbation.

All three are induced by the same word perturbation.  The unified functional is

```math
\mathcal C_\Delta = G_{\mathrm{prof}} + \mu_\Delta \sigma_\Delta + T_{\mathrm{drift}}.
```

Channel closure $\Psi_\Delta < 0$ is equivalent to $\mathcal C_\Delta > \Psi_0$.

The observed roles on the small-row panel are:
- $G_{\mathrm{prof}}$: usually negative (profile resistance);
- $\mu_\Delta \sigma_\Delta$: consistently positive, main closure driver;
- $T_{\mathrm{drift}}$: nonzero, sometimes decisive for marginal cases.

**Status**: Proved as an algebraic identity (L2-R6).  Component roles are
numerical observation on the $(1997,1259)$ panel.

---

## L2-R9 — Transport Cocycle Formula

For a segment word $v = (v_0, \ldots, v_{L-1})$, $v_i \in \{0,1\}$, the
composition of one-step transports $T_{v_i}(q) = (2q - v_i)/3^{v_i}$ gives

```math
q_{\mathrm{out}}
=
\frac{2^L q_{\mathrm{in}} - C(v)}{\Pi(v)},
\qquad
\Pi(v) = 3^{O(v)},
\quad
O(v) = \sum_i v_i.
```

The transport constant is the **finite cocycle**

```math
C(v) = \sum_{i=0}^{L-1} v_i \, 2^i \, 3^{O_i^{\mathrm{after}}(v)},
\qquad
O_i^{\mathrm{after}}(v) = \sum_{s > i} v_s.
```

For the parent-anchor segment $2 \to p$ of length $P$, $\Pi_* = \Pi(v)$ and
$C_* = C(v)$.  The transport-drift term is therefore

```math
T_{\mathrm{drift}}
=
\frac{C(v^\Delta) - C(v^0)}{\Pi(v^\Delta)}
-
\left(
\frac{2^P}{\Pi(v^\Delta)} - \frac{2^P}{\Pi(v^0)} + \epsilon_\Delta - \epsilon_0
\right) m_A^0,
```

which simplifies when $\Pi(v^\Delta) = \Pi(v^0) = \Pi_*$ to

```math
T_{\mathrm{drift}}
=
\frac{C(v^\Delta) - C(v^0)}{\Pi_*}
- (\epsilon_\Delta - \epsilon_0) m_A^0.
```

**Status**: Proved (algebraic consequence of transport composition).

---

## L2-R10 — Repointing Identity

For any positive-defect minimizer $r_\Delta \in \arg\min_s x_s^\Delta$, the
tropical maximum in $\sigma_\Delta$ is attained at $s = r_\Delta$, up to ties.
Hence

```math
\sigma_\Delta = z_{r_0} - z_{r_\Delta} - g_{r_\Delta}^0.
```

Substituting into $\mathcal C_\Delta$ cancels the old-minimizer response, giving
the **repointed obstruction**:

```math
\mathcal C_\Delta
=
z_2 - \mu_\Delta z_{r_\Delta}
- \mu_\Delta g_{r_\Delta}^0
+ T_{\mathrm{drift}}.
```

Hence the **repointed closure inequality** is

```math
\Psi_\Delta < 0
\iff
z_2 - \mu_\Delta z_{r_\Delta} + T_{\mathrm{drift}}
>
\Psi_0 + \mu_\Delta g_{r_\Delta}^0.
```

This is the current preferred theorem-facing form on panels where $r_\Delta$ is
identified.

**Status**: Proved algebraically for any chosen positive-defect minimizer
$r_\Delta$. The reflected law identifying that minimizer as
$r_\Delta = p + \kappa - h$ is numerical evidence / theorem target; see L2-R16
and the Numerical Evidence section.

---

## L2-R11 — Witness Version of the Repointed Inequality

For any fixed **witness phase** $s_*$, since $\sigma_\Delta \ge S(s_*)$ where

```math
S(s) = z_{r_0} - z_s - g_s^0
```

is the **switch margin**, one has the sufficient closure criterion

```math
z_2 - \mu_\Delta z_{s_*} + T_{\mathrm{drift}}
>
\Psi_0 + \mu_\Delta g_{s_*}^0
\Longrightarrow
\Psi_\Delta < 0.
```

A phase $s$ beats the old minimizer exactly when $S(s) > 0$, i.e., when
positive defect lowers $x_s$ relative to $x_{r_0}$ by more than its baseline
gap $g_s^0$.

**Status**: Proved (lower bound $\mathcal C_\Delta \ge z_2 - \mu_\Delta z_{s_*} - \mu_\Delta g_{s_*}^0 + T_{\mathrm{drift}}$ follows from $\sigma_\Delta \ge S(s_*)$).

---

## L2-R12 — Moving Two-Arc Kernel

For any target phase $s_h$ (depending on entrance $h$), the repointed Green
contrast has the exact form

```math
z_2 - \mu_\Delta z_{s_h}
=
\frac{1}{1 - A_\Delta} \sum_k K_h(k) F_k^\Delta,
```

where the **moving kernel** is

```math
K_h(k) = R^\Delta_{k+1 \to 2} - \mu_\Delta R^\Delta_{k+1 \to s_h}.
```

The cut phases $2$ and $s_h$ split the cycle into two arcs.  Writing $R_h =
R^\Delta_{2 \to s_h}$:

- On the arc $s_h \to 2$ (i.e., $k+1$ on that arc):
  $K_h(k) = R^\Delta_{k+1 \to 2}(1 - \mu_\Delta R_h)$.

- On the arc $2 \to s_h$ (i.e., $k+1$ on that arc):
  $K_h(k) = R^\Delta_{k+1 \to s_h}\!\left(\tfrac{A_\Delta}{R_h} - \mu_\Delta\right)$.

Thus $K_h(k)$ has **constant sign on each arc**.

**Status**: Proved (algebraic factorization of the cyclic Green kernel at the
cut $\{2, s_h\}$).

---

## L2-R13 — Two-Arc Factorization and Good-Sign Regime

Define the **arc sign scalar**

```math
B_h = \mu_\Delta R_h = \mu_\Delta R^\Delta_{2 \to s_h}.
```

The two sign constants are

```math
C_I(h) = 1 - B_h,
\qquad
C_{II}(h) = \mu_\Delta\!\left(\frac{A_\Delta}{B_h} - 1\right).
```

The **good-sign regime** $A_\Delta < B_h < 1$ gives exactly

```math
C_I(h) > 0,
\qquad
C_{II}(h) < 0.
```

In this regime, define $N_{II}(h) = -M_{II}(h)$. If the transported source
masses are aligned so that $M_I(h) \ge 0$ and $N_{II}(h) \ge 0$, then using the
exact transported source masses

```math
M_I(h) = \sum_{k+1 \in (s_h \to 2)} R^\Delta_{k+1 \to 2} F_k^\Delta,
\qquad
M_{II}(h) = \sum_{k+1 \in (2 \to s_h)} R^\Delta_{k+1 \to s_h} F_k^\Delta,
```

the repointed contrast factors as

```math
(1 - A_\Delta)(z_2 - \mu_\Delta z_{s_h})
=
(1 - B_h) M_I(h)
+
\mu_\Delta\!\left(1 - \frac{A_\Delta}{B_h}\right) N_{II}(h).
```

The **closure inequality in exact arc form** becomes

```math
(1 - B_h) M_I(h)
+
\mu_\Delta\!\left(1 - \frac{A_\Delta}{B_h}\right) N_{II}(h)
>
(1 - A_\Delta)\!\left(\Psi_0 + \mu_\Delta g_{s_h}^0 - T_{\mathrm{drift}}\right).
```

**Note**: the arc masses $M_I, N_{II}$ are not raw flip counts.  They are
exponentially transported Green source masses.  Numerical checks confirm that
raw flip-count alignment is insufficient.

**Status**: The two-arc factorization and good-sign sign pattern are proved
algebraically.  The transported source-mass alignment assumptions
$M_I(h)\ge0$ and $N_{II}(h)\ge0$ are theorem targets / numerical structure.

---

## L2-R14 — Reflected Interval Product Formula for $B_h$

Using the parent-anchor segment identity $\mu_\Delta = 2^P/\Pi_* + \epsilon_\Delta
= 1/R^\Delta_{2 \to p} + \epsilon_\Delta$ and the factorization $R^\Delta_{2 \to s_h}
= R^\Delta_{2 \to p} R^\Delta_{p \to s_h}$, one has

```math
B_h = R^\Delta_{p \to s_h} + \epsilon_\Delta R^\Delta_{2 \to s_h}.
```

Up to the small centered-gate correction $\epsilon_\Delta R^\Delta_{2 \to s_h}$,
$B_h$ equals the **reflected interval product** $R^\Delta_{p \to s_h}$.

At leading order in the centered-gate correction, the good-sign regime
$A_\Delta < B_h < 1$ is explained by the two-sided arc-contraction conditions

```math
R^\Delta_{p \to s_h} < 1,
\qquad
R^\Delta_{s_h \to p} < 1.
```

Since $A_\Delta = R^\Delta_{p \to s_h} R^\Delta_{s_h \to p}$, the lower bound
$A_\Delta < B_h$ is eased by the positive centered-gate correction and follows
at leading order from the complementary contraction $R^\Delta_{s_h \to p} < 1$.
The upper bound $B_h < 1$ requires the margin-corrected contraction
$R^\Delta_{p \to s_h} + \epsilon_\Delta R^\Delta_{2 \to s_h} < 1$.

**Status**: Proved (algebraic identity from transport product factorization).

---

## L2-R15 — Exponential Discrepancy Dictionary

For any cyclic interval $I = a \to b$ with length $\ell(I)$ and odd-step count
$O_\Delta(I) = \#\{j \in I : w_j^\Delta = 1\}$, define the **interval discrepancy**

```math
D_\Delta(I) = O_\Delta(I) - \alpha \,\ell(I),
\qquad
\alpha = \log_3 2.
```

Then

```math
R^\Delta_{a \to b} = 3^{D_\Delta(a \to b)},
\qquad
R^\Delta_{a \to b} < 1
\iff
D_\Delta(a \to b) < 0.
```

The two-sided arc-contraction condition (good-sign regime at leading order) is
therefore exactly **two-sided negative interval discrepancy**:

```math
D_\Delta(p \to s_h) < 0,
\qquad
D_\Delta(s_h \to p) < 0.
```

With $L_h = \ell(p \to s_h)$ and $O_h = O_\Delta(p \to s_h)$, this is the
count-window condition

```math
u - \Delta - \alpha(n - L_h) < O_h < \alpha L_h.
```

Setting $\eta_\Delta = \alpha - (u-\Delta)/n > 0$ and mechanical discrepancy
$E_h = O_h - L_h(u-\Delta)/n$, the good-sign regime at leading order becomes

```math
-\eta_\Delta(n - L_h) < E_h < \eta_\Delta L_h.
```

This is an AB/Sturmian balance condition on the reflected interval: bounded
Sturmian discrepancy must lie inside the near-critical negative-drift window.
The observed/heuristic interpretation is that larger rows stabilize when the
drift margins dominate the Sturmian discrepancy bound.

**Status**: Proved for the discrepancy dictionary and leading-order
arc-contraction equivalences.  Exact good-sign requires the centered-gate
correction from L2-R14.

---

## L2-R16 — Reflected Minimizer Law / Theorem Target

On all tested positive-defect parent-anchor panels, the positive-defect minimizer
satisfies

```math
r_\Delta = p + \kappa - h \pmod n,
\qquad
b = p+h,
\qquad
r_\Delta + b = 2p + \kappa \pmod n,
```

for a row-dependent constant $\kappa$.  This is the central structural theorem
target emerging from the Layer 2 push.

This result should be distinguished from L2-R10: the fact that any
positive-defect minimizer $r_\Delta$ attains the tropical maximum in
$\sigma_\Delta$ is algebraic; the reflected formula identifying that minimizer
as $p+\kappa-h$ is numerical evidence / theorem target.

**Status**: Numerical evidence / theorem target.  Verified on all tested cells
in the panels listed below.

---

## Numerical Evidence for L2-R16

On all tested positive-defect parent-anchor panels ($325 + 130$ samples across
the panels listed below), the positive-defect minimizer satisfies

```math
r_\Delta = p + \kappa - h \pmod{n},
\qquad
b = p+h,
\qquad
r_\Delta + b = 2p + \kappa \pmod{n},
```

for a row-dependent constant $\kappa$.  Separately, as in L2-R7/L2-R10, any
positive-defect minimizer $r_\Delta$ algebraically attains the tropical argmax.
The numerical content here is the reflected formula identifying that minimizer
as $p+\kappa-h$.  This holds:

- on all 325 cells of the $(84/53, 1054/665)$-parent h64 panel at rows
  $(149,93)$, $(485,305)$, $(1997,1259)$, $(3929,2477)$, $(7205,4545)$;
- on all 130 cells of the extended $1054/665$-parent panel at rows
  $(1539,970)$, $(4701,2965)$.

The reflected minimizer is therefore a serious Layer 2 structural object.  The
reflected relation holds at a scale below where closure is universal, confirming
that it is structurally prior to closure, not a consequence of it.

The good-sign regime $A_\Delta < B_h < 1$ holds on most but not all tested
cells (115/130 on the extended panel; failures concentrated in small rows).
The named **boundary cancellation case** $(4701,2965)$, $h=32$ has the
reflected minimizer and good-sign cut, but closure fails due to large
transport-drift cancellation correlated with a $\Pi$-change event.

**Status**: Numerical evidence.  Not yet proved.

---

## Theorem Targets T1–T5

The current Layer 2 program has been narrowed to the following linked theorem
targets.

**T1. Reflected Minimizer Theorem.**
On the same-cylinder positive-defect parent-anchor handoff class, the
positive-defect minimizer satisfies

```math
r_\Delta = p + \kappa - h \pmod{n}
```

for a row-dependent constant $\kappa$.

**T2. Reflected Interval-Balance / Good-Sign Theorem.**
The reflected arc-contraction condition $A_\Delta < B_h < 1$ holds at least
beyond a finite small-row regime, as an AB/Sturmian count inequality on the
reflected window (L2-R15).

**T3. Exponential Transported Source-Mass Bound.**
Closure is controlled by the exponential Green-transport-weighted arc masses
$M_I$, $N_{II}$ of L2-R13, not by raw flip counts.  The aligned transported
mass plus transport drift dominates the baseline gap and clearance cost.

**T4. Transport-Spike / $\Pi$-Change Classification.**
Large $T_{\mathrm{drift}}$ events are tied to $\Pi$-change or segment-word-flip
events in the parent-anchor segment.  The cocycle formula (L2-R9) should give
an explicit local bound on spike magnitude.

**T5. Small-Row Boundary-Cancellation / Finite-Exception Handling.**
Cases like $(4701,2965)$, $h=32$ should either disappear by scale (the closure
inequality holds for all sufficiently large rows) or be finitely auditable by
direct inspection.

---

## Layer 2 to T1–T5 Proof Obligations

The current Layer 2 platform (L2-R1 through L2-R15 plus numerical L2 evidence)
reduces the admissibility obstruction to:

```text
positive-defect parent-anchor obstruction
  = reflected minimizer geometry (T1)
    + reflected interval balance (T2)
    + exponential Green-weighted word-flip response (T3)
    + transport spike / Pi-change control (T4)
    + small-row finite exception handling (T5).
```

The determinant-one baseline lemmas (A1 / A2 from the ledger) remain the
complementary target: A1 is primarily Layer 1 / 1.5 algebra (R5, R6 of Layer 1
results), and A2 (channel opening $\Psi_0 \le 0$) is the first genuinely
Layer 2 inequality for the determinant-one branch.
