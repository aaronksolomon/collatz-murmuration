# AB Mechanical Word — Cycle Obstruction

**Date:** 2026-07-09  
**Status:** Layer 0 and Layer 1 proved unconditionally.
Layer 2 conditional on named debts in §Open Debts.

---

## Theorem

> **Theorem (AB Mechanical Word Obstruction).**  Let $(n,u)$ be any row with
> $n,u\ge 1$ and $n > u$.  The AB mechanical necklace $A(n,u)$ and all of its
> rooted rotations cannot be the parity word of a nontrivial positive integer
> Collatz cycle.

**Proof strategy.**  Assume for contradiction that $A(n,u)$ is the parity word
of a nontrivial positive integer Collatz cycle with row $(n,u)$.

- **Layer 0** shows that any survivor row lies in the thin strip
  $0 < \varepsilon(n,u) \le z(n,u)/2^{71}$.

- **Layer 1** shows the survivor strip forces $3/2 < n/u < 8/5$, and in this
  window the Beatty structure of $A(n,u)$ directly exhibits a determinant-one
  parent fraction $P/Q$ with all associated parent-anchor data
  $(P, Q, \Delta, \Pi_*, C_*, h, p, b, t, \chi_{\mathrm{rab}})$.  The
  cycle assumption on $A(n,u)$ places the active-phase coordinate $x_p$ inside
  the parent-anchor admissibility interval $\mathcal A_p$, so $\mathcal A_p \ne \varnothing$.

- **Layer 2** proves $\mathcal A_p = \varnothing$.  This contradicts $\mathcal A_p \ne
  \varnothing$ and so $A(n,u)$ cannot be a cycle parity word.

**Scope.**  The proof covers $A(n,u)$ and its rooted rotations.  Cyclic words
other than $A(n,u)$ in the same row are not covered.  The bridge from an
arbitrary integer-cycle word to the obstruction atlas remains open at program
level.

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

*Source: IAP-L0-FP (`abc-layer0-formal-proof-v2.md`).  All results in this
part are proved.*

**Setup.**  For a row $(n,u)$ with $n > u \ge 1$, set

```math
z = n - u, \qquad
\varepsilon(n,u) = n - u \log_2 3, \qquad
D(n,u) = 2^n - 3^u.
```

A row is *positive-denominator* when $\varepsilon > 0$.

---

**L0.1 — Positive denominator (Proved).**  Every nontrivial positive integer
Collatz cycle has a positive-denominator row.

*Proof.*  Composing $u$ odd accelerated steps gives $2^n x_0 = 3^u x_0 +
\rho(b)$ with $\rho(b) > 0$.  Periodicity gives $(2^n - 3^u)x_0 = \rho(b)
> 0$, so $D(n,u) > 0$.

---

**L0.2 — AB floor bound (Proved).**  By IAP-CB-FP, every positive-denominator
row satisfies $M(n,u) < z/\varepsilon$, where $M(n,u)$ is the row floor
certificate bounding the cycle minimum.

---

**L0.3 — Basin discharge (Proved).**  By Barina 2025, every positive integer
$x < 2^{71}$ reaches the trivial cycle.  If $M(n,u) < 2^{71}$, any cycle in
row $(n,u)$ has minimum below $2^{71}$, contradicting nontriviality.

---

**L0.4–L0.5 — Off-critical row exclusion (Proved).**  If $\varepsilon > z/2^{71}$
then $M < z/\varepsilon < 2^{71}$, and L0.3 excludes the row.  Therefore
every nontrivial cycle row satisfies $\varepsilon \le z/2^{71}$.

---

**L0.6 — Survivor strip (Proved).**

> *If a nontrivial positive integer Collatz cycle has row $(n,u)$, then*
>
> ```math
> 0 < \varepsilon(n,u) \le \frac{z(n,u)}{2^{71}}.
> ```

---

## Part II — Layer 1: AB Mechanical Word Geometry

*Source: IAP-L1-FP (`abc-layer1-formal-proof-v2.md`).  All results in this
part are proved.*

**Setup.**  Throughout Layer 1, set $r = n/u$ and $s = r - 1$.  Define

```math
q_j = \Bigl\lfloor \frac{jn}{u} \Bigr\rfloor, \quad
\mathfrak g_j = q_{j+1} - q_j, \quad
d_j = jn - q_j u, \quad
\theta_j = \frac{d_j}{u} = \Bigl\{ \frac{jn}{u} \Bigr\}.
```

