# IA Wall Prompt Repair TODO

Date: 2026-07-17  
Target: [`ia-wall-2026-07-17.md`](./ia-wall-2026-07-17.md)

Purpose: track the remaining prompt-only repair work before the next review
pass. This file is intentionally small and limited to the active packet.

## 1. Self-containedness blockers

- [ ] Resolve the `A_i` collision in Section 4.
  - Define the mechanical/profile quantity explicitly.
  - Keep the local-ladder quantity separate rather than reusing `A_i`.

- [ ] Make the bridge construction standalone in Section 3.
  - Define the canonical maximum-walk root.
  - State the odd-step root / rotation convention.
  - Explain how the word determines `L_t`, `P(t)`, and the legal bridge.

- [ ] Define `m(L)` where it first appears.

- [ ] Repair basin-interface notation.
  - Use `X_{\mathrm{known}}=2^{71}` for the verified basin ceiling.
  - Reserve `X_{\mathrm{IA}}` for a future IA interface cutoff if needed.

- [ ] Import the shadow/phase empirical definitions needed by the packet.
  - `M_{B,C}(w)`
  - `\theta_{\mathrm{sh}}`
  - `\theta_A`
  - `d_{\mathrm{sh},A}`
  - active-well / cohort definitions
  - exact cohort size where cited

- [ ] Add one-line definitions where currently implicit:
  - `T_w`
  - row / root / rotation conventions
  - `x_{\min}`
  - mechanical order
  - `\mathcal G_a^{-1}`
  - `r_2(s)`
  - `e_p`
  - `\kappa_{\mathrm K}(L)`
  - `\Phi_e(A,B)`
  - Mahler measure `M(Q)`
  - `C_{0.50}`

- [ ] Define combined status tags explicitly:
  - `[P/I]`
  - `[E/N]`

- [ ] Fix the malformed display/line-break formatting noted in the packet review.

## 2. Missing result imports

- [ ] Add R14-R15 exact total-loss / wall decomposition.

- [ ] Add R32 weighted-support compression.

- [ ] Add W9 weighted low-contact inverse theorem.

- [ ] Add R17 first-loss cylinder pinning.

- [ ] Add the global shadow identity.

- [ ] Add imported Hercher cycle-shape restrictions.

- [ ] Add the torus closure identity.

- [ ] Consider compact secondary imports if space allows:
  - R47 and R54
  - mixed-radix cylinder composition / no-lift factorization
  - the most relevant ER6 empirical summary items

## 3. Final cleanup pass

- [ ] Recheck symbol consistency against:
  - [`symbol-glossary.md`](../../symbol-glossary.md)
  - [`integer-admissibility-explainer.md`](../../../explanations/integer-admissibility-explainer.md)

- [ ] Recheck that each section states whether it is proved, imported, conditional, empirical, open, or negative.

- [ ] Re-run the prompt review after the above repairs are in.
