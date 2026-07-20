# Technical Audit TODO

Date opened: 2026-07-19  
Status: active mathematics, provenance, and notation audit

This is the local progress register for the stringent review of recent
theory.  It is deliberately separate from the repository-wide `TODO.md` and
from research-direction and proof-debt documents.  Completing an item here
means that the stated result and its immediate dependencies have been checked;
it does not promote a new research direction.

## Audit Standard

A theorem-facing item is complete only after checking:

1. the exact domain, quantifiers, edge cases, and status label;
2. every algebraic step, inequality direction, numerical threshold, and use of
   an imported theorem;
3. dependency scope, including whether downstream results preserve all
   hypotheses;
4. computational provenance when a certificate or finite census is part of
   the claim;
5. agreement among the result file, proof or work source, theory result index,
   and symbol glossary; and
6. notation for collisions, undefined symbols, and inconsistent aliases.

The checkboxes record audit work, not theorem status.  An item may be checked
after a repair, provided the repaired statement and proof have then been
verified.

## 1. Completed Repairs And Verification

- [x] **TA-001 — SP-R28/SP-R29 certificate provenance and theorem scope.**
  Added and completed 2026-07-19.  The certified population is now identified
  as the 19 certified positive-$D$ canonical convergent rows with
  $4\le n\le10000$.  The certificate records 26 observed states, 7 admitted
  bad edges, maximum bad-edge span 4, and 109 candidate edges split into 107
  admitted and 2 rejected unobserved gap-factor transitions.  The later
  `floor_phase` artifact is explicitly identified as a separate
  $n=24727$ checkpoint, not as SP-R28 provenance.  SP-R29 now states its
  certificate-bound scope and the direct terminal-boundary verification.

- [x] **TA-002 — RBN-R9 coefficient hypothesis and dependency ripple.**
  Added and completed 2026-07-19.  RBN-R8/RBN-R9 now require every nonzero
  coefficient to be a $3$-adic unit; content-primitivity is not treated as an
  equivalent hypothesis.  Laurent's and Gouillon's imported estimates, the
  row reduction, the RBN-R10 five-term application, and the conditional
  RBN-R11 consequence were rechecked in the corrected scope.  Generic
  downstream summaries now retain the coefficientwise condition.

- [x] **TA-003 — Unit-free CBR consequence of the RBN-R9 audit.**
  Added and completed 2026-07-19.  CBR-R8 was checked and promoted as a
  separate unit-free row-uniform boundary-complexity theorem.  Its proof uses
  the row-only Gouillon estimate RBN-R9.3 together with CBR-R5 full support,
  rather than the coefficientwise-unit repayment-span step.  The result,
  work-ledger provenance, README, and theory result index agree.  No broader
  directions reconciliation was performed.

- [x] **TA-004 — RBN-R10 cycle-domain provenance.** Added and completed
  2026-07-19.  Hercher's paper was checked directly: Corollary 29 requires
  verified convergence through $1536\cdot2^{60}=3\cdot2^{69}$ to force
  $u>1.375\times10^{11}$.  Barina's verification below $2^{71}$ supplies
  that hypothesis.  RBN-R10 now distinguishes its positive-$D$ row threshold,
  which does not use the basin import, from the universal hypothetical-cycle
  exclusion and `5,091,963`-interval consequence, which are conditional on
  the combined Hercher--Barina import.  The result file, append-only work
  ledger, and theory result index agree.

- [x] **TA-005 — Direct collision of $e_j$.** Added and completed 2026-07-19.
  The normalized wall-unification error is now canonically
  $\mathfrak e_j=E_j/2^n$, while $e_j=\log_2R_j$ remains the entry exponent.
  WU-R3, WU-R19, the WU TODO, theory result index, and symbol glossary use the
  collision-free notation.  An append-only WU ledger entry records the alias;
  earlier ledger entries and frozen snapshots retain their historical text.

