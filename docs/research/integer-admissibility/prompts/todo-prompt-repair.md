# IA Wall Prompt Repair TODO

Date: 2026-07-17  
Target: [`ia-wall-2026-07-17.md`](../wall-unification/prompts/ia-wall-2026-07-17.md)

The original packet is now preserved in the wall-unification workspace. The
direction-neutral successor is
[`ia-wall-state-prompt-template.md`](./ia-wall-state-prompt-template.md).

Purpose: record completed and remaining repairs for the active packet and the
small number of canonical-symbol changes that must propagate with it.

## 1. Self-containedness and notation

- [x] **Top blocker: repair the exact-cycle versus lift-zero distinction.**
  - Replace (9): $D\mid\rho_j$ means the fixed point is integral and
    $X_j=R_j+2^nk_j$ for some $k_j\ge0$; it does not generally mean
    $E_j=0$ or $R_j=X_j$.
  - State $E_j=-D2^nk_j$ and
    $T_{w^{(j)}}(R_j)-R_j=Dk_j$ on an integer cycle.
  - Reserve `lift-zero` for $k_j=0\iff E_j=0\iff R_j=X_j$ at the selected
    root; only divisibility/integrality is rotation invariant.
  - Reframe $Q_j=+\infty$ as lift-zero quality, not the general exact-cycle
    criterion.
  - Replace “exact return is $g_j=0$” by the exact lattice condition
    $g_j=-2k_j\in2\mathbb Z_{\le0}$ for an integral cycle.
  - Rewrite Candidate A and any “high return” prose so lifted integer cycles
    are not classified as nonreturns; use distance to the integral-lift
    lattice or explicitly require the F8 selected-root lift-zero interface.
  - Recheck every later use of `exact return`, `return defect`, `return
    quality`, and rotation invariance against this distinction.

- [x] Resolve the `A_i` collision in Section 4.
  - Preserve canonical $A_i=F_i(a)$ for the mechanical rooted numerator.
  - Use $\widetilde F_i=F_i-3^{u-1}$ for the local-ladder shifted numerator.

- [x] Resolve R17's `a_e` collision with the mechanical increments.
  - Use $\eta_e^{\mathrm{band}}\equiv-r_0D^{-1}\pmod{2^e}$ in current
    results, directions, prompts, and the theorem index.
  - Preserve historical ledgers, archives, and snapshots.

- [x] Make the bridge construction standalone in Section 3.
  - Define the canonical maximum-walk root.
  - State the odd-step root / rotation convention.
  - Explain how the word determines `L_t`, `P(t)`, and the legal bridge.

- [x] Define `m(L)` where it first appears.

- [x] Repair basin-interface notation.
  - Use `X_{\mathrm{known}}=2^{71}` for the verified basin ceiling.
  - Reserve `X_{\mathrm{IA}}` for a future IA interface cutoff if needed.

- [x] Import the shadow/phase empirical definitions needed by the packet.
  - `M_{B,C}(w)`
  - `\theta_{\mathrm{sh}}`
  - `\theta_A`
  - `d_{\mathrm{sh},A}`
  - active-well / cohort definitions
  - exact cohort size where cited

- [x] Finish one-line definitions that were implicit.
  - [x] `T_w`.
  - [x] row / root / rotation conventions.
  - [x] `x_{\min}`.
  - [x] mechanical order.
  - [x] `\mathcal G_a^{-1}`.
  - [x] `r_2(s)`.
  - [x] `e_p`.
  - [x] `\kappa_{\mathrm K}(L)`.
  - [x] homogeneous cyclotomic factor `\Phi_e(A,B)`.
  - [x] Mahler measure `M(Q)`.
  - [x] median compatibility constant `C_{0.50}`.
  - [x] `\Lambda_{n,u}` and the exact defect-scale form of `Q_j`.
  - [x] triangular-address quotient versus integer-shadow notation.

- [x] Define combined status tags explicitly:
  - `[P/I]`
  - `[E/N]`

- [x] Fix the malformed display/line-break formatting noted in the packet review.

- [x] Finish hypothesis and scope repairs.
  - [x] State the bounded-$\Lambda_{n,u}$ regime for the $O(k/n)$ floor bound.
  - [x] State the allowed $\alpha$ ranges in F8.
  - [x] Distinguish physical support size from token and Knight ranks.
  - [x] Restrict the rank-one Knight exclusion sentence exactly to R52's
    coprime cap family.
  - [x] Audit every asymptotic `O`/`\Theta` statement for its declared regime.

- [x] Complete the repository-wide $\widetilde F_i$ reconciliation.
  - [x] Add canonical and deprecated mappings to `symbol-glossary.md`.
  - [x] Record the migration in `terminology-cleanup.md`.
  - [x] Update current RLL results, directions, theorem index, prompt, plain-
    English summary, constrained-$\rho$ cross-reference, and probe report label.
  - [x] Re-scan current non-archived documents and code for stale ladder-slack
    uses of `A_i`, `A_q`, or `A_r`.
  - [x] Preserve archives, snapshots, superseded direction snapshots, and
    append-only work entries; add a forward mapping only where a live ledger
    needs one.

## 2. Missing result imports

- [x] Replace F8's uninstantiated Baker onset with the explicit Rhin
  two-logarithm import.
  - Derive $m_A<0.211n^{14.3}$ under $D>0$, retaining
    $u<n/\log_2 3$.
  - Record canonical lift-zero from $n\ge91$ and the quarter-cap onset
    $n\ge505$ in the packet, constrained-$\rho$
    results, theorem index, current directions, and debt matrix.

