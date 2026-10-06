# D1–D3 to Selector Separation: Research State and Cycle Exclusion Path

**Date:** 2026-06-24  
**Audience:** researcher familiar with the proof-outline v3 and the D1-D3 routing explainer  
**Purpose:** Explain what D1-D3 established and where they stalled, record the pivot to the
selector-separation framing of L5-main, describe what remains hard, and connect all of this
to the goal of extending computational cycle exclusion bounds (currently $2^{71}$ starting-value
verification by Barina 2025; $n > 2.18 \times 10^{11}$ cycle-length bound by Hercher 2023).

**Position in the series.**
- `integer-admissibility-explainer.md` — AB minimax, cycle coordinates, pullback strategy
- `d1-d3-routing-explainer.md` — cap interval, harmful middle, D1/D2/D3 chain, L5B
- **This document** — what D1-D3 established; the L5-main pivot; L1B routing gaps; certification path

---

## 0. Orientation: The Proof Goal and the Computational Target

The integer admissibility program aims to prove there are no positive integer Collatz cycles
for large rows $(n, u)$.  The proof strategy is:

1. **Route** every large cycle candidate into the AB stability cell
   $\mathcal{D}_{\mathrm{AB}}(f, C_{\mathrm{AB}})$ or a complement branch (L1B).
2. **Reduce** the D_AB branch to a lift-zero entrance value $Q_b = r_2(s)$ via L2–L4.
3. **Force a contradiction** by showing the pullback threshold $\Theta_{\mathrm{all}} > 0$
   even though $E = 0$ (L5-main).

The **computational target** is a row-by-row cycle-exclusion certificate that could be
verified efficiently enough to push the no-cycle bound beyond its current level
(Barina 2025 verified all starting values up to $2^{71}$; Hercher 2023 proved every
nontrivial cycle has $> 1.375 \times 10^{11}$ odd steps).

The key question is: what does the proof framework contribute, and where does the
remaining mathematical gap prevent clean computational closure?

---

## 1. Quick Recap: What D1-D3 Were Solving

After L2–L4, the only surviving hard-band candidates have a **singleton entrance**:
$Q_b = r_2(s)$ is the unique integer determined by a long forced zero-address suffix $s$.
The L5-main obligation is to show this singleton $Q_b$ cannot pass the AB floor check at
any active phase $p$.

**Active cell $p$** — a contact point where the transported shadow coordinate
$q_p(Q_b) = (2^{\ell_p} Q_b - c_p) / 3^{o_p}$ nearly equals the AB floor $m_A$.
The **cap interval** $I_p = [\alpha_p, \beta_p] \cap \mathbb{Z}$ in the entrance variable
is the set of integers that would produce a bad contact.
The **harmful middle** $H_p = I_p \cap (r_Q + 3^{o_p}\mathbb{Z})$ is the subset of $I_p$
actually reachable given the 3-adic residue constraint $Q_b \equiv r_Q \pmod{3^{o_p}}$.

**D1, D2, D3** are three named proof debts that together were designed to close L5-main via
a reduction to interval-residue avoidance:

| Debt | Task |
|------|------|
| D1 | Show $\beta_p = \lfloor \widehat{U}_p \rfloor$ is the tightest integer upper bound on $Q_b$ |
| D2 | Show $H_p = \varnothing$ for all theorem-scope cells (primary), or route $Q_b \in H_p$ through D3/L5B (fallback) |
| D3 | If $Q_b \in H_p$, prove the suffix geometry forces $G_A^-(w) \geq c_0$ via L5B |

The **cap-residue route** is: D1 → D3 (using D1 vocab) → D2 (using D1+D3) → L5-main closed.

---

## 2. What D1-D3 Established

### 2.1 D1: Cap Endpoint Dominance

D1 reduces to a family of integer-floor margin checks.  For each active cell $p$ and each
competing upper endpoint $V_{p,j}$, define the **D1 residual**

$$
N_{p,j} - m_p Q_{p,j} \geq 0,
$$

where $m_p = \lfloor \widehat{U}_p \rfloor$ is the integer AB-floor cap.