- [x] **TA-006 — SP-R12 forced-transition table.** Added and completed
  2026-07-19.  SP-R12 now displays the suffix and AB transition recurrences,
  positivity and indexing hypotheses, upper-contact excess, both forced
  endpoint bit patterns, and the full monotonicity proof.  The result remains
  explicitly local: singleton suffixes, theorem-scope D3 table verification,
  and the global D3/L5B lift are not claimed.

- [x] **TA-007 — SP-R20 definition of “top hit.”** Added and completed
  2026-07-19.  SP-R20 now defines the event intrinsically as the existence of
  $1\le e\le H$ with $N+e3^u\equiv0\pmod{2^m}$, states
  $1\le H<2^m$, and proves uniqueness and full-depth persistence.  It also
  warns that a selector application must supply its exact interval shift and
  cannot identify this generic event with selector failure by terminology
  alone.

- [x] **TA-008 — SP-R22 discrete-log domain.** Added and completed
  2026-07-19.  SP-R22 now assumes $m\ge3$, defines
  $\langle3\rangle_m$ and $\log_3$ on that subgroup, requires
  $-Ne^{-1}\in\langle3\rangle_m$, and excludes undefined logarithms from the
  forbidden set.  Small depths are explicitly outside the displayed
  exponent-modulus formula.

- [x] **TA-009 — SP-R24 small-window hypothesis.** Added and completed
  2026-07-19.  SP-R24 now defines both unsigned and signed terminal residues,
  displays $L-1<2^{m-1}$, proves the unsigned and signed equivalences, and
  states that SP-R27--SP-R29 inherit the condition whenever they use this
  reduction.

- [x] **TA-010 — R43 proof completeness.** Added and completed 2026-07-19.
  The constrained-$\rho$ results file now proves both resultant
  divisibilities by integral Bézout identities, proves nonvanishing from the
  exact degree gaps and Eisenstein irreducibility, derives both Mahler bounds
  with all leading-coefficient factors shown, and handles $m=1$ using oddness
  of $D$.  The active work ledger records the audit; the theorem statement and
  downstream constants did not change.

- [x] **TA-011 — Broken Layer 1 proof-sequence source link.** Added and
  completed 2026-07-19.  The proof-sequence header now points to the canonical
  Layer 1 result under `../abc/layer1/`; the target exists.

- [x] **TA-012 — Known mathematical typography defects.** Added and completed
  2026-07-19.  The constrained-$\rho$ Green-weight inequality now has the
  intended product $\frac12\,3^{u-1}\Lambda_{n,u}^{t/u}$, and the R53 theory
  index entry now uses the divisibility operator $\mid$.  A targeted live
  Markdown scan also repaired the two malformed existential quantifiers in
  SP-R15 and found no additional instances of these malformed patterns.

- [x] **TA-035 — IA-03 notation and state-packet ripple.** Added and completed
  2026-07-19.  Checked active IA directions, navigation, workspace READMEs,
  the debt pointer, and the July 19 primer against the verified symbol and
  theorem state.  Superseded IA-02/prime-local governing summaries now point
  to IA-03. Created `state-packets/ia-state-packet-02.md` as the successor to
  `ia-result-state-packet.md`, seeded it from the legacy prompt template,
  adopted the Resonant Extension framework, normalized row-excess and Mahler
  notation, imported
  RBN-R1--RBN-R12 and CBR-R1--CBR-R8/CBR-C1 with corrected PLC-E1 counts,
  moved historical vocabulary and population genealogy to
  `state-packets/ia-state-provenance-02.md`, and supplied standalone italicized
  `By` lines for significant proved and imported results. The prompts README
  now makes that derivation line a requirement for future packets.

## 2. Findings Discovered During The Symbol Scan

- [x] **TA-031 — WU rounding-error/row-excess base-symbol collision.** Added
  2026-07-19 during TA-018.  WU-R1 uses $\varepsilon_j$ for a local nearest-
  integer error while the same live result file uses bare $\varepsilon$ for
  row excess.  The local error is now $\xi_j$; its recurrence and one-period
  contradiction were rechecked unchanged, and WU Entry 25 records the alias.

