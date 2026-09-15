# AB Mechanical Word Obstruction — Merged Proof Sequence

**Date:** 2026-07-09  
**Status:** Proof sequence assembled; open debts marked. Layer 0 and most of
Layer 1 proved unconditionally. Layer 2 conditional on named debts below.
I01.b and I01.c from the earlier general-cycle framing do not apply here:
the AB mechanical word supplies its parent-anchor data directly.

---

## Scope and proof strategy

**Target theorem.**  The AB mechanical necklace $A(n,u)$ and all of its rooted
rotations cannot be the parity word of a nontrivial positive integer Collatz
cycle in any Layer 0 survivor row.

**Why I01.b and I01.c are not debts here.**  In the general-cycle framing,
I01.b and I01.c were needed to show that an *arbitrary* integer-cycle word
produces coordinates in $\mathcal A_p$.  For the narrow proof, the input word is fixed
as the AB mechanical necklace $A(n,u)$.  Two things are then immediate:

- *Parent selection (was I01.b)*: $A(n,u)$'s Beatty support positions directly
  exhibit the determinant-one parent.  L1.3 and L1.5 supply the parent $P/Q$
  satisfying $Qn - Pu = 1$ from $A(n,u)$'s support-gap structure.  No
  additional proof is needed.

- *Witness transport (was I01.c)*: The Layer 2 interval $\mathcal A_p$ is constructed
  around the AB word's own parent-anchor data.  If $A(n,u)$ is a cycle parity
  word, the cycle integer coordinates are determined by the cycle equations on
  that specific word, and the active-phase coordinate $x_p$ lies in $\mathcal A_p$ by
  the definition of parent-anchor admissibility for $A(n,u)$.  This is
  definitional, not a transport theorem.

**Proof structure.**

```
Assume A(n,u) is a cycle parity word.
    │
    ├─ L0.6: row (n,u) is a survivor strip row
    │
    ├─ L1.14: 3/2 < n/u < 8/5
    │
    ├─ L1.3, L1.5: A(n,u)'s Beatty structure exhibits parent P/Q
    │              with Qn−Pu=1; parent-anchor data is directly available
    │
    ├─ Layer 2 setup: cycle integers on A(n,u) place x_p ∈ \mathcal A_p,
    │                 so \mathcal A_p ≠ ∅
    │
    └─ Layer 2 obstruction: under remaining debts, \mathcal A_p = ∅
                             — contradiction.
```

**What this does not prove.**  Non-AB cyclic words in the same row $(n,u)$ are
not covered.  The bridge from "arbitrary integer-cycle word → obstructed channel"
remains open at program level.

---

## Global dependencies

| Label | Source | Role |
|---|---|---|
| **IAP-CB-FP** | `../cycle-bounds/cycle-length-bound-standalone.md` | Direct AB Envelope and row floor certificate $M(n,u)$ |
| **IAP-ABM-FP** | `../ab-minimax/ab-minimax-proof.md` | AB row-minimum $m_A$; maximal-floor property |
| **Barina 2025** | Barina, *J. Supercomputing* 81 (2025) | Verified basin $x < 2^{71}$ |
| **Beatty 1926** | *Amer. Math. Monthly* 33 (1926) | Floor-sequence support positions |
| **Morse–Hedlund 1940**, **Lothaire 2002**, **Pytheas Fogg 2002** | Standard references | Sturmian rotation codings, cylinder intervals |
| **Berstel et al. 2009** | CRM Monograph Vol. 27 | Christoffel words, balanced necklaces |
| **Hardy–Wright 2008** | *Introduction to the Theory of Numbers* | Continued fractions, Farey neighbors |

---

## Part I — Layer 0: Survivor strip

**Canonical label:** IAP-L0-FP.  Full detail: `abc-layer0-formal-proof-v2.md`.  
All Layer 0 results are proved unconditionally.

### Setup (D0.1–D0.3)

```math
z = n-u,
\qquad
\varepsilon(n,u) = n - u\log_2 3,
\qquad
D(n,u) = 2^n - 3^u.
```

A row is **positive-denominator** when $\varepsilon > 0$.  A row is **excluded**
if it supports no nontrivial positive integer Collatz cycle.