- [x] Add R14-R15 exact total-loss / wall decomposition.

- [x] Add R32 weighted-support compression.

- [x] Add W9 weighted low-contact inverse theorem.

- [x] Add R17 first-loss cylinder pinning.

- [x] Add the global shadow identity L4B and distinguish its homogeneous
  multiplier from the mechanical numerator.

- [x] Add imported Hercher cycle-shape restrictions.

- [x] Add the torus closure identity.

- [x] Finish compact secondary imports and provenance labels.
  - [x] R47 and R54 content is present.
  - [x] Add R24--R26 mixed-radix cylinder composition, no-lift
    factorization, and prefix completion.
  - [x] Label the existing R47/R50--R54 chain by result number.
  - [x] Decide whether any ER6 item materially constrains a central avenue;
    omit it otherwise.
  - [x] Either import the exact parent-anchor/Layer-2 results and hypotheses
    named near the survivor summary or remove the unusable vague paragraph.

## 3. Proof-context lines

- [x] Adopt italic `*By ...*` lines and remove the phrase `Proof technique:`.
- [x] Remove repository-local result codes from the standalone packet.
  - Cite displayed packet formulas by their equation numbers.
  - Where a supporting result is not displayed, state the argument or theorem
    compactly instead of naming an unexplained repository code.
  - Retain result codes below only as provenance in this repository repair
    ledger; they do not appear in the theory packet.
- [x] Retain proof context only for important or complex chains.
  - [x] CB-R8 finite front.
  - [x] AB-R1--AB-R8 minimax.
  - [x] R14--R17 total wall and first-loss pinning.
  - [x] R35--R36 / W8--W9 Green localization.
  - [x] F8 Baker/low-entry chain.
  - [x] F6--F7 zero bridge and R42/R44/R45 singleton exclusion.
  - [x] R24--R26 mixed-radix bridge.
  - [x] R32 weighted-support wall.
  - [x] R48--R49/R53 noncoprime block and cyclotomic chain.
  - [x] R47/R50--R54 Knight endpoint/resultant chain.
- [x] Delete trivial proof lines that merely say “by definition” or repeat a
  displayed identity.

## 4. Empirical definitions and compactness

- [x] Define the exact displacement population $\Omega_{n,u;B}$, active-well
  set, $M_{B,C}(w)$, $\theta_{\mathrm{sh}}$, $\theta_A$, and
  $d_{\mathrm{sh},A}$ compactly before (99).
- [x] State $C=32$, the all-start cohort, and exact size $62$ for the selected
  $(233,147),B=24$ panel.
- [x] Define the simultaneous $99\%$ Bonferroni--DKW meaning of
  $C_{0.50}\in[24.87,25.21]$.
- [x] Compress empirical floor quantiles into one display or table and retain
  only findings that constrain a candidate avenue.
- [x] Merge or shorten repeated excluded/survivor/non-mechanism material where
  the evidence boundary remains clear.
- [x] Complete a compactness pass after adding definitions. The repaired packet
  is about $4{,}000$ words; required lift, shadow, mixed-radix, and provenance
  imports prevent a net reduction from the incomplete version without losing
  self-containedness.

## 5. Final cleanup pass

- [x] Recheck symbol consistency against:
  - [`symbol-glossary.md`](../../symbol-glossary.md)
  - [`integer-admissibility-explainer.md`](../../../explanations/integer-admissibility-explainer.md)

- [x] Recheck that each section states whether it is proved, imported,
  conditional, empirical, open, or negative.

- [x] Recheck equation numbering and all internal references after insertions.

- [x] Recheck notation for section-local collisions (`A`, `B`, cap $B$,
  repeated-block bases, and homogeneous multipliers).

- [x] Run a final self-contained read from the perspective of a theory agent
  with no repository access; remove any result or avenue it cannot interpret
  from the packet alone.

- [x] Re-run the prompt review after the above repairs are in.

Final verification, 2026-07-17: `repair_math.py --check` passes on the packet
and every current document touched by the symbol reconciliations or explicit
Rhin-onset import;
`git diff --check` passes; all Markdown fences are balanced; equation tags are
unique; and current non-archived sources contain no stale local-ladder
$A_i/A_q/A_r$ or R17 band-residue $a_e$ uses outside the explicit deprecated-
notation mappings.

## 6. Stable Repository Result Cross-References

- [x] Supersede the earlier standalone-packet choice to omit repository result
  codes.
- [x] Supersede the intermediate dual-label repair: replace all `131`
  sequential equation tags and every internal numeric formula reference.
- [x] Use the actual canonical result code for result-backed displays, with a
  descriptive suffix only when one result contributes several formulas.
- [x] Use explicit semantic labels for definitions, external imports,
  empirical statements, summaries, and open targets; do not invent repository
  result codes for them.
- [x] Label the R47 polynomial definition `(R47.Polynomial)` and its exact
  admissibility congruence `(R47)`.
- [x] Add stable provenance for CB-R8, AB-R1--AB-R8, R14--R17, R24--R26,
  R32, R35--R36, R42, R44--R45, R47--R54, F1--F3/F5--F8,
  L2A/L2B/L4A/L4B, W1/W2/W5/W7--W10,
  RLL-R1/R3/R5, and ER1/ER2--ER4/ER9--ER10 where their content is displayed.
- [x] Verify tag uniqueness, zero remaining numeric tags/references, and that
  every semantic formula reference resolves to a displayed label.
