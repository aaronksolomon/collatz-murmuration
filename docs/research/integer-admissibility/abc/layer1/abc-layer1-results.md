# ABC Layer 1 — Main Results

Date: 2026-07-02  
Source ledger: [`abc-layer1-work.md`](./abc-layer1-work.md)

Notation repair (2026-07-17): the mechanical support gap is written
$\mathfrak g_j=q_{j+1}-q_j$. Earlier Layer 1 work and archived proofs use
$g_j$ for the same object. Plain $g_j$ is reserved in current IA documents
for the closure gap $(R_j-X_j)/H$. The AB parent-anchor admissibility interval
is written $\mathcal A_p$; earlier Layer 1 results and proof drafts use $H_p$.
The parent-anchor comparison height is $h_A^{\mathrm{cmp}}(t)$; earlier results
and ledgers use $h_t$ for the same shifted AB height.

> **Scope note (2026-07-09).**  These results describe the geometry of the AB
> mechanical (Christoffel) word for a given near-critical row: its support-gap
> structure, rooted rotations, local Sturmian factors, determinant/cylinder
> addresses, and selected parent-anchor row families.  They are not a proved
> cycle-import mechanism.  A hypothetical integer cycle carries an arbitrary
> parity word; Layer 1 alone does not force that word into the mechanical
> support-gap corridor.  See
> [`integer-admissibility-directions.md`](../../integer-admissibility-directions.md)
> for the corrected framing and the bridge problem statement.

This document collects the theorem-grade algebraic results from the Layer 1
push (sessions 2026-07-01 to 2026-07-02).  Only algebraically established results
are included — data-only observations, stepping-stone probes, and heuristic
working notes remain in the ledger.

The setting throughout is:

```math
r = \frac{n}{u},
\qquad
s = r-1,
\qquad
1 < r < 2,
\qquad
\frac{1}{2} < s < \frac{3}{5},
\qquad
q_j = \left\lfloor \frac{jn}{u} \right\rfloor,
\qquad
\mathfrak g_j = q_{j+1} - q_j.
```

The near-critical slope range $\frac{3}{2} < r < \frac{8}{5}$ captures
$\frac{n}{u} \approx \log_2 3$.

---

## R0 — Layer 0 Survivor-Window Entry

Let $\alpha=\log_2 3$ and $c=2^{-71}$.  If a row satisfies the Layer 0
survivor-strip bound, then division by $u>0$ gives

```math
0<r-\alpha\le c(r-1).
```

Thus $r>\alpha>3/2$.  The upper inequality gives

```math
r\le\frac{\alpha-c}{1-c}.
```

Using the exact integer bounds

```math
3^{80}<2^{127},
\qquad
2^{71}>48,
```

we have $\alpha<127/80$ and $c<1/48$, whence

```math
\frac{\alpha-c}{1-c}
<
\frac{\frac{127}{80}-c}{1-c}
<
\frac85.
```

Therefore every Layer 0 survivor row lies in the Layer 1 near-critical window:

```math
\frac32<\frac n u<\frac85.
```

**Status**: Proved in IAP-L1-FP, L1.14.  This is the discharged I01.a
window-entry obligation.

---

## R1 — Gap-Word Rotation Coding

For $1 < r < 2$, the AB support gap satisfies

```math
\mathfrak g_j = 1 + \mathbf{1}_{\{\{jr\} \ge 1-s\}}.
```

Define the fractional phase $\theta_j = \{jr\}$ and integer gap coordinate

```math
d_j = jn - q_j u, \qquad 0 \le d_j < u, \qquad \{jr\} = \frac{d_j}{u}.
```

Every finite centered local word $w$ of radius $R$ determines a connected
cylinder component $I_w(s) = [A_w(s), B_w(s))$ such that $w$ occurs at $j$
iff $\theta_j \in I_w(s)$.

**Status**: Proved (standard Sturmian / rotation coding).

---

## R2 — General Wall-Depth Lemma

