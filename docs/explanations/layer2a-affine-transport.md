# Layer 2a — Affine Transport and the Green Kernel

**Series:** Collatz Cycle Closure — Layer 2 of 2, Part A  
**Date:** 2026-07-06  
**Prerequisites:** Layer 0 (parity words, AB word, profile X_t, floor m_A); Layer 1 (active phase p = P+2, depth δ = 1 at forcing index)

---

## What this part establishes

Every Collatz step is an affine map on the cycle coordinate. Composing these maps along a
segment of the parity word produces a transport formula: an entrance value Q at phase b maps
to a specific rational q_t(Q) at any later phase t. The AB word's block structure (A- and
B-blocks) converts this step-by-step composition into a recurrence over run blocks — the
algebraic engine driving all of Layer 2. The two-arc Green kernel K_h then measures the
signed deviation between the integer shadow and the AB profile under transport to the active
phase.

---

## 1  One Collatz step as an affine map

The accelerated Collatz map at step t acts on the cycle coordinate x_t by:

- **Even step** (w_t = 0): x_{t+1} = x_t / 2
- **Odd step** (w_t = 1): x_{t+1} = (3x_t + 1) / 2

Written uniformly: 2 x_{t+1} = 3^{w_t} x_t + w_t. Each step is an affine map of slope
3/2 (odd) or 1/2 (even) with intercept 1/2 or 0.

For an integer cycle, x_t must be a positive integer at every step. The two maps applied to
integers produce integers only under the parity constraint — exactly when w_t correctly
records the parity of x_t at each step. Layer 2 forces a contradiction by showing the
accumulated maps cannot close into an integer cycle.

---

## 2  Composing steps — segment parameters

Composing k steps from phase b to phase t with u odd steps among them gives:

$$2^k \cdot x_t = 3^u \cdot x_b + c$$

where c accumulates the +1 contributions of each odd step, weighted by the 3-factors of
later odd steps. Define the **segment parameters**:

- Π = 3^u: accumulated odd-step factor
- k: total steps in the segment  
- c: accumulated additive constant (integer)

The **transport formula** for an entrance value Q at phase b is:

$$q_t(Q) = \frac{\Pi \cdot Q + c}{2^k}$$

*Example: row (7, 4), B-block = (1, 1, 0).* Three steps, two odd:  
- 2 x_1 = 3 x_0 + 1  
- 2 x_2 = 3 x_1 + 1 → 4 x_2 = 9 x_0 + 5  
- 2 x_3 = x_2 → **8 x_3 = 9 x_0 + 5**

So Π_B = 9, k_B = 3, c_B = 5.

*A-block = (1, 0).* Two steps, one odd:  
- 2 x_1 = 3 x_0 + 1; 2 x_2 = x_1 → **4 x_2 = 3 x_0 + 1**

So Π_A = 3, k_A = 2, c_A = 1.

---

## 3  Run-level recurrence — the core of Layer 2

The AB word arranges a A-blocks and b B-blocks (with 2a + 3b = n and a + 2b = u). The
transport across the full word composes all blocks:

$$2^n x_0' = 3^u x_0 + C_{\mathrm{AB}}$$

The block structure means we do not need to track every step: the accumulated transport
after each block boundary satisfies a **run-level recurrence** driven entirely by the block
type (A or B). Writing X_j for the coordinate at the j-th block boundary:

$$2^{k_j} X_{j+1} = \Pi_j X_j + c_j, \qquad \Pi_j \in \{3, 9\}, \quad k_j \in \{2, 3\}$$

depending on whether block j is an A- or B-block. This recurrence has a closed form over
the block sequence, and the AB minimax structure (Layer 0) pins the block arrangement to the
unique balanced (Sturmian) sequence.

The ratio 9/8 governs B-blocks and 3/4 governs A-blocks. In the near-critical range
n/u ≈ log₂ 3, these ratios are nearly equal, making the recurrence nearly geometric — the
source of the tight control on profile height that Layer 2 exploits.

---

## 4  The two-arc Green kernel K_h

The active phase p = P+2 (delivered by Layer 1) splits the orbit into two arcs:

- **Parent arc** (2 → p): length P, corresponding to the CF parent numerator
- **Complement arc** (p → 2 cyclically): length n - P

For an entrance value Q at the complement arc start (phase 2), the transport to phase p gives
q_p(Q). The **two-arc Green kernel** K_h measures the signed deviation of q_p(Q) from the
AB floor m_A:

$$K_h = q_p(Q) - m_A$$

A positive K_h means the transported value exceeds the AB floor (the integer can stay above
the fence at this phase); a negative K_h means it falls below (infeasible for a cycle). The
"two-arc" structure reflects the factorization of the transport through the parent-anchor
phase t = 2, which carries the 2-adic structure of the parity word.

**Gate-gap algebra** (GG-1/2/3) expresses K_h as a sum of three contributions:

$$K_h = G_{\mathrm{prof}} + \sigma_\Delta + T_{\mathrm{drift}}$$

- G_prof: the AB profile response — how much the AB floor itself shifts relative to the arc
- σ_Δ: the defect penalty — accumulated from the positive-defect structure of the row
- T_drift: the transport drift — deviation of the run-level recurrence from its ideal ratio

**Profile response equations** describe how each term depends on the entrance Q and the
run-block structure. The clearance Ψ = K_h evaluated at the cap endpoint β_p (the integer
just inside the fence) determines whether any integer entrance Q can produce q_p(Q) ≥ m_A.
The closure argument in Notebook 2d shows Ψ < 0 for all valid entrances — the fence is
always violated.

---

## Handoff to Notebook 2b

The transport machinery developed here applies to any entrance Q. Notebook 2b identifies
which specific value of Q is forced on an integer cycle — pinning the entrance to a single
2-adic integer through the triangular address and suffix singleton arguments.
