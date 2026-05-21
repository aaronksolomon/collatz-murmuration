# Research Documentation Reorganization Plan

Archived planning note for restructuring the cycle, AB minimax, and
cycle-length-bound research documents. This is not an active repository
infrastructure plan; it is preserved here as context for how the current
research notes evolved.

**Context:** `cycles.md` and `ab-minimax-proof-strategy.md` have grown into the wrong shapes.
`cycles.md` accumulated detailed AB proof machinery; `ab-minimax-proof-strategy.md` accumulated
bounding/scaling analysis that belongs with the computation notebook. There is no clean home for
the global conditional implication. This plan fixes the layout without losing any content.

**Review adjustments:** the split into framework / minimax proof / rho bounding is right. The
main corrections from review are:

- keep the Abel-summation / transformed-suffix-dominance material with the live AB proof;
  it is not archival background;
- do not state the $n^*$ threshold as a proved theorem yet: the required AB bound remains
  a separate analytic or computational obligation;
- distinguish exhaustive minimax checks through $n=14$ from the separate $n=15$ swap evidence;
- distinguish exact milestone computations from fast upper-bound calculations that still rely
  on the unproved $k^*=0$ interpretation if presented as exact minima.

---

## Target Structure: Three Focused Documents

### 1. `docs/research/cycles.md` — Framework and Strategy Overview

*Trim from 37 KB → ~18 KB. Becomes the entry point for the whole approach.*

**Keep as-is:**

- Active Notebooks
- Tested Package Routines
- Setting: Collatz over Rationals (Lagarias framework)
- Cyclic Linear-System Viewpoint *(foundational — keep per explicit note)*
- Rho Notation
- Current Mathematical Frame
- Cyclic Rho-Min Formulation
- Two Visible Endpoints of the Row *(brief — clumped word gives absolute floor; AB is conjectured opposite endpoint)*
- Rho-to-Coordinate Map and Integer Criterion
- References

**Add: clean master implication section** replacing the current sprawling §Connection to Collatz Conjecture:

> **Conditional implication.** Fix a range of lengths $n < n^*$. If the following three
> mathematical ingredients hold throughout that range, then no positive integer Collatz cycle
> other than $\{1,2\}$ has a length in that range:
>
> - **(H1) AB Minimax** — the balanced AB parity word maximizes $\min_k \rho_k(b)$ over all
>   length-$n$ binary words with $u$ ones. Exhaustively verified through $n=14$ in the
>   positive-denominator rows tested; $n=15$ currently has swap evidence only. Open in general.
>   See `ab-minimax-proof-strategy.md`.
>
> - **(Lemma M) Monotonicity** — $M(n, u)$ is strictly increasing in $u$. Proved unconditionally.
>   Proof in `cycle-length-bounds.md`.
>
> - **(AB bound)** — $x_{\min,\text{AB}}(n, u(n)) \le 2^{68}$ for the target range.
>   Current evidence points to $n^* \approx 3 \times 10^{10}$ via near-quadratic growth, but
>   this still needs either an analytic proof or a justified milestone/running-maximum argument.
>   Evidence and strategies belong in `cycle-length-bounds.md`.
>
> - **(H3) Oliveira e Silva (2021)** — all positive integers up to $2^{68}$ verified to reach
>   $\{1, 2\}$.
>
> *Proof sketch.* By H1 and Lemma M, any integer cycle of length $n$ has a coordinate
> $\le M(n, u(n))$. By the Bound, that coordinate is $\le 2^{68}$. By H3 it reaches $\{1, 2\}$.
> Contradiction.

This section is one conditional implication, a short proof sketch, a table of component statuses,
and pointers to the two sub-documents. No inline computational tables or proof details.

**Move out of `cycles.md`:**

| Section | Destination |
|---|---|
| §Why the AB Conjecture is Plausible | move to `ab-minimax`; keep short intuition near the front and the live Abel/suffix material in the proof section |
| §Constructive Picture from Alternation | `ab-minimax` |
| §Current Proof Outline and Lemma Gaps | `ab-minimax` |
| §Integer-Walk Reading of A3 | `ab-minimax` |
| §Minimax Status (computational evidence) | `ab-minimax` |
| §Non-Monotone Growth and Convergent Milestones | `cycle-length-bounds` (leave a one-line pointer) |
| §Connection to Collatz Conjecture | replaced by the master theorem above |

---

### 2. `docs/research/ab-minimax-proof-strategy.md` — AB Minimax: Conjecture and Proof

*Reorg; absorbs several sections from `cycles.md`. Likely stays closer to 30 KB while the
current proof program is active, because the Abel/suffix line is live work rather than archive
material.*

**Restructured section order:**