For a centered local word $w$ with cylinder component $I_w(s) = [A_w(s), B_w(s))$,
define the **integer depth**

```math
\delta_w = d_j - u\,A_w(s).
```

Then

```math
w \text{ occurs at } j
\iff
0 \le \delta_w < u\bigl(B_w(s)-A_w(s)\bigr).
```

Wall crossings between adjacent cylinder components occur exactly at integer depth
$0$ (left wall) and at depth equal to the cylinder width (right wall).

**Status**: Proved.

---

## R3 — Main-Cylinder Determinant Theorem

The centered radius-3 word **2212121** has cylinder

```math
I_{2212121}(s) = [s,\; 3-4s), \qquad \frac{1}{2} < s < \frac{3}{5}.
```

Setting

```math
\delta = d_j - (n-u),
\qquad
M = 8u - 5n,
```

the main-cylinder condition is exactly

```math
\textbf{2212121} \text{ occurs at } j
\iff
0 \le \delta < M.
```

Writing $J = j-1$ and $P = q_j-1$, the identity $\delta = Jn-Pu$ holds.
Therefore the cylinder condition takes the **intrinsic determinant form**

```math
0 \le Jn - Pu < 8u - 5n.
```

Every occurrence of **2212121** at index $j$ attaches a canonical determinant
pair $(P, J)$ with defect $\delta = Jn-Pu \in [0, M)$.

**Status**: Proved.

---

## R4 — Radius-3 Wall-Neighborhood Theorem

The completed wall partition around the main cylinder for
$\frac{1}{2} < s < \frac{3}{5}$ is:

| Word | Depth condition |
|---|---|
| **2122121** | $3u-2n \le \delta < 0$ |
| **2212121** | $0 \le \delta < 8u-5n$ |
| **2212122** | $8u-5n \le \delta < 5u-3n$ |

The wall graph is

```text
2122121  -- delta=0 -->  2212121  -- delta=M -->  2212122.
```

The union condition $3u-2n \le \delta < 5u-3n$ is exactly the
wall-neighborhood triple $\{$**2122121**, **2212121**, **2212122**$\}$.

**Status**: Proved.

---

## R5 — Determinant-One Cylinder Forcing

Let $U_{\mathrm{par}}/V_{\mathrm{par}}$ be a continued-fraction parent with
$V_{\mathrm{par}}n-U_{\mathrm{par}}u = 1$.  At support index
$j = V_{\mathrm{par}}+1$:

```math
\theta_j = \{(V_{\mathrm{par}}+1)r\} = s + \frac{1}{u},
\qquad
\delta = V_{\mathrm{par}}n - U_{\mathrm{par}}u = 1.
```

If $M = 8u-5n > 1$, then $0 < \delta < M$, and R3 forces the local context at
$j$ to be exactly **2212121**.

Moreover,
$q_{V_{\mathrm{par}}+1} = U_{\mathrm{par}}+1$, so the active phase
$p = U_{\mathrm{par}}+2$ satisfies

```math
p - 1 = q_{V_{\mathrm{par}}+1},
```

confirming **support adjacency**.  Support adjacency and the active-main wall
class are algebraic consequences of
$V_{\mathrm{par}}n-U_{\mathrm{par}}u = 1$ together with
$p = U_{\mathrm{par}}+2$; they
are not empirical data.

**Status**: Proved.

---

## R6 — Semiconvergent Chain Determinant Invariance

Fix parent $U_{\mathrm{par}}/V_{\mathrm{par}}$ and seed $(A, B)$ with
$V_{\mathrm{par}}A-U_{\mathrm{par}}B = 1$.  The **semiconvergent
chain** is

```math
(n_k, u_k) = (A+kU_{\mathrm{par}},\; B+kV_{\mathrm{par}}).
```

Every row on the chain satisfies
$V_{\mathrm{par}}n_k - U_{\mathrm{par}}u_k = 1$, so determinant-one is a
**chain invariant**.

The **cylinder margin** along the chain is