- [x] **TA-032 — RBN depth/constrained-$\rho$ position collision.** Added
  2026-07-19 during TA-018.  The RBN/PLC stack reserves $d_p$ for the
  distinguished prime-local Knight depth, while constrained-$\rho$ R37--R38
  used the identical symbol for a mechanical one-position.  The live singleton
  results now use $\operatorname{pos}(p)=\lfloor pn/u\rfloor$; all affected
  exponents and discrepancies were rechecked, and constrained-$\rho$ Entry 29
  records the alias.

- [x] **TA-033 — Layer 2 slope-gap/row-excess collision.** Added 2026-07-19
  during TA-018.  L2-R32 uses bare $\varepsilon$ for
  $\lambda_*-\alpha$, conflicting with the canonical total row excess.  The
  live result now uses $\delta_\lambda$; the proof already used the expanded
  difference thereafter, so no inequality changed.  Layer 2 Entry 29 records
  the historical alias.

- [x] **TA-034 — Selector lower-residue/transport-coefficient collision.**
  Added 2026-07-19 during TA-018.  SP-R25--SP-R26 use $a_i$ for a terminal
  lower residue, while SP-R30--SP-R31 reuse $a_t$ and $a_p$ for affine
  transport slopes; the latter also collides with RBN's capped resultant
  depth.  SP-R30--SP-R31 now use $a_t^{\mathrm{tr}}$ and
  $b_t^{\mathrm{tr}}$; direct substitution preserves the collapse identity
  and both nonnegative residuals.

## 3. Symbol And Glossary Audit

- [x] **TA-013 — Epsilon policy.** Added 2026-07-19.  Reconciled the current
  uses of $\epsilon$ and $\varepsilon$.  Bare $\varepsilon$ now means total
  row excess, $\bar\varepsilon$ means normalized slope excess, and $\epsilon$
  is local.
  Live row-excess and cycle-bound sources were normalized; historical aliases
  remain documented rather than rewritten.

- [x] **TA-014 — Circuit and resultant notation.** Added 2026-07-19.  Added
  canonical entries for $Q_J$, $R_2(Q)$, and $R_3(Q)$, distinguishing a legal
  cap circuit from a generic reduced circuit and distinguishing both
  resultants from their local valuations.  The glossary now defines $Q_J$,
  $R_2(Q)$, and $R_3(Q)$ with those distinctions explicit.

- [x] **TA-015 — Prime-local depth notation.** Added 2026-07-19.  Added and
  cross-checked $a_p$, $b_p$, and $d_p$, including truncation at
  $p^e\parallel D$ and the hypotheses under which the exact local formulas
  hold.  The entries state truncation at $p^e\parallel D$ and separate the
  unconditional definitions from the tame $p\nmid un$ formulas.

- [x] **TA-016 — Dual repayment quotient.** Added 2026-07-19.  Added $C_Q$ next
  to $B_Q$ in the glossary and verified sign, quotient ring, degree convention,
  and the formula involving $W_3$.  The glossary records degree $<n$, the
  quotient modulo $X^n-3$, and $DC_Q=-[QW_3]_{X^n=3}$.

- [x] **TA-017 — Mahler-measure notation and collision.** Added 2026-07-19.
  Live theorem and empirical sources now use $\mathcal M(P)$;
  $M(n,u)$ and $M(L)$ remain minimax/height symbols, and archived ledgers are
  untouched with their historical $M(Q)$ alias documented.

- [x] **TA-018 — Whole-glossary collision scan.** Added 2026-07-19.  Scanned
  the live theorem-facing result and result-index files after the focused
  repairs.  TA-031--TA-034 record and close the additional direct collisions.
  Missing central selector symbols $\Pi_p,r_Q,\tau_p,\eta_m,\eta_m^\pm$ and
  the new collision-free aliases were added to the glossary; historical
  sources remain annotated rather than mechanically rewritten.

## 4. Recent Result-File Coverage Queue