**Certification.** Row $(1024, 646)$, $B = 24$, $C = 8$:  
- 96 frontier records; 5,480 upper endpoints; 196,800 constraint margins evaluated.  
- **Zero negative D1 residuals.**  
- Every active cap record has an `order:p151` endpoint tie; the harmless-tie lemma passes
  on all 5,480 (same-integer-floor-band, D1 holds).

**What is not yet proved.** The center-family error bound — for competing endpoints with
$A_i > (1 + \varepsilon) m_A$, the clipped cap-floor margin requires an additional
error-invariant argument that is not yet established universally.  D1 is therefore
"exact selected-record evidence; general theorem open."

### 2.2 D2: Selector Trichotomy and the Empty-H_p Route

D2 is the main gate.  The **selector-alignment number** is

$$
\tau_p = [\beta_p - r_Q]_{3^{o_p}},
$$

where $r_Q = 2^{-\ell_p} c_p \pmod{3^{o_p}}$.  The equivalence is exact:

$$
H_p = \varnothing \;\Longleftrightarrow\; \tau_p \geq W_p.
$$

**Certification.**

| Panel | Records | Selector hits ($H_p > 0$) | $\tau_p / W_p$ min at row 1024 |
|-------|---------|--------------------------|-------------------------------|
| Row 89 | 6 | 0 | — (all pass, large margin) |
| Row 1024, $B=24$ | 128 | 0 | 873+ bits of slack |
| Row 4096, $B=24$ | 96 | 0 | large margin |

The reduced-gap formulation simplifies to:

$$
\tau_p = [\beta_p - r_Q]_{3^{o_p}},
\qquad
\beta_p = \left\lfloor \frac{3^{o_p} m_A + c_p}{2^{\ell_p}} \right\rfloor.
$$

**What is not yet proved.**  The **selector-alignment lemma** — that $\tau_p \geq W_p$ holds
universally for all sufficiently large theorem-scope active cap cells — has no algebraic proof.
The D3/L5B bridge is retained as fallback for finite/front, low-$o_p$, and tie cases.

### 2.3 D3: Harmful-Middle Bridge

D3 is a formal skeleton with six named sublemmas (D3.1–D3.6) to handle the fallback case
$Q_b \in H_p$.  The adjacent no-shield transition (D3.5) is theorem-ready and was confirmed
by two independent GPT-5.5 algebra reviews.  Local algebra for D3.5 is exact.

**Critical result: the D3 machinery was never exercised on live data.**  Across all audited
frontier panels (rows 89, 1024, 4096), $H_p = \varnothing$ for every theorem-scope active
cell.  There were **zero harmful-middle hits**.  D3's sublemma obligations (D3.1–D3.6) remain
open in part *because the route was never taken* in any tested row.

The four hardest D3 obligations are:
- **D3.3 upper cap-domination**: $m_p \leq \Omega_M$ requires that the integer AB-floor cap
  sits inside the L5B upper-contact window; this fails on 96/96 non-hit frontier records for
  `cap:p151`, meaning it is conditional on harmful-middle membership, not a generic fact.
- **D3.3 lower containment**: $\alpha_p \geq L_f$ needs explicit verification.
- **D3.6 length-one suffix**: no closed proof or finite tabulation.
- **D3.1 singleton propagation**: formal prose pending.

---

## 3. The Key Revelation: Zero H_p Hits

All tested frontiers have $H_p = \varnothing$ with margins of **hundreds to thousands of bits**.
At row 1024 the selector gap $\tau_p$ exceeds $W_p$ by $873+$ bits of 2-adic precision.

This is not a sign that D2 is almost closed.  It is a sign that the current
computational frontiers are **far from the stress regime**.

The stress regime for the selector-alignment lemma is near-convergent rows where $D/2^n$ is small — equivalently, rows where $n/u$ is close to $\log_2 3$ from above.  At such rows, $m_A = \rho^A_{\min}/D$ is inflated, the cap endpoints $\beta_p$ are sensitive to small changes in $m_A$, and the active AB phases are more closely spaced.

