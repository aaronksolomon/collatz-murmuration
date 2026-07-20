# ABC Layer 2 — Main Results

Date: 2026-07-06 (updated; original 2026-07-04)  
Source ledgers: [`abc-layer2-work.md`](./abc-layer2-work.md),
[`abc-layer2-work-02.md`](./abc-layer2-work-02.md),
[`abc-layer2-work-03.md`](./abc-layer2-work-03.md)

Notation repair (2026-07-17): the Layer 1 mechanical support gap imported by
Layer 2 is written $\mathfrak g_j$. Earlier ledgers and archived proofs use
$g_j$ for the same support gap. Plain $g_j$ is reserved in current IA
documents for the closure gap $(R_j-X_j)/H$. Local baseline-clearance gaps
$h_A^0(s)=x_s^0-m_A^0$ in R7 and related results are centered baseline heights;
earlier Layer 2 results and ledgers call the same quantity $g_s^0$. In R24,
$\widehat H_t=H_{i_h+t}$ is the reindexed additive run source; earlier results
and ledgers use $h_t$ for that source.
The AB parent-anchor admissibility interval is $\mathcal A_p$, while
$\mathcal M_p$ is reserved for the selector harmful-middle interval; older
Layer 2 and selector documents may use $H_p$ for either object.
The comparison height is $h_A^{\mathrm{cmp}}(t)=x_t-(1+\epsilon)m_A$;
earlier Layer 1/2 results and ledgers use $h_t$.

> **Scope note (2026-07-09).**  These results establish a conditional
> obstruction inside the parent-anchor channel derived from the AB mechanical
> word for selected near-critical row families.  The obstruction applies to the
> mechanical AB necklace and its rooted rotations in those families.  It has
> not been proved for non-AB words in the same row and is therefore not a
> cycle exclusion for arbitrary integer-cycle candidates.  The missing
> cycle-import bridge — showing that a hypothetical cycle word falls inside an
> obstructed channel — is an open problem.  See
> [`integer-admissibility-directions.md`](../../integer-admissibility-directions.md)
> for the corrected framing
> and planned research directions.

> **Canonical-proof reconciliation (2026-07-15).**  This results sequence and
> the later proof-sequence extraction present Lemma N and Lemma P as proved.
> The canonical merged proof has not yet integrated and hypothesis-audited
> those arguments and continues to list N.a, N.b, and P.a as debts.  Their
> repository status is therefore “claimed proved in later extraction;
> canonical integration audit pending.”  LB, B0, and TC remain open or
> conditional, and no unconditional AB exclusion follows from this file.

This document collects the algebraic results from the Layer 2 push (sessions
2026-07-03 to 2026-07-06).  Only results that are algebraically established or
strongly supported are included.  Numerical observations are referenced briefly
as evidence or as motivation for the theorem targets.

The document is a single results sequence, L2-R1 through L2-R33, in dependency
order: gate and clearance algebra (R1–R2), profile response and clearance
decomposition (R3–R11), two-arc / reflected-interval machinery (R12–R16),
compression of the reflected-minimizer problem to the `A -> B` run skeleton
(R17–R25), the Sturmian / Christoffel endpoint-root program (R26–R28), and
the work-03 endpoint-root closure reduction (R29–R33).
Every result carries a compact derivation with a ledger pointer.
Program-level material — proof-chain sequencing, theorem targets, numerical
support, and proof debts / planning — is collected in the **Commentary**
section at the very end.  Results no longer used in the proof chain as
expressed are marked **Superseded**, with the superseding result named.
Status tags follow the taxonomy of the timestamped safeguard note
[`safeguard-note-2026-07-05.md`](../../archive/safeguard-note-2026-07-05.md)
(Proved / Certified / Data-supported / Open / Falsified / Superseded).

The setting throughout is:

```math
p = U_{\mathrm{par}}+2,
\qquad
b = p+h,
\qquad
t = 2,
\qquad
\mu = \frac{2^{U_{\mathrm{par}}}}{\Pi_*} + \epsilon,
\qquad
\chi = \frac{C_*}{\Pi_*},
```

where $U_{\mathrm{par}}/V_{\mathrm{par}}$ is a continued-fraction parent,
$(U_{\mathrm{par}}, \Pi_*, C_*)$ is the fixed parent-anchor segment $2\to p$,
and $\epsilon$ is the centered-gate parameter.
Layer 1 results R1–R12 and the handoff object are recorded in
[`abc-layer1-results.md`](../layer1/abc-layer1-results.md).

**Row-count convention.**  In the first Layer 2 ledger, the baseline row is
written $(n,u)$ and the positive-defect comparison row is
$(n,u_\Delta)$ with $u_\Delta = u-\Delta$.  The second ledger often works only
with the positive-defect AB word and writes its one-count as $u$.  This results
file uses $u_\Delta$ whenever a formula refers to the positive-defect row inside
the unified baseline-vs-positive notation.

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

**Derivation** (ledger §§15.2, 16.1).  With $A_{p,t} > 0$, the cleared center
lower comparison reads $A_{p,t} Q \ge \Pi_t \Pi_p h_A^{\mathrm{cmp}}(t) - B_{p,t}$, so the center
lower endpoint is
$\alpha^{\mathrm{ctr}}_{p,t} = \lceil (\Pi_t\Pi_p h_A^{\mathrm{cmp}}(t) - B_{p,t})/A_{p,t} \rceil$.
Since $\beta_p \in \mathbb Z$, it can be moved inside the ceiling:

```math
\Gamma^{\mathrm{ctr}}_{p,t}
=
\left\lceil
\frac{\Pi_t\Pi_p h_A^{\mathrm{cmp}}(t) - B_{p,t} - A_{p,t}\beta_p}{A_{p,t}}
\right\rceil
=
\left\lceil -\frac{\Phi^{\mathbb Z}_{p,t}}{A_{p,t}} \right\rceil,
```

using the Layer 1 R12 definition
$\Phi^{\mathbb Z}_{p,t} = A_{p,t}\beta_p + B_{p,t} - \Pi_t\Pi_p h_A^{\mathrm{cmp}}(t)$.  Since
$A_{p,t} > 0$, $\lceil -\Phi^{\mathbb Z}/A_{p,t} \rceil \le 0 \iff
\Phi^{\mathbb Z} \ge 0$.

**Status**: Proved (algebraic identity from the endpoint definitions).

---

## L2-R2 — Parent-Anchor Clearance Formula and Obstruction Ladder

For the canonical parent-anchor candidate
$p = U_{\mathrm{par}}+2$, $t = 2$, define the
**normalized real clearance**

```math
\Psi(h)
=
\left(\frac{2^{U_{\mathrm{par}}}}{\Pi_*} + \epsilon\right) m_A
- x_2
- \frac{C_*}{\Pi_*}
=
\mu m_A - x_2 - \chi.
```

The real and integer slacks satisfy

```math
\Phi^{\mathbb R}_{U_{\mathrm{par}}+2,2} = \Pi_p \Pi_2 \Psi(h),
\qquad
\Phi^{\mathbb Z}_{U_{\mathrm{par}}+2,2}
= \Pi_p \Pi_2 \Psi(h) - A_{U_{\mathrm{par}}+2,2}\theta_p,
\quad
0 \le \theta_p < 1,
```

where $\theta_p$ is the fractional cap-floor loss.  Therefore

```math
\Psi(h) < 0
\Longrightarrow
\Phi^{\mathbb Z}_{U_{\mathrm{par}}+2,2} < 0
\Longrightarrow
\Gamma^{\mathrm{ctr}}_{U_{\mathrm{par}}+2,2} > 0
\Longrightarrow
\alpha^{\mathrm{ctr}}_p > \beta_p.
```

This is the **obstruction ladder**: real clearance negativity implies integer
gate closure, which implies the active interval is empty before selector
filtering.

**Derivation** (ledger §16.2).  The parent-anchor transport gives
$q_2(Q) = (2^{U_{\mathrm{par}}} q_p(Q) - C_*)/\Pi_*$; at the real cap endpoint
$q_p(Q_p^{\mathrm{cap}}) = m_A$, hence
$q_2(Q_p^{\mathrm{cap}})
= (2^{U_{\mathrm{par}}} m_A - C_*)/\Pi_*$.  With the normalized
clearance defined as
$\Psi(h) = q_2(Q_p^{\mathrm{cap}}) - x_2 + \epsilon m_A$, expanding gives
$\Psi = \mu m_A - x_2 - \chi$.  Clearing denominators gives
$\Phi^{\mathbb R} = \Pi_p \Pi_2 \Psi$, and replacing the real cap endpoint by
its floor $\beta_p = \lfloor Q_p^{\mathrm{cap}} \rfloor$ costs the fractional
term $A_{U_{\mathrm{par}}+2,2}\,\theta_p$ with
$\theta_p = Q_p^{\mathrm{cap}} - \beta_p \in [0,1)$, giving
$\Phi^{\mathbb Z}
= \Pi_p \Pi_2 \Psi - A_{U_{\mathrm{par}}+2,2}\theta_p$.  Since
$A_{U_{\mathrm{par}}+2,2}\theta_p \ge 0$, $\Psi < 0 \Rightarrow \Phi^{\mathbb Z} < 0
\Rightarrow \Gamma^{\mathrm{ctr}} > 0$ by L2-R1.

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

**Derivation** (ledger §19.1).  For $w_j = 0$ the step is $x \mapsto x/2$,
giving $(a_j, b_j) = (1/2, 0)$; for $w_j = 1$ it is $x \mapsto (3x+1)/2$,
giving $(3/2, 1/2)$; both match $a_j = (1+2w_j)/2$, $b_j = w_j/2$.  Iterating
gives $x_j = R_{i \to j} x_i + S_{i \to j}$ with
$R_{i \to j} = \prod a_k = 3^{o_{i,j}}/2^{\ell_{i,j}}$.  One full cycle from
phase 2 gives $x_2 = R_{\mathrm{cyc}} x_2 + S_{\mathrm{cyc}}$ with
$R_{\mathrm{cyc}} = 3^u/2^n < 1$, hence
$x_2 = S_{\mathrm{cyc}}/(1 - R_{\mathrm{cyc}})$.  Transporting to any phase
$t$, $x_t = R_{2,t} x_2 + S_{2,t}$, so
$x_2 - x_t = (1 - R_{2,t})\,x_2 - S_{2,t}$, which is the Green form.  Since
$y_2 = x_2 - m_A = \max_t (x_2 - x_t)$, the global-minimum problem reduces to
pairwise Green responses.