1. **Goal** — state the conjecture, explain why an upper bound suffices
2. **Theorem Status** — current table (open / proved / established false)
3. **Computational Evidence** *(absorbs §Minimax Status from `cycles.md`)*
   - Exhaustive check of the positive-denominator rows through $n = 14$: AB is the unique winner in the tested cases
   - Swap-flip check at $n = 15$: all 18 distinct necklaces reachable by one fixed-$u$ swap have strictly negative $\Delta\rho_{\min}$
   - Consistent local context: minimizing rotation always has context `0101101`
4. **Why AB is Extremal** *(condensed from `cycles.md` §Plausibility)*
   - Sawtooth intuition: no double halvings, maximally regular troughs
   - Clumped vs. AB as the two extremes of the same row
   - Balanced block placement as the combinatorial mechanism
5. **Proof Structure**
   - **Lemma A** *(proved)*: No-Consecutive-Zeros — every 0 in an AB word is followed by 1
   - **Outer Reduction**: extrema localization → exclude `00` gaps (O1) → exclude long one-runs (O2) → reduce to A/B class
   - **Inner A/B Theorem** (A1–A3): balanced sawtooth (A1), trough-root compatibility (A2, open), transformed suffix dominance (A3, open)
   - **Constructive Picture from Alternation** *(moved from `cycles.md`)*: boundary maps $A(x) = 3x/4 + 1/4$, $B(x) = 9x/8 + 5/8$; discrepancy walk; rooted affine formula
   - **Analytic Core of the Current Route** *(moved from `cycles.md`, retained rather than archived)*:
     suffix-product rewrite, weighted discrepancy form, failed pointwise dominance, weak
     majorization evidence, Abel summation, and the transformed suffix-dominance target
   - **Integer-Walk Reading of A3** *(moved from `cycles.md`)*: $N_i = m C_i - q i$; suffix-dominance statement; rooting condition; negative-excursion residual class
6. **Open Lemmas**
   - **C1**: 00-gap rotation drops below $\rho_{\min,\text{AB}}$; requires bounding decrease against gap using `0101101` local context
   - **C2**: long-one-run case forces some rotation below $\rho_{\min,\text{AB}}$
   - **C3**: A/B-admissible imbalance case has smaller $\rho_{\min}$
   - **D**: minimizing rotation of $b_{\text{AB}}$ has local context `0101101`; gives explicit formula for $\rho_{\min,\text{AB}}$ in terms of local weights
7. **Programmatic Experiments** *(trimmed to the two most relevant)*
   - Experiment 2: swap-flip table (preserves $u$, measures $\Delta\rho_k$ for all swaps from $b_{\text{AB}}$)
   - Experiment 3: block-move table (move one B block, compare $\rho$ vectors; search for monotonicity)

**Archive from `ab-minimax`** (see §Archive below):

- §Earlier Bit-Level Proof Shape + Steps 1–5 (superseded by Outer/Inner structure)
- §Rho Experiments 1, 4, 5 (single-bit flips, pattern catalogue, symbolic delta — exploratory, not on critical path)
- §Programmatic Deliverables + §Immediate Work Items (stale planning artifacts)
- §Working Conjecture prose only if it becomes fully redundant after the rewrite

**Move to `cycle-length-bounds.md`:**

- §Confirmed Computational Results (milestone table)
- §Power-Law $M \sim n^2$: Two-Factor Decomposition
- §Calculation Strategies 1–4
- Lemma M full proof

---

### 3. `docs/research/cycle-length-bounds.md` — Rho Bounds and the Cycle Length Threshold *(new, ~15 KB)*

*Parallels `notebooks/nb cycles/cycle_length_bound.ipynb`. Owns all bounding and scaling analysis.*

1. **Overview** — $M(n, u) = \rho_{\min,\text{AB}} / D$; goal is $M(n, u(n)) \le 2^{68}$ for $n < n^*$
2. **Lemma M: Monotonicity in $u$** *(full proof, moved from `ab-minimax`)*
   - Step 1: adding a 1-bit increases every $\rho_k$
   - Step 2: denominator $D(n,u)$ decreases as $u$ increases
   - Step 3: both effects raise every coordinate
   - Step 4: conclude $M(n, u-1) < M(n, u)$
   - Corollary: checking only $u = u(n)$ suffices for the sharpest bound
3. **Non-Monotone Structure and CF Milestones**
   - $u(n) = \lfloor n / \log_2 3 \rfloor$; $D$ near-misses at CF convergents of $\log_2 3$
   - Milestone sequence: $n = 2, 8, 65, 485, 24727, 125743, \ldots$
   - Empirical running maxima of $M(n, u(n))$ occur at convergent / semiconvergent milestones;
     this still needs proof if it is used as part of the threshold argument
4. **Computed Milestones and Fast-Bound Results** *(moved from `ab-minimax`)*