**The revelation is this:** in the current frontiers, $Q_b$ is never close to the AB cap window $I_p$, because the singleton $r_2(s)$ comes from a 2-adic suffix fiber that is far from the AB floor in ordinary integer order.  But as rows approach good rational approximants to $\log_2 3$, the AB floor inflates, the cap intervals widen and shift, and whether the 2-adic supply can accidentally land inside $I_p$ becomes the live question.

The D1-D3 machinery is the *structure* that would catch a hit if it occurred.  The gap is that no theorem explains why hits cannot occur in the near-convergent regime.

---

## 4. The Pivot: L5-Main as Selector-Separation Equivalence

### 4.1 Clean Formulation

After all easy cases are discharged, L5-main reduces to a single hard claim.  Fix an active
phase $p$ and a theorem-scope low-entry singleton $Q_b = r_2(s)$.  The transported shadow is

$$
q_p(Q_b) = \frac{2^{\ell_p} Q_b - c_p}{3^{o_p}}.
$$

The **singleton AB-floor separation** target is: for some fixed $c_0 > 0$,

$$
q_p(Q_b) \geq m_A + c_0 \frac{m_A}{n}
$$

unless a designated exit fires.  Equivalently, via the signed cleared floor gap
$\Delta_p = D q_p - \rho^A_{\min}$, the bad window is:

$$
0 < \kappa_p(Q_b) \leq K,
\qquad
\kappa_p := n \cdot \frac{m_A - q_p(Q_b)}{m_A}
= n \cdot \frac{3^{o_p} \rho^A_{\min} - D(2^{\ell_p} Q_b - c_p)}{3^{o_p} \rho^A_{\min}}.
$$

Clearing the denominator, the bad window in entrance variable form is exactly

$$
Q_b \in I_p = [\alpha_p, \beta_p] \cap \mathbb{Z},
$$

and the 3-adic admissibility constraint forces $Q_b \equiv r_Q \pmod{3^{o_p}}$, so the bad
event is $Q_b \in H_p$.

The **selector-separation equivalence** (proved):

$$
H_p = \varnothing
\;\Longleftrightarrow\;
\tau_p = [\beta_p - r_Q]_{3^{o_p}} \geq W_p.
$$

L5-main therefore reduces to proving $\tau_p \geq W_p$ for all theorem-scope active cells, or
showing that every failure routes to a named exit.

### 4.2 The Clean One-Line Version

With $B_p = 3^{o_p}$:

$$
\boxed{
[\beta_p - r_Q]_{B_p} \geq W_p,
\quad
\beta_p = \left\lfloor \frac{B_p m_A + c_p}{2^{\ell_p}} \right\rfloor,
\quad
r_Q = 2^{-\ell_p} c_p \pmod{B_p}.
}
$$

In words: **the AB cap upper endpoint $\beta_p$ must not lie within the preceding $W_p$
residues of the transported 3-adic admissibility class $r_Q \bmod B_p$.**

This is the exact open theorem.

### 4.3 The Four Normalized Invariants

When computing or diagnosing, the following four gap measures all capture the same obstruction:

| Symbol | Formula | Interpretation |
|--------|---------|----------------|
| $\kappa_p$ | $n(m_A - q_p)/m_A$ | Normalized floor gap; bad window is $0 < \kappa_p \leq K$ |
| $\Delta_p$ | $D q_p - \rho^A_{\min}$ | Integer signed gap; separation is $\Delta_p \geq c \rho^A_{\min}/n$ |
| $\Lambda_p$ | $D(2^{\ell_p} Q_b - c_p) - B_p \rho^A_{\min}$ | Fully cleared cone gap; $\Lambda_p = B_p \Delta_p$ |
| $\tau_p$ | $[\beta_p - r_Q]_{B_p}$ | Selector alignment; $H_p = \varnothing \Leftrightarrow \tau_p \geq W_p$ |

The row-hardness parameter governing all of them is $\varepsilon = n - u \log_2 3$ (how far the row is from being a good rational approximant).

---

## 5. Why This Is Hard: Mixed Archimedean / 2-Adic / Sturmian Structure