This queue covers theorem-facing result families changed since 2026-07-14,
including uncommitted work visible when this tracker was opened.  Empirical
result files receive a separate provenance pass after their supporting
theorem definitions are stable.  A checked family means all named results in
the listed live file have passed the audit standard above, not merely that one
highlighted result was reviewed.

- [ ] **TA-019 — Selector phase:** `selector-phase-results.md` and
  `selector-phase-arithmetic-results.md`.  SP-R28/SP-R29 and the focused
  SP-R12, SP-R20, SP-R22, and SP-R24 debts are complete under TA-001 and
  TA-006--TA-009; the remaining family-wide theorem audit is open.

- [ ] **TA-020 — Reciprocal band norm:**
  `reciprocal-band-norm-results.md`.  RBN-R9 and its immediate dependency
  ripple are complete under TA-002; RBN-R10 provenance is complete under
  TA-004.  The remaining family-wide theorem audit is open.

- [ ] **TA-021 — Central bridge:** `central-bridge-results.md`.  CBR-R8 is
  complete under TA-003; audit CBR-R1--CBR-R7 and then recheck the complete
  dependency graph through CBR-R8.

- [ ] **TA-022 — Resonant extension:** `resonant-extension-results.md`.
  Audit RE-R1--RE-R6, with special attention to quotient versus
  representative statements, lattice changes, and imported Smith-form facts.

- [ ] **TA-023 — Wall unification:** `wall-unification-results.md`.  Audit
  WU-R1--WU-R20, beginning with the $e_j$ repair in TA-005 and preserving the
  distinction between unconditional algebra, cycle-conditional corollaries,
  and Barina-dependent consequences.

- [ ] **TA-024 — Constrained $\rho$ families:**
  `constrained-rho-families-results.md`.  Begin with R43 under TA-010, then
  audit the recent singleton, multi-defect, resultant, and cap results and
  their imported hypotheses.

- [ ] **TA-025 — ABC layers:** `abc/layer0/abc-layer0-results.md`,
  `abc/layer1/abc-layer1-results.md`, and
  `abc/layer2/abc-layer2-results.md`.  Check the mechanical-family scope at
  every layer transition.  The TA-011 source-link repair is complete.

- [ ] **TA-026 — Closure-gap and duplicated live paths:**
  `integer-admissibility/closure-gap-results.md` and
  `wall-unification/closure-gap-results.md`.  Determine which file is
  canonical, verify whether their contents intentionally differ, and remove
  any ambiguity in live references without deleting provenance.

- [ ] **TA-027 — Remaining result files touched since 2026-07-14.** Audit the
  changed AB-minimax, cycle-bounds, word-floor distribution/exclusion,
  $\rho$-local-ladder, and unbounded-trajectory result files after the active
  IA theorem stack above.  Record newly discovered concrete debts as separate
  numbered items before repairing them.

## 5. Empirical And Index Consistency Pass

- [ ] **TA-028 — Empirical provenance.** Added 2026-07-19.  For empirical
  result files changed since 2026-07-14, verify the exact finite or sampled
  domain, arithmetic model, raw artifacts, reproducibility command, and the
  boundary beyond which nothing is claimed.  Cross-check counts rather than
  accepting summaries by transcription.

- [ ] **TA-029 — Theory result index synchronization.** Added 2026-07-19.
  After each family audit, confirm that every named proved result appears in
  `theory-result-index.md` with identical hypotheses and status, and that no
  index entry is stronger than its source theorem.

- [ ] **TA-030 — Final live-source math lint and link pass.** Added
  2026-07-19.  Run targeted notation repair/lint checks, validate local links,
  and manually inspect every reported change.  Automated cleanup is not a
  substitute for the theorem-level checks above.

## 6. Progress Summary

Current on 2026-07-19:

- 23 completed audit/repair items;
- 0 concrete open mathematical or documentation findings;
- 0 focused symbol/glossary tasks; and
- 12 family-level coverage and consistency tasks.

The focused symbol/glossary pass is complete.  The next pass is the
family-level coverage queue beginning with TA-019.