**Status**: Proved (standard cyclic affine recurrence; Green form is a direct
consequence).

---

## L2-R4 — Positive-Defect Response Equation

Compare a baseline profile $x^0$ (at row $(n,u)$) with a positive-defect
profile $x^\Delta$ (at row $(n, u_\Delta)$, $u_\Delta=u-\Delta$).  Set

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
A_\Delta = \frac{3^{u_\Delta}}{2^n} < 1.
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

**Derivation** (ledger §19.2).  Subtracting the two cyclic recurrences
$x^\Delta_{j+1} = a^\Delta_j x^\Delta_j + b^\Delta_j$ and
$x^0_{j+1} = a^0_j x^0_j + b^0_j$ gives
$z_{j+1} = a^\Delta_j z_j + (a^\Delta_j - a^0_j) x^0_j + (b^\Delta_j - b^0_j)$;
with $a_j = (1+2w_j)/2$ and $b_j = w_j/2$, both coefficient differences are
proportional to the word flip:
$(a^\Delta_j - a^0_j) x^0_j + (b^\Delta_j - b^0_j)
= (w^\Delta_j - w^0_j)(x^0_j + \tfrac12) = F^\Delta_j$.  Iterating once around
the cycle from $j$ gives
$z_j = A_\Delta z_j + \sum_k R^\Delta_{k+1 \to j} F^\Delta_k$, and
$A_\Delta < 1$ yields the cyclic solution; the pairwise response formula
follows by subtraction at the two phases.

**Status**: Proved (algebraic derivation from the recurrence and standard cyclic
inversion).

---

## L2-R4A — Arbitrary Same-Row Green Response

Fix two rooted words $w,A\in\{0,1\}^n$ in the same row $(n,u)$, and let their
cyclic profiles be $X^w$ and $X^A$.  Write

```math
z_j=X_j^w-X_j^A,
\qquad
a_j^w=\frac{1+2w_j}{2},
\qquad
A_*=\prod_{j=0}^{n-1}a_j^w=\frac{3^u}{2^n}.
```

Then the exact profile difference satisfies

```math
z_{j+1}=a_j^wz_j+F_j,
\qquad
F_j=(w_j-A_j)\left(X_j^A+\frac12\right).
```

For the forward cyclic transport product

```math
R^w_{r\to s}=\prod_{i\in(r\to s)}a_i^w,
```

the unique cyclic solution is

```math
X_j^w-X_j^A
=
\frac{1}{1-A_*}
\sum_{k=0}^{n-1}
R^w_{k+1\to j}
(w_k-A_k)\left(X_k^A+\frac12\right).
```

The homogeneous transport is therefore supplied by the candidate word $w$,
while the mismatch forcing is expressed entirely in the reference profile
$X^A$.  The identity applies to every aligned pair of same-row words; taking
$A$ to be a rooted rotation of the row's mechanical necklace gives the exact
same-row bridge response.

**Derivation.**  Subtract
$X_{j+1}^w=a_j^wX_j^w+w_j/2$ and
$X_{j+1}^A=a_j^AX_j^A+A_j/2$.  Since
$a_j^w-a_j^A=w_j-A_j$, the displayed recurrence follows.  One cyclic
iteration gives

```math
z_j=A_*z_j+\sum_kR^w_{k+1\to j}F_k,
```

and $A_*\ne1$ because $2^n\ne3^u$.

**Status**: Proved.  Exact `Fraction` reconstruction is also regression-tested
for exhaustive small same-row pairs and both mismatch types in
`tests/test_probe_cycle_bridge.py`.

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

**Derivation** (ledger §19.3).  $m_A^\Delta = \min_t x_t^\Delta \le
x_{r_0}^\Delta$ gives

```math
y_2^\Delta
= x_2^\Delta - m_A^\Delta
\ge x_2^\Delta - x_{r_0}^\Delta
= (x_2^0 + z_2) - (x_{r_0}^0 + z_{r_0})
= y_2^0 + (z_2 - z_{r_0}),
```

using $x_{r_0}^0 = m_A^0$ in the last step.

**Status**: Superseded (underlying bound proved).  Superseded as a proof-chain
step by L2-R6 (exact three-term decomposition; this bound is the special case
obtained by dropping the nonnegative term $\mu_\Delta \sigma_\Delta$, cf.
ledger §21) and by L2-R11 (general witness form; this is the case
$s_* = r_0$).  Retained for provenance.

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

**Derivation** (ledger §§21.2, 22.1–22.2).  From
$x_{r_0}^\Delta = x_{r_0}^0 + z_{r_0} = m_A^0 + z_{r_0}$ and the definition of
$\sigma_\Delta$,

```math
m_A^\Delta = x_{r_0}^\Delta - \sigma_\Delta = m_A^0 + z_{r_0} - \sigma_\Delta,
\qquad
x_2^\Delta = x_2^0 + z_2.
```

Substituting into
$\Psi_\Delta = \mu_\Delta m_A^\Delta - x_2^\Delta - \chi_\Delta$ and
subtracting the baseline identity $\Psi_0 = \mu_0 m_A^0 - x_2^0 - \chi_0$
gives the stated exact identity; grouping the four non-$\Psi_0$ terms defines
$\mathcal C_\Delta$, and rearrangement gives
$\Psi_\Delta < 0 \iff \mathcal C_\Delta > \Psi_0$.

**Status**: Proved (algebraic identity; verified on the $(1997,1259)$ panel
with transport-corrected residual zero on all 9 sampled cells).

---

## L2-R7 — Tropical Minimum Form of $\sigma_\Delta$

Define centered baseline heights $h_A^0(s) = x_s^0 - m_A^0 \ge 0$.  The new-minimum drop has
the exact **tropical form**

```math
\sigma_\Delta
=
\max_s \left(z_{r_0} - z_s - h_A^0(s)\right).
```

Since $z = G_\Delta F^\Delta$, this is

```math
\sigma_\Delta
=
\max_s
\left(
\sum_k \bigl(G_\Delta(r_0,k) - G_\Delta(s,k)\bigr) F_k^\Delta
- h_A^0(s)
\right).
```

Thus $\sigma_\Delta$ is a tropical maximum of Green contrasts, not an
independent object.  The phase $s$ achieving the maximum is the new minimizer
$r_\Delta$ (when the maximum is unique).

**Derivation** (ledger §23.3).  $\sigma_\Delta = x_{r_0}^\Delta - \min_s
x_s^\Delta = \max_s (x_{r_0}^\Delta - x_s^\Delta)$, and each difference is

```math
x_{r_0}^\Delta - x_s^\Delta
=
(m_A^0 + z_{r_0}) - (x_s^0 + z_s)
=
z_{r_0} - z_s - h_A^0(s).
```

Substituting $z = G_\Delta F^\Delta$ gives the Green-contrast form.  The
maximizing phase is the new minimizer because maximizing
$x_{r_0}^\Delta - x_s^\Delta$ over $s$ is minimizing $x_s^\Delta$.

**Status**: Proved (algebraic identity from $\sigma_\Delta = x_{r_0}^\Delta -
m_A^\Delta = x_{r_0}^\Delta - \min_s x_s^\Delta$).

---

## L2-R8 — Unified Word-Perturbation Obstruction Functional

The three terms of $\mathcal C_\Delta$ have the following interpretation in
terms of the word perturbation $w^0 \to w^\Delta$:

1. **Global linear Green response**: $G_{\mathrm{prof}} = z_2 - \mu_\Delta z_{r_0}$, a linear
   functional of the word-flip forcing via $z = G_\Delta F^\Delta$.

2. **Tropical minimum response**: $\mu_\Delta \sigma_\Delta = \mu_\Delta
   \max_s(z_{r_0} - z_s - h_A^0(s))$, a tropical maximum of pairwise Green contrasts.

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

**Derivation** (ledger §23.4).  Regrouping of L2-R6: name the three variable
groups $G_{\mathrm{prof}} = z_2 - \mu_\Delta z_{r_0}$,
$\mu_\Delta \sigma_\Delta$ (tropical form by L2-R7), and
$T_{\mathrm{drift}} = (\chi_\Delta - \chi_0) - (\mu_\Delta - \mu_0) m_A^0$
(cocycle form by L2-R9).  All three are functionals of the same word
perturbation $w^0 \to w^\Delta$: the first two through the flip forcing
$F^\Delta$, the third through the segment-word restriction
$v = w|_{2 \to p}$.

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

For the parent-anchor segment $2 \to p$ of length $U_{\mathrm{par}}$,
$\Pi_* = \Pi(v)$ and
$C_* = C(v)$.  The transport-drift term is therefore

```math
T_{\mathrm{drift}}
=
\frac{C(v^\Delta) - C(v^0)}{\Pi(v^\Delta)}
-
\left(
\frac{2^{U_{\mathrm{par}}}}{\Pi(v^\Delta)}
- \frac{2^{U_{\mathrm{par}}}}{\Pi(v^0)} + \epsilon_\Delta - \epsilon_0
\right) m_A^0,
```

which simplifies when $\Pi(v^\Delta) = \Pi(v^0) = \Pi_*$ to

```math
T_{\mathrm{drift}}
=
\frac{C(v^\Delta) - C(v^0)}{\Pi_*}
- (\epsilon_\Delta - \epsilon_0) m_A^0.
```

**Derivation** (ledger §§23.1, 24.1).  The composition of affine one-step
transports is affine; counting odd steps gives $\Pi(v) = 3^{O(v)}$ and the
power $2^L$.  When a step $v$ is composed on the input side of a length-$L$
transport, the constant obeys the one-step recursion