The selector-separation problem mixes three independent structures in one inequality:

### 5.1 Archimedean Side (AB / Sturmian)

The AB word is the upper mechanical sequence for slope $u/n$, and $m_A$, $\rho^A_{\min}$,
the active phases $p$, segment parameters $(\ell_p, o_p, c_p)$, and cap endpoints $\beta_p$
are all determined by it.  These are Beatty/Sturmian objects.

Sturmian discrepancy theory can describe the distribution of AB blocks and active phases, and
might assist with D1-style endpoint dominance.  But it does not control the 2-adic singleton
$r_2(s)$ or the residue class $r_Q \pmod{B_p}$.

### 5.2 2-Adic Side (Singleton Suffix)

The suffix $s = w_B \cdots w_{N-1}$ supplies exactly one integer $Q_b = r_2(s)$ via 1-bit
lifting: at each suffix position, exactly one binary digit produces the required parity bit.
This is not a random draw from a continuous interval — it is a deterministic 2-adic integer
fiber pinned by the suffix word.

The transported residue $r_Q = 2^{-\ell_p} c_p \pmod{B_p}$ is derived from the same suffix
via the affine constants of the zero-address recurrence.  It is not an arbitrary residue; it
is structured by the same parity cylinder.

### 5.3 Modular Side (Selector)

The cap interval $I_p$ has width $W_p = O(m_A / 2^{\ell_p})$ in entrance units, and the
lattice step of $H_p$ is $B_p = 3^{o_p}$.  Whether $H_p = \varnothing$ depends on the
position of $r_Q \pmod{B_p}$ relative to $\beta_p$ modulo $B_p$.  This is intrinsically
modular: the modular inverse can move a tiny Archimedean displacement anywhere mod $B_p$.

### 5.4 Why Standard Theorems Do Not Apply

| Theorem family | What it controls | Why insufficient |
|----------------|-----------------|-----------------|
| Linear forms in logarithms / S-unit bounds | How small $D = 2^n - 3^u$ can be | Controls row difficulty, not selector alignment |
| Sturmian discrepancy | Distribution of AB blocks and active phases | Cannot control 2-adic singleton $r_2(s)$ |
| Inhomogeneous Diophantine approximation | Shape of the near-miss inequality | $Q_b$ is not a variable — it is a fixed 2-adic singleton |
| Mixed $p$-adic / Archimedean approximation | Closest conceptual match | Standard results are metric or asymptotic; L5-main needs deterministic one-sided exclusion |

**The honest assessment** (confirmed by external GPT-5.5 review, trace `2bd9c776`):
no standard theorem appears to prove the required $O(m_A/n)$ separation directly.
A new deterministic selector-alignment invariant is needed.

### 5.5 The Missing Invariant

The open object to identify is the carry structure of

$$
\left\lfloor \frac{3^{o_p} m_A + c_p}{2^{\ell_p}} \right\rfloor - 2^{-\ell_p} c_p \pmod{3^{o_p}}.
$$

This is $\tau_p$ in the cap/residue coordinates.  The question is whether $\tau_p$ has
monotonicity, bounded carry structure, or a Sturmian phase interpretation that forces
$\tau_p \geq W_p$.  The carry-corrected beta block and prefix residue identity are stable
across the adversarial sweep data and appear to be the right objects for an algebraic review.

---

## 6. The Hard Row Regime: Near-Convergents to log₂ 3

### 6.1 Row Difficulty and the Parameter ε

Write

$$
\varepsilon = n - u \log_2 3, \qquad D = 2^n - 3^u = 2^n(1 - 2^{-\varepsilon}).
$$

The positive-denominator condition is $\varepsilon > 0$.  Near good upper rational
approximants to $\log_2 3$ (i.e.~rows where $n/u > \log_2 3$ with $\varepsilon \ll 1$),

$$
D \approx (\log 2) \cdot \varepsilon \cdot 2^n, \qquad m_A = \frac{\rho^A_{\min}}{D} \approx \frac{\rho^A_{\min}}{(\log 2) \varepsilon \cdot 2^n}.
$$

