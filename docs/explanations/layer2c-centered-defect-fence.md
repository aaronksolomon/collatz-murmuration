# Layer 2c — Centered Defect, Source Dominance, and the Fence

**Series:** Collatz Cycle Closure — Layer 2 of 2, Part C  
**Date:** 2026-07-06  
**Prerequisites:** Layer 0 (AB word, floor m_A, profile X_t); Layer 2a (Green kernel K_h, gate-gap algebra); Layer 2b (suffix singleton r₂(s), lift-zero)

---

## What this part establishes

The suffix singleton r₂(s) from Part B is a fixed integer. For it to belong to an integer
cycle, it must remain above the AB floor m_A at every phase simultaneously — a constraint
captured by the **pullback fence**. This section defines the fence precisely, shows it is
non-trivially tight (via the centered defect and stability cell), and then establishes two
lemmas — backward product source dominance and reflected transport orientation — that force
the fence to be violated at the active phase. The closure argument then assembles these
into a contradiction.

---

## 1  Centered defect

The **centered negative defect** G_A^-(w) measures how far the orbit of a parity word w
falls below the AB profile at the worst phase:

$$G_A^-(w) = \max_{t} \bigl( m_A(w_{\mathrm{AB}}) - X_t(w) \bigr)^+$$

Here X_t(w) is the fixed-coordinate profile of w (the rational candidate value at phase t),
and m_A(w_AB) is the AB floor for the row — the maximum possible floor over all parity words
with parameters (n, u), achieved uniquely by the AB word.

For a word w that is not the AB word, G_A^-(w) > 0: there exists some phase where w's
profile dips below the AB floor. The centered defect quantifies the size of this dip.

For the AB word itself, G_A^- = 0: the profile stays at or above m_A at every phase. But
integer cycles cannot use the AB word exactly — the integer constraint forces discrete
jumps that push the profile away from the balanced AB arrangement. The defect measures the
cost of this discretization.

*Example: row (7, 4).* The AB word (1,1,0,1,0,1,0) has profile values approximately
{2.15, 3.72, 6.09, 3.04, 5.06, 2.53, 4.30} with floor m_A ≈ 2.149. Any other word with
(n,u) = (7,4) has at least one profile value below 2.149, giving G_A^- > 0. An integer
cycle would require all profile values to be positive integers ≥ 1; since m_A ≈ 2.149,
an integer cycle would need m_A-replacement values ≥ 2 everywhere — but the defect forces
at least one value to drop below 2.

---

## 2  AB stability cell

The **AB stability cell** is the region of parity words w satisfying two simultaneous gates:

- **Floor gate**: m_A(w) ≥ f · m_A(w_AB) for a fixed fraction f ∈ (0,1)
- **Defect gate**: G_A^-(w) ≤ σ · m_A(w_AB) for a threshold σ > 0

Together these say: the word's floor is a definite fraction of the AB floor, and the worst
phase dip is small relative to the AB floor. The stability cell is the set of surviving
cycle candidates — words that are "close enough" to the AB profile to not be immediately
excluded by the floor argument.

The stability cell is non-empty: there exist words satisfying both gates. The Layer 2
argument is precisely that integer cycles cannot live inside the stability cell consistently
at every phase.

The **pullback fence** is the phase-by-phase lower bound that stability cell membership
imposes on the cycle coordinate:

$$q_t \geq f \cdot m_A + h_A(t) - \sigma \cdot m_A$$

where h_A(t) = X_t(w_AB) - m_A is the AB profile height above its minimum at phase t. The
fence tracks the AB profile shape: it rises and falls with the AB profile, staying a fixed
margin σ · m_A below it.

For a cycle in the stability cell, **every** phase must simultaneously satisfy the fence.
The pinned singleton r₂(s), propagated forward by the exact transport recurrence, must
satisfy this inequality at every t ∈ [B, n) on the zero-address suffix.

---

## 3  Backward product source dominance (L2-F24)

The key structural lemma controlling the fence at the active phase is **source dominance**:
the reflected transport product — the product of transport ratios Π_j / 2^{k_j} accumulated
along the complement arc from p back to the anchor phase 2 — is always ≥ 1:

$$\prod_{j \in \text{complement arc}} \frac{\Pi_j}{2^{k_j}} \geq 1$$

This is L2-F24 (backward product source dominance). It says that transport along the
complement arc does not contract the coordinate: values do not shrink when propagated from
the active phase back to the anchor.

The proof uses the run-level recurrence structure: each B-block contributes ratio 9/8 > 1,
each A-block contributes 3/4 < 1, but the AB balance condition (enforced by the Sturmian
arrangement) ensures the B-blocks' expansions outweigh the A-blocks' contractions along
the backward arc. Specifically, the complement arc contains at least as many B-blocks as
the balance condition requires for the product to be ≥ 1.

Source dominance means: if the fence is satisfied at the anchor phase (q_2 ≥ fence_2),
then the fence is also satisfied at phase p under backward transport. Equivalently, the
transport does not help the integer escape the fence by shrinking the constraint.

---

## 4  Reflected transport orientation (L2-F26)

The second key lemma is **reflected transport orientation**: the Green kernel K_h evaluated
at the cap endpoint β_p (the largest integer below the fence value at the active phase) is
strictly negative:

$$K_h(\beta_p) < 0$$

This is L2-F26. It says that the best integer entrance consistent with the fence at phase
p — the cap endpoint β_p — produces a value at the anchor phase that is below the fence at
the anchor. The transport from the anchor to the active phase maps the fence violation at
the anchor into a fence satisfaction at p, but does so only for the reflected entrance, not
for the integer r₂(s).

More precisely: the **reflected transport orientation** lemma establishes that for any row
(n, u) in the survivor strip with active phase p = P+2, the signed deviation K_h(β_p) is
negative for all valid complement arc entrance offsets h. The sign is determined by the
parent arc structure (the CF parent P/Q from Layer 1) and the balance of the two-arc kernel
at the parent-anchor phase.

The **finite anchor table** associated with L2-F26 records the correction terms for a
finite list of small (n, u) rows where the asymptotic argument for K_h < 0 requires
explicit verification. For n above a threshold determined by the parent P/Q, the sign is
established analytically; below the threshold, each row is checked directly.

---

## 5  The fence is always violated

Combining the two lemmas:

1. **Source dominance** (L2-F24): the fence constraint at phase p is at least as tight as
   at the anchor phase 2. The integer r₂(s) at the anchor cannot escape the fence by
   transporting to p.

2. **Reflected transport orientation** (L2-F26): the cap endpoint β_p — the best integer
   compatible with the fence at p — maps back to a value below the anchor fence. So no
   integer at the anchor can produce a value inside the fence at p.

Together: the suffix singleton r₂(s) at phase B, propagated forward to phase p by the
transport recurrence, produces a value q_p = q_p(r₂(s)) that falls below the fence value
at p. The stability cell constraint is violated.

This is the core contradiction for the main branch of Layer 2. The integer orbit pinned
by Parts B and C cannot satisfy the fence at the active phase — the structural constraint
imposed by the AB profile and the reflected transport mechanics rule it out.

---

## Handoff to Notebook 2d

Notebook 2d makes the final reduction precise: it identifies the **endpoint-root set** —
the specific phases where the fence is sharpest — and shows that binary skeleton compression
concentrates the entire obstruction at these phases. The reflected cut argument and the
no-hard-band-candidates result complete the proof.