```math
C' = 3^{v} C + 2^L v,
\qquad
\Pi' = 3^{v}\Pi,
```

and unwinding this recursion over the word gives the closed cocycle formula
$C(v) = \sum_i v_i 2^i 3^{O_i^{\mathrm{after}}(v)}$ (each earlier-composed
position multiplies the accumulated constant by $3^{v}$, i.e. gains one
after-odd count, while entering with binary weight $2^i$).  Convention check:
$v = (1,0)$ with position 1 composed first gives $q \mapsto 2q \mapsto
(4q-1)/3$, so $C = 1 = v_0\,2^0\,3^{O_0^{\mathrm{after}}}$ with
$O_0^{\mathrm{after}} = v_1 = 0$, consistent with the closed formula.  The
$T_{\mathrm{drift}}$ formulas follow by substituting
$\mu = 2^{U_{\mathrm{par}}}/\Pi(v) + \epsilon$ and $\chi = C(v)/\Pi(v)$ into
$T_{\mathrm{drift}} = (\chi_\Delta - \chi_0) - (\mu_\Delta - \mu_0) m_A^0$
from L2-R6/R8.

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

**Derivation** (ledger §25.1).  By L2-R7 the tropical maximum is attained at
any new minimizer, so
$\sigma_\Delta = z_{r_0} - z_{r_\Delta} - g_{r_\Delta}^0$.  Substituting into
the first two terms of $\mathcal C_\Delta$,

```math
(z_2 - \mu_\Delta z_{r_0}) + \mu_\Delta \sigma_\Delta
=
z_2 - \mu_\Delta z_{r_\Delta} - \mu_\Delta g_{r_\Delta}^0,
```

the old-minimizer response $\mu_\Delta z_{r_0}$ cancels.  The closure
inequality is L2-R6's $\mathcal C_\Delta > \Psi_0$ rearranged.

**Status**: Proved algebraically for any chosen positive-defect minimizer
$r_\Delta$. The reflected law identifying that minimizer as
$r_\Delta = p + \kappa - h$ is numerical evidence / theorem target; see L2-R16
(Superseded as stated by L2-R21) and Commentary §C.3.

---

## L2-R11 — Witness Version of the Repointed Inequality

For any fixed **witness phase** $s_*$, since $\sigma_\Delta \ge S(s_*)$ where

```math
S(s) = z_{r_0} - z_s - h_A^0(s)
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
height $h_A^0(s)$.

**Derivation** (ledger §§26.1–26.2).  $\sigma_\Delta = \max_s S(s) \ge
S(s_*)$ for any fixed $s_*$, and the same cancellation as in L2-R10 gives

```math
\mathcal C_\Delta
\ge
z_2 - \mu_\Delta z_{s_*} - \mu_\Delta g_{s_*}^0 + T_{\mathrm{drift}}.
```

If the witness inequality holds, this lower bound exceeds $\Psi_0$, so
$\mathcal C_\Delta > \Psi_0$ and $\Psi_\Delta < 0$ by L2-R6 — without proving
$s_* = r_\Delta$.  For the switch interpretation,
$S(s) = x_{r_0}^\Delta - x_s^\Delta$ (L2-R7's computation), so $S(s) > 0$ iff
$x_s^\Delta < x_{r_0}^\Delta$.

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

**Derivation** (ledger §§27.3, 28.1–28.2).  The cyclic inversion (L2-R4) gives
$z_d = \frac{1}{1-A_\Delta}\sum_k R^\Delta_{k+1 \to d} F^\Delta_k$; the source
$F_k$ enters at $z_{k+1}$, so arc membership is decided by the landing phase
$k+1$.  The linear combination $z_2 - \mu_\Delta z_{s_h}$ then produces the
kernel $K_h(k)$.  If $k+1$ lies on the arc $s_h \to 2$, the transport to $s_h$
factors through $2$:
$R^\Delta_{k+1 \to s_h} = R^\Delta_{k+1 \to 2} R^\Delta_{2 \to s_h}$, so
$K_h(k) = R^\Delta_{k+1 \to 2}(1 - \mu_\Delta R_h)$.  If $k+1$ lies on
$2 \to s_h$, then
$R^\Delta_{k+1 \to 2} = R^\Delta_{k+1 \to s_h} R^\Delta_{s_h \to 2}$ with
$R^\Delta_{s_h \to 2} = A_\Delta/R_h$, so
$K_h(k) = R^\Delta_{k+1 \to s_h}(A_\Delta/R_h - \mu_\Delta)$.  All transports
are positive, so the sign on each arc is that of the scalar factor.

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

**Derivation** (ledger §§28.3–28.5).  From L2-R12 the two scalar arc factors
are $C_I(h) = 1 - B_h$ and
$C_{II}(h) = A_\Delta/R_h - \mu_\Delta = \mu_\Delta(A_\Delta/B_h - 1)$; hence
$A_\Delta < B_h < 1$ is exactly the opposite-sign pattern $C_I > 0$,
$C_{II} < 0$.  Splitting the L2-R12 sum by arc and factoring out the constant
scalars gives the exact identity

```math
(1 - A_\Delta)(z_2 - \mu_\Delta z_{s_h})
=
C_I(h) M_I(h) + C_{II}(h) M_{II}(h),
```

which is the displayed factorization after substituting $N_{II} = -M_{II}$.
The closure inequality is the repointed inequality (L2-R10/R11) multiplied
through by $1 - A_\Delta > 0$.

**Status**: Proved (conditional algebra).  The two-arc factorization and
good-sign sign pattern are proved algebraically.  The transported source-mass
alignment assumptions $M_I(h)\ge0$ and $N_{II}(h)\ge0$ are theorem targets /
numerical structure.

---

## L2-R14 — Reflected Interval Product Formula for $B_h$

Using the parent-anchor segment identity
$\mu_\Delta = 2^{U_{\mathrm{par}}}/\Pi_* + \epsilon_\Delta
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

**Derivation** (ledger §§29.1–29.2).  Over the parent-anchor segment $2 \to p$
of length $U_{\mathrm{par}}$ with odd multiplier $\Pi_*$, the transport
product is
$R^\Delta_{2 \to p} = \Pi_*/2^{U_{\mathrm{par}}}$, so
$\mu_\Delta = 2^{U_{\mathrm{par}}}/\Pi_* + \epsilon_\Delta = 1/R^\Delta_{2 \to p} +
\epsilon_\Delta$.  With the arc factorization
$R^\Delta_{2 \to s_h} = R^\Delta_{2 \to p} R^\Delta_{p \to s_h}$,

```math
B_h
=
\mu_\Delta R^\Delta_{2 \to s_h}
=
R^\Delta_{p \to s_h} + \epsilon_\Delta R^\Delta_{2 \to s_h}.
```

At leading order, using
$A_\Delta = R^\Delta_{p \to s_h} R^\Delta_{s_h \to p}$, the lower bound
$A_\Delta < R^\Delta_{p \to s_h}$ is equivalent (divide by
$R^\Delta_{p \to s_h} > 0$) to $R^\Delta_{s_h \to p} < 1$, and the positive
centered-gate correction only eases it; the exact upper bound is the
margin-corrected contraction stated above.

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
u_\Delta - \alpha(n - L_h) < O_h < \alpha L_h.
```

Setting $\eta_\Delta = \alpha - u_\Delta/n > 0$ and mechanical discrepancy
$E_h = O_h - L_h u_\Delta/n$, the good-sign regime at leading order becomes

```math
-\eta_\Delta(n - L_h) < E_h < \eta_\Delta L_h.
```

This is an AB/Sturmian balance condition on the reflected interval: bounded
Sturmian discrepancy must lie inside the near-critical negative-drift window.
The observed/heuristic interpretation is that larger rows stabilize when the
drift margins dominate the Sturmian discrepancy bound.

**Derivation** (ledger §§30.1–30.3).  Since $2 = 3^\alpha$ with
$\alpha = \log_3 2$, any transport product satisfies

```math
R^\Delta_{a \to b}
=
\frac{3^{O_\Delta(I)}}{2^{\ell(I)}}
=
3^{O_\Delta(I) - \alpha\,\ell(I)}
=
3^{D_\Delta(I)},
```

so $R < 1 \iff D < 0$.  Applying this to the two arcs cut by $\{p, s_h\}$
(L2-R14) gives the two-sided negative-discrepancy form.  The count window
follows by writing the complementary discrepancy as
$(u_\Delta - O_h) - \alpha(n - L_h) < 0$ and rearranging.  The mechanical
form follows by substituting $O_h = L_h u_\Delta/n + E_h$, which gives
$D_h = E_h - \eta_\Delta L_h$ and
$D_{\mathrm{comp},h} = -E_h - \eta_\Delta (n - L_h)$; requiring both negative
is the displayed window.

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

**Status**: Superseded (as stated) by L2-R21.  The constant $\kappa$ here
is *operational* (defined from the observed minimizer), so the statement is
circular as a proof target; the non-circular form is
$r_\Delta = q_h = p + \Chi_{\mathrm{rab}} - h$ (L2-R21), attacked
through the compression chain L2-R17–R28.  The numerical content (verified on
all tested cells) is collected in Commentary §C.3.  Retained for provenance.

---

## Results from Ledger 02 (2026-07-04 to 2026-07-05)

The results below come from
[`abc-layer2-work-02.md`](./abc-layer2-work-02.md) (Sections 1–17) and were
incorporated into the timestamped safeguard note of 2026-07-05 (§§5.6–5.9).
They compress the reflected-minimizer target (T1 of the 2026-07-04 target
list; see Commentary §C.2 for its fate) through a chain of exact reductions:
from all phases to bit valleys, from valleys to `A -> B` block transitions,
from transitions to a run-level affine cocycle, and finally to a binary
Christoffel centered-walk endpoint problem.  Each reduction is an algebraic
identity or a proved lemma; the genuinely open steps are localized in L2-R24
(CG-4/CG-5 as standalone lemmas) and L2-R26–L2-R28.