Small $\varepsilon$ inflates $m_A$, widens and shifts the cap intervals $I_p$, and makes the
active AB phases more closely spaced.  The cap endpoints $\beta_p$ become highly sensitive to
the AB/Sturmian extremal profile.

Theorems should be organized by the pair $(n, \varepsilon)$, not merely by $n$.  The hardest
stress tests should target upper convergents and semiconvergents to $\log_2 3$:
$(n/u) \downarrow \log_2 3$, equivalently $(u/n) \uparrow \log_3 2$.

### 6.2 Observed Stress Data

The adversarial B-sweep (rows $(485, 306)$ and $(1539, 971)$, $B = 12, \ldots, 24$)
found no selector hits across 288 theorem-scope records.  The side transition (singleton $Q_b$
crossing from left-of-cap to right-of-cap in ordinary integer order) occurs at $B = 19$–$20$
for these rows.  At the transition, the minimum right-side gap/$W_p$ is about 4.5 for row
$(1539, 971)$, meaning the singleton arrives to the right of the cap interval with a finite
buffer rather than grazing through it.

**The visible next theorem target**: explain why the first right-side crossing of $\beta_p$
carries a forced positive buffer (in units of $W_p$), or identify the exact exceptional
condition where this can fail and verify it routes to an existing L5 exit.

The B-sweep data is consistent with a **discrete transition law** rather than a grazing
crossing, but this is empirical; the algebraic reason is unknown.

---

## 7. L1B Routing Framework: What Is in Place and What Is Missing

### 7.1 What L1B Needs to Prove

L1B (Branch Architecture, complement reduction) states:

> Every large surviving integer cycle candidate lies in one of:
> - $\mathcal{D}_{\mathrm{AB}}(f, C_{\mathrm{AB}})$ (handled by L2–L7);
> - a **low-floor** branch: $m(w) < f m_A$;
> - a **large-defect** branch: $G_A^-(w) > C_{\mathrm{AB}}/n$;
> - a **low-entry/contact failure** branch.

The D_AB branch is routed to L5-main (via L2–L4).  The complement branches need their own
exclusion arguments, and L1B is currently open.

### 7.2 The High-Suffix Stable Branch (HSE-Empty Attack)

The most active current L1B target is the **high-suffix stable** branch: a word with
$m(w) \geq f m_A$ and $G_A^-(w) \leq C_{\mathrm{AB}}/n$ that has a forced zero-address suffix
with all suffix values above $M m_A$.

**Claim** (being proved): such a word must carry a large one-sided centered defect, excluding
$G_A^-(w) \leq C_{\mathrm{AB}}/n$ for large rows.

**What is established:**
- Empirical: in 15,148 exact low-entry records across rows $(89,56)$, $(145,91)$, $(233,147)$,
  no high-suffix record passes both $m(w) \geq 0.15 m_A$ and $n G_A^- \leq 10$.
  Among high-suffix records passing the floor gate, observed minimum $n G_A^-$ values are
  86.18, 210.45, and 447.34 in the three rows.
- Structural: the asymptotic collapse of HSE failures toward terminal-deficit-1 geometry is
  observed across length sweeps.  At rows 89, 145, and 233, all failures reduce to
  terminal-deficit-1 by $L = 24$–$28$.

**Current state of the asymptotic collapse:** "dangerous + large local length → absorber or
positive ridge or terminal-deficit-1 shield."  More precisely (from `lemma1b-asymptotic-collapse-summary.md`):

- L-sweeps show all failures are terminal-deficit-1 by L24–L28 in tested rows.
- The first shield-to-cap ledger pass found 172 residual failures, all deficit-1; 160 have
  terminal absorbers; 12 have positive ridge damage; zero realize the hard conceptual branch
  "terminal shield + no positive ridge."
- The naive component-certificate theorem fails badly on the exact record set, suggesting
  the final theorem needs a flexible dynamic partition, not a rigid component argument.

### 7.3 The Open Branch: Terminal Shield + No Positive Ridge

The surviving hard conceptual branch for L1B is:

```
terminal-deficit-1 shield
  + no absorber
  + no positive ridge damage
```