| $n$ | $u$ | $\log_2(M)$ | $\Delta\log_2(M)$ | $\Delta\log_2(n)$ | ratio |
|---|---|---|---|---|---|
| 8 | 5 | 4.62 | — | — | — |
| 65 | 41 | 9.83 | +5.21 | 3.02 | 1.73 |
| 485 | 306 | 16.13 | +6.30 | 2.90 | 2.17 |
| 24727 | 15601 | 27.62 | +11.49 | 5.68 | 2.02 |
| 125743 | 79335 | **32.28** | +4.66 | 2.35 | **1.98** |

The table should mark which rows are exact full-rho computations and which are produced by the
fast canonical-root path. Until $k^*=0$ is proved, the latter are best described as AB upper-bound
values rather than exact minimax values. The observed ratios strongly support near-quadratic
growth; they do not yet prove $M \sim n^2$.

5. **$M \sim n^2$: Two-Factor Decomposition** *(moved from `ab-minimax`)*
   - **Factor 1** — $D \approx 2^n / n$ at CF convergents: $\log_2(D) = n - (1 + o(1))\log_2(n)$. Essentially classical; follows from Baker's theorem + CF best-approximation property.
   - **Factor 2** — $\rho_{\min,\text{AB}} \approx C \cdot n \cdot 2^n$ at CF convergents. Not classical; requires characterizing the minimizing rotation, with `0101101` as current experimental evidence rather than a proved universal motif.
   - **Combined:** $\log_2 M \approx (n + \log_2 n) - (n - \log_2 n) = 2 \log_2 n$, so $M \approx n^2/3$.
6. **Proof Path for $M \sim n^2$**
   - Factor 1: assemble from Baker bound + CF convergent theory (near-complete)
   - Factor 2: identify minimizing rotation analytically; compute `0101101` motif weight as function of $n$ (open, new work)
   - Combined result would give $n^* \sim C' \cdot 2^{34} \approx 3 \times 10^{10}$ for the AB bound, still separate from H1
7. **Calculation and Bounding Strategies** *(moved from `ab-minimax`, but reorganized)*
   - **Strategy 1**: Exact $O(n^2)$ rho-vector method (completed through $n = 24727$ in 27 min)
   - **Strategy 2**: Fast canonical-root evaluation / upper-bound path, conditional on how the
     $k^*=0$ observation is used
   - **Strategy 3**: Characterize the minimizing rotation analytically → potential $O(n)$ exact path
   - **Strategy 4**: Baker / continued-fraction control of $D$ for the denominator side
   - Keep $r_{\min}(u) = 3^u - 2^u$ as a useful lower-baseline observation, not as a
     strategy for the upper bound needed by cycle exclusion
8. **Candidate Threshold $n^* \approx 3 \times 10^{10}$**
   - Derivation from $\log_2 M(n^*, u(n^*)) = 68$
   - Coverage: Simons–de Weger covers length $< 17{,}087{,}915$ (unconditional); AB minimax (conditional on H1) covers $17\text{M}$ to $n^*$

---

## Archive: `docs/research/archive/reorg-archive-2026-05.md`

One file collecting all removed material verbatim, with section labels so nothing is lost.

| Material | Source | Reason archived |
|---|---|---|
| §Earlier Bit-Level Proof Shape + Steps 1–5 | `ab-minimax` | Superseded by No-Consecutive-Zeros / Outer/Inner framework |
| §Rho Experiments 1, 4, 5 (single-bit flips, pattern catalogue, symbolic delta) | `ab-minimax` | Exploratory; not on the current critical path |
| §Programmatic Deliverables | `ab-minimax` | Stale implementation planning |
| §Immediate Work Items | `ab-minimax` | Stale task list |
| §Working Conjecture (long prose) | `ab-minimax` | Archive only if its content is fully absorbed without loss |

---

## What Does NOT Move

| Content | Stays in |
|---|---|
| Lagarias framework, linear system, rho notation, references | `cycles.md` |
| Theorem Status table | `ab-minimax` |
| Lemma A proof (no-consecutive-zeros) | `ab-minimax` |
| Abel / suffix-product / transformed-suffix-dominance route | `ab-minimax` |
| Lemma M full proof | moves to `cycle-length-bounds` (it's a bounding result, not AB strategy) |
| Lemma M statement + corollary | brief statement in the master implication in `cycles.md` |

---

## Implementation Order

If approved:

1. Create `cycle-length-bounds.md` (new file, pull content from both existing docs)
2. Rebuild `ab-minimax-proof-strategy.md` (remove bounding material, absorb the full live AB proof route from `cycles.md`)
3. Trim `cycles.md` (remove moved sections, add the clean master implication section)
4. Create `archive/reorg-archive-2026-05.md` only for genuinely superseded text after the new docs are assembled and checked for loss