Notation note: in L2-R22 onward, $A_t$, $B_t$, $S_t$, $T_t$, $P$ denote
run-skeleton interval multipliers and sources (defined in place); they are
unrelated to the cleared comparison coefficients $A_{p,t}$, $B_{p,t}$ of
Layer 1 and to the Layer 0 block counts.  The cyclic contraction is written
$P = A_\Delta = 3^{u_\Delta}/2^n < 1$ where it appears as the full-cycle run
product.

---

## L2-R17 — Switch-to-Profile Collapse

Recall the tropical switch functional of L2-R11,

```math
S(s) = z_{r_0} - z_s - h_A^0(s),
\qquad
z_s = x_s^\Delta - x_s^0,
\qquad
h_A^0(s) = x_s^0 - m_A^0.
```

For any two phases $s, t$ the baseline terms cancel:

```math
S(t) - S(s)
=
(z_s - z_t) + (h_A^0(s) - h_A^0(t))
=
(x_s^\Delta - x_s^0) - (x_t^\Delta - x_t^0)
+ (x_s^0 - x_t^0)
=
x_s^\Delta - x_t^\Delta.
```

Consequently

```math
S(s_h) \ge S(s) \quad \forall s
\iff
x_{s_h}^\Delta \le x_s^\Delta \quad \forall s.
```

The reflected tropical-argmax theorem (the heart of T1) is therefore
**equivalent to a minimum-location theorem for the positive-defect profile**:
the Green-response and baseline-gap structure drops out entirely, and the
problem becomes locating $\arg\min_s x_s^\Delta$.

**Status**: Proved (two-line algebraic identity).

---

## L2-R18 — Pairwise Interval-Cocycle Comparison

For any cyclic interval $I = a \to b$ write the affine interval transport

```math
x_b = R_I x_a + C_I,
\qquad
R_I = \frac{3^{O(I)}}{2^{\ell(I)}},
```

with complement $I^c = b \to a$, so $R_I R_{I^c} = A_\Delta < 1$.  Solving the
pair of transport equations $x_b = R_I x_a + C_I$ and
$x_a = R_{I^c} x_b + C_{I^c}$ gives

```math
x_a = \frac{R_{I^c} C_I + C_{I^c}}{1 - A_\Delta},
\qquad
x_b = \frac{C_I + R_I C_{I^c}}{1 - A_\Delta},
```

hence the **pairwise comparison identity**

```math
x_b - x_a
=
\frac{(1 - R_{I^c}) C_I - (1 - R_I) C_{I^c}}{1 - A_\Delta}.
```

Taking $a = s_h$, $b = s$, define the **dominance functional**

```math
\Lambda(s)
=
(1 - R_{I^c}) C_I - (1 - R_I) C_{I^c},
\qquad
I = s_h \to s.
```

Since $1 - A_\Delta > 0$,

```math
\Lambda(s) \ge 0
\iff
x_s^\Delta \ge x_{s_h}^\Delta,
```

so by L2-R17 the reflected-minimizer theorem is equivalent to
$\Lambda(s) \ge 0$ for all $s$.  On intervals where both arcs contract
($R_I < 1$, $R_{I^c} < 1$), with the **normalized interval cocycle**
$\Theta(I) = C_I / (1 - R_I)$, this dominance reads

```math
\Theta(s_h \to s) \ge \Theta(s \to s_h).
```

**Status**: Superseded (underlying identity and equivalence proved).  As the
all-phase proof route (proving $\Lambda(s) \ge 0$ for all $s$ directly), this
is superseded by the valley / run-skeleton compression L2-R19–L2-R24, whose
run-level comparison (L2-R23) is the descendant of this identity.  The identity
itself remains valid and serves as a numerical cross-check: the sign identity
$\operatorname{sign}\Lambda(s) = \operatorname{sign}(x_s^\Delta -
x_{s_h}^\Delta)$ was verified on all 2304 bounded competitor rows of the
widened panel (Commentary §C.3).

---

## L2-R19 — Valley Band Lemma

Let $y_q$ denote the cyclic profile value at a bit valley $q$ (a phase with
$w_{q-1} = 0$, $w_q = 1$).  The bit recurrence gives the step signs

```math
w_j = 0 \Rightarrow x_{j+1} - x_j = -\tfrac{x_j}{2},
\qquad
w_j = 1 \Rightarrow x_{j+1} - x_j = \tfrac{x_j + 1}{2},
```

so on a positive profile, global minima lie at valleys.  On the AB skeleton
($A = 10$, $B = 110$) the exact valley-to-valley block maps are

```math
T_A(y) = \tfrac34 y + \tfrac14,
\qquad
T_B(y) = \tfrac98 y + \tfrac58.
```

Shift by the $A$-fixed point: $\eta_q := y_q - 1$.  The block maps become

```math
A:\ \eta \mapsto \tfrac34 \eta,
\qquad
B:\ \eta \mapsto \tfrac98 \eta + \tfrac34.
```

In the shifted coordinate, $A$ blocks have zero source and every $B$ block has
strictly positive source $3/4$.  Going once around the cycle from any valley
$q$,

```math
\eta_q = P \eta_q + \mathcal E_q,
\qquad
P = \left(\tfrac34\right)^{N_A} \left(\tfrac98\right)^{N_B}
= \frac{3^{u_\Delta}}{2^n} = A_\Delta < 1,
```

where $\mathcal E_q$ is the transported sum of block sources.  All transport
multipliers are positive and every $B$ source is $3/4 > 0$, so if the word
contains at least one $B$ block then $\mathcal E_q > 0$ and

```math
\eta_q = \frac{\mathcal E_q}{1 - P} > 0,
\qquad\text{i.e.}\qquad
\boxed{\,y_q > 1 \quad \forall q.\,}
```

Degenerate exception: $N_B = 0$ gives $\eta_q = 0$, $y_q = 1$; strictness
requires at least one $B$ block, which holds throughout the theorem scope
($N_B = 2u_\Delta - n > 0$ in the near-critical window).

**Status**: Proved.  Observed valley minima sit far above the threshold
(e.g. $\min_q y_q \approx 285.5$ at row $(1997,1259)$), so the band is
non-fragile.

---

## L2-R20 — AB-Transition Corollary and Local Cylinder

The block step differences are

```math
T_A(y) - y = \frac{1 - y}{4},
\qquad
T_B(y) - y = \frac{y + 5}{8}.
```

By the Valley Band Lemma $y > 1$ at every valley, so $A$ blocks strictly
decrease and $B$ blocks strictly increase valley values.  A global valley
minimum can therefore occur only after an $A$ block and before a $B$ block:

```math
\boxed{
\operatorname*{argmin}_q y_q
\subseteq
\{q : \operatorname{block}_{q-1} = A,\ \operatorname{block}_q = B\}.
}
```

**Local cylinder form (RAB-1).**  Since $A = 10$ and $B = 110$, a phase $q$ is
an `A -> B` transition valley iff the centered five-bit window is

```math
w_{q-2:q+2} = 10110.
```

Combined with L2-R17/R18, the reflected-minimizer comparison is compressed
from all $n$ phases to the finite set of `A -> B` transition valleys.

**Status**: Proved (consequence of L2-R19 and the exact block maps).  On the
27-sample valley panel, every global valley argmin occurred at an `A -> B`
transition and the reflected phase was such a valley in every case.

---

## L2-R21 — Reflected AB-Boundary Offset (Non-Circular Reformulation)

The constant $\kappa$ in L2-R16 is currently *operational*: it is defined from
the observed minimizer by $\kappa \equiv r_\Delta - p + h \pmod n$.  Used as
is, the reflected law $r_\Delta = p + \kappa - h$ would be circular as a proof
target.  The repo also already uses $\kappa$ and $\chi$ in unrelated contexts
(Layer 1 support scale, carry variables, the transport ratio
$\chi = C_*/\Pi_*$), so a dedicated symbol is needed.

Define the **reflected AB-boundary offset**, text name `Chi_rab` (written
$\Chi_{\mathrm{rab}}$ below; uppercase chi, unrelated to other uses of
$\chi$ or $\kappa$), *combinatorially and independently of $r_\Delta$*, as the
row/cylinder offset for which

```math
q_h := p + \Chi_{\mathrm{rab}} - h \pmod n
```

is the reflected `A -> B` boundary, i.e. satisfies the local cylinder
condition $w^\Delta_{q_h-2:q_h+2} = 10110$ of L2-R20.  The reflected-minimizer
theorem is then stated non-circularly as

```math
\boxed{\,r_\Delta = q_h = p + \Chi_{\mathrm{rab}} - h.\,}
```

The proof-facing lemma sequence (**RAB stack**) is:

1. **RAB-1** (local AB-transition cylinder): $q \in A\to B \iff
   w_{q-2:q+2} = 10110$ — proved (L2-R20).
2. **RAB-2** (reflected boundary offset): define
   $\Chi_{\mathrm{rab}}$ independently of $r_\Delta$ — definitional,
   with the caveat below.
3. **RAB-3** (reflected local cylinder): prove
   $w^\Delta_{q_h-2:q_h+2} = 10110$ — open.
4. **RAB-4** (reflected transition eligibility): consequently $q_h$ is an
   `A -> B` transition valley — follows from RAB-1 + RAB-3.
5. **RAB-5** (reflected minimizer theorem): prove $r_\Delta = q_h$ — open;
   compressed by L2-R20/R22 to the run-skeleton comparison
   $y_{q_h} \le y_q$ for $q \in A \to B$.

Caveat (strengthened by L2-R28): local eligibility alone does not single out
the correct cut — there are many `A -> B` cylinders, and near the critical
slope only sparse cuts have the required global extremal property.  The
eventual definition of $\Chi_{\mathrm{rab}}$ must come from
parent-anchor / reflection geometry (triangular-address data), with the local
cylinder condition as a necessary consequence, not as the definition.