This branch has not yet been realized in any tested record, but it exists as a theorem
obligation.  Under this branch, the word cannot be excluded by local dynamics alone, and
the routing falls back to the L5-main cap-alignment exclusion.

This is the **interface point** between L1B and L5-main.

### 7.4 The Low-Floor and Large-Defect Complement Branches

The low-floor branch ($m(w) < f m_A$) and the large-defect branch ($G_A^-(w) > C_{\mathrm{AB}}/n$)
require separate integer-supply, low-entry damage, or branch-routing arguments.
These are **currently open** with no active proof attack in progress.

The proof scaffold notes these as complement branches requiring formalization, but the
current active work is on the HSE-empty theorem and the L5-main selector problem.

---

## 8. The L1B → L5-Main Interface: Survivor Normal Form

The asymptotic analysis (`tnh_gen_l1b_l5_asymptotic_simplification_gpt55_20260623`) gives
the cleanest formulation of what L1B should hand off to L5-main.

### 8.1 The Normal Form

L1B should reduce dangerous survivors to the following **normal form** before L5-main is
invoked:

1. **Singleton low-entry pinning**: $q_B = r_2(s)$ — the entrance value is the unique
   integer determined by the forced zero-address suffix.
2. **Terminal-deficit-1 shield**: the HSE orbit structure collapses to terminal-deficit-1;
   the local shield does not already produce fixed centered damage.
3. **No positive ridge**: no adjacent position in the active shield carries a forced
   positive credit above the AB floor.
4. **Small active cap set** $T_{\mathrm{act}}$: the set of theorem-scope phases $t$ where
   the transported shadow can be within $O(m_A/n)$ of the AB floor.

### 8.2 The L5-Main Task in This Normal Form

Under the normal form, L5-main only needs to prove:

$$
r_2(s) \notin \bigcup_{t \in T_{\mathrm{act}}} I_t.
$$

In selector-separation language:

$$
\tau_t = [\beta_t - r_Q^{(t)}]_{3^{o_t}} \geq W_t
\quad \text{for all } t \in T_{\mathrm{act}}.
$$

This is the narrowest clean statement of the remaining gap.

### 8.3 The Shield-to-Cap Ledger Identity

The most plausible form for a missing algebraic invariant is a **shield-to-cap ledger
identity** of the schematic form:

$$
\Theta_{t,s} := 3^{o_t} X_A(t) + c_v - 2^{\ell_t} r_2(s)
= \mathrm{Cap} - \mathrm{ShieldDebt} - \mathrm{D3} + \mathrm{Ridge}.
$$

Under terminal deficit 1 and no positive ridge, the desired conclusion would be:

$$
\kappa_{t,s} \leq 0 \quad \text{or} \quad \kappa_{t,s} \geq K_*
$$

for some $K_* > K$, i.e.~the normalized surplus is either negative (no hit) or well above
the threshold (clear separation).

This identity is not yet established.  It is the algebraic target that would close the
L1B → L5-main interface.

---

## 9. Connection to Cycle Exclusion Bounds

### 9.1 Current Computational Bounds

Two distinct types of bound apply; they address different questions.

**Starting-value verification (Barina 2025).** Every positive integer up to $2^{71}$ has
been verified to eventually reach $1$ under the Collatz map (D. Barina, "Improved
verification limit for the convergence of the Collatz conjecture," *The Journal of
Supercomputing* 81, 2025).  This rules out cycles whose minimum coordinate is below
$2^{71}$, and is the threshold relevant to the AB-minimax envelope argument.

**Cycle-length bound (Hercher 2023).** Every nontrivial positive integer Collatz cycle has
at least $92$ local minima (C. Hercher, "There are no Collatz m-Cycles with $m \leq 91$,"
*Journal of Integer Sequences* 26, 2023, Article 23.3.5; arXiv:2201.00406).  Combined with
Barina's $2^{71}$ threshold, this implies every nontrivial cycle has $K > 1.375 \times
10^{11}$ odd steps, hence total parity length $n > 2.18 \times 10^{11}$.