### L0.1 — Positive denominator (**Proved**)

Every positive integer Collatz cycle has positive-denominator row.

*Proof.* Composing $u$ odd accelerated maps gives
$2^n x_0 = 3^u x_0 + \rho(b)$ with $\rho(b)>0$.  Periodicity forces
$(2^n-3^u)x_0 = \rho(b)>0$, so $D(n,u)>0$.

### L0.2–L0.3 — AB floor bound and basin discharge (**Proved**)

From IAP-CB-FP: $M(n,u) < z/\varepsilon$ for every positive-denominator row.
If $M(n,u) < 2^{71}$, any cycle coordinate is below $2^{71}$ and reaches the
trivial cycle by Barina's verified basin — contradiction.

### L0.4–L0.5 — Off-critical exclusion (**Proved**)

$\varepsilon > z/2^{71}$ gives $M < z/\varepsilon < 2^{71}$, so the row is
excluded.  Every positive-denominator row outside the thin strip
$\varepsilon \le z/2^{71}$ is excluded.

### L0.6 — Main cycle consequence (**Proved**)

> **Theorem L0.6.**  If a nontrivial positive integer Collatz cycle has row
> $(n,u)$, then
> ```math
> \boxed{0 < \varepsilon(n,u) \le \frac{z(n,u)}{2^{71}}.}
> ```

---

## Part II — Layer 1: AB mechanical word geometry

**Canonical label:** IAP-L1-FP.  Full detail: `abc-layer1-formal-proof-v2.md`.

Layer 1 analyzes the AB mechanical necklace $A(n,u)$ in any survivor row.
All results through L1.14 are proved.  L1.15 in the general framing listed
I01.b and I01.c as open debts; **those debts do not arise in the narrow proof**
(see §Scope above).

### L1.0 — Layer 0 input

Import L0.6.  Any nontrivial cycle row satisfies $0 < \varepsilon \le z/2^{71}$.

Set $r = n/u$, $s = r-1$.  Define support positions and gaps:

```math
q_j = \lfloor jn/u \rfloor,
\qquad
\mathfrak g_j = q_{j+1} - q_j,
\qquad
d_j = jn - q_j u,
\qquad
\theta_j = d_j/u = \{jn/u\}.
```

### L1.1 — Support-gap rotation coding (**Proved**)

For $1 < r < 2$:

```math
g_j = 1 + \mathbf{1}_{\{\theta_j \ge 1-s\}}.
```

Every finite centered support-gap word $w$ is selected by a connected cylinder
$I_w(s) = [A_w, B_w)$ with $w$ occurring at $j \iff \theta_j \in I_w(s)$.

### L1.2–L1.4 — Wall-depth, cylinder-selection, main-cylinder address (**Proved**)

For $w = 2212121$: cylinder $I_{2212121}(s) = [s, 3-4s)$, wall-depth
$\delta = d_j - (n-u)$, span $M = 8u - 5n$.

```math
2212121\text{ occurs at }j
\iff
0 \le \delta < M,
\qquad
\delta = Jn - Pu,\quad J = j-1,\; P = q_j-1.
```

### L1.5 — Determinant-one parent forcing (**Proved**)

> If $Qn - Pu = 1$ and $M = 8u-5n > 1$, then $2212121$ occurs at $j = Q+1$ and
> $p = P+2$ satisfies $p-1 = q_{Q+1}$.

**For the narrow proof:** this is the key step replacing I01.b.  The
AB mechanical word $A(n,u)$ has its support positions at $q_j = \lfloor jn/u
\rfloor$.  The Farey structure of $n/u$ in the Layer 1 window directly exhibits
a fraction $P/Q$ with $Qn - Pu = 1$.  L1.5 then gives the parent-anchor phase
$p = P+2$ as an explicit function of $A(n,u)$'s Beatty data — no inference from
an arbitrary cycle word is needed.

### L1.6–L1.12 — Semiconvergent chains, positive-defect algebra, transport (**Proved**)

The parent $P/Q$ generates a determinant-one chain with $M_k$ growing linearly.
Positive-defect perturbations give $\delta_\Delta = 1 + P\Delta$,
$M_\Delta = M_0 - 8\Delta$.  Parent-anchor transport:

```math
q_2(Q) = \frac{2^P q_p(Q) - C_*}{\Pi_*},
\qquad
q_2(Q_p^{\mathrm{cap}}) = \frac{2^P m_A - C_*}{\Pi_*},
\qquad
A_{P+2,2} = 2^h \Pi_{P+2}(2^P - \Pi_*).
```

### L1.13–L1.14 — Interface summary and survivor-window entry (**Proved**)

> **Theorem L1.14.**  $0 < \varepsilon \le z/2^{71} \Longrightarrow 3/2 < n/u < 8/5$.

Any survivor row in this window has the full Layer 1 support-gap, cylinder,
determinant-parent, and parent-anchor transport structure.

### Narrow handoff (replaces L1.15 I01.b/I01.c)

**Claim (direct, no debt).**  Fix a Layer 0 survivor row $(n,u)$ in which
$A(n,u)$ is assumed to be a cycle parity word.  Then:

1. The Beatty structure of $A(n,u)$ directly exhibits a parent fraction $P/Q$
   satisfying $Qn - Pu = 1$ (from L1.3 + L1.5 applied to $A(n,u)$ itself).

2. The Layer 2 parent-anchor data
   $(P, Q, \Delta, \Pi_*, C_*, h, p, b, t, \Chi_{\mathrm{rab}})$ is
   determined by $A(n,u)$'s structure via L1.5–L1.12.

3. The cycle integer coordinates on parity word $A(n,u)$ determine a minimum
   coordinate $x_{\min}$ and an active-phase coordinate $x_p$.  By the
   definition of $\mathcal A_p$ as the Layer 2 admissibility interval for $A(n,u)$'s
   parent-anchor data, $x_p \in \mathcal A_p$, hence $\mathcal A_p \ne \varnothing$.

Point 3 is a direct consequence of the cycle assumption on $A(n,u)$ and the
definitions — not a transport theorem requiring a separate proof.

---

## Part III — Layer 2: Parent-anchor obstruction

**Canonical label:** IAP-L2-FP.  Full detail: `abc-layer2-formal-proof.md`.

Given the parent-anchor data from the narrow handoff above, Layer 2 proves
$\mathcal A_p = \varnothing$ — contradicting point 3 of the narrow handoff.  This is the
obstruction.  Several internal results are proved; remaining open debts are
listed in §Open Debts below.

### L2-A1 — Parent-anchor definitions

Fix row $(n, u_\Delta)$ with parent-anchor data $(P, Q, \Delta, \Pi_*, C_*,
h, p, b, t, \Chi_{\mathrm{rab}})$ from the narrow handoff, with $p = P+2$,
$t = 2$, $b = p+h$.

```math
\mu = \frac{2^P}{\Pi_*} + \epsilon,
\qquad
\chi = \frac{C_*}{\Pi_*},
\qquad
\Psi(h) = \mu m_A - x_2 - \chi.
```

### L2-B1–B2 — Obstruction ladder (**Proved**)

```math
\Psi(h) < 0
\;\Longrightarrow\;
\Phi^{\mathbb Z}_{p,2} < 0
\;\Longrightarrow\;
\Gamma^{\mathrm{ctr}}_{p,2} > 0
\;\Longrightarrow\;
\mathcal A_p = \varnothing.
```

It suffices to prove $\Psi(h) < 0$.

### L2-C1–C7 — Profile Green response and repointed obstruction (**Proved**)

Exact cyclic Green identity:

```math
z_j = \frac{1}{1-A_\Delta}\sum_k R^\Delta_{k+1 \to j} F_k^\Delta.
```

Clearance decomposition:

```math
\Psi_\Delta = \Psi_0 - \mathcal C_\Delta,
\qquad
\mathcal C_\Delta = z_2 - \mu_\Delta z_{r_\Delta} - \mu_\Delta g^0_{r_\Delta} + T_{\mathrm{drift}}.
```

Two-arc kernel good-sign regime: $A_\Delta < B_h < 1$.

### L2-D1–D9 — Reflected minimizer and endpoint-root analysis (**Proved**)