Empirical bridge: on the 27-sample panel, the operational minimizer offset
equals the reflected `A -> B` boundary offset in every case (row constants
$\kappa = 1781, 3713, 174$ for rows $(1997,1259)$, $(3929,2477)$,
$(7205,4545)$ respectively), and the nearest `A -> B` boundary to $q_h$ is
exactly $q_h$.

**Status**: Open (definition/proof target; RAB-3 and RAB-5 open; RAB-1
proved; 27/27 data-supported bridge).

---

## L2-R22 — Run-Level Recurrence on the `A -> B` Skeleton

Index the `A -> B` transition valleys by $i$ (the starts of $B$-runs) with
valley phases $q_i$, and write the AB block word as alternating run pairs
$B^{b_i} A^{a_i}$.  In the shifted coordinate $u_i = y_{q_i} - 1$ of L2-R19,
with $\alpha = 3/4$, $\beta = 9/8$:

```math
B^b:\ u \mapsto \beta^b u + 6(\beta^b - 1),
\qquad
A^a:\ u \mapsto \alpha^a u.
```

The order-preserving coordinate change $\phi_i := u_i + 6 = y_{q_i} + 5$ makes
$B$ pure multiplication ($B: \phi \mapsto \beta\phi$; the shift moves the
fixed point of $A$, namely $\phi = 6$, to the source role), while
$A^a: \phi \mapsto \alpha^a \phi + 6(1 - \alpha^a)$.  The run-pair recurrence
becomes

```math
\boxed{
\phi_{i+1} = \Gamma_i \phi_i + H_i,
\qquad
\Gamma_i = \left(\tfrac34\right)^{a_i} \left(\tfrac98\right)^{b_i},
\qquad
H_i = 6\left(1 - \left(\tfrac34\right)^{a_i}\right).
}
```

Key structural features:

- the source $H_i > 0$ depends **only on the following $A$-run length**
  $a_i$, and is positive, increasing, and concave in $a_i$;
- the multiplier $\Gamma_i$ carries the full run-pair discrepancy;
- the full-cycle multiplier is
  $P = \prod_i \Gamma_i = 3^{u_\Delta}/2^n = A_\Delta < 1$;
- the cyclic potential form is $\phi_i = \mathcal H_i / (1 - P)$, where
  $\mathcal H_i$ is the transported run-source potential
  $\mathcal H_i =
  \sum_{q=0}^{m-1}\bigl(\prod_{r=q+1}^{m-1}\Gamma_{i+r}\bigr)H_{i+q}$
  around one full cycle, with indices modulo the run-skeleton period $m$.

Minimizing $\phi_i$ is equivalent to minimizing $y_{q_i}$ among `A -> B`
transition valleys, hence (by L2-R20) to locating the global profile minimum.
Equivalently, the reflected-minimizer theorem becomes
$\mathcal H_{i_h} \le \mathcal H_i$ for all $i$, where $i_h$ is the run index
of the reflected cut $q_h$.

**Status**: Proved (recurrence, coordinate change, cyclic potential form).

---

## L2-R23 — Forward-Interval Comparison and Automatic Expansion

Let $i_h$ be the reflected run cut and $i = i_h + t$ a competitor.  For the
forward run interval $J = i_h \to i$ with multiplier
$\Gamma_J = \prod_{r \in J} \Gamma_r$ and transported source $H_J$
($\phi_i = \Gamma_J \phi_{i_h} + H_J$):

```math
\phi_i - \phi_{i_h}
=
(\Gamma_J - 1)\phi_{i_h} + H_J.
```

Since $\phi_{i_h} > 0$ and $H_J > 0$ for every nonempty interval:

- **Automatic expansion case**: $\Gamma_J \ge 1 \Rightarrow \phi_i >
  \phi_{i_h}$.  Noncontracting forward intervals can never threaten the
  reflected minimum.
- **Contracting case** ($\Gamma_J < 1$): with
  $\Theta^\phi(J) = H_J / (1 - \Gamma_J)$,

  ```math
  \phi_i \ge \phi_{i_h}
  \iff
  H_J \ge (1 - \Gamma_J)\,\phi_{i_h}
  \iff
  \Theta^\phi(J) \ge \phi_{i_h}.
  ```

In cyclic potential form, the interval condition is
$(1 - P) H_J \ge (1 - \Gamma_J)\,\mathcal H_{i_h}$.  The reflected-minimizer
theorem is therefore exactly a **source-dominance statement on contracting
forward intervals**: source accumulation must dominate the contraction deficit
on every negative-discrepancy interval from the reflected cut.

**Status**: Proved (identities and case split).

---

## L2-R24 — Contraction-Gap Algebra (CG Stack)

Root the run skeleton at the reflected cut: set $\phi_0 := \phi_{i_h}$,
$\gamma_t := \Gamma_{i_h+t}$, $\widehat H_t := H_{i_h+t}$, and define forward products
and transported sources

```math
A_t = \prod_{r=0}^{t-1} \gamma_r = e^{L_t},
\qquad
S_t = \sum_{q=0}^{t-1} \Bigl(\prod_{r=q+1}^{t-1}\gamma_r\Bigr) \widehat H_q,
```

with the empty product equal to $1$, so $\phi_{i_h+t} = A_t \phi_0 + S_t$.
Define the **contraction gap**

```math
G_t := S_t - (1 - A_t)\phi_0.
```

**CG-1 (gap identity)** — *Proved.*  Since
$\phi_{i_h+t} = A_t \phi_0 + S_t$, subtracting $\phi_0$ gives
$\phi_{i_h+t} - \phi_0 = S_t - (1 - A_t)\phi_0 = G_t$:

```math
\boxed{\,G_t = \phi_{i_h+t} - \phi_{i_h}.\,}
```

The reflected run-minimum theorem is exactly $G_t \ge 0$ for all $t$.

**CG-2 (transported local-margin form)** — *Proved.*  Using
$A_{t+1} = \gamma_t A_t$ and $S_{t+1} = \gamma_t S_t + \widehat H_t$, the gap obeys

```math
\delta_t := \widehat H_t - (1 - \gamma_t)\phi_0,
\qquad
G_{t+1} = \gamma_t G_t + \delta_t,
\qquad\text{hence}\qquad
\boxed{\,
G_t = \sum_{q=0}^{t-1}
\Bigl(\prod_{r=q+1}^{t-1}\gamma_r\Bigr)\delta_q.
\,}
```

Equivalently,
$G_{t+1} - G_t = \phi_{t+1} - \phi_t = (\gamma_t - 1)G_t + \delta_t$.
Thus local margins are transported by the subsequent forward multipliers in
the interval.

**CG-3 (complement duality)** — *Proved.*  For the complement interval
$t \to m$ (back to the cut) with multiplier $B_t$ and source $T_t$, one has
$A_t B_t = P$ and $\phi_0 = B_t \phi_t + T_t$; substituting
$\phi_t = \phi_0 + G_t$ gives

```math
\boxed{\,
G_t = \frac{(1 - B_t)\phi_0 - T_t}{B_t},
\qquad
G_t \ge 0 \iff T_t \le (1 - B_t)\phi_0.
\,}
```

**Full-cycle closure** — *Proved.*  With $m$ the number of `A -> B` cuts,
$A_m = P$ and cyclicity give $S_m = (1 - P)\phi_0$, hence

```math
G_0 = 0,
\qquad
G_m = 0.
```

The theorem shape is a cyclic excursion pinned to zero at both endpoints:
$G_t \ge 0$ for $1 \le t \le m-1$, with interior zeros as tie cases.

**CG-4 (multiplier-extremal necessity)** — *Proved as an implication.*  Since
$T_t > 0$ for every nonempty complement, $G_t \ge 0$ forces
$(1 - B_t)\phi_0 \ge T_t > 0$, hence $B_t < 1$, i.e.

```math
\boxed{\,A_t > P \qquad (1 \le t \le m-1),\,}
\qquad\text{equivalently}\qquad
L_t > \log P.
```

The reflected cut must be **multiplier-extremal**: the cumulative
log-multiplier walk from the cut cannot reach its full-cycle low before the
cycle closes.  Proving this property directly for the reflected cut
(independently of $G_t \ge 0$) is the open lemma CG-4 as a target; see
L2-R25/R28.

**CG-5 (source dominance)** — *Proved in the formal sequence.*
The reflected run-minimum theorem is

```math
G_t \ge 0 \qquad (1 \le t \le m-1),
```

and is proved in **IAP-L2-FP**, `L2-F24 — CG-5 Backward Product Source
Dominance`, by termwise comparison of backward products from the reflected
cut.

**Tie refinement**: still separate.  Strictness $G_t>0$ is expected in
primitive rows, while exact interior zeros $G_t=0$ occur in imprimitive /
repeated-skeleton rows, observed for row $(485,305)$ with period-5 spacing.

---

## L2-R25 — Multiplier Walk, Critical Slope, and Centered-Walk Dictionary

On the run skeleton define prefix counts from the reflected cut

```math
A(t) = \sum_{i=0}^{t-1} a_i,
\qquad
B(t) = \sum_{i=0}^{t-1} b_i,
```

so the log-multiplier walk is the weighted run discrepancy

```math
L_t
=
\log\tfrac34\,A(t) + \log\tfrac98\,B(t).
```

Define the **critical slope** and the **weighted discrepancy walk**

```math
\rho_* := \frac{\log(4/3)}{\log(9/8)} \approx 2.4423,
\qquad
W(t) := B(t) - \rho_* A(t),
```

so that $L_t = \log\tfrac98\,W(t)$ and, since $\log\tfrac98 > 0$:

- $A_t < 1 \iff L_t < 0 \iff B(t) < \rho_* A(t) \iff W(t) < 0$;
- the multiplier-extremal condition CG-4 is exactly the **endpoint-record
  condition**

  ```math
  \boxed{\,W(t) > W(m) \qquad (0 < t < m).\,}
  ```