A different approach — motivated by the proof structure here — would use the
**per-row certificate framework**: for each row $(n, u)$ in the positive-denominator strip,
certify that the D1/D2 selector alignment holds for every theorem-scope active cell.  If so,
no integer cycle of parity length $n$ and odd-step count $u$ exists.  This is not brute-force
enumeration; it is a structured algebraic check.

### 9.2 What a Per-Row Selector Certificate Would Provide

Given $(n, u)$ with $D > 0$, computing the D2 selector certificate for all theorem-scope
active cells requires:

1. Compute the AB word $w_{\mathrm{AB}}$ and its profile $(m_A, h_A(t))$.
2. For each active phase $p$ and suffix parameters $(\ell_p, o_p, c_p)$:
   - Compute $\beta_p = \lfloor (3^{o_p} m_A + c_p) / 2^{\ell_p} \rfloor$.
   - Compute $r_Q = 2^{-\ell_p} c_p \pmod{3^{o_p}}$.
   - Compute $\tau_p = [\beta_p - r_Q]_{3^{o_p}}$ and $W_p = \beta_p - \alpha_p + 1$.
   - Certify $\tau_p \geq W_p$.

This is polynomial in $n$ per row (modular arithmetic with $O(n)$-bit numbers).

**If D1 and the selector-alignment lemma were proved universally**, this certificate would be
vacuously satisfied and no per-row computation would be needed for the D2 step.  But in the
absence of a universal theorem, per-row certificates at large $(n, u)$ could extend the
computational no-cycle bound to arbitrary scale — at the cost of actually running the
computation.

### 9.3 The Bottlenecks for Further Certification

Three pieces are currently missing:

**Bottleneck 1 — L1B complement branches.**  The per-row D2 selector certificate only handles
candidates in $\mathcal{D}_{\mathrm{AB}}$.  To certify that no cycle exists for row $(n, u)$,
one also needs to certify that no candidate in the complement branches survives.
The low-floor and large-defect branches have no certified per-row check today.

**Bottleneck 2 — D1 center-family error bound.**  The D1 certification currently passes all
5,480 tested endpoints, but the center-family error bound is not proved universally.  Without
this, the selector certificate cannot be elevated to a theorem for arbitrary rows.

**Bottleneck 3 — The selector-alignment lemma itself.**  Even if D1 is in place, proving
$\tau_p \geq W_p$ requires the new invariant relating the AB cap endpoint to the transported
2-adic singleton residue.  Without this, the per-row check is necessary but has no
unconditional guarantee.

### 9.4 The Hybrid Strategy

A practical path toward extending the existing bounds combines:

1. **Theoretical closure for large rows** via the selector-alignment invariant and L1B
   complement proofs — targeting rows with $n \geq n_0$ for some explicit $n_0$.
2. **Computational certificates for small rows** $n < n_0$ — either per-row D2 selector
   checks or the existing enumeration-based bounds.
3. **Explicit finite-front tabulation** for rows below the asymptotic threshold but above
   the existing enumeration bound.

The proof structure is already organized to support this hybrid: D5/L7 specifies the
finite-front threshold $n_0$ once $\delta_*$ is fixed, and the existing bounds (Barina's
$2^{71}$ starting-value verification and Hercher's $n > 2.18 \times 10^{11}$ cycle-length
bound) cover the finite front below the asymptotic threshold.

### 9.5 What L1B Routing Must Contribute to Certification

For a per-row certificate to work, L1B must classify **every** parity word in the row, not
just D_AB candidates.  The L1B normal form (§8.1) tells us what L1B needs to deliver per row:

- A finite explicit list of complement-branch exceptions (low-floor, large-defect) with
  per-word or per-bucket damage certificates.
- For HSE-stable words: a structural claim that the terminal-deficit-1 normal form forces
  the active cap set $T_{\mathrm{act}}$ to be empty or to route through the selector check.

Until the complement branches are certified, the per-row D2 selector certificate is
insufficient to close a full no-cycle proof for a row.  This is the most pressing
routing-framework gap for the 2^70 goal.

---

## 10. Open Debts Summary

