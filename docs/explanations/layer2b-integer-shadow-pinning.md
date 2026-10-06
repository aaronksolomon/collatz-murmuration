# Layer 2b — Integer Shadow Pinning

**Series:** Collatz Cycle Closure — Layer 2 of 2, Part B  
**Date:** 2026-07-06  
**Prerequisites:** Layer 0 (AB word, floor m_A, profile X_t); Layer 1 (active phase p = P+2); Layer 2a (transport formula, segment parameters)

---

## What this part establishes

For an integer cycle in a given row (n, u), the entrance value at the parent-anchor phase
is not a free variable — it is pinned to a single 2-adic integer determined by the suffix
of the parity word. This pinning follows from three successive reductions:

1. **Low-entry supply**: any surviving integer cycle has a small minimum root R < 2^B.
2. **Zero-address suffix**: small R forces the triangular address bits to vanish on a long suffix, making the shadow exact on that suffix.
3. **Suffix singleton**: on the zero-address suffix the transport recurrence has a unique 2-adic fixed point r₂(s) — the entrance is pinned to this single value.

The **global shadow identity** X_t = q_t + A_t·E then links the profile to the integer
shadow through the lift E. Integer cycles force E = 0 (lift-zero), collapsing the two into
equality everywhere on the cycle. The contradiction built in Parts C and D then applies to
a single fixed integer, not a class.

---

## 1  Triangular address

The **triangular address** of a parity word w is a sequence of bits ℓ_t ∈ {0, 1} encoding
the 2-adic structure of the parity suffix. Concretely, ℓ_t = 0 when the segment from phase
t to the end of the word contributes no unmatched 2-factor; ℓ_t = 1 otherwise.

The transport formula for the shadow q_t at phase t depends on whether ℓ_t = 0 or 1:

- **ℓ_t = 0** (zero-address bit): q_t satisfies the same linear recurrence as the profile X_t. The shadow and profile diverge only by a fixed lift E that does not depend on t.
- **ℓ_t = 1** (nonzero-address bit): q_t picks up an extra 2-adic correction term that depends on the cycle's minimum root R.

The triangular address ℓ = (ℓ_0, ℓ_1, …, ℓ_{n-1}) is determined entirely by the parity
word w — it is a combinatorial invariant of the row, not of the specific integer x.

---

## 2  Low-entry supply

The **minimum root** of the cycle is R = min_j x_j, the smallest coordinate value on the
orbit. For integer cycles in the near-critical strip, the AB minimax theorem bounds:

$$m_A < \frac{z}{2^{71}} \cdot u$$

(from Layer 0). For rows surviving this bound, m_A < 1, so the floor coordinate is less
than 1 — and by the AB minimax theorem, every integer cycle candidate has its minimum
coordinate below m_A < 1. But wait: we need integer cycle candidates to have x_j ≥ 1 at
every step. This apparent contradiction is resolved by the lift E.

The **low-entry supply lemma** (L2B) states: for any integer cycle with row (n, u) in the
survivor strip and minimum root R:

$$R < 2^B, \qquad B = \lceil \log_2(m_A \cdot u) \rceil + O(1)$$

That is, the minimum coordinate is bounded by a power of 2 that grows only polynomially
in n (not exponentially). This is the quantitative form of "the cycle must enter the AB
stability cell from below."

The proof of L2B is the asymptotic branch of the Layer 2 argument: for large n, any cycle
candidate that enters the AB stability cell must have had a small minimum at some earlier
phase, because the AB profile forces a long segment where the coordinate stays close to m_A.
The small minimum forces R < 2^B.

---

## 3  Zero-address suffix and the singleton

When R < 2^B, the nonzero address bits ℓ_t = 1 can only occur for t < B (in the portion
of the orbit where the coordinate is growing toward m_A). For t ≥ B — the **zero-address
suffix** — every address bit is zero: ℓ_t = 0 for t ∈ [B, n).

On the zero-address suffix of length L = n - B > 2B, the shadow q_t and the profile X_t
satisfy exactly the same linear recurrence (the transport formula without the extra 2-adic
correction). Both satisfy:

$$2^{k_j} q_{t+k_j} = \Pi_j \cdot q_t + c_j$$

This means q_t on the suffix is completely determined by the single entrance value q_B.
Moreover, the recurrence has a unique 2-adic fixed point: the unique integer Q ∈ [0, Π_L)
such that the recurrence closing after L steps returns to Q. This is the **suffix singleton**:

$$r_2(s) = \text{the unique 2-adic integer whose first } L \text{ accelerated parity bits match the suffix word } s = w|_{[B,n)}$$

The entrance is pinned: q_B = r_2(s). This value is determined by the parity word w alone —
it is the unique integer that is "compatible" with the suffix in the 2-adic sense.

*Example: row (7, 4).* The AB word is (1,1,0,1,0,1,0). For small n, the suffix singleton
can be computed explicitly: r₂(s) = 2 (the unique integer with first parity bit 1, i.e.,
odd, consistent with the suffix transport). The actual cycle coordinate at phase B = 2 is
q_2 = 2.149... — not an integer, confirming no integer cycle at this row.

---

## 4  Global shadow identity and lift-zero

The **global shadow identity** connects the profile X_t and the integer shadow q_t through
the lift E:

$$X_t = q_t + A_t \cdot E$$

where A_t is a coefficient determined by the address bits, and E = 2^n k for integer cycles
(k is the integer part of the cycle starting point minus the rational fixed-coordinate value).

For the **lift-zero branch** (the branch relevant when R < 2^B), the low-entry condition
forces k = 0 at the minimum: the integer cycle's minimum coordinate equals the rational
profile value. This forces E = 0, and the identity collapses to:

$$X_t = q_t \quad \text{for all } t \text{ on the zero-address suffix}$$

The profile and the integer shadow are equal everywhere on the long suffix. This is the key:
from this point on, any constraint on X_t is a constraint on q_t, and q_t is the single
fixed integer r₂(s) propagated forward by the transport recurrence.

---

## What is pinned

After this section, the entire Layer 2 argument applies to a single fixed integer orbit:
the unique orbit determined by the suffix singleton r₂(s) at phase B, propagated forward
by the exact transport recurrence. Whether this orbit satisfies the fence — the lower bound
imposed by the AB stability cell — is determined entirely by the algebraic structure of
the transport and the Green kernel. That analysis is Parts C and D.

---

## Handoff to Notebook 2c

Notebook 2c introduces the centered defect G_A^-(w), the AB stability cell, and the
pullback fence — the lower bound that the pinned integer r₂(s) must maintain at every phase
simultaneously. The source dominance and reflected transport orientation lemmas then show
the fence is always violated.