Christoffel-facing reading: rooted at the reflected cut, the weighted
discrepancy walk reaches its lowest endpoint only at the full cycle.  This is
the direct analog of the extremal-root (centered-walk endpoint) selection in
the rho-local-ladder program, with the dictionary

```math
\mathfrak g_i \leadsto (b_i, a_i),
\qquad
S_k \leadsto W(t),
\qquad
A_q - 2A_r \leadsto G_t,
\qquad
\text{zero returns} \leadsto G_t = 0 \text{ ties},
\qquad
\text{normalized zero-tail} \leadsto X_t = \frac{T_t}{1 - B_t}.
```

In the normalized-tail form, the full reflected-minimizer theorem reads
$X_t \le \phi_0$ for $0 < t < m$ — a maximum-principle formulation in which a
bad complement-tail maximum must propagate around the cycle unless the
skeleton is mechanically repeated (rigidity), mirroring the rho-local-ladder
zero-return chain architecture.

**Status**: Proved (dictionary and equivalences).  The endpoint-record
property of the reflected cut itself is the open target (L2-R28).

---

## L2-R26 — AB Christoffel Lemma from Layer 1 Support Gaps

*Structural input for the Sturmian forcing program; proof outline recorded in
ledger 02, Section 14.*

Layer 1 uses support positions $\sigma_j = \lfloor jn/u_\Delta \rfloor$ and support
gaps $\mathfrak g_j = \sigma_{j+1} - \sigma_j$.  In the near-critical window
$1 < n/u_\Delta < 2$, $\mathfrak g_j \in \{1,2\}$, every $1$-gap is isolated (followed by a
$2$-gap), and the AB grouping is

```math
2 \mapsto A,
\qquad
1,2 \mapsto B.
```

**Counts** (proved): the gap word has $u_\Delta$ gaps summing to $n$, so
$\#\{\mathfrak g_j = 1\} = 2u_\Delta - n$ and
$\#\{\mathfrak g_j = 2\} = n - u_\Delta$.  Each block ends in a
$2$-gap and each $B$ contains exactly one $1$-gap, hence

```math
N_B = 2u_\Delta - n,
\qquad
N_A = (n-u_\Delta) - (2u_\Delta-n) = 2n - 3u_\Delta,
\qquad
N = N_A + N_B = n - u_\Delta,
```

with $B$-density $\theta_{AB} = (2u_\Delta-n)/(n-u_\Delta)$.

**Balance claim** (outline): the binary excess word
$e_j = 2 - \mathfrak g_j$ is
mechanical with one-count $2u_\Delta - n$; counting $B$'s in an AB block interval
equals summing $e_j$ over the induced gap interval; mechanical balance of
$e_j$ therefore transfers to the AB block word:

```math
\#_B(I)
\in
\left\{
\left\lfloor \theta_{AB}\,|I| \right\rfloor,
\left\lceil \theta_{AB}\,|I| \right\rceil
\right\}
\qquad
\text{for every cyclic AB block interval } I.
```

Dynamical form: the support-gap word is a rotation coding; the first-return
map to the terminal $2$-gap cylinder has exactly the two return words $2$ and
$1,2$, i.e. $A$ and $B$; a first return of a Sturmian rotation is again a
rotation coding, so the AB word is mechanical, balanced, and — when
$\gcd(2u_\Delta-n,\, n-u_\Delta) = 1$ — a primitive Christoffel necklace.

Open reduction: the AB word $b_{\mathrm{AB}}$ is *defined* abstractly as the
upper mechanical $A/B$ necklace, while the Layer 2 endpoint argument uses the
support-gap coding inherited from Layer 1; the remaining work is to prove the
two codings agree in the required rooted/run-level form (endpoint conventions
and the isolated-gap hypothesis written cleanly).

**Status**: Open (proof outline recorded; counts proved; first-return
implication near-formal).

---

## L2-R27 — Binary Run-Skeleton Reduction

Assume the AB block word is balanced (L2-R26).  In the theorem slope window
the run-pair alphabet collapses:

1. **Isolated $A$-runs.**  If the $B$-density exceeds $1/2$, balance forbids
   adjacent $A$'s ($A$ is the minority symbol; an adjacent $AA$ would force
   two $A$-gap lengths differing by more than one).  The condition is

   ```math
   \frac{2u_\Delta-n}{n-u_\Delta} > \frac12
   \iff
   5u_\Delta > 3n
   \iff
   \frac n{u_\Delta} < \frac53,
   ```

   hence $a_i = 1$ for all $i$.

2. **$B$-runs of length 2 or 3.**  The average $B$-run length is
   $\bar b = N_B/N_A = (2u_\Delta-n)/(2n-3u_\Delta)$, and

   ```math
   2 < \bar b < 3
   \iff
   \frac{11}{7} < \frac n{u_\Delta} < \frac85,
   ```

   so balance gives $b_i \in \{2,3\}$ throughout the theorem window.

Writing $c_i := b_i - 2 \in \{0,1\}$, the run skeleton collapses to a binary
word:

```math
\boxed{
B^{b_i} A^{a_i} = B^{2+c_i} A,
\qquad
|c| = m = N_A = 2n - 3u_\Delta,
\qquad
\#1(c) = N_B - 2N_A = 8u_\Delta - 5n.
}
```

(Count check: $N_B = \sum_i b_i = 2m + \sum_i c_i$, so
$\sum_i c_i = (2u_\Delta-n) - 2(2n-3u_\Delta) = 8u_\Delta - 5n$.  Note $\#1(c) = 8u_\Delta - 5n = M$, the
Layer 1 main-cylinder width.)

The multiplier walk collapses accordingly: with $A(t) = t$,
$B(t) = 2t + C(t)$, $C(t) = \sum_{i<t} c_i$, and
$\lambda_* := \rho_* - 2 \approx 0.4423$,

```math
\boxed{\,W(t) = C(t) - \lambda_* t,\,}
```

and the multiplier-extremal condition becomes the **binary centered-walk
endpoint condition** $C(t) - \lambda_* t > C(m) - \lambda_* m$ for
$0 < t < m$.  The Layer 2 multiplier problem is thereby reduced from a general
run-pair system to a one-dimensional Christoffel centered walk.

**Status**: Open as a formal lemma (derivation is complete conditional on AB
balance, L2-R26; the window inequalities and counts are proved arithmetic).

---

## L2-R28 — Endpoint-Root Set and Centered-Walk Characterization

For the binary run skeleton $c$ of length $m$, root the walk at run index $i$:
$S_c(i,t) = \sum_{r=0}^{t-1} c_{i+r}$, $W_i(t) = S_c(i,t) - \lambda_* t$.
Define the **endpoint-root set**

```math
E_{\rho_*}
:=
\{\, i \ :\ W_i(t) > W_i(m) \ \text{for all}\ 0 < t < m \,\}.
```

Equivalently, for the lifted centered walk
$\mathcal C_0 = 0$, $\mathcal C_{j+1} = \mathcal C_j + c_j - \lambda_*$:

```math
i \in E_{\rho_*}
\iff
\mathcal C_{i+m} < \mathcal C_{i+t}
\quad
\text{for all } 0 < t < m,
```

i.e. $i$ is a **strict lower-record cut** of the lifted centered walk.

Findings from the adversarial search (ledger 02, Sections 15–16):

- **Existence** (data-supported): every tested primitive AB Christoffel word
  near the critical run ratio has $E_{\rho_*} \ne \emptyset$; through
  `max_total = 1800` in the tight band $2.40 \le N_B/N_A < \rho_*$, all 3574
  primitive words tested have at least one endpoint root.
- **Sparsity / no local criterion**: successful roots are sparse near the
  critical slope (`177901/1253074` root-word pairs succeed; no word has all
  roots successful), and **no fixed finite local cylinder characterizes
  success** — successful roots are enriched for specific local windows, but
  every dominant window also has failures.  Endpoint roots are global
  centered-walk record objects, not local-cylinder classes.
- **Reflected membership** (data-supported): on observed primitive rows the
  reflected root satisfied $i_h \in E_{\rho_*}$ in every completed logged case
  (observed-root panel: 1285/1285).  Work-03 refines this membership target in
  L2-R29–L2-R33.

At this point in the result sequence, the two theorem targets are:

```math
\text{(existence)}\quad
\text{primitive AB Christoffel},\ \rho_{\mathrm{run}} < \rho_*
\ \Longrightarrow\
E_{\rho_*} \ne \emptyset,
```

```math
\text{(membership)}\quad
\text{parent-anchor reflection / triangular-address geometry}
\ \Longrightarrow\
i_h \in E_{\rho_*}.
```

Membership delivers CG-4 ($A_t > P$ for all proper $t$); the remaining
closure is CG-5 source dominance ($G_t \ge 0$), with primitive strictness and
imprimitive tie classification as the final layer.

**Status**: Open.  Evidence is data-supported: no counterexample to existence;
1285/1285 reflected-membership panel; sparsity and no-local-criterion findings
established by search.

---

## L2-R29 — Endpoint-Root Existence and Suffix-Clearance Dictionary

Let $c=(c_0,\ldots,c_{m-1})$ be a cyclic binary skeleton with
$k=\sum_i c_i$ and $\lambda_*=\rho_*-2$.  Define the lifted centered walk

```math
C_0=0,
\qquad
C_j=\sum_{a<j}c_a-\lambda_*j,
\qquad
C_{j+m}=C_j+D,
\qquad
D=k-\lambda_*m.
```

If $D<0$, then $E_{\rho_*}\ne\emptyset$.  More precisely, because
$\lambda_*$ is irrational, the prefix values $C_0,\ldots,C_{m-1}$ are
distinct; the unique minimum prefix cut $i_0$ satisfies

```math
C_{i_0+m}<C_{i_0+t}
\qquad(0<t<m),
```

so $i_0\in E_{\rho_*}$.

For any cut $i$, define the cyclic suffix one-count

```math
N_i(L)=\#1([i-L,i)_{\mathrm{cyc}})
\qquad(1\le L<m),
```

and the suffix clearance