| Item | Status | What is needed |
|------|--------|---------------|
| **Selector-alignment lemma** ($\tau_p \geq W_p$) | Open; empirically holds with large margins | New invariant: carry structure of $\beta_p - r_Q \pmod{B_p}$ |
| **D1 center-family error bound** | Open; 5480 endpoints pass | Prove the clipped margin $B_{p,i} \geq 0$ universally for center-family constraints |
| **D3.3 endpoint margins** | Hard open | $m_p \leq \Omega_M$ conditional on harmful-middle membership; $\alpha_p \geq L_f$ |
| **D3.6 length-one suffix** | Open | Explicit finite/front tabulation or direct damage proof |
| **L1B HSE-empty theorem** | Scaffold; no positive-ridge branch open | Terminal shield + no ridge: cap-alignment exclusion or direct damage |
| **L1B low-floor complement** | Open; no active proof | Integer supply / low-entry damage argument |
| **L1B large-defect complement** | Open; no active proof | Branch routing argument |
| **L5-main (global)** | Open; narrowed to $\tau_p \geq W_p$ | Selector-alignment invariant |
| **D5/L7 finite-front constants** | Formal once $\delta_*$ fixed | Fix $n_0$; enumerate finite/front buckets |

**Recommended proof sequence** (reconfirmed by GPT-5.5 external review, trace `1f2295f3`):

```
D1 (center-family bound)
  → D3 (using D1 vocab; D3.3, D3.6)
    → D2 (using D1+D3; or selector-alignment invariant directly)
      → D4/L5-main
        → D5/L7

L1B HSE-empty (in parallel)
  → L1B low-floor and large-defect complements
    → Full L1B theorem
      → Connects to D4/L5-main via normal form
```

---

## 11. Key Files and Tools

| File | Purpose |
|------|---------|
| `integer-admissibility-proof-outline-v3.md` | Standalone theorem-facing proof outline |
| `d1-d3-routing-explainer.md` | Visual walk-through of D1-D3 with row (7,4) example |
| `l5-selector-separation-equivalence.md` | GPT-5.5 review of the selector-separation framing |
| `lemma5-crux-ledger.md` | External-review snapshot of the L5 crux |
| `lemma1b-asymptotic-collapse-summary.md` | L1B session summary: asymptotic collapse, normal form |
| `d3-bridge-harmful-middle.md` | Theorem D3 formal skeleton with six sublemmas |
| `lemma5b-final-scale-proof.md` | L5B theorem-facing proof candidate |
| `tools/probe_l5_adversarial_cap_residue.py` | D1/D2 selector certificate producer (exports D3/L5B margin fields) |
| `tools/validate_l5_selector_certificates.py` | D1/D2 selector certificate validator |
| `tools/analyze_l5_selector_transition_grid.py` | Adversarial B-sweep for selector transition |
| `tools/probe_l1b_hse_shield_to_cap_ledger.py` | Shield-to-cap ledger probe for L1B normal form |

---

## Quick Reference: Key Formulas

| Symbol | Formula | Role |
|--------|---------|------|
| $D$ | $2^n - 3^u$ | Row denominator |
| $\varepsilon$ | $n - u \log_2 3$ | Row hardness (small = hard) |
| $m_A$ | $\rho^A_{\min}/D$ | AB floor (maximum floor over all words) |
| $\beta_p$ | $\lfloor (B_p m_A + c_p) / 2^{\ell_p} \rfloor$ | Integer AB-floor cap endpoint |
| $r_Q$ | $2^{-\ell_p} c_p \pmod{B_p}$ | Transported 3-adic admissibility class |
| $\tau_p$ | $[\beta_p - r_Q]_{B_p}$ | Selector alignment gap |
| $W_p$ | $\beta_p - \alpha_p + 1$ | Cap interval width |
| $H_p$ | $I_p \cap (r_Q + B_p \mathbb{Z})$ | Harmful middle |
| $\kappa_p$ | $n(m_A - q_p)/m_A$ | Normalized floor gap (bad: $0 < \kappa_p \leq K$) |
| $K$ | $M - f + c_0 = 0.11$ | Band threshold constant |