---

**L1.1 — Support-gap rotation coding (Proved).**

> *For $1 < r < 2$:*
>
> ```math
> g_j = 1 + \mathbf{1}_{\{\theta_j \ge 1 - s\}}.
> ```
>
> *Every finite centered support-gap word $w$ is selected by a connected
> cylinder $I_w(s) = [A_w, B_w)$ with $w$ occurring at $j$ if and only if
> $\theta_j \in I_w(s)$.*

---

**L1.2 — Wall-depth criterion (Proved).**  For a centered support-gap word $w$
with cylinder $[A_w, B_w)$, define the wall-depth coordinate

```math
\delta_w = d_j - u A_w.
```

Then $w$ occurs at $j$ if and only if $0 \le \delta_w < u(B_w - A_w)$.

---

**L1.3 — Main cylinder determinant address (Proved).**  In the window
$1/2 < s < 3/5$, the support-gap word $2212121$ has cylinder $[s, 3-4s)$.
Set

```math
\delta = d_j - (n-u), \quad M = 8u - 5n.
```

Then $2212121$ occurs at $j$ if and only if $0 \le \delta < M$, and

```math
\delta = Jn - Pu, \quad J = j - 1,\ P = q_j - 1.
```

---

**L1.4 — Positive-defect parameterization (Proved).**  Rows $(n, u_\Delta)$
with $u_\Delta = u - \Delta u_0$ for small $\Delta \ge 0$ give defect
coordinates $\delta_\Delta = 1 + P\Delta$ and span $M_\Delta = M_0 - 8\Delta$.

---

**L1.5 — Determinant-one parent forcing (Proved).**

> *If $Qn - Pu = 1$ and $M = 8u - 5n > 1$, then $2212121$ occurs at
> $j = Q+1$ and the phase $p = P+2$ satisfies $p - 1 = q_{Q+1}$.*

For the AB mechanical necklace $A(n,u)$, the Beatty support positions
$q_j = \lfloor jn/u \rfloor$ lie on the mechanical orbit of $n/u$.  The
Farey structure of $n/u$ in the Layer 1 window (see L1.13) directly exhibits
a fraction $P/Q$ with $Qn - Pu = 1$.  L1.5 then gives the parent phase $p =
P+2$ as an explicit function of $A(n,u)$'s Beatty data.

---

**L1.6–L1.9 — Semiconvergent chain and positive-defect algebra (Proved).**
The parent $P/Q$ generates a determinant-one chain with span $M_k$ growing
linearly in $k$.  Positive-defect perturbations give exact recurrences for
$\delta_\Delta$ and $M_\Delta$.

---

**L1.10–L1.12 — Parent-anchor transport and cap endpoint (Proved).**  The
transport formula and cap endpoint are

```math
q_2(Q) = \frac{2^P q_p(Q) - C_*}{\Pi_*}, \qquad
q_2(Q_p^{\mathrm{cap}}) = \frac{2^P m_A - C_*}{\Pi_*}, \qquad
A_{P+2,2} = 2^h \Pi_{P+2}(2^P - \Pi_*),
```

where $m_A$ is the AB row minimum supplied by IAP-ABM-FP.

---

**L1.13 — Interface summary (Proved).**  The complete parent-anchor data for a
row in the Layer 1 window is

```math
(P,\, Q,\, \Delta,\, \Pi_*,\, C_*,\, h,\, p,\, b,\, t,\, \chi_{\mathrm{rab}}).
```

with $p = P+2$, $t = 2$, $b = p+h$.

---

**L1.14 — Survivor-window entry (Proved).**

> *If $0 < \varepsilon \le z/2^{71}$ then $3/2 < n/u < 8/5$.*

Combined with L0.6: any nontrivial cycle row lies in the Layer 1 window and
carries the full parent-anchor data from L1.5–L1.13.

---

**Layer 1 → Layer 2 handoff.**  Assume $A(n,u)$ is a cycle parity word with
row $(n,u)$.  By L0.6 and L1.14, the row is in the Layer 1 window.  By L1.5
and L1.13, the Beatty structure of $A(n,u)$ directly exhibits the parent
fraction $P/Q$ and the full parent-anchor tuple.

The admissibility interval $\mathcal A_p = [\alpha_p, \beta_p] \cap (r_Q + \Pi_p
\mathbb{Z})$ is defined around this data.  The cycle integers determined by
parity word $A(n,u)$ satisfy the cycle equations for that specific word; the
active-phase coordinate $x_p$ satisfies the admissibility conditions defining
$\mathcal A_p$.  Therefore the cycle assumption implies $x_p \in \mathcal A_p$ and hence $\mathcal A_p
\ne \varnothing$.