```math
\mu(i)=
\min_{1\le L<m}
\bigl(\lambda_*L-N_i(L)\bigr).
```

Then

```math
\boxed{
i\in E_{\rho_*}
\iff
\mu(i)>0.
}
```

**Derivation** (ledger 03, Entries 1, 4, 7).  If $i_0$ minimizes the finite
prefix walk, then for each $0<t<m$ the point $i_0+t$ reduces to some prefix
index $r$.  If the lift does not wrap, then $C_{i_0+t}=C_r>C_{i_0}>C_{i_0}+D$;
if it wraps, then $C_{i_0+t}=C_r+D>C_{i_0}+D$.  Thus
$C_{i_0+m}<C_{i_0+t}$.  For the dictionary, set $L=m-t$.  The lifted
difference is

```math
C_{i+t}-C_{i+m}
=
C_{i-L}^{\mathrm{lift}}-C_i
=
\lambda_*L-N_i(L).
```

Thus all endpoint-root inequalities are strict exactly when all suffix
clearances are positive.

**Status**: Proved.  This supersedes the existence half of L2-R28; the hard
part of L2-R28 is reflected membership, not existence.

---

## L2-R30 — Finite Critical-Window Maximin Criterion

Let $(L_*,p_*)$ be an active critical pair.  Suppose:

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

Then

```math
\boxed{
\mu(i_h)=\max_i\mu(i)=\lambda_*L_*-p_*.
}
```

In particular, if $\lambda_*L_*-p_*>0$, then $i_h\in E_{\rho_*}$.

**Derivation** (ledger 03, Entry 7).  The universal lower count gives, for
every cut $i$,

```math
\mu(i)
\le
\lambda_*L_*-N_i(L_*)
\le
\lambda_*L_*-p_*.
```

The affine barrier at the reflected cut gives

```math
\lambda_*L-N_{i_h}(L)
\ge
\lambda_*L-\bigl(p_*+\lambda_*(L-L_*)\bigr)
=
\lambda_*L_*-p_*
```

for all $L$.  Equality at $L=L_*$ follows from
$N_{i_h}(L_*)=p_*$.  Hence the reflected cut attains the universal maximin
clearance.  L2-R29 then gives endpoint-root membership when the common
clearance is positive.

**Status**: Proved as a conditional maximin criterion.  The subsequent results
identify when the three hypotheses hold for the Layer 2 skeletons.

---

## L2-R31 — Active Lower-Approximant Pair

Let

```math
\alpha=\frac{k}{m}<\lambda_*,
\qquad
f(L)=\lambda_*L-\lfloor\alpha L\rfloor
\qquad(1\le L<m).
```

Define the active finite-range pair by

```math
L_*\in\operatorname*{argmin}_{1\le L<m} f(L),
\qquad
p_*=\lfloor\alpha L_*\rfloor,
\qquad
\delta_*:=f(L_*)=\lambda_*L_*-p_*.
```

Then $\delta_*=\min_{1\le L<m}f(L)$ by definition, and
$\delta_*>0$ because $\lfloor\alpha L\rfloor/L\le\alpha<\lambda_*$.  When
$(L_*,p_*)$ lies on the lower-record sequence of $\lambda_*$ and the next
lower record is either outside the finite range or has slope $>\alpha$, this
finite-range active pair is exactly the last admissible lower-record
approximant to $\lambda_*$.

For a balanced / Christoffel skeleton of slope $\alpha$, every cyclic interval
of length $L$ has one-count in

```math
\{\lfloor\alpha L\rfloor,\lceil\alpha L\rceil\}.
```

Therefore

```math
N_i(L_*)\ge \lfloor\alpha L_*\rfloor=p_*
\qquad\text{for every cut }i.
```

This proves the first hypothesis of L2-R30 once the row's active pair is
identified with the finite-range lower-approximant pair.

**Derivation** (ledger 03, Entries 8, 9, 14).  The function
$f(L)=\lambda_*L-\lfloor\alpha L\rfloor$ measures the vertical gap from the
lattice point forced below the row-slope line to the line of slope
$\lambda_*$.  Minimizing $f$ therefore chooses the closest admissible lower
lattice point.  The lower records of $\lambda_*$ are exactly the lattice
points whose gaps improve all earlier lower candidates; restricting to
$p/L\le\alpha$ and $L<m$ gives the stated last-admissible lower-record rule.
Balancedness gives the interval-count lower bound.

**Status**: Proved as finite-range arithmetic once $L_*$ is defined by
the minimization.  The identification of the row-reported active pair with
this lower-record pair is data-supported on the work-03 panels.

---

## L2-R32 — Dangerous-Set Saturation from the Modular Farey Neighbor

Let

```math
\alpha=\frac{k}{m}<\lambda_*,
\qquad
\delta_\lambda=\lambda_*-\alpha>0,
\qquad
\gcd(k,m)=1,
```

and define

```math
f(L)=\lambda_*L-\lfloor\alpha L\rfloor
=
\delta_\lambda L+\left\{\frac{kL}{m}\right\}.
```

Let

```math
K\equiv -k^{-1}\pmod m,
\qquad 1\le K<m,
\qquad
Q=\left\lceil K\alpha\right\rceil=\frac{kK+1}{m}.
```

Then $mQ-kK=1$, so $k/m$ and $Q/K$ are Farey neighbors.  If the row satisfies
the modular upper-neighbor bound

```math
\boxed{
\frac{k}{m}<\lambda_*<\frac QK,
}
```

equivalently

```math
(\lambda_*-\alpha)mK<1,
```

then

```math
\max_{1\le L<m}f(L)=f(K)
```

and

```math
f(K)<1+\delta_*.
```

Consequently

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

Equivalently, the dangerous set saturates:

```math
\mathcal D=\{1,2,\ldots,m-1\}.
```

**Derivation** (ledger 03, Entries 17–23, 28).  For $L\le K$,
$f(L)\le f(K)$ is immediate because $K$ has the maximal residue
$\{kK/m\}=(m-1)/m$.  For $L=K+t$, $1\le t<m-K$, the inequality
$f(K+t)\le f(K)$ is equivalent to

```math
\lambda_*t<\lceil\alpha t\rceil.
```

If $\lambda_*<Q/K$, then $\lambda_*$ lies inside the Farey interval
$(k/m,Q/K)$ with determinant one.  Every rational strictly between these
neighbors has denominator at least $m+K$.  Since $t<m-K<m+K$, no rational
$\lceil\alpha t\rceil/t$ can lie in $(\alpha,\lambda_*)$, so the displayed
inequality holds and $K$ maximizes $f$.

Moreover,

```math
f(K)
=
(\lambda_*-\alpha)K+\frac{m-1}{m}.
```

The same upper-neighbor bound gives
$(\lambda_*-\alpha)K<1/m$, and $\delta_*>0$, hence
$f(K)<1+\delta_*$.  Together with L2-R31's
$\delta_*=\min f$, this gives the width inequality and the floor identity.

**Status**: Proved as Lemma N in the Layer 2 proof sequence, extracted from
work-03 Entry 28/addendum.  The row upper-approximant exclusion is stated in
the $Q_+$ form there, and the Farey / dangerous-set consequences are derived
formally here and in L2-P21.  Numerically:
Farey upper-neighbor bound `75/75`, `epsilon*m*K < 1` `75/75`,
`K` max-$f$ `75/75`, and dangerous-set saturation `75/75`.

---

## L2-R33 — Singleton Barrier Orbit and Parent-Anchor Top-Cut Reduction

Use the lower mechanical convention

```math
c_j(\beta)=
\lfloor(j+1)\alpha+\beta\rfloor
-
\lfloor j\alpha+\beta\rfloor,
```

and write the finite cut orbit as

```math
q(i)\equiv q_0+ki\pmod m,
\qquad
\beta_i=\frac{q(i)}{m}.
```

The convention bridge from earlier Layer 2 results is:

- L2-R21 supplies the reflected AB phase

  ```math
  q_h\equiv p+\Chi_{\mathrm{rab}}-h\pmod n,
  \qquad p=parent\_P+2.
  ```

- L2-R22/L2-R27 index the `A -> B` transition phases by run-skeleton index
  $i$; if `phase_to_index` is this transition-phase map, then

  ```math
  i_h=phase\_to\_index[q_h].
  ```

- The mechanical coordinate $q(i)$ is the lower-mechanical intercept cell of
  that same shifted skeleton.  The offset $q_0=q(0)$ is read from cut `0`;
  it is not defined from the reflected cut.

For a dangerous suffix length $L$, the affine-barrier failure arc is

```math
[0,\{L\alpha\}).
```

If L2-R32 gives $\mathcal D=\{1,\ldots,m-1\}$, then

```math
\bigcup_{L\in\mathcal D}[0,\{L\alpha\})
=
[0,(m-1)/m),
```

because multiplication by $k$ permutes the nonzero residues modulo $m$.
Thus the allowed orbit point is unique:

```math
\beta_i=\frac{m-1}{m}.
```

The reflected parent-anchor cut is therefore the unique affine-barrier cut
exactly when the parent-anchor phase convention gives

```math
\boxed{
q_0+k\,i_h\equiv -1\pmod m.
}
```

Equivalently, after substituting the reflected AB phase and the
transition-skeleton projection, the remaining Layer 2 convention identity is

```math
q_0+
k\,phase\_to\_index[
(parent\_P+2+\Chi_{\mathrm{rab}}-h)\bmod n
]
\equiv -1\pmod m.
```

When this identity holds, L2-R32 and the rational-rotation singleton imply the
reflected cut satisfies the affine barrier of L2-R30.  Hence $i_h$ is maximin,
$\mu(i_h)>0$, and $i_h\in E_{\rho_*}$.

**Derivation** (ledger 03, Entries 14–16, 24–28).  The barrier inequality at
length $L$ is equivalent to excluding the translated interval
$[0,\{L\alpha\})$.  Under dangerous-set saturation these anchored intervals
have maximal endpoint $(m-1)/m$, leaving only the top orbit point.  The
convention bridge above projects the reflected parent-anchor AB phase to a
run-skeleton index and then to the lower-mechanical orbit coordinate.  The
displayed congruence is exactly the assertion that this projected cut has top
mechanical coordinate.