Profile minima occur at $A\to B$ transition valleys.  The rooted run skeleton
collapses to $B^{2+c_i}A$, $c_i \in \{0,1\}$, with $m = 2n-3u_\Delta$,
$k = 8u_\Delta - 5n$, multiplier walk $W(t) = C(t) - \lambda_* t$.

The active pair $(L_*, p_*)$ from L2-D9 gives $\delta_* > 0$ and the
critical-window lower count $N_i(L_*) \ge p_*$ for all cuts $i$.

### L2-D10 — Lemma N: Row upper-approximant exclusion

**Status: OPEN.  Debts L2-D10.a and L2-D10.b.**

For $K \equiv -k^{-1} \pmod m$ and $Q = (kK+1)/m$:

```math
\alpha < \lambda_* < Q/K,
\qquad
mQ - kK = 1,
\qquad
m-K \le Q_+,
\qquad
K > L_* \Rightarrow K-L_* < Q_+.
```

- **Debt L2-D10.a:** Prove $\lambda_* < Q/K$.
- **Debt L2-D10.b:** Prove the denominator-exclusion range.

### L2-D11–D12 — Dangerous-set saturation and singleton barrier (Conditional on L2-D10)

Given Lemma N: $\mathcal D = \{1,\ldots,m-1\}$; the unique allowed orbit point
is $q = m-1$.

### L2-D13 — Lemma P: Parent-anchor top-cut theorem

**Status: OPEN.  Debt L2-D13.a.**

The reflected parent-anchor cut satisfies $q(i_h) = m-1$.

- **Debt L2-D13.a:** Prove that the reflected AB-boundary convention identifies
  $i_h$ with mechanical coordinate $q = m-1$.

### L2-D14 — Reflected endpoint-root membership (Conditional on L2-D10, L2-D13)

Under Lemma N and Lemma P: $i_h \in E_{\rho_*}$.

### L2-E1–E3 — Source dominance and transport orientation (Conditional chain)

| Lemma | Status | Content |
|---|---|---|
| L2-E1 | Conditional on L2-D14 | $G_t \ge 0$ for $1 \le t < m$; reflected cut is run-profile minimum |
| L2-E2 | Conditional on L2-E1 | $A_t > P_{\mathrm{cyc}}$; complementary product $B_t < 1$ |
| L2-E3 | Conditional on L2-E2 + finite table | $R^\Delta_{p\to s_h} < 1$; upper reflected transport sign (**finite table verified**) |

### L2-F1–F12 — Exact-contact clearance branch (D2 contact branch) (**Proved**)

Only the moving boundary $\tau$ gives exact contacts, at depths
$r \in \{0,1,2,3\}$.  Terminal collision implies $i_h = m-1$ and all contacts
lie inside the terminal AB block $[L-4, L-1]$ — not strict reverse cross-arc.
**L2-F12:** every reflected exact-contact collision is endpoint-tie, same-arc,
or good-cross.

### L2-G1 — Conditional Layer 2 theorem

**Conditional on: Lemma N, Lemma P, TC, LB, B0.**

Under the parent-anchor data and three closure hypotheses:

```math
\mathcal A_p = \varnothing.
```

### L2-G2 — Narrow AB obstruction corollary

**Status: Conditional on open debts below.  I01.b/I01.c not required.**

*Proof sketch.*  Assume $A(n,u)$ is a cycle parity word.  L0.6 places the row
in the survivor strip; L1.14 places it in the near-critical window.  The narrow
handoff (§Part II) gives parent-anchor data directly from $A(n,u)$'s structure
and infers $\mathcal A_p \ne \varnothing$.  L2-G1 (conditional) gives $\mathcal A_p = \varnothing$.
Contradiction.  Therefore $A(n,u)$ is not a cycle parity word.

---

## Open Debts — Consolidated Ledger

With I01.b and I01.c removed, the remaining open debts are:

| Debt | Location | Condition needed |
|---|---|---|
| **Lemma N (L2-D10.a)** | L2-D10 | $\lambda_* < Q/K$: row upper-corridor placement |
| **Lemma N (L2-D10.b)** | L2-D10 | Denominator-exclusion range $m-K \le Q_+$, etc. |
| **Lemma P (L2-D13.a)** | L2-D13 | Reflected AB-boundary convention gives $q(i_h)=m-1$ |
| **LB** | L2-HC1 | $\Psi_\Delta < 0$: lower two-arc sign, kernel positivity, drift-spike |
| **B0** | L2-HC1 | $\Psi_0 \le 0$: baseline channel opens for determinant-one rows |
| **TC** | L2-HC1 | $G_t > 0$ strictly, or imprimitive equality cases are harmless (may be vacuous) |

The upper reflected transport sign (part of LB) is **closed** by L2-E3.  The
exact-contact reverse-cross sub-branch (part of LB) is **closed** by L2-F1–F12.
The remaining LB work is the lower two-arc sign, kernel positivity window,
transported source-mass, and drift-spike.

---

## Proof chain

```
                    IAP-CB-FP, Barina 2025
                           │
               L0.1–L0.5 (proved)
                           │
              L0.6 (proved): survivor strip
                           │
              L1.14 (proved): 3/2 < n/u < 8/5
                           │
       L1.1–L1.12 (proved): A(n,u) support-gap, Beatty parent P/Q
                           │
   Narrow handoff (direct from A(n,u) structure — no I01.b/I01.c)
       exhibits parent-anchor data; cycle assumption → \mathcal A_p ≠ ∅
                           │
           L2-A1: parent-anchor setup (IAP-ABM-FP supplies m_A)
                           │
           L2-B1–B2 (proved): \mathcal A_p=∅ ⟸ Ψ(h)<0
                           │
       L2-C1–C7 (proved): Green response, repointed obstruction
                           │
       L2-D1–D9 (proved): run skeleton, active pair (L*,p*), δ*>0
                           │
   L2-D10 [OPEN: Lemma N] ── L2-D13 [OPEN: Lemma P]
                   │                    │
         L2-D11–D12 (conditional)   L2-F1–F12 (PROVED: contact branch)
                   │                    │
         L2-D14 (conditional)          │
                   │                    │
         L2-E1–E3 (conditional)   [LB upper sign: PROVED by E3]
                   │
   [LB lower sign: OPEN] ── [B0: OPEN] ── [TC: OPEN if needed]
                   │
         L2-G1 (conditional: N, P, TC, LB, B0)
                   │
         L2-G2: A(n,u) is not a cycle parity word  ◻
```

---

## Document index

| File | Contents |
|---|---|
| [abc-layer0-formal-proof-v2.md](abc-layer0-formal-proof-v2.md) | Layer 0 formal proof (IAP-L0-FP) |
| [abc-layer0-proof-sequence.md](abc-layer0-proof-sequence.md) | Layer 0 proof sequence |
| [abc-layer1-formal-proof-v2.md](abc-layer1-formal-proof-v2.md) | Layer 1 formal proof (IAP-L1-FP) |
| [abc-layer1-proof-sequence.md](abc-layer1-proof-sequence.md) | Layer 1 proof sequence |
| [abc-layer2-formal-proof.md](abc-layer2-formal-proof.md) | Layer 2 formal proof (IAP-L2-FP) |
| [abc-layer2-proof-sequence.md](abc-layer2-proof-sequence.md) | Layer 2 proof sequence |
| [abc-layer2-debt-ledger-01.md](../../abc/layer2/work/abc-layer2-debt-ledger-01.md) | L2 debt register 01 |
| [abc-layer2-debt-ledger-02.md](../../abc/layer2/work/abc-layer2-debt-ledger-02.md) | L2 debt register 02 |
| [abc-layer2-debt2-contact-branch-proof.md](../../abc/layer2/proofs/abc-layer2-debt2-contact-branch-proof.md) | D2 contact-branch proof (proved) |
| [floor-phase-work/](../../abc/layer2/floor-phase-work/navigation/README.md) | Floor-phase selector, Lemma F |
| [d1-d3-work/](../../abc/layer2/d1-d3-work/navigation/README.md) | D1/D3 branch proofs |
| [lemma5-work/](../../selector-phase/lemma5-work/navigation/README.md) | Lemma 5 working notes |

Bridge problem: open at program level.