```math
M_k = 8u_k - 5n_k = (8B-5A) + k(8V_{\mathrm{par}}-5U_{\mathrm{par}}).
```

Since $U_{\mathrm{par}}/V_{\mathrm{par}} < 8/5$, we have
$8V_{\mathrm{par}}-5U_{\mathrm{par}} > 0$, so $M_k$ grows linearly with depth
$k$.

**Status**: Proved.

---

## R7 — Positive-Delta Determinant Perturbation

Starting from a determinant-one boundary row $(n, u)$ with
$V_{\mathrm{par}}n-U_{\mathrm{par}}u = 1$, replace
$u$ by $u_\Delta = u - \Delta$.  Then:

- **Determinant perturbation**:
  $\delta_\Delta = V_{\mathrm{par}}n - U_{\mathrm{par}}u_\Delta = 1 + U_{\mathrm{par}}\Delta$.
- **Margin change**: $M_\Delta = M_0 - 8\Delta$.

The **same-cylinder survival condition** (no-wrap branch) is
$0 \le \delta_\Delta < M_\Delta$, which reduces to

```math
(U_{\mathrm{par}}+8)\Delta < M_0 - 1.
```

Along the chain with margin $M_k$, same-cylinder survival at offset $\Delta$
requires

```math
k > \frac{(U_{\mathrm{par}}+8)\Delta + 1 - (8B-5A)}{8V_{\mathrm{par}}-5U_{\mathrm{par}}}.
```

**Status**: Proved.

---

## R8 — Epsilon Boundary Sign Identity

Let $\alpha = \log_2 3$, $u_{\max}(n) = \lfloor n/\alpha \rfloor$,
$\varepsilon(n,u) = n - \alpha u$, and $\Delta = u_{\max}(n) - u$.  Then

```math
\varepsilon(n,\; u_{\max}-\Delta) = \varepsilon(n,\; u_{\max}) + \alpha\Delta.
```

For any slack $\mathcal{S}_\kappa = \kappa z - \varepsilon$,

```math
\mathcal{S}_\kappa(n,\; u_{\max}-\Delta)
= \mathcal{S}_\kappa(n,\; u_{\max}) + \Delta(\kappa - \alpha).
```

Since $\kappa < \alpha$ for the Layer 0 survivor-band gate ($\kappa = 2^{-71}$),
each unit of $\Delta$ decreases the survivor-band slack by $\alpha - 2^{-71}
\approx \alpha$.

**Consequence**: a positive-$\Delta$ row satisfies $\varepsilon \le z/2^{71}$ only
if $z \ge \alpha 2^{71}$, requiring $n \gtrsim 10^{22}$.  Below that scale, the
Layer 0 survivor band contains only $\Delta = 0$ rows.

**Status**: Proved.

---

## R9 — Arrival-Region Theorem For Determinant Rays

For the chain
$(n_k, u_k) = (A+kU_{\mathrm{par}}, B+kV_{\mathrm{par}})$ with
$V_{\mathrm{par}}A-U_{\mathrm{par}}B=1$ and boundary offset
$\Delta$, define:

```math
k_{\mathrm{cyl}}(\Delta)
= \left\lceil \frac{(U_{\mathrm{par}}+8)\Delta + 1 - (8B-5A)}{8V_{\mathrm{par}}-5U_{\mathrm{par}}} \right\rceil,
\qquad
k_{\mathrm{CFsmall}}(\Delta)
= \left\lceil U_{\mathrm{par}}\Delta + \frac{V_{\mathrm{par}}+\Delta-B}{V_{\mathrm{par}}} \right\rceil.
```

The **wide-window same-cylinder region** is $k_{\mathrm{cyl}}(\Delta) \le k < k_{\mathrm{CFsmall}}(\Delta)$.

For $k \ge k_{\mathrm{CFsmall}}(\Delta)$, the row re-enters the main cylinder with
$\delta_\Delta J < u_{k,\Delta}$ (CF-small branch).

**Asymptotic scaling** for good parents
$U_{\mathrm{par}}/V_{\mathrm{par}} \approx \alpha$:

```math
k_{\mathrm{cyl}}(\Delta) \approx \frac{\alpha}{8-5\alpha}\,\Delta \approx 21.08\,\Delta,
\qquad
k_{\mathrm{CFsmall}}(\Delta) \approx P\Delta.
```

The wide-window interval is of length
$\approx U_{\mathrm{par}}\Delta - 21\Delta$; for high parents with large
$U_{\mathrm{par}}$ this is a genuinely long parametric handoff region, not a
finite-row artifact.

**Status**: Proved.

---

## R10 — CF-Small Bounded-Defect Classification

For any main-cylinder occurrence with determinant pair $(P, J)$ and defect
$\delta = Jn-Pu$, define the **support scale** $\kappa = J/u$.

The **CF-small condition** $\delta J < u$ (equivalently $\delta\kappa < 1$)
implies:

1. **Bounded defect**: $\delta < 1/\kappa$ at fixed support scale.
2. **Convergent/semiconvergent quality**: $|n/u - P/J| = \delta/(uJ) < 1/J^2$,
   so $P/J$ lies at the convergent / intermediate-convergent approximation scale
   for $n/u$.
3. **Survivor-band inheritance**: in the Layer 0 survivor band, $P/J$ is
   inherited from the CF / semiconvergent tree of $\log_2 3$.
4. **Diophantine ray**: for fixed coprime $(P, J)$ and fixed $\delta$, all
   rows satisfying $Jn-Pu = \delta$ lie on the ray
   $(n, u) = (n_0, u_0) + t(P, J)$.

The wide-window complement $1/\kappa \le \delta < M$ exists only when
$J(8-5r) > 1$, requiring roughly $J > 13$ near $r = \log_2 3$.  Wide-window
rows require carry/selector analysis to decide admissibility (Layer 2 handoff).

**Status**: Proved.

---

## R11 — Dominant Endpoint Slack

Fix entrance $b$, active phase $p$, and comparison phase $t$ with
$A_{p,t} = 2^{\ell_t}\Pi_p - 2^{\ell_p}\Pi_t > 0$.  When the center lower
endpoint for phase $t$ and the cap upper endpoint dominate, active emission
reduces to the single **integer slack**

```math
\Phi^{\mathbb{Z}}_{p,t}
= A_{p,t}\beta_p + B_{p,t} - \Pi_t\Pi_p h_A^{\mathrm{cmp}}(t) \ge 0,
```

where $B_{p,t} = -c_t\Pi_p + c_p\Pi_t$ and
$h_A^{\mathrm{cmp}}(t) = x_t - (1+\epsilon)m_A=h_A(t)-\epsilon m_A$.

The equivalent real endpoint form is

```math
\Phi_{p,t}
= \Pi_p\Pi_t \bigl(q_t(Q_p^{\mathrm{cap}}) - x_t + \epsilon m_A\bigr).
```

**Status**: Proved as an algebraic reduction.  Which endpoint wins (i.e., whether
center-$t$ is the maximal lower endpoint and cap is the minimal upper endpoint)
is the open dominance lemma that Layer 2 must address.

---

## R12 — Parent-Anchor Factorization

For a determinant-one row with parent
$U_{\mathrm{par}}/V_{\mathrm{par}}$ and active phase
$p = U_{\mathrm{par}}+2$, the
comparison phase is $t = 2$ (since $t = p - P = 2$).  The transport from $t=2$
to entrance $b = p+h$ factors through the fixed **parent-anchor segment**
$2 \to p$ with data $(U_{\mathrm{par}}, O_*, C_*)$, $\Pi_* = 3^{O_*}$:

```math
q_2(Q) = \frac{2^{U_{\mathrm{par}}} q_p(Q) - C_*}{\Pi_*}.
```

At the real $p$-cap endpoint ($q_p = m_A$):

```math
q_2\!\left(Q^{\mathrm{cap}}_p\right)
= \frac{2^{U_{\mathrm{par}}} m_A - C_*}{\Pi_*}.
```