**Status**: Proved as Lemma P in the Layer 2 proof sequence, extracted from
work-03 Entry 28/addendum.  B1 rational-rotation singleton is proved from
L2-R32, and Lemma P identifies the reflected parent-anchor cut with the unique
top mechanical orbit point, closing B2.  Numerical support: cut-level
q-convention audit `69/69`; row-level final-debt panels `75/75`.

---

## Commentary (2026-07-06)

Program-level material is collected here, after the results sequence.  The
results above are the document of record; this section records the current
closure-reduction picture, the numerical evidence behind it, and the remaining
proof debts.  The full Layer 2 sequence is not closed: R29–R33 close the
formal endpoint-root bridge only after the row upper-neighbor and
parent-anchor top-cut inputs are proved.

### C.1 Current Closure Sequence

The work-03 endpoint-root push changes the status of the old L2-R28 target.
Endpoint-root **existence** is no longer a Christoffel-specific open problem:
L2-R29 proves it for every negative-drift binary skeleton.  The remaining
membership problem is now a concrete arithmetic/convention chain:

```text
L2-R26:
  AB Christoffel / balanced word from Layer 1 support gaps

L2-R27:
  binary run skeleton B^{2+c_i}A with slope alpha=k/m

L2-R29:
  endpoint roots = positive suffix-clearance cuts; existence proved

L2-R30:
  affine-barrier cut => maximin suffix-clearance cut => endpoint root

L2-R31:
  active pair (L_*,p_*) gives delta_* = min_L(lambda_* L - floor(alpha L))

L2-R32:
  if alpha < lambda_* < Q/K, with K=-k^{-1} mod m and Q=(kK+1)/m,
  then every nonzero length is dangerous

L2-R33:
  all dangerous lengths leave the unique top mechanical orbit point;
  parent-anchor top-cut congruence q0+k i_h == -1 mod m identifies i_h
```

Thus the reflected endpoint-root closure is reduced to two named proved
lemmas:

1. **Row upper-neighbor inequality**:

   ```math
   \lambda_*<\frac QK,
   \qquad
   K\equiv -k^{-1}\pmod m,
   \qquad
   Q=\frac{kK+1}{m}.
   ```

2. **Parent-anchor top-cut identity**:

   ```math
   q_0+k\,phase\_to\_index[
   (parent\_P+2+\Chi_{\mathrm{rab}}-h)\bmod n
   ]
   \equiv -1\pmod m.
   ```

Everything between those two lemmas and endpoint-root membership is now
formal: Farey denominator exclusion gives dangerous-set saturation; rational
rotation gives a singleton top orbit point; the top-cut identity puts the
reflected parent-anchor cut at that point; L2-R30 gives maximin suffix
clearance; L2-R29 gives endpoint-root membership.

The older Leg B closure for $\Psi_\Delta<0$ remains separate: L2-R1/R2,
L2-R6–R15, and the transported source-mass / drift-spike estimates still
handle the obstruction value once the reflected phase is supplied.

### C.2 Numerical Support for the Closure

The most relevant numerical evidence is now the work-03 closure-reduction
suite.  The
raw outputs and run logs are recorded under `working_data/abc_layer2/`, with
the run manifest in
`working_data/abc_layer2/abc_layer2_section5_overnight_runs_20260705.md`.

- **Orbit-intersection panels**: the h0 intermediate panel and moving-h block
  representatives show unique affine-barrier avoiding cut equals $i_h$ in
  75/75 row/sample cases.  The dangerous set is saturated in every tested
  case: $\mathcal D=\{1,\ldots,m-1\}$.

- **B0 width / Farey diagnostics**:
  `l2r28_b0_width_farey_orbit_panels_20260706_rows.csv` gives 75/75 for
  active pair is $\min f$, B0 width, $\mathcal D$ count `m-1`, modular inverse
  $K$ is a max-$f$ length, upper-neighbor bound
  $\lambda_*<Q/K$, and the equivalent sharp condition
  $(\lambda_*-\alpha)mK<1$.

- **Neighbor-slope / final-debt diagnostics**:
  `l2r28_neighbor_slope_orbit_panels_20260706_rows.csv` gives 75/75 for
  $L_{\max}=K$, the post-$K$ slope bound, the combined neighbor-slope bound,
  and the Farey upper-neighbor bound; the active-clearance slope passes on
  all 18 non-automatic cases.  `l2r28_final_debt_orbit_panels_20260706_rows.csv`
  gives $L_{\min}=L_*$, $L_{\max}=K$, B0.3, $q(i_h)=m-1$, and top cut equals
  $i_h$ on 75/75 samples.

- **Cut-level q-convention audit**:
  `l2r28_q_convention_audit_orbit_panels_20260706_rows.csv` computes $q_0$
  from cut `0`, not from the reflected cut.  On 69 deduplicated cut-level
  samples it verifies $q(i+1)=q(i)+k$, $q_0+ki_h\equiv -1\pmod m$,
  $q(i_h)=m-1$, top cut equals $i_h$, and avoiding cut equals top cut.
  This is the key non-tautological support for L2-R33.

- **Prior reflected-phase evidence**: the 2026-07-04 panels still support the
  upstream reflected phase convention.  The reflected minimizer law holds on
  325/325 cells in the h64 parent panel and 130/130 cells in the extended
  parent panel; widened/full-competitor audits give reflected equality,
  reflected $S$-argmax, good-sign, and witness inequalities on the logged
  panels.  These data now serve as provenance for the `Chi_rab` /
  parent-anchor phase used in L2-R33.

- **Older adversarial endpoint-root search**: the search found no
  counterexample to existence, all 3574 primitive near-critical Christoffel
  words in the tight band had $E_{\rho_*}\ne\emptyset$, and successful roots
  were sparse with no finite local-cylinder criterion.  L2-R29 explains the
  existence result; L2-R30–R33 explain why the reflected root is the
  top-mechanical affine-barrier root rather than a local cylinder class.

- **Queue census through $n<10^{23}$**: the strict Layer 0 survivor-band plus
  Layer 1 handoff queue contains 58 rows, all determinant-one baselines; the
  broader handoff queue has 100 rows (97 determinant-one, 3 positive-defect
  shifted wide-window rows).  Dense full scans of the 3 shifted rows
  ($(22619,14270)$, $(23673,14935)$, $(24727,15600)$) found
  `survive_count = 0` over all $h$, with center/cap closure margin minima at
  least 220.

### C.3 Current Formalization Checklist

The old monolithic “prove L2-R28 endpoint-root membership” debt should no
longer be used.  Work-03 reduced it to named lemmas and convention statements,
and the Layer 2 proof sequence now extracts those lemmas.  Remaining work here
is integration with the non-endpoint-root Layer 2 branches, not discovery.

1. **L2-R26 / L2-R27 structural handoff**: Layer 1 proves the support-gap
   rotation coding needed for this handoff, and the Layer 2 proof sequence
   packages it as the rooted AB Christoffel handoff.  L2-R27 supplies the
   count/window arithmetic for the binary skeleton $B^{2+c_i}A$.

2. **L2-R31 / L2-R32 / Lemma N**: L2-R31 is closed as a finite-range
   minimization statement.  L2-R32 is the formal consequence of Lemma N:
   the row upper-approximant exclusion gives B0.2/B0.3 and dangerous-set
   saturation.

3. **L2-R33 / Lemma P**: L2-R33 is the formal consequence of Lemma P.  The
   parent-anchor convention theorem is

   ```math
   q_0+ki_h\equiv -1\pmod m.
   ```

   Therefore the reflected cut is the unique top mechanical orbit point.  In
   previous-language terms, `Chi_rab` is inherited from L2-R21,
   `phase_to_index` is the L2-R22/L2-R27 projection from AB phase to
   run-skeleton index, and $q_0$ is the lower-mechanical coordinate of cut
   `0` for the same shifted skeleton.

4. **CG-5 source dominance / primitive strictness**: source dominance
   $G_t\ge0$ is closed in **IAP-L2-FP** by the backward-product argument.
   The remaining contraction-gap refinement is primitive strictness /
   imprimitive tie classification in L2-R24.

5. **Leg B transport closure**: T3/T4/T5 remain live for the closure value
   $\Psi_\Delta<0$: transported source-mass bound, drift-spike /
   $\Pi$-change classification, and finite small-row handling.  The upper
   reflected transport sign $R^\Delta_{p\to s_h}<1$ is closed in
   **IAP-L2-FP** by L2-F26.  The exact-contact reverse-cross sub-branch of the
   boundary-orientation problem is closed by **IAP-L2-D2CB-FP**: terminal
   selected-rank contacts lie in the terminal AB block $[L-4,L-1]$ and are not
   strict reverse cross-arc obstructions.

6. **Determinant-one baseline branch**: A1 is primarily Layer 1
   algebra; A2, the channel-opening inequality $\Psi_0\le0$, is the first
   genuinely Layer 2 inequality for the determinant-one branch.

### C.4 Supersession and Planning Notes

- L2-R28 existence target is superseded by L2-R29.
- L2-R28 reflected-membership target is superseded by the concrete
  L2-R30–L2-R33 chain.
- L2-R16 remains superseded by L2-R21 because the operational $\kappa$ was
  circular; the proof-facing object is $\Chi_{\mathrm{rab}}$.
- L2-R18's all-phase $\Lambda$-dominance route remains superseded by the
  valley / run-skeleton compression L2-R19–L2-R24.
- Search should now be adversarial against the two sharp inputs:
  $\lambda_*<Q/K$ and $q_0+ki_h\equiv -1\pmod m$, not against generic
  endpoint-root existence.
- Keep this file, the safeguard note, and work-03 synchronized: this file is
  the compact result sequence; the ledgers retain discovery context and raw
  compute requests.