---

## Part III — Layer 2: Parent-anchor obstruction

*Source: IAP-L2-FP (`abc-layer2-formal-proof.md`).
Results in this part have mixed status; see markers.*

---

**L2-A1 — Parent-anchor definitions (Proved).**  Fix the row $(n, u_\Delta)$
and the parent-anchor tuple from the Layer 1 handoff.  Set

```math
\mu = \frac{2^P}{\Pi_*} + \epsilon, \qquad
\chi = \frac{C_*}{\Pi_*}, \qquad
\Psi(h) = \mu m_A - x_2 - \chi,
```

where $\epsilon$ is the local centered-gate parameter, $m_A$ is from
IAP-ABM-FP, and $x_2$ is the anchor comparison coordinate.

---

**L2-B1–B2 — Obstruction ladder (Proved).**

> ```math
> \Psi(h) < 0
> \;\Longrightarrow\;
> \Phi^{\mathbb{Z}}_{p,2} < 0
> \;\Longrightarrow\;
> \Gamma^{\mathrm{ctr}}_{p,2} > 0
> \;\Longrightarrow\;
> \mathcal A_p = \varnothing.
> ```

It suffices to prove $\Psi(h) < 0$.

---

**L2-C1–C7 — Profile Green response and repointed obstruction (Proved).**
The exact cyclic Green identity:

```math
z_j = \frac{1}{1-A_\Delta} \sum_k R^\Delta_{k+1 \to j} F_k^\Delta.
```

Clearance decomposition:

```math
\Psi_\Delta = \Psi_0 - \mathcal{C}_\Delta, \qquad
\mathcal{C}_\Delta = z_2 - \mu_\Delta z_{r_\Delta} - \mu_\Delta g^0_{r_\Delta} + T_{\mathrm{drift}}.
```

Two-arc kernel good-sign regime: $A_\Delta < B_h < 1$.

---

**L2-D1–D9 — Reflected minimizer and endpoint-root analysis (Proved).**
Profile minima occur at $A \to B$ transition valleys.  The rooted run skeleton
collapses to $B^{2+c_i}A$ with $c_i \in \{0,1\}$, $m = 2n-3u_\Delta$,
$k = 8u_\Delta - 5n$.  Multiplier walk $W(t) = C(t) - \lambda_* t$.  The
active pair $(L_*, p_*)$ satisfies $\delta_* > 0$ and provides a lower count
$N_i(L_*) \ge p_*$ for all cuts $i$.

---

**L2-D10 — Lemma N: Row upper-approximant exclusion (OPEN).**

For $K \equiv -k^{-1} \pmod{m}$ and $Q = (kK+1)/m$:

```math
\alpha < \lambda_* < Q/K, \qquad
mQ - kK = 1, \qquad
m - K \le Q_+, \qquad
K > L_* \Rightarrow K - L_* < Q_+.
```

*Debt L2-D10.a:* Prove $\lambda_* < Q/K$.  
*Debt L2-D10.b:* Prove the denominator-exclusion range $m-K \le Q_+$ and
related bounds.

---

**L2-D11–D12 — Dangerous-set saturation and singleton barrier
(Conditional on Lemma N).**  Under Lemma N: $\mathcal{D} = \{1,\ldots,m-1\}$;
the unique allowed orbit point is $q = m-1$.

---

**L2-D13 — Lemma P: Parent-anchor top-cut theorem (OPEN).**  The reflected
parent-anchor cut satisfies $q(i_h) = m-1$.

*Debt L2-D13.a:* Prove that the reflected AB-boundary convention identifies
$i_h$ with mechanical coordinate $q = m-1$.

---

**L2-D14 — Endpoint-root membership (Conditional on Lemma N and Lemma P).**
Under Lemma N and Lemma P: $i_h \in E_{\rho_*}$.

---

**L2-E1–E3 — Source dominance and transport orientation
(Conditional).**

| Step | Status | Content |
|---|---|---|
| L2-E1 | Conditional on L2-D14 | $G_t \ge 0$ for $1 \le t < m$; reflected cut is run-profile minimum |
| L2-E2 | Conditional on L2-E1 | $A_t > P_{\mathrm{cyc}}$; complementary product $B_t < 1$ |
| L2-E3 | Conditional + finite table verified | $R^\Delta_{p \to s_h} < 1$; upper reflected transport sign |