The coefficient factors as

```math
A_{U_{\mathrm{par}}+2,2}
= 2^h \Pi_{U_{\mathrm{par}}+2}(2^{U_{\mathrm{par}}} - \Pi_*),
```

where $h = b - p$.  The sign of the $t=2$ endpoint is therefore controlled by
$2^P$ versus $\Pi_* = 3^{O_*}$, independent of the entrance offset $h$.

**Status**: Proved.

---

## Conditional Active-Context Finiteness

Combining R3 and R4: if the active/cap endpoint system forces the determinant
depth of the emitted cell to satisfy

```math
3u-2n \le d_j-(n-u) < 5u-3n,
```

then the active radius-3 context is one of exactly three words:
**2122121**, **2212121**, **2212122**.

If the negative-selector branch further implies $0 \le d_j-(n-u) < 8u-5n$,
the context is exactly **2212121**.

The remaining non-Sturmian prerequisite is the
**dominant-endpoint support-adjacency lemma**: for emitted center-to-cap active
cells in the negative-selector branch, the cleared endpoint inequalities force
$p = q_j+1$ (or place $p$ in a bounded finite list of support-adjacent
translates), giving $\delta = Jn-Pu$ with $(J, P) = (j-1, p-2)$.

**Status**: Open, but now clearly Layer 2-dependent.  The Layer 1 ledger
reframes the missing input as part of the parent-anchor endpoint interface:
endpoint dominance, determinant-depth localization, and support adjacency are
the remaining tasks.  Once that Layer 2 input is proved, active-context
finiteness follows from R3–R4.

---

## Layer 1 To Layer 2 Handoff Object

The handoff from Layer 1 to Layer 2 is the following precise structure:

```text
Parent-anchor endpoint interface:
  row:            determinant-one or positive-defect determinant ray
  parent:         U_par / V_par
  active phase:   p = U_par + 2
  anchor:         t = 2
  entrance:       h = b-p
  wall depth:     delta = Jn-Pu = d_j-(n-u)
  dominant slack: PhiZ_{U_par+2,2}(h, delta)
```

**Layer 2 proof obligations**:

1. $t=2$ **lower dominance** — among all cyclic center/order comparisons, the
   $t=2$ comparison gives the maximal lower bound.
2. **Cap upper dominance** — the cap bound is the minimal upper endpoint for
   phase $p=U_{\mathrm{par}}+2$.
3. **Monotone or finite-residue** behavior of
   $\Phi^{\mathbb{Z}}_{U_{\mathrm{par}}+2,2}(h,\delta)$.
4. **Contiguous determinant-one negative $h$-blocks**.
5. **Defect penalty**: $\delta > 1$ should remove the determinant-one negative
   block, explaining why positive-defect same-cylinder rows do not automatically
   inherit it.

Before these conditional Layer 2 obligations can be applied to an arbitrary
hypothetical cycle, two Layer 1 interface debts remain:

1. **I01.b — universal parent selection.**  Prove that every survivor row
   supplied by R0 admits parent/defect data satisfying the hypotheses of the
   parent-anchor construction.  The finite queue census is evidence within the
   preselected CF/semiconvergent catalog, not a universal row classification.
2. **I01.c — cycle-witness transport.**  Prove that the integer data of the
   original hypothetical cycle produce an admissible parent-anchor coordinate
   in $\mathcal A_p$.  In particular, verify that $\mathcal A_p$ expresses necessary conditions
   on the original cycle witness and not only on its AB comparison row.

These are formalized in IAP-L1-FP, L1.15.

A plausible Layer 2 normal form is

```math
\Phi^{\mathbb{Z}}_{U_{\mathrm{par}}+2,2}(h,\delta)
= C_0 - C_1 h - C_2(\delta-1) + \rho(h,\delta),
```

with $C_1, C_2 > 0$ and bounded or finite-state residue term $\rho$.  Proving
such a form would explain the entrance block, the positive-defect penalty, and
the stability of the $t=2$ interface.