---

**L2-F1–F12 — Exact-contact clearance (D2 contact branch) (Proved).**  Only
the moving boundary $\tau$ gives exact contacts, at depths $r \in \{0,1,2,3\}$.
A terminal collision forces $i_h = m-1$ and all contacts lie inside the
terminal AB block $[L-4, L-1]$ — not a strict reverse cross-arc.

> **L2-F12.**  Every reflected exact-contact collision is endpoint-tie,
> same-arc, or good-cross.

---

**L2-G1 — Conditional Layer 2 theorem (Conditional on Lemma N, Lemma P,
TC, LB, B0).**

> *Under the parent-anchor data from the Layer 1 handoff and the five closure
> conditions:*
>
> ```math
> \mathcal A_p = \varnothing.
> ```

---

**L2-G2 — AB mechanical word obstruction (Conditional on L2-G1).**

*Proof.*  Assume $A(n,u)$ is a cycle parity word.  By L0.6, the row is in the
survivor strip.  By L1.14, the row is in the Layer 1 window.  By the Layer 1
handoff, $A(n,u)$'s Beatty structure exhibits the parent-anchor tuple, and the
cycle assumption gives $\mathcal A_p \ne \varnothing$.  By L2-G1 (conditional), $\mathcal A_p =
\varnothing$.  Contradiction.  Therefore $A(n,u)$ is not a cycle parity word.
$\square$

---

## Open Debts

The following debts are required to close L2-G1 and complete the proof.

| Debt | Location | What is needed |
|---|---|---|
| **N.a** | L2-D10 | $\lambda_* < Q/K$: row upper-corridor placement |
| **N.b** | L2-D10 | Denominator-exclusion range: $m-K \le Q_+$ and related bounds |
| **P.a** | L2-D13 | Reflected AB-boundary convention identifies $i_h$ with $q = m-1$ |
| **LB** | L2-HC1 | Lower two-arc sign: kernel positivity window, transported source-mass, drift-spike |
| **B0** | L2-HC1 | Baseline channel: $\Psi_0 \le 0$ for determinant-one rows |
| **TC** | L2-HC1 | Tie classification: $G_t > 0$ strictly, or imprimitive tie cases are harmless |

*Partial closures already recorded:*  The upper reflected transport sign (part
of LB) is closed by L2-E3.  The exact-contact reverse-cross sub-branch (part
of LB) is closed by L2-F1–F12.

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
    A(n,u) Beatty structure → parent P/Q with Qn−Pu=1
    → full parent-anchor data (P,Q,Δ,Π*,C*,h,p,b,t,χ_rab)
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
    L2-G2: A(n,u) is not a cycle parity word  ◻
```

---

## Source Files

| Layer | Formal proof | Proof sequence | Results |
|---|---|---|---|
| 0 | [abc-layer0-formal-proof-v2.md](abc-layer0-formal-proof-v2.md) | [abc-layer0-proof-sequence.md](abc-layer0-proof-sequence.md) | [abc-layer0-results.md](../../abc/layer0/results/abc-layer0-results.md) |
| 1 | [abc-layer1-formal-proof-v2.md](abc-layer1-formal-proof-v2.md) | [abc-layer1-proof-sequence.md](abc-layer1-proof-sequence.md) | [abc-layer1-results.md](../../abc/layer1/results/abc-layer1-results.md) |
| 2 | [abc-layer2-formal-proof.md](abc-layer2-formal-proof.md) | [abc-layer2-proof-sequence.md](abc-layer2-proof-sequence.md) | [abc-layer2-results.md](../../abc/layer2/results/abc-layer2-results.md) |

Supporting ledgers:
[abc-layer2-debt-ledger-01.md](../../abc/layer2/work/abc-layer2-debt-ledger-01.md),
[abc-layer2-debt-ledger-02.md](../../abc/layer2/work/abc-layer2-debt-ledger-02.md),
[abc-layer2-debt2-contact-branch-proof.md](../../abc/layer2/proofs/abc-layer2-debt2-contact-branch-proof.md).

Working subfolders:
[floor-phase-work/](../../abc/layer2/floor-phase-work/navigation/README.md),
[d1-d3-work/](../../abc/layer2/d1-d3-work/navigation/README.md),
[lemma5-work/](../../selector-phase/lemma5-work/navigation/README.md).
